package media

import (
	"crypto/aes"
	"crypto/cipher"
	"encoding/binary"
)

type boxHdr struct {
	start     int
	dataStart int
	end       int
	btype     [4]byte
}

func readU16(b []byte, o int) uint16 {
	return binary.BigEndian.Uint16(b[o : o+2])
}

func readU32(b []byte, o int) uint32 {
	return binary.BigEndian.Uint32(b[o : o+4])
}

func readI32(b []byte, o int) int32 {
	return int32(binary.BigEndian.Uint32(b[o : o+4]))
}

func readU64(b []byte, o int) uint64 {
	return binary.BigEndian.Uint64(b[o : o+8])
}

func readBoxHeader(b []byte, pos, end int) (boxHdr, bool) {
	if pos+8 > end {
		return boxHdr{}, false
	}
	size32 := readU32(b, pos)
	var btype [4]byte
	copy(btype[:], b[pos+4:pos+8])

	var size int
	hdr := 8
	if size32 == 1 {
		if pos+16 > end {
			return boxHdr{}, false
		}
		sz64 := readU64(b, pos+8)
		if sz64 > uint64(end-pos) {
			return boxHdr{}, false
		}
		size = int(sz64)
		hdr = 16
	} else if size32 == 0 {
		size = end - pos
	} else {
		size = int(size32)
	}

	if size < hdr || pos+size > end {
		return boxHdr{}, false
	}
	return boxHdr{
		start:     pos,
		dataStart: pos + hdr,
		end:       pos + size,
		btype:     btype,
	}, true
}

func decryptCBCSRange(buf []byte, block cipher.Block, ivBytes [16]byte, cryptBlocks, skipBlocks uint32) {
	if len(buf) < 16 {
		return
	}
	if cryptBlocks == 0 || skipBlocks == 0 {
		aligned := len(buf) &^ 15
		if aligned >= 16 {
			mode := cipher.NewCBCDecrypter(block, ivBytes[:])
			mode.CryptBlocks(buf[:aligned], buf[:aligned])
		}
		return
	}

	iv := ivBytes
	var saved [16]byte
	skipBytes := int(skipBlocks) * 16
	pos := 0
	end := len(buf)
	for pos+16 <= end {
		for c := uint32(0); c < cryptBlocks && pos+16 <= end; c++ {
			blk := buf[pos : pos+16]
			copy(saved[:], blk)
			block.Decrypt(blk, blk)
			for i := 0; i < 16; i++ {
				blk[i] ^= iv[i]
			}
			iv = saved
			pos += 16
		}
		if skipBytes > end-pos {
			break
		}
		pos += skipBytes
	}
}

type cbcsSubsample struct {
	clear uint16
	enc   uint32
}

type cbcsSubRange struct {
	start int
	count int
}

type cbcsSencData struct {
	hasIV      []bool
	ivs        [][16]byte
	subRanges  []cbcsSubRange
	subsamples []cbcsSubsample
}

func parseSencBox(b []byte, dataStart, end int) (*cbcsSencData, bool) {
	if dataStart+8 > end {
		return nil, false
	}
	flags := readU32(b, dataStart) & 0x00ffffff
	sampleCount := int(readU32(b, dataStart+4))
	hasSubsamples := (flags & 0x02) != 0
	bodyStart := dataStart + 8
	bodyLen := end - bodyStart

	if sampleCount <= 0 {
		return nil, false
	}

	ivSize := -1
	if !hasSubsamples {
		if bodyLen == 0 {
			return nil, false
		} else if bodyLen == sampleCount*16 {
			ivSize = 16
		} else if bodyLen == sampleCount*8 {
			ivSize = 8
		} else {
			return nil, false
		}
	} else {
		for _, cand := range []int{0, 16, 8} {
			p := bodyStart
			ok := true
			for i := 0; i < sampleCount; i++ {
				if cand > end-p {
					ok = false
					break
				}
				p += cand
				if p+2 > end {
					ok = false
					break
				}
				subCount := int(readU16(b, p))
				p += 2
				need := subCount * 6
				if need > end-p {
					ok = false
					break
				}
				p += need
			}
			if ok && p == end {
				ivSize = cand
				break
			}
		}
		if ivSize < 0 {
			return nil, false
		}
	}

	res := &cbcsSencData{
		hasIV: make([]bool, sampleCount),
		ivs:   make([][16]byte, sampleCount),
	}
	if hasSubsamples {
		res.subRanges = make([]cbcsSubRange, sampleCount)
	}

	p := bodyStart
	for i := 0; i < sampleCount; i++ {
		if ivSize > 0 {
			res.hasIV[i] = true
			copy(res.ivs[i][:ivSize], b[p:p+ivSize])
			p += ivSize
		}
		if hasSubsamples {
			subCount := int(readU16(b, p))
			p += 2
			startIdx := len(res.subsamples)
			for j := 0; j < subCount; j++ {
				clearLen := readU16(b, p)
				encLen := readU32(b, p+2)
				p += 6
				res.subsamples = append(res.subsamples, cbcsSubsample{
					clear: clearLen,
					enc:   encLen,
				})
			}
			res.subRanges[i] = cbcsSubRange{start: startIdx, count: subCount}
		}
	}
	return res, true
}

type cbcsTrunData struct {
	hasDataOffset bool
	dataOffset    int32
	sizes         []uint32
}

type seigEntry struct {
	isProtected uint8
	cryptBlocks uint32
	skipBlocks  uint32
	hasIV       bool
	constantIV  [16]byte
}

type sbgpRun struct {
	count uint32
	index uint32
}

func parseSgpdSeig(b []byte, dataStart, end int) ([]seigEntry, bool) {
	if dataStart+8 > end || string(b[dataStart+4:dataStart+8]) != "seig" {
		return nil, false
	}
	ver := b[dataStart]
	c := dataStart + 8
	var defaultLen uint32
	if ver >= 1 {
		if c+4 > end {
			return nil, false
		}
		defaultLen = readU32(b, c)
		c += 4
	}
	if ver >= 2 {
		if c+4 > end {
			return nil, false
		}
		c += 4
	}
	if c+4 > end {
		return nil, false
	}
	count := int(readU32(b, c))
	c += 4
	entries := make([]seigEntry, 0, count)
	for i := 0; i < count; i++ {
		var dLen int
		if ver >= 1 {
			if defaultLen == 0 {
				if c+4 > end {
					break
				}
				dLen = int(readU32(b, c))
				c += 4
			} else {
				dLen = int(defaultLen)
			}
		} else {
			if c+20 > end {
				break
			}
			dLen = 20
			if b[c+2] != 0 && b[c+3] == 0 && c+21 <= end {
				dLen = 21 + int(b[c+20])
			}
		}
		if dLen < 0 || c+dLen > end {
			break
		}
		var e seigEntry
		if dLen >= 20 {
			e.cryptBlocks = uint32((b[c+1] >> 4) & 0x0f)
			e.skipBlocks = uint32(b[c+1] & 0x0f)
			e.isProtected = b[c+2]
			ivSize := b[c+3]
			if e.isProtected != 0 && ivSize == 0 && dLen >= 21 {
				cLen := int(b[c+20])
				if cLen > 0 && 21+cLen <= dLen {
					n := cLen
					if n > 16 {
						n = 16
					}
					copy(e.constantIV[:n], b[c+21:c+21+n])
					e.hasIV = true
				}
			}
		}
		entries = append(entries, e)
		c += dLen
	}
	return entries, true
}

func parseSbgpSeig(b []byte, dataStart, end int) ([]sbgpRun, bool) {
	if dataStart+8 > end || string(b[dataStart+4:dataStart+8]) != "seig" {
		return nil, false
	}
	ver := b[dataStart]
	c := dataStart + 8
	if ver == 1 {
		if c+4 > end {
			return nil, false
		}
		c += 4
	}
	if c+4 > end {
		return nil, false
	}
	count := int(readU32(b, c))
	c += 4
	runs := make([]sbgpRun, 0, count)
	for i := 0; i < count && c+8 <= end; i++ {
		runs = append(runs, sbgpRun{
			count: readU32(b, c),
			index: readU32(b, c+4),
		})
		c += 8
	}
	return runs, true
}

func resolveSampleSeig(runs []sbgpRun, fragSeig, trackSeig []seigEntry, sampleIdx int) (*seigEntry, bool) {
	if len(runs) == 0 {
		return nil, false
	}
	var pos uint64
	target := uint64(sampleIdx)
	for _, r := range runs {
		next := pos + uint64(r.count)
		if target < next {
			if r.index == 0 {
				return nil, false
			}
			if r.index > 0x10000 {
				idx := int(r.index - 0x10001)
				if idx >= 0 && idx < len(fragSeig) {
					return &fragSeig[idx], true
				}
				return nil, false
			}
			idx := int(r.index - 1)
			if idx >= 0 && idx < len(trackSeig) {
				return &trackSeig[idx], true
			}
			if idx >= 0 && idx < len(fragSeig) {
				return &fragSeig[idx], true
			}
			return nil, false
		}
		pos = next
	}
	return nil, false
}

func decryptMoofMdatPair(bytes []byte, moof, mdat boxHdr, block cipher.Block, defaultIV [16]byte, cryptBlocks, skipBlocks uint32, prot *InitProtectionInfo) {
	mdatCursor := mdat.dataStart
	pos := moof.dataStart

	for pos+8 <= moof.end {
		child, ok := readBoxHeader(bytes, pos, moof.end)
		if !ok {
			break
		}

		if child.btype == [4]byte{'t', 'r', 'a', 'f'} {
			var defaultSampleSize uint32
			var sdi uint32 = 1
			var truns []cbcsTrunData
			var senc *cbcsSencData
			var sbgpRuns []sbgpRun
			var fragSeig []seigEntry
			var encBoxes []int

			tp := child.dataStart
			for tp+8 <= child.end {
				tb, ok := readBoxHeader(bytes, tp, child.end)
				if !ok {
					break
				}

				switch tb.btype {
				case [4]byte{'t', 'f', 'h', 'd'}:
					if tb.dataStart+8 <= tb.end {
						flags := readU32(bytes, tb.dataStart) & 0x00ffffff
						c := tb.dataStart + 8
						if (flags & 0x000001) != 0 {
							c += 8
						}
						if (flags&0x000002) != 0 && c+4 <= tb.end {
							sdi = readU32(bytes, c)
							c += 4
						}
						if (flags & 0x000008) != 0 {
							c += 4
						}
						if (flags&0x000010) != 0 && c+4 <= tb.end {
							defaultSampleSize = readU32(bytes, c)
						}
					}
				case [4]byte{'t', 'r', 'u', 'n'}:
					if tb.dataStart+8 <= tb.end {
						flags := readU32(bytes, tb.dataStart) & 0x00ffffff
						count := int(readU32(bytes, tb.dataStart+4))
						c := tb.dataStart + 8
						hasDataOffset := false
						var dataOffset int32
						if (flags&0x000001) != 0 && c+4 <= tb.end {
							hasDataOffset = true
							dataOffset = readI32(bytes, c)
							c += 4
						}
						if (flags & 0x000004) != 0 {
							c += 4
						}
						hasDur := (flags & 0x000100) != 0
						hasSize := (flags & 0x000200) != 0
						hasFlags := (flags & 0x000400) != 0
						hasCto := (flags & 0x000800) != 0

						sizes := make([]uint32, 0, count)
						for i := 0; i < count; i++ {
							if hasDur {
								c += 4
							}
							if hasSize {
								if c+4 > tb.end {
									break
								}
								sizes = append(sizes, readU32(bytes, c))
								c += 4
							} else {
								sizes = append(sizes, defaultSampleSize)
							}
							if hasFlags {
								c += 4
							}
							if hasCto {
								c += 4
							}
						}
						truns = append(truns, cbcsTrunData{
							hasDataOffset: hasDataOffset,
							dataOffset:    dataOffset,
							sizes:         sizes,
						})
					}
				case [4]byte{'s', 'e', 'n', 'c'}:
					if parsed, ok := parseSencBox(bytes, tb.dataStart, tb.end); ok {
						senc = parsed
					}
					encBoxes = append(encBoxes, tb.start)
				case [4]byte{'s', 'a', 'i', 'z'}, [4]byte{'s', 'a', 'i', 'o'}:
					encBoxes = append(encBoxes, tb.start)
				case [4]byte{'s', 'b', 'g', 'p'}:
					if tb.dataStart+8 <= tb.end {
						gt := string(bytes[tb.dataStart+4 : tb.dataStart+8])
						if gt == "seig" {
							if runs, ok := parseSbgpSeig(bytes, tb.dataStart, tb.end); ok {
								sbgpRuns = runs
							}
							encBoxes = append(encBoxes, tb.start)
						} else if gt == "seam" {
							encBoxes = append(encBoxes, tb.start)
						}
					}
				case [4]byte{'s', 'g', 'p', 'd'}:
					if tb.dataStart+8 <= tb.end {
						gt := string(bytes[tb.dataStart+4 : tb.dataStart+8])
						if gt == "seig" {
							if entries, ok := parseSgpdSeig(bytes, tb.dataStart, tb.end); ok {
								fragSeig = entries
							}
							encBoxes = append(encBoxes, tb.start)
						} else if gt == "seam" {
							encBoxes = append(encBoxes, tb.start)
						}
					}
				case [4]byte{'u', 'u', 'i', 'd'}:
					if tb.dataStart+16 <= tb.end &&
						bytes[tb.dataStart] == 0xa2 &&
						bytes[tb.dataStart+1] == 0x39 &&
						bytes[tb.dataStart+2] == 0x4f &&
						bytes[tb.dataStart+3] == 0x52 {
						if parsed, ok := parseSencBox(bytes, tb.dataStart+16, tb.end); ok {
							senc = parsed
						}
						encBoxes = append(encBoxes, tb.start)
					}
				}
				tp = tb.end
			}

			trafEncrypted := true
			var trackSeig []seigEntry
			if prot != nil {
				trackSeig = prot.TrackSeig
				if sdi >= 1 && int(sdi) <= len(prot.Entries) && !prot.Entries[sdi-1].Encrypted {
					trafEncrypted = false
				}
			}

			sampleIdx := 0
			for _, trun := range truns {
				cursor := mdatCursor
				if trun.hasDataOffset {
					cand := int64(moof.start) + int64(trun.dataOffset)
					if cand >= int64(mdat.dataStart) && cand <= int64(mdat.end) {
						cursor = int(cand)
					}
				}

				for _, szU32 := range trun.sizes {
					sz := int(szU32)
					if sz < 0 || sz > mdat.end-cursor {
						break
					}

					sampleEncrypted := trafEncrypted
					sampleIV := defaultIV
					sCrypt, sSkip := cryptBlocks, skipBlocks
					if se, ok := resolveSampleSeig(sbgpRuns, fragSeig, trackSeig, sampleIdx); ok {
						if se.isProtected == 0 {
							sampleEncrypted = false
						} else {
							sampleEncrypted = true
							if se.hasIV {
								sampleIV = se.constantIV
							}
							if se.cryptBlocks > 0 || se.skipBlocks > 0 {
								sCrypt, sSkip = se.cryptBlocks, se.skipBlocks
							}
						}
					}

					if sampleEncrypted {
						if senc != nil && sampleIdx < len(senc.hasIV) && senc.hasIV[sampleIdx] {
							sampleIV = senc.ivs[sampleIdx]
						}

						if senc != nil && len(senc.subRanges) > 0 {
							if sampleIdx < len(senc.subRanges) {
								sr := senc.subRanges[sampleIdx]
								subPos := cursor
								sampleEnd := cursor + sz
								for j := 0; j < sr.count; j++ {
									sub := senc.subsamples[sr.start+j]
									subPos += int(sub.clear)
									encLen := int(sub.enc)
									if encLen >= 16 && subPos <= sampleEnd && encLen <= sampleEnd-subPos {
										decryptCBCSRange(bytes[subPos:subPos+encLen], block, sampleIV, sCrypt, sSkip)
									}
									subPos += encLen
								}
							}
						} else {
							decryptCBCSRange(bytes[cursor:cursor+sz], block, sampleIV, sCrypt, sSkip)
						}
					}

					cursor += sz
					sampleIdx++
				}
				mdatCursor = cursor
			}

			for _, boxStart := range encBoxes {
				copy(bytes[boxStart+4:boxStart+8], "free")
			}
		}

		pos = child.end
	}
}

func patchSampleEntryInPlace(bytes []byte, entry boxHdr) {
	childOffset := 28
	if entry.btype == [4]byte{'e', 'n', 'c', 'v'} {
		childOffset = 78
	} else if entry.dataStart+10 <= entry.end {
		ver := readU16(bytes, entry.dataStart+8)
		if ver == 1 {
			childOffset = 44
		} else if ver == 2 {
			childOffset = 64
		}
	}

	pos := entry.dataStart + childOffset
	var origFmt [4]byte
	hasOrigFmt := false

	for pos+8 <= entry.end {
		child, ok := readBoxHeader(bytes, pos, entry.end)
		if !ok {
			break
		}
		if child.btype == [4]byte{'s', 'i', 'n', 'f'} {
			sp := child.dataStart
			for sp+8 <= child.end {
				sb, ok := readBoxHeader(bytes, sp, child.end)
				if !ok {
					break
				}
				if sb.btype == [4]byte{'f', 'r', 'm', 'a'} && sb.dataStart+4 <= sb.end {
					copy(origFmt[:], bytes[sb.dataStart:sb.dataStart+4])
					hasOrigFmt = true
					break
				}
				sp = sb.end
			}
			copy(bytes[child.start+4:child.start+8], "free")
		}
		pos = child.end
	}

	if hasOrigFmt {
		copy(bytes[entry.start+4:entry.start+8], origFmt[:])
	}
}

func patchInitContainerInPlace(bytes []byte, start, end int) {
	pos := start
	for pos+8 <= end {
		b, ok := readBoxHeader(bytes, pos, end)
		if !ok {
			break
		}

		switch b.btype {
		case [4]byte{'p', 's', 's', 'h'}:
			copy(bytes[b.start+4:b.start+8], "free")
		case [4]byte{'s', 'b', 'g', 'p'}, [4]byte{'s', 'g', 'p', 'd'}:
			if b.dataStart+8 <= b.end {
				gt := string(bytes[b.dataStart+4 : b.dataStart+8])
				if gt == "seig" || gt == "seam" {
					copy(bytes[b.start+4:b.start+8], "free")
				}
			}
		case [4]byte{'s', 't', 's', 'd'}:
			if b.dataStart+8 <= b.end {
				entryCount := int(readU32(bytes, b.dataStart+4))
				ep := b.dataStart + 8
				for i := 0; i < entryCount && ep+8 <= b.end; i++ {
					eb, ok := readBoxHeader(bytes, ep, b.end)
					if !ok {
						break
					}
					if eb.btype == [4]byte{'e', 'n', 'c', 'a'} || eb.btype == [4]byte{'e', 'n', 'c', 'v'} {
						patchSampleEntryInPlace(bytes, eb)
					}
					ep = eb.end
				}
			}
		case [4]byte{'m', 'o', 'o', 'v'},
			[4]byte{'t', 'r', 'a', 'k'},
			[4]byte{'m', 'd', 'i', 'a'},
			[4]byte{'m', 'i', 'n', 'f'},
			[4]byte{'s', 't', 'b', 'l'}:
			patchInitContainerInPlace(bytes, b.dataStart, b.end)
		}

		pos = b.end
	}
}

func PatchInitInPlace(bytes []byte) {
	if len(bytes) < 8 {
		return
	}
	patchInitContainerInPlace(bytes, 0, len(bytes))
}

func patchMoofTFHD(bytes []byte, moof boxHdr, totalDelta int64, forceSDI bool) {
	if totalDelta == 0 && !forceSDI {
		return
	}
	pos := moof.dataStart
	for pos+8 <= moof.end {
		child, ok := readBoxHeader(bytes, pos, moof.end)
		if !ok {
			break
		}
		if child.btype == [4]byte{'t', 'r', 'a', 'f'} {
			tp := child.dataStart
			for tp+8 <= child.end {
				tb, ok := readBoxHeader(bytes, tp, child.end)
				if !ok {
					break
				}
				if tb.btype == [4]byte{'t', 'f', 'h', 'd'} && tb.dataStart+8 <= tb.end {
					flags := readU32(bytes, tb.dataStart) & 0x00ffffff
					if (flags & 0x000001) != 0 {
						pOffset := tb.dataStart + 8
						if totalDelta != 0 && pOffset+8 <= tb.end {
							val := readU64(bytes, pOffset)
							var newVal uint64
							if totalDelta > 0 {
								newVal = val + uint64(totalDelta)
							} else {
								newVal = val - uint64(-totalDelta)
							}
							binary.BigEndian.PutUint64(bytes[pOffset:pOffset+8], newVal)
						}
						if forceSDI && (flags&0x000002) != 0 && pOffset+12 <= tb.end {
							binary.BigEndian.PutUint32(bytes[pOffset+8:pOffset+12], 1)
						}
					} else if forceSDI && (flags&0x000002) != 0 && tb.dataStart+12 <= tb.end {
						binary.BigEndian.PutUint32(bytes[tb.dataStart+8:tb.dataStart+12], 1)
					}
				}
				tp = tb.end
			}
		}
		pos = child.end
	}
}

func ShiftFragmentBaseOffsetsInPlace(bytes []byte, delta int64) {
	if delta == 0 || len(bytes) < 8 {
		return
	}
	pos := 0
	for pos+8 <= len(bytes) {
		b, ok := readBoxHeader(bytes, pos, len(bytes))
		if !ok {
			break
		}
		if b.btype == [4]byte{'m', 'o', 'o', 'f'} {
			patchMoofTFHD(bytes, b, delta, false)
		} else if b.btype == [4]byte{'s', 'i', 'd', 'x'} {
			copy(bytes[b.start+4:b.start+8], "free")
		}
		pos = b.end
	}
}

func DecryptFragmentInPlace(bytes, key, iv []byte, cryptBlocks, skipBlocks uint32, totalDelta int64, forceSDI bool, prot ...InitProtectionInfo) error {
	if len(bytes) < 8 {
		return nil
	}
	var protInfo *InitProtectionInfo
	if len(prot) > 0 {
		protInfo = &prot[0]
	}
	hasKey := len(key) == 16
	var block cipher.Block
	var defaultIV [16]byte
	if hasKey {
		var err error
		block, err = aes.NewCipher(key)
		if err != nil {
			return err
		}
		if len(iv) == 16 {
			copy(defaultIV[:], iv)
		}
	}

	pos := 0
	var pendingMoof boxHdr
	hasPendingMoof := false

	for pos+8 <= len(bytes) {
		b, ok := readBoxHeader(bytes, pos, len(bytes))
		if !ok {
			break
		}
		switch b.btype {
		case [4]byte{'m', 'o', 'o', 'f'}:
			if hasPendingMoof {
				patchMoofTFHD(bytes, pendingMoof, totalDelta, forceSDI)
			}
			pendingMoof = b
			hasPendingMoof = true
		case [4]byte{'m', 'd', 'a', 't'}:
			if hasPendingMoof {
				if hasKey {
					decryptMoofMdatPair(bytes, pendingMoof, b, block, defaultIV, cryptBlocks, skipBlocks, protInfo)
				}
				patchMoofTFHD(bytes, pendingMoof, totalDelta, forceSDI)
				hasPendingMoof = false
			}
		}
		pos = b.end
	}
	if hasPendingMoof {
		patchMoofTFHD(bytes, pendingMoof, totalDelta, forceSDI)
	}
	return nil
}

type EntryProtection struct {
	Encrypted   bool
	Scheme      string
	CryptBlocks uint32
	SkipBlocks  uint32
	IsProtected uint8
	IVSize      uint8
	ConstantIV  []byte
}

type InitProtectionInfo struct {
	Scheme      string
	CryptBlocks uint32
	SkipBlocks  uint32
	IsProtected uint8
	IVSize      uint8
	ConstantIV  []byte
	Entries     []EntryProtection
	TrackSeig   []seigEntry
}

func ExtractInitProtectionInfo(initBytes []byte) (InitProtectionInfo, bool) {
	var res InitProtectionInfo
	found := false

	var walk func(start, end int)
	walk = func(start, end int) {
		pos := start
		for pos+8 <= end {
			b, ok := readBoxHeader(initBytes, pos, end)
			if !ok {
				break
			}
			switch b.btype {
			case [4]byte{'m', 'o', 'o', 'v'},
				[4]byte{'t', 'r', 'a', 'k'},
				[4]byte{'m', 'd', 'i', 'a'},
				[4]byte{'m', 'i', 'n', 'f'},
				[4]byte{'s', 't', 'b', 'l'}:
				walk(b.dataStart, b.end)
			case [4]byte{'s', 'g', 'p', 'd'}:
				if entries, ok := parseSgpdSeig(initBytes, b.dataStart, b.end); ok {
					res.TrackSeig = entries
				}
			case [4]byte{'s', 't', 's', 'd'}:
				if b.dataStart+8 <= b.end {
					entryCount := int(readU32(initBytes, b.dataStart+4))
					ep := b.dataStart + 8
					for i := 0; i < entryCount && ep+8 <= b.end; i++ {
						eb, ok := readBoxHeader(initBytes, ep, b.end)
						if !ok {
							break
						}
						if eb.btype == [4]byte{'e', 'n', 'c', 'a'} || eb.btype == [4]byte{'e', 'n', 'c', 'v'} {
							childOff := 28
							if eb.btype == [4]byte{'e', 'n', 'c', 'v'} {
								childOff = 78
							} else if eb.dataStart+10 <= eb.end {
								ver := readU16(initBytes, eb.dataStart+8)
								if ver == 1 {
									childOff = 44
								} else if ver == 2 {
									childOff = 64
								}
							}
							var info InitProtectionInfo
							hasSinf := false
							sp := eb.dataStart + childOff
							for sp+8 <= eb.end {
								sb, ok := readBoxHeader(initBytes, sp, eb.end)
								if !ok {
									break
								}
								if sb.btype == [4]byte{'s', 'i', 'n', 'f'} {
									info = parseSinfBox(initBytes, sb)
									hasSinf = true
									break
								}
								sp = sb.end
							}
							res.Entries = append(res.Entries, EntryProtection{
								Encrypted:   true,
								Scheme:      info.Scheme,
								CryptBlocks: info.CryptBlocks,
								SkipBlocks:  info.SkipBlocks,
								IsProtected: info.IsProtected,
								IVSize:      info.IVSize,
								ConstantIV:  info.ConstantIV,
							})
							if hasSinf && !found {
								res.Scheme = info.Scheme
								res.CryptBlocks = info.CryptBlocks
								res.SkipBlocks = info.SkipBlocks
								res.IsProtected = info.IsProtected
								res.IVSize = info.IVSize
								res.ConstantIV = info.ConstantIV
								found = true
							}
						} else {
							res.Entries = append(res.Entries, EntryProtection{Encrypted: false})
						}
						ep = eb.end
					}
				}
			}
			pos = b.end
		}
	}

	walk(0, len(initBytes))
	return res, found
}

func parseSinfBox(b []byte, sinf boxHdr) InitProtectionInfo {
	var info InitProtectionInfo
	pos := sinf.dataStart
	for pos+8 <= sinf.end {
		child, ok := readBoxHeader(b, pos, sinf.end)
		if !ok {
			break
		}
		switch child.btype {
		case [4]byte{'s', 'c', 'h', 'm'}:
			if child.dataStart+8 <= child.end {
				info.Scheme = string(b[child.dataStart+4 : child.dataStart+8])
			}
		case [4]byte{'s', 'c', 'h', 'i'}:
			tp := child.dataStart
			for tp+8 <= child.end {
				tb, ok := readBoxHeader(b, tp, child.end)
				if !ok {
					break
				}
				if tb.btype == [4]byte{'t', 'e', 'n', 'c'} && tb.dataStart+24 <= tb.end {
					ver := b[tb.dataStart]
					if ver >= 1 {
						info.CryptBlocks = uint32((b[tb.dataStart+5] >> 4) & 0x0f)
						info.SkipBlocks = uint32(b[tb.dataStart+5] & 0x0f)
					}
					info.IsProtected = b[tb.dataStart+6]
					info.IVSize = b[tb.dataStart+7]
					if info.IVSize == 0 && info.IsProtected != 0 && tb.dataStart+25 <= tb.end {
						cLen := int(b[tb.dataStart+24])
						if cLen > 0 && tb.dataStart+25+cLen <= tb.end {
							civ := make([]byte, 16)
							n := cLen
							if n > 16 {
								n = 16
							}
							copy(civ, b[tb.dataStart+25:tb.dataStart+25+n])
							info.ConstantIV = civ
						}
					}
				}
				tp = tb.end
			}
		}
		pos = child.end
	}
	return info
}
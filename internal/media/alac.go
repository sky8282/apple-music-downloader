package media

import (
	"encoding/binary"
	"sort"
)

type AlacConfig struct {
	MaxBlock      uint32
	BitDepth      uint8
	Channels      int
	MaxFrameBytes uint32
	SampleRate    uint32
	MagicCookie   []byte
}

func ExtractAlacConfig(initBytes []byte) (*AlacConfig, bool) {
	var cfg *AlacConfig

	var walk func(start, end int)
	walk = func(start, end int) {
		pos := start
		for pos+8 <= end && cfg == nil {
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
			case [4]byte{'s', 't', 's', 'd'}:
				if b.dataStart+8 <= b.end {
					entryCount := int(readU32(initBytes, b.dataStart+4))
					ep := b.dataStart + 8
					for i := 0; i < entryCount && ep+8 <= b.end && cfg == nil; i++ {
						eb, ok := readBoxHeader(initBytes, ep, b.end)
						if !ok {
							break
						}
						if eb.btype == [4]byte{'a', 'l', 'a', 'c'} {
							childOff := 28
							if eb.dataStart+10 <= eb.end {
								ver := readU16(initBytes, eb.dataStart+8)
								if ver == 1 {
									childOff = 44
								} else if ver == 2 {
									childOff = 64
								}
							}
							sp := eb.dataStart + childOff
							for sp+8 <= eb.end && cfg == nil {
								sb, ok := readBoxHeader(initBytes, sp, eb.end)
								if !ok {
									break
								}
								if sb.btype == [4]byte{'a', 'l', 'a', 'c'} && sb.dataStart+28 <= sb.end {
									cookie := make([]byte, 24)
									copy(cookie, initBytes[sb.dataStart+4:sb.dataStart+28])
									cfg = &AlacConfig{
										MaxBlock:      binary.BigEndian.Uint32(cookie[0:4]),
										BitDepth:      cookie[5],
										Channels:      int(cookie[9]),
										MaxFrameBytes: binary.BigEndian.Uint32(cookie[12:16]),
										SampleRate:    binary.BigEndian.Uint32(cookie[20:24]),
										MagicCookie:   cookie,
									}
								}
								sp = sb.end
							}
						}
						ep = eb.end
					}
				}
			}
			pos = b.end
		}
	}

	walk(0, len(initBytes))
	return cfg, cfg != nil
}

func FindAlacMaxFrameBytesOffset(initBytes []byte) int64 {
	var offset int64 = -1
	var walk func(start, end int)
	walk = func(start, end int) {
		pos := start
		for pos+8 <= end && offset < 0 {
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
			case [4]byte{'s', 't', 's', 'd'}:
				if b.dataStart+8 <= b.end {
					entryCount := int(readU32(initBytes, b.dataStart+4))
					ep := b.dataStart + 8
					for i := 0; i < entryCount && ep+8 <= b.end && offset < 0; i++ {
						eb, ok := readBoxHeader(initBytes, ep, b.end)
						if !ok {
							break
						}
						if eb.btype == [4]byte{'a', 'l', 'a', 'c'} {
							childOff := 28
							if eb.dataStart+10 <= eb.end {
								ver := readU16(initBytes, eb.dataStart+8)
								if ver == 1 {
									childOff = 44
								} else if ver == 2 {
									childOff = 64
								}
							}
							sp := eb.dataStart + childOff
							for sp+8 <= eb.end && offset < 0 {
								sb, ok := readBoxHeader(initBytes, sp, eb.end)
								if !ok {
									break
								}
								if sb.btype == [4]byte{'a', 'l', 'a', 'c'} && sb.dataStart+28 <= sb.end {
									offset = int64(sb.dataStart + 16)
								}
								sp = sb.end
							}
						}
						ep = eb.end
					}
				}
			}
			pos = b.end
		}
	}
	walk(0, len(initBytes))
	return offset
}

func RepairAlacSampleInPlace(packet []byte, cfg *AlacConfig) bool {
	if cfg == nil || len(packet) < 4 || (cfg.Channels != 1 && cfg.Channels != 2) {
		return false
	}
	tag := (packet[0] >> 5) & 7
	if (cfg.Channels == 1 && tag != 0) || (cfg.Channels == 2 && tag != 1) {
		return false
	}
	if (packet[0]&0x01) != 0 || packet[1] != 0 || (packet[2]&0xec) != 0 {
		return false
	}
	if (packet[2] & 0x02) == 0 {
		return false
	}

	var samples int
	var headerBits int
	hasSize := (packet[2] & 0x10) != 0
	if hasSize {
		if len(packet) < 7 {
			return false
		}
		s := (uint32(packet[2]&1) << 31) |
			(uint32(packet[3]) << 23) |
			(uint32(packet[4]) << 15) |
			(uint32(packet[5]) << 7) |
			(uint32(packet[6]) >> 1)
		if s == 0 || s > cfg.MaxBlock {
			return false
		}
		samples = int(s)
		headerBits = 55
	} else {
		samples = int(cfg.MaxBlock)
		headerBits = 23
	}

	endBit := headerBits + samples*cfg.Channels*int(cfg.BitDepth)
	lenWithEnd := (endBit + 10) / 8
	if len(packet) != lenWithEnd {
		return false
	}

	needPatch := false
	for b := 0; b < 3; b++ {
		bit := endBit + b
		if (packet[bit/8] & (0x80 >> (bit % 8))) == 0 {
			needPatch = true
			break
		}
	}
	if !needPatch {
		for bit := endBit + 3; bit < lenWithEnd*8; bit++ {
			if (packet[bit/8] & (0x80 >> (bit % 8))) != 0 {
				needPatch = true
				break
			}
		}
	}
	if !needPatch {
		return false
	}

	for b := 0; b < 3; b++ {
		bit := endBit + b
		packet[bit/8] |= 0x80 >> (bit % 8)
	}
	for bit := endBit + 3; bit < lenWithEnd*8; bit++ {
		packet[bit/8] &^= 0x80 >> (bit % 8)
	}
	return true
}

func RepairAlacPacketCopy(packet []byte, cfg *AlacConfig) ([]byte, bool) {
	if cfg == nil || len(packet) < 4 || (cfg.Channels != 1 && cfg.Channels != 2) {
		return nil, false
	}
	tag := (packet[0] >> 5) & 7
	if (cfg.Channels == 1 && tag != 0) || (cfg.Channels == 2 && tag != 1) {
		return nil, false
	}
	if (packet[0]&0x01) != 0 || packet[1] != 0 || (packet[2]&0xec) != 0 {
		return nil, false
	}
	if (packet[2] & 0x02) == 0 {
		return nil, false
	}

	var samples int
	var headerBits int
	hasSize := (packet[2] & 0x10) != 0
	if hasSize {
		if len(packet) < 7 {
			return nil, false
		}
		s := (uint32(packet[2]&1) << 31) |
			(uint32(packet[3]) << 23) |
			(uint32(packet[4]) << 15) |
			(uint32(packet[5]) << 7) |
			(uint32(packet[6]) >> 1)
		if s == 0 || s > cfg.MaxBlock {
			return nil, false
		}
		samples = int(s)
		headerBits = 55
	} else {
		samples = int(cfg.MaxBlock)
		headerBits = 23
	}

	endBit := headerBits + samples*cfg.Channels*int(cfg.BitDepth)
	lenWithEnd := (endBit + 10) / 8
	lenWithoutEnd := (endBit + 7) / 8
	if len(packet) != lenWithEnd && len(packet) != lenWithoutEnd {
		return nil, false
	}

	repaired := make([]byte, lenWithEnd)
	copy(repaired, packet)
	for b := 0; b < 3; b++ {
		bit := endBit + b
		repaired[bit/8] |= 0x80 >> (bit % 8)
	}
	for bit := endBit + 3; bit < lenWithEnd*8; bit++ {
		repaired[bit/8] &^= 0x80 >> (bit % 8)
	}
	return repaired, true
}

type alacSampleReplacement struct {
	start   int
	end     int
	sizeOff int
	data    []byte
}

type alacTrunOffsetRef struct {
	dataOffsetOff int
	startCursor   int
}

type alacMoofMdatPatch struct {
	moof        boxHdr
	mdat        boxHdr
	reps        []alacSampleReplacement
	trunOffsets []alacTrunOffsetRef
}

type alacTrunMeta struct {
	hasDataOffset bool
	dataOffset    int32
	dataOffsetOff int
	hasSize       bool
	sizes         []uint32
	sizeOffs      []int
	durs          []uint32
}

func RepairAlacFragmentInPlace(fragment []byte, cfg *AlacConfig) int {
	_, _, repaired, _ := RepairAlacFragment(fragment, cfg, nil, nil)
	return repaired
}

func RepairAlacFragment(fragment []byte, cfg *AlacConfig, dec *AlacDecoder, pcmBuf []int32) ([]byte, int64, int, uint32) {
	if cfg == nil || len(fragment) < 8 {
		return fragment, 0, 0, 0
	}
	repaired := 0
	var maxPktSz uint32
	pos := 0
	var pendingMoof boxHdr
	hasPendingMoof := false
	moofPatches := make(map[int]*alacMoofMdatPatch)
	mdatPatches := make(map[int]*alacMoofMdatPatch)

	for pos+8 <= len(fragment) {
		b, ok := readBoxHeader(fragment, pos, len(fragment))
		if !ok {
			break
		}
		switch b.btype {
		case [4]byte{'m', 'o', 'o', 'f'}:
			pendingMoof = b
			hasPendingMoof = true
		case [4]byte{'m', 'd', 'a', 't'}:
			if hasPendingMoof {
				patch, r, msz := analyzeAlacMoofMdat(fragment, pendingMoof, b, cfg, dec, pcmBuf)
				repaired += r
				if msz > maxPktSz {
					maxPktSz = msz
				}
				if patch != nil {
					moofPatches[pendingMoof.start] = patch
					mdatPatches[b.start] = patch
				}
				hasPendingMoof = false
			}
		}
		pos = b.end
	}

	if len(moofPatches) == 0 {
		return fragment, 0, repaired, maxPktSz
	}

	totalExtra := 0
	for _, p := range moofPatches {
		for _, r := range p.reps {
			totalExtra += len(r.data) - (r.end - r.start)
		}
	}

	outCap := len(fragment) + totalExtra
	if outCap < len(fragment) {
		outCap = len(fragment)
	}
	out := make([]byte, 0, outCap)
	var localDelta int64
	pos = 0

	for pos+8 <= len(fragment) {
		b, ok := readBoxHeader(fragment, pos, len(fragment))
		if !ok {
			out = append(out, fragment[pos:]...)
			break
		}

		if p, ok := moofPatches[b.start]; ok {
			moofCopy := make([]byte, b.end-b.start)
			copy(moofCopy, fragment[b.start:b.end])
			if localDelta != 0 {
				patchMoofTFHD(moofCopy, boxHdr{
					start:     0,
					dataStart: b.dataStart - b.start,
					end:       b.end - b.start,
					btype:     b.btype,
				}, localDelta, false)
			}
			for _, r := range p.reps {
				if r.sizeOff >= b.start && r.sizeOff+4 <= b.end {
					rel := r.sizeOff - b.start
					binary.BigEndian.PutUint32(moofCopy[rel:rel+4], uint32(len(r.data)))
				}
			}
			for _, to := range p.trunOffsets {
				shift := 0
				for _, r := range p.reps {
					if r.end <= to.startCursor {
						shift += len(r.data) - (r.end - r.start)
					}
				}
				if shift != 0 && to.dataOffsetOff >= b.start && to.dataOffsetOff+4 <= b.end {
					rel := to.dataOffsetOff - b.start
					oldOff := readI32(moofCopy, rel)
					binary.BigEndian.PutUint32(moofCopy[rel:rel+4], uint32(oldOff+int32(shift)))
				}
			}
			out = append(out, moofCopy...)
		} else if p, ok := mdatPatches[b.start]; ok {
			sort.Slice(p.reps, func(i, j int) bool {
				return p.reps[i].start < p.reps[j].start
			})
			pairDelta := 0
			for _, r := range p.reps {
				pairDelta += len(r.data) - (r.end - r.start)
			}
			newMdatSize := (b.end - b.start) + pairDelta
			hdrLen := b.dataStart - b.start
			hdr := make([]byte, hdrLen)
			copy(hdr, fragment[b.start:b.dataStart])
			if hdrLen == 16 {
				binary.BigEndian.PutUint64(hdr[8:16], uint64(newMdatSize))
			} else {
				binary.BigEndian.PutUint32(hdr[0:4], uint32(newMdatSize))
			}
			out = append(out, hdr...)
			prev := b.dataStart
			for _, r := range p.reps {
				if r.start < prev || r.end > b.end {
					continue
				}
				out = append(out, fragment[prev:r.start]...)
				out = append(out, r.data...)
				prev = r.end
			}
			out = append(out, fragment[prev:b.end]...)
			localDelta += int64(pairDelta)
		} else if b.btype == [4]byte{'m', 'o', 'o', 'f'} {
			moofCopy := make([]byte, b.end-b.start)
			copy(moofCopy, fragment[b.start:b.end])
			if localDelta != 0 {
				patchMoofTFHD(moofCopy, boxHdr{
					start:     0,
					dataStart: b.dataStart - b.start,
					end:       b.end - b.start,
					btype:     b.btype,
				}, localDelta, false)
			}
			out = append(out, moofCopy...)
		} else if b.btype == [4]byte{'s', 'i', 'd', 'x'} {
			sidxCopy := make([]byte, b.end-b.start)
			copy(sidxCopy, fragment[b.start:b.end])
			copy(sidxCopy[4:8], "free")
			out = append(out, sidxCopy...)
		} else {
			out = append(out, fragment[b.start:b.end]...)
		}

		pos = b.end
	}

	return out, localDelta, repaired, maxPktSz
}

func analyzeAlacMoofMdat(bytes []byte, moof, mdat boxHdr, cfg *AlacConfig, dec *AlacDecoder, pcmBuf []int32) (*alacMoofMdatPatch, int, uint32) {
	repaired := 0
	var maxPktSz uint32
	var reps []alacSampleReplacement
	var trunOffsets []alacTrunOffsetRef
	mdatCursor := mdat.dataStart
	pos := moof.dataStart

	for pos+8 <= moof.end {
		child, ok := readBoxHeader(bytes, pos, moof.end)
		if !ok {
			break
		}
		if child.btype == [4]byte{'t', 'r', 'a', 'f'} {
			var defaultSampleDuration uint32
			var defaultSampleSize uint32
			tfhdDefSizeOff := -1
			var truns []alacTrunMeta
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
						if (flags & 0x000002) != 0 {
							c += 4
						}
						if (flags&0x000008) != 0 && c+4 <= tb.end {
							defaultSampleDuration = readU32(bytes, c)
							c += 4
						}
						if (flags&0x000010) != 0 && c+4 <= tb.end {
							tfhdDefSizeOff = c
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
						dataOffsetOff := -1
						if (flags&0x000001) != 0 && c+4 <= tb.end {
							hasDataOffset = true
							dataOffsetOff = c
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
						sizeOffs := make([]int, 0, count)
						durs := make([]uint32, 0, count)
						for i := 0; i < count; i++ {
							dur := defaultSampleDuration
							if hasDur {
								if c+4 > tb.end {
									break
								}
								dur = readU32(bytes, c)
								c += 4
							}
							if hasSize {
								if c+4 > tb.end {
									break
								}
								sizeOffs = append(sizeOffs, c)
								sizes = append(sizes, readU32(bytes, c))
								c += 4
							} else {
								sizeOffs = append(sizeOffs, -1)
								sizes = append(sizes, defaultSampleSize)
							}
							durs = append(durs, dur)
							if hasFlags {
								c += 4
							}
							if hasCto {
								c += 4
							}
						}
						truns = append(truns, alacTrunMeta{
							hasDataOffset: hasDataOffset,
							dataOffset:    dataOffset,
							dataOffsetOff: dataOffsetOff,
							hasSize:       hasSize,
							sizes:         sizes,
							sizeOffs:      sizeOffs,
							durs:          durs,
						})
					}
				}
				tp = tb.end
			}

			for _, trun := range truns {
				cursor := mdatCursor
				if trun.hasDataOffset {
					cand := int64(moof.start) + int64(trun.dataOffset)
					if cand >= int64(mdat.dataStart) && cand <= int64(mdat.end) {
						cursor = int(cand)
					}
					if trun.dataOffsetOff >= 0 {
						trunOffsets = append(trunOffsets, alacTrunOffsetRef{
							dataOffsetOff: trun.dataOffsetOff,
							startCursor:   cursor,
						})
					}
				}
				for i, szU32 := range trun.sizes {
					sz := int(szU32)
					if sz < 0 || sz > mdat.end-cursor {
						break
					}
					pkt := bytes[cursor : cursor+sz]
					if RepairAlacSampleInPlace(pkt, cfg) {
						repaired++
					}
					if dec != nil {
						nSamples, hitFFmpegBug, err := dec.ValidatePacketStrict(pkt)
						if err != nil || hitFFmpegBug {
							sizeOff := trun.sizeOffs[i]
							if sizeOff < 0 && len(trun.sizes) == 1 && tfhdDefSizeOff >= 0 {
								sizeOff = tfhdDefSizeOff
							}
							if sizeOff >= 0 {
								if err == nil {
									nSamples, err = dec.DecodePacket(pkt, nil)
								}
								if err != nil {
									expectedSamples := int(trun.durs[i])
									if expectedSamples <= 0 || expectedSamples > int(cfg.MaxBlock) {
										expectedSamples = int(cfg.MaxBlock)
									}
									nSamples = dec.DecodePacketTolerant(pkt, expectedSamples)
								}
								if newPkt := EncodeAlacEscapePacket(cfg, dec.channelBuf, nSamples); len(newPkt) > 0 {
									reps = append(reps, alacSampleReplacement{
										start:   cursor,
										end:     cursor + sz,
										sizeOff: sizeOff,
										data:    newPkt,
									})
									if uint32(len(newPkt)) > maxPktSz {
										maxPktSz = uint32(len(newPkt))
									}
									repaired++
								}
							}
						}
					}
					cursor += sz
				}
				mdatCursor = cursor
			}
		}
		pos = child.end
	}

	if len(reps) == 0 {
		return nil, repaired, maxPktSz
	}
	return &alacMoofMdatPatch{
		moof:        moof,
		mdat:        mdat,
		reps:        reps,
		trunOffsets: trunOffsets,
	}, repaired, maxPktSz
}
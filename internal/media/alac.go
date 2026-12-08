package media

import "encoding/binary"

type AlacConfig struct {
	MaxBlock    uint32
	BitDepth    uint8
	Channels    int
	SampleRate  uint32
	MagicCookie []byte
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
										MaxBlock:    binary.BigEndian.Uint32(cookie[0:4]),
										BitDepth:    cookie[5],
										Channels:    int(cookie[9]),
										SampleRate:  binary.BigEndian.Uint32(cookie[20:24]),
										MagicCookie: cookie,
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

func RepairAlacSampleInPlace(packet []byte, cfg *AlacConfig) bool {
	if cfg == nil || len(packet) < 4 || (cfg.Channels != 1 && cfg.Channels != 2) {
		return false
	}
	tag := (packet[0] >> 5) & 7
	if (cfg.Channels == 1 && tag != 0) || (cfg.Channels == 2 && tag != 1) {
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

func RepairAlacFragmentInPlace(fragment []byte, cfg *AlacConfig) int {
	if cfg == nil || len(fragment) < 8 {
		return 0
	}
	repaired := 0
	pos := 0
	var pendingMoof boxHdr
	hasPendingMoof := false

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
				repaired += repairAlacMoofMdat(fragment, pendingMoof, b, cfg)
				hasPendingMoof = false
			}
		}
		pos = b.end
	}
	return repaired
}

func repairAlacMoofMdat(bytes []byte, moof, mdat boxHdr, cfg *AlacConfig) int {
	repaired := 0
	mdatCursor := mdat.dataStart
	pos := moof.dataStart

	for pos+8 <= moof.end {
		child, ok := readBoxHeader(bytes, pos, moof.end)
		if !ok {
			break
		}
		if child.btype == [4]byte{'t', 'r', 'a', 'f'} {
			var defaultSampleSize uint32
			var truns []cbcsTrunData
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
				}
				for _, szU32 := range trun.sizes {
					sz := int(szU32)
					if sz < 0 || sz > mdat.end-cursor {
						break
					}
					if RepairAlacSampleInPlace(bytes[cursor:cursor+sz], cfg) {
						repaired++
					}
					cursor += sz
				}
				mdatCursor = cursor
			}
		}
		pos = child.end
	}
	return repaired
}
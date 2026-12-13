package media

import (
	"context"
	"fmt"

	"github.com/AMDL-Web/amcore-go/fairplay"
)

type AudioKey struct {
	Key          []byte
	IV           []byte
	LiteTemplate []byte
	Crypt        *int
	Skip         *int
}

type LiteKeyResolver interface {
	ResolveAudioKeyFull(ctx context.Context, adamID, skdURI string) (*AudioKey, error)
}

type LiteTemplate struct {
	tmpl *fairplay.Template
}

func ParseLiteTemplate(raw []byte) (*LiteTemplate, error) {
	if len(raw) == 0 {
		return nil, nil
	}
	t, err := fairplay.ParseTemplate(raw)
	if err != nil {
		return nil, fmt.Errorf("解析 Lite 模板失败: %w", err)
	}
	return &LiteTemplate{tmpl: t}, nil
}

func resolveAudioKey(ctx context.Context, resolver KeyResolver, adamID, skdURI string) (*AudioKey, error) {
	if lr, ok := resolver.(LiteKeyResolver); ok {
		return lr.ResolveAudioKeyFull(ctx, adamID, skdURI)
	}
	k, iv, err := resolver.ResolveAudioKey(ctx, adamID, skdURI)
	if err != nil {
		return nil, err
	}
	return &AudioKey{Key: k, IV: iv}, nil
}

func decryptLiteMoofMdatPair(bytes []byte, moof, mdat boxHdr, tmpl *fairplay.Template, prot *InitProtectionInfo) {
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
					if se, ok := resolveSampleSeig(sbgpRuns, fragSeig, trackSeig, sampleIdx); ok {
						sampleEncrypted = se.isProtected != 0
					}

					if sampleEncrypted {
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
										tmpl.DecryptSample(bytes[subPos : subPos+encLen])
									}
									subPos += encLen
								}
							}
						} else if sz >= 16 {
							tmpl.DecryptSample(bytes[cursor : cursor+sz])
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

func DecryptLiteFragmentInPlace(bytes []byte, lite *LiteTemplate, totalDelta int64, forceSDI bool, prot ...InitProtectionInfo) error {
	if len(bytes) < 8 {
		return nil
	}
	var protInfo *InitProtectionInfo
	if len(prot) > 0 {
		protInfo = &prot[0]
	}
	hasTmpl := lite != nil && lite.tmpl != nil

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
				if hasTmpl {
					decryptLiteMoofMdatPair(bytes, pendingMoof, b, lite.tmpl, protInfo)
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
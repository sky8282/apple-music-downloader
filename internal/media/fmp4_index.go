package media
import (
	"os"
	"io"
	"fmt"
	"math"
	"bufio"
	"math/bits"
	"encoding/binary"	
)

type FragmentIndexEntry struct {
	MoofOffset uint64
	Size       uint32
	Duration   uint32
	BaseTime   uint64
}

type MP4DurationField struct {
	Offset  int64
	Version uint8
}

type MP4InitIndexInfo struct {
	HasMvex           bool
	MovieTimescale    uint32
	TrackID           uint32
	MediaTimescale    uint32
	DefaultSampleDur  uint32
	DefaultSampleSize uint32
	MvhdDur           *MP4DurationField
	MehdDur           *MP4DurationField
	TkhdDur           *MP4DurationField
	MdhdDur           *MP4DurationField
}

func BuildMEHD(totalMovieDuration uint64) []byte {
	buf := make([]byte, 20)
	binary.BigEndian.PutUint32(buf[0:4], 20)
	copy(buf[4:8], "mehd")
	buf[8] = 1
	binary.BigEndian.PutUint64(buf[12:20], totalMovieDuration)
	return buf
}

func BuildGlobalSIDX(trackID, timescale uint32, earliestPTS, firstOffset uint64, frags []FragmentIndexEntry) []byte {
	size := 40 + 12*len(frags)
	buf := make([]byte, size)

	binary.BigEndian.PutUint32(buf[0:4], uint32(size))
	copy(buf[4:8], "sidx")
	buf[8] = 1
	binary.BigEndian.PutUint32(buf[12:16], trackID)
	binary.BigEndian.PutUint32(buf[16:20], timescale)
	binary.BigEndian.PutUint64(buf[20:28], earliestPTS)
	binary.BigEndian.PutUint64(buf[28:36], firstOffset)
	binary.BigEndian.PutUint16(buf[38:40], uint16(len(frags)))

	off := 40
	for _, f := range frags {
		binary.BigEndian.PutUint32(buf[off:off+4], f.Size&0x7FFFFFFF)
		binary.BigEndian.PutUint32(buf[off+4:off+8], f.Duration)
		binary.BigEndian.PutUint32(buf[off+8:off+12], (1<<31)|(1<<28))
		off += 12
	}
	return buf
}

func BuildMFRA(trackID uint32, frags []FragmentIndexEntry) []byte {
	tfraSize := 24 + 19*len(frags)
	mfroSize := 16
	mfraSize := 8 + tfraSize + mfroSize

	buf := make([]byte, mfraSize)
	binary.BigEndian.PutUint32(buf[0:4], uint32(mfraSize))
	copy(buf[4:8], "mfra")

	off := 8
	binary.BigEndian.PutUint32(buf[off:off+4], uint32(tfraSize))
	copy(buf[off+4:off+8], "tfra")
	buf[off+8] = 1
	binary.BigEndian.PutUint32(buf[off+12:off+16], trackID)
	binary.BigEndian.PutUint32(buf[off+20:off+24], uint32(len(frags)))
	off += 24

	for _, f := range frags {
		binary.BigEndian.PutUint64(buf[off:off+8], f.BaseTime)
		binary.BigEndian.PutUint64(buf[off+8:off+16], f.MoofOffset)
		buf[off+16] = 1
		buf[off+17] = 1
		buf[off+18] = 1
		off += 19
	}

	binary.BigEndian.PutUint32(buf[off:off+4], uint32(mfroSize))
	copy(buf[off+4:off+8], "mfro")
	binary.BigEndian.PutUint32(buf[off+12:off+16], uint32(mfraSize))
	return buf
}

func BuildFreeBox(size int) []byte {
	if size < 8 {
		return nil
	}
	buf := make([]byte, size)
	binary.BigEndian.PutUint32(buf[0:4], uint32(size))
	copy(buf[4:8], "free")
	return buf
}

func ExtractInitIndexInfo(initBytes []byte) MP4InitIndexInfo {
	var info MP4InitIndexInfo
	topBoxes := readChildBoxes(initBytes, 0, len(initBytes))
	moov, ok := findBox(topBoxes, [4]byte{'m', 'o', 'o', 'v'})
	if !ok {
		return info
	}
	moovChildren := readChildBoxes(initBytes, moov.dataStart, moov.end)

	if mvhd, ok := findBox(moovChildren, [4]byte{'m', 'v', 'h', 'd'}); ok && mvhd.dataStart < mvhd.end {
		ver := initBytes[mvhd.dataStart]
		tsOff, durOff, durLen := mvhd.dataStart+12, mvhd.dataStart+16, 4
		if ver == 1 {
			tsOff, durOff, durLen = mvhd.dataStart+20, mvhd.dataStart+24, 8
		}
		if tsOff+4 <= mvhd.end {
			info.MovieTimescale = readU32(initBytes, tsOff)
		}
		if durOff+durLen <= mvhd.end {
			info.MvhdDur = &MP4DurationField{Offset: int64(durOff), Version: ver}
		}
	}

	type trakInfo struct {
		isAudio   bool
		trackID   uint32
		timescale uint32
		tkhdDur   *MP4DurationField
		mdhdDur   *MP4DurationField
	}
	var chosen *trakInfo
	for _, trak := range moovChildren {
		if trak.btype != [4]byte{'t', 'r', 'a', 'k'} {
			continue
		}
		ti := &trakInfo{}
		trakChildren := readChildBoxes(initBytes, trak.dataStart, trak.end)
		if tkhd, ok := findBox(trakChildren, [4]byte{'t', 'k', 'h', 'd'}); ok && tkhd.dataStart < tkhd.end {
			ver := initBytes[tkhd.dataStart]
			idOff, durOff, durLen := tkhd.dataStart+12, tkhd.dataStart+20, 4
			if ver == 1 {
				idOff, durOff, durLen = tkhd.dataStart+20, tkhd.dataStart+28, 8
			}
			if idOff+4 <= tkhd.end {
				ti.trackID = readU32(initBytes, idOff)
			}
			if durOff+durLen <= tkhd.end {
				ti.tkhdDur = &MP4DurationField{Offset: int64(durOff), Version: ver}
			}
		}
		if mdia, ok := findBox(trakChildren, [4]byte{'m', 'd', 'i', 'a'}); ok {
			mdiaChildren := readChildBoxes(initBytes, mdia.dataStart, mdia.end)
			if hdlr, ok := findBox(mdiaChildren, [4]byte{'h', 'd', 'l', 'r'}); ok && hdlr.dataStart+12 <= hdlr.end {
				if string(initBytes[hdlr.dataStart+8:hdlr.dataStart+12]) == "soun" {
					ti.isAudio = true
				}
			}
			if mdhd, ok := findBox(mdiaChildren, [4]byte{'m', 'd', 'h', 'd'}); ok && mdhd.dataStart < mdhd.end {
				ver := initBytes[mdhd.dataStart]
				tsOff, durOff, durLen := mdhd.dataStart+12, mdhd.dataStart+16, 4
				if ver == 1 {
					tsOff, durOff, durLen = mdhd.dataStart+20, mdhd.dataStart+24, 8
				}
				if tsOff+4 <= mdhd.end {
					ti.timescale = readU32(initBytes, tsOff)
				}
				if durOff+durLen <= mdhd.end {
					ti.mdhdDur = &MP4DurationField{Offset: int64(durOff), Version: ver}
				}
			}
		}
		if chosen == nil || (ti.isAudio && !chosen.isAudio) {
			chosen = ti
		}
	}

	if chosen != nil {
		info.TrackID = chosen.trackID
		info.MediaTimescale = chosen.timescale
		info.TkhdDur = chosen.tkhdDur
		info.MdhdDur = chosen.mdhdDur
	}
	if info.MovieTimescale == 0 {
		info.MovieTimescale = 1000
	}
	if info.TrackID == 0 {
		info.TrackID = 1
	}
	if info.MediaTimescale == 0 {
		info.MediaTimescale = info.MovieTimescale
	}

	if mvex, ok := findBox(moovChildren, [4]byte{'m', 'v', 'e', 'x'}); ok {
		info.HasMvex = true
		for _, child := range readChildBoxes(initBytes, mvex.dataStart, mvex.end) {
			switch child.btype {
			case [4]byte{'m', 'e', 'h', 'd'}:
				if child.dataStart+4 <= child.end {
					ver := initBytes[child.dataStart]
					durLen := 4
					if ver == 1 {
						durLen = 8
					}
					if child.dataStart+4+durLen <= child.end {
						info.MehdDur = &MP4DurationField{Offset: int64(child.dataStart + 4), Version: ver}
					}
				}
			case [4]byte{'t', 'r', 'e', 'x'}:
				if child.dataStart+20 <= child.end {
					tid := readU32(initBytes, child.dataStart+4)
					if tid == info.TrackID || info.DefaultSampleDur == 0 {
						info.DefaultSampleDur = readU32(initBytes, child.dataStart+12)
						info.DefaultSampleSize = readU32(initBytes, child.dataStart+16)
					}
				}
			}
		}
	}

	return info
}

func scaleDurationU64(val, fromTS, toTS uint64) uint64 {
	if val == 0 || fromTS == 0 || toTS == 0 || fromTS == toTS {
		return val
	}
	hi, lo := bits.Mul64(val, toTS)
	lo2, carry := bits.Add64(lo, fromTS/2, 0)
	hi2 := hi + carry
	if hi2 >= fromTS {
		if hi >= fromTS {
			return math.MaxUint64
		}
		q, _ := bits.Div64(hi, lo, fromTS)
		return q
	}
	q, _ := bits.Div64(hi2, lo2, fromTS)
	return q
}

func writeDurationFieldAt(f *os.File, field *MP4DurationField, val uint64) error {
	if field == nil {
		return nil
	}
	if field.Version == 1 {
		var buf [8]byte
		binary.BigEndian.PutUint64(buf[:], val)
		_, err := f.WriteAt(buf[:], field.Offset)
		return err
	}
	if val > math.MaxUint32 {
		val = math.MaxUint32
	}
	var buf [4]byte
	binary.BigEndian.PutUint32(buf[:], uint32(val))
	_, err := f.WriteAt(buf[:], field.Offset)
	return err
}

func PatchInitDurationsAt(f *os.File, info MP4InitIndexInfo, totalMediaDur uint64) error {
	if totalMediaDur == 0 {
		return nil
	}
	totalMovieDur := scaleDurationU64(totalMediaDur, uint64(info.MediaTimescale), uint64(info.MovieTimescale))
	if err := writeDurationFieldAt(f, info.MvhdDur, totalMovieDur); err != nil {
		return err
	}
	if err := writeDurationFieldAt(f, info.MehdDur, totalMovieDur); err != nil {
		return err
	}
	if err := writeDurationFieldAt(f, info.TkhdDur, totalMovieDur); err != nil {
		return err
	}
	if err := writeDurationFieldAt(f, info.MdhdDur, totalMediaDur); err != nil {
		return err
	}
	return nil
}

func NormalizeAndIndexMoofMdat(
	moofBytes []byte,
	mdatBytes []byte,
	moofOffset uint64,
	seqNum uint32,
	expectedBaseTime uint64,
	hasExpectedBaseTime bool,
	initInfo MP4InitIndexInfo,
	extraDelta int64,
) (FragmentIndexEntry, error) {
	moofHdr, ok := readBoxHeader(moofBytes, 0, len(moofBytes))
	if !ok {
		return FragmentIndexEntry{}, fmt.Errorf("无效的 moof 头")
	}
	mdatHdr, ok := readBoxHeader(mdatBytes, 0, len(mdatBytes))
	if !ok {
		return FragmentIndexEntry{}, fmt.Errorf("无效的 mdat 头")
	}

	moofLen := len(moofBytes)
	mdatLen := len(mdatBytes)
	mdatHdrLen := mdatHdr.dataStart - mdatHdr.start
	expectedRelDataOff := int32(moofLen + mdatHdrLen)
	mdatPayloadAbs := moofOffset + uint64(moofLen+mdatHdrLen)
	mdatEndAbs := moofOffset + uint64(moofLen+mdatLen)

	var (
		recorded       bool
		fragDur        uint64
		fragBaseTime   uint64
		hasPrimaryTraf bool
	)

	for _, child := range readChildBoxes(moofBytes, moofHdr.dataStart, moofHdr.end) {
		switch child.btype {
		case [4]byte{'m', 'f', 'h', 'd'}:
			if child.dataStart+8 <= child.end {
				if readU32(moofBytes, child.dataStart+4) != seqNum {
					binary.BigEndian.PutUint32(moofBytes[child.dataStart+4:child.dataStart+8], seqNum)
				}
			}

		case [4]byte{'t', 'r', 'a', 'f'}:
			var (
				trackID           uint32
				hasBaseDataOffset bool
				baseDataOffsetOff int
				baseDataOffset    uint64
				defSampleDur      = initInfo.DefaultSampleDur
				hasTfdt           bool
				tfdtVer           uint8
				tfdtOff           int
				tfdtBaseTime      uint64
				hasFirstTrunOff   bool
				firstTrunOffPos   int
				firstTrunDataOff  int32
				trafDur           uint64
			)

			for _, tb := range readChildBoxes(moofBytes, child.dataStart, child.end) {
				switch tb.btype {
				case [4]byte{'t', 'f', 'h', 'd'}:
					if tb.dataStart+8 <= tb.end {
						flags := readU32(moofBytes, tb.dataStart) & 0x00ffffff
						trackID = readU32(moofBytes, tb.dataStart+4)
						c := tb.dataStart + 8
						if (flags & 0x000001) != 0 {
							if c+8 <= tb.end {
								hasBaseDataOffset = true
								baseDataOffsetOff = c
								baseDataOffset = readU64(moofBytes, c)
							}
							c += 8
						}
						if (flags & 0x000002) != 0 {
							c += 4
						}
						if (flags & 0x000008) != 0 {
							if c+4 <= tb.end {
								defSampleDur = readU32(moofBytes, c)
							}
							c += 4
						}
					}

				case [4]byte{'t', 'f', 'd', 't'}:
					if tb.dataStart+4 <= tb.end {
						ver := moofBytes[tb.dataStart]
						if ver == 1 && tb.dataStart+12 <= tb.end {
							hasTfdt = true
							tfdtVer = 1
							tfdtOff = tb.dataStart + 4
							tfdtBaseTime = readU64(moofBytes, tfdtOff)
						} else if ver == 0 && tb.dataStart+8 <= tb.end {
							hasTfdt = true
							tfdtVer = 0
							tfdtOff = tb.dataStart + 4
							tfdtBaseTime = uint64(readU32(moofBytes, tfdtOff))
						}
					}

				case [4]byte{'t', 'r', 'u', 'n'}:
					if tb.dataStart+8 <= tb.end {
						flags := readU32(moofBytes, tb.dataStart) & 0x00ffffff
						count := readU32(moofBytes, tb.dataStart+4)
						c := tb.dataStart + 8
						if (flags & 0x000001) != 0 {
							if c+4 <= tb.end && !hasFirstTrunOff {
								hasFirstTrunOff = true
								firstTrunOffPos = c
								firstTrunDataOff = readI32(moofBytes, c)
							}
							c += 4
						}
						if (flags & 0x000004) != 0 {
							c += 4
						}
						hasDur := (flags & 0x000100) != 0
						hasSize := (flags & 0x000200) != 0
						hasFlags := (flags & 0x000400) != 0
						hasCto := (flags & 0x000800) != 0

						if !hasDur {
							trafDur += uint64(count) * uint64(defSampleDur)
						} else {
							for i := uint32(0); i < count; i++ {
								if c+4 > tb.end {
									break
								}
								trafDur += uint64(readU32(moofBytes, c))
								c += 4
								if hasSize {
									c += 4
								}
								if hasFlags {
									c += 4
								}
								if hasCto {
									c += 4
								}
							}
						}
					}
				}
			}

			if hasBaseDataOffset {
				if hasFirstTrunOff && int(firstTrunDataOff) >= moofLen+mdatHdrLen && int(firstTrunDataOff) <= moofLen+mdatLen {
					binary.BigEndian.PutUint64(moofBytes[baseDataOffsetOff:baseDataOffsetOff+8], moofOffset)
				} else {
					shifted := int64(baseDataOffset) + extraDelta
					sampleAbs := shifted
					if hasFirstTrunOff {
						sampleAbs += int64(firstTrunDataOff)
					}
					if shifted >= 0 && uint64(sampleAbs) >= mdatPayloadAbs && uint64(sampleAbs) <= mdatEndAbs {
						binary.BigEndian.PutUint64(moofBytes[baseDataOffsetOff:baseDataOffsetOff+8], uint64(shifted))
					} else if hasFirstTrunOff {
						binary.BigEndian.PutUint64(moofBytes[baseDataOffsetOff:baseDataOffsetOff+8], moofOffset)
						binary.BigEndian.PutUint32(moofBytes[firstTrunOffPos:firstTrunOffPos+4], uint32(expectedRelDataOff))
					} else {
						binary.BigEndian.PutUint64(moofBytes[baseDataOffsetOff:baseDataOffsetOff+8], mdatPayloadAbs)
					}
				}
			} else if hasFirstTrunOff {
				if int(firstTrunDataOff) < moofLen+mdatHdrLen || int(firstTrunDataOff) > moofLen+mdatLen {
					binary.BigEndian.PutUint32(moofBytes[firstTrunOffPos:firstTrunOffPos+4], uint32(expectedRelDataOff))
				}
			}

			isPrimary := (trackID == initInfo.TrackID) || (!hasPrimaryTraf && !recorded)
			if isPrimary {
				if trackID == initInfo.TrackID {
					hasPrimaryTraf = true
				}
				baseTime := tfdtBaseTime
				if hasExpectedBaseTime {
					if hasTfdt && tfdtBaseTime != expectedBaseTime {
						if tfdtVer == 1 {
							binary.BigEndian.PutUint64(moofBytes[tfdtOff:tfdtOff+8], expectedBaseTime)
							baseTime = expectedBaseTime
						} else if expectedBaseTime <= math.MaxUint32 {
							binary.BigEndian.PutUint32(moofBytes[tfdtOff:tfdtOff+4], uint32(expectedBaseTime))
							baseTime = expectedBaseTime
						}
					} else if !hasTfdt {
						baseTime = expectedBaseTime
					}
				} else if !hasTfdt {
					baseTime = 0
				}

				fragBaseTime = baseTime
				fragDur = trafDur
				recorded = true
			}
		}
	}

	return FragmentIndexEntry{
		MoofOffset: moofOffset,
		Size:       uint32(moofLen + mdatLen),
		Duration:   uint32(fragDur),
		BaseTime:   fragBaseTime,
	}, nil
}

func rewriteIndexedFmp4WithExactSIDX(
	filePath string,
	sidxSlotOffset int64,
	sidxReserveSize int,
	initInfo MP4InitIndexInfo,
	earliestPTS uint64,
	frags []FragmentIndexEntry,
) (int64, error) {
	sidxSize := 40 + 12*len(frags)
	delta := int64(sidxSize) - int64(sidxReserveSize)

	updatedFrags := make([]FragmentIndexEntry, len(frags))
	for i, f := range frags {
		f.MoofOffset = uint64(int64(f.MoofOffset) + delta)
		updatedFrags[i] = f
	}
	sidxBuf := BuildGlobalSIDX(initInfo.TrackID, initInfo.MediaTimescale, earliestPTS, 0, updatedFrags)
	mfraBuf := BuildMFRA(initInfo.TrackID, updatedFrags)

	inFile, err := os.Open(filePath)
	if err != nil {
		return 0, err
	}
	tmpPath := filePath + ".sidx.tmp"
	outFile, err := os.Create(tmpPath)
	if err != nil {
		_ = inFile.Close()
		return 0, err
	}
	cleanup := func() {
		_ = outFile.Close()
		_ = inFile.Close()
		_ = os.Remove(tmpPath)
	}

	bw := bufio.NewWriterSize(outFile, 1<<20)
	var totalWritten int64

	n, err := io.CopyN(bw, inFile, sidxSlotOffset)
	if err != nil {
		cleanup()
		return 0, err
	}
	totalWritten += n

	if _, err := bw.Write(sidxBuf); err != nil {
		cleanup()
		return 0, err
	}
	totalWritten += int64(len(sidxBuf))

	for i, f := range frags {
		origOff := int64(f.MoofOffset)
		if _, err := inFile.Seek(origOff, io.SeekStart); err != nil {
			cleanup()
			return 0, err
		}
		var hdr16 [16]byte
		headRead := 16
		if int(f.Size) < headRead {
			headRead = int(f.Size)
		}
		if _, err := io.ReadFull(inFile, hdr16[:headRead]); err != nil {
			cleanup()
			return 0, err
		}
		moofSize := int64(readU32(hdr16[:], 0))
		if moofSize == 1 && headRead >= 16 {
			moofSize = int64(readU64(hdr16[:], 8))
		}
		if moofSize < 8 || moofSize > int64(f.Size) {
			cleanup()
			return 0, fmt.Errorf("重写 sidx 时分片 %d moof 长度异常: %d", i, moofSize)
		}

		moofBuf := make([]byte, moofSize)
		copy(moofBuf, hdr16[:headRead])
		if moofSize > int64(headRead) {
			if _, err := io.ReadFull(inFile, moofBuf[headRead:]); err != nil {
				cleanup()
				return 0, err
			}
		}
		if moofHdr, ok := readBoxHeader(moofBuf, 0, len(moofBuf)); ok {
			patchMoofTFHD(moofBuf, moofHdr, delta, false)
		}
		if _, err := bw.Write(moofBuf); err != nil {
			cleanup()
			return 0, err
		}
		totalWritten += moofSize

		remMdat := int64(f.Size) - moofSize
		if remMdat > 0 {
			copied, err := io.CopyN(bw, inFile, remMdat)
			if err != nil {
				cleanup()
				return 0, err
			}
			totalWritten += copied
		}
	}

	if _, err := bw.Write(mfraBuf); err != nil {
		cleanup()
		return 0, err
	}
	totalWritten += int64(len(mfraBuf))

	if err := bw.Flush(); err != nil {
		cleanup()
		return 0, err
	}
	if err := outFile.Close(); err != nil {
		_ = inFile.Close()
		_ = os.Remove(tmpPath)
		return 0, err
	}
	_ = inFile.Close()

	if err := os.Rename(tmpPath, filePath); err != nil {
		_ = os.Remove(tmpPath)
		return 0, err
	}
	return totalWritten, nil
}
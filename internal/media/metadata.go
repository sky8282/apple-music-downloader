package media

import (
	"bytes"
	"encoding/binary"
	"sort"
)

type MP4Metadata struct {
	Title            string
	Artist           string
	AlbumArtist      string
	Composer         string
	Work             string
	Grouping         string
	Movement         string
	Album            string
	Genre            string
	ReleaseDate      string
	Year             string
	Copyright        string
	Comment          string
	Description      string
	Lyrics           string
	RecordLabel      string
	AudioLocale      string
	Codec            string
	Mixer            string
	ISRC             string
	UPC              string
	TrackNumber      uint16
	TotalTracks      uint16
	DiscNumber       uint16
	TotalDiscs       uint16
	Rating           uint8
	Explicit         bool
	DurationInMillis uint64
	MediaType        uint8
	HDVideo          uint8
}

func buildTagAtom(atomType [4]byte, data []byte, dataType uint32) []byte {
	size := 24 + len(data)
	b := make([]byte, size)
	binary.BigEndian.PutUint32(b[0:4], uint32(size))
	copy(b[4:8], atomType[:])
	binary.BigEndian.PutUint32(b[8:12], uint32(16+len(data)))
	copy(b[12:16], "data")
	binary.BigEndian.PutUint32(b[16:20], dataType)
	binary.BigEndian.PutUint32(b[20:24], 0)
	copy(b[24:], data)
	return b
}

func buildFreeformAtom(name, value, mean string) []byte {
	if mean == "" {
		mean = "com.apple.iTunes"
	}
	meanBytes := []byte(mean)
	nameBytes := []byte(name)
	valBytes := []byte(value)

	meanSize := 12 + len(meanBytes)
	nameSize := 12 + len(nameBytes)
	dataSize := 16 + len(valBytes)
	totalSize := 8 + meanSize + nameSize + dataSize

	buf := make([]byte, totalSize)
	p := 0
	binary.BigEndian.PutUint32(buf[p:p+4], uint32(totalSize))
	copy(buf[p+4:p+8], "----")
	p += 8

	binary.BigEndian.PutUint32(buf[p:p+4], uint32(meanSize))
	copy(buf[p+4:p+8], "mean")
	binary.BigEndian.PutUint32(buf[p+8:p+12], 0)
	copy(buf[p+12:p+meanSize], meanBytes)
	p += meanSize

	binary.BigEndian.PutUint32(buf[p:p+4], uint32(nameSize))
	copy(buf[p+4:p+8], "name")
	binary.BigEndian.PutUint32(buf[p+8:p+12], 0)
	copy(buf[p+12:p+nameSize], nameBytes)
	p += nameSize

	binary.BigEndian.PutUint32(buf[p:p+4], uint32(dataSize))
	copy(buf[p+4:p+8], "data")
	binary.BigEndian.PutUint32(buf[p+8:p+12], 1)
	binary.BigEndian.PutUint32(buf[p+12:p+16], 0)
	copy(buf[p+16:p+dataSize], valBytes)
	return buf
}

func BuildIlstPayload(meta MP4Metadata, coverBuf []byte) []byte {
	atoms := buildMetadataAtoms(meta, coverBuf)
	total := 0
	for _, a := range atoms {
		total += len(a)
	}
	out := make([]byte, 0, total)
	for _, a := range atoms {
		out = append(out, a...)
	}
	return out
}

func buildMetadataAtoms(meta MP4Metadata, coverBuf []byte) [][]byte {
	var atoms [][]byte
	if meta.Title != "" {
		atoms = append(atoms, buildTagAtom([4]byte{0xA9, 'n', 'a', 'm'}, []byte(meta.Title), 1))
	}
	if meta.Artist != "" {
		atoms = append(atoms, buildTagAtom([4]byte{0xA9, 'A', 'R', 'T'}, []byte(meta.Artist), 1))
	}
	if meta.AlbumArtist != "" {
		atoms = append(atoms, buildTagAtom([4]byte{'a', 'A', 'R', 'T'}, []byte(meta.AlbumArtist), 1))
	}
	if meta.Composer != "" {
		atoms = append(atoms, buildTagAtom([4]byte{0xA9, 'w', 'r', 't'}, []byte(meta.Composer), 1))
	}
	if meta.Work != "" {
		atoms = append(atoms, buildTagAtom([4]byte{0xA9, 'w', 'r', 'k'}, []byte(meta.Work), 1))
	}
	if meta.Grouping != "" {
		atoms = append(atoms, buildTagAtom([4]byte{0xA9, 'g', 'r', 'p'}, []byte(meta.Grouping), 1))
	}
	if meta.Movement != "" {
		atoms = append(atoms, buildTagAtom([4]byte{0xA9, 'm', 'v', 'n'}, []byte(meta.Movement), 1))
	}
	if meta.Album != "" {
		atoms = append(atoms, buildTagAtom([4]byte{0xA9, 'a', 'l', 'b'}, []byte(meta.Album), 1))
	}
	if meta.Genre != "" {
		atoms = append(atoms, buildTagAtom([4]byte{0xA9, 'g', 'e', 'n'}, []byte(meta.Genre), 1))
	}
	dateVal := meta.ReleaseDate
	if dateVal == "" {
		dateVal = meta.Year
	}
	if dateVal != "" {
		atoms = append(atoms, buildTagAtom([4]byte{0xA9, 'd', 'a', 'y'}, []byte(dateVal), 1))
	}
	if meta.Copyright != "" {
		atoms = append(atoms, buildTagAtom([4]byte{'c', 'p', 'r', 't'}, []byte(meta.Copyright), 1))
	}
	cmtVal := meta.Comment
	if cmtVal == "" {
		cmtVal = meta.Description
	}
	if cmtVal != "" {
		atoms = append(atoms, buildTagAtom([4]byte{0xA9, 'c', 'm', 't'}, []byte(cmtVal), 1))
	}
	if meta.Description != "" {
		shortDesc := meta.Description
		if runes := []rune(shortDesc); len(runes) > 255 {
			shortDesc = string(runes[:255])
		}
		atoms = append(atoms, buildTagAtom([4]byte{'d', 'e', 's', 'c'}, []byte(shortDesc), 1))
		atoms = append(atoms, buildTagAtom([4]byte{'l', 'd', 'e', 's'}, []byte(meta.Description), 1))
	}
	if meta.Lyrics != "" {
		atoms = append(atoms, buildTagAtom([4]byte{0xA9, 'l', 'y', 'r'}, []byte(meta.Lyrics), 1))
	}
	if meta.RecordLabel != "" {
		atoms = append(atoms, buildFreeformAtom("recordLabel", meta.RecordLabel, "com.apple.iTunes"))
	}
	if meta.AudioLocale != "" {
		atoms = append(atoms, buildFreeformAtom("audioLocale", meta.AudioLocale, "com.apple.iTunes"))
	}
	if meta.Codec != "" {
		atoms = append(atoms, buildFreeformAtom("codec", meta.Codec, "com.apple.iTunes"))
	}
	if meta.Mixer != "" {
		atoms = append(atoms, buildFreeformAtom("mixer", meta.Mixer, "com.apple.iTunes"))
	}
	if meta.TrackNumber > 0 || meta.TotalTracks > 0 {
		tU8 := make([]byte, 8)
		binary.BigEndian.PutUint16(tU8[2:4], meta.TrackNumber)
		binary.BigEndian.PutUint16(tU8[4:6], meta.TotalTracks)
		atoms = append(atoms, buildTagAtom([4]byte{'t', 'r', 'k', 'n'}, tU8, 0))
	}
	if meta.DiscNumber > 0 || meta.TotalDiscs > 0 {
		dU8 := make([]byte, 6)
		binary.BigEndian.PutUint16(dU8[2:4], meta.DiscNumber)
		binary.BigEndian.PutUint16(dU8[4:6], meta.TotalDiscs)
		atoms = append(atoms, buildTagAtom([4]byte{'d', 'i', 's', 'k'}, dU8, 0))
	}
	if len(coverBuf) > 0 {
		dataType := uint32(13)
		if len(coverBuf) >= 2 && coverBuf[0] == 0x89 && coverBuf[1] == 0x50 {
			dataType = 14
		}
		atoms = append(atoms, buildTagAtom([4]byte{'c', 'o', 'v', 'r'}, coverBuf, dataType))
	}
	if meta.ISRC != "" {
		atoms = append(atoms, buildFreeformAtom("ISRC", meta.ISRC, "com.apple.iTunes"))
	}
	if meta.UPC != "" {
		atoms = append(atoms, buildFreeformAtom("UPC", meta.UPC, "com.apple.iTunes"))
	}
	if meta.Rating > 0 {
		atoms = append(atoms, buildTagAtom([4]byte{'r', 't', 'n', 'g'}, []byte{meta.Rating}, 21))
	}
	if meta.Explicit {
		atoms = append(atoms, buildFreeformAtom("explicit", "true", "com.apple.iTunes"))
		atoms = append(atoms, buildFreeformAtom("parentalWarning", "true", "com.apple.iTunes"))
		atoms = append(atoms, buildFreeformAtom("rtng", "1", "com.apple.iTunes"))
	}
	if meta.MediaType > 0 {
		atoms = append(atoms, buildTagAtom([4]byte{'s', 't', 'i', 'k'}, []byte{meta.MediaType}, 21))
	}
	if meta.HDVideo > 0 {
		atoms = append(atoms, buildTagAtom([4]byte{'h', 'd', 'v', 'd'}, []byte{meta.HDVideo}, 21))
	}
	return atoms
}

func readChildBoxes(b []byte, start, end int) []boxHdr {
	var list []boxHdr
	pos := start
	for pos+8 <= end {
		box, ok := readBoxHeader(b, pos, end)
		if !ok {
			break
		}
		list = append(list, box)
		pos = box.end
	}
	return list
}

func findBox(list []boxHdr, kind [4]byte) (boxHdr, bool) {
	for _, b := range list {
		if b.btype == kind {
			return b, true
		}
	}
	return boxHdr{}, false
}

type removeRegion struct {
	start int
	end   int
}

func writeBoxSize(u8 []byte, b boxHdr, newSize int) {
	if b.dataStart-b.start == 16 {
		binary.BigEndian.PutUint64(u8[b.start+8:b.start+16], uint64(newSize))
	} else {
		binary.BigEndian.PutUint32(u8[b.start:b.start+4], uint32(newSize))
	}
}

func sampleEntryChildOffset(u8 []byte, entry boxHdr, isVideo bool) int {
	if isVideo {
		return 78
	}
	if entry.dataStart+10 <= entry.end {
		ver := readU16(u8, entry.dataStart+8)
		if ver == 1 {
			return 44
		}
		if ver == 2 {
			return 64
		}
	}
	return 28
}

func collectEntryFreeRegions(u8 []byte, entry boxHdr, isVideo bool) ([]removeRegion, int) {
	childOff := sampleEntryChildOffset(u8, entry, isVideo)
	start := entry.dataStart + childOff
	if start >= entry.end {
		return nil, 0
	}
	children := readChildBoxes(u8, start, entry.end)
	if len(children) == 0 || children[len(children)-1].end != entry.end {
		return nil, 0
	}
	var regs []removeRegion
	removed := 0
	for _, c := range children {
		if c.btype == [4]byte{'f', 'r', 'e', 'e'} {
			regs = append(regs, removeRegion{start: c.start, end: c.end})
			removed += c.end - c.start
		}
	}
	return regs, removed
}

func shiftChunkOffsetsInPlace(u8 []byte, start, end int, threshold int64, delta int64) {
	for _, b := range readChildBoxes(u8, start, end) {
		switch b.btype {
		case [4]byte{'m', 'o', 'o', 'v'},
			[4]byte{'t', 'r', 'a', 'k'},
			[4]byte{'m', 'd', 'i', 'a'},
			[4]byte{'m', 'i', 'n', 'f'},
			[4]byte{'s', 't', 'b', 'l'}:
			shiftChunkOffsetsInPlace(u8, b.dataStart, b.end, threshold, delta)
		case [4]byte{'s', 't', 'c', 'o'}:
			if b.dataStart+8 <= b.end {
				count := int(readU32(u8, b.dataStart+4))
				for i := 0; i < count; i++ {
					offPos := b.dataStart + 8 + i*4
					if offPos+4 <= b.end {
						oldVal := int64(readU32(u8, offPos))
						if oldVal >= threshold {
							binary.BigEndian.PutUint32(u8[offPos:offPos+4], uint32(oldVal+delta))
						}
					}
				}
			}
		case [4]byte{'c', 'o', '6', '4'}:
			if b.dataStart+8 <= b.end {
				count := int(readU32(u8, b.dataStart+4))
				for i := 0; i < count; i++ {
					offPos := b.dataStart + 8 + i*8
					if offPos+8 <= b.end {
						oldVal := int64(readU64(u8, offPos))
						if oldVal >= threshold {
							binary.BigEndian.PutUint64(u8[offPos:offPos+8], uint64(oldVal+delta))
						}
					}
				}
			}
		}
	}
}

func rewriteAudioFtyp(u8 []byte, topBoxes, moovBoxes []boxHdr) ([]byte, int, int, bool) {
	ftyp, ok := findBox(topBoxes, [4]byte{'f', 't', 'y', 'p'})
	if !ok || ftyp.dataStart+8 > ftyp.end {
		return u8, 0, 0, false
	}
	hasAudio := false
	hasVideo := false
	for _, trak := range moovBoxes {
		if trak.btype != [4]byte{'t', 'r', 'a', 'k'} {
			continue
		}
		mdia, ok := findBox(readChildBoxes(u8, trak.dataStart, trak.end), [4]byte{'m', 'd', 'i', 'a'})
		if !ok {
			continue
		}
		hdlr, ok := findBox(readChildBoxes(u8, mdia.dataStart, mdia.end), [4]byte{'h', 'd', 'l', 'r'})
		if !ok || hdlr.dataStart+12 > hdlr.end {
			continue
		}
		switch string(u8[hdlr.dataStart+8 : hdlr.dataStart+12]) {
		case "soun":
			hasAudio = true
		case "vide":
			hasVideo = true
		}
	}
	if !hasAudio || hasVideo {
		return u8, 0, 0, false
	}

	newFtyp := []byte{
		0, 0, 0, 36,
		'f', 't', 'y', 'p',
		'M', '4', 'A', ' ',
		0, 0, 0, 1,
		'M', '4', 'A', ' ',
		'm', 'p', '4', '2',
		'i', 's', 'o', 'm',
		'i', 's', 'o', '5',
		'i', 's', 'o', '6',
	}
	if bytes.Equal(u8[ftyp.start:ftyp.end], newFtyp) {
		return u8, 0, 0, false
	}

	delta := len(newFtyp) - (ftyp.end - ftyp.start)
	out := make([]byte, 0, len(u8)+delta)
	out = append(out, u8[:ftyp.start]...)
	out = append(out, newFtyp...)
	out = append(out, u8[ftyp.end:]...)
	return out, delta, ftyp.start, true
}

func InjectMP4Tags(input []byte, meta MP4Metadata, coverBuf []byte, baseOffset int64) (out []byte, totalDelta int64, stsdMerged bool) {
	u8 := make([]byte, len(input))
	copy(u8, input)
	origLen := len(input)

	topBoxes := readChildBoxes(u8, 0, len(u8))
	moov, ok := findBox(topBoxes, [4]byte{'m', 'o', 'o', 'v'})
	if !ok {
		return u8, 0, false
	}

	moovBoxes := readChildBoxes(u8, moov.dataStart, moov.end)
	if newU8, ftypDelta, ftypStart, changed := rewriteAudioFtyp(u8, topBoxes, moovBoxes); changed {
		u8 = newU8
		if ftypDelta != 0 {
			for _, top := range readChildBoxes(u8, 0, len(u8)) {
				if top.btype == [4]byte{'m', 'o', 'o', 'f'} {
					patchMoofTFHD(u8, top, int64(ftypDelta), false)
				}
			}
			shiftChunkOffsetsInPlace(u8, 0, len(u8), baseOffset+int64(ftypStart)+1, int64(ftypDelta))
			topBoxes = readChildBoxes(u8, 0, len(u8))
			moov, ok = findBox(topBoxes, [4]byte{'m', 'o', 'o', 'v'})
			if !ok {
				return u8, int64(len(u8) - origLen), false
			}
			moovBoxes = readChildBoxes(u8, moov.dataStart, moov.end)
		}
	}

	stsdDelta := 0
	var removeRegions []removeRegion
	for _, trak := range moovBoxes {
		if trak.btype != [4]byte{'t', 'r', 'a', 'k'} {
			continue
		}
		mdia, ok := findBox(readChildBoxes(u8, trak.dataStart, trak.end), [4]byte{'m', 'd', 'i', 'a'})
		if !ok {
			continue
		}
		mdiaChildren := readChildBoxes(u8, mdia.dataStart, mdia.end)
		isAudio := false
		isVideo := false
		if hdlr, ok := findBox(mdiaChildren, [4]byte{'h', 'd', 'l', 'r'}); ok && hdlr.dataStart+12 <= hdlr.end {
			switch string(u8[hdlr.dataStart+8 : hdlr.dataStart+12]) {
			case "soun":
				isAudio = true
			case "vide":
				isVideo = true
			}
		}
		minf, ok := findBox(mdiaChildren, [4]byte{'m', 'i', 'n', 'f'})
		if !ok {
			continue
		}
		stbl, ok := findBox(readChildBoxes(u8, minf.dataStart, minf.end), [4]byte{'s', 't', 'b', 'l'})
		if !ok {
			continue
		}
		stsd, ok := findBox(readChildBoxes(u8, stbl.dataStart, stbl.end), [4]byte{'s', 't', 's', 'd'})
		if !ok || stsd.dataStart+8 > stsd.end {
			continue
		}
		entryCount := readU32(u8, stsd.dataStart+4)
		entries := readChildBoxes(u8, stsd.dataStart+8, stsd.end)
		stsdRemoved := 0
		mergedThis := false

		if entryCount > 1 && len(entries) > 1 {
			first := entries[0]
			second := entries[1]
			firstRegs, firstFree := []removeRegion(nil), 0
			secondFree := 0
			if isAudio || isVideo {
				firstRegs, firstFree = collectEntryFreeRegions(u8, first, isVideo)
				_, secondFree = collectEntryFreeRegions(u8, second, isVideo)
			}
			if first.btype == second.btype && (first.end-first.start-firstFree) == (second.end-second.start-secondFree) {
				mergedThis = true
				stsdMerged = true
				binary.BigEndian.PutUint32(u8[stsd.dataStart+4:stsd.dataStart+8], 1)
				if firstFree > 0 {
					removeRegions = append(removeRegions, firstRegs...)
					writeBoxSize(u8, first, (first.end-first.start)-firstFree)
					stsdRemoved += firstFree
				}
				removeRegions = append(removeRegions, removeRegion{start: second.start, end: stsd.end})
				stsdRemoved += stsd.end - second.start
			}
		}

		if !mergedThis && (isAudio || isVideo) {
			for _, eb := range entries {
				regs, freeSz := collectEntryFreeRegions(u8, eb, isVideo)
				if freeSz > 0 {
					removeRegions = append(removeRegions, regs...)
					writeBoxSize(u8, eb, (eb.end-eb.start)-freeSz)
					stsdRemoved += freeSz
				}
			}
		}

		if stsdRemoved > 0 {
			writeBoxSize(u8, stsd, (stsd.end-stsd.start)-stsdRemoved)
			writeBoxSize(u8, stbl, (stbl.end-stbl.start)-stsdRemoved)
			writeBoxSize(u8, minf, (minf.end-minf.start)-stsdRemoved)
			writeBoxSize(u8, mdia, (mdia.end-mdia.start)-stsdRemoved)
			writeBoxSize(u8, trak, (trak.end-trak.start)-stsdRemoved)
			stsdDelta -= stsdRemoved
		}
	}

	if stsdDelta < 0 {
		writeBoxSize(u8, moov, (moov.end-moov.start)+stsdDelta)
		newBuf := make([]byte, 0, len(u8)+stsdDelta)
		sort.Slice(removeRegions, func(i, j int) bool {
			return removeRegions[i].start < removeRegions[j].start
		})
		srcOff := 0
		for _, reg := range removeRegions {
			newBuf = append(newBuf, u8[srcOff:reg.start]...)
			srcOff = reg.end
		}
		newBuf = append(newBuf, u8[srcOff:]...)
		u8 = newBuf

		for _, top := range readChildBoxes(u8, 0, len(u8)) {
			if top.btype == [4]byte{'m', 'o', 'o', 'f'} {
				patchMoofTFHD(u8, top, int64(stsdDelta), stsdMerged)
			}
		}
		shiftChunkOffsetsInPlace(u8, 0, len(u8), baseOffset+int64(moov.start)+1, int64(stsdDelta))

		topBoxes = readChildBoxes(u8, 0, len(u8))
		moov, ok = findBox(topBoxes, [4]byte{'m', 'o', 'o', 'v'})
		if !ok {
			return u8, int64(len(u8) - origLen), stsdMerged
		}
		moovBoxes = readChildBoxes(u8, moov.dataStart, moov.end)
	}

	if mvex, ok := findBox(moovBoxes, [4]byte{'m', 'v', 'e', 'x'}); ok {
		if _, hasMehd := findBox(readChildBoxes(u8, mvex.dataStart, mvex.end), [4]byte{'m', 'e', 'h', 'd'}); !hasMehd {
			mehdBuf := BuildMEHD(0)
			mehdDelta := len(mehdBuf)
			binary.BigEndian.PutUint32(u8[mvex.start:mvex.start+4], uint32((mvex.end-mvex.start)+mehdDelta))
			binary.BigEndian.PutUint32(u8[moov.start:moov.start+4], uint32((moov.end-moov.start)+mehdDelta))
			shiftChunkOffsetsInPlace(u8, moov.dataStart, moov.end, baseOffset+int64(mvex.dataStart), int64(mehdDelta))

			newU8 := make([]byte, 0, len(u8)+mehdDelta)
			newU8 = append(newU8, u8[:mvex.dataStart]...)
			newU8 = append(newU8, mehdBuf...)
			newU8 = append(newU8, u8[mvex.dataStart:]...)
			u8 = newU8

			for _, top := range readChildBoxes(u8, 0, len(u8)) {
				if top.btype == [4]byte{'m', 'o', 'o', 'f'} {
					patchMoofTFHD(u8, top, int64(mehdDelta), false)
				}
			}

			topBoxes = readChildBoxes(u8, 0, len(u8))
			moov, ok = findBox(topBoxes, [4]byte{'m', 'o', 'o', 'v'})
			if !ok {
				return u8, int64(len(u8) - origLen), stsdMerged
			}
			moovBoxes = readChildBoxes(u8, moov.dataStart, moov.end)
		}
	}

	if meta.DurationInMillis > 0 {
		var globalTs uint32 = 1000
		if mvhd, ok := findBox(moovBoxes, [4]byte{'m', 'v', 'h', 'd'}); ok && mvhd.dataStart < mvhd.end {
			ver := u8[mvhd.dataStart]
			tsOff := mvhd.dataStart + 12
			durOff := mvhd.dataStart + 16
			if ver == 1 {
				tsOff = mvhd.dataStart + 20
				durOff = mvhd.dataStart + 24
			}
			if tsOff+4 <= mvhd.end {
				if ts := readU32(u8, tsOff); ts > 0 {
					globalTs = ts
				}
			}
			dur := (meta.DurationInMillis * uint64(globalTs)) / 1000
			if ver == 1 && durOff+8 <= mvhd.end {
				binary.BigEndian.PutUint64(u8[durOff:durOff+8], dur)
			} else if ver == 0 && durOff+4 <= mvhd.end {
				binary.BigEndian.PutUint32(u8[durOff:durOff+4], uint32(dur))
			}
		}

		if mvex, ok := findBox(moovBoxes, [4]byte{'m', 'v', 'e', 'x'}); ok {
			if mehd, ok := findBox(readChildBoxes(u8, mvex.dataStart, mvex.end), [4]byte{'m', 'e', 'h', 'd'}); ok && mehd.dataStart+4 <= mehd.end {
				ver := u8[mehd.dataStart]
				durOff := mehd.dataStart + 4
				dur := (meta.DurationInMillis * uint64(globalTs)) / 1000
				if ver == 1 && durOff+8 <= mehd.end {
					binary.BigEndian.PutUint64(u8[durOff:durOff+8], dur)
				} else if ver == 0 && durOff+4 <= mehd.end {
					binary.BigEndian.PutUint32(u8[durOff:durOff+4], uint32(dur))
				}
			}
		}

		for _, trak := range moovBoxes {
			if trak.btype != [4]byte{'t', 'r', 'a', 'k'} {
				continue
			}
			trakChildren := readChildBoxes(u8, trak.dataStart, trak.end)
			if tkhd, ok := findBox(trakChildren, [4]byte{'t', 'k', 'h', 'd'}); ok && tkhd.dataStart < tkhd.end {
				ver := u8[tkhd.dataStart]
				durOff := tkhd.dataStart + 20
				if ver == 1 {
					durOff = tkhd.dataStart + 28
				}
				dur := (meta.DurationInMillis * uint64(globalTs)) / 1000
				if ver == 1 && durOff+8 <= tkhd.end {
					binary.BigEndian.PutUint64(u8[durOff:durOff+8], dur)
				} else if ver == 0 && durOff+4 <= tkhd.end {
					binary.BigEndian.PutUint32(u8[durOff:durOff+4], uint32(dur))
				}
			}
			if mdia, ok := findBox(trakChildren, [4]byte{'m', 'd', 'i', 'a'}); ok {
				if mdhd, ok := findBox(readChildBoxes(u8, mdia.dataStart, mdia.end), [4]byte{'m', 'd', 'h', 'd'}); ok && mdhd.dataStart < mdhd.end {
					ver := u8[mdhd.dataStart]
					tsOff := mdhd.dataStart + 12
					durOff := mdhd.dataStart + 16
					if ver == 1 {
						tsOff = mdhd.dataStart + 20
						durOff = mdhd.dataStart + 24
					}
					var ts uint32 = 1000
					if tsOff+4 <= mdhd.end {
						if v := readU32(u8, tsOff); v > 0 {
							ts = v
						}
					}
					dur := (meta.DurationInMillis * uint64(ts)) / 1000
					if ver == 1 && durOff+8 <= mdhd.end {
						binary.BigEndian.PutUint64(u8[durOff:durOff+8], dur)
					} else if ver == 0 && durOff+4 <= mdhd.end {
						binary.BigEndian.PutUint32(u8[durOff:durOff+4], uint32(dur))
					}
				}
			}
		}
	}

	atoms := buildMetadataAtoms(meta, coverBuf)
	if len(atoms) == 0 {
		return u8, int64(len(u8) - origLen), stsdMerged
	}

	delta := 0
	for _, a := range atoms {
		delta += len(a)
	}

	hdlrHeader := []byte{
		0, 0, 0, 34,
		'h', 'd', 'l', 'r',
		0, 0, 0, 0,
		0, 0, 0, 0,
		'm', 'd', 'i', 'r',
		0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
		0, 0,
	}

	ilstHeader := make([]byte, 8)
	binary.BigEndian.PutUint32(ilstHeader[0:4], uint32(8+delta))
	copy(ilstHeader[4:8], "ilst")

	insertionOffset := moov.end
	var prependData []byte

	if udta, hasUdta := findBox(moovBoxes, [4]byte{'u', 'd', 't', 'a'}); hasUdta {
		if metaBox, hasMeta := findBox(readChildBoxes(u8, udta.dataStart, udta.end), [4]byte{'m', 'e', 't', 'a'}); hasMeta {
			metaStart := metaBox.dataStart
			if metaStart+4 <= metaBox.end && !bytes.HasPrefix(u8[metaStart:metaBox.end], []byte("hdlr")) {
				metaStart += 4
			}
			if ilstBox, hasIlst := findBox(readChildBoxes(u8, metaStart, metaBox.end), [4]byte{'i', 'l', 's', 't'}); hasIlst {
				insertionOffset = ilstBox.end
				binary.BigEndian.PutUint32(u8[udta.start:udta.start+4], uint32((udta.end-udta.start)+delta))
				binary.BigEndian.PutUint32(u8[metaBox.start:metaBox.start+4], uint32((metaBox.end-metaBox.start)+delta))
				binary.BigEndian.PutUint32(u8[ilstBox.start:ilstBox.start+4], uint32((ilstBox.end-ilstBox.start)+delta))
			} else {
				insertionOffset = metaBox.end
				prependData = ilstHeader
				binary.BigEndian.PutUint32(u8[udta.start:udta.start+4], uint32((udta.end-udta.start)+8+delta))
				binary.BigEndian.PutUint32(u8[metaBox.start:metaBox.start+4], uint32((metaBox.end-metaBox.start)+8+delta))
			}
		} else {
			insertionOffset = udta.end
			metaHeader := make([]byte, 12)
			binary.BigEndian.PutUint32(metaHeader[0:4], uint32(12+len(hdlrHeader)+8+delta))
			copy(metaHeader[4:8], "meta")

			prependData = make([]byte, 0, 12+len(hdlrHeader)+8)
			prependData = append(prependData, metaHeader...)
			prependData = append(prependData, hdlrHeader...)
			prependData = append(prependData, ilstHeader...)

			binary.BigEndian.PutUint32(u8[udta.start:udta.start+4], uint32((udta.end-udta.start)+len(prependData)+delta))
		}
	} else {
		insertionOffset = moov.end
		metaHeader := make([]byte, 12)
		binary.BigEndian.PutUint32(metaHeader[0:4], uint32(12+len(hdlrHeader)+8+delta))
		copy(metaHeader[4:8], "meta")

		udtaHeader := make([]byte, 8)
		binary.BigEndian.PutUint32(udtaHeader[0:4], uint32(8+12+len(hdlrHeader)+8+delta))
		copy(udtaHeader[4:8], "udta")

		prependData = make([]byte, 0, 8+12+len(hdlrHeader)+8)
		prependData = append(prependData, udtaHeader...)
		prependData = append(prependData, metaHeader...)
		prependData = append(prependData, hdlrHeader...)
		prependData = append(prependData, ilstHeader...)
	}

	realDelta := delta + len(prependData)
	absInsert := baseOffset + int64(insertionOffset)
	shiftChunkOffsetsInPlace(u8, moov.dataStart, moov.end, absInsert, int64(realDelta))
	binary.BigEndian.PutUint32(u8[moov.start:moov.start+4], uint32((moov.end-moov.start)+realDelta))

	result := make([]byte, 0, len(u8)+realDelta)
	result = append(result, u8[:insertionOffset]...)
	result = append(result, prependData...)
	for _, a := range atoms {
		result = append(result, a...)
	}
	result = append(result, u8[insertionOffset:]...)

	if moov.end+realDelta < len(result) {
		for _, top := range readChildBoxes(result, 0, len(result)) {
			if top.btype == [4]byte{'m', 'o', 'o', 'f'} {
				patchMoofTFHD(result, top, int64(realDelta), false)
			}
		}
	}

	return result, int64(len(result) - origLen), stsdMerged
}
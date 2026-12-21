package media

import (
	"crypto/md5"
	"encoding/binary"
	"errors"
	"fmt"
	"hash"
	"math"
	"math/bits"
	"strconv"
)

func flacCRC8(data []byte) byte {
	var crc byte
	for _, b := range data {
		crc ^= b
		for i := 0; i < 8; i++ {
			if (crc & 0x80) != 0 {
				crc = (crc << 1) ^ 0x07
			} else {
				crc <<= 1
			}
		}
	}
	return crc
}

func flacCRC16(data []byte) uint16 {
	var crc uint16
	for _, b := range data {
		crc ^= uint16(b) << 8
		for i := 0; i < 8; i++ {
			if (crc & 0x8000) != 0 {
				crc = (crc << 1) ^ 0x8005
			} else {
				crc <<= 1
			}
		}
	}
	return crc
}

func flacAppendUTF8Uint(out *[]byte, n uint64) {
	var count int
	switch {
	case n < 0x80:
		*out = append(*out, byte(n))
		return
	case n < 0x800:
		count = 2
	case n < 0x10000:
		count = 3
	case n < 0x200000:
		count = 4
	case n < 0x4000000:
		count = 5
	case n < 0x80000000:
		count = 6
	default:
		count = 7
	}
	firstBits := 7 - count
	if count == 7 {
		firstBits = 0
	}
	leadMask := byte(^uint8(0) << uint(8-count))
	firstVal := byte((n >> uint(6*(count-1))) & ((uint64(1) << uint(firstBits)) - 1))
	*out = append(*out, leadMask|firstVal)
	for i := count - 2; i >= 0; i-- {
		*out = append(*out, 0x80|byte((n>>uint(6*i))&0x3f))
	}
}

type flacBitWriter struct {
	out  *[]byte
	held byte
	used uint8
}

func newFlacBitWriter(out *[]byte) *flacBitWriter {
	return &flacBitWriter{out: out}
}

func (w *flacBitWriter) write(value uint64, nBits uint8) {
	for shift := int(nBits) - 1; shift >= 0; shift-- {
		w.held = (w.held << 1) | byte((value>>uint(shift))&1)
		w.used++
		if w.used == 8 {
			*w.out = append(*w.out, w.held)
			w.held = 0
			w.used = 0
		}
	}
}

func (w *flacBitWriter) writeZeros(count uint64) {
	for count > 0 {
		if w.used == 0 && count >= 8 {
			*w.out = append(*w.out, 0)
			count -= 8
		} else {
			take := uint64(8 - w.used)
			if count < take {
				take = count
			}
			w.held <<= uint(take)
			w.used += uint8(take)
			if w.used == 8 {
				*w.out = append(*w.out, w.held)
				w.held = 0
				w.used = 0
			}
			count -= take
		}
	}
}

func (w *flacBitWriter) finish() {
	if w.used != 0 {
		*w.out = append(*w.out, w.held<<uint(8-w.used))
		w.held = 0
		w.used = 0
	}
}

type flacSubKind uint8

const (
	flacSubConstant flacSubKind = iota
	flacSubVerbatim
	flacSubFixed
)

type flacSubPlan struct {
	kind   flacSubKind
	order  int
	method uint8
	p      uint8
	ks     [16]uint8
}

func planFlacSubframe(data []int64, subBits uint8, scratch *[]uint64) (flacSubPlan, uint64) {
	n := len(data)
	allSame := true
	first := data[0]
	for i := 1; i < n; i++ {
		if data[i] != first {
			allSame = false
			break
		}
	}
	if allSame {
		return flacSubPlan{kind: flacSubConstant}, 8 + uint64(subBits)
	}

	verbatimBits := 8 + uint64(n)*uint64(subBits)
	bestBits := verbatimBits
	bestPlan := flacSubPlan{kind: flacSubVerbatim}

	maxOrder := 4
	if n-1 < maxOrder {
		maxOrder = n - 1
	}

	pCands := [2]uint8{0, 4}
	for order := 0; order <= maxOrder; order++ {
		*scratch = (*scratch)[:0]
		ok := true
		for i := order; i < n; i++ {
			var r int64
			switch order {
			case 0:
				r = data[i]
			case 1:
				r = data[i] - data[i-1]
			case 2:
				r = data[i] - 2*data[i-1] + data[i-2]
			case 3:
				r = data[i] - 3*data[i-1] + 3*data[i-2] - data[i-3]
			default:
				r = data[i] - 4*data[i-1] + 6*data[i-2] - 4*data[i-3] + data[i-4]
			}
			if r <= math.MinInt32 || r > math.MaxInt32 {
				ok = false
				break
			}
			var folded uint64
			if r < 0 {
				folded = uint64(-r)*2 - 1
			} else {
				folded = uint64(r) * 2
			}
			*scratch = append(*scratch, folded)
		}
		if !ok {
			continue
		}

		pCnt := 1
		if n%16 == 0 && (n>>4) > order {
			pCnt = 2
		}
		for pi := 0; pi < pCnt; pi++ {
			p := pCands[pi]
			numParts := 1 << p
			partSamples := n >> p
			var ks [16]uint8
			var resBits uint64
			var maxK uint8
			baseBits := 8 + uint64(order)*uint64(subBits) + 6
			overflow := false

			for part := 0; part < numParts; part++ {
				start := 0
				if part > 0 {
					start = part*partSamples - order
				}
				end := (part+1)*partSamples - order
				slice := (*scratch)[start:end]

				var sum uint64
				for _, v := range slice {
					if math.MaxUint64-sum < v {
						sum = math.MaxUint64
						break
					}
					sum += v
				}
				denom := uint64(len(slice))
				if denom == 0 {
					denom = 1
				}
				avg := sum / denom
				var est uint8
				if avg > 0 {
					e := 63 - bits.LeadingZeros64(avg)
					if e > 30 {
						e = 30
					}
					est = uint8(e)
				}

				kMin := est
				if kMin > 0 {
					kMin--
				}
				kMax := est + 2
				if kMax > 30 {
					kMax = 30
				}

				var partBest uint64 = math.MaxUint64
				chosenK := est
				for k := kMin; k <= kMax; k++ {
					var c uint64
					aborted := false
					for _, f := range slice {
						add := (f >> k) + 1 + uint64(k)
						if math.MaxUint64-c < add {
							aborted = true
							break
						}
						c += add
						if c >= partBest || baseBits+resBits+c >= bestBits {
							aborted = true
							break
						}
					}
					if !aborted && c < partBest {
						partBest = c
						chosenK = k
					}
				}
				if partBest == math.MaxUint64 {
					overflow = true
					break
				}
				ks[part] = chosenK
				if chosenK > maxK {
					maxK = chosenK
				}
				resBits += partBest
			}
			if overflow {
				continue
			}

			var method uint8
			var paramBits uint64 = 4
			if maxK >= 15 {
				method = 1
				paramBits = 5
			}
			total := baseBits + uint64(numParts)*paramBits + resBits
			if total < bestBits {
				bestBits = total
				bestPlan = flacSubPlan{
					kind:   flacSubFixed,
					order:  order,
					method: method,
					p:      p,
					ks:     ks,
				}
			}
		}
	}
	return bestPlan, bestBits
}

func writeFlacSubframe(w *flacBitWriter, data []int64, subBits uint8, plan flacSubPlan) {
	n := len(data)
	switch plan.kind {
	case flacSubConstant:
		w.write(0x00, 8)
		w.write(uint64(data[0]), subBits)
	case flacSubVerbatim:
		w.write(0x02, 8)
		for _, v := range data {
			w.write(uint64(v), subBits)
		}
	case flacSubFixed:
		w.write(uint64((8+plan.order)<<1), 8)
		for i := 0; i < plan.order; i++ {
			w.write(uint64(data[i]), subBits)
		}
		w.write(uint64(plan.method), 2)
		w.write(uint64(plan.p), 4)
		numParts := 1 << plan.p
		partSamples := n >> plan.p
		var paramBits uint8 = 4
		if plan.method == 1 {
			paramBits = 5
		}
		for part := 0; part < numParts; part++ {
			k := plan.ks[part]
			w.write(uint64(k), paramBits)
			start := plan.order
			if part > 0 {
				start = part * partSamples
			}
			end := (part + 1) * partSamples
			var mask uint64
			if k > 0 {
				mask = (uint64(1) << k) - 1
			}
			for i := start; i < end; i++ {
				var r int64
				switch plan.order {
				case 0:
					r = data[i]
				case 1:
					r = data[i] - data[i-1]
				case 2:
					r = data[i] - 2*data[i-1] + data[i-2]
				case 3:
					r = data[i] - 3*data[i-1] + 3*data[i-2] - data[i-3]
				default:
					r = data[i] - 4*data[i-1] + 6*data[i-2] - 4*data[i-3] + data[i-4]
				}
				var folded uint64
				if r < 0 {
					folded = uint64(-r)*2 - 1
				} else {
					folded = uint64(r) * 2
				}
				q := folded >> k
				w.writeZeros(q)
				w.write(1, 1)
				if k > 0 {
					w.write(folded&mask, k)
				}
			}
		}
	}
}

func buildFlacVorbisComment(meta MP4Metadata) []byte {
	type kv struct{ k, v string }
	var pairs []kv
	add := func(k, v string) {
		if v != "" {
			pairs = append(pairs, kv{k: k, v: v})
		}
	}

	add("TITLE", meta.Title)
	add("ARTIST", meta.Artist)
	add("ALBUMARTIST", meta.AlbumArtist)
	add("ALBUM", meta.Album)
	add("COMPOSER", meta.Composer)
	add("WORK", meta.Work)
	add("GROUPING", meta.Grouping)
	add("MOVEMENTNAME", meta.Movement)
	add("GENRE", meta.Genre)
	dateVal := meta.ReleaseDate
	if dateVal == "" {
		dateVal = meta.Year
	}
	add("DATE", dateVal)
	add("COPYRIGHT", meta.Copyright)
	cmt := meta.Comment
	if cmt == "" {
		cmt = meta.Description
	}
	add("COMMENT", cmt)
	add("LYRICS", meta.Lyrics)
	add("LABEL", meta.RecordLabel)
	add("ORGANIZATION", meta.RecordLabel)
	add("RECORDLABEL", meta.RecordLabel)
	add("AUDIOLOCALE", meta.AudioLocale)
	add("CODEC", meta.Codec)
	add("MIXER", meta.Mixer)
	add("ISRC", meta.ISRC)
	add("UPC", meta.UPC)
	if meta.TrackNumber > 0 {
		add("TRACKNUMBER", strconv.Itoa(int(meta.TrackNumber)))
	}
	if meta.TotalTracks > 0 {
		add("TRACKTOTAL", strconv.Itoa(int(meta.TotalTracks)))
	}
	if meta.DiscNumber > 0 {
		add("DISCNUMBER", strconv.Itoa(int(meta.DiscNumber)))
	}
	if meta.TotalDiscs > 0 {
		add("DISCTOTAL", strconv.Itoa(int(meta.TotalDiscs)))
	}
	if meta.Rating > 0 {
		add("ITUNESADVISORY", strconv.Itoa(int(meta.Rating)))
	}
	if meta.Explicit {
		add("EXPLICIT", "true")
	}

	vendor := []byte("AppleMusicDownloader-Go")
	var out []byte
	var tmp [4]byte

	binary.LittleEndian.PutUint32(tmp[:], uint32(len(vendor)))
	out = append(out, tmp[:]...)
	out = append(out, vendor...)

	binary.LittleEndian.PutUint32(tmp[:], uint32(len(pairs)))
	out = append(out, tmp[:]...)

	for _, p := range pairs {
		entry := []byte(p.k + "=" + p.v)
		binary.LittleEndian.PutUint32(tmp[:], uint32(len(entry)))
		out = append(out, tmp[:]...)
		out = append(out, entry...)
	}
	return out
}

func buildFlacPictureBlock(coverBuf []byte) []byte {
	if len(coverBuf) == 0 {
		return nil
	}
	mime := []byte("image/jpeg")
	if len(coverBuf) >= 2 && coverBuf[0] == 0x89 && coverBuf[1] == 0x50 {
		mime = []byte("image/png")
	}
	total := 32 + len(mime) + len(coverBuf)
	if total > 0xffffff {
		return nil
	}
	out := make([]byte, total)
	p := 0
	binary.BigEndian.PutUint32(out[p:p+4], 3)
	p += 4
	binary.BigEndian.PutUint32(out[p:p+4], uint32(len(mime)))
	p += 4
	copy(out[p:p+len(mime)], mime)
	p += len(mime)
	binary.BigEndian.PutUint32(out[p:p+4], 0)
	p += 4
	p += 16 
	binary.BigEndian.PutUint32(out[p:p+4], uint32(len(coverBuf)))
	p += 4
	copy(out[p:p+len(coverBuf)], coverBuf)
	return out[:p+len(coverBuf)]
}

func appendFlacMetaBlock(out *[]byte, blockType byte, isLast bool, payload []byte) {
	hdrByte := blockType & 0x7f
	if isLast {
		hdrByte |= 0x80
	}
	ln := len(payload)
	*out = append(*out, hdrByte, byte(ln>>16), byte(ln>>8), byte(ln))
	*out = append(*out, payload...)
}

type FlacStreamEncoder struct {
	decoder *AlacDecoder
	alacCfg *AlacConfig

	channels      int
	bits          uint8
	rate          uint32
	maxBlock      uint32
	totalSamples  uint64
	minBlock      uint16
	maxBlockSeen  uint16
	minFrame      uint32
	maxFrame      uint32
	md5Hasher     hash.Hash
	headerBytes   []byte

	pcmBuf        []int32
	chBufs        [][]int64
	midBuf        []int64
	sideBuf       []int64
	foldedScratch []uint64
	md5Chunk      []byte
	frameBuf      []byte
	outBuf        []byte
}

func NewFlacStreamEncoder(cookie []byte, meta MP4Metadata, coverBuf []byte) (*FlacStreamEncoder, error) {
	dec, err := NewAlacDecoder(cookie)
	if err != nil {
		return nil, err
	}
	capSamples := int(dec.FrameLength) * dec.Channels
	if capSamples <= 0 || capSamples > 8*65535 {
		return nil, errors.New("ALAC 帧容量超出 FLAC 限制")
	}

	chBufs := make([][]int64, dec.Channels)
	for i := 0; i < dec.Channels; i++ {
		chBufs[i] = make([]int64, 0, dec.FrameLength)
	}

	cookieCopy := make([]byte, len(cookie))
	copy(cookieCopy, cookie)

	e := &FlacStreamEncoder{
		decoder: dec,
		alacCfg: &AlacConfig{
			MaxBlock:    dec.FrameLength,
			BitDepth:    dec.BitDepth,
			Channels:    dec.Channels,
			SampleRate:  dec.SampleRate,
			MagicCookie: cookieCopy,
		},
		channels:      dec.Channels,
		bits:          dec.BitDepth,
		rate:          dec.SampleRate,
		maxBlock:      dec.FrameLength,
		minBlock:      math.MaxUint16,
		maxBlockSeen:  0,
		minFrame:      math.MaxUint32,
		maxFrame:      0,
		md5Hasher:     md5.New(),
		pcmBuf:        make([]int32, capSamples),
		chBufs:        chBufs,
		midBuf:        make([]int64, 0, dec.FrameLength),
		sideBuf:       make([]int64, 0, dec.FrameLength),
		foldedScratch: make([]uint64, 0, dec.FrameLength),
		md5Chunk:      make([]byte, 0, capSamples*4),
		frameBuf:      make([]byte, 0, capSamples*4),
		outBuf:        make([]byte, 0, capSamples*4),
	}

	var hdr []byte
	hdr = append(hdr, 'f', 'L', 'a', 'C')
	var zeroMD5 [16]byte
	si := e.buildStreamInfo(zeroMD5)

	vcBlock := buildFlacVorbisComment(meta)
	picBlock := buildFlacPictureBlock(coverBuf)

	hasVC := len(vcBlock) > 0
	hasPic := len(picBlock) > 0

	appendFlacMetaBlock(&hdr, 0x00, !hasVC && !hasPic, si[:])
	if hasVC {
		appendFlacMetaBlock(&hdr, 0x04, !hasPic, vcBlock)
	}
	if hasPic {
		appendFlacMetaBlock(&hdr, 0x06, true, picBlock)
	}
	e.headerBytes = hdr
	return e, nil
}

func (e *FlacStreamEncoder) HeaderBytes() []byte {
	return e.headerBytes
}

func (e *FlacStreamEncoder) buildStreamInfo(md5Digest [16]byte) [34]byte {
	var info [34]byte
	minB := e.minBlock
	maxB := e.maxBlockSeen
	minF := e.minFrame
	maxF := e.maxFrame
	if e.totalSamples == 0 {
		mb := e.maxBlock
		if mb > 65535 {
			mb = 65535
		}
		minB = 16
		if mb < 16 {
			minB = uint16(mb)
		}
		maxB = uint16(mb)
		minF = 0
		maxF = 0
	} else {
		if minB == math.MaxUint16 || minB < 16 {
			minB = 16
		}
		if maxB < 16 {
			maxB = 16
		}
		if minB > maxB {
			minB = maxB
		}
		if minB == maxB {
			if maxB > 16 {
				minB = 16
			} else {
				maxB = 17
			}
		}
	}
	binary.BigEndian.PutUint16(info[0:2], minB)
	binary.BigEndian.PutUint16(info[2:4], maxB)
	info[4] = byte((minF >> 16) & 0xff)
	info[5] = byte((minF >> 8) & 0xff)
	info[6] = byte(minF & 0xff)
	info[7] = byte((maxF >> 16) & 0xff)
	info[8] = byte((maxF >> 8) & 0xff)
	info[9] = byte(maxF & 0xff)

	packed := ((uint64(e.rate) & 0xFFFFF) << 44) |
		((uint64(e.channels-1) & 0x7) << 41) |
		((uint64(e.bits-1) & 0x1F) << 36) |
		(e.totalSamples & 0xFFFFFFFFF)
	binary.BigEndian.PutUint64(info[10:18], packed)
	copy(info[18:34], md5Digest[:])
	return info
}

type DecodedAlacFragment struct {
	PCM          []int32
	SampleCounts []int
}

func DecodeAlacFragmentToPCM(fragment []byte, dec *AlacDecoder, cfg *AlacConfig, tmpPCM []int32) *DecodedAlacFragment {
	res := &DecodedAlacFragment{}
	if dec == nil || cfg == nil || len(fragment) < 8 {
		return res
	}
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
				decodeMoofMdatToPCM(fragment, pendingMoof, b, dec, cfg, tmpPCM, res)
				hasPendingMoof = false
			}
		}
		pos = b.end
	}
	return res
}

func decodeMoofMdatToPCM(bytes []byte, moof, mdat boxHdr, dec *AlacDecoder, cfg *AlacConfig, tmpPCM []int32, out *DecodedAlacFragment) {
	mdatCursor := mdat.dataStart
	mp := moof.dataStart

	for mp+8 <= moof.end {
		child, ok := readBoxHeader(bytes, mp, moof.end)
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
					pkt := bytes[cursor : cursor+sz]
					samples, err := dec.DecodePacket(pkt, tmpPCM)
					if err != nil {
						if repaired, ok := RepairAlacPacketCopy(pkt, cfg); ok {
							samples, err = dec.DecodePacket(repaired, tmpPCM)
						}
						if err != nil {
							fallbackSamples := int(cfg.MaxBlock)
							if fallbackSamples <= 0 || fallbackSamples > 65535 {
								fallbackSamples = 4096
							}
							clear(tmpPCM[:fallbackSamples*dec.Channels])
							samples = fallbackSamples
						}
					}
					out.PCM = append(out.PCM, tmpPCM[:samples*dec.Channels]...)
					out.SampleCounts = append(out.SampleCounts, samples)
					cursor += sz
				}
				mdatCursor = cursor
			}
		}
		mp = child.end
	}
}

func (e *FlacStreamEncoder) encodePacket(packet []byte) error {
	samples, err := e.decoder.DecodePacket(packet, e.pcmBuf)
	if err != nil {
		if repaired, ok := RepairAlacPacketCopy(packet, e.alacCfg); ok {
			samples, err = e.decoder.DecodePacket(repaired, e.pcmBuf)
		}
		if err != nil {
			fallbackSamples := int(e.maxBlock)
			if fallbackSamples <= 0 || fallbackSamples > 65535 {
				fallbackSamples = 4096
			}
			clear(e.pcmBuf[:fallbackSamples*e.channels])
			samples = fallbackSamples
		}
	}
	return e.encodePCM(e.pcmBuf[:samples*e.channels], samples)
}

func (e *FlacStreamEncoder) EncodeDecodedFragment(decoded *DecodedAlacFragment) ([]byte, error) {
	e.outBuf = e.outBuf[:0]
	if decoded == nil || len(decoded.SampleCounts) == 0 {
		return nil, nil
	}
	off := 0
	for _, samples := range decoded.SampleCounts {
		n := samples * e.channels
		if off+n > len(decoded.PCM) {
			break
		}
		if err := e.encodePCM(decoded.PCM[off:off+n], samples); err != nil {
			return nil, err
		}
		off += n
	}
	return e.outBuf, nil
}

func (e *FlacStreamEncoder) encodePCM(pcm []int32, samples int) error {
	if samples < 1 || samples > 65535 {
		return fmt.Errorf("FLAC 块样本数超范围: %d", samples)
	}

	pcmLen := samples * e.channels
	bps := int((e.bits + 7) / 8)
	e.md5Chunk = e.md5Chunk[:0]
	var le [4]byte
	for _, v := range pcm[:pcmLen] {
		binary.LittleEndian.PutUint32(le[:], uint32(v))
		e.md5Chunk = append(e.md5Chunk, le[:bps]...)
	}
	_, _ = e.md5Hasher.Write(e.md5Chunk)

	for c := 0; c < e.channels; c++ {
		e.chBufs[c] = e.chBufs[c][:0]
	}
	for f := 0; f < samples; f++ {
		base := f * e.channels
		for c := 0; c < e.channels; c++ {
			e.chBufs[c] = append(e.chBufs[c], int64(pcm[base+c]))
		}
	}

	e.frameBuf = e.frameBuf[:0]
	if e.channels == 2 && e.bits <= 24 {
		e.midBuf = e.midBuf[:0]
		e.sideBuf = e.sideBuf[:0]
		for i := 0; i < samples; i++ {
			l := e.chBufs[0][i]
			r := e.chBufs[1][i]
			e.midBuf = append(e.midBuf, (l+r)>>1)
			e.sideBuf = append(e.sideBuf, l-r)
		}
		pL, cL := planFlacSubframe(e.chBufs[0], e.bits, &e.foldedScratch)
		pR, cR := planFlacSubframe(e.chBufs[1], e.bits, &e.foldedScratch)
		pM, cM := planFlacSubframe(e.midBuf, e.bits, &e.foldedScratch)
		pS, cS := planFlacSubframe(e.sideBuf, e.bits+1, &e.foldedScratch)

		cInd := cL + cR
		cLS := cL + cS
		cRS := cS + cR
		cMS := cM + cS

		var assign byte = 0x01
		if cMS <= cInd && cMS <= cLS && cMS <= cRS {
			assign = 0x0A
		} else if cLS <= cInd && cLS <= cRS {
			assign = 0x08
		} else if cRS <= cInd {
			assign = 0x09
		}

		e.frameBuf = append(e.frameBuf, 0xff, 0xf9, 0x70, assign<<4)
		flacAppendUTF8Uint(&e.frameBuf, e.totalSamples)
		var bs16 [2]byte
		binary.BigEndian.PutUint16(bs16[:], uint16(samples-1))
		e.frameBuf = append(e.frameBuf, bs16[0], bs16[1])
		e.frameBuf = append(e.frameBuf, flacCRC8(e.frameBuf))

		bw := newFlacBitWriter(&e.frameBuf)
		switch assign {
		case 0x0A:
			writeFlacSubframe(bw, e.midBuf, e.bits, pM)
			writeFlacSubframe(bw, e.sideBuf, e.bits+1, pS)
		case 0x08:
			writeFlacSubframe(bw, e.chBufs[0], e.bits, pL)
			writeFlacSubframe(bw, e.sideBuf, e.bits+1, pS)
		case 0x09:
			writeFlacSubframe(bw, e.sideBuf, e.bits+1, pS)
			writeFlacSubframe(bw, e.chBufs[1], e.bits, pR)
		default:
			writeFlacSubframe(bw, e.chBufs[0], e.bits, pL)
			writeFlacSubframe(bw, e.chBufs[1], e.bits, pR)
		}
		bw.finish()
	} else {
		e.frameBuf = append(e.frameBuf, 0xff, 0xf9, 0x70, byte(e.channels-1)<<4)
		flacAppendUTF8Uint(&e.frameBuf, e.totalSamples)
		var bs16 [2]byte
		binary.BigEndian.PutUint16(bs16[:], uint16(samples-1))
		e.frameBuf = append(e.frameBuf, bs16[0], bs16[1])
		e.frameBuf = append(e.frameBuf, flacCRC8(e.frameBuf))

		var plans [8]flacSubPlan
		for c := 0; c < e.channels; c++ {
			plan, _ := planFlacSubframe(e.chBufs[c], e.bits, &e.foldedScratch)
			plans[c] = plan
		}
		bw := newFlacBitWriter(&e.frameBuf)
		for c := 0; c < e.channels; c++ {
			writeFlacSubframe(bw, e.chBufs[c], e.bits, plans[c])
		}
		bw.finish()
	}

	crc := flacCRC16(e.frameBuf)
	e.frameBuf = append(e.frameBuf, byte(crc>>8), byte(crc))

	s16 := uint16(samples)
	flen := uint32(len(e.frameBuf))
	if s16 >= 16 && s16 < e.minBlock {
		e.minBlock = s16
	}
	if s16 > e.maxBlockSeen {
		e.maxBlockSeen = s16
	}
	if flen < e.minFrame {
		e.minFrame = flen
	}
	if flen > e.maxFrame {
		e.maxFrame = flen
	}
	e.totalSamples += uint64(samples)
	e.outBuf = append(e.outBuf, e.frameBuf...)
	return nil
}

func (e *FlacStreamEncoder) TranscodeFragment(fragment []byte) ([]byte, error) {
	e.outBuf = e.outBuf[:0]
	if len(fragment) < 8 {
		return nil, nil
	}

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
				if err := e.transcodeMoofMdat(fragment, pendingMoof, b); err != nil {
					return nil, err
				}
				hasPendingMoof = false
			}
		}
		pos = b.end
	}
	return e.outBuf, nil
}

func (e *FlacStreamEncoder) transcodeMoofMdat(bytes []byte, moof, mdat boxHdr) error {
	mdatCursor := mdat.dataStart
	mp := moof.dataStart

	for mp+8 <= moof.end {
		child, ok := readBoxHeader(bytes, mp, moof.end)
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
					if err := e.encodePacket(bytes[cursor : cursor+sz]); err != nil {
						return err
					}
					cursor += sz
				}
				mdatCursor = cursor
			}
		}
		mp = child.end
	}
	return nil
}

func (e *FlacStreamEncoder) FinishStreamInfo() [34]byte {
	var digest [16]byte
	copy(digest[:], e.md5Hasher.Sum(nil))
	return e.buildStreamInfo(digest)
}
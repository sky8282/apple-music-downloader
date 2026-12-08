package mvmedia

import (
	"bytes"
	"encoding/binary"
	"errors"
	"fmt"
)

var piffSencUUID = [16]byte{
	0xa2, 0x39, 0x4f, 0x52, 0x5a, 0x9b, 0x4f, 0x14,
	0xa2, 0x44, 0x6c, 0x42, 0x7c, 0x64, 0x8d, 0xf4,
}

type Tenc struct {
	CryptBlocks byte
	SkipBlocks  byte
	IVSize      byte
	ConstantIV  []byte
}

func parseTenc(atom *Atom) (Tenc, error) {
	r := newBMFFReader(atom.Data)
	version, err := r.u8()
	if err != nil {
		return Tenc{}, err
	}
	if _, err := r.take(4); err != nil {
		return Tenc{}, err
	}
	pattern, err := r.u8()
	if err != nil {
		return Tenc{}, err
	}
	var t Tenc
	if version > 0 {
		t.CryptBlocks = pattern >> 4
		t.SkipBlocks = pattern & 0x0f
	}
	protected, err := r.u8()
	if err != nil {
		return Tenc{}, err
	}
	t.IVSize, err = r.u8()
	if err != nil {
		return Tenc{}, err
	}
	if _, err := r.take(16); err != nil {
		return Tenc{}, err
	}
	if protected == 1 && t.IVSize == 0 {
		n, err := r.u8()
		if err != nil {
			return Tenc{}, err
		}
		civ, err := r.take(int(n))
		if err != nil {
			return Tenc{}, err
		}
		t.ConstantIV = make([]byte, len(civ))
		copy(t.ConstantIV, civ)
	}
	return t, nil
}

type Protection struct {
	Scheme FourCC
	Tenc   Tenc
}

type DecryptTrackInfo struct {
	TrackID    uint32
	Protection *Protection
	Trex       *Trex
}

type DecryptInfo struct {
	Tracks []*DecryptTrackInfo
}

func (d *DecryptInfo) Find(trackID uint32) *DecryptTrackInfo {
	for _, t := range d.Tracks {
		if t.TrackID == trackID {
			return t
		}
	}
	return nil
}

func TkhdTrackID(trak *Atom) (uint32, error) {
	tkhd, err := trak.Req(FourCC{'t', 'k', 'h', 'd'})
	if err != nil {
		return 0, err
	}
	at := 12
	if len(tkhd.Data) > 0 && tkhd.Data[0] == 1 {
		at = 20
	}
	if len(tkhd.Data) < at+4 {
		return 0, errors.New("truncated tkhd")
	}
	return be32(tkhd.Data, at), nil
}

func DecryptInit(moov *Atom) (*DecryptInfo, error) {
	info := &DecryptInfo{}
	for _, trak := range moov.All(FourCC{'t', 'r', 'a', 'k'}) {
		trackID, err := TkhdTrackID(trak)
		if err != nil {
			return nil, err
		}
		stsd, err := trak.Req(FourCC{'m', 'd', 'i', 'a'}, FourCC{'m', 'i', 'n', 'f'}, FourCC{'s', 't', 'b', 'l'}, FourCC{'s', 't', 's', 'd'})
		if err != nil {
			return nil, err
		}
		hasScheme := false
		var scheme FourCC
		for _, entry := range stsd.Children {
			if entry.Kind != (FourCC{'e', 'n', 'c', 'v'}) && entry.Kind != (FourCC{'e', 'n', 'c', 'a'}) {
				continue
			}
			sinfIdx := -1
			for i, c := range entry.Children {
				if c.Kind == (FourCC{'s', 'i', 'n', 'f'}) {
					sinfIdx = i
					break
				}
			}
			if sinfIdx < 0 {
				return nil, errors.New("does not have sinf box")
			}
			sinf := entry.Children[sinfIdx]
			entry.Children = append(entry.Children[:sinfIdx], entry.Children[sinfIdx+1:]...)

			frmaAtom, err := sinf.Req(FourCC{'f', 'r', 'm', 'a'})
			if err != nil {
				return nil, err
			}
			schmAtom, err := sinf.Req(FourCC{'s', 'c', 'h', 'm'})
			if err != nil {
				return nil, err
			}
			if len(frmaAtom.Data) < 4 || len(schmAtom.Data) < 8 {
				return nil, errors.New("truncated sinf")
			}
			copy(entry.Kind[:], frmaAtom.Data[:4])
			copy(scheme[:], schmAtom.Data[4:8])
			hasScheme = true

			tencAtom := sinf.Path(FourCC{'s', 'c', 'h', 'i'}, FourCC{'t', 'e', 'n', 'c'})
			if tencAtom == nil {
				return nil, errors.New("sinf has no tenc")
			}
			tenc, err := parseTenc(tencAtom)
			if err != nil {
				return nil, err
			}
			prot := &Protection{Scheme: scheme, Tenc: tenc}
			info.Tracks = append(info.Tracks, &DecryptTrackInfo{TrackID: trackID, Protection: prot})
		}
		if hasScheme {
			if scheme != (FourCC{'c', 'e', 'n', 'c'}) && scheme != (FourCC{'c', 'b', 'c', 's'}) {
				return nil, fmt.Errorf("scheme type %s not supported", scheme.String())
			}
		} else {
			info.Tracks = append(info.Tracks, &DecryptTrackInfo{TrackID: trackID})
		}
	}

	if mvex := moov.Child(FourCC{'m', 'v', 'e', 'x'}); mvex != nil {
		for _, trexAtom := range mvex.All(FourCC{'t', 'r', 'e', 'x'}) {
			trex, err := ParseTrex(trexAtom)
			if err != nil {
				return nil, err
			}
			if t := info.Find(trex.TrackID); t != nil {
				cp := trex
				t.Trex = &cp
			}
		}
	}

	filtered := moov.Children[:0]
	for _, c := range moov.Children {
		if c.Kind != (FourCC{'p', 's', 's', 'h'}) {
			filtered = append(filtered, c)
		}
	}
	moov.Children = filtered
	return info, nil
}

type cencSubsample struct {
	clear     uint32
	protected uint32
}

type cencSenc struct {
	ivs        [][]byte
	subsamples [][]cencSubsample
}

func isPiffSenc(atom *Atom) bool {
	return atom.Kind == (FourCC{'u', 'u', 'i', 'd'}) && len(atom.Data) >= 16 && bytes.Equal(atom.Data[:16], piffSencUUID[:])
}

func seigIVSize(traf *Atom) (byte, bool, error) {
	sbgps := traf.All(FourCC{'s', 'b', 'g', 'p'})
	sgpds := traf.All(FourCC{'s', 'g', 'p', 'd'})
	if len(sbgps) == 0 || len(sgpds) == 0 {
		return 0, false, nil
	}
	sbgpAtom := sbgps[len(sbgps)-1]
	sgpdAtom := sgpds[len(sgpds)-1]
	sbgp, err := ParseSbgp(sbgpAtom)
	if err != nil {
		return 0, false, err
	}
	gt, ok := SgpdGroupingType(sgpdAtom)
	if sbgp.GroupingType != (FourCC{'s', 'e', 'i', 'g'}) || !ok || gt != (FourCC{'s', 'e', 'i', 'g'}) {
		return 0, false, nil
	}
	if len(sbgp.Indices) != 1 {
		return 0, false, fmt.Errorf("sbgp entries = %d, only 1 supported for now", len(sbgp.Indices))
	}
	if sbgp.Indices[0] != 65536+1 {
		return 0, false, errors.New("sgpd entry number must be first inside = 65536 + 1")
	}
	r := newBMFFReader(sgpdAtom.Data)
	version, err := r.u8()
	if err != nil {
		return 0, false, err
	}
	if _, err := r.take(7); err != nil {
		return 0, false, err
	}
	var defaultLen uint32
	if version == 1 {
		defaultLen, err = r.u32()
		if err != nil {
			return 0, false, err
		}
	}
	if version >= 2 {
		if _, err := r.u32(); err != nil {
			return 0, false, err
		}
	}
	entryCount, err := r.u32()
	if err != nil {
		return 0, false, err
	}
	if entryCount == 0 {
		return 0, false, errors.New("empty seig sgpd")
	}
	if version == 1 && defaultLen == 0 {
		if _, err := r.u32(); err != nil {
			return 0, false, err
		}
	}
	if _, err := r.take(3); err != nil {
		return 0, false, err
	}
	ivSz, err := r.u8()
	if err != nil {
		return 0, false, err
	}
	return ivSz, true, nil
}

func parseCENCSenc(payload []byte, ivHint byte) (*cencSenc, error) {
	r := newBMFFReader(payload)
	vf, err := r.u32()
	if err != nil {
		return nil, err
	}
	flags := vf & 0x00ffffff
	count32, err := r.u32()
	if err != nil {
		return nil, err
	}
	count := int(count32)
	body := payload[8:]

	if (flags & 0x2) == 0 {
		size := 0
		if ivHint != 0 {
			size = int(ivHint)
		} else if count > 0 {
			size = len(body) / count
		}
		s := &cencSenc{}
		switch size {
		case 0:
		case 8, 16:
			if count*size > len(body) {
				return nil, errors.New("truncated senc")
			}
			s.ivs = make([][]byte, count)
			for i := 0; i < count; i++ {
				iv := make([]byte, size)
				copy(iv, body[i*size:(i+1)*size])
				s.ivs[i] = iv
			}
		default:
			return nil, fmt.Errorf("strange derived PerSampleIVSize: %d", size)
		}
		return s, nil
	}

	tryDecode := func(size int) (*cencSenc, bool) {
		rr := newBMFFReader(body)
		s := &cencSenc{
			subsamples: make([][]cencSubsample, 0, count),
		}
		if size > 0 {
			s.ivs = make([][]byte, 0, count)
		}
		for i := 0; i < count; i++ {
			if size > 0 {
				ivRaw, err := rr.take(size)
				if err != nil {
					return nil, false
				}
				iv := make([]byte, size)
				copy(iv, ivRaw)
				s.ivs = append(s.ivs, iv)
			}
			n, err := rr.u16()
			if err != nil {
				return nil, false
			}
			subs := make([]cencSubsample, 0, n)
			for j := uint16(0); j < n; j++ {
				cl, err := rr.u16()
				if err != nil {
					return nil, false
				}
				pr, err := rr.u32()
				if err != nil {
					return nil, false
				}
				subs = append(subs, cencSubsample{clear: uint32(cl), protected: pr})
			}
			s.subsamples = append(s.subsamples, subs)
		}
		if rr.left() != 0 {
			return nil, false
		}
		return s, true
	}

	if ivHint != 0 {
		if s, ok := tryDecode(int(ivHint)); ok {
			return s, nil
		}
		return nil, fmt.Errorf("error decoding senc with perSampleIVSize = %d", ivHint)
	}
	for _, cand := range []int{0, 8, 16} {
		if s, ok := tryDecode(cand); ok {
			return s, nil
		}
	}
	return nil, errors.New("could not decode senc")
}

func isEncryptionBox(c *Atom) bool {
	if c.Kind == (FourCC{'s', 'a', 'i', 'z'}) || c.Kind == (FourCC{'s', 'a', 'i', 'o'}) || c.Kind == (FourCC{'s', 'e', 'n', 'c'}) {
		return true
	}
	if isPiffSenc(c) {
		return true
	}
	if (c.Kind == (FourCC{'s', 'b', 'g', 'p'}) || c.Kind == (FourCC{'s', 'g', 'p', 'd'})) && len(c.Data) >= 8 {
		gt := FourCC{c.Data[4], c.Data[5], c.Data[6], c.Data[7]}
		if gt == (FourCC{'s', 'e', 'i', 'g'}) || gt == (FourCC{'s', 'e', 'a', 'm'}) {
			return true
		}
	}
	return false
}

func DecryptFragment(moof *Atom, moofStart uint64, mdat []byte, mdatPayloadStart uint64, info *DecryptInfo, key [16]byte) (removed uint64, noSenc bool, err error) {
	decrypted, err := decryptSamples(moof, moofStart, mdat, mdatPayloadStart, info, NewAES128(key))
	if err != nil {
		return 0, false, err
	}
	if !decrypted {
		return 0, true, nil
	}

	for _, traf := range moof.All(FourCC{'t', 'r', 'a', 'f'}) {
		var before, after uint64
		kept := traf.Children[:0]
		for _, c := range traf.Children {
			sz := c.Size()
			before += sz
			if !isEncryptionBox(c) {
				kept = append(kept, c)
				after += sz
			}
		}
		traf.Children = kept
		removed += before - after
	}

	var moofBefore, moofAfter uint64
	keptMoof := moof.Children[:0]
	for _, c := range moof.Children {
		sz := c.Size()
		moofBefore += sz
		if c.Kind != (FourCC{'p', 's', 's', 'h'}) {
			keptMoof = append(keptMoof, c)
			moofAfter += sz
		}
	}
	moof.Children = keptMoof
	removed += moofBefore - moofAfter

	if removed > 0 {
		for _, traf := range moof.All(FourCC{'t', 'r', 'a', 'f'}) {
			for _, trun := range traf.All(FourCC{'t', 'r', 'u', 'n'}) {
				if off, ok := GetTrunDataOffset(trun); ok {
					SetTrunDataOffset(trun, off-int32(removed))
				}
			}
		}
	}
	return removed, false, nil
}

func decryptSamples(moof *Atom, moofStart uint64, mdat []byte, mdatPayloadStart uint64, info *DecryptInfo, aesCipher *AES128) (bool, error) {
	for _, traf := range moof.All(FourCC{'t', 'r', 'a', 'f'}) {
		tfhd, err := TrafTfhd(traf)
		if err != nil {
			return false, err
		}
		ti := info.Find(tfhd.TrackID)
		if ti == nil || ti.Protection == nil {
			continue
		}
		prot := ti.Protection

		var sencPayload []byte
		if s := traf.Child(FourCC{'s', 'e', 'n', 'c'}); s != nil {
			sencPayload = s.Data
		} else {
			for _, c := range traf.Children {
				if isPiffSenc(c) {
					sencPayload = c.Data[16:]
					break
				}
			}
		}
		if sencPayload == nil {
			return false, nil
		}

		hint := prot.Tenc.IVSize
		if seigHint, hasSeig, err := seigIVSize(traf); err != nil {
			return false, err
		} else if hasSeig {
			hint = seigHint
		}
		senc, err := parseCENCSenc(sencPayload, hint)
		if err != nil {
			return false, fmt.Errorf("parseReadSenc: %w", err)
		}

		base := moofStart
		if tfhd.HasBaseOffset {
			base = tfhd.BaseDataOffset
		}
		type sampleRange struct {
			start int
			end   int
		}
		var ranges []sampleRange
		for _, trunAtom := range traf.All(FourCC{'t', 'r', 'u', 'n'}) {
			trun, err := ParseTrun(trunAtom)
			if err != nil {
				return false, err
			}
			trun.FillDefaults(tfhd, ti.Trex)
			startPos := int64(base)
			if trun.Has(trunDataOffset) {
				startPos += int64(trun.DataOffset)
			}
			rel := startPos - int64(mdatPayloadStart)
			if rel < 0 || uint64(rel) > uint64(len(mdat)) {
				return false, errors.New("offset in mdata beyond size")
			}
			at := int(rel)
			for _, s := range trun.Samples {
				end := at + int(s.Size)
				if end > len(mdat) {
					return false, errors.New("sample outside mdat")
				}
				ranges = append(ranges, sampleRange{start: at, end: end})
				at = end
			}
		}

		var iv [16]byte
		copy(iv[:], prot.Tenc.ConstantIV)
		perSample := len(senc.ivs) == len(ranges)

		for i, rg := range ranges {
			var subs []cencSubsample
			if i < len(senc.subsamples) {
				subs = senc.subsamples[i]
			}
			sample := mdat[rg.start:rg.end]
			if perSample {
				v := senc.ivs[i]
				if len(v) < 16 {
					iv = [16]byte{}
				}
				copy(iv[:], v)
			}
			if prot.Scheme == (FourCC{'c', 'e', 'n', 'c'}) {
				cencCTR(aesCipher, sample, iv, subs)
			} else {
				if err := cencCBCS(aesCipher, sample, iv, subs, prot.Tenc); err != nil {
					return false, err
				}
			}
		}
	}
	return true, nil
}

func cencCTR(aesCipher *AES128, sample []byte, iv [16]byte, subs []cencSubsample) {
	hi := binary.BigEndian.Uint64(iv[0:8])
	lo := binary.BigEndian.Uint64(iv[8:16])
	var stream [16]byte
	used := 16

	xorData := func(data []byte) {
		for i := range data {
			if used == 16 {
				binary.BigEndian.PutUint64(stream[0:8], hi)
				binary.BigEndian.PutUint64(stream[8:16], lo)
				aesCipher.EncryptBlock(&stream)
				lo++
				if lo == 0 {
					hi++
				}
				used = 0
			}
			data[i] ^= stream[used]
			used++
		}
	}

	if len(subs) == 0 {
		xorData(sample)
		return
	}
	pos := 0
	for _, s := range subs {
		pos += int(s.clear)
		end := pos + int(s.protected)
		if end > len(sample) {
			end = len(sample)
		}
		if pos < end {
			xorData(sample[pos:end])
		}
		pos += int(s.protected)
	}
}

func cencCBCSRange(aesCipher *AES128, data []byte, iv [16]byte, cryptBytes, skipBytes int) error {
	size := len(data)
	prev := iv
	if skipBytes == 0 {
		aesCipher.CBCDecrypt(data[:size&^0xf], &prev)
		return nil
	}
	if cryptBytes == 0 {
		return errors.New("cbcs pattern skips without encrypting")
	}
	pos := 0
	for size-pos >= cryptBytes {
		aesCipher.CBCDecrypt(data[pos:pos+cryptBytes], &prev)
		pos += cryptBytes
		if size-pos < skipBytes {
			break
		}
		pos += skipBytes
	}
	return nil
}

func cencCBCS(aesCipher *AES128, sample []byte, iv [16]byte, subs []cencSubsample, tenc Tenc) error {
	cryptBytes := int(tenc.CryptBlocks) * 16
	skipBytes := int(tenc.SkipBlocks) * 16
	if len(subs) == 0 {
		return cencCBCSRange(aesCipher, sample, iv, cryptBytes, skipBytes)
	}
	pos := 0
	for _, s := range subs {
		pos += int(s.clear)
		if s.protected > 0 {
			end := pos + int(s.protected)
			if end > len(sample) {
				return errors.New("subsample outside sample")
			}
			if err := cencCBCSRange(aesCipher, sample[pos:end], iv, cryptBytes, skipBytes); err != nil {
				return err
			}
		}
		pos += int(s.protected)
	}
	return nil
}
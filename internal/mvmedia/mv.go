package mvmedia

import (
	"encoding/binary"
	"errors"
	"fmt"
	"io"
)

type MVStream struct {
	info     *DecryptInfo
	init     []*Atom
	ids      map[uint32]uint32
	captions map[uint32]*Trex
	origin   map[uint32]uint64
}

func encodeAtoms(atoms []*Atom) []byte {
	var total uint64
	for _, a := range atoms {
		total += a.Size()
	}
	out := make([]byte, 0, total)
	for _, a := range atoms {
		a.Encode(&out)
	}
	return out
}

func findMoov(atoms []*Atom) (*Atom, error) {
	for _, a := range atoms {
		if a.Kind == (FourCC{'m', 'o', 'o', 'v'}) {
			return a, nil
		}
	}
	return nil, errors.New("missing fragmented MP4 init")
}

func OpenMVStream(raw []byte, base uint32) (*MVStream, []byte, error) {
	initAtoms, err := ParseBMFF(raw)
	if err != nil {
		return nil, nil, err
	}
	moov, err := findMoov(initAtoms)
	if err != nil {
		return nil, nil, err
	}
	if moov.Child(FourCC{'m', 'v', 'e', 'x'}) == nil {
		return nil, nil, errors.New("missing fragmented MP4 init")
	}
	info, err := DecryptInit(moov)
	if err != nil {
		return nil, nil, err
	}
	captions, err := C608Tracks(moov)
	if err != nil {
		return nil, nil, err
	}
	ids := make(map[uint32]uint32)
	for i, trak := range moov.All(FourCC{'t', 'r', 'a', 'k'}) {
		tid, err := TkhdTrackID(trak)
		if err != nil {
			return nil, nil, err
		}
		ids[tid] = base + uint32(i)
	}
	clearInit := encodeAtoms(initAtoms)
	return &MVStream{
		info:     info,
		init:     initAtoms,
		ids:      ids,
		captions: captions,
		origin:   make(map[uint32]uint64),
	}, clearInit, nil
}

type decryptedMVChunk struct {
	moof       *Atom
	mdatHeader int
	mdat       []byte
}

type DecryptedMVFragment struct {
	raw    []byte
	chunks []decryptedMVChunk
}

func (s *MVStream) DecryptFragmentData(raw []byte, key [16]byte) (*DecryptedMVFragment, error) {
	spans, err := ListBMFFSpans(raw, 0, len(raw))
	if err != nil {
		return nil, err
	}
	var chunks []decryptedMVChunk
	var pendingMoof *Atom
	var pendingStart uint64

	for _, sp := range spans {
		switch sp.Kind {
		case FourCC{'m', 'o', 'o', 'f'}:
			if pendingMoof != nil {
				return nil, errors.New("incomplete fragment")
			}
			moof, err := AtomFromSpan(raw, sp)
			if err != nil {
				return nil, err
			}
			pendingMoof = moof
			pendingStart = uint64(sp.Start)
		case FourCC{'m', 'd', 'a', 't'}:
			if pendingMoof == nil {
				return nil, errors.New("mdat without moof")
			}
			moof := pendingMoof
			moofStart := pendingStart
			pendingMoof = nil

			payloadStart := uint64(sp.PayloadStart())
			mdat := raw[sp.PayloadStart():sp.End]

			if _, err := C608RepairFragment(moof, moofStart, mdat, payloadStart, s.captions); err != nil {
				return nil, err
			}
			if _, _, err := DecryptFragment(moof, moofStart, mdat, payloadStart, s.info, key); err != nil {
				return nil, err
			}
			chunks = append(chunks, decryptedMVChunk{
				moof:       moof,
				mdatHeader: sp.Header,
				mdat:       mdat,
			})
		}
	}
	if pendingMoof != nil || len(chunks) == 0 {
		return nil, errors.New("missing or incomplete media fragment")
	}
	return &DecryptedMVFragment{
		raw:    raw,
		chunks: chunks,
	}, nil
}

func (s *MVStream) WriteNormalizedFragment(w io.Writer, frag *DecryptedMVFragment, mux bool, sequence *uint32) error {
	for _, ch := range frag.chunks {
		if err := s.normalize(ch.moof, mux, sequence); err != nil {
			return err
		}
		singleTrunOffset(ch.moof, uint64(ch.mdatHeader))
		if _, err := w.Write(ch.moof.ToBytes()); err != nil {
			return err
		}
		sz := uint64(ch.mdatHeader) + uint64(len(ch.mdat))
		if ch.mdatHeader == 16 {
			var hdr [16]byte
			binary.BigEndian.PutUint32(hdr[0:4], 1)
			copy(hdr[4:8], "mdat")
			binary.BigEndian.PutUint64(hdr[8:16], sz)
			if _, err := w.Write(hdr[:]); err != nil {
				return err
			}
		} else {
			var hdr [8]byte
			binary.BigEndian.PutUint32(hdr[0:4], uint32(sz))
			copy(hdr[4:8], "mdat")
			if _, err := w.Write(hdr[:]); err != nil {
				return err
			}
		}
		if _, err := w.Write(ch.mdat); err != nil {
			return err
		}
	}
	return nil
}

func (s *MVStream) Fragment(raw []byte, key [16]byte, mux bool, sequence uint32) ([]byte, error) {
	spans, err := ListBMFFSpans(raw, 0, len(raw))
	if err != nil {
		return nil, err
	}
	out := make([]byte, 0, len(raw))
	var pendingMoof *Atom
	var pendingStart uint64

	for _, sp := range spans {
		switch sp.Kind {
		case FourCC{'m', 'o', 'o', 'f'}:
			if pendingMoof != nil {
				return nil, errors.New("incomplete fragment")
			}
			moof, err := AtomFromSpan(raw, sp)
			if err != nil {
				return nil, err
			}
			pendingMoof = moof
			pendingStart = uint64(sp.Start)
		case FourCC{'m', 'd', 'a', 't'}:
			if pendingMoof == nil {
				return nil, errors.New("mdat without moof")
			}
			moof := pendingMoof
			moofStart := pendingStart
			pendingMoof = nil

			payloadStart := uint64(sp.PayloadStart())
			mdat := raw[sp.PayloadStart():sp.End]

			if _, err := C608RepairFragment(moof, moofStart, mdat, payloadStart, s.captions); err != nil {
				return nil, err
			}
			if _, _, err := DecryptFragment(moof, moofStart, mdat, payloadStart, s.info, key); err != nil {
				return nil, err
			}
			if err := s.normalize(moof, mux, &sequence); err != nil {
				return nil, err
			}
			singleTrunOffset(moof, uint64(sp.Header))
			moof.Encode(&out)

			sz := uint64(sp.Header) + uint64(len(mdat))
			if sp.Header == 16 {
				var hdr [16]byte
				binary.BigEndian.PutUint32(hdr[0:4], 1)
				copy(hdr[4:8], "mdat")
				binary.BigEndian.PutUint64(hdr[8:16], sz)
				out = append(out, hdr[:]...)
			} else {
				var hdr [8]byte
				binary.BigEndian.PutUint32(hdr[0:4], uint32(sz))
				copy(hdr[4:8], "mdat")
				out = append(out, hdr[:]...)
			}
			out = append(out, mdat...)
		}
	}
	if pendingMoof != nil || len(out) == 0 {
		return nil, errors.New("missing or incomplete media fragment")
	}
	return out, nil
}

func (s *MVStream) normalize(moof *Atom, mux bool, sequence *uint32) error {
	for _, traf := range moof.All(FourCC{'t', 'r', 'a', 'f'}) {
		tfhd, err := TrafTfhd(traf)
		if err != nil {
			return err
		}
		tfdt := traf.Child(FourCC{'t', 'f', 'd', 't'})
		if tfdt == nil {
			return errors.New("fragment has no decode timestamp")
		}
		stamp, err := TfdtTime(tfdt)
		if err != nil {
			return err
		}
		origin, exists := s.origin[tfhd.TrackID]
		if !exists {
			s.origin[tfhd.TrackID] = stamp
			origin = stamp
		}
		if stamp < origin {
			return errors.New("non-monotonic track origin")
		}
		if err := SetTfdtTime(tfdt, stamp-origin); err != nil {
			return err
		}
	}
	if mux {
		mfhd := moof.Child(FourCC{'m', 'f', 'h', 'd'})
		if mfhd == nil {
			return errors.New("moof has no mfhd")
		}
		if len(mfhd.Data) < 8 {
			return errors.New("truncated mfhd")
		}
		put32(mfhd.Data, 4, *sequence)
		*sequence = *sequence + 1
		for _, traf := range moof.All(FourCC{'t', 'r', 'a', 'f'}) {
			tfhdAtom := traf.Child(FourCC{'t', 'f', 'h', 'd'})
			if tfhdAtom == nil {
				return errors.New("traf has no tfhd")
			}
			tfhd, err := ParseTfhd(tfhdAtom)
			if err != nil {
				return err
			}
			newID, ok := s.ids[tfhd.TrackID]
			if !ok {
				return fmt.Errorf("unknown track %d", tfhd.TrackID)
			}
			if err := SetTfhdTrackID(tfhdAtom, newID); err != nil {
				return err
			}
		}
	}
	return nil
}

func (s *MVStream) muxedInit() ([]*Atom, error) {
	cloned := make([]*Atom, len(s.init))
	for i, a := range s.init {
		cloned[i] = a.Clone()
	}
	moov, err := findMoov(cloned)
	if err != nil {
		return nil, err
	}
	for _, trak := range moov.All(FourCC{'t', 'r', 'a', 'k'}) {
		id, err := TkhdTrackID(trak)
		if err != nil {
			return nil, err
		}
		tkhd, err := trak.Req(FourCC{'t', 'k', 'h', 'd'})
		if err != nil {
			return nil, err
		}
		at := 12
		if tkhd.Version() == 1 {
			at = 20
		}
		put32(tkhd.Data, at, s.ids[id])
	}
	mvex, err := moov.Req(FourCC{'m', 'v', 'e', 'x'})
	if err != nil {
		return nil, err
	}
	for _, trexAtom := range mvex.All(FourCC{'t', 'r', 'e', 'x'}) {
		trex, err := ParseTrex(trexAtom)
		if err != nil {
			return nil, err
		}
		if err := SetTrexTrackID(trexAtom, s.ids[trex.TrackID]); err != nil {
			return nil, err
		}
	}
	return cloned, nil
}

func singleTrunOffset(moof *Atom, mdatHeader uint64) {
	count := 0
	for _, traf := range moof.All(FourCC{'t', 'r', 'a', 'f'}) {
		count += len(traf.All(FourCC{'t', 'r', 'u', 'n'}))
	}
	if count != 1 {
		return
	}
	offset := int32(moof.Size() + mdatHeader)
	for _, traf := range moof.All(FourCC{'t', 'r', 'a', 'f'}) {
		for _, trun := range traf.All(FourCC{'t', 'r', 'u', 'n'}) {
			SetTrunDataOffset(trun, offset)
		}
	}
}

func setVersionedField(atom *Atom, v0At, v1At int, value uint64) {
	if atom.Version() == 1 {
		put64(atom.Data, v1At, value)
	} else {
		put32(atom.Data, v0At, uint32(value))
	}
}

func atomTimescale(atom *Atom) uint32 {
	if atom.Version() == 1 {
		return be32(atom.Data, 20)
	}
	return be32(atom.Data, 12)
}

func MuxInit(video, audio *MVStream, duration float64) ([]byte, error) {
	merged, err := video.muxedInit()
	if err != nil {
		return nil, err
	}
	other, err := audio.muxedInit()
	if err != nil {
		return nil, err
	}
	otherMoov, err := findMoov(other)
	if err != nil {
		return nil, err
	}
	moov, err := findMoov(merged)
	if err != nil {
		return nil, err
	}

	otherTraks := otherMoov.All(FourCC{'t', 'r', 'a', 'k'})
	otherMvex, err := otherMoov.Req(FourCC{'m', 'v', 'e', 'x'})
	if err != nil {
		return nil, err
	}
	otherTrexs := otherMvex.All(FourCC{'t', 'r', 'e', 'x'})

	for _, trak := range otherTraks {
		clonedTrak := trak.Clone()
		last := -1
		for i, c := range moov.Children {
			if c.Kind == (FourCC{'t', 'r', 'a', 'k'}) {
				last = i
			}
		}
		if last > 0 && last < len(moov.Children)-1 {
			moov.Children = append(moov.Children, nil)
			copy(moov.Children[last+2:], moov.Children[last+1:])
			moov.Children[last+1] = clonedTrak
		} else {
			moov.Children = append(moov.Children, clonedTrak)
		}
	}

	mvex, err := moov.Req(FourCC{'m', 'v', 'e', 'x'})
	if err != nil {
		return nil, err
	}
	for _, t := range otherTrexs {
		mvex.Children = append(mvex.Children, t.Clone())
	}

	mvhd, err := moov.Req(FourCC{'m', 'v', 'h', 'd'})
	if err != nil {
		return nil, err
	}
	movieDur := uint64(duration * float64(atomTimescale(mvhd)))
	var nextID uint32 = 1

	for _, trak := range moov.All(FourCC{'t', 'r', 'a', 'k'}) {
		id, err := TkhdTrackID(trak)
		if err != nil {
			return nil, err
		}
		tkhd, err := trak.Req(FourCC{'t', 'k', 'h', 'd'})
		if err != nil {
			return nil, err
		}
		setVersionedField(tkhd, 20, 28, movieDur)

		mdhd, err := trak.Req(FourCC{'m', 'd', 'i', 'a'}, FourCC{'m', 'd', 'h', 'd'})
		if err != nil {
			return nil, err
		}
		mediaDur := uint64(duration * float64(atomTimescale(mdhd)))
		setVersionedField(mdhd, 16, 24, mediaDur)
		if id >= nextID {
			nextID = id + 1
		}
	}

	setVersionedField(mvhd, 16, 24, movieDur)
	nextAt := 96
	if mvhd.Version() == 1 {
		nextAt = 108
	}
	put32(mvhd.Data, nextAt, nextID)
	return encodeAtoms(merged), nil
}

func CountMoof(raw []byte) (uint32, error) {
	spans, err := ListBMFFSpans(raw, 0, len(raw))
	if err != nil {
		return 0, err
	}
	var n uint32
	for _, s := range spans {
		if s.Kind == (FourCC{'m', 'o', 'o', 'f'}) {
			n++
		}
	}
	return n, nil
}
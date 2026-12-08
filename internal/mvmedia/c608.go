package mvmedia

import (
	"encoding/binary"
	"fmt"
)

const c608NullPair byte = 0x80

func c608Valid(b []byte) bool {
	if len(b) <= 8 {
		return true
	}
	if len(b) < 10 {
		return false
	}
	for len(b) >= 10 {
		sz := int(be32(b, 0))
		if sz < 10 || sz > len(b) || sz%2 != 0 {
			return false
		}
		b = b[sz:]
	}
	return true
}

func c608Repair(b []byte) bool {
	if len(b) < 10 {
		return false
	}
	sz := len(b) &^ 1
	binary.BigEndian.PutUint32(b[0:4], uint32(sz))
	copy(b[4:8], "cdat")
	for i := 8; i < sz; i++ {
		b[i] = c608NullPair
	}
	for i := sz; i < len(b); i++ {
		b[i] = 0
	}
	return true
}

func C608Tracks(moov *Atom) (map[uint32]*Trex, error) {
	out := make(map[uint32]*Trex)
	for _, trak := range moov.All(FourCC{'t', 'r', 'a', 'k'}) {
		stsd := trak.Path(FourCC{'m', 'd', 'i', 'a'}, FourCC{'m', 'i', 'n', 'f'}, FourCC{'s', 't', 'b', 'l'}, FourCC{'s', 't', 's', 'd'})
		if stsd == nil {
			continue
		}
		hasC608 := false
		for _, e := range stsd.Children {
			if e.Kind == (FourCC{'c', '6', '0', '8'}) {
				hasC608 = true
				break
			}
		}
		if !hasC608 {
			continue
		}
		id, err := TkhdTrackID(trak)
		if err != nil {
			return nil, err
		}
		var trexPtr *Trex
		if mvex := moov.Child(FourCC{'m', 'v', 'e', 'x'}); mvex != nil {
			for _, tAtom := range mvex.All(FourCC{'t', 'r', 'e', 'x'}) {
				t, err := ParseTrex(tAtom)
				if err != nil {
					return nil, err
				}
				if t.TrackID == id {
					cp := t
					trexPtr = &cp
				}
			}
		}
		out[id] = trexPtr
	}
	return out, nil
}

func C608RepairFragment(moof *Atom, moofStart uint64, mdat []byte, mdatPayloadStart uint64, tracks map[uint32]*Trex) (int, error) {
	if len(tracks) == 0 {
		return 0, nil
	}
	repaired := 0
	for _, traf := range moof.All(FourCC{'t', 'r', 'a', 'f'}) {
		tfhd, err := TrafTfhd(traf)
		if err != nil {
			return 0, err
		}
		trex, ok := tracks[tfhd.TrackID]
		if !ok {
			continue
		}
		base := moofStart
		if tfhd.HasBaseOffset {
			base = tfhd.BaseDataOffset
		}
		var defSize uint32
		if tfhd.HasSize {
			defSize = tfhd.Size
		} else if trex != nil {
			defSize = trex.Size
		}

		offset := base
		for _, trunAtom := range traf.All(FourCC{'t', 'r', 'u', 'n'}) {
			trun, err := ParseTrun(trunAtom)
			if err != nil {
				return 0, err
			}
			if trun.Has(trunDataOffset) {
				offset = uint64(int64(base) + int64(trun.DataOffset))
			}
			for _, s := range trun.Samples {
				n := uint64(defSize)
				if trun.Has(trunSize) {
					n = uint64(s.Size)
				}
				if offset < mdatPayloadStart || offset+n > mdatPayloadStart+uint64(len(mdat)) {
					return 0, fmt.Errorf("caption track %d sample outside mdat", tfhd.TrackID)
				}
				at := int(offset - mdatPayloadStart)
				sample := mdat[at : at+int(n)]
				if !c608Valid(sample) && c608Repair(sample) {
					repaired++
				}
				offset += n
			}
		}
	}
	return repaired, nil
}
package mvmedia

import (
	"encoding/binary"
	"errors"
	"fmt"
)

const (
	tfhdBaseDataOffset         uint32 = 0x01
	tfhdSampleDescriptionIndex uint32 = 0x02
	tfhdDefaultDuration        uint32 = 0x08
	tfhdDefaultSize            uint32 = 0x10
	tfhdDefaultFlags           uint32 = 0x20

	trunDataOffset       uint32 = 0x01
	trunFirstSampleFlags uint32 = 0x04
	trunDuration         uint32 = 0x100
	trunSize             uint32 = 0x200
	trunFlags            uint32 = 0x400
	trunCTO              uint32 = 0x800
)

type Tfhd struct {
	TrackID        uint32
	Flags          uint32
	HasBaseOffset  bool
	BaseDataOffset uint64
	HasDescription bool
	Description    uint32
	HasDuration    bool
	Duration       uint32
	HasSize        bool
	Size           uint32
	HasSampleFlags bool
	SampleFlags    uint32
}

func ParseTfhd(atom *Atom) (Tfhd, error) {
	r := newBMFFReader(atom.Data)
	vf, err := r.u32()
	if err != nil {
		return Tfhd{}, err
	}
	flags := vf & 0x00ffffff
	tid, err := r.u32()
	if err != nil {
		return Tfhd{}, err
	}
	t := Tfhd{TrackID: tid, Flags: flags}
	if (flags & tfhdBaseDataOffset) != 0 {
		v, err := r.u64()
		if err != nil {
			return Tfhd{}, err
		}
		t.HasBaseOffset = true
		t.BaseDataOffset = v
	}
	if (flags & tfhdSampleDescriptionIndex) != 0 {
		v, err := r.u32()
		if err != nil {
			return Tfhd{}, err
		}
		t.HasDescription = true
		t.Description = v
	}
	if (flags & tfhdDefaultDuration) != 0 {
		v, err := r.u32()
		if err != nil {
			return Tfhd{}, err
		}
		t.HasDuration = true
		t.Duration = v
	}
	if (flags & tfhdDefaultSize) != 0 {
		v, err := r.u32()
		if err != nil {
			return Tfhd{}, err
		}
		t.HasSize = true
		t.Size = v
	}
	if (flags & tfhdDefaultFlags) != 0 {
		v, err := r.u32()
		if err != nil {
			return Tfhd{}, err
		}
		t.HasSampleFlags = true
		t.SampleFlags = v
	}
	return t, nil
}

func SetTfhdTrackID(atom *Atom, id uint32) error {
	if len(atom.Data) < 8 {
		return errors.New("truncated tfhd")
	}
	put32(atom.Data, 4, id)
	return nil
}

func TrafTfhd(traf *Atom) (Tfhd, error) {
	tfhd := traf.Child(FourCC{'t', 'f', 'h', 'd'})
	if tfhd == nil {
		return Tfhd{}, errors.New("traf has no tfhd")
	}
	return ParseTfhd(tfhd)
}

type Trex struct {
	TrackID     uint32
	Description uint32
	Duration    uint32
	Size        uint32
	Flags       uint32
}

func ParseTrex(atom *Atom) (Trex, error) {
	r := newBMFFReader(atom.Data)
	if _, err := r.u32(); err != nil {
		return Trex{}, err
	}
	tid, err := r.u32()
	if err != nil {
		return Trex{}, err
	}
	desc, err := r.u32()
	if err != nil {
		return Trex{}, err
	}
	dur, err := r.u32()
	if err != nil {
		return Trex{}, err
	}
	sz, err := r.u32()
	if err != nil {
		return Trex{}, err
	}
	fl, err := r.u32()
	if err != nil {
		return Trex{}, err
	}
	return Trex{TrackID: tid, Description: desc, Duration: dur, Size: sz, Flags: fl}, nil
}

func SetTrexTrackID(atom *Atom, id uint32) error {
	if len(atom.Data) < 8 {
		return errors.New("truncated trex")
	}
	put32(atom.Data, 4, id)
	return nil
}

type FragSample struct {
	Flags    uint32
	Duration uint32
	Size     uint32
	CTO      int32
}

type Trun struct {
	Flags      uint32
	DataOffset int32
	Samples    []FragSample
}

func (t *Trun) Has(flag uint32) bool {
	return (t.Flags & flag) != 0
}

func ParseTrun(atom *Atom) (Trun, error) {
	b := atom.Data
	r := newBMFFReader(b)
	vf, err := r.u32()
	if err != nil {
		return Trun{}, err
	}
	flags := vf & 0x00ffffff
	count, err := r.u32()
	if err != nil {
		return Trun{}, err
	}

	var per uint64
	for _, f := range []uint32{trunDuration, trunSize, trunFlags, trunCTO} {
		if (flags & f) != 0 {
			per += 4
		}
	}
	var fixed uint64 = 8
	if (flags & trunDataOffset) != 0 {
		fixed += 4
	}
	if (flags & trunFirstSampleFlags) != 0 {
		fixed += 4
	}
	if uint64(len(b)) != fixed+per*uint64(count) {
		return Trun{}, fmt.Errorf("trun: expected size %d, got %d", fixed+per*uint64(count)+8, len(b)+8)
	}
	if count > 1024 && per == 0 {
		return Trun{}, fmt.Errorf("trun: sampleCount %d is big but no sample data present", count)
	}

	t := Trun{Flags: flags}
	if (flags & trunDataOffset) != 0 {
		off, err := r.u32()
		if err != nil {
			return Trun{}, err
		}
		t.DataOffset = int32(off)
	}
	hasFirst := false
	var first uint32
	if (flags & trunFirstSampleFlags) != 0 {
		first, err = r.u32()
		if err != nil {
			return Trun{}, err
		}
		hasFirst = true
	}

	t.Samples = make([]FragSample, 0, count)
	for i := uint32(0); i < count; i++ {
		var s FragSample
		if (flags & trunDuration) != 0 {
			s.Duration, err = r.u32()
			if err != nil {
				return Trun{}, err
			}
		}
		if (flags & trunSize) != 0 {
			s.Size, err = r.u32()
			if err != nil {
				return Trun{}, err
			}
		}
		if (flags & trunFlags) != 0 {
			s.Flags, err = r.u32()
			if err != nil {
				return Trun{}, err
			}
		} else if hasFirst && i == 0 {
			s.Flags = first
		}
		if (flags & trunCTO) != 0 {
			cto, err := r.u32()
			if err != nil {
				return Trun{}, err
			}
			s.CTO = int32(cto)
		}
		t.Samples = append(t.Samples, s)
	}
	return t, nil
}

func (t *Trun) FillDefaults(tfhd Tfhd, trex *Trex) uint64 {
	var duration, size, flags uint32
	if tfhd.HasDuration {
		duration = tfhd.Duration
	} else if trex != nil {
		duration = trex.Duration
	}
	if tfhd.HasSize {
		size = tfhd.Size
	} else if trex != nil {
		size = trex.Size
	}
	if tfhd.HasSampleFlags {
		flags = tfhd.SampleFlags
	} else if trex != nil {
		flags = trex.Flags
	}

	hasDur := t.Has(trunDuration)
	hasSize := t.Has(trunSize)
	hasFlags := t.Has(trunFlags)
	hasFirst := t.Has(trunFirstSampleFlags)

	var total uint64
	for i := range t.Samples {
		if !hasDur {
			t.Samples[i].Duration = duration
		}
		total += uint64(t.Samples[i].Duration)
		if !hasSize {
			t.Samples[i].Size = size
		}
		if !hasFlags && (i > 0 || !hasFirst) {
			t.Samples[i].Flags = flags
		}
	}
	return total
}

func SetTrunDataOffset(atom *Atom, offset int32) {
	if len(atom.Data) >= 12 && (be32(atom.Data, 0)&trunDataOffset) != 0 {
		put32(atom.Data, 8, uint32(offset))
	}
}

func GetTrunDataOffset(atom *Atom) (int32, bool) {
	if len(atom.Data) >= 12 && (be32(atom.Data, 0)&trunDataOffset) != 0 {
		return int32(be32(atom.Data, 8)), true
	}
	return 0, false
}

func TfdtTime(atom *Atom) (uint64, error) {
	r := newBMFFReader(atom.Data)
	ver, err := r.u8()
	if err != nil {
		return 0, err
	}
	if _, err := r.take(3); err != nil {
		return 0, err
	}
	if ver == 1 {
		return r.u64()
	}
	v, err := r.u32()
	return uint64(v), err
}

func SetTfdtTime(atom *Atom, t uint64) error {
	if len(atom.Data) >= 12 && atom.Data[0] == 1 {
		put64(atom.Data, 4, t)
		return nil
	}
	if len(atom.Data) >= 8 {
		put32(atom.Data, 4, uint32(t))
		return nil
	}
	return errors.New("truncated tfdt")
}

type Sbgp struct {
	Version      byte
	Flags        uint32
	GroupingType FourCC
	Parameter    uint32
	Counts       []uint32
	Indices      []uint32
}

func ParseSbgp(atom *Atom) (Sbgp, error) {
	r := newBMFFReader(atom.Data)
	vf, err := r.u32()
	if err != nil {
		return Sbgp{}, err
	}
	s := Sbgp{
		Version: byte(vf >> 24),
		Flags:   vf & 0x00ffffff,
	}
	gt, err := r.take(4)
	if err != nil {
		return Sbgp{}, err
	}
	copy(s.GroupingType[:], gt)
	if s.Version == 1 {
		s.Parameter, err = r.u32()
		if err != nil {
			return Sbgp{}, err
		}
	}
	n, err := r.u32()
	if err != nil {
		return Sbgp{}, err
	}
	s.Counts = make([]uint32, 0, n)
	s.Indices = make([]uint32, 0, n)
	for i := uint32(0); i < n; i++ {
		c, err := r.u32()
		if err != nil {
			return Sbgp{}, err
		}
		idx, err := r.u32()
		if err != nil {
			return Sbgp{}, err
		}
		s.Counts = append(s.Counts, c)
		s.Indices = append(s.Indices, idx)
	}
	return s, nil
}

func (s Sbgp) Encode() *Atom {
	vf := versionFlags(s.Version, s.Flags)
	b := make([]byte, 0, 16+len(s.Counts)*8)
	b = append(b, vf[:]...)
	b = append(b, s.GroupingType[:]...)
	if s.Version == 1 {
		var tmp [4]byte
		binary.BigEndian.PutUint32(tmp[:], s.Parameter)
		b = append(b, tmp[:]...)
	}
	var cnt [4]byte
	binary.BigEndian.PutUint32(cnt[:], uint32(len(s.Counts)))
	b = append(b, cnt[:]...)
	for i := range s.Counts {
		var pair [8]byte
		binary.BigEndian.PutUint32(pair[0:4], s.Counts[i])
		binary.BigEndian.PutUint32(pair[4:8], s.Indices[i])
		b = append(b, pair[:]...)
	}
	return NewDataAtom(FourCC{'s', 'b', 'g', 'p'}, b)
}

func SgpdGroupingType(atom *Atom) (FourCC, bool) {
	if len(atom.Data) < 8 {
		return FourCC{}, false
	}
	var f FourCC
	copy(f[:], atom.Data[4:8])
	return f, true
}
package mvmedia

import (
	"bytes"
	"encoding/binary"
	"errors"
	"fmt"
	"strings"
)

type FourCC [4]byte

func FourCCOf(s string) FourCC {
	var f FourCC
	copy(f[:], s)
	return f
}

func (f FourCC) String() string {
	return string(f[:])
}

type Atom struct {
	Kind     FourCC
	IsTree   bool
	Data     []byte
	Children []*Atom
}

type Span struct {
	Kind   FourCC
	Start  int
	Header int
	End    int
}

func (s Span) PayloadStart() int {
	return s.Start + s.Header
}

func be16(b []byte, at int) uint16 {
	return binary.BigEndian.Uint16(b[at : at+2])
}

func be32(b []byte, at int) uint32 {
	return binary.BigEndian.Uint32(b[at : at+4])
}

func be64(b []byte, at int) uint64 {
	return binary.BigEndian.Uint64(b[at : at+8])
}

func put32(b []byte, at int, v uint32) {
	binary.BigEndian.PutUint32(b[at:at+4], v)
}

func put64(b []byte, at int, v uint64) {
	binary.BigEndian.PutUint64(b[at:at+8], v)
}

func ReadBMFFHeader(data []byte, at, end int) (Span, error) {
	if end-at < 8 {
		return Span{}, errors.New("truncated box header")
	}
	size := uint64(be32(data, at))
	var kind FourCC
	copy(kind[:], data[at+4:at+8])
	hdr := 8
	if size == 1 {
		if end-at < 16 {
			return Span{}, errors.New("truncated large box header")
		}
		size = be64(data, at+8)
		hdr = 16
	} else if size == 0 {
		size = uint64(end - at)
	}
	if size < uint64(hdr) || size > uint64(end-at) {
		return Span{}, fmt.Errorf("invalid %s box size %d", kind.String(), size)
	}
	return Span{
		Kind:   kind,
		Start:  at,
		Header: hdr,
		End:    at + int(size),
	}, nil
}

func ListBMFFSpans(data []byte, start, end int) ([]Span, error) {
	var out []Span
	at := start
	for at < end {
		s, err := ReadBMFFHeader(data, at, end)
		if err != nil {
			return nil, err
		}
		at = s.End
		out = append(out, s)
	}
	return out, nil
}

func containerHead(kind FourCC, payload []byte) (int, bool) {
	switch kind {
	case FourCC{'m', 'o', 'o', 'v'},
		FourCC{'t', 'r', 'a', 'k'},
		FourCC{'m', 'd', 'i', 'a'},
		FourCC{'m', 'i', 'n', 'f'},
		FourCC{'s', 't', 'b', 'l'},
		FourCC{'d', 'i', 'n', 'f'},
		FourCC{'e', 'd', 't', 's'},
		FourCC{'m', 'v', 'e', 'x'},
		FourCC{'m', 'o', 'o', 'f'},
		FourCC{'t', 'r', 'a', 'f'},
		FourCC{'u', 'd', 't', 'a'},
		FourCC{'s', 'i', 'n', 'f'},
		FourCC{'s', 'c', 'h', 'i'}:
		return 0, true
	case FourCC{'s', 't', 's', 'd'}:
		return 8, true
	case FourCC{'e', 'n', 'c', 'v'}:
		return 78, true
	case FourCC{'e', 'n', 'c', 'a'}:
		if len(payload) >= 10 {
			switch be16(payload, 8) {
			case 1:
				return 44, true
			case 2:
				return 64, true
			}
		}
		return 28, true
	case FourCC{'m', 'e', 't', 'a'}:
		if bytes.HasPrefix(payload, []byte("hdlr")) {
			return 0, true
		}
		return 4, true
	default:
		return 0, false
	}
}

func ParseBMFF(data []byte) ([]*Atom, error) {
	spans, err := ListBMFFSpans(data, 0, len(data))
	if err != nil {
		return nil, err
	}
	out := make([]*Atom, 0, len(spans))
	for _, s := range spans {
		a, err := AtomFromSpan(data, s)
		if err != nil {
			return nil, err
		}
		out = append(out, a)
	}
	return out, nil
}

func NewDataAtom(kind FourCC, payload []byte) *Atom {
	cp := make([]byte, len(payload))
	copy(cp, payload)
	return &Atom{Kind: kind, IsTree: false, Data: cp}
}

func NewTreeAtom(kind FourCC, head []byte, children []*Atom) *Atom {
	cp := make([]byte, len(head))
	copy(cp, head)
	return &Atom{Kind: kind, IsTree: true, Data: cp, Children: children}
}

func AtomFromSpan(data []byte, s Span) (*Atom, error) {
	payload := data[s.PayloadStart():s.End]
	if head, ok := containerHead(s.Kind, payload); ok {
		if head > len(payload) {
			return nil, fmt.Errorf("truncated %s box", s.Kind.String())
		}
		childSpans, err := ListBMFFSpans(payload, head, len(payload))
		if err != nil {
			return nil, fmt.Errorf("%s children: %w", s.Kind.String(), err)
		}
		children := make([]*Atom, 0, len(childSpans))
		for _, cs := range childSpans {
			ca, err := AtomFromSpan(payload, cs)
			if err != nil {
				return nil, fmt.Errorf("%s children: %w", s.Kind.String(), err)
			}
			children = append(children, ca)
		}
		return NewTreeAtom(s.Kind, payload[:head], children), nil
	}
	return NewDataAtom(s.Kind, payload), nil
}

func (a *Atom) Clone() *Atom {
	if a == nil {
		return nil
	}
	cp := &Atom{
		Kind:   a.Kind,
		IsTree: a.IsTree,
		Data:   make([]byte, len(a.Data)),
	}
	copy(cp.Data, a.Data)
	if a.IsTree {
		cp.Children = make([]*Atom, len(a.Children))
		for i, c := range a.Children {
			cp.Children[i] = c.Clone()
		}
	}
	return cp
}

func (a *Atom) Equal(other *Atom) bool {
	if a == other {
		return true
	}
	if a == nil || other == nil {
		return false
	}
	if a.Kind != other.Kind || a.IsTree != other.IsTree || !bytes.Equal(a.Data, other.Data) {
		return false
	}
	if len(a.Children) != len(other.Children) {
		return false
	}
	for i := range a.Children {
		if !a.Children[i].Equal(other.Children[i]) {
			return false
		}
	}
	return true
}

func (a *Atom) Size() uint64 {
	var payload uint64
	if !a.IsTree {
		payload = uint64(len(a.Data))
	} else {
		payload = uint64(len(a.Data))
		for _, c := range a.Children {
			payload += c.Size()
		}
	}
	if payload+8 > 0xffffffff {
		return payload + 16
	}
	return payload + 8
}

func (a *Atom) Encode(out *[]byte) {
	size := a.Size()
	if size > 0xffffffff {
		var hdr [16]byte
		binary.BigEndian.PutUint32(hdr[0:4], 1)
		copy(hdr[4:8], a.Kind[:])
		binary.BigEndian.PutUint64(hdr[8:16], size)
		*out = append(*out, hdr[:]...)
	} else {
		var hdr [8]byte
		binary.BigEndian.PutUint32(hdr[0:4], uint32(size))
		copy(hdr[4:8], a.Kind[:])
		*out = append(*out, hdr[:]...)
	}
	*out = append(*out, a.Data...)
	if a.IsTree {
		for _, c := range a.Children {
			c.Encode(out)
		}
	}
}

func (a *Atom) ToBytes() []byte {
	out := make([]byte, 0, a.Size())
	a.Encode(&out)
	return out
}

func (a *Atom) Child(kind FourCC) *Atom {
	if !a.IsTree {
		return nil
	}
	for _, c := range a.Children {
		if c.Kind == kind {
			return c
		}
	}
	return nil
}

func (a *Atom) All(kind FourCC) []*Atom {
	if !a.IsTree {
		return nil
	}
	var out []*Atom
	for _, c := range a.Children {
		if c.Kind == kind {
			out = append(out, c)
		}
	}
	return out
}

func (a *Atom) Path(path ...FourCC) *Atom {
	cur := a
	for _, k := range path {
		if cur == nil {
			return nil
		}
		cur = cur.Child(k)
	}
	return cur
}

func (a *Atom) Req(path ...FourCC) (*Atom, error) {
	got := a.Path(path...)
	if got == nil {
		names := make([]string, len(path))
		for i, k := range path {
			names[i] = k.String()
		}
		return nil, fmt.Errorf("missing %s box", strings.Join(names, "/"))
	}
	return got, nil
}

func (a *Atom) Version() byte {
	if len(a.Data) == 0 {
		return 0
	}
	return a.Data[0]
}

func (a *Atom) Flags() uint32 {
	if len(a.Data) < 4 {
		return 0
	}
	return be32(a.Data, 0) & 0x00ffffff
}

type bmffReader struct {
	b  []byte
	at int
}

func newBMFFReader(b []byte) *bmffReader {
	return &bmffReader{b: b}
}

func (r *bmffReader) left() int {
	if r.at >= len(r.b) {
		return 0
	}
	return len(r.b) - r.at
}

func (r *bmffReader) take(n int) ([]byte, error) {
	if r.left() < n {
		return nil, errors.New("truncated box payload")
	}
	s := r.b[r.at : r.at+n]
	r.at += n
	return s, nil
}

func (r *bmffReader) u8() (byte, error) {
	b, err := r.take(1)
	if err != nil {
		return 0, err
	}
	return b[0], nil
}

func (r *bmffReader) u16() (uint16, error) {
	b, err := r.take(2)
	if err != nil {
		return 0, err
	}
	return be16(b, 0), nil
}

func (r *bmffReader) u32() (uint32, error) {
	b, err := r.take(4)
	if err != nil {
		return 0, err
	}
	return be32(b, 0), nil
}

func (r *bmffReader) u64() (uint64, error) {
	b, err := r.take(8)
	if err != nil {
		return 0, err
	}
	return be64(b, 0), nil
}

func versionFlags(version byte, flags uint32) [4]byte {
	var out [4]byte
	binary.BigEndian.PutUint32(out[:], (uint32(version)<<24)|(flags&0x00ffffff))
	return out
}
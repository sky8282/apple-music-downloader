package mvmedia

import (
	"bufio"
	"encoding/binary"
	"errors"
	"fmt"
	"io"
	"math"
	"math/bits"
	"os"
	"sort"
)

const (
	defragMdatHeader     uint64 = 8
	defragMaxMdatPayload uint64 = (1 << 31) - 1 - defragMdatHeader
	defragStcoLimit      uint64 = math.MaxUint32 - (64 << 20)
	defragInterleaveMs   uint64 = 500

	readaheadWindow  = 1 << 20
	readaheadMinRead = 64 << 10
)

type DefragOptions struct {
	MajorBrand       FourCC
	MinorVersion     uint32
	CompatibleBrands []FourCC
	Tags             []byte
}

func SongDefragOptions() DefragOptions {
	return DefragOptions{
		MajorBrand:   FourCC{'M', '4', 'A', ' '},
		MinorVersion: 1,
		CompatibleBrands: []FourCC{
			{'M', '4', 'A', ' '},
			{'m', 'p', '4', '2'},
			{'i', 's', 'o', 'm'},
			{'i', 's', 'o', '5'},
		},
	}
}

func MVDefragOptions() DefragOptions {
	return DefragOptions{
		MajorBrand:   FourCC{'i', 's', 'o', 'm'},
		MinorVersion: 0x200,
		CompatibleBrands: []FourCC{
			{'i', 's', 'o', 'm'},
			{'i', 's', 'o', '4'},
		},
	}
}

func (o DefragOptions) WithTags(ilst []byte) DefragOptions {
	o.Tags = ilst
	return o
}

func (o DefragOptions) ftypAtom() *Atom {
	b := make([]byte, 0, 8+len(o.CompatibleBrands)*4)
	b = append(b, o.MajorBrand[:]...)
	var mv [4]byte
	binary.BigEndian.PutUint32(mv[:], o.MinorVersion)
	b = append(b, mv[:]...)
	for _, cb := range o.CompatibleBrands {
		b = append(b, cb[:]...)
	}
	return NewDataAtom(FourCC{'f', 't', 'y', 'p'}, b)
}

type posReader struct {
	src   io.ReaderAt
	size  uint64
	buf   []byte
	start uint64
	n     int
}

func newPosReader(src io.ReaderAt, size int64) *posReader {
	if size < 0 {
		size = 0
	}
	return &posReader{src: src, size: uint64(size)}
}

func (r *posReader) readOnce(p []byte, pos uint64) (int, error) {
	if pos >= r.size {
		return 0, io.ErrUnexpectedEOF
	}
	if len(p) == 0 {
		return 0, nil
	}
	if pos >= r.start && pos < r.start+uint64(r.n) {
		from := int(pos - r.start)
		c := len(p)
		if rem := r.n - from; rem < c {
			c = rem
		}
		copy(p[:c], r.buf[from:from+c])
		return c, nil
	}
	if len(p) >= readaheadMinRead {
		want := uint64(len(p))
		if avail := r.size - pos; avail < want {
			want = avail
		}
		got, err := r.src.ReadAt(p[:int(want)], int64(pos))
		if got > 0 {
			return got, nil
		}
		if err == nil || err == io.EOF {
			return 0, io.ErrUnexpectedEOF
		}
		return 0, err
	}

	want := uint64(readaheadMinRead)
	if r.n > 0 && pos == r.start+uint64(r.n) {
		want = readaheadWindow
	}
	if avail := r.size - pos; avail < want {
		want = avail
	}
	if len(r.buf) < int(want) {
		r.buf = make([]byte, int(want))
	}
	got, err := r.src.ReadAt(r.buf[:int(want)], int64(pos))
	if got == 0 {
		r.n = 0
		if err == nil || err == io.EOF {
			return 0, io.ErrUnexpectedEOF
		}
		return 0, err
	}
	r.start = pos
	r.n = got
	c := len(p)
	if got < c {
		c = got
	}
	copy(p[:c], r.buf[:c])
	return c, nil
}

func (r *posReader) readExactAt(p []byte, pos uint64) error {
	done := 0
	for done < len(p) {
		n, err := r.readOnce(p[done:], pos)
		if err != nil {
			return err
		}
		done += n
		pos += uint64(n)
	}
	return nil
}

func (r *posReader) readVec(pos, length uint64) ([]byte, error) {
	if pos > r.size || length > r.size-pos {
		return nil, io.ErrUnexpectedEOF
	}
	v := make([]byte, int(length))
	if err := r.readExactAt(v, pos); err != nil {
		return nil, err
	}
	return v, nil
}

type defragMdat struct {
	start  uint64
	header uint64
	size   uint64
}

func (m defragMdat) payloadStart() uint64 {
	return m.start + m.header
}

type defragChunk struct {
	mdat        int
	offset      uint64
	size        uint64
	samples     uint32
	description uint32
	startTime   uint64
}

type defragGroupRun struct {
	groupingType FourCC
	version      byte
	flags        uint32
	parameter    uint32
	count        uint32
	index        uint32
}

type defragTrack struct {
	id        uint32
	timescale uint32
	samples   []FragSample
	chunks    []defragChunk
	groups    []defragGroupRun
	duration  uint64
}

type defragFragment struct {
	moof  *Atom
	start uint64
	mdat  int
}

type defragParsed struct {
	ftyp      bool
	moov      *Atom
	fragments []defragFragment
	mdats     []defragMdat
}

type defragChunkRef struct {
	track int
	chunk int
}

func DefragmentFile(inputPath, outputPath string, opts DefragOptions) error {
	inFile, err := os.Open(inputPath)
	if err != nil {
		return err
	}
	defer inFile.Close()

	st, err := inFile.Stat()
	if err != nil {
		return err
	}
	outFile, err := os.Create(outputPath)
	if err != nil {
		return err
	}
	defer func() {
		if outFile != nil {
			_ = outFile.Close()
		}
	}()

	if err := Defragment(inFile, st.Size(), outFile, opts); err != nil {
		_ = outFile.Close()
		outFile = nil
		_ = os.Remove(outputPath)
		return err
	}
	err = outFile.Close()
	outFile = nil
	return err
}

func Defragment(input io.ReaderAt, inputSize int64, output io.Writer, opts DefragOptions) error {
	r := newPosReader(input, inputSize)
	parsed, err := defragParseFile(r)
	if err != nil {
		return fmt.Errorf("decode fragmented MP4: %w", err)
	}
	if len(parsed.fragments) == 0 {
		return errors.New("input is not a fragmented MP4")
	}
	if !parsed.ftyp {
		return errors.New("input has no ftyp")
	}
	moov := parsed.moov
	if moov == nil {
		return errors.New("fragmented MP4 has no initialization moov")
	}
	if moov.Child(FourCC{'m', 'v', 'h', 'd'}) == nil {
		return errors.New("moov has no mvhd")
	}
	if moov.Child(FourCC{'t', 'r', 'a', 'k'}) == nil {
		return errors.New("moov has no tracks")
	}
	if moov.Child(FourCC{'m', 'v', 'e', 'x'}) == nil {
		return errors.New("fragmented MP4 has no mvex")
	}

	tracks, err := defragCollectTracks(moov, parsed.fragments, parsed.mdats)
	if err != nil {
		return fmt.Errorf("collect fragmented samples: %w", err)
	}
	if err := defragValidateSourceRanges(tracks); err != nil {
		return fmt.Errorf("validate source ranges: %w", err)
	}
	defragSplitChunksForInterleave(tracks, defragInterleaveMs)
	if err := defragBuildProgressiveMoov(moov, tracks); err != nil {
		return fmt.Errorf("build progressive moov: %w", err)
	}

	kept := moov.Children[:0]
	for _, c := range moov.Children {
		if c.Kind != (FourCC{'m', 'v', 'e', 'x'}) {
			kept = append(kept, c)
		}
	}
	moov.Children = kept

	ftyp := opts.ftypAtom()
	if err := defragEnsureTagMetadata(moov, opts.Tags); err != nil {
		return fmt.Errorf("write tags: %w", err)
	}

	order := defragWriteOrder(tracks)
	mdatSizes, err := defragPlanMdats(tracks, order)
	if err != nil {
		return fmt.Errorf("plan output mdat boxes: %w", err)
	}
	if err := defragInstallChunkOffsets(ftyp.Size(), moov, tracks, order); err != nil {
		return fmt.Errorf("calculate output chunk offsets: %w", err)
	}
	if err := defragWriteProgressive(input, inputSize, output, ftyp, moov, tracks, parsed.mdats, order, mdatSizes); err != nil {
		return fmt.Errorf("write progressive MP4: %w", err)
	}
	return nil
}

func defragParseFile(r *posReader) (*defragParsed, error) {
	p := &defragParsed{}
	var pendingMoof *Atom
	var pendingStart uint64
	var pos uint64

	for pos < r.size {
		headLen := uint64(16)
		if rem := r.size - pos; rem < headLen {
			headLen = rem
		}
		head, err := r.readVec(pos, headLen)
		if err != nil {
			return nil, err
		}
		if len(head) < 8 {
			return nil, errors.New("truncated box header")
		}
		var kind FourCC
		copy(kind[:], head[4:8])
		boxSize := uint64(be32(head, 0))
		hdr := 8
		if boxSize == 1 {
			if len(head) < 16 {
				return nil, errors.New("truncated large box header")
			}
			boxSize = be64(head, 8)
			hdr = 16
		} else if boxSize == 0 {
			boxSize = r.size - pos
		}
		if boxSize < uint64(hdr) || boxSize > r.size-pos {
			return nil, fmt.Errorf("invalid %s box size %d", kind.String(), boxSize)
		}

		switch kind {
		case FourCC{'f', 't', 'y', 'p'}, FourCC{'m', 'o', 'o', 'v'}, FourCC{'m', 'o', 'o', 'f'}:
			raw, err := r.readVec(pos, boxSize)
			if err != nil {
				return nil, err
			}
			sp := Span{Kind: kind, Start: 0, Header: hdr, End: len(raw)}
			atom, err := AtomFromSpan(raw, sp)
			if err != nil {
				return nil, err
			}
			switch kind {
			case FourCC{'f', 't', 'y', 'p'}:
				p.ftyp = true
			case FourCC{'m', 'o', 'o', 'v'}:
				p.moov = atom
			default:
				if pendingMoof != nil {
					return nil, errors.New("fragment has no mdat")
				}
				pendingMoof = atom
				pendingStart = pos
			}
		case FourCC{'m', 'd', 'a', 't'}:
			p.mdats = append(p.mdats, defragMdat{start: pos, header: uint64(hdr), size: boxSize})
			if pendingMoof != nil {
				p.fragments = append(p.fragments, defragFragment{
					moof:  pendingMoof,
					start: pendingStart,
					mdat:  len(p.mdats) - 1,
				})
				pendingMoof = nil
			}
		}
		pos += boxSize
	}
	if pendingMoof != nil {
		return nil, errors.New("fragment has no mdat")
	}
	return p, nil
}

func defragTrakTimescale(trak *Atom) (uint32, error) {
	mdhd, err := trak.Req(FourCC{'m', 'd', 'i', 'a'}, FourCC{'m', 'd', 'h', 'd'})
	if err != nil {
		return 0, err
	}
	at := 12
	if mdhd.Version() == 1 {
		at = 20
	}
	if len(mdhd.Data) < at+4 {
		return 0, errors.New("truncated mdhd")
	}
	return be32(mdhd.Data, at), nil
}

func defragCollectTracks(moov *Atom, fragments []defragFragment, mdats []defragMdat) ([]*defragTrack, error) {
	byID := make(map[uint32]*defragTrack)
	var order []uint32

	for _, trak := range moov.All(FourCC{'t', 'r', 'a', 'k'}) {
		id, err := TkhdTrackID(trak)
		if err != nil {
			return nil, errors.New("trak has no tkhd")
		}
		mdhd := trak.Path(FourCC{'m', 'd', 'i', 'a'}, FourCC{'m', 'd', 'h', 'd'})
		stsd := trak.Path(FourCC{'m', 'd', 'i', 'a'}, FourCC{'m', 'i', 'n', 'f'}, FourCC{'s', 't', 'b', 'l'}, FourCC{'s', 't', 's', 'd'})
		if mdhd == nil || stsd == nil {
			return nil, fmt.Errorf("track %d has incomplete media/sample table", id)
		}
		if len(stsd.Children) == 0 {
			return nil, fmt.Errorf("track %d has empty stsd", id)
		}
		for _, e := range stsd.Children {
			if e.Kind == (FourCC{'e', 'n', 'c', 'v'}) || e.Kind == (FourCC{'e', 'n', 'c', 'a'}) {
				return nil, fmt.Errorf("track %d is encrypted; encrypted fMP4 is not supported", id)
			}
		}
		ts, err := defragTrakTimescale(trak)
		if err != nil {
			return nil, err
		}
		if ts == 0 {
			return nil, fmt.Errorf("track %d has zero media timescale", id)
		}
		byID[id] = &defragTrack{
			id:        id,
			timescale: ts,
			samples:   make([]FragSample, 0, 4096),
		}
		order = append(order, id)
	}

	mvex, err := moov.Req(FourCC{'m', 'v', 'e', 'x'})
	if err != nil {
		return nil, err
	}
	trexs := make(map[uint32]Trex)
	for _, tAtom := range mvex.All(FourCC{'t', 'r', 'e', 'x'}) {
		trex, err := ParseTrex(tAtom)
		if err != nil {
			return nil, err
		}
		if _, ok := byID[trex.TrackID]; !ok {
			return nil, fmt.Errorf("trex references unknown track %d", trex.TrackID)
		}
		trexs[trex.TrackID] = trex
	}
	for _, id := range order {
		if _, ok := trexs[id]; !ok {
			return nil, fmt.Errorf("track %d has no trex", id)
		}
	}

	for i, frag := range fragments {
		if err := defragCollectFragment(frag, mdats[frag.mdat], frag.mdat, trexs, byID); err != nil {
			return nil, fmt.Errorf("segment 0 fragment %d: %w", i, err)
		}
	}

	out := make([]*defragTrack, 0, len(order))
	for _, id := range order {
		t := byID[id]
		if len(t.samples) == 0 {
			return nil, fmt.Errorf("track %d contains no samples", id)
		}
		out = append(out, t)
	}
	return out, nil
}

func defragCollectFragment(frag defragFragment, mdat defragMdat, mdatIdx int, trexs map[uint32]Trex, tracks map[uint32]*defragTrack) error {
	for _, traf := range frag.moof.All(FourCC{'t', 'r', 'a', 'f'}) {
		tfhd, err := TrafTfhd(traf)
		if err != nil {
			return err
		}
		id := tfhd.TrackID
		td, ok := tracks[id]
		if !ok {
			return fmt.Errorf("traf references unknown track %d", id)
		}
		var trexPtr *Trex
		if tx, exists := trexs[id]; exists {
			trexPtr = &tx
		}
		var desc uint32
		if tfhd.HasDescription {
			desc = tfhd.Description
		} else if trexPtr != nil {
			desc = trexPtr.Description
		}
		if desc == 0 {
			return fmt.Errorf("track %d has sample description index 0", id)
		}

		fragmentStart := len(td.samples)
		for trunIdx, trunAtom := range traf.All(FourCC{'t', 'r', 'u', 'n'}) {
			trun, err := ParseTrun(trunAtom)
			if err != nil {
				return err
			}
			trun.FillDefaults(tfhd, trexPtr)
			if len(trun.Samples) == 0 {
				continue
			}
			offset, err := defragTrunOffset(frag.start, tfhd, trun)
			if err != nil {
				return fmt.Errorf("track %d trun %d: %w", id, trunIdx, err)
			}
			var sz uint64
			for i, s := range trun.Samples {
				if s.Size == 0 {
					return fmt.Errorf("track %d trun %d sample %d has zero size", id, trunIdx, i+1)
				}
				sz += uint64(s.Size)
			}
			if err := defragValidateMdatRange(mdat, offset, sz); err != nil {
				return fmt.Errorf("track %d trun %d: %w", id, trunIdx, err)
			}
			td.chunks = append(td.chunks, defragChunk{
				mdat:        mdatIdx,
				offset:      offset,
				size:        sz,
				samples:     uint32(len(trun.Samples)),
				description: desc,
				startTime:   td.duration,
			})
			for _, s := range trun.Samples {
				td.samples = append(td.samples, s)
				td.duration += uint64(s.Duration)
			}
		}

		sbgps := traf.All(FourCC{'s', 'b', 'g', 'p'})
		if len(sbgps) > 0 {
			sbgp, err := ParseSbgp(sbgps[len(sbgps)-1])
			if err != nil {
				return err
			}
			hasSgpd := len(traf.All(FourCC{'s', 'g', 'p', 'd'})) > 0
			if err := defragCollectSampleGroups(td, sbgp, hasSgpd, fragmentStart); err != nil {
				return fmt.Errorf("track %d: %w", id, err)
			}
		}
	}
	return nil
}

func defragCollectSampleGroups(td *defragTrack, sbgp Sbgp, hasSgpd bool, fragmentStart int) error {
	if sbgp.GroupingType == (FourCC{'r', 'o', 'l', 'l'}) || sbgp.GroupingType == (FourCC{'p', 'r', 'o', 'l'}) {
		return nil
	}
	kind := sbgp.GroupingType.String()
	if sbgp.Version > 1 {
		return fmt.Errorf("sbgp grouping type %q has unsupported version %d", kind, sbgp.Version)
	}
	var covered uint64
	for i := range sbgp.Counts {
		count := sbgp.Counts[i]
		index := sbgp.Indices[i]
		if count == 0 {
			return fmt.Errorf("sbgp grouping type %q entry %d has zero sample count", kind, i+1)
		}
		if covered > math.MaxUint32-uint64(count) {
			return fmt.Errorf("sbgp grouping type %q sample count overflows uint32", kind)
		}
		covered += uint64(count)
		if index >= 65536 {
			if hasSgpd {
				return fmt.Errorf("sbgp grouping type %q uses fragment-local sgpd entry %d, which is not supported", kind, index-65536)
			}
			return fmt.Errorf("sbgp grouping type %q has invalid group description index %d", kind, index)
		}
		td.groups = append(td.groups, defragGroupRun{
			groupingType: sbgp.GroupingType,
			version:      sbgp.Version,
			flags:        sbgp.Flags,
			parameter:    sbgp.Parameter,
			count:        count,
			index:        index,
		})
	}
	fragSamples := uint64(len(td.samples) - fragmentStart)
	if covered != fragSamples {
		return fmt.Errorf("sbgp grouping type %q covers %d samples, but the fragment has %d", kind, covered, fragSamples)
	}
	return nil
}

func defragTrunOffset(moofStart uint64, tfhd Tfhd, trun Trun) (uint64, error) {
	base := int64(moofStart)
	if tfhd.HasBaseOffset {
		if tfhd.BaseDataOffset > math.MaxInt64 {
			return 0, errors.New("base-data-offset exceeds int64 range")
		}
		base = int64(tfhd.BaseDataOffset)
	}
	if trun.Has(trunDataOffset) {
		base += int64(trun.DataOffset)
	}
	if base < 0 {
		return 0, fmt.Errorf("calculated negative media data offset %d", base)
	}
	return uint64(base), nil
}

func defragValidateMdatRange(mdat defragMdat, offset, size uint64) error {
	start := mdat.payloadStart()
	payload := mdat.size - mdat.header
	if offset < start {
		return fmt.Errorf("sample offset %d before mdat payload %d", offset, start)
	}
	rel := offset - start
	if rel > payload {
		return fmt.Errorf("sample offset %d is beyond mdat payload size %d", offset, payload)
	}
	if size > payload-rel {
		return fmt.Errorf("sample range [%d,%d) exceeds mdat payload [%d,%d)", offset, offset+size, start, start+payload)
	}
	return nil
}

func defragValidateSourceRanges(tracks []*defragTrack) error {
	type srcRange struct {
		mdat   int
		start  uint64
		end    uint64
		tid    uint32
		cIndex int
	}
	var ranges []srcRange
	for _, t := range tracks {
		for i, c := range t.chunks {
			ranges = append(ranges, srcRange{mdat: c.mdat, start: c.offset, end: c.offset + c.size, tid: t.id, cIndex: i})
		}
	}
	sort.Slice(ranges, func(i, j int) bool {
		if ranges[i].mdat != ranges[j].mdat {
			return ranges[i].mdat < ranges[j].mdat
		}
		if ranges[i].start != ranges[j].start {
			return ranges[i].start < ranges[j].start
		}
		return ranges[i].end < ranges[j].end
	})
	for i := 1; i < len(ranges); i++ {
		p, c := ranges[i-1], ranges[i]
		if p.mdat == c.mdat && c.start < p.end {
			return fmt.Errorf("overlapping source ranges: track %d chunk %d [%d,%d) and track %d chunk %d [%d,%d)",
				p.tid, p.cIndex, p.start, p.end, c.tid, c.cIndex, c.start, c.end)
		}
	}
	return nil
}

func defragBuildProgressiveMoov(moov *Atom, tracks []*defragTrack) error {
	mvhd, err := moov.Req(FourCC{'m', 'v', 'h', 'd'})
	if err != nil {
		return err
	}
	movieTS := uint64(atomTimescale(mvhd))
	byID := make(map[uint32]*defragTrack, len(tracks))
	for _, t := range tracks {
		byID[t.id] = t
	}

	var maxDur uint64
	for _, trak := range moov.All(FourCC{'t', 'r', 'a', 'k'}) {
		id, err := TkhdTrackID(trak)
		if err != nil {
			return err
		}
		td, ok := byID[id]
		if !ok {
			return fmt.Errorf("track %d is missing collected data", id)
		}
		stsd, err := trak.Req(FourCC{'m', 'd', 'i', 'a'}, FourCC{'m', 'i', 'n', 'f'}, FourCC{'s', 't', 'b', 'l'}, FourCC{'s', 't', 's', 'd'})
		if err != nil {
			return err
		}
		remap := defragMergeDuplicateEntries(stsd)
		descs, err := defragNormalizeDescriptions(td, remap)
		if err != nil {
			return err
		}
		stbl, err := trak.Req(FourCC{'m', 'd', 'i', 'a'}, FourCC{'m', 'i', 'n', 'f'}, FourCC{'s', 't', 'b', 'l'})
		if err != nil {
			return err
		}
		if err := defragRebuildSampleTable(stbl, td, descs); err != nil {
			return err
		}
		mdhd, err := trak.Req(FourCC{'m', 'd', 'i', 'a'}, FourCC{'m', 'd', 'h', 'd'})
		if err != nil {
			return err
		}
		setVersionedField(mdhd, 16, 24, td.duration)
		if movieTS == 0 {
			return errors.New("mvhd has zero timescale")
		}
		dur, err := defragTrackDuration(trak, movieTS, td.duration)
		if err != nil {
			return fmt.Errorf("track %d: %w", id, err)
		}
		tkhd, err := trak.Req(FourCC{'t', 'k', 'h', 'd'})
		if err != nil {
			return err
		}
		setVersionedField(tkhd, 20, 28, dur)
		if dur > maxDur {
			maxDur = dur
		}
	}
	setVersionedField(mvhd, 16, 24, maxDur)
	return nil
}

func defragTrackDuration(trak *Atom, movieTS, mediaDur uint64) (uint64, error) {
	mediaTS32, err := defragTrakTimescale(trak)
	if err != nil {
		return 0, err
	}
	mediaTS := uint64(mediaTS32)
	if mediaTS == 0 {
		return 0, errors.New("mdhd has zero timescale")
	}
	edts := trak.Child(FourCC{'e', 'd', 't', 's'})
	if edts == nil {
		return defragScaleDuration(mediaDur, mediaTS, movieTS)
	}

	type zeroEdit struct {
		elstIdx   int
		at        int
		v1        bool
		mediaTime int64
		rateInt   int16
		rateFrac  int16
	}
	var total uint64
	var zeros []zeroEdit
	for ei, elst := range edts.Children {
		if elst.Kind != (FourCC{'e', 'l', 's', 't'}) {
			continue
		}
		b := elst.Data
		v1 := elst.Version() == 1
		entryLen, durLen := 12, 4
		if v1 {
			entryLen, durLen = 20, 8
		}
		n := 0
		if len(b) >= 8 {
			n = int(be32(b, 4))
		}
		for i := 0; i < n; i++ {
			at := 8 + i*entryLen
			if len(b) < at+entryLen {
				return 0, errors.New("truncated elst")
			}
			var d uint64
			if v1 {
				d = be64(b, at)
			} else {
				d = uint64(be32(b, at))
			}
			if d == 0 {
				var mt int64
				if v1 {
					mt = int64(be64(b, at+durLen))
				} else {
					mt = int64(int32(be32(b, at+durLen)))
				}
				ri := int16(be16(b, at+2*durLen))
				rf := int16(be16(b, at+2*durLen+2))
				zeros = append(zeros, zeroEdit{elstIdx: ei, at: at, v1: v1, mediaTime: mt, rateInt: ri, rateFrac: rf})
				continue
			}
			if total > math.MaxUint64-d {
				return 0, errors.New("edit list duration overflows uint64")
			}
			total += d
		}
	}
	if total != 0 {
		return total, nil
	}
	if len(zeros) != 1 {
		return 0, fmt.Errorf("edit list has %d zero-duration entries; cannot determine presentation duration", len(zeros))
	}
	z := zeros[0]
	if z.mediaTime < 0 || z.rateInt != 1 || z.rateFrac != 0 {
		return 0, errors.New("zero-duration edit list placeholder is not a forward media edit")
	}
	mt := uint64(z.mediaTime)
	if mt > mediaDur {
		return 0, fmt.Errorf("edit list media time %d exceeds media duration %d", mt, mediaDur)
	}
	seg, err := defragScaleDuration(mediaDur-mt, mediaTS, movieTS)
	if err != nil {
		return 0, fmt.Errorf("scale edit list duration: %w", err)
	}
	if seg == 0 {
		return 0, errors.New("edit list presentation duration rounds to zero")
	}
	b := edts.Children[z.elstIdx].Data
	if z.v1 {
		put64(b, z.at, seg)
	} else {
		put32(b, z.at, uint32(seg))
	}
	return seg, nil
}

func defragScaleDuration(value, from, to uint64) (uint64, error) {
	if from == 0 {
		return 0, errors.New("source timescale is zero")
	}
	if to == 0 {
		return 0, errors.New("destination timescale is zero")
	}
	if value == 0 || from == to {
		return value, nil
	}
	hi, lo := bits.Mul64(value, to)
	if hi >= from {
		return 0, errors.New("duration scaling overflows uint64")
	}
	q, _ := bits.Div64(hi, lo, from)
	return q, nil
}

func defragMergeDuplicateEntries(stsd *Atom) []uint32 {
	var kept []*Atom
	remap := make([]uint32, 0, len(stsd.Children))
	for _, entry := range stsd.Children {
		idx := -1
		for i, k := range kept {
			if k.Equal(entry) {
				idx = i
				break
			}
		}
		if idx >= 0 {
			remap = append(remap, uint32(idx+1))
		} else {
			kept = append(kept, entry)
			remap = append(remap, uint32(len(kept)))
		}
	}
	stsd.Children = kept
	if len(stsd.Data) >= 8 {
		put32(stsd.Data, 4, uint32(len(kept)))
	}
	return remap
}

func defragNormalizeDescriptions(td *defragTrack, remap []uint32) ([]uint32, error) {
	entries := uint32(len(remap))
	if entries == 0 {
		return nil, fmt.Errorf("track %d has empty stsd", td.id)
	}
	out := make([]uint32, len(td.chunks))
	for i, c := range td.chunks {
		switch {
		case c.description == 0:
			return nil, fmt.Errorf("track %d chunk %d has sample description index 0", td.id, i)
		case c.description <= entries:
			out[i] = remap[c.description-1]
		case entries == 1:
			out[i] = 1
		default:
			return nil, fmt.Errorf("track %d chunk %d references sample description %d, but stsd has %d entries", td.id, i, c.description, entries)
		}
	}
	return out, nil
}

func newFullAtom(kind FourCC, version byte, body []byte) *Atom {
	vf := versionFlags(version, 0)
	b := make([]byte, 4+len(body))
	copy(b[0:4], vf[:])
	copy(b[4:], body)
	return NewDataAtom(kind, b)
}

func defragRebuildSampleTable(stbl *Atom, td *defragTrack, descriptions []uint32) error {
	var stsd *Atom
	var sgpds []*Atom
	for _, child := range stbl.Children {
		switch child.Kind {
		case FourCC{'s', 't', 's', 'd'}:
			stsd = child
		case FourCC{'s', 't', 't', 's'},
			FourCC{'c', 't', 't', 's'},
			FourCC{'s', 't', 's', 'c'},
			FourCC{'s', 't', 's', 'z'},
			FourCC{'s', 't', 's', 's'},
			FourCC{'s', 't', 'c', 'o'},
			FourCC{'c', 'o', '6', '4'}:
		case FourCC{'s', 'g', 'p', 'd'}:
			sgpds = append(sgpds, child)
		default:
			return fmt.Errorf("track %d has unsupported stbl child %q; refusing to silently change its semantics", td.id, child.Kind.String())
		}
	}
	if stsd == nil {
		return fmt.Errorf("track %d has no stsd", td.id)
	}
	children := []*Atom{stsd}

	type sttsRun struct{ count, dur uint32 }
	var sttsRuns []sttsRun
	for _, s := range td.samples {
		if n := len(sttsRuns); n > 0 && sttsRuns[n-1].dur == s.Duration {
			sttsRuns[n-1].count++
		} else {
			sttsRuns = append(sttsRuns, sttsRun{count: 1, dur: s.Duration})
		}
	}
	sttsBuf := make([]byte, 4+len(sttsRuns)*8)
	binary.BigEndian.PutUint32(sttsBuf[0:4], uint32(len(sttsRuns)))
	for i, r := range sttsRuns {
		binary.BigEndian.PutUint32(sttsBuf[4+i*8:8+i*8], r.count)
		binary.BigEndian.PutUint32(sttsBuf[8+i*8:12+i*8], r.dur)
	}
	children = append(children, newFullAtom(FourCC{'s', 't', 't', 's'}, 0, sttsBuf))

	hasCTO := false
	for _, s := range td.samples {
		if s.CTO != 0 {
			hasCTO = true
			break
		}
	}
	if hasCTO {
		type cttsRun struct {
			count uint32
			cto   int32
		}
		var cttsRuns []cttsRun
		for _, s := range td.samples {
			if n := len(cttsRuns); n > 0 && cttsRuns[n-1].cto == s.CTO {
				cttsRuns[n-1].count++
			} else {
				cttsRuns = append(cttsRuns, cttsRun{count: 1, cto: s.CTO})
			}
		}
		cttsBuf := make([]byte, 4+len(cttsRuns)*8)
		binary.BigEndian.PutUint32(cttsBuf[0:4], uint32(len(cttsRuns)))
		for i, r := range cttsRuns {
			binary.BigEndian.PutUint32(cttsBuf[4+i*8:8+i*8], r.count)
			binary.BigEndian.PutUint32(cttsBuf[8+i*8:12+i*8], uint32(r.cto))
		}
		children = append(children, newFullAtom(FourCC{'c', 't', 't', 's'}, 1, cttsBuf))
	}

	var stscEntries [][3]uint32
	for i, c := range td.chunks {
		d := descriptions[i]
		if n := len(stscEntries); n > 0 && stscEntries[n-1][1] == c.samples && stscEntries[n-1][2] == d {
			continue
		}
		stscEntries = append(stscEntries, [3]uint32{uint32(i + 1), c.samples, d})
	}
	stscBuf := make([]byte, 4+len(stscEntries)*12)
	binary.BigEndian.PutUint32(stscBuf[0:4], uint32(len(stscEntries)))
	for i, e := range stscEntries {
		binary.BigEndian.PutUint32(stscBuf[4+i*12:8+i*12], e[0])
		binary.BigEndian.PutUint32(stscBuf[8+i*12:12+i*12], e[1])
		binary.BigEndian.PutUint32(stscBuf[12+i*12:16+i*12], e[2])
	}
	children = append(children, newFullAtom(FourCC{'s', 't', 's', 'c'}, 0, stscBuf))

	uniform := td.samples[0].Size
	allUniform := true
	for _, s := range td.samples {
		if s.Size != uniform {
			allUniform = false
			break
		}
	}
	var stszBuf []byte
	if allUniform {
		stszBuf = make([]byte, 8)
		binary.BigEndian.PutUint32(stszBuf[0:4], uniform)
		binary.BigEndian.PutUint32(stszBuf[4:8], uint32(len(td.samples)))
	} else {
		stszBuf = make([]byte, 8+len(td.samples)*4)
		binary.BigEndian.PutUint32(stszBuf[0:4], 0)
		binary.BigEndian.PutUint32(stszBuf[4:8], uint32(len(td.samples)))
		for i, s := range td.samples {
			binary.BigEndian.PutUint32(stszBuf[8+i*4:12+i*4], s.Size)
		}
	}
	children = append(children, newFullAtom(FourCC{'s', 't', 's', 'z'}, 0, stszBuf))

	var sync []uint32
	for i, s := range td.samples {
		if (s.Flags & 0x00010000) == 0 {
			sync = append(sync, uint32(i+1))
		}
	}
	if len(sync) != len(td.samples) {
		stssBuf := make([]byte, 4+len(sync)*4)
		binary.BigEndian.PutUint32(stssBuf[0:4], uint32(len(sync)))
		for i, v := range sync {
			binary.BigEndian.PutUint32(stssBuf[4+i*4:8+i*4], v)
		}
		children = append(children, newFullAtom(FourCC{'s', 't', 's', 's'}, 0, stssBuf))
	}

	children = append(children, newFullAtom(FourCC{'s', 't', 'c', 'o'}, 0, make([]byte, 4)))

	sbgps, err := defragBuildSbgps(sgpds, td)
	if err != nil {
		return err
	}
	children = append(children, sgpds...)
	children = append(children, sbgps...)
	stbl.Children = children
	return nil
}

func sgpdEntryCount(sgpd *Atom) uint32 {
	b := sgpd.Data
	at := 8
	if len(b) > 0 && b[0] >= 1 {
		at = 12
	}
	if len(b) >= at+4 {
		return be32(b, at)
	}
	return 0
}

func defragBuildSbgps(sgpds []*Atom, td *defragTrack) ([]*Atom, error) {
	counts := make(map[FourCC]uint32, len(sgpds))
	for _, sgpd := range sgpds {
		kind, ok := SgpdGroupingType(sgpd)
		if !ok {
			kind = FourCC{' ', ' ', ' ', ' '}
		}
		if _, dup := counts[kind]; dup {
			return nil, fmt.Errorf("track %d has multiple sgpd boxes for grouping type %q", td.id, kind.String())
		}
		counts[kind] = sgpdEntryCount(sgpd)
	}

	var sbgps []Sbgp
	for _, run := range td.groups {
		kind := run.groupingType.String()
		if run.count == 0 {
			return nil, fmt.Errorf("track %d sample group %q has zero sample count", td.id, kind)
		}
		if run.index != 0 {
			n, ok := counts[run.groupingType]
			if !ok {
				return nil, fmt.Errorf("track %d sample group %q has no sgpd description box", td.id, kind)
			}
			if run.index > n {
				return nil, fmt.Errorf("track %d sample group %q references description %d, but sgpd has %d entries", td.id, kind, run.index, n)
			}
		}

		at := -1
		for i := range sbgps {
			if sbgps[i].GroupingType == run.groupingType {
				if sbgps[i].Version != run.version || sbgps[i].Flags != run.flags || sbgps[i].Parameter != run.parameter {
					return nil, fmt.Errorf("track %d sample group %q has inconsistent sbgp versions or flags", td.id, kind)
				}
				at = i
				break
			}
		}
		if at < 0 {
			sbgps = append(sbgps, Sbgp{
				Version:      run.version,
				Flags:        run.flags,
				GroupingType: run.groupingType,
				Parameter:    run.parameter,
			})
			at = len(sbgps) - 1
		}
		s := &sbgps[at]
		if n := len(s.Indices); n > 0 && s.Indices[n-1] == run.index {
			if s.Counts[n-1] > math.MaxUint32-run.count {
				return nil, fmt.Errorf("track %d sample group %q sample count overflows uint32", td.id, kind)
			}
			s.Counts[n-1] += run.count
			continue
		}
		s.Counts = append(s.Counts, run.count)
		s.Indices = append(s.Indices, run.index)
	}

	out := make([]*Atom, len(sbgps))
	for i := range sbgps {
		out[i] = sbgps[i].Encode()
	}
	return out, nil
}

func defragEnsureTagMetadata(moov *Atom, tags []byte) error {
	if len(tags) > 0 {
		if _, err := ListBMFFSpans(tags, 0, len(tags)); err != nil {
			return fmt.Errorf("invalid ilst items: %w", err)
		}
	}
	makeHdlr := func() *Atom {
		vf := versionFlags(0, 0)
		b := make([]byte, 0, 4+4+4+12+19)
		b = append(b, vf[:]...)
		b = append(b, 0, 0, 0, 0)
		b = append(b, 'm', 'd', 'i', 'r')
		b = append(b, make([]byte, 12)...)
		b = append(b, []byte("mp4ff mdir handler\x00")...)
		return NewDataAtom(FourCC{'h', 'd', 'l', 'r'}, b)
	}

	var udta *Atom
	for _, c := range moov.Children {
		if c.Kind == (FourCC{'u', 'd', 't', 'a'}) && c.IsTree {
			udta = c
			break
		}
	}
	if udta == nil {
		udta = NewTreeAtom(FourCC{'u', 'd', 't', 'a'}, nil, nil)
		moov.Children = append(moov.Children, udta)
	}

	var meta *Atom
	for _, c := range udta.Children {
		if c.Kind == (FourCC{'m', 'e', 't', 'a'}) && c.IsTree {
			meta = c
			break
		}
	}
	if meta == nil {
		vf := versionFlags(0, 0)
		meta = NewTreeAtom(FourCC{'m', 'e', 't', 'a'}, vf[:], []*Atom{
			makeHdlr(),
			NewDataAtom(FourCC{'i', 'l', 's', 't'}, tags),
		})
		udta.Children = append(udta.Children, meta)
		return nil
	}
	if len(meta.Data) == 0 {
		vf := versionFlags(0, 0)
		meta.Data = append([]byte(nil), vf[:]...)
	}
	if meta.Child(FourCC{'h', 'd', 'l', 'r'}) == nil {
		meta.Children = append(meta.Children, makeHdlr())
	}
	for i, c := range meta.Children {
		if c.Kind == (FourCC{'i', 'l', 's', 't'}) {
			if len(tags) > 0 {
				meta.Children[i] = NewDataAtom(FourCC{'i', 'l', 's', 't'}, tags)
			}
			return nil
		}
	}
	meta.Children = append(meta.Children, NewDataAtom(FourCC{'i', 'l', 's', 't'}, tags))
	return nil
}

func defragSplitChunksForInterleave(tracks []*defragTrack, interleaveMs uint64) {
	if len(tracks) <= 1 || interleaveMs == 0 {
		return
	}
	for _, t := range tracks {
		if t.timescale == 0 || len(t.chunks) == 0 {
			continue
		}
		targetTicks := (uint64(t.timescale) * interleaveMs) / 1000
		if targetTicks == 0 {
			targetTicks = 1
		}
		newChunks := make([]defragChunk, 0, len(t.chunks))
		samplePos := 0
		var curDTS uint64
		for _, c := range t.chunks {
			rem := int(c.samples)
			subOff := c.offset
			for rem > 0 && samplePos < len(t.samples) {
				subStart := curDTS
				var subSize uint64
				var subDur uint64
				var subCount uint32
				for rem > 0 && samplePos < len(t.samples) {
					s := t.samples[samplePos]
					dur := uint64(s.Duration)
					if subCount > 0 && subDur+dur > targetTicks {
						break
					}
					subSize += uint64(s.Size)
					subDur += dur
					subCount++
					samplePos++
					curDTS += dur
					rem--
				}
				if subCount == 0 {
					break
				}
				newChunks = append(newChunks, defragChunk{
					mdat:        c.mdat,
					offset:      subOff,
					size:        subSize,
					samples:     subCount,
					description: c.description,
					startTime:   subStart,
				})
				subOff += subSize
			}
		}
		t.chunks = newChunks
	}
}

func defragWriteOrder(tracks []*defragTrack) []defragChunkRef {
	total := 0
	for _, t := range tracks {
		total += len(t.chunks)
	}
	order := make([]defragChunkRef, 0, total)
	for ti, t := range tracks {
		for ci := range t.chunks {
			order = append(order, defragChunkRef{track: ti, chunk: ci})
		}
	}
	if len(tracks) > 1 {
		sort.Slice(order, func(i, j int) bool {
			a, b := order[i], order[j]
			ta, tb := tracks[a.track], tracks[b.track]
			ca, cb := ta.chunks[a.chunk], tb.chunks[b.chunk]
			hiA, loA := bits.Mul64(ca.startTime, uint64(tb.timescale))
			hiB, loB := bits.Mul64(cb.startTime, uint64(ta.timescale))
			if hiA != hiB {
				return hiA < hiB
			}
			if loA != loB {
				return loA < loB
			}
			if a.track != b.track {
				return a.track < b.track
			}
			return a.chunk < b.chunk
		})
	}
	return order
}

func defragPlanMdats(tracks []*defragTrack, order []defragChunkRef) ([]uint64, error) {
	var sizes []uint64
	var cur uint64
	for _, ref := range order {
		sz := tracks[ref.track].chunks[ref.chunk].size
		if sz > defragMaxMdatPayload {
			return nil, fmt.Errorf("track %d chunk %d size %d exceeds the mdat size limit", tracks[ref.track].id, ref.chunk, sz)
		}
		if cur > 0 && cur+sz > defragMaxMdatPayload {
			sizes = append(sizes, cur)
			cur = 0
		}
		cur += sz
	}
	if cur == 0 {
		return nil, errors.New("output contains no media data")
	}
	sizes = append(sizes, cur)
	return sizes, nil
}

func defragStblOf(moov *Atom, id uint32) (*Atom, error) {
	for _, trak := range moov.All(FourCC{'t', 'r', 'a', 'k'}) {
		tid, err := TkhdTrackID(trak)
		if err != nil {
			return nil, err
		}
		if tid == id {
			return trak.Req(FourCC{'m', 'd', 'i', 'a'}, FourCC{'m', 'i', 'n', 'f'}, FourCC{'s', 't', 'b', 'l'})
		}
	}
	return nil, fmt.Errorf("track %d: stbl not found", id)
}

func defragSetOffsets(stbl *Atom, offsets []uint64, wide bool) error {
	at := -1
	for i, c := range stbl.Children {
		if c.Kind == (FourCC{'s', 't', 'c', 'o'}) || c.Kind == (FourCC{'c', 'o', '6', '4'}) {
			at = i
			break
		}
	}
	if at < 0 {
		return errors.New("track has no stco")
	}
	elemSize := 4
	kind := FourCC{'s', 't', 'c', 'o'}
	if wide {
		elemSize = 8
		kind = FourCC{'c', 'o', '6', '4'}
	}
	b := make([]byte, 4+len(offsets)*elemSize)
	binary.BigEndian.PutUint32(b[0:4], uint32(len(offsets)))
	for i, o := range offsets {
		if wide {
			binary.BigEndian.PutUint64(b[4+i*8:12+i*8], o)
		} else {
			binary.BigEndian.PutUint32(b[4+i*4:8+i*4], uint32(o))
		}
	}
	stbl.Children[at] = newFullAtom(kind, 0, b)
	return nil
}

func defragChunkOffsets(ftypSize, moovSize uint64, tracks []*defragTrack, order []defragChunkRef) ([][]uint64, uint64) {
	payload := ftypSize + moovSize + defragMdatHeader
	var cur uint64
	var maxOff uint64
	offsets := make([][]uint64, len(tracks))
	for i, t := range tracks {
		offsets[i] = make([]uint64, len(t.chunks))
	}
	for _, ref := range order {
		sz := tracks[ref.track].chunks[ref.chunk].size
		if cur > 0 && cur+sz > defragMaxMdatPayload {
			payload += defragMdatHeader
			cur = 0
		}
		cur += sz
		offsets[ref.track][ref.chunk] = payload
		if payload > maxOff {
			maxOff = payload
		}
		payload += sz
	}
	return offsets, maxOff
}

func defragInstallChunkOffsets(ftypSize uint64, moov *Atom, tracks []*defragTrack, order []defragChunkRef) error {
	for _, t := range tracks {
		if len(t.chunks) == 0 {
			return fmt.Errorf("track %d has no output chunks", t.id)
		}
		stbl, err := defragStblOf(moov, t.id)
		if err != nil {
			return err
		}
		if err := defragSetOffsets(stbl, make([]uint64, len(t.chunks)), false); err != nil {
			return err
		}
	}
	offsets, maxOff := defragChunkOffsets(ftypSize, moov.Size(), tracks, order)
	wide := maxOff > defragStcoLimit
	if wide {
		for _, t := range tracks {
			stbl, err := defragStblOf(moov, t.id)
			if err != nil {
				return err
			}
			if err := defragSetOffsets(stbl, make([]uint64, len(t.chunks)), true); err != nil {
				return err
			}
		}
		offsets, _ = defragChunkOffsets(ftypSize, moov.Size(), tracks, order)
	}
	for i, t := range tracks {
		stbl, err := defragStblOf(moov, t.id)
		if err != nil {
			return err
		}
		if err := defragSetOffsets(stbl, offsets[i], wide); err != nil {
			return err
		}
	}
	return nil
}

func defragWriteProgressive(
	input io.ReaderAt,
	inputSize int64,
	out io.Writer,
	ftyp *Atom,
	moov *Atom,
	tracks []*defragTrack,
	mdats []defragMdat,
	order []defragChunkRef,
	mdatSizes []uint64,
) error {
	bw := bufio.NewWriterSize(out, 1<<20)
	if _, err := bw.Write(ftyp.ToBytes()); err != nil {
		return err
	}
	if _, err := bw.Write(moov.ToBytes()); err != nil {
		return err
	}

	readers := make([]*posReader, len(tracks))
	for i := range tracks {
		readers[i] = newPosReader(input, inputSize)
	}

	next := 0
	var remaining uint64
	copyBuf := make([]byte, 1<<20)

	for _, ref := range order {
		t := tracks[ref.track]
		c := t.chunks[ref.chunk]
		if remaining == 0 {
			if next >= len(mdatSizes) {
				return errors.New("media data exceeds planned mdat boxes")
			}
			size := mdatSizes[next]
			next++
			remaining = size
			total := size + defragMdatHeader
			if total >= (1 << 32) {
				return fmt.Errorf("normal mdat size %d exceeds 32-bit size field", total)
			}
			var h [8]byte
			binary.BigEndian.PutUint32(h[0:4], uint32(total))
			copy(h[4:8], "mdat")
			if _, err := bw.Write(h[:]); err != nil {
				return err
			}
		}
		if c.size > remaining {
			return fmt.Errorf("track %d chunk %d does not fit its planned mdat box", t.id, ref.chunk)
		}
		remaining -= c.size
		m := mdats[c.mdat]
		if c.offset < m.payloadStart() || c.offset+c.size > m.start+m.size {
			return fmt.Errorf("copy track %d chunk %d: range outside mdat", t.id, ref.chunk)
		}
		var done uint64
		for done < c.size {
			n := uint64(len(copyBuf))
			if rem := c.size - done; rem < n {
				n = rem
			}
			if err := readers[ref.track].readExactAt(copyBuf[:int(n)], c.offset+done); err != nil {
				return fmt.Errorf("copy track %d chunk %d [%d,%d): %w", t.id, ref.chunk, c.offset, c.offset+c.size, err)
			}
			if _, err := bw.Write(copyBuf[:int(n)]); err != nil {
				return err
			}
			done += n
		}
	}

	if next != len(mdatSizes) || remaining != 0 {
		return errors.New("media data does not match planned mdat boxes")
	}
	return bw.Flush()
}
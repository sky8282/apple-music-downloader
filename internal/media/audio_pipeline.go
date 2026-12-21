package media

import (
	"bufio"
	"context"
	"encoding/binary"
	"errors"
	"fmt"
	"io"
	"math"
	"net/http"
	"net/url"
	"os"
	"path"
	"regexp"
	"strconv"
	"strings"
	"sync"
	"sync/atomic"
	"time"
)

const audioFixedKeyURI = "skd://itunes.apple.com/P000000000/s1/e1"

var (
	audioMethodRe    = regexp.MustCompile(`METHOD=([^,]+)`)
	audioURIRe       = regexp.MustCompile(`URI="([^"]+)"`)
	audioByteRangeRe = regexp.MustCompile(`BYTERANGE="([^"]+)"`)
	audioFileAdamRe  = regexp.MustCompile(`_A(\d+)_`)
	audioPathAdamRe  = regexp.MustCompile(`/(?:aod|vod)/\d+/\d+/(\d+)/`)
)

type ProgressUpdate struct {
	Percentage int
	SpeedBPS   float64
	Stage      string
}

type KeyResolver interface {
	ResolveAudioKey(ctx context.Context, adamID, skdURI string) (key []byte, iv []byte, err error)
}

type AudioPiece struct {
	URL         string
	Start       int64
	End         int64
	HasRange    bool
	IsInit      bool
	KeyKind     string
	Duration    float64
	StartOffset float64
}

type AudioPlaylist struct {
	Init          AudioPiece
	Segments      []AudioPiece
	AdamID        string
	KeyURI        string
	Duration      float64
	TotalSize     int64
	HasByteRanges bool
}

func resolveRelativeURL(raw, baseStr string) (string, error) {
	base, err := url.Parse(baseStr)
	if err != nil {
		return "", err
	}
	ref, err := url.Parse(raw)
	if err != nil {
		return "", err
	}
	return base.ResolveReference(ref).String(), nil
}

func parseHLSByteRange(val string, fallbackOffset int64) (int64, int64, error) {
	clean := strings.TrimSpace(strings.ReplaceAll(val, `"`, ""))
	parts := strings.Split(clean, "@")
	length, err := strconv.ParseInt(parts[0], 10, 64)
	if err != nil || length <= 0 {
		return 0, 0, fmt.Errorf("invalid byterange length: %q", val)
	}
	start := fallbackOffset
	if len(parts) >= 2 && parts[1] != "" {
		start, err = strconv.ParseInt(parts[1], 10, 64)
		if err != nil || start < 0 {
			return 0, 0, fmt.Errorf("invalid byterange offset: %q", val)
		}
	}
	return start, start + length - 1, nil
}

func ParseAudioPlaylist(text, playlistURL, fallbackAdamID string) (*AudioPlaylist, error) {
	uObj, err := url.Parse(playlistURL)
	if err != nil {
		return nil, err
	}
	adamID := strings.TrimSpace(fallbackAdamID)
	if adamID == "" {
		adamID = uObj.Query().Get("adamId")
	}
	if adamID == "" {
		fileName := path.Base(uObj.Path)
		if m := audioFileAdamRe.FindStringSubmatch(fileName); len(m) >= 2 {
			adamID = m[1]
		}
	}

	var (
		hasInit       bool
		initPiece     AudioPiece
		keyURI        string
		currentKey    string
		totalDuration float64
		pendingDur    float64
		nextByte      int64
		hasRange      bool
		pendingStart  int64
		pendingEnd    int64
		segments      []AudioPiece
	)

	for _, raw := range strings.Split(text, "\n") {
		line := strings.TrimSpace(raw)
		if line == "" {
			continue
		}
		switch {
		case strings.HasPrefix(line, "#EXT-X-KEY:"):
			method := ""
			if m := audioMethodRe.FindStringSubmatch(line); len(m) >= 2 {
				method = strings.TrimSpace(m[1])
			}
			uri := ""
			if m := audioURIRe.FindStringSubmatch(line); len(m) >= 2 {
				uri = strings.TrimSpace(m[1])
			}
			if method == "NONE" {
				currentKey = ""
			} else if strings.HasPrefix(strings.ToLower(uri), "skd://") {
				currentKey = uri
				if !strings.EqualFold(currentKey, audioFixedKeyURI) && keyURI == "" {
					keyURI = currentKey
				}
			}
		case strings.HasPrefix(line, "#EXT-X-MAP:"):
			mURI := audioURIRe.FindStringSubmatch(line)
			if len(mURI) < 2 {
				return nil, errors.New("M3U8 缺少 #EXT-X-MAP URI")
			}
			absURL, err := resolveRelativeURL(mURI[1], playlistURL)
			if err != nil {
				return nil, err
			}
			initPiece = AudioPiece{URL: absURL, IsInit: true}
			if mRange := audioByteRangeRe.FindStringSubmatch(line); len(mRange) >= 2 {
				st, ed, err := parseHLSByteRange(mRange[1], 0)
				if err != nil {
					return nil, err
				}
				initPiece.Start = st
				initPiece.End = ed
				initPiece.HasRange = true
				nextByte = ed + 1
			}
			hasInit = true
		case strings.HasPrefix(line, "#EXTINF:"):
			val := strings.Split(line[8:], ",")[0]
			if d, err := strconv.ParseFloat(strings.TrimSpace(val), 64); err == nil {
				pendingDur = d
			}
		case strings.HasPrefix(line, "#EXT-X-BYTERANGE:"):
			st, ed, err := parseHLSByteRange(line[17:], nextByte)
			if err != nil {
				return nil, err
			}
			pendingStart = st
			pendingEnd = ed
			hasRange = true
			nextByte = ed + 1
		case !strings.HasPrefix(line, "#"):
			absURL, err := resolveRelativeURL(line, playlistURL)
			if err != nil {
				return nil, err
			}
			keyKind := ""
			if strings.EqualFold(currentKey, audioFixedKeyURI) {
				keyKind = "fixed"
			} else if currentKey != "" {
				keyKind = "track"
			}
			seg := AudioPiece{
				URL:         absURL,
				StartOffset: totalDuration,
				Duration:    pendingDur,
				KeyKind:     keyKind,
			}
			if hasRange {
				seg.Start = pendingStart
				seg.End = pendingEnd
				seg.HasRange = true
			}
			segments = append(segments, seg)
			totalDuration += pendingDur
			pendingDur = 0
			hasRange = false
		}
	}

	if !hasInit || len(segments) == 0 {
		return nil, errors.New("M3U8 不包含有效的 init 或媒体分片")
	}

	isLinear := strings.Contains(playlistURL, "linear") || strings.Contains(keyURI, "linear")
	if isLinear {
		adamID = "0"
	} else if m := audioPathAdamRe.FindStringSubmatch(initPiece.URL); len(m) >= 2 {
		adamID = m[1]
	}

	needTrackKey := false
	for _, s := range segments {
		if s.KeyKind == "track" {
			needTrackKey = true
			break
		}
	}
	if needTrackKey && (keyURI == "" || adamID == "") {
		return nil, errors.New("M3U8 缺少有效的密钥 URI 或 adamId")
	}

	hasByteRanges := segments[0].HasRange
	var totalSize int64
	if hasByteRanges {
		totalSize = segments[len(segments)-1].End + 1
	}

	return &AudioPlaylist{
		Init:          initPiece,
		Segments:      segments,
		AdamID:        adamID,
		KeyURI:        keyURI,
		Duration:      totalDuration,
		TotalSize:     totalSize,
		HasByteRanges: hasByteRanges,
	}, nil
}

func CoalesceAudioPieces(pl *AudioPlaylist) []AudioPiece {
	if !pl.HasByteRanges || len(pl.Segments) <= 1 {
		out := make([]AudioPiece, 0, 1+len(pl.Segments))
		out = append(out, pl.Init)
		out = append(out, pl.Segments...)
		return out
	}
	var mergeMax int64 = 1536 * 1024
	if pl.TotalSize >= 30*1024*1024 {
		mergeMax = 3840 * 1024
	} else if pl.TotalSize >= 12*1024*1024 {
		mergeMax = 2560 * 1024
	}

	merged := make([]AudioPiece, 0, len(pl.Segments)/2+2)
	merged = append(merged, pl.Init)

	var cur *AudioPiece
	for _, seg := range pl.Segments {
		if cur != nil &&
			cur.URL == seg.URL &&
			cur.KeyKind == seg.KeyKind &&
			cur.End+1 == seg.Start &&
			(seg.End-cur.Start+1) <= mergeMax {
			cur.End = seg.End
			cur.Duration += seg.Duration
		} else {
			cp := seg
			merged = append(merged, cp)
			cur = &merged[len(merged)-1]
		}
	}
	return merged
}

type AudioDownloadOptions struct {
	AdamID         string
	M3U8URL        string
	OutputPath     string
	AlacToFlac     bool
	Metadata       MP4Metadata
	CoverBytes     []byte
	Concurrency    int
	BufferKB       int
	HTTPClient     *http.Client
	KeyResolver    KeyResolver
	Progress       chan<- ProgressUpdate
	LyricsProvider func() string
}

type playlistInflight struct {
	done chan struct{}
	pl   *AudioPlaylist
	err  error
}

var (
	playlistCacheMu     sync.RWMutex
	playlistCache       = make(map[string]*AudioPlaylist)
	playlistFlightMu    sync.Mutex
	playlistInflightMap = make(map[string]*playlistInflight)

	audioBufPool2M = sync.Pool{
		New: func() any {
			b := make([]byte, 2*1024*1024)
			return &b
		},
	}
	audioBufPool4M = sync.Pool{
		New: func() any {
			b := make([]byte, 4*1024*1024)
			return &b
		},
	}
)

func acquireAudioRangeBuf(n int) ([]byte, *sync.Pool, *[]byte) {
	if n <= 0 {
		return nil, nil, nil
	}
	if n <= 2*1024*1024 {
		p := audioBufPool2M.Get().(*[]byte)
		return (*p)[:n], &audioBufPool2M, p
	}
	if n <= 4*1024*1024 {
		p := audioBufPool4M.Get().(*[]byte)
		return (*p)[:n], &audioBufPool4M, p
	}
	return make([]byte, n), nil, nil
}

func releaseAudioRangeBuf(pool *sync.Pool, holder *[]byte) {
	if pool != nil && holder != nil {
		pool.Put(holder)
	}
}

type AudioDownloadResult struct {
	OutputPath   string
	IsFlac       bool
	BytesWritten int64
	AlacRepaired int
}

func fetchAudioPieceWithRetry(ctx context.Context, client *http.Client, piece AudioPiece, netBytes *atomic.Int64) ([]byte, *sync.Pool, *[]byte, error) {
	var wantLen int64 = -1
	if piece.HasRange {
		wantLen = piece.End - piece.Start + 1
	}
	var lastErr error
	for attempt := 0; attempt < 4; attempt++ {
		if ctx.Err() != nil {
			return nil, nil, nil, ctx.Err()
		}
		req, err := http.NewRequestWithContext(ctx, http.MethodGet, piece.URL, nil)
		if err != nil {
			return nil, nil, nil, err
		}
		if piece.HasRange {
			req.Header.Set("Range", fmt.Sprintf("bytes=%d-%d", piece.Start, piece.End))
		}
		resp, err := client.Do(req)
		if err != nil {
			lastErr = err
		} else {
			if resp.StatusCode >= 200 && resp.StatusCode < 300 {
				if wantLen > 0 && resp.StatusCode == http.StatusPartialContent {
					data, bp, bh := acquireAudioRangeBuf(int(wantLen))
					n, rErr := io.ReadFull(resp.Body, data)
					resp.Body.Close()
					if rErr == nil {
						netBytes.Add(int64(n))
						return data, bp, bh, nil
					}
					releaseAudioRangeBuf(bp, bh)
					lastErr = fmt.Errorf("分片长度不足: got %d want %d (%v)", n, wantLen, rErr)
				} else {
					data, err := io.ReadAll(resp.Body)
					resp.Body.Close()
					if err != nil {
						lastErr = err
					} else {
						netBytes.Add(int64(len(data)))
						if resp.StatusCode == http.StatusOK && wantLen > 0 && int64(len(data)) > wantLen {
							if piece.End+1 <= int64(len(data)) {
								data = data[piece.Start : piece.End+1]
							}
						}
						if wantLen > 0 && int64(len(data)) != wantLen {
							lastErr = fmt.Errorf("分片长度异常: got %d want %d", len(data), wantLen)
						} else {
							return data, nil, nil, nil
						}
					}
				}
			} else {
				resp.Body.Close()
				lastErr = fmt.Errorf("分片 HTTP %d", resp.StatusCode)
			}
		}
		if attempt < 3 {
			backoff := time.Duration(500*(1<<attempt)) * time.Millisecond
			select {
			case <-time.After(backoff):
			case <-ctx.Done():
				return nil, nil, nil, ctx.Err()
			}
		}
	}
	return nil, nil, nil, lastErr
}

func FetchAudioPlaylist(ctx context.Context, client *http.Client, m3u8URL, adamID string) (*AudioPlaylist, error) {
	if client == nil {
		client = &http.Client{Timeout: 60 * time.Second}
	}
	cacheKey := m3u8URL + "|" + strings.TrimSpace(adamID)

	playlistCacheMu.RLock()
	if cached, ok := playlistCache[cacheKey]; ok {
		playlistCacheMu.RUnlock()
		return cached, nil
	}
	playlistCacheMu.RUnlock()

	playlistFlightMu.Lock()
	if call, ok := playlistInflightMap[cacheKey]; ok {
		playlistFlightMu.Unlock()
		select {
		case <-call.done:
			return call.pl, call.err
		case <-ctx.Done():
			return nil, ctx.Err()
		}
	}
	call := &playlistInflight{done: make(chan struct{})}
	playlistInflightMap[cacheKey] = call
	playlistFlightMu.Unlock()

	defer func() {
		playlistFlightMu.Lock()
		delete(playlistInflightMap, cacheKey)
		playlistFlightMu.Unlock()
		close(call.done)
	}()

	req, err := http.NewRequestWithContext(ctx, http.MethodGet, m3u8URL, nil)
	if err != nil {
		call.err = err
		return nil, err
	}
	resp, err := client.Do(req)
	if err != nil {
		call.err = fmt.Errorf("请求音频 M3U8 失败: %w", err)
		return nil, call.err
	}
	m3u8Bytes, err := io.ReadAll(resp.Body)
	resp.Body.Close()
	if err != nil {
		call.err = err
		return nil, err
	}
	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
		call.err = fmt.Errorf("音频 M3U8 HTTP %d", resp.StatusCode)
		return nil, call.err
	}
	pl, err := ParseAudioPlaylist(string(m3u8Bytes), resp.Request.URL.String(), adamID)
	if err == nil && pl != nil {
		playlistCacheMu.Lock()
		if len(playlistCache) > 2000 {
			playlistCache = make(map[string]*AudioPlaylist)
		}
		playlistCache[cacheKey] = pl
		playlistCacheMu.Unlock()
	}
	call.pl = pl
	call.err = err
	return pl, err
}

func DownloadAudioTrack(ctx context.Context, opts AudioDownloadOptions) (*AudioDownloadResult, error) {
	client := opts.HTTPClient
	if client == nil {
		client = &http.Client{Timeout: 60 * time.Second}
	}
	pl, err := FetchAudioPlaylist(ctx, client, opts.M3U8URL, opts.AdamID)
	if err != nil {
		return nil, err
	}
	pieces := CoalesceAudioPieces(pl)

	needFixedKey := false
	needTrackKey := false
	isLinear := strings.Contains(pl.KeyURI, "linear")
	for _, p := range pieces[1:] {
		if p.KeyKind == "fixed" {
			needFixedKey = true
		} else if p.KeyKind == "track" && !isLinear {
			needTrackKey = true
		}
	}
	if (needFixedKey || needTrackKey) && opts.KeyResolver == nil {
		return nil, errors.New("缺少 KeyResolver，无法解密音频流")
	}

	var (
		initRaw       []byte
		initBP        *sync.Pool
		initBH        *[]byte
		fixedKey      []byte
		fixedIV       []byte
		fixedLite     *LiteTemplate
		fixedCryptPtr *int
		fixedSkipPtr  *int
		trackKey      []byte
		trackIV       []byte
		trackLite     *LiteTemplate
		trackCryptPtr *int
		trackSkipPtr  *int
		initErr       error
		fixedErr      error
		trackErr      error
		netBytes      atomic.Int64
		doneBytes     atomic.Int64
		repairedN     atomic.Int64
		startTime     = time.Now()
		lastReport    atomic.Int64
	)

	sendProgress := func(stage string, force bool) {
		if opts.Progress == nil {
			return
		}
		nowNs := time.Now().UnixNano()
		if !force {
			prev := lastReport.Load()
			if nowNs-prev < int64(150*time.Millisecond) {
				return
			}
			if !lastReport.CompareAndSwap(prev, nowNs) {
				return
			}
		}
		elapsed := time.Since(startTime).Seconds()
		var speed float64
		if elapsed > 0.05 {
			speed = float64(netBytes.Load()) / elapsed
		}
		pct := 0
		if pl.TotalSize > 0 {
			pct = int(doneBytes.Load() * 100 / pl.TotalSize)
		}
		if pct > 99 && !force {
			pct = 99
		}
		if pct > 100 {
			pct = 100
		}
		select {
		case opts.Progress <- ProgressUpdate{Percentage: pct, SpeedBPS: speed, Stage: stage}:
		default:
		}
	}

	var prepWg sync.WaitGroup
	prepWg.Add(1)
	go func() {
		defer prepWg.Done()
		initRaw, initBP, initBH, initErr = fetchAudioPieceWithRetry(ctx, client, pieces[0], &netBytes)
	}()
	if needFixedKey {
		prepWg.Add(1)
		go func() {
			defer prepWg.Done()
			ak, err := resolveAudioKey(ctx, opts.KeyResolver, pl.AdamID, audioFixedKeyURI)
			if err != nil {
				fixedErr = err
				return
			}
			fixedKey = ak.Key
			fixedIV = ak.IV
			fixedCryptPtr = ak.Crypt
			fixedSkipPtr = ak.Skip
			if len(ak.LiteTemplate) > 0 {
				fixedLite, fixedErr = ParseLiteTemplate(ak.LiteTemplate)
			}
		}()
	}
	if needTrackKey {
		prepWg.Add(1)
		go func() {
			defer prepWg.Done()
			ak, err := resolveAudioKey(ctx, opts.KeyResolver, pl.AdamID, pl.KeyURI)
			if err != nil {
				trackErr = err
				return
			}
			trackKey = ak.Key
			trackIV = ak.IV
			trackCryptPtr = ak.Crypt
			trackSkipPtr = ak.Skip
			if len(ak.LiteTemplate) > 0 {
				trackLite, trackErr = ParseLiteTemplate(ak.LiteTemplate)
			}
		}()
	}
	prepWg.Wait()

	defer releaseAudioRangeBuf(initBP, initBH)
	if initErr != nil {
		return nil, fmt.Errorf("下载音频 init 段失败: %w", initErr)
	}
	if fixedErr != nil {
		return nil, fmt.Errorf("获取预取密钥失败: %w", fixedErr)
	}
	if trackErr != nil {
		return nil, fmt.Errorf("获取曲目密钥失败: %w", trackErr)
	}

	protInfo, _ := ExtractInitProtectionInfo(initRaw)
	if len(fixedIV) == 0 {
		if len(protInfo.ConstantIV) == 16 {
			fixedIV = protInfo.ConstantIV
		} else {
			fixedIV = make([]byte, 16)
		}
	}
	if len(trackIV) == 0 {
		if len(protInfo.ConstantIV) == 16 {
			trackIV = protInfo.ConstantIV
		} else {
			trackIV = make([]byte, 16)
		}
	}
	fixedCrypt, fixedSkip := protInfo.CryptBlocks, protInfo.SkipBlocks
	if fixedCryptPtr != nil && *fixedCryptPtr >= 0 {
		fixedCrypt = uint32(*fixedCryptPtr)
	}
	if fixedSkipPtr != nil && *fixedSkipPtr >= 0 {
		fixedSkip = uint32(*fixedSkipPtr)
	}
	trackCrypt, trackSkip := protInfo.CryptBlocks, protInfo.SkipBlocks
	if trackCryptPtr != nil && *trackCryptPtr >= 0 {
		trackCrypt = uint32(*trackCryptPtr)
	}
	if trackSkipPtr != nil && *trackSkipPtr >= 0 {
		trackSkip = uint32(*trackSkipPtr)
	}

	PatchInitInPlace(initRaw)
	alacCfg, hasAlac := ExtractAlacConfig(initRaw)
	isFlacMode := opts.AlacToFlac && hasAlac

	outFile, err := os.Create(opts.OutputPath)
	if err != nil {
		return nil, err
	}
	success := false
	outFileClosed := false
	defer func() {
		if !success {
			if !outFileClosed {
				_ = outFile.Close()
			}
			_ = os.Remove(opts.OutputPath)
		}
	}()

	bufKB := opts.BufferKB
	if bufKB <= 0 {
		bufKB = 4096
	}
	if bufKB > 8192 {
		bufKB = 8192
	}
	bw := bufio.NewWriterSize(outFile, bufKB*1024)

	var (
		flacEnc         *FlacStreamEncoder
		totalDelta      int64
		stsdMerged      bool
		bytesWritten    int64
		alacMaxFrameOff int64 = -1

		enableFmp4Index bool
		initInfo        MP4InitIndexInfo
		sidxSlotOffset  int64
		sidxReserveSize int
	)

	if opts.LyricsProvider != nil {
		if lyr := opts.LyricsProvider(); lyr != "" {
			opts.Metadata.Lyrics = lyr
		}
	}

	if isFlacMode {
		flacEnc, err = NewFlacStreamEncoder(alacCfg.MagicCookie, opts.Metadata, opts.CoverBytes)
		if err != nil {
			return nil, fmt.Errorf("初始化纯 Go FLAC 编码器失败: %w", err)
		}
		hdr := flacEnc.HeaderBytes()
		if _, err := bw.Write(hdr); err != nil {
			return nil, err
		}
		bytesWritten += int64(len(hdr))
	} else {
		patchedInit, delta, merged := InjectMP4Tags(initRaw, opts.Metadata, opts.CoverBytes, 0)
		totalDelta = delta
		stsdMerged = merged
		if hasAlac {
			alacMaxFrameOff = FindAlacMaxFrameBytesOffset(patchedInit)
		}
		initInfo = ExtractInitIndexInfo(patchedInit)
		enableFmp4Index = initInfo.HasMvex && len(pl.Segments) > 0

		if _, err := bw.Write(patchedInit); err != nil {
			return nil, err
		}
		bytesWritten += int64(len(patchedInit))

		if enableFmp4Index {
			sidxSlotOffset = bytesWritten
			sidxReserveSize = 40 + 12*(len(pl.Segments)+32)
			if _, err := bw.Write(BuildFreeBox(sidxReserveSize)); err != nil {
				return nil, err
			}
			bytesWritten += int64(sidxReserveSize)
			totalDelta += int64(sidxReserveSize)
		}
	}
	doneBytes.Add(int64(len(initRaw)))
	sendProgress("download", false)

	concurrency := opts.Concurrency
	if concurrency <= 0 {
		concurrency = 6
	}
	if concurrency > 12 {
		concurrency = 12
	}
	segCount := len(pieces) - 1
	if segCount < concurrency {
		concurrency = segCount
	}
	if concurrency < 1 {
		concurrency = 1
	}
	maxWindow := concurrency * 2
	if maxWindow < 4 {
		maxWindow = 4
	}

	pipeCtx, cancel := context.WithCancel(ctx)
	defer cancel()

	type processedPiece struct {
		data          []byte
		bufPool       *sync.Pool
		bufHolder     *[]byte
		decodedFlac   *DecodedAlacFragment
		delta         int64
		maxRepairedSz uint32
	}

	var (
		winMu      sync.Mutex
		winCond    = sync.NewCond(&winMu)
		readyMap   = make(map[int]processedPiece)
		nextFetch  = 1
		nextWrite  = 1
		firstErr   error
		firstErrMu sync.Mutex
	)
	setErr := func(e error) {
		if e == nil {
			return
		}
		firstErrMu.Lock()
		if firstErr == nil {
			firstErr = e
		}
		firstErrMu.Unlock()
		cancel()
		winCond.Broadcast()
	}

	var workerWg sync.WaitGroup
	for w := 0; w < concurrency; w++ {
		workerWg.Add(1)
		go func() {
			defer workerWg.Done()
			var alacDec *AlacDecoder
			var alacPCM []int32
			if hasAlac {
				if d, err := NewAlacDecoder(alacCfg.MagicCookie); err == nil {
					alacDec = d
					alacPCM = make([]int32, int(d.FrameLength)*d.Channels)
				}
			}
			for {
				winMu.Lock()
				if pipeCtx.Err() != nil || nextFetch >= len(pieces) {
					winMu.Unlock()
					return
				}
				idx := nextFetch
				nextFetch++
				for idx-nextWrite >= maxWindow && pipeCtx.Err() == nil {
					winCond.Wait()
				}
				if pipeCtx.Err() != nil {
					winMu.Unlock()
					return
				}
				winMu.Unlock()

				piece := pieces[idx]
				raw, bp, bh, err := fetchAudioPieceWithRetry(pipeCtx, client, piece, &netBytes)
				if err != nil {
					setErr(fmt.Errorf("下载分片 %d 失败: %w", idx, err))
					return
				}

				var k, iv []byte
				var lite *LiteTemplate
				var cBlocks, sBlocks uint32
				if piece.KeyKind == "fixed" {
					k, iv, lite = fixedKey, fixedIV, fixedLite
					cBlocks, sBlocks = fixedCrypt, fixedSkip
				} else if piece.KeyKind == "track" && !isLinear {
					k, iv, lite = trackKey, trackIV, trackLite
					cBlocks, sBlocks = trackCrypt, trackSkip
				}

				fragDelta := totalDelta
				fragForceSDI := stsdMerged
				if isFlacMode {
					fragDelta = 0
					fragForceSDI = false
				}

				var decErr error
				if lite != nil {
					decErr = DecryptLiteFragmentInPlace(raw, lite, fragDelta, fragForceSDI, protInfo)
				} else {
					decErr = DecryptFragmentInPlace(raw, k, iv, cBlocks, sBlocks, fragDelta, fragForceSDI, protInfo)
				}
				if decErr != nil {
					releaseAudioRangeBuf(bp, bh)
					setErr(fmt.Errorf("解密分片 %d 失败: %w", idx, decErr))
					return
				}

				rawLen := len(raw)
				if isFlacMode && alacDec != nil {
					decoded := DecodeAlacFragmentToPCM(raw, alacDec, alacCfg, alacPCM)
					releaseAudioRangeBuf(bp, bh)
					doneBytes.Add(int64(rawLen))
					sendProgress("download", false)

					winMu.Lock()
					readyMap[idx] = processedPiece{
						decodedFlac: decoded,
					}
					winCond.Broadcast()
					winMu.Unlock()
					continue
				}

				var fragExtraDelta int64
				var maxRepairedSz uint32
				if !isFlacMode && hasAlac {
					origRaw := raw
					var n int
					raw, fragExtraDelta, n, maxRepairedSz = RepairAlacFragment(raw, alacCfg, alacDec, alacPCM)
					if len(raw) == 0 || len(origRaw) == 0 || &raw[0] != &origRaw[0] {
						releaseAudioRangeBuf(bp, bh)
						bp, bh = nil, nil
					}
					if n > 0 {
						repairedN.Add(int64(n))
					}
				}

				doneBytes.Add(int64(len(raw)))
				sendProgress("download", false)

				winMu.Lock()
				readyMap[idx] = processedPiece{
					data:          raw,
					bufPool:       bp,
					bufHolder:     bh,
					delta:         fragExtraDelta,
					maxRepairedSz: maxRepairedSz,
				}
				winCond.Broadcast()
				winMu.Unlock()
			}
		}()
	}

	var (
		extraDelta        int64
		maxRepairedPkt    uint32
		frags             = make([]FragmentIndexEntry, 0, len(pl.Segments))
		seqNum            uint32 = 1
		earliestPTS       uint64
		expectedBaseTime  uint64
		hasBaseTime       bool
		totalMediaDur     uint64
		leadingExtraBytes int64
		pendingMoofBuf    []byte
	)

	for nextWrite < len(pieces) {
		winMu.Lock()
		for {
			if item, ok := readyMap[nextWrite]; ok {
				delete(readyMap, nextWrite)
				curIdx := nextWrite
				nextWrite++
				winCond.Broadcast()
				winMu.Unlock()

				if isFlacMode {
					var flacBytes []byte
					var err error
					if item.decodedFlac != nil {
						flacBytes, err = flacEnc.EncodeDecodedFragment(item.decodedFlac)
					} else {
						flacBytes, err = flacEnc.TranscodeFragment(item.data)
					}
					releaseAudioRangeBuf(item.bufPool, item.bufHolder)
					if err != nil {
						setErr(fmt.Errorf("分片 %d 转码 FLAC 失败: %w", curIdx, err))
						break
					}
					if len(flacBytes) > 0 {
						if _, err := bw.Write(flacBytes); err != nil {
							setErr(err)
							break
						}
						bytesWritten += int64(len(flacBytes))
					}
				} else if enableFmp4Index {
					pos := 0
					for pos+8 <= len(item.data) {
						b, ok := readBoxHeader(item.data, pos, len(item.data))
						if !ok {
							if _, err := bw.Write(item.data[pos:]); err != nil {
								setErr(err)
							}
							bytesWritten += int64(len(item.data) - pos)
							break
						}
						switch b.btype {
						case [4]byte{'s', 't', 'y', 'p'},
							[4]byte{'s', 'i', 'd', 'x'},
							[4]byte{'m', 'f', 'r', 'a'},
							[4]byte{'f', 'r', 'e', 'e'},
							[4]byte{'p', 'r', 'f', 't'},
							[4]byte{'e', 'm', 's', 'g'}:
							extraDelta -= int64(b.end - b.start)

						case [4]byte{'m', 'o', 'o', 'f'}:
							if len(pendingMoofBuf) > 0 {
								if _, err := bw.Write(pendingMoofBuf); err != nil {
									setErr(err)
									break
								}
								bytesWritten += int64(len(pendingMoofBuf))
								pendingMoofBuf = nil
							}
							pendingMoofBuf = item.data[b.start:b.end]

						case [4]byte{'m', 'd', 'a', 't'}:
							mdatSlice := item.data[b.start:b.end]
							if len(pendingMoofBuf) > 0 {
								entry, err := NormalizeAndIndexMoofMdat(
									pendingMoofBuf,
									mdatSlice,
									uint64(bytesWritten),
									seqNum,
									expectedBaseTime,
									hasBaseTime,
									initInfo,
									extraDelta,
								)
								if err != nil {
									setErr(fmt.Errorf("分片 %d 索引校验失败: %w", curIdx, err))
									break
								}
								if !hasBaseTime {
									earliestPTS = entry.BaseTime
									hasBaseTime = true
								}
								expectedBaseTime = entry.BaseTime + uint64(entry.Duration)
								totalMediaDur += uint64(entry.Duration)
								seqNum++
								frags = append(frags, entry)

								if _, err := bw.Write(pendingMoofBuf); err != nil {
									setErr(err)
									break
								}
								if _, err := bw.Write(mdatSlice); err != nil {
									setErr(err)
									break
								}
								bytesWritten += int64(len(pendingMoofBuf) + len(mdatSlice))
								pendingMoofBuf = nil
							} else {
								if _, err := bw.Write(mdatSlice); err != nil {
									setErr(err)
									break
								}
								if len(frags) > 0 {
									frags[len(frags)-1].Size += uint32(len(mdatSlice))
								} else {
									leadingExtraBytes += int64(len(mdatSlice))
								}
								bytesWritten += int64(len(mdatSlice))
							}

						default:
							boxSlice := item.data[b.start:b.end]
							if _, err := bw.Write(boxSlice); err != nil {
								setErr(err)
								break
							}
							if len(frags) > 0 {
								frags[len(frags)-1].Size += uint32(len(boxSlice))
							} else {
								leadingExtraBytes += int64(len(boxSlice))
							}
							bytesWritten += int64(len(boxSlice))
						}
						if pipeCtx.Err() != nil {
							break
						}
						pos = b.end
					}
					if len(pendingMoofBuf) > 0 {
						cp := make([]byte, len(pendingMoofBuf))
						copy(cp, pendingMoofBuf)
						pendingMoofBuf = cp
					}
					releaseAudioRangeBuf(item.bufPool, item.bufHolder)
					extraDelta += item.delta
					if item.maxRepairedSz > maxRepairedPkt {
						maxRepairedPkt = item.maxRepairedSz
					}
				} else {
					if extraDelta != 0 {
						ShiftFragmentBaseOffsetsInPlace(item.data, extraDelta)
					}
					_, writeErr := bw.Write(item.data)
					dataLen := int64(len(item.data))
					releaseAudioRangeBuf(item.bufPool, item.bufHolder)
					if writeErr != nil {
						setErr(writeErr)
						break
					}
					bytesWritten += dataLen
					extraDelta += item.delta
					if item.maxRepairedSz > maxRepairedPkt {
						maxRepairedPkt = item.maxRepairedSz
					}
				}
				break
			}
			if pipeCtx.Err() != nil {
				winMu.Unlock()
				break
			}
			winCond.Wait()
		}
		if pipeCtx.Err() != nil {
			break
		}
	}

	workerWg.Wait()
	for k, item := range readyMap {
		releaseAudioRangeBuf(item.bufPool, item.bufHolder)
		delete(readyMap, k)
	}

	if firstErr != nil {
		return nil, firstErr
	}
	if err := pipeCtx.Err(); err != nil {
		return nil, err
	}

	if len(pendingMoofBuf) > 0 {
		if _, err := bw.Write(pendingMoofBuf); err != nil {
			return nil, err
		}
		bytesWritten += int64(len(pendingMoofBuf))
		pendingMoofBuf = nil
	}

	if err := bw.Flush(); err != nil {
		return nil, err
	}
	if isFlacMode {
		finalInfo := flacEnc.FinishStreamInfo()
		if _, err := outFile.WriteAt(finalInfo[:], 8); err != nil {
			return nil, fmt.Errorf("回写 FLAC STREAMINFO 失败: %w", err)
		}
	} else {
		if hasAlac && alacMaxFrameOff >= 0 && maxRepairedPkt > 0 && alacCfg.MaxFrameBytes > 0 && maxRepairedPkt > alacCfg.MaxFrameBytes {
			var szBuf [4]byte
			binary.BigEndian.PutUint32(szBuf[:], maxRepairedPkt)
			if _, err := outFile.WriteAt(szBuf[:], alacMaxFrameOff); err != nil {
				return nil, fmt.Errorf("回写 ALAC maxFrameBytes 失败: %w", err)
			}
		}

		if enableFmp4Index && len(frags) > 0 {
			if err := PatchInitDurationsAt(outFile, initInfo, totalMediaDur); err != nil {
				return nil, fmt.Errorf("回写 fMP4 总时长失败: %w", err)
			}

			if len(frags) <= math.MaxUint16 {
				sidxSize := 40 + 12*len(frags)
				rem := sidxReserveSize - sidxSize
				if rem == 0 || rem >= 8 {
					firstOff := uint64(rem) + uint64(leadingExtraBytes)
					sidxBuf := BuildGlobalSIDX(initInfo.TrackID, initInfo.MediaTimescale, earliestPTS, firstOff, frags)
					if _, err := outFile.WriteAt(sidxBuf, sidxSlotOffset); err != nil {
						return nil, fmt.Errorf("回写全局 sidx 失败: %w", err)
					}
					if rem >= 8 {
						if _, err := outFile.WriteAt(BuildFreeBox(rem), sidxSlotOffset+int64(len(sidxBuf))); err != nil {
							return nil, fmt.Errorf("回写 sidx 尾部 free 失败: %w", err)
						}
					}
				} else {
					if err := outFile.Close(); err != nil {
						return nil, err
					}
					outFileClosed = true
					newTotal, err := rewriteIndexedFmp4WithExactSIDX(
						opts.OutputPath,
						sidxSlotOffset,
						sidxReserveSize,
						initInfo,
						earliestPTS,
						frags,
					)
					if err != nil {
						return nil, fmt.Errorf("重写精确全局 sidx 失败: %w", err)
					}
					bytesWritten = newTotal
				}
			}
		}
	}

	if !outFileClosed {
		if err := outFile.Close(); err != nil {
			return nil, err
		}
		outFileClosed = true
	}

	success = true
	sendProgress("decrypt", true)
	return &AudioDownloadResult{
		OutputPath:   opts.OutputPath,
		IsFlac:       isFlacMode,
		BytesWritten: bytesWritten,
		AlacRepaired: int(repairedN.Load()),
	}, nil
}
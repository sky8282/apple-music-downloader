package lyrics

import (
	"context"
	"encoding/json"
	"fmt"
	"io"
	"net/http"
	"net/url"
	"strings"
	"strconv"
	"sync"
	"time"
	"math"
	"html"
)

type FetchOptions struct {
	SongID         string
	Storefront     string
	DeveloperToken string
	MediaUserTokenFor func(sf string) string
	LyricLang         string // 如 "cn"、"tw"、"hk"、"jp"、"en"
	NoTrans           bool   // true 时不输出官方翻译
	LyricAPI          string // 可选外部歌词接口地址（如 apple-music-ttml 的 /rest/ttml.view）
	Title             string
	Artist            string
	Album             string
	HasAppleLyrics       bool
	IsAtmos              bool
	HTTPClient           *http.Client
	WrapperLyricsFetcher func(ctx context.Context, songID, lang string, syllable bool) (string, error)
}

// Result 同时返回标准行级 LRC 与增强逐字 TTML（带 <mm:ss.cc> 时间轴），方便分别保存与内嵌。
type Result struct {
	LRC           string
	TTML          string
	HasWordTiming bool
	SpatialOffset float64
}

// BestForFormat 按用户配置的嵌入格式（"ttml" 或 "lrc"）返回最终内容；无逐字时自动回退标准 LRC。
func (r Result) BestForFormat(format string) string {
	if strings.EqualFold(strings.TrimSpace(format), "ttml") && r.TTML != "" {
		return r.TTML
	}
	return r.LRC
}

var (
	cacheMu    sync.RWMutex
	lyricCache = make(map[string]Result)

	defaultLyricsHTTPClient = &http.Client{
		Timeout: 20 * time.Second,
		Transport: &http.Transport{
			Proxy:               http.ProxyFromEnvironment,
			MaxIdleConns:        64,
			MaxIdleConnsPerHost: 32,
			IdleConnTimeout:     90 * time.Second,
			TLSHandshakeTimeout: 15 * time.Second,
			ForceAttemptHTTP2:   true,
		},
	}
)

func getCachedLyrics(key string) (Result, bool) {
	cacheMu.RLock()
	v, ok := lyricCache[key]
	cacheMu.RUnlock()
	return v, ok
}

func putCachedLyrics(key string, res Result) {
	cacheMu.Lock()
	if len(lyricCache) > 2000 {
		lyricCache = make(map[string]Result)
	}
	lyricCache[key] = res
	cacheMu.Unlock()
}

func splitTTMLTranslationBlock(raw string) (plainAndTimed string, transTTML string) {
	startIdx := strings.Index(raw, `<div ttm:role="x-translation">`)
	if startIdx == -1 {
		return raw, ""
	}
	endTag := `</div>`
	endIdx := strings.Index(raw[startIdx:], endTag)
	if endIdx == -1 {
		return raw, ""
	}
	absEnd := startIdx + endIdx + len(endTag)
	transTTML = strings.TrimSpace(raw[startIdx:absEnd])
	before := strings.TrimSpace(raw[:startIdx])
	after := strings.TrimSpace(raw[absEnd:])
	if before != "" && after != "" {
		plainAndTimed = before + "\n" + after
	} else if before != "" {
		plainAndTimed = before
	} else {
		plainAndTimed = after
	}
	return plainAndTimed, transTTML
}

type parsedLRCEntry struct {
	beginSec float64
	hasTime  bool
	rawLine  string
	plainTxt string
}

func parseLRCEntries(text string) []parsedLRCEntry {
	var out []parsedLRCEntry
	for _, raw := range strings.Split(text, "\n") {
		line := strings.TrimSpace(raw)
		if line == "" || lrcMetaTagRe.MatchString(line) {
			continue
		}
		var beginSec float64
		var hasTime bool
		if caps := lrcLineRe.FindStringSubmatch(line); len(caps) >= 3 {
			m, _ := strconv.ParseFloat(caps[1], 10)
			s, _ := strconv.ParseFloat(caps[2], 10)
			cs := 0.0
			if len(caps) >= 4 && caps[3] != "" {
				msRaw := caps[3]
				for len(msRaw) < 3 {
					msRaw += "0"
				}
				ms, _ := strconv.ParseFloat(msRaw[:3], 10)
				cs = ms / 1000.0
			}
			beginSec = m*60.0 + s + cs
			hasTime = true
		}
		noLineTS := neteaseTSRe.ReplaceAllString(line, "")
		noWordTS := wordTSRe.ReplaceAllString(noLineTS, "")
		plain := strings.TrimSpace(multiSpaceRe.ReplaceAllString(noWordTS, " "))
		if plain == "" {
			continue
		}
		out = append(out, parsedLRCEntry{
			beginSec: beginSec,
			hasTime:  hasTime,
			rawLine:  line,
			plainTxt: plain,
		})
	}
	return out
}

func buildTranslationTTMLFromEntries(entries []parsedLRCEntry, noTrans bool) string {
	if noTrans || len(entries) < 2 {
		return ""
	}
	var nodes []string
	for i := 0; i < len(entries); i++ {
		cur := entries[i]
		if !cur.hasTime {
			continue
		}
		isSameTimeTrans := false
		if i > 0 && entries[i-1].hasTime && math.Abs(entries[i-1].beginSec-cur.beginSec) < 0.05 {
			isSameTimeTrans = true
		}
		if !isSameTimeTrans {
			continue
		}
		endSec := cur.beginSec + 3.0
		for j := i + 1; j < len(entries); j++ {
			if entries[j].hasTime && entries[j].beginSec > cur.beginSec+0.05 {
				endSec = entries[j].beginSec
				break
			}
		}
		nodes = append(nodes, fmt.Sprintf(
			`<p ttm:role="x-translation" begin="%s" end="%s">%s</p>`,
			formatTTMLAttrTime(cur.beginSec),
			formatTTMLAttrTime(endSec),
			html.EscapeString(cur.plainTxt),
		))
	}
	if len(nodes) == 0 {
		return ""
	}
	return `<div ttm:role="x-translation">` + "\n" + strings.Join(nodes, "\n") + "\n</div>"
}

func buildLyricsResult(filtered string, spatialOffset float64) Result {
	if filtered == "" {
		return Result{}
	}
	cleanLines, transTTML := splitTTMLTranslationBlock(filtered)
	isWord := strings.Contains(cleanLines, "<p begin=") || strings.Contains(cleanLines, "ttm:role=") || wordTSRe.MatchString(cleanLines) || transTTML != ""
	if isWord {
		ttmlOut := cleanLines
		if transTTML != "" {
			if ttmlOut != "" {
				ttmlOut += "\n" + transTTML
			} else {
				ttmlOut = transTTML
			}
		}
		return Result{
			LRC:           StripWordTimestamps(cleanLines),
			TTML:          ttmlOut,
			HasWordTiming: true,
			SpatialOffset: spatialOffset,
		}
	}
	return Result{
		LRC:           cleanLines,
		TTML:          "",
		HasWordTiming: false,
		SpatialOffset: spatialOffset,
	}
}

func fetchLyricsFromExternalAPI(ctx context.Context, client *http.Client, apiURL, title, artist, album, targetLang string) string {
	trimmed := strings.TrimSpace(apiURL)
	if trimmed == "" || strings.TrimSpace(title) == "" {
		return ""
	}
	if !strings.Contains(trimmed, "://") {
		trimmed = "https://" + trimmed
	}
	u, err := url.Parse(trimmed)
	if err != nil {
		return ""
	}
	if u.Path == "" || u.Path == "/" {
		u.Path = "/rest/ttml.view"
	}
	q := u.Query()
	q.Set("title", strings.TrimSpace(title))
	if strings.TrimSpace(artist) != "" {
		q.Set("artist", strings.TrimSpace(artist))
	} else {
		q.Del("artist")
	}
	if strings.TrimSpace(album) != "" {
		q.Set("album", strings.TrimSpace(album))
	} else {
		q.Del("album")
	}
	q.Set("headers", targetLang)
	u.RawQuery = q.Encode()

	reqCtx, cancel := context.WithTimeout(ctx, 15*time.Second)
	defer cancel()
	req, err := http.NewRequestWithContext(reqCtx, http.MethodGet, u.String(), nil)
	if err != nil {
		return ""
	}
	req.Header.Set("User-Agent", "Mozilla/5.0")

	resp, err := client.Do(req)
	if err != nil {
		return ""
	}
	defer resp.Body.Close()
	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
		return ""
	}
	bodyBytes, err := io.ReadAll(resp.Body)
	if err != nil {
		return ""
	}
	body := string(bodyBytes)

	raw := body
	var parsed map[string]any
	if json.Unmarshal(bodyBytes, &parsed) == nil {
		if sr, ok := parsed["subsonic-response"].(map[string]any); ok {
			if ly, ok := sr["lyrics"].(map[string]any); ok {
				if val, ok := ly["value"].(string); ok {
					raw = val
				}
			} else if ll, ok := sr["lyricsList"].(map[string]any); ok {
				if arr, ok := ll["lyrics"].([]any); ok && len(arr) > 0 {
					if first, ok := arr[0].(map[string]any); ok {
						if val, ok := first["value"].(string); ok {
							raw = val
						}
					}
				}
			}
		}
	}
	return FilterValidLyrics(raw)
}

func appendUniqueSF(list []string, sf string) []string {
	sf = strings.ToLower(strings.TrimSpace(sf))
	if sf == "" {
		return list
	}
	for _, item := range list {
		if item == sf {
			return list
		}
	}
	return append(list, sf)
}

func extractTTMLString(attrs map[string]any, targetLang string) string {
	if attrs == nil {
		return ""
	}
	var val any
	if v, ok := attrs["ttmlLocalizations"]; ok && v != nil {
		val = v
	} else if v, ok := attrs["ttml"]; ok && v != nil {
		val = v
	}
	switch t := val.(type) {
	case string:
		return t
	case map[string]any:
		for _, k := range []string{targetLang, "cn", "en"} {
			if s, ok := t[k].(string); ok && s != "" {
				return s
			}
		}
		for _, v := range t {
			if s, ok := v.(string); ok && s != "" {
				return s
			}
		}
	}
	return ""
}

// Fetch 按下载站逻辑抓取、解析并缓存歌词（支持多区域回退、Atmos lyricOffset 与翻译逐字对齐）。
func Fetch(ctx context.Context, opts FetchOptions) Result {
	targetLang := strings.ToLower(strings.TrimSpace(opts.LyricLang))
	if targetLang == "" {
		targetLang = "cn"
	}
	apiTrimmed := strings.TrimSpace(opts.LyricAPI)
	hasWrapper := opts.WrapperLyricsFetcher != nil
	cacheKey := fmt.Sprintf("%s_%v_%s_%s_%v_%v", opts.SongID, opts.NoTrans, targetLang, apiTrimmed, opts.IsAtmos, hasWrapper)
	if cached, ok := getCachedLyrics(cacheKey); ok {
		return cached
	}

	client := opts.HTTPClient
	if client == nil {
		client = defaultLyricsHTTPClient
	}

	if apiTrimmed != "" {
		if apiLrc := fetchLyricsFromExternalAPI(ctx, client, apiTrimmed, opts.Title, opts.Artist, opts.Album, targetLang); apiLrc != "" {
			res := buildLyricsResult(apiLrc, 0)
			putCachedLyrics(cacheKey, res)
			return res
		}
	}

	wrapperLang := strings.Split(lyricLangParamFor(targetLang), ",")[0]
	wantSyllable := !opts.NoTrans

	parseWrapperRaw := func(raw string) Result {
		trimmed := strings.TrimSpace(raw)
		if trimmed == "" {
			return Result{}
		}
		if strings.Contains(trimmed, "<tt") || strings.Contains(trimmed, "<p ") {
			offsetSec := 0.0
			if opts.IsAtmos {
				offsetSec = ExtractSpatialLyricOffset(trimmed)
			}
			enhanced := ParseTTMLToEnhancedLRC(trimmed, targetLang, opts.NoTrans, offsetSec)
			filtered := FilterValidLyrics(enhanced)
			if filtered == "" {
				return Result{}
			}
			return buildLyricsResult(filtered, offsetSec)
		}
		filtered := FilterValidLyrics(trimmed)
		if filtered == "" {
			return Result{}
		}
		res := buildLyricsResult(filtered, 0)
		if !opts.NoTrans {
			entries := parseLRCEntries(filtered)
			if transBlock := buildTranslationTTMLFromEntries(entries, opts.NoTrans); transBlock != "" {
				if res.TTML == "" {
					res.TTML = filtered + "\n" + transBlock
					res.HasWordTiming = true
				} else if !strings.Contains(res.TTML, `ttm:role="x-translation"`) {
					res.TTML = res.TTML + "\n" + transBlock
				}
			}
		}
		return res
	}

	if !opts.HasAppleLyrics || strings.TrimSpace(opts.SongID) == "" || strings.TrimSpace(opts.DeveloperToken) == "" {
		if opts.WrapperLyricsFetcher != nil && strings.TrimSpace(opts.SongID) != "" {
			if raw, err := opts.WrapperLyricsFetcher(ctx, opts.SongID, wrapperLang, wantSyllable); err == nil {
				if res := parseWrapperRaw(raw); res.LRC != "" {
					putCachedLyrics(cacheKey, res)
					return res
				}
			}
		}
		return Result{}
	}

	sf := strings.ToLower(strings.TrimSpace(opts.Storefront))
	var sfList []string
	sfList = appendUniqueSF(sfList, sf)
	sfList = appendUniqueSF(sfList, targetLang)
	switch sf {
	case "tw":
		sfList = appendUniqueSF(sfList, "hk")
		sfList = appendUniqueSF(sfList, "cn")
	case "hk":
		sfList = appendUniqueSF(sfList, "tw")
		sfList = appendUniqueSF(sfList, "cn")
	case "cn":
		sfList = appendUniqueSF(sfList, "hk")
		sfList = appendUniqueSF(sfList, "tw")
	default:
		sfList = appendUniqueSF(sfList, "cn")
		sfList = appendUniqueSF(sfList, "hk")
		sfList = appendUniqueSF(sfList, "tw")
	}
	sfList = appendUniqueSF(sfList, "us")

	hasAnyMUT := false
	if opts.MediaUserTokenFor != nil {
		for _, curSF := range sfList {
			if len(strings.TrimSpace(opts.MediaUserTokenFor(curSF))) > 50 {
				hasAnyMUT = true
				break
			}
		}
	}
	if !hasAnyMUT && opts.WrapperLyricsFetcher != nil {
		if raw, err := opts.WrapperLyricsFetcher(ctx, opts.SongID, wrapperLang, wantSyllable); err == nil {
			if res := parseWrapperRaw(raw); res.LRC != "" {
				putCachedLyrics(cacheKey, res)
				return res
			}
		}
	}

	langParam := lyricLangParamFor(targetLang)
	encodedLang := url.QueryEscape(langParam)
	lrcTypes := []string{"syllable-lyrics", "lyrics"}

	fetchOne := func(cCtx context.Context, curSF, ltype string) (Result, bool, bool) {
		muTok := ""
		if opts.MediaUserTokenFor != nil {
			muTok = strings.TrimSpace(opts.MediaUserTokenFor(curSF))
		}
		reqURL := fmt.Sprintf(
			"https://amp-api.music.apple.com/v1/catalog/%s/songs/%s/%s?l=%s&extend=ttmlLocalizations",
			curSF, opts.SongID, ltype, encodedLang,
		)
		reqCtx, cancel := context.WithTimeout(cCtx, 15*time.Second)
		defer cancel()
		req, err := http.NewRequestWithContext(reqCtx, http.MethodGet, reqURL, nil)
		if err != nil {
			return Result{}, false, false
		}
		req.Header.Set("Authorization", "Bearer "+opts.DeveloperToken)
		req.Header.Set("Origin", "https://music.apple.com")
		req.Header.Set("Referer", "https://music.apple.com/")
		req.Header.Set("Accept-Language", langParam)
		if muTok != "" {
			req.Header.Set("Media-User-Token", muTok)
		}

		resp, err := client.Do(req)
		if err != nil {
			return Result{}, false, false
		}
		bodyBytes, readErr := io.ReadAll(resp.Body)
		resp.Body.Close()
		if readErr != nil || resp.StatusCode != http.StatusOK {
			return Result{}, false, false
		}

		var parsed struct {
			Data []struct {
				Attributes map[string]any `json:"attributes"`
			} `json:"data"`
		}
		if json.Unmarshal(bodyBytes, &parsed) != nil || len(parsed.Data) == 0 {
			return Result{}, false, false
		}

		ttml := extractTTMLString(parsed.Data[0].Attributes, targetLang)
		if ttml == "" {
			return Result{}, false, false
		}

		offsetSec := 0.0
		if opts.IsAtmos {
			offsetSec = ExtractSpatialLyricOffset(ttml)
		}
		enhanced := ParseTTMLToEnhancedLRC(ttml, targetLang, opts.NoTrans, offsetSec)
		filtered := FilterValidLyrics(enhanced)
		if filtered == "" {
			return Result{}, false, false
		}

		return buildLyricsResult(filtered, offsetSec), hasTransRe.MatchString(ttml), true
	}

	var fallback Result
	if len(sfList) > 0 {
		if res, hasTrans, ok := fetchOne(ctx, sfList[0], lrcTypes[0]); ok {
			if opts.NoTrans || hasTrans {
				putCachedLyrics(cacheKey, res)
				return res
			}
			fallback = res
		}
	}

	type lrcCand struct {
		sf    string
		ltype string
	}
	var cands []lrcCand
	for i, curSF := range sfList {
		for j, ltype := range lrcTypes {
			if i == 0 && j == 0 {
				continue
			}
			cands = append(cands, lrcCand{sf: curSF, ltype: ltype})
		}
	}

	if len(cands) > 0 {
		type candOut struct {
			idx      int
			res      Result
			hasTrans bool
			ok       bool
		}
		candCtx, candCancel := context.WithCancel(ctx)
		defer candCancel()
		resCh := make(chan candOut, len(cands))
		for idx, c := range cands {
			go func(i int, cand lrcCand) {
				r, ht, ok := fetchOne(candCtx, cand.sf, cand.ltype)
				resCh <- candOut{idx: i, res: r, hasTrans: ht, ok: ok}
			}(idx, c)
		}

		bestFallbackIdx := len(cands) + 1
		for range cands {
			o := <-resCh
			if !o.ok {
				continue
			}
			if opts.NoTrans || o.hasTrans {
				candCancel()
				putCachedLyrics(cacheKey, o.res)
				return o.res
			}
			if fallback.LRC == "" || o.idx < bestFallbackIdx {
				fallback = o.res
				bestFallbackIdx = o.idx
			}
		}
	}

	if fallback.LRC != "" {
		putCachedLyrics(cacheKey, fallback)
		return fallback
	}
	if opts.WrapperLyricsFetcher != nil {
		if raw, err := opts.WrapperLyricsFetcher(ctx, opts.SongID, wrapperLang, wantSyllable); err == nil {
			if res := parseWrapperRaw(raw); res.LRC != "" {
				putCachedLyrics(cacheKey, res)
				return res
			}
		}
	}
	return Result{}
}
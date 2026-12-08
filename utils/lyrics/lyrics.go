package lyrics

import (
	"context"
	"encoding/json"
	"fmt"
	"io"
	"net/http"
	"net/url"
	"strings"
	"sync"
	"time"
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
	HasAppleLyrics    bool
	IsAtmos           bool // Atmos 音轨自动应用 <audio role="spatial" lyricOffset="..."> 偏移
	HTTPClient        *http.Client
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

func buildLyricsResult(filtered string, spatialOffset float64) Result {
	if filtered == "" {
		return Result{}
	}
	isWord := strings.Contains(filtered, "<p begin=") || strings.Contains(filtered, "ttm:role=") || wordTSRe.MatchString(filtered)
	if isWord {
		return Result{
			LRC:           StripWordTimestamps(filtered),
			TTML:          filtered,
			HasWordTiming: true,
			SpatialOffset: spatialOffset,
		}
	}
	return Result{
		LRC:           filtered,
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
	cacheKey := fmt.Sprintf("%s_%v_%s_%s_%v", opts.SongID, opts.NoTrans, targetLang, apiTrimmed, opts.IsAtmos)
	if cached, ok := getCachedLyrics(cacheKey); ok {
		return cached
	}

	client := opts.HTTPClient
	if client == nil {
		client = &http.Client{Timeout: 20 * time.Second}
	}

	if apiTrimmed != "" {
		if apiLrc := fetchLyricsFromExternalAPI(ctx, client, apiTrimmed, opts.Title, opts.Artist, opts.Album, targetLang); apiLrc != "" {
			res := buildLyricsResult(apiLrc, 0)
			putCachedLyrics(cacheKey, res)
			return res
		}
	}

	if !opts.HasAppleLyrics || strings.TrimSpace(opts.SongID) == "" || strings.TrimSpace(opts.DeveloperToken) == "" {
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

	langParam := lyricLangParamFor(targetLang)
	encodedLang := url.QueryEscape(langParam)
	lrcTypes := []string{"syllable-lyrics", "lyrics"}

	var fallback Result

	for _, curSF := range sfList {
		muTok := ""
		if opts.MediaUserTokenFor != nil {
			muTok = strings.TrimSpace(opts.MediaUserTokenFor(curSF))
		}
		for _, ltype := range lrcTypes {
			reqURL := fmt.Sprintf(
				"https://amp-api.music.apple.com/v1/catalog/%s/songs/%s/%s?l=%s&extend=ttmlLocalizations",
				curSF, opts.SongID, ltype, encodedLang,
			)
			reqCtx, cancel := context.WithTimeout(ctx, 15*time.Second)
			req, err := http.NewRequestWithContext(reqCtx, http.MethodGet, reqURL, nil)
			if err != nil {
				cancel()
				continue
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
				cancel()
				continue
			}
			bodyBytes, readErr := io.ReadAll(resp.Body)
			resp.Body.Close()
			cancel()
			if readErr != nil || resp.StatusCode != http.StatusOK {
				continue
			}

			var parsed struct {
				Data []struct {
					Attributes map[string]any `json:"attributes"`
				} `json:"data"`
			}
			if json.Unmarshal(bodyBytes, &parsed) != nil || len(parsed.Data) == 0 {
				continue
			}

			ttml := extractTTMLString(parsed.Data[0].Attributes, targetLang)
			if ttml == "" {
				continue
			}

			offsetSec := 0.0
			if opts.IsAtmos {
				offsetSec = ExtractSpatialLyricOffset(ttml)
			}
			enhanced := ParseTTMLToEnhancedLRC(ttml, targetLang, opts.NoTrans, offsetSec)
			filtered := FilterValidLyrics(enhanced)
			if filtered == "" {
				continue
			}

			res := buildLyricsResult(filtered, offsetSec)
			hasTrans := hasTransRe.MatchString(ttml)
			if opts.NoTrans || hasTrans {
				putCachedLyrics(cacheKey, res)
				return res
			}
			if fallback.LRC == "" {
				fallback = res
			}
		}
	}

	if fallback.LRC != "" {
		putCachedLyrics(cacheKey, fallback)
		return fallback
	}
	return Result{}
}
package mvmedia

import (
	"bufio"
	"bytes"
	"context"
	"encoding/hex"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"main/internal/media"
	"net/http"
	"os"
	"sort"
	"strings"
	"sync"
	"sync/atomic"
	"time"
)

const (
	appleMusicWebPlaybackURL = "https://play.music.apple.com/WebObjects/MZPlay.woa/wa/webPlayback"
	appleWebPlaybackURL      = "https://play.itunes.apple.com/WebObjects/MZPlay.woa/wa/webPlayback"
	appleMVLicenseURL        = "https://play.itunes.apple.com/WebObjects/MZPlay.woa/wa/acquireWebPlaybackLicense"
	appleRadioLicenseURL     = "https://linear.tv.apple.com/v1/radio/streaming-key-delivery"
)

type MVDownloadOptions struct {
	AdamID         string
	Storefront     string
	MasterURL      string
	KeyServerURL   string
	IsRadio        bool
	DeveloperToken string
	MediaUserToken string
	Language       string
	MaxHeight      int
	PreferAtmos    bool
	Concurrency    int
	OutputPath     string
	Metadata       media.MP4Metadata
	CoverBytes     []byte
	HTTPClient         *http.Client
	Progress           chan<- media.ProgressUpdate
	WebPlaybackFetcher func(ctx context.Context, adamID string) ([]byte, error)
	LicenseFetcher     func(ctx context.Context, adamID, challengeB64, uri, drmType string) (string, error)
}

func parseWebPlaybackMasterURL(raw []byte) (string, error) {
	trimmed := strings.TrimSpace(string(raw))
	if trimmed != "" && !strings.HasPrefix(trimmed, "{") && strings.Contains(strings.ToLower(trimmed), ".m3u8") {
		return trimmed, nil
	}
	var parsed struct {
		HLSPlaylistURL string `json:"hls-playlist-url"`
		URL            string `json:"url"`
		M3U8           string `json:"m3u8"`
		SongList       []struct {
			HLSPlaylistURL string `json:"hls-playlist-url"`
			Assets         []struct {
				Flavor string `json:"flavor"`
				URL    string `json:"URL"`
			} `json:"assets"`
		} `json:"songList"`
		CustomerMessage string `json:"customerMessage"`
		FailureType     string `json:"failureType"`
	}
	if err := json.Unmarshal(raw, &parsed); err != nil {
		return "", err
	}
	if u := strings.TrimSpace(parsed.HLSPlaylistURL); u != "" {
		return u, nil
	}
	if u := strings.TrimSpace(parsed.M3U8); u != "" {
		return u, nil
	}
	if u := strings.TrimSpace(parsed.URL); u != "" && strings.Contains(strings.ToLower(u), ".m3u8") {
		return u, nil
	}
	if len(parsed.SongList) > 0 {
		if u := strings.TrimSpace(parsed.SongList[0].HLSPlaylistURL); u != "" {
			return u, nil
		}
		for _, a := range parsed.SongList[0].Assets {
			if strings.Contains(strings.ToLower(a.URL), ".m3u8") {
				return a.URL, nil
			}
		}
		if len(parsed.SongList[0].Assets) > 0 && parsed.SongList[0].Assets[0].URL != "" {
			return parsed.SongList[0].Assets[0].URL, nil
		}
	}
	if parsed.CustomerMessage != "" {
		return "", errors.New(parsed.CustomerMessage)
	}
	if parsed.FailureType != "" {
		return "", errors.New(parsed.FailureType)
	}
	return "", errors.New("webPlayback 未返回可用资源")
}

func FetchMVWebPlaybackMaster(ctx context.Context, client *http.Client, adamID, storefront, devToken, mut, lang string) (string, error) {
	if client == nil {
		client = &http.Client{Timeout: 30 * time.Second}
	}
	endpoints := []string{appleMusicWebPlaybackURL, appleWebPlaybackURL}
	cc := strings.ToUpper(strings.TrimSpace(storefront))
	var payloads []map[string]any
	if cc != "" {
		payloads = append(payloads,
			map[string]any{"salableAdamId": adamID, "countryCode": cc},
			map[string]any{"adamId": adamID, "countryCode": cc},
			map[string]any{"stationId": adamID, "countryCode": cc},
			map[string]any{"radioId": adamID, "countryCode": cc},
		)
	}
	payloads = append(payloads,
		map[string]any{"salableAdamId": adamID},
		map[string]any{"adamId": adamID},
	)
	if lang != "" {
		payloads = append(payloads, map[string]any{"salableAdamId": adamID, "language": lang})
	}

	var lastErr error
	for _, ep := range endpoints {
		for _, pl := range payloads {
			bodyBytes, _ := json.Marshal(pl)
			req, err := http.NewRequestWithContext(ctx, http.MethodPost, ep, bytes.NewReader(bodyBytes))
			if err != nil {
				lastErr = err
				continue
			}
			req.Header.Set("Authorization", "Bearer "+devToken)
			req.Header.Set("Media-User-Token", mut)
			req.Header.Set("x-apple-music-user-token", mut)
			req.Header.Set("Origin", "https://music.apple.com")
			req.Header.Set("Referer", "https://music.apple.com/")
			req.Header.Set("Content-Type", "application/json")
			req.Header.Set("User-Agent", "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Safari/605.1.15")

			resp, err := client.Do(req)
			if err != nil {
				lastErr = err
				continue
			}
			raw, readErr := io.ReadAll(resp.Body)
			resp.Body.Close()
			if readErr != nil {
				lastErr = readErr
				continue
			}
			if resp.StatusCode != http.StatusOK {
				lastErr = fmt.Errorf("webPlayback HTTP %d: %s", resp.StatusCode, strings.TrimSpace(string(raw)))
				continue
			}

			var parsed struct {
				SongList []struct {
					HLSPlaylistURL string `json:"hls-playlist-url"`
					Assets         []struct {
						Flavor string `json:"flavor"`
						URL    string `json:"URL"`
					} `json:"assets"`
				} `json:"songList"`
				CustomerMessage string `json:"customerMessage"`
				FailureType     string `json:"failureType"`
			}
			if err := json.Unmarshal(raw, &parsed); err != nil {
				lastErr = err
				continue
			}
			if len(parsed.SongList) > 0 {
				if u := strings.TrimSpace(parsed.SongList[0].HLSPlaylistURL); u != "" {
					return u, nil
				}
				for _, a := range parsed.SongList[0].Assets {
					if strings.Contains(strings.ToLower(a.URL), ".m3u8") {
						return a.URL, nil
					}
				}
				if len(parsed.SongList[0].Assets) > 0 && parsed.SongList[0].Assets[0].URL != "" {
					return parsed.SongList[0].Assets[0].URL, nil
				}
			}
			if parsed.CustomerMessage != "" {
				lastErr = errors.New(parsed.CustomerMessage)
			} else if parsed.FailureType != "" {
				lastErr = errors.New(parsed.FailureType)
			}
		}
	}
	if lastErr != nil {
		return "", fmt.Errorf("webPlayback 未返回可用资源: %w", lastErr)
	}
	return "", errors.New("webPlayback 未返回可用资源（请检查 media-user-token）")
}

func requestAppleWebLicense(ctx context.Context, client *http.Client, targetURL string, payload map[string]any, devToken, mut string) (map[string]any, error) {
	bodyBytes, err := json.Marshal(payload)
	if err != nil {
		return nil, err
	}
	req, err := http.NewRequestWithContext(ctx, http.MethodPost, targetURL, bytes.NewReader(bodyBytes))
	if err != nil {
		return nil, err
	}
	req.Header.Set("Authorization", "Bearer "+devToken)
	req.Header.Set("Media-User-Token", mut)
	req.Header.Set("x-apple-music-user-token", mut)
	req.Header.Set("Origin", "https://music.apple.com")
	req.Header.Set("Referer", "https://music.apple.com/")
	req.Header.Set("User-Agent", "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Safari/605.1.15")
	req.Header.Set("Content-Type", "application/json")

	resp, err := client.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()
	raw, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}
	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
		return nil, fmt.Errorf("license HTTP %d: %s", resp.StatusCode, strings.TrimSpace(string(raw)))
	}
	var out map[string]any
	if err := json.Unmarshal(raw, &out); err != nil {
		return nil, err
	}
	return out, nil
}

func acquirePlayReadyKey(ctx context.Context, client *http.Client, prCDM *PlayReadyCDM, adamID, prURI, keyServerURL, devToken, mut string, licenseFetcher func(ctx context.Context, adamID, challengeB64, uri, drmType string) (string, error)) ([16]byte, error) {
	var zero [16]byte
	wrmHeader, err := ParsePlayReadyPSSH(prURI)
	if err != nil {
		return zero, fmt.Errorf("解析 PlayReady PSSH 失败: %w", err)
	}
	session, err := prCDM.Open()
	if err != nil {
		return zero, err
	}
	defer prCDM.Close(session)

	challengeXML, err := prCDM.LicenseChallenge(session, wrmHeader, uint64(time.Now().Unix()))
	if err != nil {
		return zero, err
	}
	challengeB64 := Base64Encode([]byte(challengeXML))

	var licenseB64 string
	if len(mut) <= 50 && licenseFetcher != nil {
		lic, err := licenseFetcher(ctx, adamID, challengeB64, prURI, "pr")
		if err != nil {
			return zero, err
		}
		licenseB64 = lic
	} else if keyServerURL != "" {
		format := StationLicenseFormat(keyServerURL)
		body := BuildStationLicenseBody(format, adamID, challengeB64, prURI, "playready", nil)
		respMap, err := requestAppleWebLicense(ctx, client, keyServerURL, body, devToken, mut)
		if err == nil {
			licenseB64, err = ExtractStationLicense(format, respMap)
		}
		if err != nil || licenseB64 == "" {
			if licenseFetcher != nil {
				if lic, wErr := licenseFetcher(ctx, adamID, challengeB64, prURI, "pr"); wErr == nil && lic != "" {
					licenseB64 = lic
					err = nil
				}
			}
			if err != nil {
				return zero, err
			}
		}
	} else {
		reqBody := map[string]any{
			"challenge":      challengeB64,
			"key-system":     "com.microsoft.playready",
			"uri":            prURI,
			"adamId":         adamID,
			"isLibrary":      false,
			"user-initiated": true,
		}
		respMap, err := requestAppleWebLicense(ctx, client, appleMVLicenseURL, reqBody, devToken, mut)
		if err != nil {
			if licenseFetcher != nil {
				if lic, wErr := licenseFetcher(ctx, adamID, challengeB64, prURI, "pr"); wErr == nil && lic != "" {
					licenseB64 = lic
				}
			}
			if licenseB64 == "" {
				return zero, err
			}
		} else {
			lic, _ := respMap["license"].(string)
			if lic == "" {
				return zero, fmt.Errorf("PlayReady 响应缺少 license: %v", respMap)
			}
			licenseB64 = lic
		}
	}

	licenseXML, err := Base64DecodeStrict(licenseB64)
	if err != nil {
		return zero, fmt.Errorf("解码 PlayReady license 失败: %w", err)
	}
	keys, err := prCDM.ParseLicense(session, licenseXML)
	if err != nil {
		return zero, err
	}
	if len(keys) == 0 {
		return zero, errors.New("PlayReady license 中未找到密钥")
	}
	return keys[0].Key, nil
}

func acquireWidevineKey(ctx context.Context, client *http.Client, wvCDM *WidevineCDM, adamID, wvURI, kidHex, keyServerURL, devToken, mut string, licenseFetcher func(ctx context.Context, adamID, challengeB64, uri, drmType string) (string, error)) ([16]byte, error) {
	var zero [16]byte
	var cencHeader []byte
	var kidBytes []byte
	var err error

	if strings.Contains(wvURI, "base64,") {
		idx := strings.Index(wvURI, "base64,")
		rawPSSH, decErr := Base64DecodeStrict(wvURI[idx+7:])
		if decErr == nil && len(rawPSSH) > 0 {
			cencHeader, err = WidevineCENHeader(rawPSSH)
		}
	}
	if len(cencHeader) == 0 {
		if kidHex == "" {
			kidHex = ExtractKIDHexFromSKD(wvURI)
		}
		if kidHex == "" {
			return zero, errors.New("缺少 Widevine PSSH 或 KID")
		}
		var decErr error
		kidBytes, decErr = hex.DecodeString(kidHex)
		if decErr != nil || len(kidBytes) != 16 {
			return zero, errors.New("无效的 Widevine KID")
		}
		cencHeader = WidevineCENHeaderForKID(kidBytes)
	}
	if err != nil {
		return zero, err
	}

	reqURI := wvURI
	if !strings.HasPrefix(strings.ToLower(reqURI), "data:") && len(kidBytes) == 16 {
		reqURI = "data:;base64," + Base64Encode(kidBytes)
	}

	session, err := wvCDM.Open()
	if err != nil {
		return zero, err
	}
	defer wvCDM.Close(session)

	challengeBytes, err := wvCDM.LicenseChallenge(session, cencHeader, uint64(time.Now().Unix()))
	if err != nil {
		return zero, err
	}
	challengeB64 := Base64Encode(challengeBytes)

	type licAttempt struct {
		url    string
		format string
		body   map[string]any
	}
	var attempts []licAttempt
	isStationID := strings.HasPrefix(adamID, "ra.") || strings.HasPrefix(adamID, "station")

	if keyServerURL != "" {
		format := StationLicenseFormat(keyServerURL)
		attempts = append(attempts, licAttempt{
			url:    keyServerURL,
			format: format,
			body:   BuildStationLicenseBody(format, adamID, challengeB64, reqURI, "widevine", nil),
		})
	}
	if isStationID {
		attempts = append(attempts, licAttempt{
			url: appleRadioLicenseURL,
			body: map[string]any{
				"challenge":      challengeB64,
				"key-system":     "com.widevine.alpha",
				"uri":            reqURI,
				"adamId":         adamID,
				"isLibrary":      false,
				"user-initiated": true,
			},
		})
	}
	attempts = append(attempts, licAttempt{
		url: appleMVLicenseURL,
		body: map[string]any{
			"challenge":      challengeB64,
			"key-system":     "com.widevine.alpha",
			"uri":            reqURI,
			"adamId":         adamID,
			"isLibrary":      false,
			"user-initiated": true,
		},
	})
	if strings.HasPrefix(adamID, "ra.") {
		attempts = append(attempts, licAttempt{
			url: appleMVLicenseURL,
			body: map[string]any{
				"challenge":      challengeB64,
				"key-system":     "com.widevine.alpha",
				"uri":            reqURI,
				"adamId":         strings.TrimPrefix(adamID, "ra."),
				"isLibrary":      false,
				"user-initiated": true,
			},
		})
	}

	var licenseB64 string
	var lastErr error
	if len(mut) <= 50 && licenseFetcher != nil {
		lic, err := licenseFetcher(ctx, adamID, challengeB64, reqURI, "wv")
		if err != nil {
			return zero, err
		}
		licenseB64 = lic
	} else {
		for _, at := range attempts {
			respMap, reqErr := requestAppleWebLicense(ctx, client, at.url, at.body, devToken, mut)
			if reqErr != nil {
				lastErr = reqErr
				continue
			}
			if at.format != "" {
				if lic, exErr := ExtractStationLicense(at.format, respMap); exErr == nil && lic != "" {
					licenseB64 = lic
					break
				}
			}
			if lic, _ := respMap["license"].(string); lic != "" {
				licenseB64 = lic
				break
			}
			lastErr = fmt.Errorf("Widevine 响应缺少 license: %v", respMap)
		}
		if licenseB64 == "" && licenseFetcher != nil {
			if lic, wErr := licenseFetcher(ctx, adamID, challengeB64, reqURI, "wv"); wErr == nil && lic != "" {
				licenseB64 = lic
			}
		}
	}
	if licenseB64 == "" {
		return zero, lastErr
	}

	licenseBytes, err := Base64DecodeStrict(licenseB64)
	if err != nil {
		return zero, fmt.Errorf("解码 Widevine license 失败: %w", err)
	}
	keys, err := wvCDM.ParseLicense(session, licenseBytes)
	if err != nil {
		return zero, err
	}
	if len(keys) == 0 {
		return zero, errors.New("Widevine license 中未找到密钥")
	}
	return keys[0].Key, nil
}

type preparedMVTrack struct {
	name      string
	playlist  *MediaPlaylist
	stream    *MVStream
	clearInit []byte
	keys      map[string][16]byte
	isRadio   bool
}

func prepareTrack(
	ctx context.Context,
	client *http.Client,
	prCDM *PlayReadyCDM,
	wvCDM *WidevineCDM,
	opts MVDownloadOptions,
	track MasterTrack,
	name string,
	trackBase uint32,
	radioOnly bool,
) (*preparedMVTrack, error) {
	req, err := http.NewRequestWithContext(ctx, http.MethodGet, track.URL, nil)
	if err != nil {
		return nil, err
	}
	resp, err := client.Do(req)
	if err != nil {
		return nil, err
	}
	bodyBytes, err := io.ReadAll(resp.Body)
	resp.Body.Close()
	if err != nil {
		return nil, err
	}
	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
		return nil, fmt.Errorf("track %s playlist HTTP %d", name, resp.StatusCode)
	}

	pl, err := ParseMedia(string(bodyBytes), track.URL)
	if err != nil {
		return nil, err
	}
	rawInit, err := FetchMediaResource(ctx, client, pl.Init)
	if err != nil {
		return nil, fmt.Errorf("拉取 %s init 段失败: %w", name, err)
	}

	var extractedKID string
	if radioOnly {
		extractedKID, _ = SanitizeRadioBuffer(rawInit)
	}

	keys := make(map[string][16]byte)
	type keySpec struct {
		cacheID string
		prURI   string
		wvURI   string
		fpURI   string
	}
	seen := make(map[string]bool)
	var specs []keySpec
	for _, seg := range pl.Segments {
		id := seg.PlayReadyKey + "|" + seg.WidevineKey + "|" + seg.FairPlayKey
		if id == "||" || seen[id] {
			continue
		}
		seen[id] = true
		specs = append(specs, keySpec{
			cacheID: id,
			prURI:   seg.PlayReadyKey,
			wvURI:   seg.WidevineKey,
			fpURI:   seg.FairPlayKey,
		})
	}

	cleanAdamID := opts.AdamID
	if strings.Contains(track.URL, "linear") && !strings.HasPrefix(cleanAdamID, "ra.") {
		cleanAdamID = "0"
	}

	for _, sp := range specs {
		kidHex := ExtractKIDHexFromSKD(sp.fpURI)
		if kidHex == "" {
			kidHex = extractedKID
		}

		var gotKey [16]byte
		var keyErr error

		if radioOnly {
			wvTarget := sp.wvURI
			if wvTarget == "" {
				wvTarget = sp.fpURI
			}
			gotKey, keyErr = acquireWidevineKey(ctx, client, wvCDM, cleanAdamID, wvTarget, kidHex, opts.KeyServerURL, opts.DeveloperToken, opts.MediaUserToken, opts.LicenseFetcher)
			if keyErr != nil && sp.prURI != "" {
				gotKey, keyErr = acquirePlayReadyKey(ctx, client, prCDM, cleanAdamID, sp.prURI, opts.KeyServerURL, opts.DeveloperToken, opts.MediaUserToken, opts.LicenseFetcher)
			}
		} else {
			prURI := sp.prURI
			if prURI == "" && kidHex != "" {
				prURI, _ = CreatePlayReadyObjectURI(kidHex)
			}
			if prURI != "" {
				gotKey, keyErr = acquirePlayReadyKey(ctx, client, prCDM, opts.AdamID, prURI, opts.KeyServerURL, opts.DeveloperToken, opts.MediaUserToken, opts.LicenseFetcher)
			} else {
				keyErr = errors.New("no PlayReady URI")
			}
			if keyErr != nil {
				wvTarget := sp.wvURI
				if wvTarget == "" {
					wvTarget = sp.fpURI
				}
				if wvKey, wvErr := acquireWidevineKey(ctx, client, wvCDM, opts.AdamID, wvTarget, kidHex, opts.KeyServerURL, opts.DeveloperToken, opts.MediaUserToken, opts.LicenseFetcher); wvErr == nil {
					gotKey = wvKey
					keyErr = nil
				} else {
					keyErr = fmt.Errorf("PlayReady: %v; Widevine: %v", keyErr, wvErr)
				}
			}
		}

		if keyErr != nil {
			return nil, fmt.Errorf("获取 %s 轨道密钥失败: %w", name, keyErr)
		}
		keys[sp.cacheID] = gotKey
	}

	stream, clearInit, err := OpenMVStream(rawInit, trackBase)
	if err != nil {
		return nil, fmt.Errorf("初始化 %s 流失败: %w", name, err)
	}
	return &preparedMVTrack{
		name:      name,
		playlist:  pl,
		stream:    stream,
		clearInit: clearInit,
		keys:      keys,
		isRadio:   radioOnly,
	}, nil
}

func fetchMVResourceWithRetry(ctx context.Context, client *http.Client, res MediaResource, netBytes *atomic.Int64) ([]byte, error) {
	var lastErr error
	for attempt := 0; attempt < 4; attempt++ {
		if ctx.Err() != nil {
			return nil, ctx.Err()
		}
		data, err := FetchMediaResource(ctx, client, res)
		if err == nil {
			netBytes.Add(int64(len(data)))
			return data, nil
		}
		lastErr = err
		if attempt < 3 {
			backoff := time.Duration(500*(1<<attempt)) * time.Millisecond
			select {
			case <-time.After(backoff):
			case <-ctx.Done():
				return nil, ctx.Err()
			}
		}
	}
	return nil, lastErr
}

func DownloadMVOrStation(ctx context.Context, opts MVDownloadOptions) error {
	client := opts.HTTPClient
	if client == nil {
		client = &http.Client{Timeout: 60 * time.Second}
	}

	prDev, err := DefaultPlayReadyDevice()
	if err != nil {
		return err
	}
	wvDev, err := DefaultWidevineDevice()
	if err != nil {
		return err
	}
	prCDM := NewPlayReadyCDM(prDev)
	wvCDM := NewWidevineCDM(wvDev)

	masterURL := strings.TrimSpace(opts.MasterURL)
	if masterURL == "" {
		if len(opts.MediaUserToken) <= 50 && opts.WebPlaybackFetcher != nil {
			rawWP, wpErr := opts.WebPlaybackFetcher(ctx, opts.AdamID)
			if wpErr != nil {
				return fmt.Errorf("wrapper /webplayback 失败: %w", wpErr)
			}
			masterURL, err = parseWebPlaybackMasterURL(rawWP)
			if err != nil {
				return err
			}
		} else {
			masterURL, err = FetchMVWebPlaybackMaster(ctx, client, opts.AdamID, opts.Storefront, opts.DeveloperToken, opts.MediaUserToken, opts.Language)
			if err != nil && opts.WebPlaybackFetcher != nil {
				if rawWP, wpErr := opts.WebPlaybackFetcher(ctx, opts.AdamID); wpErr == nil {
					if u, pErr := parseWebPlaybackMasterURL(rawWP); pErr == nil && u != "" {
						masterURL = u
						err = nil
					}
				}
			}
			if err != nil {
				return err
			}
		}
	}

	req, err := http.NewRequestWithContext(ctx, http.MethodGet, masterURL, nil)
	if err != nil {
		return err
	}
	resp, err := client.Do(req)
	if err != nil {
		return fmt.Errorf("拉取 Master M3U8 失败: %w", err)
	}
	masterBody, err := io.ReadAll(resp.Body)
	resp.Body.Close()
	if err != nil {
		return err
	}
	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
		return fmt.Errorf("Master M3U8 HTTP %d", resp.StatusCode)
	}

	master, err := ParseMaster(string(masterBody), masterURL)
	if err != nil {
		return err
	}
	videoTrack, audioTrack := SelectBestMVTracks(master, opts.MaxHeight, opts.PreferAtmos)
	if videoTrack == nil && audioTrack == nil {
		return errors.New("Master M3U8 中未找到可下载的音视频轨道")
	}

	radioOnly := opts.IsRadio && videoTrack == nil

	var (
		vPrep *preparedMVTrack
		aPrep *preparedMVTrack
		vErr  error
		aErr  error
	)
	var prepWg sync.WaitGroup
	if videoTrack != nil {
		prepWg.Add(1)
		go func() {
			defer prepWg.Done()
			vPrep, vErr = prepareTrack(ctx, client, prCDM, wvCDM, opts, *videoTrack, "video", 1, false)
		}()
	}
	if audioTrack != nil {
		prepWg.Add(1)
		go func() {
			defer prepWg.Done()
			baseID := uint32(100)
			if videoTrack == nil {
				baseID = 1
			}
			aPrep, aErr = prepareTrack(ctx, client, prCDM, wvCDM, opts, *audioTrack, "audio", baseID, radioOnly)
		}()
	}
	prepWg.Wait()
	if vErr != nil {
		return vErr
	}
	if aErr != nil {
		return aErr
	}

	var streams []*preparedMVTrack
	if vPrep != nil {
		streams = append(streams, vPrep)
	}
	if aPrep != nil {
		streams = append(streams, aPrep)
	}
	isMux := len(streams) > 1

	var initOut []byte
	if isMux {
		dur := vPrep.playlist.Duration
		if aPrep.playlist.Duration > dur {
			dur = aPrep.playlist.Duration
		}
		initOut, err = MuxInit(vPrep.stream, aPrep.stream, dur)
		if err != nil {
			return fmt.Errorf("合并音视频 init 失败: %w", err)
		}
	} else {
		initOut = streams[0].clearInit
	}

	type queueItem struct {
		track   *preparedMVTrack
		segment MediaSegment
	}
	var queue []queueItem
	for _, s := range streams {
		for _, seg := range s.playlist.Segments {
			queue = append(queue, queueItem{track: s, segment: seg})
		}
	}
	sort.SliceStable(queue, func(i, j int) bool {
		if queue[i].segment.Start != queue[j].segment.Start {
			return queue[i].segment.Start < queue[j].segment.Start
		}
		return queue[i].track.name == "video" && queue[j].track.name != "video"
	})

	tempFmp4Path := opts.OutputPath + ".fmp4.tmp"
	fmp4File, err := os.Create(tempFmp4Path)
	if err != nil {
		return err
	}
	defer func() {
		_ = fmp4File.Close()
		_ = os.Remove(tempFmp4Path)
	}()

	bw := bufio.NewWriterSize(fmp4File, 4*1024*1024)
	if _, err := bw.Write(initOut); err != nil {
		return err
	}

	concurrency := opts.Concurrency
	if concurrency <= 0 {
		concurrency = 6
	}
	if concurrency > 10 {
		concurrency = 10
	}
	if len(queue) < concurrency {
		concurrency = len(queue)
	}
	if concurrency < 1 {
		concurrency = 1
	}
	maxWindow := concurrency * 2
	if maxWindow < 6 {
		maxWindow = 6
	}

	pipeCtx, cancel := context.WithCancel(ctx)
	defer cancel()

	var (
		winMu      sync.Mutex
		winCond    = sync.NewCond(&winMu)
		rawMap     = make(map[int][]byte)
		nextFetch  = 0
		nextWrite  = 0
		firstErr   error
		firstErrMu sync.Mutex
		netBytes   atomic.Int64
		doneSegs   atomic.Int64
		startTime  = time.Now()
		lastReport atomic.Int64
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

	reportProgress := func(doneCount int, stage string, force bool) {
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
		if stage == "decrypt" {
			pct = 95
		} else if len(queue) > 0 {
			pct = doneCount * 90 / len(queue)
		}
		select {
		case opts.Progress <- media.ProgressUpdate{Percentage: pct, SpeedBPS: speed, Stage: stage}:
		default:
		}
	}

	reportProgress(0, "download", true)

	var wg sync.WaitGroup
	for w := 0; w < concurrency; w++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for {
				winMu.Lock()
				if pipeCtx.Err() != nil || nextFetch >= len(queue) {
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

				item := queue[idx]
				raw, err := fetchMVResourceWithRetry(pipeCtx, client, item.segment.Resource, &netBytes)
				if err != nil {
					setErr(fmt.Errorf("下载 %s 分片 %d 失败: %w", item.track.name, idx, err))
					return
				}
				if item.track.isRadio {
					SanitizeRadioBuffer(raw)
				}
				reportProgress(int(doneSegs.Add(1)), "download", false)

				winMu.Lock()
				rawMap[idx] = raw
				winCond.Broadcast()
				winMu.Unlock()
			}
		}()
	}

	var sequence uint32 = 1
	for nextWrite < len(queue) {
		winMu.Lock()
		for {
			if raw, ok := rawMap[nextWrite]; ok {
				delete(rawMap, nextWrite)
				idx := nextWrite
				nextWrite++
				winCond.Broadcast()
				winMu.Unlock()

				item := queue[idx]
				keyID := item.segment.PlayReadyKey + "|" + item.segment.WidevineKey + "|" + item.segment.FairPlayKey
				key := item.track.keys[keyID]

				clearFrag, err := item.track.stream.Fragment(raw, key, isMux, sequence)
				if err != nil {
					setErr(fmt.Errorf("解密 %s 分片 %d 失败: %w", item.track.name, idx, err))
					break
				}
				nMoof, err := CountMoof(clearFrag)
				if err != nil {
					setErr(err)
					break
				}
				sequence += nMoof
				if _, err := bw.Write(clearFrag); err != nil {
					setErr(err)
					break
				}
				reportProgress(nextWrite, "download", false)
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

	wg.Wait()
	if firstErr != nil {
		return firstErr
	}
	if err := pipeCtx.Err(); err != nil {
		return err
	}
	if err := bw.Flush(); err != nil {
		return err
	}
	if err := fmp4File.Close(); err != nil {
		return err
	}

	reportProgress(len(queue), "decrypt", true)
	finalMeta := opts.Metadata
	if videoTrack != nil {
		if finalMeta.MediaType == 0 {
			finalMeta.MediaType = 6
		}
		if finalMeta.HDVideo == 0 {
			switch {
			case videoTrack.Height >= 2160:
				finalMeta.HDVideo = 3
			case videoTrack.Height >= 1080:
				finalMeta.HDVideo = 2
			case videoTrack.Height >= 720:
				finalMeta.HDVideo = 1
			}
		}
	}
	if audioTrack != nil {
		audioInfo := strings.ToLower(audioTrack.Codec + " " + audioTrack.Codecs + " " + audioTrack.GroupID)
		if finalMeta.Codec == "" {
			switch {
			case strings.Contains(audioInfo, "ec-3") || strings.Contains(audioInfo, "atmos"):
				finalMeta.Codec = "ec-3"
			case strings.Contains(audioInfo, "ac-3"):
				finalMeta.Codec = "ac-3"
			case strings.Contains(audioInfo, "alac"):
				finalMeta.Codec = "alac"
			case strings.Contains(audioInfo, "mp4a") || strings.Contains(audioInfo, "aac"):
				finalMeta.Codec = "aac"
			}
		}
		if finalMeta.Mixer == "" && (strings.Contains(audioInfo, "atmos") || strings.Contains(audioInfo, "ec-3")) {
			finalMeta.Mixer = "atmos"
		}
	}
	if finalMeta.DurationInMillis == 0 {
		var durSec float64
		if vPrep != nil && vPrep.playlist.Duration > durSec {
			durSec = vPrep.playlist.Duration
		}
		if aPrep != nil && aPrep.playlist.Duration > durSec {
			durSec = aPrep.playlist.Duration
		}
		if durSec > 0 {
			finalMeta.DurationInMillis = uint64(durSec * 1000)
		}
	}

	ilstTags := media.BuildIlstPayload(finalMeta, opts.CoverBytes)
	defragOpts := MVDefragOptions().WithTags(ilstTags)
	if radioOnly {
		defragOpts = SongDefragOptions().WithTags(ilstTags)
	}

	if err := DefragmentFile(tempFmp4Path, opts.OutputPath, defragOpts); err != nil {
		rawFmp4, readErr := os.ReadFile(tempFmp4Path)
		if readErr != nil {
			return fmt.Errorf("去分片失败(%v)且回退读取失败: %w", err, readErr)
		}
		tagged, _, _ := media.InjectMP4Tags(rawFmp4, finalMeta, opts.CoverBytes, 0)
		if writeErr := os.WriteFile(opts.OutputPath, tagged, 0644); writeErr != nil {
			return fmt.Errorf("去分片失败(%v)且回退写入失败: %w", err, writeErr)
		}
	}

	if opts.Progress != nil {
		select {
		case opts.Progress <- media.ProgressUpdate{Percentage: 100, SpeedBPS: 0, Stage: "decrypt"}:
		default:
		}
	}
	return nil
}
package wrapper

import (
	"bytes"
	"context"
	"encoding/base64"
	"encoding/hex"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"net"
	"net/http"
	"net/url"
	"os"
	"regexp"
	"strings"
	"sync"
	"time"
)

const (
	wrapperM3U8Path        = "/m3u8"
	wrapperKeyPath         = "/key"
	wrapperTokenPath       = "/token"
	wrapperWebPlaybackPath = "/webplayback"
	wrapperLicensePath     = "/license"
	wrapperLyricsPath      = "/lyrics"
	prefetchKeyHex         = "32b8ade1769e26b1ffb8986352793fc6"
	prefetchIVHex          = "01fd9a7b55fb7021ec2a7421e38a21f7"
)

var (
	m3u8URLRe = regexp.MustCompile(`(https?://[^\s"'<>]+\.m3u8[^\s"'<>]*)`)
	skdPIDRe  = regexp.MustCompile(`/[pP](\d+)/`)
)

type KeyResult struct {
	Mode         string
	KeyHex       string
	IVHex        string
	KeyBytes     []byte
	IVBytes      []byte
	LiteTemplate []byte
	SkdURI       string
	IsPrefetch   bool
	Crypt        *int
	Skip         *int
}

type TokenResult struct {
	MusicToken string
	DeviceID   string
	Storefront string
	Raw        map[string]any
}

type keyInflight struct {
	done chan struct{}
	res  *KeyResult
	err  error
}

type m3u8Inflight struct {
	done chan struct{}
	url  string
	err  error
}

type Client struct {
	httpClient      *http.Client
	rinha           *RinhaPool
	defaultDeviceID string

	deviceIDCache sync.Map
	keyMu         sync.RWMutex
	keyCache      map[string]*KeyResult
	inflightMu    sync.Mutex
	inflight      map[string]*keyInflight
	m3u8Mu        sync.RWMutex
	m3u8Cache     map[string]string
	m3u8FlightMu  sync.Mutex
	m3u8Inflight  map[string]*m3u8Inflight
}

func NewClient(defaultDeviceID, pythonBin, rinhaScriptPath string) *Client {
	if strings.TrimSpace(defaultDeviceID) == "" {
		defaultDeviceID = strings.TrimSpace(os.Getenv("WRAPPER_DEVICE_ID"))
	}
	tr := &http.Transport{
		Proxy: func(req *http.Request) (*url.URL, error) {
			h := req.URL.Hostname()
			if h == "localhost" || h == "127.0.0.1" || h == "::1" {
				return nil, nil
			}
			if ip := net.ParseIP(h); ip != nil && (ip.IsLoopback() || ip.IsPrivate()) {
				return nil, nil
			}
			return http.ProxyFromEnvironment(req)
		},
		DialContext: (&net.Dialer{
			Timeout:   5 * time.Second,
			KeepAlive: 30 * time.Second,
		}).DialContext,
		MaxIdleConns:        64,
		MaxIdleConnsPerHost: 32,
		IdleConnTimeout:     90 * time.Second,
	}
	return &Client{
		httpClient: &http.Client{
			Transport: tr,
			Timeout:   60 * time.Second,
		},
		rinha:           NewRinhaPool(pythonBin, rinhaScriptPath),
		defaultDeviceID: strings.TrimSpace(defaultDeviceID),
		keyCache:        make(map[string]*KeyResult),
		inflight:        make(map[string]*keyInflight),
		m3u8Cache:       make(map[string]string),
		m3u8Inflight:    make(map[string]*m3u8Inflight),
	}
}

func (c *Client) Warmup(ctx context.Context) {
	if c.rinha != nil {
		c.rinha.Warmup(ctx)
	}
}

func (c *Client) Close() {
	if c.rinha != nil {
		c.rinha.Close()
	}
}

func NormalizeBaseURL(addr string) string {
	trimmed := strings.TrimRight(strings.TrimSpace(addr), "/")
	if trimmed == "" {
		return ""
	}
	lower := strings.ToLower(trimmed)
	if strings.HasPrefix(lower, "http://") || strings.HasPrefix(lower, "https://") {
		return trimmed
	}
	if strings.HasPrefix(trimmed, "0.0.0.0:") {
		return "http://" + strings.Replace(trimmed, "0.0.0.0:", "127.0.0.1:", 1)
	}
	if strings.Contains(trimmed, ":") {
		return "http://" + trimmed
	}
	return "http://127.0.0.1:" + trimmed
}

func prepareWrapperRequest(ctx context.Context, rawURL string) (*http.Request, error) {
	u, err := url.Parse(rawURL)
	if err != nil {
		return nil, err
	}
	var bearerKey string
	if u.User != nil {
		bearerKey = u.User.Username()
		if pwd, ok := u.User.Password(); ok && bearerKey == "" {
			bearerKey = pwd
		}
		u.User = nil
	}
	req, err := http.NewRequestWithContext(ctx, http.MethodGet, u.String(), nil)
	if err != nil {
		return nil, err
	}
	if bearerKey != "" {
		req.Header.Set("Authorization", "Bearer "+bearerKey)
	}
	return req, nil
}

func prepareWrapperPostRequest(ctx context.Context, rawURL string, body []byte) (*http.Request, error) {
	u, err := url.Parse(rawURL)
	if err != nil {
		return nil, err
	}
	var bearerKey string
	if u.User != nil {
		bearerKey = u.User.Username()
		if pwd, ok := u.User.Password(); ok && bearerKey == "" {
			bearerKey = pwd
		}
		u.User = nil
	}
	req, err := http.NewRequestWithContext(ctx, http.MethodPost, u.String(), bytes.NewReader(body))
	if err != nil {
		return nil, err
	}
	req.Header.Set("Content-Type", "application/json")
	if bearerKey != "" {
		req.Header.Set("Authorization", "Bearer "+bearerKey)
	}
	return req, nil
}

func pickMapStr(m map[string]any, keys ...string) string {
	if m == nil {
		return ""
	}
	for _, k := range keys {
		if raw, ok := m[k]; ok {
			if s, ok := raw.(string); ok {
				s = strings.TrimSpace(s)
				if s != "" {
					return s
				}
			}
		}
	}
	return ""
}

func pickDeviceID(m map[string]any) string {
	if m == nil {
		return ""
	}
	for _, k := range []string{"device_id", "deviceId", "deviceID", "guid", "did", "deviceGuid", "device_guid"} {
		raw, ok := m[k]
		if !ok || raw == nil {
			continue
		}
		switch v := raw.(type) {
		case string:
			if s := strings.TrimSpace(v); s != "" {
				return s
			}
		case float64:
			return fmt.Sprintf("%.0f", v)
		case int64:
			return fmt.Sprintf("%d", v)
		case uint64:
			return fmt.Sprintf("%d", v)
		}
	}
	return ""
}

func pickIntPtr(m map[string]any, key string) *int {
	if m == nil {
		return nil
	}
	raw, ok := m[key]
	if !ok || raw == nil {
		return nil
	}
	switch v := raw.(type) {
	case float64:
		n := int(v)
		return &n
	case int:
		n := v
		return &n
	case int64:
		n := int(v)
		return &n
	}
	return nil
}

func pickBool(m map[string]any, key string) bool {
	if m == nil {
		return false
	}
	if b, ok := m[key].(bool); ok {
		return b
	}
	return false
}

func unwrapDataMap(outer map[string]any) map[string]any {
	if outer == nil {
		return nil
	}
	if inner, ok := outer["data"].(map[string]any); ok {
		return inner
	}
	return outer
}

func checkResponseCode(outer map[string]any) (int, bool) {
	if outer == nil {
		return 0, true
	}
	raw, exists := outer["code"]
	if !exists {
		return 0, true
	}
	if f, ok := raw.(float64); ok {
		return int(f), int(f) == 0
	}
	return 0, true
}

func decode16BytesHex(raw string) (string, []byte, bool) {
	s := strings.TrimSpace(raw)
	if s == "" {
		return "", nil, false
	}
	clean := strings.TrimPrefix(strings.TrimPrefix(s, "0x"), "0X")
	if len(clean) == 32 {
		if b, err := hex.DecodeString(clean); err == nil && len(b) == 16 {
			return strings.ToLower(clean), b, true
		}
	}
	for _, enc := range []*base64.Encoding{base64.StdEncoding, base64.RawStdEncoding, base64.URLEncoding, base64.RawURLEncoding} {
		if b, err := enc.DecodeString(s); err == nil && len(b) == 16 {
			return hex.EncodeToString(b), b, true
		}
	}
	return "", nil, false
}

func (c *Client) FetchTokens(ctx context.Context, addr string) (*TokenResult, error) {
	base := NormalizeBaseURL(addr)
	if base == "" {
		return nil, errors.New("wrapper 地址为空")
	}
	reqCtx, cancel := context.WithTimeout(ctx, 15*time.Second)
	defer cancel()

	req, err := prepareWrapperRequest(reqCtx, base+wrapperTokenPath)
	if err != nil {
		return nil, err
	}
	resp, err := c.httpClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	hdrDid := strings.TrimSpace(resp.Header.Get("X-Device-Id"))
	if hdrDid == "" {
		hdrDid = strings.TrimSpace(resp.Header.Get("Device-Id"))
	}

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}
	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
		if hdrDid != "" {
			c.deviceIDCache.Store(base, hdrDid)
		}
		return nil, fmt.Errorf("wrapper /token HTTP %d: %s", resp.StatusCode, strings.TrimSpace(string(body)))
	}
	var outer map[string]any
	if err := json.Unmarshal(body, &outer); err != nil {
		return nil, err
	}
	if code, ok := checkResponseCode(outer); !ok {
		return nil, fmt.Errorf("wrapper /token returned code %d", code)
	}
	root := unwrapDataMap(outer)
	did := pickDeviceID(root)
	if did == "" {
		did = pickDeviceID(outer)
	}
	if did == "" {
		did = hdrDid
	}
	if did != "" {
		c.deviceIDCache.Store(base, did)
	}
	return &TokenResult{
		MusicToken: pickMapStr(root, "music_token", "media_user_token", "mediaUserToken", "mut"),
		DeviceID:   did,
		Storefront: pickMapStr(root, "storefront", "sf", "region"),
		Raw:        root,
	}, nil
}

func (c *Client) resolveDeviceID(ctx context.Context, base string, root, outer map[string]any) string {
	if did := pickDeviceID(root); did != "" {
		c.deviceIDCache.Store(base, did)
		return did
	}
	if did := pickDeviceID(outer); did != "" {
		c.deviceIDCache.Store(base, did)
		return did
	}
	if c.defaultDeviceID != "" {
		return c.defaultDeviceID
	}
	if v, ok := c.deviceIDCache.Load(base); ok {
		if s, ok := v.(string); ok && s != "" {
			return s
		}
	}
	if tok, err := c.FetchTokens(ctx, base); err == nil && tok != nil && tok.DeviceID != "" {
		return tok.DeviceID
	}
	if v, ok := c.deviceIDCache.Load(base); ok {
		if s, ok := v.(string); ok && s != "" {
			return s
		}
	}
	return ""
}

func (c *Client) CheckM3U8(ctx context.Context, addrs []string, adamID string) (string, error) {
	adamStr := strings.TrimSpace(adamID)
	if adamStr == "" {
		return "", errors.New("adamId 为空")
	}

	c.m3u8Mu.RLock()
	if cached, ok := c.m3u8Cache[adamStr]; ok {
		c.m3u8Mu.RUnlock()
		return cached, nil
	}
	c.m3u8Mu.RUnlock()

	c.m3u8FlightMu.Lock()
	if call, ok := c.m3u8Inflight[adamStr]; ok {
		c.m3u8FlightMu.Unlock()
		select {
		case <-call.done:
			return call.url, call.err
		case <-ctx.Done():
			return "", ctx.Err()
		}
	}
	call := &m3u8Inflight{done: make(chan struct{})}
	c.m3u8Inflight[adamStr] = call
	c.m3u8FlightMu.Unlock()

	defer func() {
		c.m3u8FlightMu.Lock()
		delete(c.m3u8Inflight, adamStr)
		c.m3u8FlightMu.Unlock()
		close(call.done)
	}()

	resURL, err := c.fetchM3U8FromAddrs(ctx, addrs, adamStr)
	if err == nil && resURL != "" {
		c.m3u8Mu.Lock()
		if len(c.m3u8Cache) > 2000 {
			c.m3u8Cache = make(map[string]string)
		}
		c.m3u8Cache[adamStr] = resURL
		c.m3u8Mu.Unlock()
	}
	call.url = resURL
	call.err = err
	return resURL, err
}

func (c *Client) fetchM3U8FromAddrs(ctx context.Context, addrs []string, adamStr string) (string, error) {
	var lastErr error
	for _, addr := range addrs {
		base := NormalizeBaseURL(addr)
		if base == "" {
			continue
		}
		u := fmt.Sprintf("%s%s?adamId=%s", base, wrapperM3U8Path, url.QueryEscape(adamStr))
		reqCtx, cancel := context.WithTimeout(ctx, 30*time.Second)
		req, err := prepareWrapperRequest(reqCtx, u)
		if err != nil {
			cancel()
			lastErr = err
			continue
		}
		resp, err := c.httpClient.Do(req)
		if err != nil {
			cancel()
			lastErr = err
			continue
		}
		body, readErr := io.ReadAll(resp.Body)
		resp.Body.Close()
		cancel()
		if readErr != nil {
			lastErr = readErr
			continue
		}
		if resp.StatusCode < 200 || resp.StatusCode >= 300 {
			lastErr = fmt.Errorf("HTTP %d", resp.StatusCode)
			continue
		}
		trimmed := strings.TrimSpace(string(body))
		if trimmed == "" || strings.EqualFold(trimmed, "none") {
			continue
		}
		var outer map[string]any
		if json.Unmarshal([]byte(trimmed), &outer) == nil {
			if _, ok := checkResponseCode(outer); !ok {
				continue
			}
			root := unwrapDataMap(outer)
			if m := pickMapStr(root, "m3u8", "url", "hlsUrl", "streamUrl"); strings.Contains(m, ".m3u8") {
				return m, nil
			}
		}
		if m := m3u8URLRe.FindStringSubmatch(trimmed); len(m) >= 2 {
			return m[1], nil
		}
		if strings.Contains(trimmed, ".m3u8") {
			return trimmed, nil
		}
	}
	if lastErr != nil {
		return "", lastErr
	}
	return "", errors.New("未获取到有效 M3U8 地址")
}

func (c *Client) getCachedKey(cacheKey string) (*KeyResult, bool) {
	c.keyMu.RLock()
	v, ok := c.keyCache[cacheKey]
	c.keyMu.RUnlock()
	return v, ok
}

func (c *Client) putCachedKey(cacheKey string, res *KeyResult) {
	c.keyMu.Lock()
	if len(c.keyCache) > 2000 {
		c.keyCache = make(map[string]*KeyResult)
	}
	c.keyCache[cacheKey] = res
	c.keyMu.Unlock()
}

func rinhaResultToKeyResult(r *RinhaKeyResult) (*KeyResult, error) {
	keyHex, keyBytes, ok := decode16BytesHex(r.Key)
	if !ok {
		return nil, fmt.Errorf("rinha 返回的 key 格式异常: %q", r.Key)
	}
	ivHex, ivBytes, _ := decode16BytesHex(r.IV)
	return &KeyResult{
		Mode:       r.Mode,
		KeyHex:     keyHex,
		IVHex:      ivHex,
		KeyBytes:   keyBytes,
		IVBytes:    ivBytes,
		SkdURI:     r.SkdURI,
		IsPrefetch: r.IsPrefetch,
	}, nil
}

func (c *Client) FetchKey(ctx context.Context, addrs []string, adamID, skdURI string) (*KeyResult, error) {
	adamID = strings.TrimSpace(adamID)
	skdURI = strings.TrimSpace(skdURI)

	if strings.EqualFold(skdURI, FixedKeyURI) {
		keyBytes, _ := hex.DecodeString(prefetchKeyHex)
		ivBytes, _ := hex.DecodeString(prefetchIVHex)
		return &KeyResult{
			Mode:       "cbcs",
			KeyHex:     prefetchKeyHex,
			IVHex:      prefetchIVHex,
			KeyBytes:   keyBytes,
			IVBytes:    ivBytes,
			SkdURI:     skdURI,
			IsPrefetch: true,
		}, nil
	}

	cacheKey := skdURI
	if cacheKey == "" {
		cacheKey = adamID
	}
	if len(addrs) > 0 && strings.Contains(addrs[0], "@") {
		cacheKey = "compat|" + adamID + "|" + skdURI
	}

	if cached, ok := c.getCachedKey(cacheKey); ok {
		return cached, nil
	}

	c.inflightMu.Lock()
	if call, ok := c.inflight[cacheKey]; ok {
		c.inflightMu.Unlock()
		select {
		case <-call.done:
			return call.res, call.err
		case <-ctx.Done():
			return nil, ctx.Err()
		}
	}
	call := &keyInflight{done: make(chan struct{})}
	c.inflight[cacheKey] = call
	c.inflightMu.Unlock()

	defer func() {
		c.inflightMu.Lock()
		delete(c.inflight, cacheKey)
		c.inflightMu.Unlock()
		close(call.done)
	}()

	res, err := c.fetchKeyFromAddrs(ctx, addrs, adamID, skdURI)
	if err == nil {
		c.putCachedKey(cacheKey, res)
		call.res = res
		return res, nil
	}

	if m := skdPIDRe.FindStringSubmatch(skdURI); len(m) >= 2 {
		altID := m[1]
		if altID != adamID && altID != "000000000" {
			if altRes, altErr := c.fetchKeyFromAddrs(ctx, addrs, altID, skdURI); altErr == nil {
				c.putCachedKey(cacheKey, altRes)
				call.res = altRes
				return altRes, nil
			}
		}
	}
	call.err = err
	return nil, err
}

func (c *Client) fetchKeyFromAddrs(ctx context.Context, addrs []string, adamID, skdURI string) (*KeyResult, error) {
	qs := fmt.Sprintf("adamId=%s&uri=%s", url.QueryEscape(adamID), url.QueryEscape(skdURI))
	var lastErr error = errors.New("无可用 Wrapper 地址")

	for round := 0; round < 3; round++ {
		if round > 0 {
			backoff := time.Duration(300*round) * time.Millisecond
			select {
			case <-time.After(backoff):
			case <-ctx.Done():
				return nil, ctx.Err()
			}
		}
		for _, addr := range addrs {
			base := NormalizeBaseURL(addr)
			if base == "" {
				continue
			}
			u := fmt.Sprintf("%s%s?%s", base, wrapperKeyPath, qs)
			reqCtx, cancel := context.WithTimeout(ctx, 60*time.Second)
			req, err := prepareWrapperRequest(reqCtx, u)
			if err != nil {
				cancel()
				lastErr = err
				continue
			}
			resp, err := c.httpClient.Do(req)
			if err != nil {
				cancel()
				lastErr = err
				continue
			}
			body, readErr := io.ReadAll(resp.Body)
			resp.Body.Close()
			cancel()
			if readErr != nil {
				lastErr = readErr
				continue
			}
			if resp.StatusCode != http.StatusOK {
				lastErr = fmt.Errorf("wrapper /key HTTP %d: %s", resp.StatusCode, strings.TrimSpace(string(body)))
				continue
			}

			var outer map[string]any
			if err := json.Unmarshal(body, &outer); err != nil {
				lastErr = fmt.Errorf("wrapper 返回非 JSON: %s", strings.TrimSpace(string(body)))
				continue
			}
			if code, ok := checkResponseCode(outer); !ok {
				msg := pickMapStr(outer, "msg", "error", "message")
				if msg == "" {
					msg = strings.TrimSpace(string(body))
				}
				lastErr = fmt.Errorf("wrapper 返回错误 code=%d: %s", code, msg)
				continue
			}

			root := unwrapDataMap(outer)

			rawKey := pickMapStr(root, "aesKey", "aes_key", "key", "contentKey", "content_key", "data")
			if rawKey == "" {
				if directStr, ok := outer["data"].(string); ok {
					rawKey = strings.TrimSpace(directStr)
				}
			}
			if rawKey != "" {
				if keyHex, keyBytes, ok := decode16BytesHex(rawKey); ok {
					rawIV := pickMapStr(root, "aesIv", "aes_iv", "iv")
					ivHex, ivBytes, _ := decode16BytesHex(rawIV)
					outURI := pickMapStr(root, "skd_uri", "uri")
					if outURI == "" {
						outURI = skdURI
					}
					return &KeyResult{
						Mode:       "cbcs",
						KeyHex:     keyHex,
						IVHex:      ivHex,
						KeyBytes:   keyBytes,
						IVBytes:    ivBytes,
						SkdURI:     outURI,
						IsPrefetch: pickBool(root, "is_prefetch"),
						Crypt:      pickIntPtr(root, "crypt"),
						Skip:       pickIntPtr(root, "skip"),
					}, nil
				}
			}

			ctxStr := pickMapStr(root, "ctx")
			stateStr := pickMapStr(root, "state")
			if ctxStr != "" && stateStr != "" {
				outURI := pickMapStr(root, "keyUri", "skd_uri", "uri")
				if outURI == "" {
					outURI = skdURI
				}
				liteObj := map[string]any{
					"mode":        "lite",
					"ctx":         ctxStr,
					"state":       stateStr,
					"skd_uri":     outURI,
					"is_prefetch": false,
				}
				for _, reg := range []string{"rcx", "rax", "rdx", "r9", "rbp"} {
					if val, ok := root[reg]; ok && val != nil {
						liteObj[reg] = val
					}
				}
				tmplJSON, err := json.Marshal(liteObj)
				if err != nil {
					lastErr = fmt.Errorf("序列化 Lite 模板失败: %w", err)
					continue
				}
				return &KeyResult{
					Mode:         "lite",
					LiteTemplate: tmplJSON,
					SkdURI:       outURI,
					IsPrefetch:   false,
				}, nil
			}

			if ck := pickMapStr(root, "contentKey", "content_key", "ckc", "license"); ck != "" {
				did := strings.TrimSpace(resp.Header.Get("X-Device-Id"))
				if did == "" {
					did = strings.TrimSpace(resp.Header.Get("Device-Id"))
				}
				if did == "" {
					did = c.resolveDeviceID(ctx, base, root, outer)
				}
				if did == "" {
					var fields []string
					for k := range root {
						fields = append(fields, k)
					}
					lastErr = fmt.Errorf("wrapper 未返回 device_id 且 contentKey 非 16 字节明文 (len=%d, fields=%v)", len(ck), fields)
					continue
				}
				rRes, err := c.rinha.DeriveKey(ctx, ck, did, skdURI)
				if err != nil {
					lastErr = fmt.Errorf("rinha 派生密钥失败: %w", err)
					continue
				}
				kr, err := rinhaResultToKeyResult(rRes)
				if err != nil {
					lastErr = err
					continue
				}
				return kr, nil
			}

			lastErr = fmt.Errorf("wrapper 响应缺少 aesKey / contentKey 字段: %s", strings.TrimSpace(string(body)))
		}
	}
	return nil, lastErr
}

func (c *Client) FetchWebPlayback(ctx context.Context, addrs []string, adamID string) ([]byte, error) {
	adamStr := strings.TrimSpace(adamID)
	if adamStr == "" {
		return nil, errors.New("adamId 为空")
	}
	var lastErr error = errors.New("无可用 Wrapper 地址")
	for _, addr := range addrs {
		base := NormalizeBaseURL(addr)
		if base == "" {
			continue
		}
		u := fmt.Sprintf("%s%s?adamId=%s", base, wrapperWebPlaybackPath, url.QueryEscape(adamStr))
		reqCtx, cancel := context.WithTimeout(ctx, 30*time.Second)
		req, err := prepareWrapperRequest(reqCtx, u)
		if err != nil {
			cancel()
			lastErr = err
			continue
		}
		resp, err := c.httpClient.Do(req)
		if err != nil {
			cancel()
			lastErr = err
			continue
		}
		body, readErr := io.ReadAll(resp.Body)
		resp.Body.Close()
		cancel()
		if readErr != nil {
			lastErr = readErr
			continue
		}
		if resp.StatusCode < 200 || resp.StatusCode >= 300 {
			lastErr = fmt.Errorf("wrapper /webplayback HTTP %d: %s", resp.StatusCode, strings.TrimSpace(string(body)))
			continue
		}
		var outer map[string]any
		if err := json.Unmarshal(body, &outer); err != nil {
			lastErr = err
			continue
		}
		if code, ok := checkResponseCode(outer); !ok {
			msg := pickMapStr(outer, "msg", "error", "message")
			if msg == "" {
				msg = strings.TrimSpace(string(body))
			}
			lastErr = fmt.Errorf("wrapper /webplayback 返回错误 code=%d: %s", code, msg)
			continue
		}
		if rawData, exists := outer["data"]; exists && rawData != nil {
			if s, ok := rawData.(string); ok {
				s = strings.TrimSpace(s)
				if s != "" {
					return []byte(s), nil
				}
			}
			if b, mErr := json.Marshal(rawData); mErr == nil {
				return b, nil
			}
		}
		return body, nil
	}
	return nil, lastErr
}

func (c *Client) FetchLicense(ctx context.Context, addrs []string, adamID, challengeB64, uri, drmType string) (string, error) {
	payload := map[string]any{
		"adamId":    strings.TrimSpace(adamID),
		"challenge": challengeB64,
		"uri":       uri,
	}
	if drmType != "" {
		payload["drm-type"] = drmType
	}
	bodyBytes, err := json.Marshal(payload)
	if err != nil {
		return "", err
	}
	var lastErr error = errors.New("无可用 Wrapper 地址")
	for _, addr := range addrs {
		base := NormalizeBaseURL(addr)
		if base == "" {
			continue
		}
		reqCtx, cancel := context.WithTimeout(ctx, 30*time.Second)
		req, err := prepareWrapperPostRequest(reqCtx, base+wrapperLicensePath, bodyBytes)
		if err != nil {
			cancel()
			lastErr = err
			continue
		}
		resp, err := c.httpClient.Do(req)
		if err != nil {
			cancel()
			lastErr = err
			continue
		}
		body, readErr := io.ReadAll(resp.Body)
		resp.Body.Close()
		cancel()
		if readErr != nil {
			lastErr = readErr
			continue
		}
		if resp.StatusCode < 200 || resp.StatusCode >= 300 {
			lastErr = fmt.Errorf("wrapper /license HTTP %d: %s", resp.StatusCode, strings.TrimSpace(string(body)))
			continue
		}
		var outer map[string]any
		if err := json.Unmarshal(body, &outer); err != nil {
			lastErr = fmt.Errorf("wrapper /license 返回非 JSON: %s", strings.TrimSpace(string(body)))
			continue
		}
		if code, ok := checkResponseCode(outer); !ok {
			msg := pickMapStr(outer, "msg", "error", "message")
			if msg == "" {
				msg = strings.TrimSpace(string(body))
			}
			lastErr = fmt.Errorf("wrapper /license 返回错误 code=%d: %s", code, msg)
			continue
		}
		if s, ok := outer["data"].(string); ok && strings.TrimSpace(s) != "" {
			return strings.TrimSpace(s), nil
		}
		root := unwrapDataMap(outer)
		if lic := pickMapStr(root, "license", "ckc", "data"); lic != "" {
			return lic, nil
		}
		if lic := pickMapStr(outer, "license"); lic != "" {
			return lic, nil
		}
		lastErr = fmt.Errorf("wrapper /license 响应缺少 license: %s", strings.TrimSpace(string(body)))
	}
	return "", lastErr
}

type LyricsQuery struct {
	Language string
	Syllable string
	Script   string
}

func (c *Client) FetchLyrics(ctx context.Context, addrs []string, adamID string, opts ...LyricsQuery) (string, error) {
	adamStr := strings.TrimSpace(adamID)
	if adamStr == "" {
		return "", errors.New("adamId 为空")
	}
	var q LyricsQuery
	if len(opts) > 0 {
		q = opts[0]
	}
	vals := url.Values{}
	vals.Set("adamId", adamStr)
	if strings.TrimSpace(q.Language) != "" {
		vals.Set("language", strings.TrimSpace(q.Language))
	}
	if strings.TrimSpace(q.Syllable) != "" {
		vals.Set("syllable", strings.TrimSpace(q.Syllable))
	}
	if strings.TrimSpace(q.Script) != "" {
		vals.Set("script", strings.TrimSpace(q.Script))
	}

	var lastErr error = errors.New("无可用 Wrapper 地址")
	for _, addr := range addrs {
		base := NormalizeBaseURL(addr)
		if base == "" {
			continue
		}
		u := fmt.Sprintf("%s%s?%s", base, wrapperLyricsPath, vals.Encode())
		reqCtx, cancel := context.WithTimeout(ctx, 20*time.Second)
		req, err := prepareWrapperRequest(reqCtx, u)
		if err != nil {
			cancel()
			lastErr = err
			continue
		}
		resp, err := c.httpClient.Do(req)
		if err != nil {
			cancel()
			lastErr = err
			continue
		}
		body, readErr := io.ReadAll(resp.Body)
		resp.Body.Close()
		cancel()
		if readErr != nil {
			lastErr = readErr
			continue
		}
		if resp.StatusCode < 200 || resp.StatusCode >= 300 {
			lastErr = fmt.Errorf("wrapper /lyrics HTTP %d: %s", resp.StatusCode, strings.TrimSpace(string(body)))
			continue
		}
		trimmed := strings.TrimSpace(string(body))
		if trimmed == "" {
			continue
		}
		if strings.HasPrefix(trimmed, "<") {
			return trimmed, nil
		}
		var outer map[string]any
		if err := json.Unmarshal(body, &outer); err != nil {
			return trimmed, nil
		}
		if code, ok := checkResponseCode(outer); !ok {
			msg := pickMapStr(outer, "msg", "error", "message")
			if msg == "" {
				msg = trimmed
			}
			lastErr = fmt.Errorf("wrapper /lyrics 返回错误 code=%d: %s", code, msg)
			continue
		}
		if s, ok := outer["data"].(string); ok && strings.TrimSpace(s) != "" {
			return s, nil
		}
		if arr, ok := outer["data"].([]any); ok && len(arr) > 0 {
			if first, ok := arr[0].(map[string]any); ok {
				if attrs, ok := first["attributes"].(map[string]any); ok {
					if s := pickMapStr(attrs, "ttml", "lrc", "lyrics"); s != "" {
						return s, nil
					}
					if loc, ok := attrs["ttmlLocalizations"].(string); ok && strings.TrimSpace(loc) != "" {
						return loc, nil
					}
				}
			}
		}
		root := unwrapDataMap(outer)
		if s := pickMapStr(root, "ttml", "syllableLyrics", "syllable_lyrics", "lyrics", "lrc", "data"); s != "" {
			return s, nil
		}
		if s := pickMapStr(outer, "ttml", "lyrics", "lrc"); s != "" {
			return s, nil
		}
		lastErr = fmt.Errorf("wrapper /lyrics 未包含歌词内容: %s", trimmed)
	}
	return "", lastErr
}
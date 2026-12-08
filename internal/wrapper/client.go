package wrapper

import (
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
	wrapperM3U8Path  = "/m3u8"
	wrapperKeyPath   = "/key"
	wrapperTokenPath = "/token"
)

var (
	m3u8URLRe = regexp.MustCompile(`(https?://[^\s"'<>]+\.m3u8[^\s"'<>]*)`)
	skdPIDRe  = regexp.MustCompile(`/[pP](\d+)/`)
)

type KeyResult struct {
	Mode       string
	KeyHex     string
	IVHex      string
	KeyBytes   []byte
	IVBytes    []byte
	SkdURI     string
	IsPrefetch bool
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

type Client struct {
	httpClient      *http.Client
	rinha           *RinhaPool
	defaultDeviceID string

	deviceIDCache sync.Map
	keyMu         sync.RWMutex
	keyCache      map[string]*KeyResult
	inflightMu    sync.Mutex
	inflight      map[string]*keyInflight
}

func NewClient(defaultDeviceID, pythonBin, rinhaScriptPath string) *Client {
	if strings.TrimSpace(defaultDeviceID) == "" {
		defaultDeviceID = strings.TrimSpace(os.Getenv("WRAPPER_DEVICE_ID"))
	}
	tr := &http.Transport{
		Proxy: nil,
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
	for _, enc := range []*base64.Encoding{base64.StdEncoding, base64.RawStdEncoding} {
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

	req, err := http.NewRequestWithContext(reqCtx, http.MethodGet, base+wrapperTokenPath, nil)
	if err != nil {
		return nil, err
	}
	resp, err := c.httpClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}
	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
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
	did := pickMapStr(root, "device_id", "deviceId", "deviceID", "guid")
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
	if did := pickMapStr(root, "device_id", "deviceId", "deviceID", "guid"); did != "" {
		c.deviceIDCache.Store(base, did)
		return did
	}
	if did := pickMapStr(outer, "device_id", "deviceId", "deviceID", "guid"); did != "" {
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
	return ""
}

func (c *Client) CheckM3U8(ctx context.Context, addrs []string, adamID string) (string, error) {
	adamStr := strings.TrimSpace(adamID)
	if adamStr == "" {
		return "", errors.New("adamId 为空")
	}
	var lastErr error
	for _, addr := range addrs {
		base := NormalizeBaseURL(addr)
		if base == "" {
			continue
		}
		u := fmt.Sprintf("%s%s?adamId=%s", base, wrapperM3U8Path, url.QueryEscape(adamStr))
		reqCtx, cancel := context.WithTimeout(ctx, 30*time.Second)
		req, err := http.NewRequestWithContext(reqCtx, http.MethodGet, u, nil)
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

	cacheKey := adamID + "|" + skdURI
	isFixed := strings.EqualFold(skdURI, FixedKeyURI)
	if isFixed {
		cacheKey = "FIXED|" + FixedKeyURI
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

	if isFixed {
		rRes, err := c.rinha.DeriveKey(ctx, "", "", FixedKeyURI)
		if err != nil {
			call.err = err
			return nil, err
		}
		kr, err := rinhaResultToKeyResult(rRes)
		if err != nil {
			call.err = err
			return nil, err
		}
		c.putCachedKey(cacheKey, kr)
		call.res = kr
		return kr, nil
	}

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
			req, err := http.NewRequestWithContext(reqCtx, http.MethodGet, u, nil)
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

			if rawKey := pickMapStr(root, "aesKey", "aes_key", "key"); rawKey != "" {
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
						IsPrefetch: false,
					}, nil
				}
			}

			if ck := pickMapStr(root, "contentKey", "content_key", "ckc", "license"); ck != "" {
				did := c.resolveDeviceID(ctx, base, root, outer)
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
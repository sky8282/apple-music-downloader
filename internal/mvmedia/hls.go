package mvmedia

import (
	"context"
	"encoding/binary"
	"encoding/hex"
	"errors"
	"fmt"
	"io"
	"math"
	"net/http"
	"net/url"
	"regexp"
	"sort"
	"strconv"
	"strings"
)

var (
	hlsAttrRe      = regexp.MustCompile(`([A-Z0-9-]+)=(?:"([^"]*)"|([^,]*))(?:,|$)`)
	hlsByteRangeRe = regexp.MustCompile(`^(\d+)(?:@(\d+))?$`)
	skdKidHexRe    = regexp.MustCompile(`(?i)skd://(?:.*/)?([A-Fa-f0-9]{32})`)
	audioCodecRe   = regexp.MustCompile(`^(mp4a|ac-3|ec-3|ac-4)`)
	streamingPathRe = regexp.MustCompile(`/(?:fpsRequest|v1/(?:hls|radio)/(?:anonymous/)?streaming-key-delivery)$`)
)

func ParseHLSAttributes(value string) map[string]string {
	res := make(map[string]string)
	for _, m := range hlsAttrRe.FindAllStringSubmatch(value, -1) {
		if m[2] != "" {
			res[m[1]] = m[2]
		} else {
			res[m[1]] = m[3]
		}
	}
	return res
}

func resolveHTTPSURL(rawURI, baseURL string) (string, error) {
	base, err := url.Parse(baseURL)
	if err != nil {
		return "", err
	}
	ref, err := url.Parse(rawURI)
	if err != nil {
		return "", err
	}
	u := base.ResolveReference(ref)
	if u.Scheme != "https" {
		return "", fmt.Errorf("expected an HTTPS media URL, got %q", u.String())
	}
	return u.String(), nil
}

type MasterTrack struct {
	URL        string
	Bandwidth  int64
	Resolution string
	Width      int
	Height     int
	Codecs     string
	AudioGroup string
	GroupID    string
	Name       string
	Default    bool
	Codec      string
	RawAttrs   map[string]string
}

type MasterPlaylist struct {
	Videos   []MasterTrack
	Audios   []MasterTrack
	Captions []map[string]string
}

func parseResolution(res string) (int, int) {
	parts := strings.Split(strings.ToLower(res), "x")
	if len(parts) != 2 {
		return 0, 0
	}
	w, _ := strconv.Atoi(parts[0])
	h, _ := strconv.Atoi(parts[1])
	return w, h
}

func ParseMaster(text, masterURL string) (*MasterPlaylist, error) {
	if !strings.HasPrefix(strings.TrimLeft(text, " \t\r\n\uFEFF"), "#EXTM3U") {
		return nil, errors.New("invalid HLS master playlist")
	}
	var videos []MasterTrack
	var audios []MasterTrack
	var captions []map[string]string
	var pending map[string]string

	for _, raw := range strings.Split(text, "\n") {
		line := strings.TrimSpace(raw)
		switch {
		case strings.HasPrefix(line, "#EXT-X-MEDIA:"):
			a := ParseHLSAttributes(line[13:])
			if a["TYPE"] == "AUDIO" && a["URI"] != "" {
				abs, err := resolveHTTPSURL(a["URI"], masterURL)
				if err != nil {
					return nil, err
				}
				bw, _ := strconv.ParseInt(a["BANDWIDTH"], 10, 64)
				audios = append(audios, MasterTrack{
					URL:       abs,
					Bandwidth: bw,
					Codecs:    a["CODECS"],
					GroupID:   a["GROUP-ID"],
					Name:      a["NAME"],
					Default:   a["DEFAULT"] == "YES",
					RawAttrs:  a,
				})
			} else if a["TYPE"] == "CLOSED-CAPTIONS" {
				captions = append(captions, a)
			}
		case strings.HasPrefix(line, "#EXT-X-STREAM-INF:"):
			pending = ParseHLSAttributes(line[18:])
		case line != "" && !strings.HasPrefix(line, "#") && pending != nil:
			abs, err := resolveHTTPSURL(line, masterURL)
			if err != nil {
				return nil, err
			}
			bw, _ := strconv.ParseInt(pending["BANDWIDTH"], 10, 64)
			w, h := parseResolution(pending["RESOLUTION"])
			tr := MasterTrack{
				URL:        abs,
				Bandwidth:  bw,
				Resolution: pending["RESOLUTION"],
				Width:      w,
				Height:     h,
				Codecs:     pending["CODECS"],
				AudioGroup: pending["AUDIO"],
				GroupID:    pending["GROUP-ID"],
				Name:       pending["NAME"],
				Default:    pending["DEFAULT"] == "YES",
				RawAttrs:   pending,
			}
			if pending["RESOLUTION"] != "" {
				videos = append(videos, tr)
			} else {
				audios = append(audios, tr)
			}
			pending = nil
		}
	}

	sort.SliceStable(videos, func(i, j int) bool { return videos[i].Bandwidth > videos[j].Bandwidth })
	sort.SliceStable(audios, func(i, j int) bool { return audios[i].Bandwidth > audios[j].Bandwidth })

	for i := range audios {
		codec := ""
		for _, v := range videos {
			if v.AudioGroup == audios[i].GroupID {
				for _, c := range strings.Split(v.Codecs, ",") {
					c = strings.TrimSpace(c)
					if audioCodecRe.MatchString(c) {
						codec = c
						break
					}
				}
				if codec != "" {
					break
				}
			}
		}
		if codec == "" && audios[i].Codecs != "" {
			codec = strings.TrimSpace(strings.Split(audios[i].Codecs, ",")[0])
		}
		audios[i].Codec = codec
	}

	if len(videos) == 0 && len(audios) == 0 {
		return nil, errors.New("no separate video/audio tracks found")
	}
	return &MasterPlaylist{Videos: videos, Audios: audios, Captions: captions}, nil
}

func RecommendedAudio(video MasterTrack, audios []MasterTrack) *MasterTrack {
	for i := range audios {
		if audios[i].GroupID == video.AudioGroup && audios[i].Default {
			return &audios[i]
		}
	}
	for i := range audios {
		if audios[i].GroupID == video.AudioGroup {
			return &audios[i]
		}
	}
	if len(audios) > 0 {
		return &audios[0]
	}
	return nil
}

func SelectBestMVTracks(m *MasterPlaylist, maxHeight int, preferAtmos bool) (video *MasterTrack, audio *MasterTrack) {
	if len(m.Videos) > 0 {
		bestIdx := 0
		if maxHeight > 0 {
			found := false
			for i, v := range m.Videos {
				if v.Height > 0 && v.Height <= maxHeight {
					bestIdx = i
					found = true
					break
				}
			}
			if !found {
				bestIdx = len(m.Videos) - 1
			}
		}
		v := m.Videos[bestIdx]
		video = &v
	}

	if len(m.Audios) > 0 {
		if preferAtmos {
			for i := range m.Audios {
				c := strings.ToLower(m.Audios[i].Codec + " " + m.Audios[i].GroupID)
				if strings.Contains(c, "ec-3") || strings.Contains(c, "atmos") {
					a := m.Audios[i]
					audio = &a
					break
				}
			}
		}
		if audio == nil && video != nil {
			if rec := RecommendedAudio(*video, m.Audios); rec != nil {
				a := *rec
				audio = &a
			}
		}
		if audio == nil {
			a := m.Audios[0]
			audio = &a
		}
	}
	return video, audio
}

type ByteRange struct {
	Offset int64
	Length int64
}

type MediaResource struct {
	URL   string
	Range *ByteRange
}

type MediaSegment struct {
	Resource     MediaResource
	Init         MediaResource
	PlayReadyKey string
	WidevineKey  string
	FairPlayKey  string
	Start        float64
	Duration     float64
}

type MediaPlaylist struct {
	Init         MediaResource
	Segments     []MediaSegment
	Duration     float64
	PlayReadyURI string
	WidevineURI  string
	FairPlayURI  string
}

func ParseMedia(text, mediaURL string) (*MediaPlaylist, error) {
	if !strings.HasPrefix(strings.TrimLeft(text, " \t\r\n\uFEFF"), "#EXTM3U") {
		return nil, errors.New("invalid HLS media playlist")
	}

	var (
		segments       []MediaSegment
		curInit        *MediaResource
		curPRKey       string
		curWVKey       string
		curFPKey       string
		firstPR        string
		firstWV        string
		firstFP        string
		curDur         float64
		hasDur         bool
		curRangeSpec   string
		timeline       float64
		prevURL        string
		prevEnd        int64
		hasPrevRange   bool
	)

	buildResource := func(uri, spec string) (MediaResource, error) {
		abs, err := resolveHTTPSURL(uri, mediaURL)
		if err != nil {
			return MediaResource{}, err
		}
		r := MediaResource{URL: abs}
		if spec != "" {
			m := hlsByteRangeRe.FindStringSubmatch(spec)
			if m == nil {
				return MediaResource{}, errors.New("invalid HLS byte range")
			}
			length, err := strconv.ParseInt(m[1], 10, 64)
			if err != nil || length <= 0 {
				return MediaResource{}, errors.New("invalid HLS byte range length")
			}
			var offset int64
			if m[2] == "" {
				if !hasPrevRange || prevURL != abs {
					return MediaResource{}, errors.New("invalid HLS byte range offset")
				}
				offset = prevEnd
			} else {
				offset, err = strconv.ParseInt(m[2], 10, 64)
				if err != nil || offset < 0 {
					return MediaResource{}, errors.New("invalid HLS byte range offset")
				}
			}
			r.Range = &ByteRange{Offset: offset, Length: length}
			prevURL = abs
			prevEnd = offset + length
			hasPrevRange = true
		} else {
			hasPrevRange = false
		}
		return r, nil
	}

	for _, raw := range strings.Split(text, "\n") {
		line := strings.TrimSpace(raw)
		switch {
		case strings.HasPrefix(line, "#EXT-X-KEY:"):
			a := ParseHLSAttributes(line[11:])
			if a["METHOD"] == "NONE" {
				curPRKey = ""
				curWVKey = ""
				curFPKey = ""
				continue
			}
			kf := strings.ToLower(a["KEYFORMAT"])
			uri := a["URI"]
			switch {
			case kf == "com.microsoft.playready":
				curPRKey = uri
				if firstPR == "" && uri != "" {
					firstPR = uri
				}
			case kf == "urn:uuid:edef8ba9-79d6-4ace-a3c8-27dcd51d21ed":
				curWVKey = uri
				if firstWV == "" && uri != "" {
					firstWV = uri
				}
			case kf == "com.apple.streamingkeydelivery":
				curFPKey = uri
				if firstFP == "" && uri != "" && !strings.Contains(uri, "P000000") {
					firstFP = uri
				}
			default:
				if strings.HasPrefix(strings.ToLower(uri), "data:") {
					if curPRKey == "" {
						curPRKey = uri
					}
					if firstPR == "" {
						firstPR = uri
					}
				} else if strings.HasPrefix(strings.ToLower(uri), "skd://") {
					if curFPKey == "" {
						curFPKey = uri
					}
					if firstFP == "" && !strings.Contains(uri, "P000000") {
						firstFP = uri
					}
				}
			}
		case strings.HasPrefix(line, "#EXT-X-MAP:"):
			a := ParseHLSAttributes(line[11:])
			res, err := buildResource(a["URI"], a["BYTERANGE"])
			if err != nil {
				return nil, err
			}
			curInit = &res
		case strings.HasPrefix(line, "#EXTINF:"):
			val := strings.Split(line[8:], ",")[0]
			d, err := strconv.ParseFloat(strings.TrimSpace(val), 64)
			if err != nil || math.IsNaN(d) || math.IsInf(d, 0) || d <= 0 {
				return nil, errors.New("invalid segment duration")
			}
			curDur = d
			hasDur = true
		case strings.HasPrefix(line, "#EXT-X-BYTERANGE:"):
			curRangeSpec = strings.TrimSpace(line[17:])
		case line == "#EXT-X-DISCONTINUITY":
			return nil, errors.New("discontinuous MV playlists are not supported")
		case line != "" && !strings.HasPrefix(line, "#"):
			if curInit == nil || !hasDur {
				return nil, errors.New("missing init or segment duration")
			}
			res, err := buildResource(line, curRangeSpec)
			if err != nil {
				return nil, err
			}
			segments = append(segments, MediaSegment{
				Resource:     res,
				Init:         *curInit,
				PlayReadyKey: curPRKey,
				WidevineKey:  curWVKey,
				FairPlayKey:  curFPKey,
				Start:        timeline,
				Duration:     curDur,
			})
			timeline += curDur
			hasDur = false
			curRangeSpec = ""
		}
	}

	if len(segments) == 0 {
		return nil, errors.New("no media segments found")
	}
	if !strings.Contains(text, "#EXT-X-ENDLIST") {
		return nil, errors.New("only completed playlists are supported")
	}

	if firstFP == "" {
		for _, s := range segments {
			if s.FairPlayKey != "" {
				firstFP = s.FairPlayKey
				break
			}
		}
	}
	for i := range segments {
		if segments[i].PlayReadyKey == "" && firstPR != "" {
			segments[i].PlayReadyKey = firstPR
		}
		if segments[i].WidevineKey == "" && firstWV != "" {
			segments[i].WidevineKey = firstWV
		}
		if segments[i].FairPlayKey == "" && firstFP != "" {
			segments[i].FairPlayKey = firstFP
		}
	}

	return &MediaPlaylist{
		Init:         segments[0].Init,
		Segments:     segments,
		Duration:     timeline,
		PlayReadyURI: firstPR,
		WidevineURI:  firstWV,
		FairPlayURI:  firstFP,
	}, nil
}

func FetchMediaResource(ctx context.Context, client *http.Client, res MediaResource) ([]byte, error) {
	if client == nil {
		client = http.DefaultClient
	}
	req, err := http.NewRequestWithContext(ctx, http.MethodGet, res.URL, nil)
	if err != nil {
		return nil, err
	}
	if res.Range != nil {
		req.Header.Set("Range", fmt.Sprintf("bytes=%d-%d", res.Range.Offset, res.Range.Offset+res.Range.Length-1))
	}
	resp, err := client.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
		return nil, fmt.Errorf("media HTTP %d", resp.StatusCode)
	}
	if res.Range != nil {
		if resp.StatusCode != http.StatusPartialContent {
			return nil, errors.New("CDN did not honor the byte range")
		}
		data := make([]byte, res.Range.Length)
		n, err := io.ReadFull(resp.Body, data)
		if err != nil {
			return nil, fmt.Errorf("truncated media range: got %d, want %d (%w)", n, res.Range.Length, err)
		}
		return data, nil
	}
	return io.ReadAll(resp.Body)
}

func ExtractKIDHexFromSKD(skdURI string) string {
	m := skdKidHexRe.FindStringSubmatch(skdURI)
	if len(m) >= 2 {
		return strings.ToLower(m[1])
	}
	return ""
}

func CreatePlayReadyObjectURI(kidHex string) (string, error) {
	kidBytes, err := hex.DecodeString(kidHex)
	if err != nil || len(kidBytes) != 16 {
		return "", errors.New("invalid 16-byte KID hex")
	}
	wrm := fmt.Sprintf(
		`<WRMHEADER xmlns="http://schemas.microsoft.com/DRM/2007/03/PlayReadyHeader" version="4.0.0.0"><DATA><KID>%s</KID></DATA></WRMHEADER>`,
		Base64Encode(kidBytes),
	)
	utf16le := make([]byte, len(wrm)*2)
	for i := 0; i < len(wrm); i++ {
		utf16le[i*2] = wrm[i]
		utf16le[i*2+1] = 0
	}
	proSize := 10 + len(utf16le)
	pro := make([]byte, proSize)
	binary.LittleEndian.PutUint32(pro[0:4], uint32(proSize))
	binary.LittleEndian.PutUint16(pro[4:6], 1)
	binary.LittleEndian.PutUint16(pro[6:8], 1)
	binary.LittleEndian.PutUint16(pro[8:10], uint16(len(utf16le)))
	copy(pro[10:], utf16le)
	return "data:text/plain;base64," + Base64Encode(pro), nil
}

func SanitizeRadioBuffer(buf []byte) (extractedKID string, hasWidevine bool) {
	prSysID := [16]byte{0x9a, 0x04, 0xf0, 0x79, 0x98, 0x40, 0x42, 0x86, 0xab, 0x92, 0xe6, 0x5b, 0xe0, 0x88, 0x5f, 0x95}
	for i := 0; i+16 <= len(buf); i++ {
		if buf[i] == prSysID[0] && buf[i+1] == prSysID[1] && buf[i+2] == prSysID[2] && buf[i+3] == prSysID[3] {
			match := true
			for j := 4; j < 16; j++ {
				if buf[i+j] != prSysID[j] {
					match = false
					break
				}
			}
			if match {
				if i >= 8 && string(buf[i-8:i-4]) == "pssh" {
					copy(buf[i-8:i-4], "free")
				} else if i >= 16 && string(buf[i-16:i-12]) == "pssh" {
					copy(buf[i-16:i-12], "free")
				}
				for j := 0; j < 16; j++ {
					buf[i+j] = 0
				}
			}
		}

		if buf[i] == WidevineSystemID[0] && buf[i+1] == WidevineSystemID[1] && buf[i+2] == WidevineSystemID[2] && buf[i+3] == WidevineSystemID[3] {
			match := true
			for j := 4; j < 16; j++ {
				if buf[i+j] != WidevineSystemID[j] {
					match = false
					break
				}
			}
			if match {
				hasWidevine = true
				if extractedKID == "" && i+20 <= len(buf) {
					limit := i + 40
					if limit > len(buf)-18 {
						limit = len(buf) - 18
					}
					for k := i + 16; k < limit; k++ {
						if buf[k] == 0x12 && buf[k+1] == 0x10 {
							extractedKID = hex.EncodeToString(buf[k+2 : k+18])
							break
						}
					}
				}
			}
		}
	}
	return extractedKID, hasWidevine
}

func StationLicenseFormat(keyServerURL string) string {
	u, err := url.Parse(keyServerURL)
	if err != nil {
		return "radio"
	}
	if strings.HasSuffix(u.Path, "/podcast/hls/license/streaming/start") {
		return "podcast"
	}
	if streamingPathRe.MatchString(u.Path) {
		return "streaming"
	}
	return "radio"
}

func BuildStationLicenseBody(format, adamID, challengeB64, uri, drm string, queryParams map[string]any) map[string]any {
	keySystem := "com.widevine.alpha"
	if strings.EqualFold(drm, "playready") || strings.EqualFold(drm, "pr") {
		keySystem = "com.microsoft.playready"
	}
	switch format {
	case "streaming":
		keyObj := map[string]any{
			"lease-action": "start",
			"id":           1,
			"challenge":    challengeB64,
			"uri":          uri,
			"key-system":   keySystem,
		}
		for k, v := range queryParams {
			keyObj[k] = v
		}
		return map[string]any{
			"streaming-request": map[string]any{
				"version":        1,
				"streaming-keys": []any{keyObj},
			},
		}
	case "podcast":
		return map[string]any{
			"version": 1,
			"license-requests": []any{
				map[string]any{
					"id":         1,
					"adam-id":    adamID,
					"challenge":  challengeB64,
					"uri":        uri,
					"key-system": keySystem,
				},
			},
		}
	default:
		return map[string]any{
			"adamId":         adamID,
			"isLibrary":      false,
			"user-initiated": true,
			"challenge":      challengeB64,
			"uri":            uri,
			"key-system":     keySystem,
		}
	}
}

func ExtractStationLicense(format string, data map[string]any) (string, error) {
	var entry map[string]any
	switch format {
	case "streaming":
		if sr, ok := data["streaming-response"].(map[string]any); ok {
			if keys, ok := sr["streaming-keys"].([]any); ok && len(keys) > 0 {
				entry, _ = keys[0].(map[string]any)
			}
		}
	case "podcast":
		if list, ok := data["license-responses"].([]any); ok && len(list) > 0 {
			entry, _ = list[0].(map[string]any)
		}
	default:
		entry = data
	}
	if entry == nil {
		return "", errors.New("未获取到 License 数据")
	}
	if st, exists := entry["status"]; exists {
		if num, ok := st.(float64); ok && int(num) != 0 {
			return "", fmt.Errorf("获取 License 失败 (Status: %d)", int(num))
		}
	}
	lic, _ := entry["license"].(string)
	if lic == "" {
		return "", errors.New("未获取到 License 数据")
	}
	return lic, nil
}
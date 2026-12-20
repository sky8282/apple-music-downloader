package parser

import (
	"context"
	"errors"
	"fmt"
	"io"
	"main/internal/core"
	"main/internal/structs"
	"net/http"
	"net/url"
	"os"
	"regexp"
	"sort"
	"strconv"
	"strings"
	"sync"

	"github.com/grafov/m3u8"
	"github.com/olekukonko/tablewriter"
)

var (
	masterM3U8Mu    sync.RWMutex
	masterM3U8Cache = make(map[string]string)
)

func fetchMasterM3U8(rawURL string) (string, error) {
	masterM3U8Mu.RLock()
	cached, ok := masterM3U8Cache[rawURL]
	masterM3U8Mu.RUnlock()
	if ok {
		return cached, nil
	}
	resp, err := core.NewMediaHTTPClient().Get(rawURL)
	if err != nil {
		return "", err
	}
	defer resp.Body.Close()
	if resp.StatusCode != http.StatusOK {
		return "", errors.New(resp.Status)
	}
	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return "", err
	}
	content := string(body)
	masterM3U8Mu.Lock()
	if len(masterM3U8Cache) > 2000 {
		masterM3U8Cache = make(map[string]string)
	}
	masterM3U8Cache[rawURL] = content
	masterM3U8Mu.Unlock()
	return content, nil
}

func ExtractMvAudio(c string) (string, error) {
	MediaUrl, err := url.Parse(c)
	if err != nil {
		return "", err
	}
	audioString, err := fetchMasterM3U8(c)
	if err != nil {
		return "", err
	}
	from, listType, err := m3u8.DecodeFrom(strings.NewReader(audioString), true)
	if err != nil || listType != m3u8.MASTER {
		return "", errors.New("m3u8 not of media type")
	}
	audio := from.(*m3u8.MasterPlaylist)

	var audioPriority = []string{"audio-atmos", "audio-ac3", "audio-stereo-256"}
	if *core.Mv_audio_type == "ac3" {
		audioPriority = []string{"audio-ac3", "audio-stereo-256"}
	} else if *core.Mv_audio_type == "aac" {
		audioPriority = []string{"audio-stereo-256"}
	}

	re := regexp.MustCompile(`_gr(\d+)_`)

	type AudioStream struct {
		URL     string
		Rank    int
		GroupID string
	}
	var audioStreams []AudioStream

	for _, variant := range audio.Variants {
		for _, audiov := range variant.Alternatives {
			if audiov.URI != "" {
				for _, priority := range audioPriority {
					if audiov.GroupId == priority {
						matches := re.FindStringSubmatch(audiov.URI)
						if len(matches) == 2 {
							var rank int
							fmt.Sscanf(matches[1], "%d", &rank)
							streamUrl, _ := MediaUrl.Parse(audiov.URI)
							audioStreams = append(audioStreams, AudioStream{
								URL:     streamUrl.String(),
								Rank:    rank,
								GroupID: audiov.GroupId,
							})
						}
					}
				}
			}
		}
	}
	if len(audioStreams) == 0 {
		return "", errors.New("no suitable audio stream found")
	}
	sort.Slice(audioStreams, func(i, j int) bool {
		return audioStreams[i].Rank > audioStreams[j].Rank
	})
	return audioStreams[0].URL, nil
}

func CheckM3u8(adamID string, _ string, account *structs.Account) (string, error) {
	if !core.Config.GetM3u8FromDevice || core.WrapperClient == nil {
		return "", nil
	}
	var addrs []string
	if account != nil && strings.TrimSpace(account.ListenPort) != "" {
		addrs = append(addrs, account.ListenPort)
	}
	if core.Config.GlobalDecryption {
		for _, acc := range core.Config.Accounts {
			p := strings.TrimSpace(acc.ListenPort)
			if p == "" {
				continue
			}
			dup := false
			for _, a := range addrs {
				if a == p {
					dup = true
					break
				}
			}
			if !dup {
				addrs = append(addrs, p)
			}
		}
	}
	if len(addrs) == 0 {
		return "", errors.New("no wrapper listen-port configured")
	}
	return core.WrapperClient.CheckM3U8(context.Background(), addrs, adamID)
}

func formatAvailability(available bool, quality string) string {
	if !available {
		return "Not Available"
	}
	return quality
}

func ExtractMedia(b string, more_mode bool) (string, string, string, error) {
	masterUrl, err := url.Parse(b)
	if err != nil {
		return "", "", "", err
	}
	masterString, err := fetchMasterM3U8(b)
	if err != nil {
		return "", "", "", err
	}
	from, listType, err := m3u8.DecodeFrom(strings.NewReader(masterString), true)
	if err != nil || listType != m3u8.MASTER {
		return "", "", "", errors.New("m3u8 not of master type")
	}
	master := from.(*m3u8.MasterPlaylist)
	var streamUrl *url.URL
	sort.Slice(master.Variants, func(i, j int) bool {
		return master.Variants[i].AverageBandwidth > master.Variants[j].AverageBandwidth
	})

	var hasAAC, hasLossless, hasHiRes, hasAtmos, hasDolbyAudio bool
	var aacQuality, losslessQuality, hiResQuality, atmosQuality, dolbyAudioQuality string

	for _, variant := range master.Variants {
		if variant.Codecs == "mp4a.40.2" { // AAC
			hasAAC = true
			split := strings.Split(variant.Audio, "-")
			if len(split) >= 3 {
				bitrate, _ := strconv.Atoi(split[2])
				currentBitrate := 0
				if aacQuality != "" {
					fmt.Sscanf(aacQuality, "%d kbps", &currentBitrate)
				}
				if bitrate > currentBitrate {
					aacQuality = fmt.Sprintf("%d kbps", bitrate)
				}
			}
		} else if variant.Codecs == "ec-3" && strings.Contains(variant.Audio, "atmos") { // Dolby Atmos
			hasAtmos = true
			split := strings.Split(variant.Audio, "-")
			if len(split) > 0 {
				bitrateStr := split[len(split)-1]
				if len(bitrateStr) == 4 && bitrateStr[0] == '2' {
					bitrateStr = bitrateStr[1:]
				}
				bitrate, _ := strconv.Atoi(bitrateStr)
				currentBitrate := 0
				if atmosQuality != "" {
					fmt.Sscanf(atmosQuality, "%d kbps", &currentBitrate)
				}
				if bitrate > currentBitrate {
					atmosQuality = fmt.Sprintf("%d kbps", bitrate)
				}
			}
		} else if variant.Codecs == "alac" { // ALAC (Lossless or Hi-Res)
			split := strings.Split(variant.Audio, "-")
			if len(split) >= 3 {
				bitDepth := split[len(split)-1]
				sampleRate := split[len(split)-2]
				sampleRateInt, _ := strconv.Atoi(sampleRate)
				if sampleRateInt > 48000 { // Hi-Res
					hasHiRes = true
					hiResQuality = fmt.Sprintf("%sbit/%.1fkHz", bitDepth, float64(sampleRateInt)/1000.0)
				} else { // Standard Lossless
					hasLossless = true
					losslessQuality = fmt.Sprintf("%sbit/%.1fkHz", bitDepth, float64(sampleRateInt)/1000.0)
				}
			}
		} else if variant.Codecs == "ac-3" { // Dolby Audio
			hasDolbyAudio = true
			split := strings.Split(variant.Audio, "-")
			if len(split) > 0 {
				bitrate, _ := strconv.Atoi(split[len(split)-1])
				dolbyAudioQuality = fmt.Sprintf("%d kbps", bitrate)
			}
		}
	}

	var qualityForDisplay string
	if hasHiRes {
		qualityForDisplay = hiResQuality
	} else if hasLossless {
		qualityForDisplay = losslessQuality
	} else if hasAtmos {
		qualityForDisplay = "Dolby Atmos"
	} else if hasDolbyAudio {
		qualityForDisplay = "Dolby Audio"
	} else if hasAAC {
		qualityForDisplay = "AAC"
	}

	if core.Debug_mode && more_mode {
		fmt.Println("\nDebug: All Available Variants:")
		var data [][]string
		for _, variant := range master.Variants {
			data = append(data, []string{variant.Codecs, variant.Audio, fmt.Sprint(variant.Bandwidth)})
		}
		table := tablewriter.NewWriter(os.Stdout)
		table.SetHeader([]string{"Codec", "Audio", "Bandwidth"})
		table.SetRowLine(true)
		table.AppendBulk(data)
		table.Render()

		fmt.Println("Available Audio Formats:")
		fmt.Println("------------------------")
		fmt.Printf("AAC             : %s\n", formatAvailability(hasAAC, aacQuality))
		fmt.Printf("Lossless        : %s\n", formatAvailability(hasLossless, losslessQuality))
		fmt.Printf("Hi-Res Lossless : %s\n", formatAvailability(hasHiRes, hiResQuality))
		fmt.Printf("Dolby Atmos     : %s\n", formatAvailability(hasAtmos, atmosQuality))
		fmt.Printf("Dolby Audio     : %s\n", formatAvailability(hasDolbyAudio, dolbyAudioQuality))
		fmt.Println("------------------------")

		return "", "", "", nil
	}
	var qualityForFilename string
	for _, variant := range master.Variants {
		if core.Dl_atmos {
			if variant.Codecs == "ec-3" && strings.Contains(variant.Audio, "atmos") {
				split := strings.Split(variant.Audio, "-")
				length_int, err := strconv.Atoi(split[len(split)-1])
				if err == nil && length_int <= *core.Atmos_max {
					streamUrl, _ = masterUrl.Parse(variant.URI)
					qualityForFilename = fmt.Sprintf("%s kbps", split[len(split)-1])
					break
				}
			} else if variant.Codecs == "ac-3" {
				streamUrl, _ = masterUrl.Parse(variant.URI)
				split := strings.Split(variant.Audio, "-")
				qualityForFilename = fmt.Sprintf("%s kbps", split[len(split)-1])
				break
			}
		} else if core.Dl_aac {
			if variant.Codecs == "mp4a.40.2" {
				aacregex := regexp.MustCompile(`audio-stereo-\d+`)
				replaced := aacregex.ReplaceAllString(variant.Audio, "aac")
				if replaced == *core.Aac_type || *core.Aac_type == "aac-lc" {
					streamUrl, _ = masterUrl.Parse(variant.URI)
					split := strings.Split(variant.Audio, "-")
					if len(split) >= 3 {
						qualityForFilename = fmt.Sprintf("%s kbps", split[2])
					}
					break
				}
			}
		} else {
			if variant.Codecs == "alac" {
				split := strings.Split(variant.Audio, "-")
				length_int, err := strconv.Atoi(split[len(split)-2])
				if err == nil && length_int <= *core.Alac_max {
					streamUrl, _ = masterUrl.Parse(variant.URI)
					KHZ := float64(length_int) / 1000.0
					qualityForFilename = fmt.Sprintf("%sB-%.1fkHz", split[len(split)-1], KHZ)
					break
				}
			}
		}
	}
	if streamUrl == nil {
		if len(master.Variants) > 0 {
			streamUrl, _ = masterUrl.Parse(master.Variants[0].URI)
		} else {
			return "", "", qualityForDisplay, errors.New("no variants found in playlist")
		}
	}
	return streamUrl.String(), qualityForFilename, qualityForDisplay, nil
}

func ExtractVideo(c string) (string, error) {
	MediaUrl, err := url.Parse(c)
	if err != nil {
		return "", err
	}
	videoString, err := fetchMasterM3U8(c)
	if err != nil {
		return "", err
	}

	from, listType, err := m3u8.DecodeFrom(strings.NewReader(videoString), true)
	if err != nil || listType != m3u8.MASTER {
		return "", errors.New("m3u8 not of media type")
	}
	video := from.(*m3u8.MasterPlaylist)

	var streamUrl *url.URL
	sort.Slice(video.Variants, func(i, j int) bool {
		return video.Variants[i].AverageBandwidth > video.Variants[j].AverageBandwidth
	})

	maxHeight := *core.Mv_max
	for _, variant := range video.Variants {
		re := regexp.MustCompile(`_(\d+)x(\d+)`)
		matches := re.FindStringSubmatch(variant.URI)
		if len(matches) == 3 {
			height, _ := strconv.Atoi(matches[2])
			if height <= maxHeight {
				streamUrl, _ = MediaUrl.Parse(variant.URI)
				break
			}
		}
	}

	if streamUrl == nil {
		if len(video.Variants) > 0 {
			streamUrl, _ = MediaUrl.Parse(video.Variants[0].URI)
		} else {
			return "", errors.New("no suitable video stream found")
		}
	}
	return streamUrl.String(), nil
}
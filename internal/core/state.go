package core

import (
	"context"
	"errors"
	"fmt"
	"main/internal/wrapper"
	"main/utils/structs"
	"net"
	"net/http"
	"os"
	"regexp"
	"runtime"
	"strings"
	"sync"
	"time"

	"github.com/fatih/color"
	"github.com/spf13/pflag"
	"gopkg.in/yaml.v2"
)

var (
	ForbiddenNames = regexp.MustCompile(`[/\\<>:"|?*]`)
	Dl_atmos       bool
	Dl_aac         bool
	Dl_select      bool
	Dl_song        bool
	Artist_select  bool
	Debug_mode     bool
	Alac_max       *int
	Atmos_max      *int
	Mv_max         *int
	Mv_audio_type  *string
	Aac_type       *string
	TaggingThreads int
	Config         structs.ConfigSet
	Counter        structs.Counter
	OkDict         = make(map[string][]int)
	ConfigPath     string
	OutputPath     string
	SharedLock     sync.Mutex
	DeveloperToken string
	MaxPathLength     int
	WrapperClient     *wrapper.Client
	mediaClientOnce   sync.Once
	sharedMediaClient *http.Client
)

type TrackStatus struct {
	Index       int
	TrackNum    int
	TrackTotal  int
	TrackName   string
	Quality     string
	Status      string
	StatusColor func(a ...interface{}) string
}

var UiMutex sync.Mutex

var RipLock sync.Mutex

var TrackStatuses []TrackStatus

func InitCounter() structs.Counter {
	return structs.Counter{}
}

func InitFlags() {
	pflag.StringVar(&ConfigPath, "config", "", "指定要使用的配置文件路径 (例如: configs/cn.yaml)")
	pflag.StringVar(&OutputPath, "output", "", "指定本次任务的唯一输出目录")

	pflag.BoolVar(&Dl_atmos, "atmos", false, "Enable atmos download mode")
	pflag.BoolVar(&Dl_aac, "aac", false, "Enable adm-aac download mode")
	pflag.BoolVar(&Dl_select, "select", false, "Enable selective download")
	pflag.BoolVar(&Dl_song, "song", false, "Enable single song download mode")
	pflag.BoolVar(&Artist_select, "all-album", false, "Download all artist albums")
	pflag.BoolVar(&Debug_mode, "debug", false, "Enable debug mode to show audio quality information")
	pflag.IntVar(&TaggingThreads, "tagging-threads", 8, "Specify the max threads for tagging")
	Alac_max = pflag.Int("alac-max", 0, "Specify the max quality for download alac")
	Atmos_max = pflag.Int("atmos-max", 0, "Specify the max quality for download atmos")
	Aac_type = pflag.String("aac-type", "aac", "Select AAC type, aac aac-binaural aac-downmix")
	Mv_audio_type = pflag.String("mv-audio-type", "atmos", "Select MV audio type, atmos ac3 aac")
	Mv_max = pflag.Int("mv-max", 0, "Specify the max quality for download MV")
}

func CloseWrapper() {
	if WrapperClient != nil {
		WrapperClient.Close()
	}
}

func parseCdnIPs() (audioIP, videoIP string) {
	if !Config.EnableCdnOverride || strings.TrimSpace(Config.CdnIp) == "" {
		return "", ""
	}
	if strings.Contains(Config.CdnIp, ",") {
		parts := strings.Split(Config.CdnIp, ",")
		audioIP = strings.TrimSpace(parts[0])
		if len(parts) > 1 {
			videoIP = strings.TrimSpace(parts[1])
		}
		return audioIP, videoIP
	}
	ip := strings.TrimSpace(Config.CdnIp)
	return ip, ip
}

func NewMediaHTTPClient() *http.Client {
	mediaClientOnce.Do(func() {
		audioIP, videoIP := parseCdnIPs()
		dialer := &net.Dialer{
			Timeout:   15 * time.Second,
			KeepAlive: 30 * time.Second,
		}
		tr := &http.Transport{
			Proxy:                 http.ProxyFromEnvironment,
			MaxIdleConns:          256,
			MaxIdleConnsPerHost:   128,
			IdleConnTimeout:       90 * time.Second,
			TLSHandshakeTimeout:   15 * time.Second,
			ExpectContinueTimeout: 1 * time.Second,
			ForceAttemptHTTP2:     true,
			DialContext: func(ctx context.Context, network, addr string) (net.Conn, error) {
				host, port, err := net.SplitHostPort(addr)
				if err == nil {
					lowerHost := strings.ToLower(host)
					if audioIP != "" && strings.Contains(lowerHost, "aod.itunes.apple.com") {
						addr = net.JoinHostPort(audioIP, port)
					} else if videoIP != "" && strings.Contains(lowerHost, "mvod.itunes.apple.com") {
						addr = net.JoinHostPort(videoIP, port)
					}
				}
				return dialer.DialContext(ctx, network, addr)
			},
		}
		sharedMediaClient = &http.Client{
			Transport: tr,
			Timeout:   120 * time.Second,
		}
	})
	return sharedMediaClient
}

func LoadConfig(configPath string) error {
	if configPath == "" {
		ConfigPath = "config.yaml"
	} else {
		ConfigPath = configPath
	}

	data, err := os.ReadFile(ConfigPath)
	if err != nil {
		return err
	}
	err = yaml.Unmarshal(data, &Config)
	if err != nil {
		return err
	}

	green := color.New(color.FgGreen).SprintFunc()
	red := color.New(color.FgRed).SprintFunc()

	WrapperClient = wrapper.NewClient(Config.DeviceID, Config.RinhaPython, Config.RinhaWorkerScript)

	mgrURL := strings.TrimSpace(Config.WrapperManagerURL)
	if mgrURL == "" {
		mgrURL = strings.TrimSpace(os.Getenv("WRAPPER_MANAGER_URL"))
	}
	if mgrURL != "" {
		if liveRegions, mgrErr := WrapperClient.FetchManagerRegions(context.Background(), mgrURL); mgrErr == nil && len(liveRegions) > 0 {
			existing := make(map[string]struct{}, len(Config.Accounts))
			for _, acc := range Config.Accounts {
				existing[strings.ToLower(strings.TrimSpace(acc.Storefront))] = struct{}{}
			}
			base := strings.TrimRight(wrapper.NormalizeBaseURL(mgrURL), "/")
			for _, sf := range liveRegions {
				if _, ok := existing[sf]; ok {
					continue
				}
				existing[sf] = struct{}{}
				Config.Accounts = append(Config.Accounts, structs.Account{
					Name:       strings.ToUpper(sf),
					Storefront: sf,
					ListenPort: fmt.Sprintf("%s/region/%s", base, sf),
				})
			}
		}
	}

	if len(Config.Accounts) == 0 {
		return errors.New(red("配置错误: 'accounts' 列表为空，请在 config.yaml 中至少配置一个账户"))
	}

	if Config.TxtDownloadThreads <= 0 {
		Config.TxtDownloadThreads = 5
		fmt.Println(green("配置文件中未设置 'txtDownloadThreads'，自动设为默认值 5"))
	}
	if Config.BufferSizeKB <= 0 {
		Config.BufferSizeKB = 4096
	}
	if Config.NetworkReadBufferKB <= 0 {
		Config.NetworkReadBufferKB = 4096
	}
	if strings.TrimSpace(Config.LyricLang) == "" {
		Config.LyricLang = "cn"
	}
	if strings.TrimSpace(Config.EmbedLyrics) == "" {
		Config.EmbedLyrics = "lrc"
	}
	if len(Config.SaveLyrics) == 0 {
		Config.SaveLyrics = []string{"ttml", "lrc"}
	}
	if Config.LimitMax <= 0 {
		Config.LimitMax = 200
	}

	fmt.Printf("%s : %s\n", green("\n全区域账号解密"), red(Config.GlobalDecryption))
	fmt.Printf("%s : %s\n", green("ALAC 转 FLAC"), red(Config.AlacToFlac))

	useAutoDetect := true
	if Config.MaxPathLength > 0 {
		MaxPathLength = Config.MaxPathLength
		useAutoDetect = false
		fmt.Printf("%s : %s\n",
			green("最大路径长度限制"),
			red(fmt.Sprintf("%d", MaxPathLength)),
		)
	}

	if useAutoDetect {
		if runtime.GOOS == "windows" {
			MaxPathLength = 255
			fmt.Printf("%s%d\n",
				green("检测到 Windows 系统, 已自动设置最大路径长度限制为: "),
				MaxPathLength,
			)
		} else {
			MaxPathLength = 4096
			fmt.Printf("%s%s%s%d\n",
				green("检测到 "),
				red(runtime.GOOS),
				green(" 系统, 已自动设置最大路径长度限制为: "),
				MaxPathLength,
			)
		}
	}

	if Config.GetAccountFromDevice {
		for i := range Config.Accounts {
			port := strings.TrimSpace(Config.Accounts[i].ListenPort)
			if port == "" || strings.Contains(port, "@") {
				continue
			}
			tokRes, err := WrapperClient.FetchTokens(context.Background(), port)
			if err != nil {
				fmt.Printf(green("获取账号")+" ["+red("%s")+"] "+green("信息失败:")+" "+red("%v")+"\n", Config.Accounts[i].Name, err)
				continue
			}
			if tokRes.MusicToken != "" {
				Config.Accounts[i].MediaUserToken = tokRes.MusicToken
				fmt.Printf(green("账号区域")+" : "+red("%s")+" "+green("获取 media-user-token")+" "+red("成功\n"), Config.Accounts[i].Name)
			}
			if DeveloperToken == "" && tokRes.Raw != nil {
				for _, k := range []string{"bearer_token", "developer_token", "token", "developerToken"} {
					if rawTok, ok := tokRes.Raw[k].(string); ok && strings.Contains(rawTok, "eyJ") {
						DeveloperToken = strings.TrimSpace(rawTok)
						break
					}
				}
			}
		}
	}

	if Config.EnableCdnOverride && Config.CdnIp != "" {
		audioCdnIp, mvCdnIp := parseCdnIPs()

		showAudio := true
		showVideo := true
		foundDirectUrl := false
		isMvUrl := false

		for _, arg := range os.Args {
			if strings.HasPrefix(arg, "-") {
				continue
			}
			if strings.HasSuffix(strings.ToLower(arg), ".txt") {
				showAudio = true
				showVideo = true
				foundDirectUrl = false
				break
			}
			if strings.Contains(arg, "music.apple.com") {
				foundDirectUrl = true
				if strings.Contains(arg, "/music-video/") {
					isMvUrl = true
				}
			}
		}

		if foundDirectUrl {
			if isMvUrl {
				showAudio = false
				showVideo = true
			} else {
				showAudio = true
				showVideo = false
			}
		}

		if showAudio && audioCdnIp != "" {
			fmt.Printf("%s : %s\n", green("[Audio_CDN 劫持] aod.itunes.apple.com"), red(audioCdnIp))
		}
		if showVideo && mvCdnIp != "" {
			fmt.Printf("%s : %s\n", green("[Video_CDN 劫持] mvod.itunes.apple.com"), red(mvCdnIp))
		}
	}

	if Config.AlacMax <= 0 {
		Config.AlacMax = 192000
	}
	if Config.AtmosMax <= 0 {
		Config.AtmosMax = 2768
	}
	if Config.MVMax <= 0 {
		Config.MVMax = 2160
	}

	if *Alac_max == 0 {
		Alac_max = &Config.AlacMax
	}
	if *Atmos_max == 0 {
		Atmos_max = &Config.AtmosMax
	}
	if *Aac_type == "aac" && Config.AacType != "" {
		Aac_type = &Config.AacType
	}
	if *Mv_audio_type == "atmos" && Config.MVAudioType != "" {
		Mv_audio_type = &Config.MVAudioType
	}
	if *Mv_max == 0 {
		Mv_max = &Config.MVMax
	}
	return nil
}

func GetAccountForStorefront(storefront string) (*structs.Account, error) {
	if len(Config.Accounts) == 0 {
		return nil, errors.New("无可用账户")
	}

	for i := range Config.Accounts {
		acc := &Config.Accounts[i]
		if strings.ToLower(acc.Storefront) == strings.ToLower(storefront) {
			return acc, nil
		}
	}

	red := color.New(color.FgRed).SprintFunc()
	yellow := color.New(color.FgYellow).SprintFunc()
	fmt.Printf(
		"%s 未找到与 %s 匹配的账户,将尝试使用 %s 等区域进行下载\n",
		red("警告:"),
		red(storefront),
		yellow(Config.Accounts[0].Name),
	)
	return &Config.Accounts[0], nil
}

func LimitString(s string) string {
	if len([]rune(s)) > Config.LimitMax {
		return string([]rune(s)[:Config.LimitMax])
	}
	return s
}
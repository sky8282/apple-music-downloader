package main

import (
	"fmt"
	"os"
	"path/filepath"
	"strings"
)

const defaultConfigYAML = `# ----------------------------------------------------------------
# 账号配置列表 (Account Configuration List)
# ----------------------------------------------------------------
accounts:
  - name: "CN"           # 账号名称，方便识别
    storefront: "cn"     # 账号所属区域 (必须小写, 如 cn, us, jp, hk)
    media-user-token: ""
    authorization-token: ""
    listen-port: "192.168.1.2:7001"

  - name: "US"
    storefront: "us"
    media-user-token: ""
    authorization-token: ""
    listen-port: "192.168.1.2:7002"
# ----------------------------------------------------------------
# HTTP Wrapper 与常驻 Rinha 离线派生设置
get-account-from-device: false   # 启动时从各账号 listen-port 的 HTTP /token 自动拉取 media-user-token
device-id: ""                   # 可选: 手动指定 Rinha 派生所需 device_id（留空时自动从 Wrapper 响应提取）
rinha-python: ""                # 可选: Python 解释器路径（留空自动查找 python3 / python）
rinha-worker-script: ""         # 可选: rinha_worker.py 路径（留空自动查找 ./rinha_worker.py 和 ./rinha/rinha_worker.py）
# ----------------------------------------------------------------
# 是否开启全区域解密
# true: 使用所有配置的账号（CN, JP, US ...）并行轮询
# false: 仅使用与链接区域匹配的账号
global-decryption: true
# ----------------------------------------------------------------
# 下载保存路径设置
alac-save-folder: "./music"
atmos-save-folder: "./music"
# ----------------------------------------------------------------
# 本地纯 Go 将 ALAC 无损转为 FLAC (true 开启，false 保持原版 ALAC .m4a)
alac-to-flac: false
# ----------------------------------------------------------------
# 是否开启 CDN 劫持 (true 开启，false 关闭)
# 开启后将 aod.itunes.apple.com / mvod.itunes.apple.com 定向到指定 CDN IP
enable-cdn-override: false
# 格式1: 单 IP 音视频通用；格式2: "音频IP,视频IP"
cdn-ip: "17.253.117.201,"
# ----------------------------------------------------------------
# Qobuz 账号配置 (用于获取 PDF 和专辑介绍)
qobuz-username: ""
qobuz-password: ""
# ----------------------------------------------------------------
# Apple Music 目录元数据语言代码 (例如 "zh-Hans-CN", "en-US"，留空自动检测)
language: ""
# ----------------------------------------------------------------
# 歌词设置 (移植自下载站，已完全移除第三方外部翻译)
default-lyric-storefront: "cn"  # 默认回退歌词账号区域
lyric-lang: "cn"                # 歌词与官方翻译语言 (cn / tw / hk / jp / kr / en ...)
enable-translation: true        # 是否保留 Apple Music 官方翻译并自动对齐逐字时间轴 (true / false)
lyric-api: ""                   # 可选: 外部歌词接口地址 (如 https://aac.kimu.edu.kg/rest/ttml.view)，留空直连 Apple Music
save-local-lyrics: false        # 是否开启下载保存本地歌词文件 (true / false)
save-lyrics: ["ttml", "lrc"]    # 本地保存的歌词格式列表，可选: "ttml" (逐字增强格式) / "lrc" (标准行级格式)
embed-lyrics-switch: true       # 是否将歌词内嵌到音频文件中 (true / false)
embed-lyrics: "ttml"            # 内嵌歌词格式，可选: "lrc" 或 "ttml"
# ----------------------------------------------------------------
# 并发与缓冲参数
chunk_downloadthreads: 8        # 单曲分片并发拉取线程数 (建议 4~12)
NetworkReadBufferKB: 4096       # 网络读缓冲 (KB)
BufferSizeKB: 4096              # 写盘 I/O 缓冲 (KB，上限 8192KB)
aac_downloadthreads: 8          # AAC 曲目并发数
lossless_downloadthreads: 8     # Lossless 曲目并发数
hires_downloadthreads: 8        # Hi-Res 曲目并发数
max-memory-limit: 0
# txt 批量下载并发任务数
txtDownloadThreads: 1
# 封面与插图设置
embed-cover: true
cover-size: "2000x2000"
cover-format: "jpg"             # 可选: "jpg", "png", "original"
save-artist-cover: false        # 歌手头像
save-animated-artwork: false    # 动态封面 (需要 ffmpeg)
emby-animated-artwork: false    # Emby GIF 封面 (需要 ffmpeg)
# ----------------------------------------------------------------
tag-itunes-id: true
# M3U8 获取模式
get-m3u8-from-device: true
get-m3u8-mode: "hires"          # 可选: "all" 或 "hires"
# ----------------------------------------------------------------
# 音频与 MV 格式偏好 (MV 已全量纯 Go PlayReady/Widevine 解密混流去分片，无需 mp4decrypt / MP4Box)
aac-type: "aac-lc"              # 可选: "aac-lc", "aac", "aac-binaural", "aac-downmix"
alac-max: 192000                # 可选: 192000, 96000, 48000, 44100
atmos-max: 2768                 # 可选: 2768, 2448
download-videos: true           # 是否下载 MV (true / false)
mv-audio-type: "atmos"          # MV 音轨偏好: "atmos", "ac3", "aac"
mv-max: 2160                    # MV 最大分辨率高度 (如 2160 / 1080)
# ----------------------------------------------------------------
# 路径长度与命名格式
max-path-length: 255
limit-max: 200
album-folder-format: "{AlbumName}_AM({AlbumId})"
playlist-folder-format: "{PlaylistName}"
song-file-format: "{SongNumer}. {SongName}"
artist-folder-format: "{UrlArtistName}"
explicit-choice: "[E]"
clean-choice: "[C]"
apple-master-choice: "[M]"
use-songinfo-for-playlist: false
dl-albumcover-for-playlist: true`

const defaultQobuzTokenJSON = `{"user_auth_token":""}`

func resolveBinaryDir() string {
	exePath, err := os.Executable()
	if err != nil {
		if wd, wdErr := os.Getwd(); wdErr == nil {
			return wd
		}
		return "."
	}
	if realPath, err := filepath.EvalSymlinks(exePath); err == nil {
		exePath = realPath
	}
	tmpDir := filepath.Clean(os.TempDir())
	if strings.HasPrefix(filepath.Clean(exePath), tmpDir) && strings.Contains(exePath, "go-build") {
		if wd, wdErr := os.Getwd(); wdErr == nil {
			return wd
		}
	}
	return filepath.Dir(exePath)
}

func writeFileIfMissing(targetPath string, content string) (bool, error) {
	f, err := os.OpenFile(targetPath, os.O_CREATE|os.O_EXCL|os.O_WRONLY, 0644)
	if err != nil {
		if os.IsExist(err) {
			return false, nil
		}
		return false, err
	}
	_, writeErr := f.WriteString(content)
	closeErr := f.Close()
	if writeErr != nil {
		return false, writeErr
	}
	if closeErr != nil {
		return false, closeErr
	}
	return true, nil
}

func ensureDefaultFiles(isJSON bool) string {
	binDir := resolveBinaryDir()
	cfgPath := filepath.Join(binDir, "config.yaml")
	qobuzPath := filepath.Join(binDir, "qobuz_token.json")

	if created, err := writeFileIfMissing(cfgPath, defaultConfigYAML); err != nil {
		if !isJSON {
			fmt.Printf("自动生成 config.yaml 失败: %v\n", err)
		}
	} else if created && !isJSON {
		fmt.Printf("未检测到 config.yaml，已自动生成默认配置: %s\n", cfgPath)
	}

	if created, err := writeFileIfMissing(qobuzPath, defaultQobuzTokenJSON); err != nil {
		if !isJSON {
			fmt.Printf("自动生成 qobuz_token.json 失败: %v\n", err)
		}
	} else if created && !isJSON {
		fmt.Printf("未检测到 qobuz_token.json，已自动生成默认文件: %s\n", qobuzPath)
	}

	return cfgPath
}
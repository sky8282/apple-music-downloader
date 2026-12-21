[English](./README.md) / 简体中文

# Apple Music Downloader

高性能、零重型外部依赖的 Apple Music 全媒体下载器。基于纯 Go 实现 HLS 分片并发拉取。</br>FairPlay / PlayReady / Widevine 解密、ALAC 帧级位精确修复、ALAC → FLAC 流式无损转码、音频 fMP4 全局 `sidx` 索引重构。
</br>以及 4K_MV 纯 Go 500ms 音视频交错去分片封装以提高远程起播速度。

> 除可选的动态封面（Animated Artwork）与 Emby GIF 封面外。</br>**音频、MV、电台的全流程下载、解密、转码与封装均不依赖 `mp4decrypt`、`MP4Box` 或 `ffmpeg`**。

---

## 核心特性

- **全媒体类型支持**：专辑、单曲、歌单、歌手（全专辑 / 全 MV）、Music Video（最高 4K + Dolby Atmos / AC-3 / AAC）、Apple Music Station（点播/直播节目流 & 算法推流电台）、`.txt` 批量任务。
- **音质支持**：Hi-Res Lossless（最高 24-bit / 192kHz ALAC）、Lossless ALAC、本地纯 Go 转码 FLAC、Dolby Atmos（E-AC-3 JOC）、AAC（AAC-LC / AAC / Binaural / Downmix）。
- **多账号全区域调度与兜底**：支持多区域账号配置、启动自动版权预检、多端口轮询负载均衡、单账号失败自动重试并无缝切换下一个可用账号。
- **全后端解密兼容**：统一兼容 **明文 AES-128 Key (CBCS)**、**FairPlay Lite 模板 (`ctx` + `state`)**、**原始密文 `contentKey`/`ckc` + 常驻 Python Rinha Worker 池离线派生**，以及 MV/电台内置纯 Go **PlayReady & Widevine CDM**。
- **桌面端 GUI（Electron）**：内置 Apple Music / Classical 网页浏览与国家区域切换，自动注入专辑/歌手/单曲/MV 下载按钮（Atmos 专辑自动追加红色 `Atmos` 按钮）与音质角标，支持曲目真实 ALAC 头检测（`[REAL]`）、底部可折叠进度任务栏、独立下载队列与一键编辑 `config.yaml`。
- **高吞吐并发与零冗余 I/O**：媒体 CDN 强制 HTTP/1.1 真多连接并发并启用网络读缓冲；`GetInfoFromAdam` / `CheckM3U8` / `AudioPlaylist` 全链路内存缓存 + Singleflight 去重；音频分片接入 `sync.Pool` 复用，歌词早停并行抓取，封面与 Qobuz/动态封面异步化且单曲封面全程内存处理。
- **音频容器规范（保留 fMP4 全局索引 + 去尾部 `mfra`）**：强制写入 Apple iTunes 标准 `M4A ` 品牌头，物理裁剪 `stsd` 样本条目内残留的 `free` 盒（确保各类播放器准确识别并显示 `24-bit / 96kHz` 等高解析度规格），移除所有分片级冗余盒子与尾部 `mfra`，重建 `mehd` 与预留余量的单一全局 `sidx` 索引，实现 HTTP Range 秒开与毫秒级精准 Seek。
- **视频容器规范（纯 Go 去分片 + 500ms 音视频交错）**：下载 Worker 并发完成解密与 CC608 字幕修复并零拷贝写盘，去分片阶段按轨道分配独立预读缓冲，将加密双轨 fMP4 无损重组为标准 `moov` 前置渐进式 MP4，按 500ms 粒度切分并精确交错排列音视频 Chunk，超 4GB 自动切换 `co64` 与多 `mdat`。
- **ALAC 位级精准修复**：自动补全缺失的 3-bit `ID_END` 结束位；内置轻量级纯 Go ALAC 校验器（`ValidatePacketStrict` 跳过 LPC 预测与立体声反混音以大幅降低 CPU 占用），精准捕获会触发 FFmpeg 解码器缺陷（`zmode == 1 && n == 65535`）或截断异常的帧，仅对异常帧执行解码并无损重写为通用 Escape 帧，同步回写 `maxFrameBytes`。
- **歌词与官方翻译对齐**：支持 Apple Music 官方逐字 TTML（`syllable-lyrics`）与行级歌词多区域并发早停（命中翻译立即取消其余请求）、Atmos `lyricOffset` 空间音频时间偏移校正、官方翻译动态规划（DP）逐字时间轴对齐、背景和声（`x-bg` / `CP：`）分离，以及可选外部歌词接口与本地/内嵌格式独立控制。
- **附加元数据增强**：可选联动 Qobuz API 自动抓取专辑介绍（拼入 `©cmt` 注释）与后台下载高清 PDF Booklet，支持多尺寸封面内存复用与 `aod`/`mvod` CDN IP 劫持加速。

---

## 目录结构

```text
.
├── config.yaml                   # 全局配置文件
├── package.json                  # Electron 桌面端工程配置与 macOS / Windows 打包脚本
├── main.js                       # Electron 主进程（窗口/队列管理、配置托管、Go 进程调度、真实 ALAC 音质检测）
├── preload.js                    # Electron 预加载桥接脚本（暴露 window.desktopApp IPC）
├── index.html                    # 桌面端底部悬浮任务栏（#taskbar）与独立队列窗口（#queue）视图
├── renderer.js                   # 任务栏交互控制与实时单曲进度条渲染
├── queue.js                      # 下载队列窗口逻辑
├── injector.js                   # 网页注入脚本（下载按钮、音质角标、Ame 侧边栏、导航控件）
├── rinha/                        # 按需惰性启动的 Python Rinha 密钥离线派生 Worker
├── internal/
│   ├── api/                      # Apple Music Catalog / Station / Next-Tracks API（含 Singleflight 缓存）
│   ├── core/                     # 全局状态、CLI 参数、配置加载、HTTP/1.1 共享媒体客户端与 CDN 劫持
│   ├── downloader/               # 核心下载调度（专辑/单曲/歌单/MV/电台、版权预检、账号容灾）
│   ├── lyrics/                   # TTML 解析、早停并发抓取、Atmos 偏移校正、官方翻译 DP 逐字对齐
│   ├── media/                    # 音频流水线、CBCS/Lite 解密、轻量 ALAC 校验修复、并发 FLAC 转码、fMP4 全局 sidx
│   ├── metadata/                 # 带超时封面抓取（内存直读/落盘）与本地歌词写入
│   ├── mvmedia/                  # MV/电台 HLS 解析、纯 Go PlayReady/Widevine CDM、并发解密、500ms 交错去分片
│   ├── parser/                   # Apple Music 链接正则识别与 Master M3U8 音质筛选
│   ├── qobuz/                    # Qobuz 专辑介绍与 PDF Booklet 抓取
│   ├── structs/                  # API 响应与配置结构体定义
│   ├── ui/                       # 多线程并发进度条（mpb/v8）与终端交互选曲表
│   ├── utils/                    # 路径安全截断与通用工具
│   └── wrapper/                  # HTTP Wrapper 客户端（多格式兼容、Key/M3U8 Singleflight 缓存）与 Rinha 进程池
└── main.go                       # Go 下载器入口
```

---

## 下载流程详解

### 1. 音频下载流程（专辑 / 单曲 / 歌单 / 歌手）

```text
链接解析 (parser)
  │
  ▼
获取专辑/歌单元数据 (api.GetMeta) & 匹配主账号 / 歌词账号
  │
  ├─► 保存歌手头像 (folder) & 专辑封面 (cover)
  ├─► [可选] 抓取 Qobuz 专辑介绍与 PDF Booklet（失败最多重试 3 次）
  └─► [可选] ffmpeg 下载方形/竖版动态封面与 Emby GIF
  │
  ▼
并发版权预检（最大 16 并发，单账号 8 秒超时）
  └─► 过滤无版权/超时账号，生成本次任务的 workingAccounts 可用账号池
  │
  ▼
音质探测与高低规格分流
  ├─► 探测专辑最高采样率（如 24-bit/192.0kHz）
  ├─► 区分「满血曲目」与「低规格/残血曲目」（终端进度条标红提示）
  ├─► 优先调度满血曲目；后台异步向 Wrapper /m3u8 拉取残血曲目的设备端 M3U8
  └─► 后台并发预取非 Hi-Res 曲目密钥（prefetchNonHiresKeys，2~6 并发）
  │
  ▼
多线程信号量调度（hires / lossless / aac 独立并发数）
  │
  ├─► 异步并发拉取歌词（外部 API → Apple Music 多区域并发 → Wrapper /lyrics）
  ├─► 并行拉取：Init 段 + 预取 Key (P000000000) + 曲目真实 Key
  ├─► ByteRange 动态合并（<12MB 合并至 1.5MB；12~30MB 2.5MB；≥30MB 3.75MB）
  ├─► 滑动窗口并发下载分片（窗口 = max(4, concurrency×2)，单片 4 次指数退避重试）
  ├─► 边下边解密 + ALAC 位级修复 / 纯 Go 流式转码 FLAC + fMP4 索引规范化
  └─► 写入临时文件 (*.tmp) → 原地回写全局 sidx（精确槽位，first_offset=0）/ 时长 / FLAC STREAMINFO → 原子重命名
```

- **单曲级账号兜底**：每首曲目从轮询分配的起始账号开始下载；单账号最多重试 3 次（间隔 2 秒），若仍失败自动切换至 `workingAccounts` 中的下一个账号继续尝试，直到所有可用账号耗尽。
- **缺失增强流自动回退**：若曲目 `enhancedHls` 为空（或显式指定 `--aac --aac-type aac-lc`），自动切换至 `mvmedia` 通道拉取并解密 256kbps AAC-LC。

### 2. MV 下载流程

1. 调用 `GetMVInfoFromAdam` 获取 MV 元数据，结合专辑/歌单上下文补全 `stik=6`、`hdvd`（720p=`1` / 1080p=`2` / 4K=`3`）、`codec`/`mixer`、`recordLabel`、`ISRC`/`UPC` 等完整标签。
2. 请求 Apple `webPlayback` 接口获取 Master M3U8（未配置 MUT 或直连失败时自动回退至 Wrapper `/webplayback`）。
3. `SelectBestMVTracks` 按 `mv-max` 选择最高码率视频轨，按 `mv-audio-type`（`atmos` → `ac3` → `aac`）选择对应音轨。
4. 音视频轨道并发初始化：拉取各自 Media Playlist、`init` 段并申请解密密钥；调用 `MuxInit` 合并双轨 `moov`（视频 `trackID=1`，音频 `trackID=100`）。
5. 将音视频所有分片按 `Start` 时间戳合并排序，通过滑动窗口并发拉取（最高 10 线程，206 分片按 `Length` 预分配切片）；在下载 Worker 内并发完成解密与 CC608 字幕修复，写盘线程仅顺序执行 `tfdt`/`mfhd`/`tfhd` 规范化并零拷贝直写临时 fMP4。
6. 调用纯 Go `DefragmentFile`（按轨道独立 `posReader` 预读，消除交错拷贝抖动）执行 **去分片 + 500ms 音视频交错 + `ilst` 元数据与封面注入**；若极端异常导致去分片失败，则自动回退写入带标签的 fMP4 以保证下载不丢失。

### 3. 电台（Station）下载流程

自动根据 `playParams.format`、`isLive`、`streamingRadioSubType` 判定电台类型：

- **点播 / 直播电台（Episode / Stream）**：调用 `/v1/play/assets`（失败回退 Wrapper `/webplayback` 与 `/m3u8`），拉流后自动清理 PlayReady PSSH 并从 Widevine PSSH 提取 KID，通过 Widevine（失败回退 PlayReady）解密，最终去分片封装为标准 `M4A ` 文件并写入 `Episode` 节目与主持人元数据。
- **算法推流电台（Tracks Station）**：若当前账号无本地 MUT，先自动从 Wrapper `/token` 获取；调用 `/v1/me/stations/next-tracks` 获取推流曲目列表（原生 ID 失败自动切换 `stationHash` 重试）；逐首反查原专辑元数据以补全完整标签、轨道号与单曲封面，复用于标准音频无损流水线下载。

---

## 解密流程与后端兼容格式

### 1. 音频 FairPlay 解密（兼容 3 种后端格式）

所有音频密钥请求统一通过 `internal/wrapper.Client` 发出，具备 **Singleflight 并发去重**、**2000 条内存缓存**、**3 轮多端口轮询退避**、**`skdURI` 中 `/P<id>/` 备选 ID 自动重试**，并支持在 `listen-port` 中使用 `http(s)://<token>@host:port` 格式（自动转为 `Authorization: Bearer <token>`）。

| 解密模式 | 触发条件 / Wrapper `/key` 返回格式 | 解密执行方式 |
| :--- | :--- | :--- |
| **0. 内置预取密钥** | `skd://itunes.apple.com/P000000000/s1/e1` | **零网络请求**，直接命中内置 `prefetchKey` 与 `prefetchIV`，纯 Go AES-128-CBC (CBCS) 解密。 |
| **1. 明文 Key 模式 (`cbcs`)** | JSON 返回 `aesKey` / `aes_key` / `key` / `contentKey` / `content_key` / `data`（解码后为 16 字节，兼容 32 位 Hex、`0x` 前缀、标准/Raw/URL Base64），可选 `aesIv`/`aes_iv`/`iv`、`crypt`、`skip` | 直接使用明文 Key/IV 进行纯 Go CBCS 原地解密；若未返回 IV，自动读取 `init` 段 `tenc` 中的 `ConstantIV`；支持 `senc` 子样本及 `sbgp`/`sgpd` (`seig`) 样本级动态开关。 |
| **2. FairPlay Lite 模板模式 (`lite`)** | JSON 返回 `ctx` 与 `state`（以及可选寄存器 `rcx`/`rax`/`rdx`/`r9`/`rbp`） | 组装 Lite JSON 模板，调用 `github.com/AMDL-Web/amcore-go/fairplay` 执行本地 `DecryptSample` 解密，同样完整支持 `senc` 与 `seig`。 |
| **3. 密文 CKC + Rinha 离线派生 (`rinha`)** | JSON 返回非 16 字节明文的 `contentKey` / `content_key` / `ckc` / `license`（Base64 或 904/936 字符 Hex） | 自动解析 `device_id` 并通过管道提交给常驻 **8 槽位 Python `rinha_worker.py` 进程池**离线派生 16 字节 AES Key 与 IV，再由 Go 执行本地 CBCS 解密。 |

#### `device_id` 自动发现优先级（Rinha 模式）
1. `/key` 响应头 `X-Device-Id` / `Device-Id`
2. `/key` 响应 JSON 字段 `device_id` / `deviceId` / `deviceID` / `guid` / `did` / `deviceGuid` / `device_guid`
3. `config.yaml` 中的 `device-id` 或环境变量 `WRAPPER_DEVICE_ID`
4. 内存缓存，或自动调用该 Wrapper 的 `/token` 接口提取并缓存

#### 常驻 Rinha Worker 进程池机制
- 采用 **按需惰性预热** 策略：仅使用明文 Key 或 FairPlay Lite 模式时不拉起 Python 进程；首次命中密文 CKC 派生时异步预热 8 个常驻 `rinha_worker.py` 子进程并加载白盒查找表（`_load_tables()`）。
- Worker 内部按 `device_id` 缓存 `KEY1`，后续派生无需重复计算身份密钥。
- 单次调用超时 30 秒，若 Worker 异常退出或 JSON 错位，槽位自动销毁重建并重试。

#### Wrapper 后端 HTTP 接口约定

| 接口 | 方法 | 请求参数 / Body | 作用 |
| :--- | :--- | :--- | :--- |
| `/status` | `GET` | 无（Header 带 `Authorization: Bearer <token>`） | 配合 `-r` / `--r` 拉取兼容节点可用区域列表并自动写入 `config.yaml` |
| `/token` | `GET` | 无 | 拉取账号 `music_token` (`media_user_token`/`mut`)、`device_id`、`storefront` 及可选 `developer_token` |
| `/m3u8` | `GET` | `?adamId=<id>` | 获取设备端完整增强 M3U8（兼容 JSON `m3u8`/`url`/`hlsUrl`/`streamUrl` 或纯文本 URL） |
| `/key` | `GET` | `?adamId=<id>&uri=<skdURI>` | 获取音频解密密钥（支持上述 3 种返回格式，兼容 `{"code":0,"data":...}` 包装或扁平 JSON） |
| `/webplayback` | `GET` | `?adamId=<id>` | MV / 电台 `webPlayback` 响应代理（无 MUT 或直连失败时回退） |
| `/license` | `POST` | `{"adamId","challenge","uri","drm-type"}` | MV / 电台 PlayReady (`pr`) / Widevine (`wv`) License 代理 |
| `/lyrics` | `GET` | `?adamId=<id>&language=<lang>&syllable=<0\|1>` | 歌词接口回退（兼容原始 TTML XML、Apple API JSON 或扁平 `ttml`/`lrc`） |

### 2. MV / 电台 DRM 解密（PlayReady & Widevine）

- 内置纯 Go **PlayReady CDM** 与 **Widevine CDM**。
- **MV 解密顺序**：优先提取 `#EXT-X-KEY` 中的 PlayReady PSSH（缺失时自动从 FairPlay `skd://` 提取 16 字节 KID 并现场构造 PlayReady Object WRMHeader）申请 PlayReady License；失败后自动回退 Widevine。
- **电台解密顺序**：`SanitizeRadioBuffer` 将 PlayReady PSSH 覆写为 `free` 并从 Widevine PSSH 提取 KID，优先申请 Widevine License；失败后自动回退 PlayReady。
- **License 路由**：有本地 MUT 时直连 Apple 官方 License 接口（自动适配 `streaming` / `podcast` / `radio` / `acquireWebPlaybackLicense` 协议），无 MUT 或直连失败时自动回退至 Wrapper `/license`。

---

## 容器封装与媒体修复

### 1. 音频：保留 fMP4 全局 `sidx` 索引 & 彻底去除尾部 `mfra`

下载加密流后，本工具对 `.m4a`（ALAC / Atmos / AAC）执行深度结构规范化，**不丢失流式播放与 HTTP Range 精准拖拽能力**：

1. **标准 iTunes M4A 容器头 (`ftyp`)**：
   - 强制重写为 `major_brand = "M4A "`（`minor_version = 1`），`compatible_brands = ["M4A ", "mp42", "isom", "iso5", "iso6"]`，确保 Apple 生态、Navidrome、mpv、FFmpeg 全平台识别。
2. **去除加密标记并物理裁剪 `stsd` 残留 `free`**：
   - 将 `pssh`、`sinf`、`senc`、`saiz`、`saio`、`sbgp/sgpd(seig/seam)` 原地覆写为 `free`，还原 `enca` 为原始编码（如 `alac` / `ec-3` / `mp4a`）；在 `InjectMP4Tags` 阶段进一步**物理裁剪 `stsd` 样本条目内残留的 `free` 盒**并同步扣减各级父盒长度，确保播放器稳定解析内层 `alac` Magic Cookie（正确显示 `24-bit / 96kHz`、`192kHz` 等高解析度信息），同时支持去 `free` 后合并重复 `stsd` 条目并将 `tfhd` 的 `sample_description_index` 统一归 `1`。
3. **剔除分片冗余盒与尾部 `mfra`**：
   - 流式写盘阶段主动丢弃每个分片中的 `styp`、局部 `sidx`、**尾部 `mfra`**、`free`、`prft`、`emsg`。去除尾部 `mfra` 后，播放器与流媒体服务端不再需要额外发一次文件末尾 HTTP Range 请求即可完成初始化。
4. **重建全局单一 `sidx` 索引 + 精确时长回写**：
   - 在 `mvex` 中补全 64-bit `mehd` 盒子；紧接 `moov` 之后按分片数精确预留 `sidx` 槽位（`40 + 12 × 分片数` 字节），确保 `sidx` 紧贴首个 `moof`（`first_offset = 0`、无中间 `free` 盒）。
   - 每个 `moof + mdat` 落盘前通过 `NormalizeAndIndexMoofMdat` 重写连续递增的 `mfhd` 序号、连续单调的 `tfdt` 解码时间戳及准确的 `base_data_offset` / `data_offset`，并记录精确分片字节长度与时长。
   - 全部写入完成后：
     - 原地回写 `mvhd`、`mehd`、`tkhd`、`mdhd` 四处精确总时长；
     - 在 `moov` 后原地写入 64-bit Version 1 全局 `sidx`（所有分片标记 `SAP Type 1`）；若实际分片数与预留槽位不一致，自动触发无损精确重写并同步修正所有 `moof` 偏移。
5. **ALAC 帧级位精确修复**：
   - 原地修复缺失的 3-bit `ID_END` 结束标记与尾随填充位；
   - 使用轻量级 `ValidatePacketStrict` 跳过 LPC 预测与立体声反混音进行高速逐帧巡检，仅在拦截到触发 FFmpeg 溢出钳位差异（`zmode == 1 && n == 65535`）或截断异常的帧时才执行完整解码并无损重编码为标准 Escape ALAC 帧，自动同步修正 `trun` 样本大小、`mdat` 长度与 `alac` Cookie 中的 `maxFrameBytes`。

### 2. 视频（MV）：纯 Go 去分片 + 500ms 音视频交错

MV 解密混流完成后，经由 `internal/mvmedia/defrag.go` 转换为标准渐进式 MP4：

1. **标准渐进式结构（FastStart）**：
   - 移除 `mvex`，`ftyp` 设为 `isom` / `iso4`，按 `ftyp → moov → mdat` 顺序输出，元数据与完整索引表（`stts`、`ctts` v1、`stsc`、`stsz`、`stss`、`stco`/`co64`、`edts`/`elst`）全部前置。
2. **500ms 音视频精确交错（Interleaving）**：
   - `defragSplitChunksForInterleave` 按各轨道自身 `timescale` 将原始长分片切分为每块不超过 `500ms` 的子 Chunk。
   - `defragWriteOrder` 使用 128 位整数交叉乘法（`bits.Mul64`）按精确时间轴全局交错排序视频与音频 Chunk；写盘阶段为音视频轨道各自维护独立 1MB `posReader` 预读缓冲，消除跨轨跳转导致的磁盘读缓存失效，显著降低本地与远程流式播放时的起播延迟与卡顿。
3. **大文件安全支持**：
   - 当偏移量超过 `stco` 安全上限自动切换 64-bit `co64`；单 `mdat` 负载严格限制在 2GB 以内，超长高码率 4K 视频自动无缝拆分为多个 `mdat`。

### 3. 本地纯 Go ALAC → FLAC 流式转码

开启 `alac-to-flac: true` 时（仅对 ALAC 生效，Atmos 与 AAC 自动保持 `.m4a`）：
- 下载 Worker 并发完成解密与 ALAC → PCM 解码，写盘线程按序编码 FLAC 并零额外拷贝直写磁盘，不落地中间文件。
- 立体声（≤24-bit）逐帧评估 Independent / Left-Side / Right-Side / Mid-Side 四种声道相关性，并结合 0~4 阶 Fixed 预测器与自适应 Rice 编码（支持 16 分区）选取最优比特率方案。
- 自动写入完整 Vorbis Comment（含 `LYRICS`、`ISRC`、`UPC`、`LABEL`、`AUDIOLOCALE`、`ITUNESADVISORY` 等）与封面 `PICTURE` 块，流结束后原地回写精确的音频 PCM MD5 与 `STREAMINFO`。

---

## 配置文件 (`config.yaml`) 全选项详解

### 1. 账号与 Wrapper / Rinha 配置

| 配置项 | 类型 | 默认值 / 示例 | 详细说明 |
| :--- | :--- | :--- | :--- |
| `accounts` | `list` | 必填，至少 1 项 | Apple Music 账号列表，每项包含以下 5 个子字段： |
| ├ `name` | `string` | `"CN"` | 账号自定义显示名称，用于终端日志与错误提示 |
| ├ `storefront` | `string` | `"cn"` | 账号所属区域代码（**必须小写**，如 `cn`、`us`、`jp`、`hk`、`tw`） |
| ├ `media-user-token` | `string` | `""` | Apple Music `Media-User-Token`（留空且开启 `get-account-from-device` 时自动拉取） |
| ├ `authorization-token` | `string` | `""` | 预留字段（程序启动时自动获取或从 Wrapper 提取 `DeveloperToken`） |
| └ `listen-port` | `string` | `"192.168.1.147:7001"` | 对应账号的 HTTP Wrapper 地址，支持纯端口（`7001`）、`host:port`、`http(s)://host:port` 或带鉴权的 `http(s)://token@host:port` |
| `get-account-from-device` | `bool` | `true` | 启动时自动向每个账号的 `listen-port` 请求 `/token`，自动填充 `media-user-token` 与 `DeveloperToken`（带 `@` 兼容地址会自动跳过） |
| `device-id` | `string` | `""` | 手动指定 Rinha 派生所需的 `device_id`；留空时按优先级自动从 Wrapper 响应头/JSON/环境变量或 `/token` 提取 |
| `rinha-python` | `string` | `""` | 指定运行 `rinha_worker.py` 的 Python 解释器路径；留空时依次检查 `RINHA_PYTHON`、`python3`（Windows 额外检查 `python`） |
| `rinha-worker-script` | `string` | `""` | 指定 `rinha_worker.py` 路径；留空时依次检查 `RINHA_WORKER_SCRIPT`、`./rinha_worker.py`、`./rinha/rinha_worker.py` 及可执行文件同级目录 |
| `global-decryption` | `bool` | `true` | **全区域账号解密开关**：`true` 时版权预检并启用所有有版权账号并行轮询下载与解密；`false` 时仅使用与目标链接 `storefront` 一致的账号 |

### 2. 存储路径、转码与 CDN 加速

| 配置项 | 类型 | 默认值 / 示例 | 详细说明 |
| :--- | :--- | :--- | :--- |
| `alac-save-folder` | `string` | `"./music"` | ALAC / FLAC / AAC / MV / 普通电台的根目录（可用 `--output` 覆盖） |
| `atmos-save-folder` | `string` | `"./music"` | 启用 `--atmos` 时的保存根目录 |
| `alac-to-flac` | `bool` | `false` | 是否使用纯 Go 编码器将 ALAC 无损流式转码为 `.flac`（Atmos/AAC 模式自动忽略此项） |
| `enable-cdn-override` | `bool` | `false` | 是否开启 Apple CDN IP 劫持（定向解析 `aod.itunes.apple.com` 与 `mvod.itunes.apple.com`） |
| `cdn-ip` | `string` | `"17.253.117.201,"` | CDN IP 配置。格式 1：单 IP 音视频通用（如 `"17.253.117.201"`）；格式 2：逗号分隔 `"音频IP,视频IP"`（留空一侧则该侧走系统默认 DNS） |

### 3. Qobuz 联动与元数据语言

| 配置项 | 类型 | 默认值 / 示例 | 详细说明 |
| :--- | :--- | :--- | :--- |
| `qobuz-username` | `string` | `""` | Qobuz 登录邮箱（留空则跳过 Qobuz 抓取；登录成功后自动缓存令牌至 `qobuz_token.json`） |
| `qobuz-password` | `string` | `""` | Qobuz 登录密码，用于匹配专辑并拉取专辑介绍与 PDF Booklet |
| `language` | `string` | `""` | Apple Music Catalog API 语言参数 `l`（如 `"zh-Hans-CN"`、`"en-US"`、`"ja-JP"`，留空随地区默认） |
| `tag-itunes-id` | `bool` | `true` | iTunes ID 标签开关配置项 |

### 4. 歌词设置

| 配置项 | 类型 | 默认值 / 示例 | 详细说明 |
| :--- | :--- | :--- | :--- |
| `default-lyric-storefront` | `string` | `"cn"` | 当链接区域在 `accounts` 中无匹配账号时，用于拉取歌词的默认回退账号区域 |
| `lyric-lang` | `string` | `"cn"` | 歌词与官方翻译目标语言（支持 `cn`、`tw`、`hk`、`mo`、`jp`/`ja`、`kr`/`ko`、`en`、`de`、`fr`、`es`、`it`、`ru`、`br`/`pt`、`nl`、`se`、`tr`、`id`、`th`、`vn` 等，默认 `"cn"`） |
| `enable-translation` | `bool` | `true` | `true` 保留 Apple Music 官方翻译并自动使用 DP 算法对齐逐字时间轴；`false` 仅输出原唱歌词 |
| `lyric-api` | `string` | `""` | 可选外部歌词接口地址（如 `https://example.com/rest/ttml.view`，兼容 Subsonic JSON 与纯文本 TTML/LRC）；留空则直连 Apple Music，失败后自动回退 Wrapper `/lyrics` |
| `save-local-lyrics` | `bool` | `false` | 是否在音频同目录保存独立歌词文件 |
| `save-lyrics` | `list[string]` | `["ttml", "lrc"]` | 本地保存的歌词格式列表：`"ttml"`（含 `<mm:ss.cc>` 逐字时间轴与翻译块，无逐字时自动回退行级 LRC）与 `"lrc"`（纯行级标准 LRC） |
| `embed-lyrics-switch` | `bool` | `true` | 是否将歌词内嵌写入音频标签（M4A `©lyr` / FLAC `LYRICS`） |
| `embed-lyrics` | `string` | `"ttml"` | 内嵌歌词格式，可选 `"ttml"` 或 `"lrc"`（若设为 `"ttml"` 但曲目无逐字歌词，自动回退标准 LRC） |

### 5. 并发线程与缓冲参数

| 配置项 | 类型 | 默认值 / 示例 | 详细说明 |
| :--- | :--- | :--- | :--- |
| `chunk_downloadthreads` | `int` | `8` | 单首曲目/单个 MV 的分片并发下载线程数（音频上限 12，MV 上限 10，建议 `4~12`） |
| `NetworkReadBufferKB` | `int` | `4096` | HTTP/1.1 媒体客户端单连接读缓冲大小（KB，实际生效上限为 `256KB` 以平衡高并发内存占用） |
| `BufferSizeKB` | `int` | `4096` | 写盘 `bufio.Writer` 缓冲大小（KB，音频模式最小 `256`、上限 `8192`，未配置时默认 `4096`） |
| `aac_downloadthreads` | `int` | `8` | 专辑为 AAC 音质时的并行下载曲目数 |
| `lossless_downloadthreads` | `int` | `8` | 专辑为标准 Lossless 音质时的并行下载曲目数 |
| `hires_downloadthreads` | `int` | `8` | 专辑为 Hi-Res Lossless 音质时的并行下载曲目数 |
| `max-memory-limit` | `int` | `0` | 内存上限配置项（`0` 表示不限制） |
| `txtDownloadThreads` | `int` | `1` | `.txt` 批量任务并发执行的链接数（未配置或 `<=0` 时自动设为 `5`） |

### 6. 封面与动态插图

| 配置项 | 类型 | 默认值 / 示例 | 详细说明 |
| :--- | :--- | :--- | :--- |
| `embed-cover` | `bool` | `true` | 是否将封面内嵌至音频/视频文件（M4A `covr` / FLAC `PICTURE`） |
| `cover-size` | `string` | `"2000x2000"` | 封面分辨率尺寸（替换 Apple Artwork URL 中的 `{w}x{h}`） |
| `cover-format` | `string` | `"jpg"` | 封面格式，可选 `"jpg"`、`"png"`、`"original"`（下载 `a5.mzstatic.com` 原始无压缩原图） |
| `save-artist-cover` | `bool` | `false` | 是否在歌手目录保存歌手头像 `folder.<ext>`（歌单自动跳过） |
| `save-animated-artwork` | `bool` | `false` | 是否调用 `ffmpeg` 下载动态封面 `square_animated_artwork.mp4` 与 `tall_animated_artwork.mp4` |
| `emby-animated-artwork` | `bool` | `false` | 开启 `save-animated-artwork` 时，额外调用 `ffmpeg` 将方形动态封面转为 `440px / 24fps` 的动态 GIF 并保存为 `folder.jpg` 供 Emby 展示 |

### 7. M3U8 获取与音视频规格偏好

| 配置项 | 类型 | 默认值 / 示例 | 详细说明 |
| :--- | :--- | :--- | :--- |
| `get-m3u8-from-device` | `bool` | `true` | 是否允许向 Wrapper `/m3u8` 查询设备端增强流 M3U8 |
| `get-m3u8-mode` | `string` | `"hires"` | 设备端 M3U8 查询策略：`"hires"`（仅对含 `hi-res-lossless` 标签或采样率低于专辑峰值的残血曲目查询，速度更快）；`"all"`（所有曲目强制向设备查询） |
| `aac-type` | `string` | `"aac-lc"` | `--aac` 模式下偏好的 AAC 类型，可选 `"aac-lc"`、`"aac"`、`"aac-binaural"`、`"aac-downmix"` |
| `alac-max` | `int` | `192000` | ALAC 允许下载的最高采样率（Hz），可选 `192000`、`96000`、`48000`、`44100` |
| `atmos-max` | `int` | `2768` | `--atmos` 模式下允许下载的最高码率标识，可选 `2768`（768kbps）、`2448`（448kbps） |
| `download-videos` | `bool` | `true` | 下载专辑或歌单时，是否一并下载其中包含的 MV（`false` 时自动跳过） |
| `mv-audio-type` | `string` | `"atmos"` | MV 音轨偏好，可选 `"atmos"`（优先杜比全景声）、`"ac3"`（杜比数字）、`"aac"`（立体声） |
| `mv-max` | `int` | `2160` | MV 最大视频分辨率高度，如 `2160`（4K）、`1080`（1080p）、`720`（720p） |

### 8. 路径限制与文件命名模板

| 配置项 | 类型 | 默认值 / 示例 | 详细说明 |
| :--- | :--- | :--- | :--- |
| `max-path-length` | `int` | `255` | 完整文件路径最大字节/字符长度（设 `0` 自动检测：Windows 默认 `255`，macOS/Linux 默认 `4096`）；超长时按「曲名 → 专辑目录 → 歌手目录」顺序自动安全截断 |
| `limit-max` | `int` | `200` | 单个名称字段（歌手名、专辑名、歌单名、曲名）最大字符数限制（Rune 计数） |
| `artist-folder-format` | `string` | `"{UrlArtistName}"` | 歌手目录命名模板（留空则不创建歌手层级目录） |
| `album-folder-format` | `string` | `"{AlbumName}_AM({AlbumId})"` | 专辑目录命名模板（多碟专辑自动在其下生成 `CD1`、`CD2`... 子目录） |
| `playlist-folder-format` | `string` | `"{PlaylistName}"` | 歌单目录命名模板 |
| `song-file-format` | `string` | `"{SongNumer}. {SongName}"` | 音频文件命名模板（不含扩展名） |
| `explicit-choice` | `string` | `"[E]"` | 脏标（Explicit）在 `{Tag}` 占位符中的显示文本 |
| `clean-choice` | `string` | `"[C]"` | 净化版（Clean）在 `{Tag}` 占位符中的显示文本 |
| `apple-master-choice` | `string` | `"[M]"` | Apple Digital Master 在 `{Tag}` 占位符中的显示文本 |
| `use-songinfo-for-playlist` | `bool` | `false` | 歌单内曲目元数据策略：`false` 写入歌单名/歌单序号；`true` 保留曲目原本所属专辑的专辑名、碟号与曲目号 |
| `dl-albumcover-for-playlist` | `bool` | `true` | 下载歌单时，是否为每首歌曲单独下载并内嵌其原始单曲/专辑封面 |

#### 可用命名占位符一览

| 适用范围 | 支持占位符 |
| :--- | :--- |
| `artist-folder-format` | `{ArtistName}`、`{UrlArtistName}`、`{ArtistId}` |
| `album-folder-format` | `{AlbumName}`、`{AlbumId}`、`{ArtistName}`、`{ReleaseDate}`、`{ReleaseYear}`、`{UPC}`、`{RecordLabel}`、`{Copyright}`、`{Quality}`、`{Codec}`、`{Tag}` |
| `playlist-folder-format` | `{PlaylistName}`、`{PlaylistId}`、`{Quality}`、`{Codec}`、`{Tag}` |
| `song-file-format` | `{SongId}`、`{SongNumer}`（两位补零）、`{SongName}`、`{DiscNumber}`、`{TrackNumber}`、`{Quality}`、`{Codec}`、`{Tag}` |

---

## 命令行参数与环境变量

### CLI 参数

| 参数 | 类型 | 默认值 | 说明 |
| :--- | :--- | :--- | :--- |
| `--config` | `string` | `config.yaml` | 指定自定义配置文件路径（如 `--config configs/cn.yaml`） |
| `--output` | `string` | `""` | 指定本次任务的唯一输出根目录 |
| `--atmos` | `bool` | `false` | 开启 Dolby Atmos 下载模式 |
| `--aac` | `bool` | `false` | 开启 AAC 下载模式 |
| `--select` | `bool` | `false` | 开启终端交互式选曲（支持逗号分隔与区间如 `1,3-5` 或 `all`） |
| `--song` | `bool` | `false` | 单曲模式，仅下载链接 `?i=<trackId>` 对应的单首曲目 |
| `--all-album` | `bool` | `false` | 歌手链接模式下直接全选下载该歌手全部专辑/MV，跳过交互确认 |
| `--debug` | `bool` | `false` | 调试模式，仅打印目标音轨所有可用流规格与码率表格，不执行下载 |
| `--alac-max` | `int` | 读取配置 | 覆盖配置文件中的 `alac-max` |
| `--atmos-max` | `int` | 读取配置 | 覆盖配置文件中的 `atmos-max` |
| `--aac-type` | `string` | 读取配置 | 覆盖配置文件中的 `aac-type` |
| `--mv-audio-type` | `string` | 读取配置 | 覆盖配置文件中的 `mv-audio-type` |
| `--mv-max` | `int` | 读取配置 | 覆盖配置文件中的 `mv-max` |
| `--tagging-threads` | `int` | `8` | 指定标签处理最大并发数 |
| `--json-output` | `bool` | `false` | 启用 JSON 行日志输出（供桌面端/管理器解析进度与状态） |
| `-r`, `--r` | `bool` | `false` | 交互输入 N佬 公益 API Key（或完整带鉴权 URL）</br>从兼容节点 `/status` 拉取可用区域并自动补全至 `config.yaml` |
| `go run main.go` | `string` | `""` |直接回车进入 TXT 模式 |

### 环境变量

| 环境变量 | 说明 |
| :--- | :--- |
| `WRAPPER_DEVICE_ID` | 全局默认 `device_id`（当 `config.yaml` 中 `device-id` 留空时生效） |
| `RINHA_PYTHON` | 指定 Rinha Worker 使用的 Python 解释器路径 |
| `RINHA_WORKER_SCRIPT` | 指定 `rinha_worker.py` 脚本路径 |
| `RINHA_DIR` | 指定 `rinha` Python 依赖包所在目录（供 `rinha_worker.py` 加入 `sys.path`） |

---

## 快速开始

```bash
# 1. 编译（也可以直接执行 go run main.go ...）
go build -o amdl .

# 2. (可选) 若使用 Rinha 密文派生模式，验证 Worker 与查找表加载
python3 rinha/rinha_worker.py --self-test

# 3. 拉取 N佬 节点同步区域到 config.yaml
./amdl -r
# or
./amdl --r

# 4. 交互模式（直接运行，按提示输入单个链接或 .txt 批量文件路径）
./amdl

# 5. 下载整张专辑（默认 ALAC 无损，或按 config.yaml 转为 FLAC）
./amdl "https://music.apple.com/us/album/..."

# 6. 下载单曲（/song/ 链接自动识别；/album/...?i= 链接配合 --song）
./amdl "https://music.apple.com/us/song/..."
./amdl --song "https://music.apple.com/us/album/...?i=123456789"

# 7. 下载 Dolby Atmos 全景声
./amdl --atmos "https://music.apple.com/us/album/..."

# 8. 交互式选曲下载
./amdl --select "https://music.apple.com/us/album/..."

# 9. 下载 4K MV / 电台 / 歌手全集（支持同时传入多个链接）
./amdl "https://music.apple.com/us/music-video/..."
./amdl "https://music.apple.com/us/station/..."
./amdl --all-album "https://music.apple.com/us/artist/..."
```

## 桌面端 GUI（Electron）

项目内置基于 Electron 的桌面端应用（`apple-music-desktop`），内嵌官方 Apple Music / Apple Music Classical 网页并直接调度本地 Go 下载器（`--json-output`）完成下载与进度渲染。

### UI 核心功能
- **双服务与国家区域切换**：底部任务栏支持输入任意国家区域代码（默认 `cn`）回车即时切换，并提供 `Music` / `Classical` 一键切换按钮；主窗口 Logo 旁自动注入「后退 / 前进 / 刷新」导航控件。
- **网页原生注入下载按钮**：
  - **专辑页**：自动注入主下载按钮，并展示专辑音质角标（`AAC` / `Lossless` / `Hi-Res` / `Atmos` / `Master` / `Spatial`）；检测到含 Atmos 轨时自动追加红色 `Atmos` 专属下载按钮。
  - **歌手 / 单曲 / 卡片 / MV**：支持歌手页一键全专辑下载（`--all-album`）、曲目列表单曲下载（`--song`），以及首页/列表封面与 MV 悬浮快捷下载按钮。
- **Ame 侧边栏与真无损检测**：进入专辑页时在左侧边栏注入 `Search Covers`、`Seed MusicBrainz` 与 **`检查曲目音质`**；点击后自动拉取每首曲目首段 16KB 校验真实 ALAC 头，在曲目行内展示全部音质规格及真实校验标记（`[REAL]`，内置 1 分钟防频控冷却）。
- **底部悬浮任务栏与独立下载队列**：
  - 支持直接粘贴任意 Apple Music URL 回车下载，任务自动去重排队；
  - 有任务运行时自动展开显示专辑完成数及单曲实时进度条（按解密中 / 下载中 / 已完成自动分组置顶排序），全部结束后自动折叠；
  - 支持打开独立「下载队列」窗口管理待下载任务，点击取消时自动终止对应 Go 进程组（Windows `taskkill /T`，macOS/Linux `SIGKILL`）。
- **配置文件自动托管**：启动时优先读取程序同目录的 `config.yaml`，不存在时回退至系统 `userData` 目录并从模板自动初始化；点击任务栏 `Config` 按钮可直接调用系统默认编辑器打开。

### 桌面端运行与打包

```bash
# 安装 Electron 依赖
npm install

# 开发模式启动（直接调用 go run main.go）
npm start

# 打包 macOS
npm run build:mac

# 打包 Windows (x64 NSIS 安装包)
npm run build:win
```

## Hiro 与管理器
```bash
# Hiro 项目
https://github.com/SyngUp/Hiro

# Hiro 管理器
https://github.com/sky8282/Hiro-manager
```
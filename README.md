English / [简体中文](./README-CN.md)

# Apple Music Downloader

A high-performance Apple Music all-media downloader with zero heavy external dependencies. Built in pure Go for concurrent HLS segment downloading.<br>Supports FairPlay / PlayReady / Widevine decryption, bit-exact ALAC frame repair, streaming ALAC → FLAC lossless transcoding, and global `sidx` index reconstruction for fMP4 audio.<br>Also features pure-Go 500ms audio-video interleaved defragmentation for 4K MVs to significantly improve remote playback startup speed.

> Aside from optional Animated Artwork and Emby GIF cover generation。</br>**the entire download, decryption, transcoding, and muxing workflow for audio, MVs, and stations does not depend on `mp4decrypt`, `MP4Box`, or `ffmpeg`**.

---

## Key Features

- **Full Media Type Support**: Albums, singles, playlists, artists (all albums / all MVs), Music Videos (up to 4K + Dolby Atmos / AC-3 / AAC), Apple Music Stations (on-demand/live episode streams & algorithmic track radios), and `.txt` batch tasks.
- **Audio Quality Support**: Hi-Res Lossless (up to 24-bit / 192kHz ALAC), Lossless ALAC, local pure-Go FLAC transcoding, Dolby Atmos (E-AC-3 JOC), and AAC (AAC-LC / AAC / Binaural / Downmix).
- **Multi-Account Global Scheduling & Failover**: Supports multi-region account configurations, automatic copyright pre-checks on startup, multi-port round-robin load balancing, automatic retries per account, and seamless failover to the next available account.
- **Full Backend Decryption Compatibility**: Natively supports **plaintext AES-128 Key (CBCS)**, **FairPlay Lite templates (`ctx` + `state`)**, **raw encrypted `contentKey`/`ckc` with a persistent Python Rinha Worker pool for offline key derivation**, as well as built-in pure-Go **PlayReady & Widevine CDMs** for MVs and Stations.
- **Audio Container Standard (Global fMP4 Index + Trailing `mfra` Removal)**: Enforces Apple iTunes standard `M4A ` brand headers, strips all per-fragment redundant boxes and trailing `mfra`, and rebuilds `mehd` plus a single global `sidx` index for instant HTTP Range startup and millisecond-accurate seeking.
- **Video Container Standard (Pure-Go Defragmentation + 500ms Interleaving)**: Losslessly restructures dual-track encrypted fMP4 streams into standard FastStart progressive MP4 (`moov` upfront), splits and interleaves audio/video chunks at 500ms intervals, includes built-in CC608 caption repair, and automatically switches to `co64` and multiple `mdat` boxes for files over 4GB.
- **Bit-Exact ALAC Repair**: Automatically restores missing 3-bit `ID_END` stop bits; uses a built-in pure-Go ALAC decoder to inspect every frame, automatically catches frames that trigger FFmpeg decoder bugs (`zmode == 1 && n == 65535`) or truncation anomalies, losslessly re-encodes them into universal Escape frames, and updates `maxFrameBytes`.
- **Lyrics & Official Translation Alignment**: Supports Apple Music official syllable-level TTML (`syllable-lyrics`) and line-level lyrics with multi-region fallback, Atmos `lyricOffset` spatial audio timing correction, dynamic-programming (DP) word-level alignment for official translations, background vocal (`x-bg` / `CP：`) separation, optional external lyrics API, and independent local/embedded format settings.
- **Metadata Enrichment**: Optional Qobuz API integration to automatically fetch album descriptions (appended to `©cmt` comments) and high-resolution PDF Booklets, plus customizable cover sizes and `aod`/`mvod` CDN IP override acceleration.

---

## Directory Structure

```text
.
├── config.yaml                  # Global configuration file
├── package.json                 # Electron desktop project config & macOS / Windows build scripts
├── main.js                      # Electron main process (windows/queue, config management, Go runner, real ALAC inspector)
├── preload.js                   # Electron preload bridge (exposes window.desktopApp IPC)
├── index.html                   # Floating taskbar (#taskbar) and standalone queue window (#queue) UI
├── renderer.js                  # Taskbar interaction controller & real-time per-track progress renderer
├── queue.js                     # Download queue window script
├── injector.js                  # Web page injector (download buttons, quality badges, Ame sidebar, nav controls)
├── rinha/                       # Lazy on-demand Python Rinha offline key derivation worker
├── internal/
│   ├── api/                     # Apple Music Catalog / Station / Next-Tracks API (with singleflight cache)
│   ├── core/                    # Global state, CLI flags, config loader, HTTP/1.1 shared media client & CDN override
│   ├── downloader/              # Core download orchestration (album/song/playlist/MV/station, pre-check, failover)
│   ├── lyrics/                  # TTML parsing, early-exit parallel fetch, Atmos offset correction & DP alignment
│   ├── media/                   # Audio pipeline, CBCS/Lite decryption, fast ALAC repair, concurrent FLAC decode, fMP4 sidx
│   ├── metadata/                # Timeout-protected artwork fetcher (in-memory/disk) & local lyrics writer
│   ├── mvmedia/                 # MV/Station HLS parsing, pure-Go PlayReady/Widevine CDM, worker decryption & 500ms defrag
│   ├── parser/                  # Apple Music URL regex recognition & Master M3U8 quality filtering
│   ├── qobuz/                   # Qobuz album description & PDF Booklet fetching
│   ├── structs/                 # API response & configuration struct definitions
│   ├── ui/                      # Multi-threaded progress bars (mpb/v8) & interactive terminal track selector
│   ├── utils/                   # Safe path truncation & common helper utilities
│   └── wrapper/                 # HTTP Wrapper client (multi-format, Key/M3U8 singleflight cache) & Rinha process pool
└── main.go                      # Go downloader entry point
```

---

## Download Workflow Details

### 1. Audio Download Workflow (Album / Song / Playlist / Artist)

```text
URL Parsing (parser)
  │
  ▼
Fetch Album/Playlist Metadata (api.GetMeta) & Match Primary / Lyrics Account
  │
  ├─► Save Artist Avatar (folder) & Album Cover (cover)
  ├─► [Optional] Fetch Qobuz Album Description & PDF Booklets (up to 3 retries)
  └─► [Optional] Download Square/Tall Animated Artwork & Emby GIF via ffmpeg
  │
  ▼
Concurrent Copyright Pre-Check (max 16 concurrent, 8s timeout per account)
  └─► Filter out unentitled/timed-out accounts to build the workingAccounts pool
  │
  ▼
Quality Probing & Tiered Track Dispatching
  ├─► Probe peak album sample rate (e.g., 24-bit/192.0kHz)
  ├─► Separate full-spec tracks from lower-spec tracks (highlighted in red in terminal UI)
  ├─► Prioritize full-spec tracks; asynchronously query Wrapper /m3u8 for lower-spec device M3U8s
  └─► Concurrently prefetch non-Hi-Res track keys in background (prefetchNonHiresKeys, 2–6 workers)
  │
  ▼
Multi-Threaded Semaphore Scheduling (independent hires / lossless / aac concurrency)
  │
  ├─► Fetch lyrics asynchronously (External API → Multi-Region Apple Music → Wrapper /lyrics)
  ├─► Fetch in parallel: Init segment + Prefetch Key (P000000000) + Track Key
  ├─► Dynamic ByteRange coalescing (<12MB: 1.5MB; 12–30MB: 2.5MB; ≥30MB: 3.75MB)
  ├─► Sliding-window concurrent segment download (window = max(4, concurrency×2), 4 retries w/ exponential backoff)
  ├─► Stream decryption + bit-exact ALAC repair / pure-Go streaming FLAC transcode + fMP4 index normalization
  └─► Write to temp file (*.tmp) → Patch global sidx (exact slot, first_offset=0) / duration / FLAC STREAMINFO → Atomic rename
```

- **Per-Track Account Failover**: Each track starts with its round-robin assigned account and retries up to 3 times (2s interval). If all attempts fail, it automatically switches to the next account in `workingAccounts` until all available accounts are exhausted.
- **Automatic Fallback for Missing Enhanced Streams**: If `enhancedHls` is empty (or `--aac --aac-type aac-lc` is explicitly specified), it automatically falls back to the `mvmedia` pipeline to fetch and decrypt 256kbps AAC-LC.

### 2. MV Download Workflow

1. Calls `GetMVInfoFromAdam` to fetch MV metadata and enriches it with album/playlist context to populate full tags (`stik=6`, `hdvd` `1`/`2`/`3` for 720p/1080p/4K, `codec`/`mixer`, `recordLabel`, `ISRC`/`UPC`, etc.).
2. Requests Apple's `webPlayback` API for the Master M3U8 (automatically falls back to Wrapper `/webplayback` if MUT is unset or direct requests fail).
3. `SelectBestMVTracks` selects the highest-bitrate video track within `mv-max` and the preferred audio track based on `mv-audio-type` (`atmos` → `ac3` → `aac`).
4. Concurrently initializes audio and video tracks: fetches each Media Playlist, `init` segment, and decryption key, then merges dual-track `moov` boxes via `MuxInit` (video `trackID=1`, audio `trackID=100`).
5. Merges and sorts all audio/video segments by `Start` timestamp, downloads via sliding window (up to 10 threads with pre-allocated buffers for 206 byte-ranges), performs decryption and CC608 caption repair concurrently inside download workers, and writes normalized `tfdt`/`mfhd`/`tfhd` fragments zero-copy to a temporary fMP4 file.
6. Runs pure-Go `DefragmentFile` (with per-track independent `posReader` read-ahead buffers to avoid seek thrashing) for **defragmentation + 500ms audio-video interleaving + `ilst` metadata and cover injection**; if an extreme edge case causes defragmentation to fail, it automatically falls back to writing a tagged fMP4 so the download is not lost.

### 3. Station Download Workflow

Automatically determines station type from `playParams.format`, `isLive`, and `streamingRadioSubType`:

- **On-Demand / Live Stations (Episode / Stream)**: Calls `/v1/play/assets` (falling back to Wrapper `/webplayback` and `/m3u8`), strips PlayReady PSSH and extracts the KID from Widevine PSSH, decrypts via Widevine (falling back to PlayReady), and defragments into a standard `M4A ` file tagged with `Episode` show and host metadata.
- **Algorithmic Track Stations (Tracks Station)**: If the active account has no local MUT, fetches one via Wrapper `/token`; calls `/v1/me/stations/next-tracks` to obtain queued tracks (automatically retries with `stationHash` if the native ID fails); looks up each track's parent album metadata to populate full tags, track numbers, and single artwork, then downloads via the standard lossless audio pipeline.

---

## Decryption Workflow & Backend Compatibility

### 1. Audio FairPlay Decryption (3 Backend Formats Supported)

All audio key requests are routed through `internal/wrapper.Client` with **singleflight concurrency deduplication**, a **2,000-entry in-memory cache**, **3-round multi-port polling backoff**, **automatic alternate ID retry from `/P<id>/` in `skdURI`**, and support for `http(s)://<token>@host:port` in `listen-port` (automatically converted to `Authorization: Bearer <token>`).

| Decryption Mode | Trigger / Wrapper `/key` Response Format | Execution Method |
| :--- | :--- | :--- |
| **0. Built-in Prefetch Key** | `skd://itunes.apple.com/P000000000/s1/e1` | **Zero network requests**. Directly matches built-in `prefetchKey` and `prefetchIV` for pure-Go AES-128-CBC (CBCS) decryption. |
| **1. Plaintext Key Mode (`cbcs`)** | JSON returns `aesKey` / `aes_key` / `key` / `contentKey` / `content_key` / `data` (16 bytes after decoding; supports 32-char Hex, `0x` prefix, Std/Raw/URL Base64) and optional `aesIv`/`aes_iv`/`iv`, `crypt`, `skip` | Pure-Go in-place CBCS decryption using the plaintext Key/IV; reads `ConstantIV` from the `init` segment's `tenc` box if IV is omitted; supports `senc` subsamples and `sbgp`/`sgpd` (`seig`) per-sample toggling. |
| **2. FairPlay Lite Template Mode (`lite`)** | JSON returns `ctx` and `state` (plus optional registers `rcx`/`rax`/`rdx`/`r9`/`rbp`) | Builds a Lite JSON template and invokes `github.com/AMDL-Web/amcore-go/fairplay` for local `DecryptSample` decryption with full `senc` and `seig` support. |
| **3. Encrypted CKC + Rinha Offline Derivation (`rinha`)** | JSON returns non-16-byte `contentKey` / `content_key` / `ckc` / `license` (Base64 or 904/936-char Hex) | Automatically resolves `device_id` and pipes to a persistent **8-slot Python `rinha_worker.py` process pool** to derive the 16-byte AES Key and IV offline, followed by local Go CBCS decryption. |

#### `device_id` Auto-Discovery Priority (Rinha Mode)
1. `/key` response headers: `X-Device-Id` / `Device-Id`
2. `/key` response JSON fields: `device_id` / `deviceId` / `deviceID` / `guid` / `did` / `deviceGuid` / `device_guid`
3. `device-id` in `config.yaml` or `WRAPPER_DEVICE_ID` environment variable
4. In-memory cache, or automatic extraction and caching from the Wrapper's `/token` endpoint

#### Persistent Rinha Worker Process Pool Mechanism
- Uses **lazy on-demand warmup**: spawns zero Python processes when using plaintext Key or FairPlay Lite backends; asynchronously warms up 8 persistent `rinha_worker.py` subprocesses and preloads white-box lookup tables (`_load_tables()`) on the first encrypted CKC derivation request.
- Caches derived `KEY1` per `device_id` inside each worker to avoid redundant identity key derivation.
- Enforces a 30-second per-request timeout; if a worker exits unexpectedly or returns a mismatched JSON ID, the slot is automatically killed, respawned, and retried.

#### Wrapper Backend HTTP Endpoint Contract

| Endpoint | Method | Query / Body | Purpose |
| :--- | :--- | :--- | :--- |
| `/status` | `GET` | None (`Authorization: Bearer <token>`) | Used by `-r` / `--r` to fetch available storefronts (`data.regions`) and append them into `config.yaml` |
| `/token` | `GET` | None | Fetches `music_token` (`media_user_token`/`mut`), `device_id`, `storefront`, and optional `developer_token` |
| `/m3u8` | `GET` | `?adamId=<id>` | Fetches device-side full enhanced M3U8 (supports JSON `m3u8`/`url`/`hlsUrl`/`streamUrl` or plain-text URL) |
| `/key` | `GET` | `?adamId=<id>&uri=<skdURI>` | Fetches audio decryption keys (supports all 3 formats above; compatible with `{"code":0,"data":...}` wrappers or flat JSON) |
| `/webplayback` | `GET` | `?adamId=<id>` | Proxies MV / Station `webPlayback` responses (fallback when MUT is missing or direct request fails) |
| `/license` | `POST` | `{"adamId","challenge","uri","drm-type"}` | Proxies MV / Station PlayReady (`pr`) / Widevine (`wv`) licenses |
| `/lyrics` | `GET` | `?adamId=<id>&language=<lang>&syllable=<0\|1>` | Lyrics fallback endpoint (supports raw TTML XML, Apple API JSON, or flat `ttml`/`lrc`) |

### 2. MV / Station DRM Decryption (PlayReady & Widevine)

- Built-in pure-Go **PlayReady CDM** and **Widevine CDM**.
- **MV Decryption Order**: Prioritizes PlayReady PSSH from `#EXT-X-KEY` (automatically extracts the 16-byte KID from FairPlay `skd://` and synthesizes a PlayReady Object WRMHeader if absent) to request a PlayReady license; automatically falls back to Widevine on failure.
- **Station Decryption Order**: `SanitizeRadioBuffer` overwrites PlayReady PSSH boxes to `free` and extracts the KID from Widevine PSSH; prioritizes Widevine licenses and falls back to PlayReady on failure.
- **License Routing**: Connects directly to official Apple license endpoints when a local MUT is available (automatically adapts `streaming` / `podcast` / `radio` / `acquireWebPlaybackLicense` protocols), falling back to Wrapper `/license` if MUT is missing or direct requests fail.

---

## Container Packaging & Media Repair

### 1. Audio: Preserving Global fMP4 `sidx` Index & Removing Trailing `mfra`

After downloading encrypted streams, `.m4a` files (ALAC / Atmos / AAC) undergo structural normalization **without sacrificing streaming playback or precise HTTP Range seeking**:

1. **Standard iTunes M4A Container Header (`ftyp`)**:
   - Forcefully rewrites `major_brand = "M4A "` (`minor_version = 1`) and `compatible_brands = ["M4A ", "mp42", "isom", "iso5", "iso6"]`, ensuring full compatibility across the Apple ecosystem, Navidrome, mpv, and FFmpeg.
2. **Encryption Stripping & Physical `stsd` `free` Box Removal**:
   - Overwrites `pssh`, `sinf`, `senc`, `saiz`, `saio`, and `sbgp`/`sgpd` (`seig`/`seam`) boxes to `free` in-place and restores `enca` to the original codec (`alac` / `ec-3` / `mp4a`). During `InjectMP4Tags`, **physically removes residual `free` boxes inside `stsd` sample entries** and updates parent box sizes so players reliably read the inner `alac` Magic Cookie (accurately displaying `24-bit / 96kHz`, `192kHz`, etc.), while deduplicating `stsd` entries post-strip and normalizing `tfhd` `sample_description_index` to `1`.
3. **Fragment Cleanup & Trailing `mfra` Removal**:
   - Actively drops per-fragment `styp`, local `sidx`, **trailing `mfra`**, `free`, `prft`, and `emsg` during streaming writes. Removing trailing `mfra` eliminates the need for players and media servers to issue an extra end-of-file HTTP Range request during initialization.
4. **Global Single `sidx` Index & Exact Duration Patching**:
   - Inserts a 64-bit `mehd` box inside `mvex` and reserves an exact `sidx` slot (`40 + 12 × segment_count` bytes) immediately following `moov` so `sidx` sits directly before the first `moof` (`first_offset = 0`, no intervening `free` box).
   - Before writing each `moof + mdat`, `NormalizeAndIndexMoofMdat` rewrites monotonically increasing `mfhd` sequence numbers, contiguous `tfdt` decode timestamps, and accurate `base_data_offset` / `data_offset`, recording exact fragment byte sizes and durations.
   - Once all segments are written:
     - Patches exact total durations in-place across `mvhd`, `mehd`, `tkhd`, and `mdhd`.
     - Writes a 64-bit Version 1 global `sidx` in-place right after `moov` (all fragments marked `SAP Type 1`); if the actual fragment count differs from the reserved slot, automatically performs an exact lossless rewrite and shifts all `moof` offsets accordingly.
5. **Bit-Exact ALAC Frame Repair**:
   - Restores missing 3-bit `ID_END` stop markers and clears trailing padding bits in-place.
   - Uses lightweight `ValidatePacketStrict` (skipping LPC prediction and stereo unmixing) to inspect every frame at minimal CPU cost, invoking full decoding and lossless Escape ALAC re-encoding only when encountering FFmpeg clamping edge cases (`zmode == 1 && n == 65535`) or bitstream truncation, while synchronously updating `trun` sample sizes, `mdat` length, and `maxFrameBytes` in the `alac` cookie.

### 2. Video (MV): Pure-Go Defragmentation + 500ms Audio-Video Interleaving

After decryption and muxing, `internal/mvmedia/defrag.go` converts MVs into standard progressive MP4 files:

1. **Standard Progressive Layout (FastStart)**:
   - Strips `mvex`, sets `ftyp` to `isom` / `iso4`, and outputs in `ftyp → moov → mdat` order with metadata and complete index tables (`stts`, `ctts` v1, `stsc`, `stsz`, `stss`, `stco`/`co64`, `edts`/`elst`) placed upfront.
2. **500ms Audio-Video Precision Interleaving**:
   - `defragSplitChunksForInterleave` splits long source fragments into sub-chunks of at most `500ms` according to each track's `timescale`.
   - `defragWriteOrder` uses 128-bit integer cross-multiplication (`bits.Mul64`) to globally interleave video and audio chunks chronologically into physically contiguous `mdat` data; during writing, each track maintains its own independent 1MB `posReader` read-ahead buffer to prevent cache thrashing across interleaved offsets, drastically reducing startup latency and stutter during local and remote streaming.
3. **Large File Safety**:
   - Automatically switches to 64-bit `co64` when offsets exceed safe `stco` limits; caps each `mdat` payload under 2GB and seamlessly splits ultra-high-bitrate 4K videos across multiple `mdat` boxes.

### 3. Local Pure-Go ALAC → FLAC Streaming Transcoding

When `alac-to-flac: true` is enabled (applies to ALAC only; Atmos and AAC remain `.m4a`):
- Download workers decode ALAC to PCM concurrently right after decryption, while the writer thread encodes FLAC frames sequentially and writes zero-copy directly to disk without intermediate files.
- Evaluates Independent / Left-Side / Right-Side / Mid-Side stereo decorrelation per frame (for ≤24-bit stereo) alongside 0–4 order Fixed predictors and adaptive Rice coding (up to 16 partitions) to select the most compact lossless representation.
- Writes complete Vorbis Comments (including `LYRICS`, `ISRC`, `UPC`, `LABEL`, `AUDIOLOCALE`, `ITUNESADVISORY`, etc.) and cover `PICTURE` blocks, then patches the exact audio PCM MD5 and `STREAMINFO` in-place upon stream completion.

---

## Configuration File (`config.yaml`) Reference

### 1. Accounts & Wrapper / Rinha Settings

| Option | Type | Default / Example | Description |
| :--- | :--- | :--- | :--- |
| `accounts` | `list` | Required (at least 1) | List of Apple Music accounts, each with the following 5 sub-fields: |
| ├ `name` | `string` | `"CN"` | Custom display name for terminal logs and error messages |
| ├ `storefront` | `string` | `"cn"` | Account region code (**must be lowercase**, e.g., `cn`, `us`, `jp`, `hk`, `tw`) |
| ├ `media-user-token` | `string` | `""` | Apple Music `Media-User-Token` (auto-fetched when empty and `get-account-from-device` is enabled) |
| ├ `authorization-token` | `string` | `""` | Reserved / fallback field (`DeveloperToken` is automatically fetched on startup or extracted from Wrapper) |
| └ `listen-port` | `string` | `"192.168.1.147:7001"` | HTTP Wrapper address for the account; supports port-only (`7001`), `host:port`, `http(s)://host:port`, or authenticated `http(s)://token@host:port` |
| `get-account-from-device` | `bool` | `true` | Automatically queries `/token` on each account's `listen-port` at startup to populate `media-user-token` and `DeveloperToken` (URLs containing `@` are skipped) |
| `device-id` | `string` | `""` | Manually specify `device_id` required for Rinha derivation; when empty, auto-extracted by priority from Wrapper headers/JSON/env or `/token` |
| `rinha-python` | `string` | `""` | Python interpreter path for `rinha_worker.py`; when empty, checks `RINHA_PYTHON`, `python3` (and `python` on Windows) |
| `rinha-worker-script` | `string` | `""` | Path to `rinha_worker.py`; when empty, checks `RINHA_WORKER_SCRIPT`, `./rinha_worker.py`, `./rinha/rinha_worker.py`, and the executable's directory |
| `global-decryption` | `bool` | `true` | **Global multi-region decryption switch**: `true` runs pre-checks and uses all entitled accounts in parallel round-robin; `false` only uses accounts matching the target URL's `storefront` |

### 2. Storage Paths, Transcoding & CDN Acceleration

| Option | Type | Default / Example | Description |
| :--- | :--- | :--- | :--- |
| `alac-save-folder` | `string` | `"./music"` | Root output directory for ALAC / FLAC / AAC / MV / Stations (can be overridden by `--output`) |
| `atmos-save-folder` | `string` | `"./music"` | Root output directory when `--atmos` is enabled |
| `alac-to-flac` | `bool` | `false` | Stream-transcode lossless ALAC to `.flac` using the pure-Go encoder (automatically ignored in Atmos/AAC modes) |
| `enable-cdn-override` | `bool` | `false` | Enable Apple CDN IP override (routes `aod.itunes.apple.com` and `mvod.itunes.apple.com` to specified IPs) |
| `cdn-ip` | `string` | `"17.253.117.201,"` | CDN IP setting. Format 1: single IP for both audio & video (e.g., `"17.253.117.201"`); Format 2: comma-separated `"audioIP,videoIP"` (leave either side blank to use system DNS) |

### 3. Qobuz Integration & Metadata Language

| Option | Type | Default / Example | Description |
| :--- | :--- | :--- | :--- |
| `qobuz-username` | `string` | `""` | Qobuz login email (leave empty to skip Qobuz; auth token is cached to `qobuz_token.json` after login) |
| `qobuz-password` | `string` | `""` | Qobuz login password for matching albums and fetching descriptions & PDF Booklets |
| `language` | `string` | `""` | Apple Music Catalog API `l` locale parameter (e.g., `"zh-Hans-CN"`, `"en-US"`, `"ja-JP"`; leave empty for storefront default) |
| `tag-itunes-id` | `bool` | `true` | iTunes ID tagging toggle |

### 4. Lyrics Settings

| Option | Type | Default / Example | Description |
| :--- | :--- | :--- | :--- |
| `default-lyric-storefront` | `string` | `"cn"` | Default fallback account storefront for fetching lyrics when no account matches the URL's storefront |
| `lyric-lang` | `string` | `"cn"` | Target language for lyrics and official translations (supports `cn`, `tw`, `hk`, `mo`, `jp`/`ja`, `kr`/`ko`, `en`, `de`, `fr`, `es`, `it`, `ru`, `br`/`pt`, `nl`, `se`, `tr`, `id`, `th`, `vn`, etc.; default `"cn"`) |
| `enable-translation` | `bool` | `true` | `true` retains Apple Music official translations and aligns word-level timestamps via DP; `false` outputs original lyrics only |
| `lyric-api` | `string` | `""` | Optional external lyrics API URL (e.g., `https://example.com/rest/ttml.view`, compatible with Subsonic JSON and plain TTML/LRC); when empty, connects directly to Apple Music and falls back to Wrapper `/lyrics` |
| `save-local-lyrics` | `bool` | `false` | Save standalone lyric files in the same directory as the audio files |
| `save-lyrics` | `list[string]` | `["ttml", "lrc"]` | Local lyric formats to save: `"ttml"` (enhanced word-timed `<mm:ss.cc>` format + translation block, falls back to LRC if unavailable) and `"lrc"` (standard line-level LRC) |
| `embed-lyrics-switch` | `bool` | `true` | Embed lyrics into audio tags (M4A `©lyr` / FLAC `LYRICS`) |
| `embed-lyrics` | `string` | `"ttml"` | Embedded lyrics format: `"ttml"` or `"lrc"` (automatically falls back to standard LRC if word-level timing is unavailable) |

### 5. Concurrency Threads & Buffer Parameters

| Option | Type | Default / Example | Description |
| :--- | :--- | :--- | :--- |
| `chunk_downloadthreads` | `int` | `8` | Concurrent segment download threads per track/MV (capped at 12 for audio, 10 for MV; recommended `4–12`) |
| `NetworkReadBufferKB` | `int` | `4096` | Per-connection socket read buffer size in KB for the HTTP/1.1 media client (capped at `256KB` to balance memory under high concurrency) |
| `BufferSizeKB` | `int` | `4096` | Disk write `bufio.Writer` buffer size in KB (audio mode minimum `256`, cap `8192`; defaults to `4096` if unset) |
| `aac_downloadthreads` | `int` | `8` | Parallel track download concurrency for AAC albums |
| `lossless_downloadthreads` | `int` | `8` | Parallel track download concurrency for standard Lossless albums |
| `hires_downloadthreads` | `int` | `8` | Parallel track download concurrency for Hi-Res Lossless albums |
| `max-memory-limit` | `int` | `0` | Memory limit configuration (`0` means unlimited) |
| `txtDownloadThreads` | `int` | `1` | Number of concurrent links processed in `.txt` batch mode (automatically set to `5` if unset or `<=0`) |

### 6. Cover & Animated Artwork

| Option | Type | Default / Example | Description |
| :--- | :--- | :--- | :--- |
| `embed-cover` | `bool` | `true` | Embed cover artwork into audio/video files (M4A `covr` / FLAC `PICTURE`) |
| `cover-size` | `string` | `"2000x2000"` | Cover resolution dimensions (replaces `{w}x{h}` in Apple Artwork URLs) |
| `cover-format` | `string` | `"jpg"` | Cover format: `"jpg"`, `"png"`, or `"original"` (downloads uncompressed original image from `a5.mzstatic.com`) |
| `save-artist-cover` | `bool` | `false` | Save artist avatar as `folder.<ext>` in the artist directory (automatically skipped for playlists) |
| `save-animated-artwork` | `bool` | `false` | Download animated covers `square_animated_artwork.mp4` and `tall_animated_artwork.mp4` via `ffmpeg` |
| `emby-animated-artwork` | `bool` | `false` | When `save-animated-artwork` is enabled, converts square animated artwork via `ffmpeg` into a `440px / 24fps` animated GIF saved as `folder.jpg` for Emby |

### 7. M3U8 Fetching & Audio/Video Format Preferences

| Option | Type | Default / Example | Description |
| :--- | :--- | :--- | :--- |
| `get-m3u8-from-device` | `bool` | `true` | Allow querying Wrapper `/m3u8` for device-side enhanced HLS manifests |
| `get-m3u8-mode` | `string` | `"hires"` | Device M3U8 query strategy: `"hires"` (queries only for tracks tagged `hi-res-lossless` or below the album's peak sample rate; faster) or `"all"` (forces device queries for all tracks) |
| `aac-type` | `string` | `"aac-lc"` | Preferred AAC variant in `--aac` mode: `"aac-lc"`, `"aac"`, `"aac-binaural"`, or `"aac-downmix"` |
| `alac-max` | `int` | `192000` | Maximum ALAC sample rate (Hz): `192000`, `96000`, `48000`, or `44100` |
| `atmos-max` | `int` | `2768` | Maximum bitrate identifier in `--atmos` mode: `2768` (768kbps) or `2448` (448kbps) |
| `download-videos` | `bool` | `true` | Whether to download embedded MVs when downloading albums or playlists (`false` skips them) |
| `mv-audio-type` | `string` | `"atmos"` | MV audio track preference: `"atmos"` (Dolby Atmos), `"ac3"` (Dolby Digital), or `"aac"` (Stereo) |
| `mv-max` | `int` | `2160` | Maximum MV video height in pixels (e.g., `2160` for 4K, `1080` for 1080p, `720` for 720p) |

### 8. Path Length Limits & File Naming Templates

| Option | Type | Default / Example | Description |
| :--- | :--- | :--- | :--- |
| `max-path-length` | `int` | `255` | Maximum full file path length (`0` auto-detects: `255` on Windows, `4096` on macOS/Linux); safely truncates in order: song name → album folder → artist folder |
| `limit-max` | `int` | `200` | Maximum character (rune) length for individual name fields (artist, album, playlist, song) |
| `artist-folder-format` | `string` | `"{UrlArtistName}"` | Artist folder naming template (leave empty to omit the artist folder level) |
| `album-folder-format` | `string` | `"{AlbumName}_AM({AlbumId})"` | Album folder naming template (multi-disc albums automatically create `CD1`, `CD2`, ... subdirectories) |
| `playlist-folder-format` | `string` | `"{PlaylistName}"` | Playlist folder naming template |
| `song-file-format` | `string` | `"{SongNumer}. {SongName}"` | Audio filename template (excluding extension) |
| `explicit-choice` | `string` | `"[E]"` | Display label for Explicit content in `{Tag}` |
| `clean-choice` | `string` | `"[C]"` | Display label for Clean content in `{Tag}` |
| `apple-master-choice` | `string` | `"[M]"` | Display label for Apple Digital Master in `{Tag}` |
| `use-songinfo-for-playlist` | `bool` | `false` | Playlist track metadata strategy: `false` writes playlist name/track index; `true` preserves each track's original album name, disc number, and track number |
| `dl-albumcover-for-playlist` | `bool` | `true` | Download and embed each track's individual original single/album cover when downloading playlists |

#### Available Naming Placeholders

| Scope | Supported Placeholders |
| :--- | :--- |
| `artist-folder-format` | `{ArtistName}`, `{UrlArtistName}`, `{ArtistId}` |
| `album-folder-format` | `{AlbumName}`, `{AlbumId}`, `{ArtistName}`, `{ReleaseDate}`, `{ReleaseYear}`, `{UPC}`, `{RecordLabel}`, `{Copyright}`, `{Quality}`, `{Codec}`, `{Tag}` |
| `playlist-folder-format` | `{PlaylistName}`, `{PlaylistId}`, `{Quality}`, `{Codec}`, `{Tag}` |
| `song-file-format` | `{SongId}`, `{SongNumer}` (2-digit zero-padded), `{SongName}`, `{DiscNumber}`, `{TrackNumber}`, `{Quality}`, `{Codec}`, `{Tag}` |

---

## CLI Flags & Environment Variables

### CLI Flags

| Flag | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `--config` | `string` | `config.yaml` | Specify a custom configuration file path (e.g., `--config configs/cn.yaml`) |
| `--output` | `string` | `""` | Specify the unique output root directory for this run |
| `--atmos` | `bool` | `false` | Enable Dolby Atmos download mode |
| `--aac` | `bool` | `false` | Enable AAC download mode |
| `--select` | `bool` | `false` | Enable interactive terminal track selection (supports comma-separated lists and ranges like `1,3-5`, or `all`) |
| `--song` | `bool` | `false` | Single-song mode; downloads only the track matching `?i=<trackId>` in an album URL |
| `--all-album` | `bool` | `false` | Automatically download all albums/MVs on an artist page, skipping interactive prompts |
| `--debug` | `bool` | `false` | Debug mode; prints all available stream formats and bitrate tables without downloading |
| `--alac-max` | `int` | From config | Override `alac-max` from the config file |
| `--atmos-max` | `int` | From config | Override `atmos-max` from the config file |
| `--aac-type` | `string` | From config | Override `aac-type` from the config file |
| `--mv-audio-type` | `string` | From config | Override `mv-audio-type` from the config file |
| `--mv-max` | `int` | From config | Override `mv-max` from the config file |
| `--tagging-threads` | `int` | `8` | Specify max concurrency for tagging operations |
| `--json-output` | `bool` | `false` | Enable JSON-line log output (for desktop apps / managers to parse progress and status) |
| -r, --r | bool | false | Interactively enter the N佬 Public API Key (or a full authenticated URL), fetch available regions from a compatible /status endpoint, and automatically append missing storefronts to config.yaml |
| `go run main.go` | `string` | `""` | Press Enter directly to enter interactive / TXT batch mode |

### Environment Variables

| Variable | Description |
| :--- | :--- |
| `WRAPPER_DEVICE_ID` | Global default `device_id` (takes effect when `device-id` in `config.yaml` is empty) |
| `RINHA_PYTHON` | Python interpreter path used by the Rinha Worker pool |
| `RINHA_WORKER_SCRIPT` | Path to the `rinha_worker.py` script |
| `RINHA_DIR` | Directory containing the `rinha` Python dependency package (added to `sys.path` by `rinha_worker.py`) |

---

## Quick Start

```bash
# 1. Build (or run directly via `go run main.go ...`)
go build -o amdl .

# 2. (Optional) Verify Rinha worker and lookup table loading if using encrypted CKC derivation
python3 rinha/rinha_worker.py --self-test

# 3. Sync available regions from a compatible node into config.yaml
./amdl -r
# or
./amdl --r

# 4. Interactive mode (run directly and enter a single URL or .txt batch file path)
./amdl

# 5. Download a full album (Lossless ALAC by default, or FLAC per config.yaml)
./amdl "https://music.apple.com/us/album/..."

# 6. Download a single track (/song/ URLs are auto-detected; pair /album/...?i= URLs with --song)
./amdl "https://music.apple.com/us/song/..."
./amdl --song "https://music.apple.com/us/album/...?i=123456789"

# 7. Download Dolby Atmos
./amdl --atmos "https://music.apple.com/us/album/..."

# 8. Interactive track selection
./amdl --select "https://music.apple.com/us/album/..."

# 9. Download 4K MV / Station / Full Artist Discography (multiple URLs supported)
./amdl "https://music.apple.com/us/music-video/..."
./amdl "https://music.apple.com/us/station/..."
./amdl --all-album "https://music.apple.com/us/artist/..."
```
## Desktop GUI (Electron)

An integrated Electron desktop application (`apple-music-desktop`) wraps the official Apple Music and Apple Music Classical web apps and drives the local Go downloader via `--json-output` with live progress visualization.

### Key UI Features
- **Dual-Service & Storefront Switching**: Enter any country storefront code (default `cn`) in the taskbar and press Enter to switch regions instantly, toggle between `Music` and `Classical` with one click, and use injected Back / Forward / Refresh navigation controls next to the top logo.
- **Native In-Page Download Buttons**:
  - **Album Pages**: Injects the primary download button along with audio trait badges (`AAC`, `Lossless`, `Hi-Res`, `Atmos`, `Master`, `Spatial`); automatically appends a red `Atmos` download button when Dolby Atmos is available.
  - **Artists / Tracks / Cards / MVs**: Supports one-click full artist discography download (`--all-album`), per-track download (`--song`), and quick download overlays on album/MV cards.
- **Ame Sidebar & Real ALAC Inspection**: Injects `Search Covers`, `Seed MusicBrainz`, and **Check Track Quality** (`检查曲目音质`) into the sidebar on album pages; fetches the first 16KB of each ALAC stream via Range request to verify real bit depth and sample rate (`[REAL]`, with a 1-minute cooldown).
- **Floating Taskbar & Standalone Queue Window**:
  - Paste any Apple Music URL into the taskbar input and press Enter to queue downloads with automatic duplicate detection;
  - Auto-expands on task start to display album progress and per-track bars (auto-sorted by decrypting → downloading → completed) and collapses when idle;
  - Includes a dedicated Queue window and full process-group termination on cancel (`taskkill /T` on Windows, `SIGKILL` on macOS/Linux).
- **Managed Configuration**: Automatically prioritizes `config.yaml` alongside the executable, falling back to the OS `userData` directory initialized from the template; click `Config` in the taskbar to open it directly.

### Running & Building the Desktop App

```bash
# Install Electron dependencies
npm install

# Run in development mode (spawns `go run main.go`)
npm start

# Package for macOS
npm run build:mac

# Package for Windows (x64 NSIS installer)
npm run build:win
```

## Hiro & Manager

```bash
# Hiro Project
https://github.com/SyngUp/Hiro

# Hiro Manager
https://github.com/sky8282/Hiro-manager
```
package metadata

import (
	"errors"
	"io"
	"main/internal/core"
	"main/internal/utils"
	"net/http"
	"os"
	"path/filepath"
	"regexp"
	"strings"
	"time"
)

var coverHTTPClient = &http.Client{
	Timeout: 30 * time.Second,
	Transport: &http.Transport{
		Proxy:               http.ProxyFromEnvironment,
		MaxIdleConns:        32,
		MaxIdleConnsPerHost: 16,
		IdleConnTimeout:     90 * time.Second,
	},
}

func resolveCoverURL(rawURL string) string {
	u := rawURL
	if core.Config.CoverFormat == "png" {
		re := regexp.MustCompile(`\{w\}x\{h\}`)
		parts := re.Split(u, 2)
		if len(parts) == 2 {
			u = parts[0] + "{w}x{h}" + strings.Replace(parts[1], ".jpg", ".png", 1)
		}
	}
	u = strings.Replace(u, "{w}x{h}", core.Config.CoverSize, 1)
	if core.Config.CoverFormat == "original" {
		u = strings.Replace(u, "is1-ssl.mzstatic.com/image/thumb", "a5.mzstatic.com/us/r1000/0", 1)
		if idx := strings.LastIndex(u, "/"); idx != -1 {
			u = u[:idx]
		}
	}
	return u
}

func FetchCoverBytes(rawURL string) ([]byte, error) {
	if strings.TrimSpace(rawURL) == "" {
		return nil, errors.New("cover url is empty")
	}
	req, err := http.NewRequest("GET", resolveCoverURL(rawURL), nil)
	if err != nil {
		return nil, err
	}
	req.Header.Set("User-Agent", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
	do, err := coverHTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer do.Body.Close()
	if do.StatusCode != http.StatusOK {
		return nil, errors.New(do.Status)
	}
	return io.ReadAll(do.Body)
}

func WriteCoverBytes(sanAlbumFolder, name string, rawURL string) (string, []byte, error) {
	if strings.TrimSpace(rawURL) == "" {
		return "", nil, errors.New("cover url is empty")
	}
	covPath := filepath.Join(sanAlbumFolder, name+"."+core.Config.CoverFormat)
	if core.Config.CoverFormat == "original" {
		parts := strings.Split(rawURL, "/")
		if len(parts) >= 2 {
			ext := parts[len(parts)-2]
			if idx := strings.LastIndex(ext, "."); idx != -1 {
				ext = ext[idx+1:]
				covPath = filepath.Join(sanAlbumFolder, name+"."+ext)
			}
		}
	}
	data, err := FetchCoverBytes(rawURL)
	if err != nil {
		return "", nil, err
	}
	exists, err := utils.FileExists(covPath)
	if err != nil {
		return "", nil, err
	}
	if exists {
		_ = os.Remove(covPath)
	}
	if err := os.WriteFile(covPath, data, 0644); err != nil {
		return "", nil, err
	}
	return covPath, data, nil
}

func WriteCover(sanAlbumFolder, name string, url string) (string, error) {
	covPath, _, err := WriteCoverBytes(sanAlbumFolder, name, url)
	return covPath, err
}

func WriteLyrics(sanAlbumFolder, filename string, lrc string) error {
	lyricspath := filepath.Join(sanAlbumFolder, filename)
	f, err := os.Create(lyricspath)
	if err != nil {
		return err
	}
	defer f.Close()
	_, err = f.WriteString(lrc)
	if err != nil {
		return err
	}
	return nil
}
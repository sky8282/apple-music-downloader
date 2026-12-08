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
)

func WriteCover(sanAlbumFolder, name string, url string) (string, error) {
	if strings.TrimSpace(url) == "" {
		return "", errors.New("cover url is empty")
	}
	covPath := filepath.Join(sanAlbumFolder, name+"."+core.Config.CoverFormat)
	if core.Config.CoverFormat == "original" {
		parts := strings.Split(url, "/")
		if len(parts) >= 2 {
			ext := parts[len(parts)-2]
			if idx := strings.LastIndex(ext, "."); idx != -1 {
				ext = ext[idx+1:]
				covPath = filepath.Join(sanAlbumFolder, name+"."+ext)
			}
		}
	}
	exists, err := utils.FileExists(covPath)
	if err != nil {
		return "", err
	}
	if exists {
		_ = os.Remove(covPath)
	}
	if core.Config.CoverFormat == "png" {
		re := regexp.MustCompile(`\{w\}x\{h\}`)
		parts := re.Split(url, 2)
		if len(parts) == 2 {
			url = parts[0] + "{w}x{h}" + strings.Replace(parts[1], ".jpg", ".png", 1)
		}
	}
	url = strings.Replace(url, "{w}x{h}", core.Config.CoverSize, 1)
	if core.Config.CoverFormat == "original" {
		url = strings.Replace(url, "is1-ssl.mzstatic.com/image/thumb", "a5.mzstatic.com/us/r1000/0", 1)
		if idx := strings.LastIndex(url, "/"); idx != -1 {
			url = url[:idx]
		}
	}
	req, err := http.NewRequest("GET", url, nil)
	if err != nil {
		return "", err
	}
	req.Header.Set("User-Agent", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
	do, err := http.DefaultClient.Do(req)
	if err != nil {
		return "", err
	}
	defer do.Body.Close()
	if do.StatusCode != http.StatusOK {
		return "", errors.New(do.Status)
	}
	f, err := os.Create(covPath)
	if err != nil {
		return "", err
	}
	defer f.Close()
	_, err = io.Copy(f, do.Body)
	if err != nil {
		return "", err
	}
	return covPath, nil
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
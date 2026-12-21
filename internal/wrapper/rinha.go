package wrapper

import (
	"bufio"
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"os"
	"os/exec"
	"path/filepath"
	"runtime"
	"strings"
	"sync"
	"sync/atomic"
	"time"
)

const (
	FixedKeyURI      = "skd://itunes.apple.com/P000000000/s1/e1"
	rinhaPoolSize    = 8
	rinhaCallTimeout = 30 * time.Second
)

type RinhaKeyResult struct {
	Mode       string `json:"mode"`
	Key        string `json:"key"`
	IV         string `json:"iv"`
	SkdURI     string `json:"skd_uri"`
	Selector   int    `json:"selector"`
	IsPrefetch bool   `json:"is_prefetch"`
}

type rinhaWorkerResp struct {
	ID         *uint64 `json:"id"`
	OK         bool    `json:"ok"`
	Mode       string  `json:"mode"`
	Key        string  `json:"key"`
	IV         string  `json:"iv"`
	SkdURI     string  `json:"skd_uri"`
	Selector   int     `json:"selector"`
	IsPrefetch bool    `json:"is_prefetch"`
	Error      string  `json:"error"`
}

type rinhaWorkerProc struct {
	cmd    *exec.Cmd
	stdin  io.WriteCloser
	stdout *bufio.Reader
}

func (p *rinhaWorkerProc) kill() {
	if p == nil {
		return
	}
	if p.stdin != nil {
		_ = p.stdin.Close()
	}
	if p.cmd != nil && p.cmd.Process != nil {
		_ = p.cmd.Process.Kill()
		_ = p.cmd.Wait()
	}
}

type rinhaSlot struct {
	mu   sync.Mutex
	proc *rinhaWorkerProc
}

type RinhaPool struct {
	pythonBin  string
	scriptPath string
	slots      []*rinhaSlot
	free       chan *rinhaSlot
	reqID      atomic.Uint64
	warmupOnce sync.Once
	closed     atomic.Bool
}

func NewRinhaPool(pythonBin, scriptPath string) *RinhaPool {
	slots := make([]*rinhaSlot, rinhaPoolSize)
	free := make(chan *rinhaSlot, rinhaPoolSize)
	for i := range slots {
		slots[i] = &rinhaSlot{}
		free <- slots[i]
	}
	return &RinhaPool{
		pythonBin:  strings.TrimSpace(pythonBin),
		scriptPath: strings.TrimSpace(scriptPath),
		slots:      slots,
		free:       free,
	}
}

func (p *RinhaPool) resolvePython() string {
	if p.pythonBin != "" {
		return p.pythonBin
	}
	if envPy := strings.TrimSpace(os.Getenv("RINHA_PYTHON")); envPy != "" {
		return envPy
	}
	if _, err := exec.LookPath("python3"); err == nil {
		return "python3"
	}
	if runtime.GOOS == "windows" {
		if _, err := exec.LookPath("python"); err == nil {
			return "python"
		}
	}
	return "python3"
}

func (p *RinhaPool) locateScript() (string, error) {
	candidates := make([]string, 0, 6)
	if p.scriptPath != "" {
		candidates = append(candidates, p.scriptPath)
	}
	if envPath := strings.TrimSpace(os.Getenv("RINHA_WORKER_SCRIPT")); envPath != "" {
		candidates = append(candidates, envPath)
	}
	candidates = append(candidates, "rinha_worker.py", filepath.Join("rinha", "rinha_worker.py"))
	if exe, err := os.Executable(); err == nil {
		exeDir := filepath.Dir(exe)
		candidates = append(candidates,
			filepath.Join(exeDir, "rinha_worker.py"),
			filepath.Join(exeDir, "rinha", "rinha_worker.py"),
		)
	}
	for _, c := range candidates {
		if st, err := os.Stat(c); err == nil && !st.IsDir() {
			return c, nil
		}
	}
	return "", errors.New("找不到 rinha_worker.py（已检查 ./rinha_worker.py、./rinha/rinha_worker.py 及程序所在目录）")
}

func (p *RinhaPool) spawnWorker() (*rinhaWorkerProc, error) {
	script, err := p.locateScript()
	if err != nil {
		return nil, err
	}
	py := p.resolvePython()

	cmd := exec.Command(py, script)
	cmd.Stderr = io.Discard
	stdin, err := cmd.StdinPipe()
	if err != nil {
		return nil, fmt.Errorf("获取 rinha_worker stdin 失败: %w", err)
	}
	stdout, err := cmd.StdoutPipe()
	if err != nil {
		_ = stdin.Close()
		return nil, fmt.Errorf("获取 rinha_worker stdout 失败: %w", err)
	}
	if err := cmd.Start(); err != nil {
		_ = stdin.Close()
		return nil, fmt.Errorf("启动 %s 失败: %w", script, err)
	}
	return &rinhaWorkerProc{
		cmd:    cmd,
		stdin:  stdin,
		stdout: bufio.NewReaderSize(stdout, 64*1024),
	}, nil
}

func (p *RinhaPool) roundtrip(ctx context.Context, proc *rinhaWorkerProc, payload []byte) (string, error) {
	if _, err := proc.stdin.Write(payload); err != nil {
		return "", fmt.Errorf("写入 rinha_worker 失败: %w", err)
	}
	if _, err := proc.stdin.Write([]byte("\n")); err != nil {
		return "", fmt.Errorf("写入换行失败: %w", err)
	}

	type readRes struct {
		line string
		err  error
	}
	ch := make(chan readRes, 1)
	go func() {
		line, err := proc.stdout.ReadString('\n')
		ch <- readRes{line: line, err: err}
	}()

	timer := time.NewTimer(rinhaCallTimeout)
	defer timer.Stop()

	select {
	case res := <-ch:
		if res.err != nil {
			if errors.Is(res.err, io.EOF) && strings.TrimSpace(res.line) == "" {
				return "", errors.New("rinha_worker 已退出 (EOF)")
			}
			if strings.TrimSpace(res.line) != "" {
				return res.line, nil
			}
			return "", fmt.Errorf("读取 rinha_worker 失败: %w", res.err)
		}
		return res.line, nil
	case <-timer.C:
		proc.kill()
		return "", errors.New("rinha_worker 响应超时")
	case <-ctx.Done():
		proc.kill()
		return "", ctx.Err()
	}
}

func (p *RinhaPool) DeriveKey(ctx context.Context, contentKey, deviceID, skdURI string) (*RinhaKeyResult, error) {
	id := p.reqID.Add(1)
	reqPayload, err := json.Marshal(map[string]any{
		"id":          id,
		"content_key": contentKey,
		"device_id":   deviceID,
		"skd_uri":     skdURI,
	})
	if err != nil {
		return nil, err
	}

	var slot *rinhaSlot
	select {
	case slot = <-p.free:
	case <-ctx.Done():
		return nil, ctx.Err()
	}
	defer func() {
		p.free <- slot
	}()
	p.warmupOnce.Do(func() {
		go p.Warmup(context.Background())
	})
	slot.mu.Lock()
	defer slot.mu.Unlock()

	for attempt := 0; attempt < 2; attempt++ {
		if slot.proc == nil {
			proc, err := p.spawnWorker()
			if err != nil {
				return nil, err
			}
			slot.proc = proc
		}
		line, err := p.roundtrip(ctx, slot.proc, reqPayload)
		if err != nil {
			slot.proc.kill()
			slot.proc = nil
			if attempt == 0 && ctx.Err() == nil {
				continue
			}
			return nil, err
		}

		var resp rinhaWorkerResp
		if err := json.Unmarshal([]byte(strings.TrimSpace(line)), &resp); err != nil {
			slot.proc.kill()
			slot.proc = nil
			if attempt == 0 {
				continue
			}
			return nil, fmt.Errorf("解析 rinha_worker 返回失败: %w (raw=%s)", err, strings.TrimSpace(line))
		}
		if resp.ID == nil || *resp.ID != id {
			slot.proc.kill()
			slot.proc = nil
			if attempt == 0 {
				continue
			}
			return nil, errors.New("rinha_worker 响应 id 不匹配")
		}
		if !resp.OK {
			msg := resp.Error
			if msg == "" {
				msg = "rinha 派生密钥失败"
			}
			return nil, errors.New(msg)
		}
		mode := resp.Mode
		if mode == "" {
			mode = "cbcs"
		}
		outURI := resp.SkdURI
		if outURI == "" {
			outURI = skdURI
		}
		return &RinhaKeyResult{
			Mode:       mode,
			Key:        resp.Key,
			IV:         resp.IV,
			SkdURI:     outURI,
			Selector:   resp.Selector,
			IsPrefetch: resp.IsPrefetch,
		}, nil
	}
	return nil, errors.New("rinha_worker 调用失败")
}

func (p *RinhaPool) Warmup(ctx context.Context) {
	pingPayload, _ := json.Marshal(map[string]any{"id": 0, "op": "ping"})
	var wg sync.WaitGroup
	for i := 0; i < len(p.slots); i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			var s *rinhaSlot
			select {
			case s = <-p.free:
			case <-ctx.Done():
				return
			}
			defer func() {
				p.free <- s
			}()
			s.mu.Lock()
			defer s.mu.Unlock()
			if p.closed.Load() || s.proc != nil {
				return
			}
			proc, err := p.spawnWorker()
			if err != nil {
				return
			}
			if _, err := p.roundtrip(ctx, proc, pingPayload); err == nil {
				s.proc = proc
			} else {
				proc.kill()
			}
		}()
	}
	wg.Wait()
}

func (p *RinhaPool) Close() {
	p.closed.Store(true)
	for _, slot := range p.slots {
		slot.mu.Lock()
		if slot.proc != nil {
			slot.proc.kill()
			slot.proc = nil
		}
		slot.mu.Unlock()
	}
}
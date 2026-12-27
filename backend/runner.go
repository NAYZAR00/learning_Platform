package main

import (
	"bytes"
	"context"
	"crypto/rand"
	"encoding/hex"
	"encoding/json"
	"errors"
	"fmt"
	"log"
	"os/exec"
	"strings"
	"time"
)

// Learner code never runs in this process. Each run gets a throwaway Docker
// container (image built from runner/) with no network, a read-only root,
// an unprivileged user, no capabilities and memory, CPU and process limits.
// The container's run.py executes the code and the tests and prints JSON.

const RunnerImage = "academy-runner:2"

var (
	ErrRunnerOff  = errors.New("code runner unavailable")
	ErrRunnerBusy = errors.New("code runner busy")
)

type RunJob struct {
	Code        string  `json:"code"`
	Tests       string  `json:"tests"`
	Stdin       string  `json:"stdin,omitempty"` // what input() reads on the main run
	VisibleOnly bool    `json:"visible_only"`
	TimeLimit   float64 `json:"time_limit"` // seconds, inside the container
}

type TestResult struct {
	Name   string  `json:"name"`
	OK     bool    `json:"ok"`
	Hidden bool    `json:"hidden"`
	Msg    string  `json:"msg"`
	Ms     float64 `json:"ms"`
}

type RunResult struct {
	Results []TestResult `json:"results"`
	Output  string       `json:"output"`
	Error   string       `json:"error"`
	Ms      float64      `json:"ms"`      // code and tests, measured inside
	CodeMs  float64      `json:"code_ms"` // the learner's code alone
}

// Passed counts passing tests; OK means every test passed and nothing crashed.
func (r RunResult) Passed() (passed, total int) {
	for _, t := range r.Results {
		if t.OK {
			passed++
		}
	}
	return passed, len(r.Results)
}

func (r RunResult) OK() bool {
	p, t := r.Passed()
	return r.Error == "" && t > 0 && p == t
}

type CodeRunner interface {
	Run(ctx context.Context, job RunJob) (RunResult, error)
}

type dockerRunner struct {
	image string
	slots chan struct{}
}

// newDockerRunner returns nil when Docker or the image is missing, so the
// server can say so instead of running code anywhere else.
func newDockerRunner() CodeRunner {
	cx, cancel := context.WithTimeout(context.Background(), 10*time.Second)
	defer cancel()
	if err := exec.CommandContext(cx, "docker", "image", "inspect", "--format", "{{.Id}}", RunnerImage).Run(); err != nil {
		log.Printf("coding practice: no %s image (%v). Build it with: docker build -t %s runner", RunnerImage, err, RunnerImage)
		return nil
	}
	return &dockerRunner{image: RunnerImage, slots: make(chan struct{}, 3)}
}

var sandboxFlags = []string{
	"--rm", "-i",
	"--network", "none",
	"--read-only",
	"--tmpfs", "/tmp:rw,nosuid,nodev,size=16m,mode=1777",
	"--memory", "256m", "--memory-swap", "256m",
	"--cpus", "1",
	"--pids-limit", "64",
	"--cap-drop", "ALL",
	"--security-opt", "no-new-privileges",
	"--user", "65534:65534",
	"--ulimit", "fsize=16777216",
	"--log-driver", "none",
}

func (d *dockerRunner) Run(ctx context.Context, job RunJob) (RunResult, error) {
	select {
	case d.slots <- struct{}{}:
		defer func() { <-d.slots }()
	case <-time.After(20 * time.Second):
		return RunResult{}, ErrRunnerBusy
	case <-ctx.Done():
		return RunResult{}, ctx.Err()
	}
	if job.TimeLimit <= 0 {
		job.TimeLimit = 5
	}
	input, err := json.Marshal(job)
	if err != nil {
		return RunResult{}, err
	}
	b := make([]byte, 8)
	_, _ = rand.Read(b)
	name := "academy-run-" + hex.EncodeToString(b)

	// Container start-up and imports come on top of the code's own limit.
	cx, cancel := context.WithTimeout(ctx, time.Duration(job.TimeLimit*float64(time.Second))+15*time.Second)
	defer cancel()
	args := append([]string{"run", "--name", name}, sandboxFlags...)
	cmd := exec.CommandContext(cx, "docker", append(args, d.image)...)
	cmd.Cancel = func() error {
		_ = exec.Command("docker", "rm", "-f", name).Run()
		return cmd.Process.Kill()
	}
	cmd.WaitDelay = 5 * time.Second
	cmd.Stdin = bytes.NewReader(input)
	var stdout, stderr limitedBuffer
	stdout.max, stderr.max = 1<<20, 8<<10
	cmd.Stdout, cmd.Stderr = &stdout, &stderr
	runErr := cmd.Run()

	if cx.Err() != nil {
		return RunResult{Error: fmt.Sprintf("Time limit exceeded: your code ran for more than %g seconds and was stopped.", job.TimeLimit)}, nil
	}
	var res RunResult
	if line := lastLine(stdout.String()); line != "" && json.Unmarshal([]byte(line), &res) == nil {
		return res, nil
	}
	var exit *exec.ExitError
	if errors.As(runErr, &exit) && exit.ExitCode() == 137 {
		return RunResult{Error: "Memory limit exceeded: your code used more than 256 MB and was stopped."}, nil
	}
	if errors.As(runErr, &exit) && exit.ExitCode() == 125 {
		log.Printf("runner: docker failed: %s", strings.TrimSpace(stderr.String()))
		return RunResult{}, ErrRunnerOff
	}
	log.Printf("runner: no result (err %v): %s", runErr, strings.TrimSpace(stderr.String()))
	return RunResult{Error: "Your code stopped the test runner before it could report (for example with os._exit). Remove that and try again."}, nil
}

func lastLine(s string) string {
	s = strings.TrimRight(s, "\n")
	if i := strings.LastIndexByte(s, '\n'); i >= 0 {
		return s[i+1:]
	}
	return s
}

// limitedBuffer keeps the first max bytes and drops the rest.
type limitedBuffer struct {
	bytes.Buffer
	max int
}

func (b *limitedBuffer) Write(p []byte) (int, error) {
	if room := b.max - b.Len(); room > 0 {
		if len(p) > room {
			b.Buffer.Write(p[:room])
		} else {
			b.Buffer.Write(p)
		}
	}
	return len(p), nil
}

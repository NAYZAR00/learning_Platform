"""Runs one submission inside the sandbox container.

Reads {"code", "tests", "visible_only", "time_limit"} as JSON on stdin and
writes one JSON result to the original stdout. Everything the learner's code
prints goes to a file instead, so it can't mix with the result.
"""
import contextlib, io, json, math, os, signal, sys, time, traceback

job = json.loads(sys.stdin.read())
MAIN_PID = os.getpid()
result_fd = os.dup(1)
out_path = "/tmp/out.txt"
fd = os.open(out_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
os.dup2(fd, 1)
os.dup2(fd, 2)
sys.stdout = io.TextIOWrapper(os.fdopen(1, "wb", 0), write_through=True)
sys.stderr = sys.stdout

class TimeLimit(BaseException):
    pass

def _alarm(*_):
    raise TimeLimit()

signal.signal(signal.SIGALRM, _alarm)

results = []
VISIBLE_ONLY = bool(job.get("visible_only"))

import builtins

def _input(prompt=""):
    """input() as a terminal shows it: the prompt, then the typed answer and a new line."""
    sys.stdout.write(str(prompt))
    line = sys.stdin.readline()
    if not line:
        raise EOFError("EOF when reading a line")
    line = line.removesuffix("\n")
    sys.stdout.write(line + "\n")
    return line

builtins.input = _input

def _same(got, expected, tol=1e-6):
    if hasattr(got, "tolist") and not isinstance(got, (str, bytes)):
        got = got.tolist()
    if hasattr(expected, "tolist") and not isinstance(expected, (str, bytes)):
        expected = expected.tolist()
    if isinstance(got, bool) or isinstance(expected, bool) or got is None or expected is None:
        return got == expected
    if isinstance(got, (int, float)) and isinstance(expected, (int, float)):
        return math.isclose(got, expected, rel_tol=tol, abs_tol=tol)
    if isinstance(got, (list, tuple)) and isinstance(expected, (list, tuple)):
        return len(got) == len(expected) and all(_same(g, e, tol) for g, e in zip(got, expected))
    if isinstance(got, dict) and isinstance(expected, dict):
        return got.keys() == expected.keys() and all(_same(got[k], expected[k], tol) for k in got)
    return got == expected

def _short(v):
    s = repr(v.tolist() if hasattr(v, "tolist") else v)
    return s if len(s) < 300 else s[:300] + "…"

def _record(name, hidden, ok, msg, ms):
    if hidden and not ok:
        msg = "this hidden test failed" + (" (too slow)" if "too slow" in msg else "")
    results.append({"name": "hidden test" if hidden else name, "ok": bool(ok), "hidden": hidden, "msg": msg, "ms": round(ms, 2)})

def check(name, fn, expected, hidden=False, max_ms=None):
    """fn() must return expected; max_ms also sets a time budget."""
    if hidden and VISIBLE_ONLY:
        return
    t = time.perf_counter()
    try:
        got = fn()
        ms = (time.perf_counter() - t) * 1000
        ok = _same(got, expected)
        msg = "" if ok else f"expected {_short(expected)}, got {_short(got)}"
        if ok and max_ms is not None and ms > max_ms:
            ok, msg = False, f"right answer, but too slow: {ms:.0f} ms (budget {max_ms} ms)"
    except TimeLimit:
        raise
    except Exception as e:
        ms = (time.perf_counter() - t) * 1000
        ok, msg = False, f"{type(e).__name__}: {e}"
    _record(name, hidden, ok, msg, ms)

def check_raises(name, fn, exc, hidden=False):
    if hidden and VISIBLE_ONLY:
        return
    t = time.perf_counter()
    try:
        fn()
        ok, msg = False, f"expected {exc.__name__} to be raised"
    except TimeLimit:
        raise
    except exc:
        ok, msg = True, ""
    except Exception as e:
        ok, msg = False, f"expected {exc.__name__}, got {type(e).__name__}: {e}"
    _record(name, hidden, ok, msg, (time.perf_counter() - t) * 1000)

def printed():
    """Everything the learner's program printed so far, without the final newline."""
    sys.stdout.flush()
    with open(out_path, encoding="utf-8", errors="replace") as f:
        return f.read().removesuffix("\n")

def printed_lines():
    return printed().split("\n") if printed() else []

def output_of(fn, *args, **kw):
    """What fn(*args) prints, stripped."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        fn(*args, **kw)
    return buf.getvalue().strip()

def run_program(stdin=""):
    """Runs the learner's whole program again with this typed input; returns what it printed.
    input() prompts and the typed answers appear in the output, as in a terminal."""
    buf = io.StringIO()
    old_in = sys.stdin
    sys.stdin = io.StringIO(stdin)
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(job["code"], "<solution>", "exec"), {"__name__": "__main__"})
    finally:
        sys.stdin = old_in
    return buf.getvalue().removesuffix("\n")

def _where(tb):
    # The last frame inside the learner's code, as "line N".
    line = None
    for f in traceback.extract_tb(tb):
        if f.filename == "<solution>":
            line = f.lineno
    return f" (line {line})" if line else ""

error = ""
start = time.perf_counter()
code_ms = 0.0
env = {"__name__": "__main__"}
sys.stdin = io.StringIO(job.get("stdin") or "")
signal.setitimer(signal.ITIMER_REAL, float(job.get("time_limit", 5)))
try:
    try:
        exec(compile(job["code"], "<solution>", "exec"), env)
        code_ms = (time.perf_counter() - start) * 1000
    except SyntaxError as e:
        error = f"SyntaxError: {e.msg} (line {e.lineno})"
    except TimeLimit:
        raise
    except EOFError as e:
        error = f"EOFError: input() found no more typed input{_where(e.__traceback__)}. Your program asks for more input than the example gives."
    except BaseException as e:  # SystemExit, KeyboardInterrupt too
        error = f"{type(e).__name__}: {e}{_where(e.__traceback__)}"
    if not error and job.get("tests"):
        env.update(check=check, check_raises=check_raises, output_of=output_of, printed=printed,
                   printed_lines=printed_lines, run_program=run_program, _SOURCE=job["code"], _OUTPUT=printed() + "\n")
        try:
            exec(compile(job["tests"], "<tests>", "exec"), env)
        except TimeLimit:
            raise
        except BaseException as e:
            error = f"The tests couldn't run: {type(e).__name__}: {e}"
except TimeLimit:
    error = f"Time limit exceeded: your code ran for more than {job.get('time_limit', 5)} seconds. Look for a loop that never ends."
finally:
    signal.setitimer(signal.ITIMER_REAL, 0)
total_ms = (time.perf_counter() - start) * 1000

if os.getpid() != MAIN_PID:  # a child the learner's code forked
    os._exit(0)
sys.stdout.flush()
try:
    with open(out_path, "rb") as f:
        printed = f.read(20001).decode("utf-8", "replace")
except OSError:
    printed = ""
if len(printed) > 20000:
    printed = printed[:20000] + "\n… (output cut at 20,000 characters)"

os.write(result_fd, b"\n" + json.dumps({
    "results": results, "output": printed, "error": error,
    "ms": round(total_ms, 2), "code_ms": round(code_ms, 2),
}).encode() + b"\n")
os._exit(0)

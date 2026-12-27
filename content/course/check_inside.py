"""Runs inside the sandbox image (python 3.12, no network). Reads a JSON list of
jobs on stdin and prints a JSON list of results.
  {"kind": "exec", "code", "stdin"} -> {"out", "err", "exc", "line"}
  {"kind": "job", "job": {...run.py job...}} -> run.py's result"""
import json, re, subprocess, sys, tempfile

ECHO = "import builtins as _b, sys as _s\ndef _input(p=''):\n    _s.stdout.write(str(p)); l = _s.stdin.readline()\n    if not l: raise EOFError('EOF when reading a line')\n    l = l.removesuffix('\\n'); _s.stdout.write(l + '\\n'); return l\n_b.input = _input\n"
jobs = json.loads(sys.stdin.read())
# Each job gets its own empty folder, as each submission gets a fresh sandbox on the server.
out = []
for j in jobs:
    if j["kind"] == "exec":
        code = j["code"]
        if "stdin" in j:  # typed input is echoed, as in a terminal (and in the runner)
            code = ECHO + code
        p = subprocess.run([sys.executable, "-I", "-c", code], input=j.get("stdin", ""), capture_output=True, text=True, timeout=20, cwd=tempfile.mkdtemp(dir="/tmp"))
        err = p.stderr.strip()
        exc = line = None
        if p.returncode:
            last = err.splitlines()[-1] if err else ""
            exc = last.split(":")[0].strip()
            nums = re.findall(r'File "<string>", line (\d+)', err)
            line = int(nums[-1]) if nums else None
        out.append({"out": p.stdout, "err": err, "exc": exc, "line": line})
    else:
        p = subprocess.run([sys.executable, "-I", "-X", "utf8", "-B", "/runner/run.py"], input=json.dumps(j["job"]),
                           capture_output=True, text=True, timeout=60, cwd=tempfile.mkdtemp(dir="/tmp"))
        lines = p.stdout.strip().splitlines()
        out.append(json.loads(lines[-1]) if lines else {"error": "no result: " + p.stderr[-300:], "results": []})
print(json.dumps(out))

"""Runs code in the sandbox image, the way the server does. Used by the verify_*.py checkers."""
import json, subprocess

IMAGE = "academy-runner:2"
FLAGS = ["--rm", "-i", "--network", "none", "--read-only", "--tmpfs", "/tmp:rw,size=16m,mode=1777",
         "--memory", "256m", "--memory-swap", "256m", "--cpus", "1", "--pids-limit", "64",
         "--cap-drop", "ALL", "--security-opt", "no-new-privileges", "--user", "65534:65534"]


def tests_code(c):
    lines = [c.get("setup", ""), c.get("hidden_setup", "")]
    for t in c["tests"]:
        if "raises" in t:
            lines.append(f"check_raises({t['name']!r}, lambda: {t['call']}, {t['raises']}, hidden={t['hidden']})")
        else:
            lines.append(f"check({t['name']!r}, lambda: {t['call']}, {t['expected']}, hidden={t['hidden']}, max_ms={t['max_ms']})")
    return "\n".join(lines) + "\n"


def run(code, tests, visible_only, limit):
    job = {"code": code, "tests": tests, "visible_only": visible_only, "time_limit": limit}
    p = subprocess.run(["docker", "run", *FLAGS, IMAGE], input=json.dumps(job), capture_output=True, text=True, timeout=120)
    line = p.stdout.strip().splitlines()[-1] if p.stdout.strip() else ""
    return json.loads(line) if line else {"error": f"exit {p.returncode}: {p.stderr[-300:]}", "results": []}


def ok(r):
    return not r["error"] and r["results"] and all(t["ok"] for t in r["results"])

"""Checks the real-world projects in the sandbox image and writes
backend/data/projects.json.

Usage: python3 -I content/verify_projects.py <project root>
Every reference solution must pass all tests; every starter must fail.
"""
import json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

root = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(root / "content"))
from projects import P  # noqa: E402
from sandbox import ok, run, tests_code  # noqa: E402

XP = {"easy": 40, "medium": 60, "hard": 100}
FACTS = ["text", "area", "hours", "needs", "objectives", "features", "steps", "expected", "testing", "assessment"]


def check(p):
    tc, limit, out = tests_code(p), p.get("time_limit", 5), []
    full = run(p["solution"], tc, False, limit)
    if not ok(full):
        out.append(f"{p['id']}: solution fails: {full['error']} {[t for t in full['results'] if not t['ok']]}")
    if not ok(run(p["solution"], tc, True, limit)):
        out.append(f"{p['id']}: solution fails the sample tests")
    starter = run(p["starter"], tc, False, limit)
    if any(t["ok"] for t in starter["results"]):
        out.append(f"{p['id']}: the starter passes {[t['name'] for t in starter['results'] if t['ok']]}")
    if len(p["hints"]) != 3:
        out.append(f"{p['id']}: needs 3 hints")
    print(f"{p['id']:15} {len(full['results'])} tests, {full.get('ms', 0):.0f} ms")
    return out


with ThreadPoolExecutor(3) as pool:
    problems = sum(pool.map(check, P), [])
if problems:
    sys.exit("\nPROBLEMS:\n" + "\n".join(problems))

out = [{
    "id": p["id"], "title": p["title"], "difficulty": p["difficulty"], "xp": XP[p["difficulty"]], "kind": "project", "category": "project",
    "description": p["description"], "requirements": p["requirements"], "examples": p["examples"], "constraints": p["constraints"],
    "starter": p["starter"], "hints": p["hints"], "setup": p.get("setup", ""),
    "sampleTests": [{"name": t["name"], "call": t["call"], "expected": t.get("expected"), "raises": t.get("raises"), "maxMs": t.get("max_ms")} for t in p["tests"] if not t["hidden"]],
    "hiddenCount": sum(t["hidden"] for t in p["tests"]), "timeLimit": p.get("time_limit", 5),
    "project": {k: p[k] for k in FACTS}, "solution": p["solution"], "testsCode": tests_code(p),
} for p in P]
(root / "backend/data/projects.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
print(f"all {len(P)} projects passed; wrote backend/data/projects.json")

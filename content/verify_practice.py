"""Checks the Coding Practice bank in the sandbox image and writes
backend/data/practice.json.

Usage: python3 -I content/verify_practice.py <project root>
Every reference solution must pass all tests (and the sample tests alone);
every starter must fail at least one test.
"""
import json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

root = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(root / "content"))
from practice import C, CATEGORIES, KINDS  # noqa: E402

from sandbox import ok, run, tests_code  # noqa: E402

XP = {"easy": 10, "medium": 20, "hard": 30}


cats = {k for k, _ in CATEGORIES}
problems = []
ids = [c["id"] for c in C]
if len(ids) != len(set(ids)):
    problems.append("duplicate ids")
for c in C:
    if c["category"] not in cats or c["kind"] not in KINDS or c["difficulty"] not in XP:
        problems.append(f"{c['id']}: bad category/kind/difficulty")
    if len(c["hints"]) != 3:
        problems.append(f"{c['id']}: needs 3 hints")
    if not any(not t["hidden"] for t in c["tests"]) or not any(t["hidden"] for t in c["tests"]):
        problems.append(f"{c['id']}: needs sample and hidden tests")
for cat in cats:
    have = {c["difficulty"] for c in C if c["category"] == cat}
    if have != set(XP):
        problems.append(f"{cat}: has {sorted(have)}")
missing_kinds = set(KINDS) - {c["kind"] for c in C}
if missing_kinds:
    problems.append(f"no challenge of kind {missing_kinds}")


def check(c):
    tc, limit = tests_code(c), c.get("time_limit", 5)
    out = []
    full = run(c["solution"], tc, False, limit)
    if not ok(full):
        out.append(f"{c['id']}: solution fails: {full['error']} {[t for t in full['results'] if not t['ok']]}")
    sample = run(c["solution"], tc, True, limit)
    if not ok(sample):
        out.append(f"{c['id']}: solution fails the sample tests: {sample['error']}")
    starter = run(c["starter"], tc, False, limit)
    if ok(starter):
        out.append(f"{c['id']}: the starter already passes")
    slow = max((t["ms"] for t in full["results"]), default=0)
    return c["id"], out, full.get("ms", 0), slow, starter


with ThreadPoolExecutor(4) as pool:
    for cid, out, ms, slow, starter in pool.map(check, C):
        problems += out
        note = starter["error"][:60] if starter["error"] else f"{sum(t['ok'] for t in starter['results'])}/{len(starter['results'])} pass"
        print(f"{cid:22} solution {ms:7.1f} ms (slowest test {slow:6.1f})   starter: {note}")

if problems:
    print("\nPROBLEMS:\n" + "\n".join(problems))
    sys.exit(1)

out = {"categories": [{"id": k, "title": t} for k, t in CATEGORIES], "kinds": KINDS, "challenges": []}
for i, c in enumerate(C):
    out["challenges"].append({
        "id": c["id"], "position": i, "title": c["title"], "category": c["category"], "difficulty": c["difficulty"],
        "kind": c["kind"], "xp": XP[c["difficulty"]], "description": c["description"], "requirements": c["requirements"],
        "examples": c["examples"], "constraints": c["constraints"], "starter": c["starter"], "hints": c["hints"],
        "setup": c.get("setup", ""),
        "sampleTests": [{"name": t["name"], "call": t["call"], "expected": t.get("expected"), "raises": t.get("raises"),
                         "maxMs": t.get("max_ms")} for t in c["tests"] if not t["hidden"]],
        "hiddenCount": sum(t["hidden"] for t in c["tests"]),
        "timeLimit": c.get("time_limit", 5),
        "solution": c["solution"], "testsCode": tests_code(c),
    })
dest = root / "backend" / "data" / "practice.json"
dest.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
print(f"\nall {len(C)} challenges passed; wrote {dest.relative_to(root)}")

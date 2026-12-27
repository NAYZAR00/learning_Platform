"""Checks every exercise in the lessons_*.py files by running it, then writes
backend/data/lessons/u{n}.json. Usage: python3 verify_lessons.py <project root> [--check-only]"""
import contextlib, io, json, os, re, sys, traceback

sys.path.insert(0, os.path.dirname(__file__))
from lessons_u1_3 import L
from lessons_u4_6 import L as L46
from lessons_u7_9 import L as L79
from lessons_u10_13 import L as L1013
from lessons_u14_16 import L as L1416
from lessons_u17_19 import L as L1719
L = {**L, **L46, **L79, **L1013, **L1416, **L1719}

# Lessons using libraries this Python lacks (NumPy, pandas, scikit-learn,
# matplotlib) are skipped here. The sandbox image has all but matplotlib, so
# from the project folder this checks and writes everything else:
#   docker run --rm --network none -v "$PWD":/w --entrypoint python3 academy-runner:2 /w/content/verify_lessons.py /w
import importlib.util
MISSING = [m for m in ("numpy", "pandas", "sklearn", "matplotlib") if importlib.util.find_spec(m) is None]
skipped = [lid for lid, lesson in L.items() if any(m in json.dumps(lesson) for m in MISSING)]
WRITE = "--check-only" not in sys.argv

root = sys.argv[1]
src = open(os.path.join(root, "frontend/src/pyWorker.js")).read()
harness = src.split("const HARNESS = `", 1)[1].split("`;", 1)[0].replace("\\\\", "\\")

def run(code, extra=None):
    """Returns (stdout, exception or None, globals)."""
    buf, env = io.StringIO(), dict(extra or {})
    exc = None
    with contextlib.redirect_stdout(buf):
        try:
            exec(compile(code, "<string>", "exec"), env)
        except BaseException as e:  # noqa
            exc = e
    return buf.getvalue(), exc, env

def run_tests(code, tests):
    out, exc, env = run(code)
    if exc:
        return None, f"code raised {type(exc).__name__}: {exc}"
    env.update(_VISIBLE_ONLY=False, _OUTPUT=out, _CODE=code)
    exec(harness, env)
    exec(tests, env)
    return env["_results"], None

def err_line(exc):
    if isinstance(exc, SyntaxError):
        return exc.lineno
    return [f for f in traceback.extract_tb(exc.__traceback__) if f.filename == "<string>"][-1].lineno

problems = []
def bad(lid, i, msg):
    problems.append(f"{lid} #{i + 1}: {msg}")

counts = {}
for lid, lesson in L.items():
    if lid in skipped:
        continue
    assert lesson["objective"] and lesson["explain"] and lesson["exercises"], lid
    out, exc, _ = run(lesson["example"])
    if exc and lid != "u1-l4":
        bad(lid, -1, f"example raised {exc!r}")
    for i, ex in enumerate(lesson["exercises"]):
        t = ex["type"]
        counts[t] = counts.get(t, 0) + 1
        if not ex.get("explain") and t not in ("write", "match"):
            bad(lid, i, "no explanation")
        if t in ("choice", "output"):
            opts = ex["options"]
            if len(set(opts)) != len(opts) or not 0 <= ex["answer"] < len(opts):
                bad(lid, i, "options or answer")
            if t == "output":
                out, exc, _ = run(ex["code"])
                if out.strip() != opts[ex["answer"]]:
                    bad(lid, i, f"prints {out.strip()!r}, answer says {opts[ex['answer']]!r}")
                for j, o in enumerate(opts):
                    if j != ex["answer"] and o == out.strip():
                        bad(lid, i, "a wrong option is also right")
            if ex.get("raises"):
                _, exc, _ = run(ex["code"])
                if type(exc).__name__ != ex["raises"]:
                    bad(lid, i, f"raises {exc!r}, expected {ex['raises']}")
        elif t == "blanks":
            n = ex["code"].count("___")
            if n != len(ex["answers"]) or any(a not in ex["bank"] for a in ex["answers"]):
                bad(lid, i, "blanks don't match answers/bank")
            if "expect" in ex:
                code = ex["code"]
                for a in ex["answers"]:
                    code = code.replace("___", a, 1)
                out, exc, _ = run(code)
                if exc or out.strip() != ex["expect"]:
                    bad(lid, i, f"filled code gives {out.strip()!r} {exc!r}")
        elif t == "arrange":
            if "expect" in ex:
                out, exc, _ = run("\n".join(ex["lines"]))
                if exc or out.strip() != ex["expect"]:
                    bad(lid, i, f"ordered lines give {out.strip()!r} {exc!r}")
        elif t == "error":
            lines = ex["code"].split("\n")
            if not 0 <= ex["answer"] < len(lines):
                bad(lid, i, "answer line out of range")
            if ex.get("raises"):
                _, exc, _ = run(ex["code"])
                if type(exc).__name__ != ex["raises"]:
                    bad(lid, i, f"raises {exc!r}, expected {ex['raises']}")
                elif err_line(exc) != ex["answer"] + 1 and not (
                        # Python 3.9 reports an unclosed bracket on the next line; 3.10+ (and Pyodide) on its own line.
                        sys.version_info < (3, 10) and isinstance(exc, SyntaxError) and err_line(exc) == ex["answer"] + 2
                        and lines[ex["answer"]].count("(") > lines[ex["answer"]].count(")")):
                    bad(lid, i, f"Python reports line {err_line(exc)}, answer is line {ex['answer'] + 1}")
        elif t == "match":
            l, r = zip(*ex["pairs"])
            if len(set(l)) != len(l) or len(set(r)) != len(r) or not 3 <= len(l) <= 5:
                bad(lid, i, "match pairs")
        elif t == "write":
            res, e = run_tests(ex["solution"], ex["tests"])
            if e or not res or not all(r["ok"] for r in res):
                bad(lid, i, f"solution fails: {e or [r for r in res if not r['ok']]}")
            res, e = run_tests(ex["starter"], ex["tests"])
            if res and all(r["ok"] for r in res):
                bad(lid, i, "starter already passes")
        else:
            bad(lid, i, f"unknown type {t}")

print(json.dumps(counts), f"{len(L)} lessons")
if problems:
    print("\n".join(problems))
    sys.exit(1)

if skipped:
    print("skipped here (libraries missing):", " ".join(skipped))
if not WRITE:
    print("all checks passed")
    sys.exit(0)
os.makedirs(os.path.join(root, "backend/data/lessons"), exist_ok=True)
for u in sorted({k.split("-")[0] for k in L}):
    part = {k: v for k, v in L.items() if k.startswith(u + "-")}
    with open(os.path.join(root, f"backend/data/lessons/{u}.json"), "w") as f:
        json.dump(part, f, indent=1, ensure_ascii=False)
        f.write("\n")
print("all checks passed; wrote", sorted({k.split('-')[0] for k in L}))

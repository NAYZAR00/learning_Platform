"""Checks the Python Programming course in the sandbox image and writes
backend/data/course/python.json. Usage: python3 content/course/build.py <project root>"""
import importlib, json, os, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from lib import LEVELS, CHALLENGE, SETUP
from outline import COURSE, MODULES, PROJECTS

root = pathlib.Path(sys.argv[1]).resolve()
IMAGE = "academy-runner:2"
FLAGS = ["--rm", "-i", "--network", "none", "--read-only", "--tmpfs", "/tmp:rw,size=64m,mode=1777", "--memory", "512m",
         "--cpus", "2", "--pids-limit", "64", "--cap-drop", "ALL", "--security-opt", "no-new-privileges", "--user", "65534:65534",
         "-v", f"{HERE}:/course:ro", "--entrypoint", "python"]

# Written modules: module id -> list of lesson dicts, plus the assessment module.
WRITTEN = {"py-m01": ["m01_l1_2", "m01_l3_4", "m01_l5_6", "m01_l7_8"],
           "py-m02": ["m02_l1_2", "m02_l3_4", "m02_l5_6", "m02_l7_8"],
           "py-m03": ["m03_l1_2", "m03_l3_4", "m03_l5_6", "m03_l7_8"],
           "py-m04": ["m04_l1_2", "m04_l3_4", "m04_l5_6", "m04_l7"],
           "py-m05": ["m05_l1_2", "m05_l3_4", "m05_l5_6", "m05_l7_8"],
           "py-m06": ["m06_l1_2", "m06_l3_4", "m06_l5_6", "m06_l7"],
           "py-m07": ["m07_l1_2", "m07_l3_4", "m07_l5_6", "m07_l7_8"],
           "py-m08": ["m08_l1_2", "m08_l3_4", "m08_l5_6", "m08_l7_8", "m08_l9"],
           "py-m09": ["m09_l1_2", "m09_l3_4", "m09_l5_6", "m09_l7_8", "m09_l9_10", "m09_l11_12"],
           "py-m10": ["m10_l1_2", "m10_l3_4", "m10_l5_6", "m10_l7_8", "m10_l9"],
           "py-m11": ["m11_l1_2", "m11_l3_4", "m11_l5_6", "m11_l7_8", "m11_l9"],
           "py-m12": ["m12_l1_2", "m12_l3_4", "m12_l5_6", "m12_l7"],
           "py-m13": ["m13_l1_2", "m13_l3_4", "m13_l5_6", "m13_l7_8", "m13_l9_10", "m13_l11"],
           "py-m14": ["m14_l1_2", "m14_l3_4", "m14_l5_6", "m14_l7_8", "m14_l9"],
           "py-m15": ["m15_l1_2", "m15_l3_4", "m15_l5_6", "m15_l7_8", "m15_l9_10", "m15_l11_12", "m15_l13"],
           "py-m16": ["m16_l1_2", "m16_l3_4", "m16_l5_6", "m16_l7_8", "m16_l9_10", "m16_l11"]}
ASSESS = {"py-m01": "m01_assess", "py-m02": "m02_assess", "py-m03": "m03_assess", "py-m04": "m04_assess", "py-m05": "m05_assess", "py-m06": "m06_assess", "py-m07": "m07_assess", "py-m08": "m08_assess", "py-m09": "m09_assess", "py-m10": "m10_assess", "py-m11": "m11_assess", "py-m12": "m12_assess", "py-m13": "m13_assess", "py-m14": "m14_assess", "py-m15": "m15_assess", "py-m16": "m16_assess"}

problems = []
def bad(where, msg):
    problems.append(f"{where}: {msg}")

def sandbox(jobs):
    """Runs jobs in one container, in batches."""
    res = []
    for i in range(0, len(jobs), 150):
        p = subprocess.run(["docker", "run", *FLAGS, IMAGE, "-I", "/course/check_inside.py"],
                           input=json.dumps(jobs[i:i + 150]), capture_output=True, text=True, timeout=900)
        if p.returncode:
            sys.exit("sandbox failed: " + p.stderr[-2000:])
        res += json.loads(p.stdout)
    return res

def tests_code(t):
    lines = [SETUP]
    for x in t["tests"]:
        lines.append(f"check({x['name']!r}, lambda: {x['call']}, {x['expected']}, hidden={x['hidden']})")
    return "\n".join(lines) + "\n"

def code_lines(code):
    return [l for l in code.split("\n") if l.strip()]

# ---------------------------------------------------------------- collect
lessons, tasks, exams, tests_by_module, projects_by_module = {}, [], {}, {}, {}
modules_out = []
for mi, (mid, title, weeks, summary, topics) in enumerate(MODULES, 1):
    m = dict(id=mid, number=mi, title=title, weeks=weeks, summary=summary, topics=topics, ready=False, lessons=[])
    files = WRITTEN.get(mid, [])
    mod_lessons = []
    if True:
        for f in files:
            try:
                mod = importlib.import_module(f)
            except ModuleNotFoundError:
                continue
            for n in sorted((n for n in dir(mod) if n[0] == "L" and n[1:].isdigit()), key=lambda n: int(n[1:])):
                mod_lessons.append((int(n[1:]), getattr(mod, n)))
        mod_lessons.sort(key=lambda x: x[0])
        for li, (num, L) in enumerate(mod_lessons, 1):
            if num != li:
                bad(mid, f"lesson numbers jump to {num}")
            lid = f"{mid}-l{li:02d}"
            if L["title"] != topics[li - 1]:
                bad(lid, f"title {L['title']!r} isn't topic {topics[li - 1]!r}")
            L = dict(L, id=lid, module=mid, number=li)
            ids = []
            for ti, t in enumerate(L.pop("tasks"), 1):
                t = dict(t, id=f"{lid}-e{ti:02d}", lesson=lid, module=mid)
                tasks.append(t); ids.append(t["id"])
            ch = dict(L.pop("challenge"), id=f"{lid}-ch", lesson=lid, module=mid)
            tasks.append(ch)
            L["taskIds"], L["challengeId"] = ids, ch["id"]
            for qi, q in enumerate(L["quiz"], 1):
                q["id"] = f"{lid}-q{qi}"
            lessons[lid] = L
            m["lessons"].append(dict(id=lid, number=li, title=L["title"], minutes=L["minutes"]))
        m["ready"] = len(mod_lessons) == len(topics)
        try:
            A = importlib.import_module(ASSESS[mid]) if mid in ASSESS else None
        except ModuleNotFoundError:
            A = None
        if A:
            pool = []
            for qi, q in enumerate(A.EXAM, 1):
                q = dict(q, id=f"{mid}-x{qi:02d}")
                q["lesson"] = f"{mid}-l{q.pop('lesson'):02d}"
                pool.append(q)
            exams[mid] = dict(size=A.EXAM_SIZE, pool=pool)
            tids = []
            for ti, t in enumerate(A.TEST, 1):
                t = dict(t, id=f"{mid}-t{ti}", lesson="", module=mid, level="test")
                tasks.append(t); tids.append(t["id"])
            tests_by_module[mid] = tids
            pr = dict(A.PROJECT, id=f"{mid}-project", lesson="", module=mid)
            tasks.append(pr)
            projects_by_module[mid] = pr["id"]
            m["assessments"] = dict(exam=dict(size=A.EXAM_SIZE, pool=len(pool)), test=tids, project=pr["id"])
        else:
            m["ready"] = False
    modules_out.append(m)

# ---------------------------------------------------------------- static checks
TYPES = {"choice", "output", "blanks", "arrange", "error", "match", "write"}
jobs, checks = [], []   # checks[i] = (where, kind, payload) for jobs[i]

def add(job, where, kind, payload):
    jobs.append(job); checks.append((where, kind, payload))

def check_question(where, q, exam=False):
    t = q["type"]
    if t not in TYPES:
        return bad(where, f"unknown type {t}")
    if not q.get("explain") and t not in ("match", "write"):
        bad(where, "no explanation")
    if not q.get("topic"):
        bad(where, "no topic")
    if t in ("choice", "output"):
        opts = q["options"]
        if len(set(opts)) != len(opts) or not 0 <= q["answer"] < len(opts):
            bad(where, "options or answer")
        missing = [i for i in range(len(opts)) if i != q["answer"] and not q["whys"].get(i)]
        if missing:
            bad(where, f"no 'why' for wrong options {missing}")
        if t == "output":
            job = {"kind": "exec", "code": q["code"]}
            if "stdin" in q:
                job["stdin"] = q["stdin"]
            add(job, where, "output", q)
        elif q.get("code"):
            add({"kind": "exec", "code": q["code"]}, where, "runs", q)
    elif t == "blanks":
        # Each bank tile can be used once, so a word needed twice must be in the bank twice.
        if q["code"].count("___") != len(q["answers"]) or any(q["bank"].count(a) < q["answers"].count(a) for a in q["answers"]):
            bad(where, "blanks don't match answers/bank")
        if "expect" in q:
            code = q["code"]
            for a in q["answers"]:
                code = code.replace("___", a, 1)
            add({"kind": "exec", "code": code}, where, "expect", q)
    elif t == "arrange":
        if "expect" in q:
            add({"kind": "exec", "code": "\n".join(q["lines"])}, where, "expect", q)
    elif t == "error":
        lines = q["code"].split("\n")
        if not 0 <= q["answer"] < len(lines):
            bad(where, "answer line out of range")
        if q.get("raises"):
            add({"kind": "exec", "code": q["code"]}, where, "raises", q)
    elif t == "match":
        l, r = zip(*q["pairs"])
        if len(set(l)) != len(l) or len(set(r)) != len(r) or not 3 <= len(l) <= 5:
            bad(where, "match pairs")
    elif t == "write":
        if exam:
            bad(where, "write questions don't go in exams")
        add({"kind": "exec", "code": q["solution"]}, where, "write", q)

for lid, L in lessons.items():
    if len(L["objectives"]) < 3:
        bad(lid, "needs 3+ objectives")
    if len(L["examples"]) < 5:
        bad(lid, "needs 5+ examples")
    for k in ("applications", "mistakes", "best", "summary"):
        if len(L[k]) < 3:
            bad(lid, f"needs 3+ {k}")
    for ei, ex in enumerate(L["examples"], 1):
        if len(ex["lines"]) != len(code_lines(ex["code"])):
            bad(f"{lid} example {ei}", f"{len(ex['lines'])} line notes for {len(code_lines(ex['code']))} code lines")
        job = {"kind": "exec", "code": ex["code"]}
        if "stdin" in ex:
            job["stdin"] = ex["stdin"]
        add(job, f"{lid} example {ei}", "example", ex)
    if len(L["quiz"]) < 8:
        bad(lid, "quiz needs 8+ questions")
    missing = TYPES - {q["type"] for q in L["quiz"]}
    if missing:
        bad(lid, f"quiz lacks types {missing}")
    for q in L["quiz"]:
        check_question(q["id"], q)
    levels = [t["level"] for t in tasks if t.get("lesson") == lid and t["level"] in LEVELS]
    want = {"easy": 5, "intermediate": 5, "advanced": 3, "debugging": 2, "real-world": 1}
    if {k: levels.count(k) for k in want} != want:
        bad(lid, f"task levels {[levels.count(k) for k in want]}")

for mid, ex in exams.items():
    if len(ex["pool"]) < ex["size"]:
        bad(mid, "exam pool smaller than the exam")
    for q in ex["pool"]:
        check_question(q["id"], q, exam=True)
        if q["lesson"] not in lessons:
            bad(q["id"], f"unknown lesson {q['lesson']}")

for t in tasks:
    w = t["id"]
    if not any(not x["hidden"] for x in t["tests"]) or not any(x["hidden"] for x in t["tests"]):
        bad(w, "needs sample and hidden tests")
    if len(t["hints"]) < 2:
        bad(w, "needs 2+ hints")
    if not t["examples"] or not t["requirements"]:
        bad(w, "needs examples and requirements")
    tc = tests_code(t)
    base = {"tests": tc, "time_limit": 5, "stdin": t.get("stdin", "")}
    add({"kind": "job", "job": dict(base, code=t["solution"], visible_only=False)}, w, "solution", t)
    add({"kind": "job", "job": dict(base, code=t["solution"], visible_only=True)}, w, "solution-sample", t)
    add({"kind": "job", "job": dict(base, code=t["starter"], visible_only=False)}, w, "starter", t)

if problems:
    print("\n".join(problems)); sys.exit(1)

# ---------------------------------------------------------------- sandbox checks
print(f"running {len(jobs)} checks in the sandbox…", flush=True)
res = sandbox(jobs)
def ok(r):
    return not r["error"] and r["results"] and all(x["ok"] for x in r["results"])
for (where, kind, x), r in zip(checks, res):
    if kind == "example":
        if x["varies"]:
            if r["exc"]:
                bad(where, f"raised {r['err'][-200:]}")
        elif r["out"].removesuffix("\n") != x["output"]:
            bad(where, f"prints {r['out']!r}, lesson says {x['output']!r} {r['err'][-200:]}")
    elif kind == "output":
        got = r["out"].strip() or "Nothing is printed"
        if got != x["options"][x["answer"]]:
            bad(where, f"prints {got!r}, answer says {x['options'][x['answer']]!r} {r['err'][-150:]}")
        if any(o == got for i, o in enumerate(x["options"]) if i != x["answer"]):
            bad(where, "a wrong option is also right")
    elif kind == "runs":
        if r["exc"]:
            bad(where, f"code raises {r['exc']}")
    elif kind == "expect":
        if r["exc"] or r["out"].strip() != x["expect"]:
            bad(where, f"gives {r['out'].strip()!r} {r['exc']}")
    elif kind == "raises":
        if r["exc"] != x["raises"]:
            bad(where, f"raises {r['exc']}, expected {x['raises']}")
        elif r["line"] != x["answer"] + 1:
            bad(where, f"Python reports line {r['line']}, answer is line {x['answer'] + 1}")
    elif kind == "write":
        if r["exc"] or r["out"].strip() != x["expect"]:
            bad(where, f"solution prints {r['out'].strip()!r} {r['exc']}")
    elif kind == "solution":
        if not ok(r):
            bad(where, f"solution fails: {r['error']} {[t for t in r['results'] if not t['ok']]}")
    elif kind == "solution-sample":
        if not ok(r):
            bad(where, f"solution fails sample tests: {r['error']}")
    elif kind == "starter":
        if ok(r):
            bad(where, "the starter already passes")

if problems:
    print("\n".join(problems)); sys.exit(1)

# ---------------------------------------------------------------- write
def card(t, i):
    lvl = t["level"]
    if lvl == "challenge":
        xp, diff = CHALLENGE[t["difficulty"]]
        label = f"{t['difficulty']} challenge"
    elif lvl in LEVELS:
        label, xp, diff = LEVELS[lvl]
    elif lvl == "test":
        label, xp, diff = "Practical test", 0, "medium"
    else:  # project
        label, xp, diff = "Module project", 30, "hard"
    return {
        "id": t["id"], "position": 1000 + i, "title": t["title"], "category": "course", "difficulty": diff, "kind": lvl,
        "xp": xp, "description": t["description"], "requirements": t["requirements"], "examples": t["examples"],
        "constraints": t["constraints"], "starter": t["starter"], "hints": t["hints"], "setup": "",
        "sampleTests": [{"name": x["name"], "call": x["show"], "expected": x.get("display") or x["expected"]} for x in t["tests"] if not x["hidden"]],
        "hiddenCount": sum(x["hidden"] for x in t["tests"]), "timeLimit": 5,
        "solution": t["solution"], "testsCode": tests_code(t), "stdin": t.get("stdin", ""),
        "lesson": t.get("lesson", ""), "module": t["module"], "levelLabel": label, "project": t.get("project"),
    }

# Reference solutions to quiz "write" questions are for the checks above only.
for L in lessons.values():
    L["quiz"] = [{k: v for k, v in q.items() if k != "solution"} for q in L["quiz"]]

out = dict(course=dict(COURSE, modules=modules_out,
                       projects=[dict(level=l, title=t, after=a) for l, t, a in PROJECTS]),
           lessons=lessons, exams=exams, tests=tests_by_module, projects=projects_by_module,
           tasks=[card(t, i) for i, t in enumerate(tasks)])
dest = root / "backend" / "data" / "course" / "python.json"
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
print(f"all checks passed: {len(lessons)} lessons, {len(tasks)} coding tasks, "
      f"{sum(len(L['quiz']) for L in lessons.values())} quiz questions, "
      f"{sum(len(e['pool']) for e in exams.values())} exam questions; wrote {dest.relative_to(root)}")

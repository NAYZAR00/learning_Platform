"""Checks the Myanmar dictionaries in frontend/src/i18n/my.

Run from the project folder: python3 content/check_myanmar.py
It reports badly formed lines, two translations for the same text, `code`
that was changed in a translation, and lesson text with no translation in the
units that have a unit-NN.txt file and the course modules that have a
course-NN.txt file, in the Coding Practice problems, the roadmap
tutorials and the classic challenges.
"""
import glob
import json
import re
import sys

SEP = " \u21d2 "
CODE = re.compile(r"`[^`]+`")
FENCE = re.compile(r"```.*?```")
SLOT = re.compile(r"[#$]\d")
entries, problems = {}, []
todo = []  # (where, English) of every missing text; `--todo` prints it as JSON
loaded = {}  # text -> the files that hold it

for path in sorted(glob.glob("frontend/src/i18n/my/*.txt")):
    for number, line in enumerate(open(path, encoding="utf-8"), 1):
        where = f"{path.split('/')[-1]}:{number}"
        if not line.strip() or (line.startswith("//") and SEP not in line):
            continue
        if SEP not in line:
            problems.append(f"{where} has no arrow")
            continue
        source, target = (part.strip() for part in line.split(SEP, 1))
        if not target:
            problems.append(f"{where} is empty")
        if set(SLOT.findall(target)) - set(SLOT.findall(source)):
            problems.append(f"{where} uses a slot the English lacks")
        if FENCE.findall(source) != FENCE.findall(target) or sorted(CODE.findall(FENCE.sub("", source))) != sorted(CODE.findall(FENCE.sub("", target))):
            problems.append(f"{where} changes the `code`: {source[:60]}")
        if entries.get(source, target) != target:
            problems.append(f"{where} translates again: {source[:60]}")
        entries[source] = target
        loaded.setdefault(source, set()).add(path.split("/")[-1])

for path in sorted(glob.glob("frontend/src/i18n/my/unit-*.txt")):
    unit = int(re.search(r"unit-(\d+)", path)[1])
    lessons = json.load(open(f"backend/data/lessons/u{unit}.json", encoding="utf-8"))
    texts = []
    for lesson in lessons.values():
        texts += [lesson["objective"], *lesson["explain"]]
        for ex in lesson["exercises"]:
            texts += [ex["prompt"], ex["explain"], ex.get("hint", "")]
            texts += re.findall(r'check\("([^"]+)"', ex.get("tests", ""))
            texts += [pair[1] for pair in ex.get("pairs", [])]
            if ex["type"] == "choice":
                texts += ex["options"]
    for text in dict.fromkeys(texts):
        key = text.strip().replace("\\n", "⧵n").replace("\n", "\\n")
        slots = re.sub(r"\d+", "#1", key)
        looks_like_code = re.search(r"[()\[\]]|\.\w|Error$|^\w+ \w+\.py", key) and "`" not in key and len(key) < 45
        if re.search("[A-Za-z]", key) and key not in entries and slots not in entries and not looks_like_code:
            problems.append(f"unit {unit} has no translation for: {key[:80]}")
            todo.append((f"unit-{unit:02}", key))

# Course modules. Program output, code and short names stay in English, so only
# texts of three or more plain words are reported.
NOT_TEXT = set("""code output starter solution testsCode setup stdin id module lesson type kind category
difficulty call expected expect input wrong right lang bank answers lines distractors tests raises""".split())


def course_texts(value, name=""):
    if isinstance(value, dict):
        for key, item in value.items():
            # `wrong` and `right` are code in a lesson's mistakes; an "output" question's options are output.
            if key == "tests" and isinstance(item, str):
                for quote, label in re.findall(r"""check\((['"])(.+?)\1""", item):
                    yield "test name", label
            elif key not in NOT_TEXT and not (key == "options" and value.get("type") == "output"):
                yield from course_texts(item, key)
    elif isinstance(value, list):
        for item in value:
            yield from course_texts(item, name)
    elif isinstance(value, str):
        yield name, value


def reachable(key, module):
    """A module's page loads course-NN.txt for that module only, plus every other file."""
    return any(not re.match(r"course-\d", f) or f == f"course-{module[-2:]}.txt" for f in loaded.get(key, ()))


course = json.load(open("backend/data/course/python.json", encoding="utf-8"))
for path in sorted(glob.glob("frontend/src/i18n/my/course-*.txt")):
    module = "py-m" + re.search(r"course-(\d+)", path)[1]
    parts = [[m for m in course["course"]["modules"] if m["id"] == module],
             [l for l in course["lessons"].values() if l["module"] == module],
             course["exams"][module], [t for t in course["tasks"] if t["module"] == module]]
    for name, text in dict.fromkeys(course_texts(parts)):
        key = text.strip().replace("\\n", "\u29f5n").replace("\n", "\\n")
        if name != "options" and entries.get(key, key) != key and not reachable(key, module):
            problems.append(f"{module} needs a line that only another module has: {key[:80]}")
        slots = re.sub(r"\d+(\.\d+)?", "#1", key)
        plain = re.sub(r"[\w.]*\(.*\)|\"[^\"]*\"", " ", CODE.sub(" ", key))
        if len(re.findall(r"(?<![\w.])[A-Za-z][a-z']+(?![\w.(])", plain)) >= 3 and not reachable(key, module) and not reachable(slots, module):
            problems.append(f"{module} has no translation for {name}: {key[:80]}")

# The Coding Practice problems. Text that is all code, numbers or symbols needs no translation.
practice = json.load(open("backend/data/practice.json", encoding="utf-8"))
for c in practice["challenges"]:
    texts = [c["title"], c["description"], *c["requirements"], *c["constraints"], *c["hints"]]
    texts += [e["explain"] for e in c["examples"] if e.get("explain")] + [t["name"] for t in c["sampleTests"]]
    for text in dict.fromkeys(texts):
        key = text.strip().replace("\\n", "\u29f5n").replace("\n", "\\n")
        words = re.search(r"[A-Za-z]{2}", CODE.sub("", key)) and key != "Python"
        if words and not any(not re.match(r"course-\d", f) for f in loaded.get(key, ())):
            problems.append(f"practice problem {c['id']} has no translation for: {key[:80]}")

# The roadmap tutorials and the classic challenges.
def missing(where, texts):
    for text in dict.fromkeys(t for t in texts if t):
        key = text.strip().replace("\\n", "\u29f5n").replace("\n", "\\n")
        if re.search(r"[A-Za-z]{2}", CODE.sub("", key)) and not any(not re.match(r"course-\d", f) for f in loaded.get(key, ())):
            problems.append(f"{where} has no translation for: {key[:80]}")
            todo.append((where, key))


for s in json.load(open("backend/data/roadmap.json", encoding="utf-8"))["stages"]:
    missing(f"stage {s['id']}", [s["name"], s["short"], s["why"], s["project"], *(r["note"] for r in s["resources"])])
    for i, t in enumerate(s["topics"]):
        q = t["quiz"]
        sections = [x for sec in t.get("sections", []) for x in (sec["heading"], *sec["body"])]
        missing(f"tutorial {s['id']}/{i}", [t["title"], t["detail"], *t["body"], *sections, t.get("note"), *t.get("points", []),
                                            *t.get("mistakes", []), q["question"], q["why"]])
    l = s["lesson"]
    missing(f"lesson {s['id']}", [l["title"], l.get("goal"), l.get("expected"), l.get("runNote"), *l["steps"], *l.get("explain", []),
                                  *l.get("troubleshoot", []), *l["next"]])
for c in json.load(open("backend/data/challenges.json", encoding="utf-8")):
    missing(f"classic challenge {c['id']}", [c["title"], *c["description"]])

# The seven stages, and the real-world projects.
for s in json.load(open("backend/data/curriculum.json", encoding="utf-8"))["stages"]:
    missing(f"stage {s['id']} of the path", [s["title"], s["text"], s["level"], *(t["title"] for t in s["topics"])])
for u in json.load(open("backend/data/academy.json", encoding="utf-8"))["units"]:
    missing(f"unit {u['id']}", [u["title"], u["description"], *(l["title"] for l in u["lessons"] if not l["id"].endswith("-x"))])
for p in json.load(open("backend/data/projects.json", encoding="utf-8")):
    q = p["project"]
    missing(f"project {p['id']}", [p["title"], p["description"], *p["requirements"], *p["constraints"], *p["hints"], *(e["explain"] for e in p["examples"]),
                                   *(t["name"] for t in p["sampleTests"]), q["text"], q["area"], *q["objectives"], *q["features"], *q["steps"], *q["testing"], *q["assessment"]])

if "--todo" in sys.argv:
    print(json.dumps(todo, ensure_ascii=False, indent=0))
    sys.exit()
print("\n".join(problems) or f"all good: {len(entries)} translations")
sys.exit(bool(problems))

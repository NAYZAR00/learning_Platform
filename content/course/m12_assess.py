"""Module 12 assessments: the exam pool, the practical programming test and the module project.

Each exam attempt draws EXAM_SIZE questions from EXAM, spread across the
lessons; `lesson` says which lesson a question tests (for weak-topic reports)."""
from lib import *
from m11_l1_2 import mk
from m11_l9 import folder

EXAM_SIZE = 20

def q(lesson, question):
    question["lesson"] = lesson
    return question

EXAM = [
    # ---- Lesson 1: Import
    q(1, output('''
        import math
        print(math.sqrt(49))
    ''', ["7.0", "7", "49"], 0, "sqrt always gives a float.",
        whys={1: "math.sqrt returns a float.", 2: "It's the square root."}, topic="import")),
    q(1, output('''
        from math import pi, floor
        print(floor(pi * 10))
    ''', ["31", "31.4", "3"], 0, "pi * 10 is 31.41..., floor rounds down to 31.",
        whys={1: "floor removes the decimals.", 2: "It's pi times 10."}, topic="from ... import")),
    q(1, error('''
        import math
        print("Area:")
        print(pi * 2 ** 2)
    ''', 2, "import math only creates the name math; pi must be written math.pi.", raises="NameError", topic="import")),
    q(1, choice("What does `import statistics as st` let you write?", ["st.mean(data)", "statistics.st(data)", "mean(data)", "as.mean(data)"], 0,
        "The alias replaces the module name.", whys={1: "st is the module's new name.", 2: "That needs from ... import.", 3: "as isn't a name."}, topic="Aliases with as")),
    q(1, choice("Where does Python look first when you import a module?", ["The folder of the program being run", "The internet", "The Desktop", "The last folder you opened"], 0,
        "The program's folder is the first entry of sys.path.", whys={1: "Python never imports from the internet.", 2: "Only if the program is there.", 3: "It follows sys.path."}, topic="Where Python finds modules")),
    q(1, match([["dir(math)", "Lists the names in a module"], ["help(math.floor)", "Shows how to use something"], ["sys.path", "Where Python searches for modules"], ["import math as m", "Gives a module a shorter name"]],
        prompt="Match each piece of code to what it does.", topic="dir() and help()")),
    # ---- Lesson 2: Built-in modules
    q(2, output('''
        import random
        random.seed(3)
        a = random.randint(1, 100)
        random.seed(3)
        print(a == random.randint(1, 100))
    ''', ["True", "False", "It changes every run"], 0, "The same seed gives the same numbers.",
        whys={1: "Both calls start from seed 3.", 2: "Seeding makes it repeatable."}, topic="random")),
    q(2, output('''
        import math
        print(math.ceil(4.1), math.floor(4.9))
    ''', ["5 4", "4 5", "4 4"], 0, "ceil rounds up, floor rounds down.",
        whys={1: "ceil goes up and floor goes down.", 2: "ceil(4.1) is 5."}, topic="math")),
    q(2, output('''
        from datetime import date
        print((date(2026, 3, 1) - date(2026, 2, 1)).days)
    ''', ["28", "29", "30"], 0, "February 2026 has 28 days.",
        whys={1: "2026 isn't a leap year.", 2: "February is shorter."}, topic="datetime")),
    q(2, output('''
        from datetime import date
        print(date(2026, 12, 25).strftime("%d/%m/%Y"))
    ''', ["25/12/2026", "12/25/2026", "2026-12-25"], 0, "%d day, %m month, %Y year.",
        whys={1: "The day comes first here.", 2: "That's the default str() form."}, topic="datetime")),
    q(2, blanks("Complete the code so it prints the Python major version, `3`.", '''
        import ___
        print(sys.___.major)
    ''', ["sys", "version_info", "os", "version"], ["sys", "version_info"], "sys.version_info.major", expect="3", topic="sys")),
    q(2, choice("Which module would you use to work out someone's age in days?", ["datetime", "random", "math", "sys"], 0,
        "Dates and differences between them live in datetime.", whys={1: "random is for chance.", 2: "math has no dates.", 3: "sys is about Python itself."}, topic="Choosing a module")),
    # ---- Lesson 3: Custom modules
    q(3, choice("You save useful functions in `helpers.py`. How does another program in the same folder use them?", ["import helpers", "import helpers.py", "include helpers", "open(\"helpers.py\")"], 0,
        "Import by module name, without .py.", whys={1: "Leave out .py.", 2: "Python has no include.", 3: "That just opens the file as text."}, topic="Importing your own module")),
    q(3, output('''
        import os, sys
        with open("x_echo.py", "w", encoding="utf-8") as f:
            f.write('print("loading")\\n')
        sys.path.insert(0, os.getcwd())
        import x_echo
        import x_echo
        print("done")
    ''', ["loading\ndone", "loading\nloading\ndone", "done"], 0, "A module's code runs once, on the first import.",
        whys={1: "The second import reuses the module.", 2: "The first import runs the print."}, topic="What runs on import")),
    q(3, choice("When `tools.py` is imported by another program, what is `__name__` inside tools.py?", ['"tools"', '"__main__"', '"tools.py"', "None"], 0,
        "An imported module's __name__ is its own name.", whys={1: "Only the program being run is __main__.", 2: "No .py.", 3: "Every module has a name."}, topic="if __name__ == \"__main__\"")),
    q(3, choice("Why is `random.py` a bad name for your own file?", ["It hides the real random module from your imports", "Python refuses to run it", "Names can't contain the letter r", "It deletes the real module"], 0,
        "Your folder is searched first, so your file wins.", whys={1: "It runs, then imports go wrong.", 2: "Any letters are fine.", 3: "Nothing is deleted."}, topic="Naming and organising")),
    q(3, arrange("Arrange the module so its demo only runs when the file itself is run.", ["def square(n):", "    return n * n", "", 'if __name__ == "__main__":', "    print(square(4))"],
        "Define first, then the guarded demo.", expect="16", topic="Making a module")),
    # ---- Lesson 4: Packages
    q(4, choice("What makes a folder a regular package?", ["An __init__.py file inside it", "A name in capital letters", "A requirements.txt", "A .venv folder"], 0,
        "__init__.py marks it and runs on import.", whys={1: "Names don't matter.", 2: "That lists dependencies.", 3: "That's a virtual environment."}, topic="__init__.py")),
    q(4, output('''
        import os, sys
        os.makedirs("x_pk", exist_ok=True)
        with open("x_pk/__init__.py", "w", encoding="utf-8") as f:
            f.write("")
        with open("x_pk/maths.py", "w", encoding="utf-8") as f:
            f.write("def half(n):\\n    return n / 2\\n")
        sys.path.insert(0, os.getcwd())
        from x_pk.maths import half
        print(half(9))
    ''', ["4.5", "4", "x_pk.maths.half"], 0, "/ gives a float.",
        whys={1: "/ doesn't round.", 2: "The function is called."}, topic="Importing from packages")),
    q(4, choice("Inside `shop/basket.py`, which line imports `PRICES` from `shop/prices.py`?", ["from .prices import PRICES", "from prices.py import PRICES", "import shop/prices", "from ..prices import PRICES"], 0,
        "One dot means this package.", whys={1: "No .py in imports.", 2: "No slashes in imports.", 3: "Two dots means the parent package."}, topic="Relative imports")),
    q(4, choice("A main program (not in a package) says `from .tools import x`. What happens?", ["ImportError: a relative import needs a package", "It works", "It imports tools from the internet", "SyntaxError"], 0,
        "Relative imports only work inside packages.", whys={1: "The main program has no parent package.", 2: "Never.", 3: "The syntax is valid."}, topic="Relative imports")),
    q(4, match([["game/", "A package folder"], ["game/__init__.py", "Runs when the package is imported"], ["game/board.py", "A module in the package"], ["main.py", "Starts the program"]],
        prompt="Match each part of the project to its role.", topic="Organising a project")),
    # ---- Lesson 5: pip
    q(5, choice("Where do you run `python -m pip install rich`?", ["In a terminal", "Inside a .py file", "In the Python shell after >>>", "In requirements.txt"], 0,
        "pip is a command-line tool.", whys={1: "It isn't Python code.", 2: "That gives a SyntaxError.", 3: "That file only lists packages."}, topic="Installing packages")),
    q(5, output('''
        print("2.9.0" < "2.10.0")
    ''', ["False", "True", "Error"], 0, "As text, \"9\" > \"1\", so this comparison is wrong for versions.",
        whys={1: "That's true for versions, but these are strings.", 2: "Strings compare fine."}, topic="Versions")),
    q(5, output('''
        def as_tuple(v):
            return tuple(int(p) for p in v.split("."))
        print(as_tuple("2.9.0") < as_tuple("2.10.0"))
    ''', ["True", "False", "(2, 9, 0)"], 0, "(2, 9, 0) < (2, 10, 0) as numbers.",
        whys={1: "9 < 10 as numbers.", 2: "The comparison gives a bool."}, topic="Versions")),
    q(5, output('''
        lines = ["# tools", "rich==13.7.1", "", "flask>=3.0"]
        print([l for l in lines if l and not l.startswith("#")])
    ''', ["['rich==13.7.1', 'flask>=3.0']", "['# tools', 'rich==13.7.1', 'flask>=3.0']", "['rich==13.7.1']"], 0, "Blank lines and comments are skipped.",
        whys={1: "The comment is skipped.", 2: "flask>=3.0 is kept."}, topic="requirements.txt")),
    q(5, output('''
        import importlib.util
        print(importlib.util.find_spec("csv") is not None)
    ''', ["True", "False", "None"], 0, "csv is part of the standard library, so it's always found.",
        whys={1: "csv is always installed.", 2: "is not gives a bool."}, topic="Checking what's installed")),
    q(5, choice("What is PyPI?", ["The public online index of Python packages that pip installs from", "A Python editor", "A built-in module", "Python's maths library"], 0,
        "pip downloads packages from PyPI.", whys={1: "It's a package index.", 2: "It's a website.", 3: "That's math."}, topic="PyPI and pip")),
    # ---- Lesson 6: Virtual environments
    q(6, choice("Why give each project its own virtual environment?", ["So projects can use different package versions without clashing", "To make Python faster", "To get free packages", "Because Python won't run otherwise"], 0,
        "Isolation stops one project breaking another.", whys={1: "Speed is the same.", 2: "Packages are free anyway.", 3: "Python runs without one."}, topic="Why virtual environments")),
    q(6, choice("Which command creates a virtual environment in `.venv`?", ["python -m venv .venv", "pip install .venv", "python .venv", "venv new"], 0,
        "The built-in venv module makes it.", whys={1: "venv isn't installed with pip.", 2: "That would try to run it.", 3: "Not a command."}, topic="Creating a venv")),
    q(6, choice("How do you activate `.venv` on macOS or Linux?", ["source .venv/bin/activate", ".venv\\Scripts\\activate", "activate .venv", "python -m activate"], 0,
        "macOS and Linux use bin and source.", whys={1: "That's Windows.", 2: "Not a command.", 3: "Not a module."}, topic="Activating and deactivating")),
    q(6, output('''
        import sys
        print(sys.prefix != sys.base_prefix)
    ''', ["False", "True", "None"], 0, "No virtual environment is active here.",
        whys={1: "They only differ inside a venv.", 2: "!= gives a bool."}, topic="Inside a venv")),
    q(6, choice("What should you commit to git so a teammate can recreate your environment?", ["requirements.txt", "The .venv folder", "Your pyvenv.cfg", "Nothing"], 0,
        "They make their own venv and install from requirements.txt.", whys={1: "Venvs are specific to one computer.", 2: "It points at your Python.", 3: "They need the package list."}, topic="Working with a team")),
    # ---- Lesson 7: Python standard library
    q(7, output('''
        from collections import Counter
        c = Counter("hello world")
        print(c["l"], c["z"])
    ''', ["3 0", "2 0", "3 KeyError"], 0, "There are three l's; missing items count as 0.",
        whys={1: "Count the l in world too.", 2: "Counter gives 0, not an error."}, topic="collections")),
    q(7, output('''
        from collections import defaultdict
        d = defaultdict(int)
        for ch in "abca":
            d[ch] += 1
        print(dict(d))
    ''', ["{'a': 2, 'b': 1, 'c': 1}", "KeyError", "{'a': 1, 'b': 1, 'c': 1}"], 0, "defaultdict(int) starts missing keys at 0.",
        whys={1: "Missing keys are created.", 2: "a appears twice."}, topic="collections")),
    q(7, output('''
        from itertools import permutations
        print(len(list(permutations("abc", 2))))
    ''', ["6", "3", "9"], 0, "Ordered pairs: 3 × 2.",
        whys={1: "That's combinations.", 2: "Letters can't pair with themselves."}, topic="itertools")),
    q(7, output('''
        import statistics
        print(statistics.mean([4, 8, 9]), statistics.median([4, 8, 9]))
    ''', ["7 8", "8 7", "7.0 8.5"], 0, "Mean 21/3 = 7; the middle value is 8.",
        whys={1: "The mean comes first.", 2: "With three values the median is the middle one."}, topic="statistics")),
    q(7, output('''
        from pathlib import Path
        p = Path("photos") / "cat.jpg"
        print(p.suffix, p.parent)
    ''', [".jpg photos", "jpg photos", "cat photos"], 0, "suffix keeps the dot; parent is the folder.",
        whys={1: "suffix includes the dot.", 2: "That's the stem."}, topic="pathlib and shutil")),
    q(7, error('''
        import shutil
        print("Copying...")
        shutil.copy("never_made_x7.txt", "copy.txt")
    ''', 2, "There is no file to copy.", raises="FileNotFoundError", topic="pathlib and shutil")),
    q(7, blanks("Complete the code so it prints `abc`.", '''
        import ___
        print(string.ascii_lowercase[:___])
    ''', ["string", "3", "text", "2"], ["string", "3"], "The first three lower-case letters.", expect="abc", topic="string and textwrap")),
]

TESTRULES = ["Use only what Modules 1 to 12 taught: everything up to file handling, plus your own modules, the standard library modules from this module and version handling.",
             "Use the file names given: the tests read the files your program writes.",
             "Spelling, spaces and capital letters in the output must match exactly."]

REQS = "# app\nrequests==2.31.0\nflask>=3.0.0\n\nrich\nnumpy>=1.26.0\npandas==2.2.1\n"

T1 = mk("requirements.txt", REQS) + r'''INSTALLED = {"requests": "2.31.0", "flask": "2.3.3", "numpy": "1.26.10", "pandas": "2.1.0"}


def as_tuple(version):
    return tuple(int(part) for part in version.split("."))


def parse(line):
    for op in ["==", ">="]:
        if op in line:
            name, version = line.split(op)
            return (name.strip(), op, version.strip())
    return (line.strip(), "", "")


def problem(name, op, version):
    have = INSTALLED.get(name)
    if have is None:
        return "missing"
    if op == "==" and have != version:
        return f"needs {version} (have {have})"
    if op == ">=" and as_tuple(have) < as_tuple(version):
        return f"needs {version} or newer (have {have})"
    return None


ok = 0
todo = []
with open("requirements.txt", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        name, op, version = parse(line)
        result = problem(name, op, version)
        if result is None:
            print(f"{name}: OK")
            ok += 1
        else:
            print(f"{name}: {result}")
            todo.append(f"python -m pip install {name}{op}{version}")
with open("todo.txt", "w", encoding="utf-8") as f:
    for command in todo:
        f.write(command + "\n")
print(f"{ok} OK, {len(todo)} to fix")
print("Wrote todo.txt")'''

LOG = "home 12\nshop 30\nhome 8\nabout 5\nshop 45\nhome 10\nbroken line\nblog 20\nshop x\nhome 14\n"

T2 = mk("visits.log", LOG) + r'''import json
import statistics
from collections import Counter, defaultdict


def read_visits(filename):
    """Return the (page, seconds) pairs and the number of bad lines."""
    visits = []
    bad = 0
    with open(filename, encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) == 2 and parts[1].isdigit():
                visits.append((parts[0], int(parts[1])))
            else:
                bad += 1
    return visits, bad


visits, bad = read_visits("visits.log")
counts = Counter(page for page, _ in visits)
top = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:3]
times = [seconds for _, seconds in visits]
by_page = defaultdict(list)
for page, seconds in visits:
    by_page[page].append(seconds)
averages = {page: round(statistics.mean(by_page[page]), 1) for page in sorted(by_page)}
longest = max(averages, key=averages.get)
report = {"visits": len(visits), "bad": bad, "top": [list(pair) for pair in top],
          "mean": round(statistics.mean(times), 1), "median": round(statistics.median(times), 1), "averages": averages}
with open("report.json", "w", encoding="utf-8") as f:
    json.dump(report, f, indent=2)
print(f"Visits: {len(visits)} ({bad} bad lines)")
print("Top pages:")
for page, n in top:
    print(f"  {page}: {n}")
print(f"Mean time: {statistics.mean(times):.1f}s")
print(f"Median time: {statistics.median(times):.1f}s")
print(f"Longest average: {longest} ({averages[longest]:.1f}s)")
print("Saved report.json")'''

DOWN = {"cat.jpg": "jpg", "essay.docx": "doc", "notes.txt": "hi\n", "dog.jpg": "jpg", "README": "read me\n", "list.txt": "milk\n"}

T3_FIXED = folder("downloads", DOWN) + r'''from collections import Counter
from pathlib import Path


def organise(folder):
    """Move each file into a subfolder named after its extension and return a Counter of the moves."""
    moved = Counter()
    for item in sorted(Path(folder).iterdir()):
        if not item.is_file():
            continue
        kind = item.suffix[1:].lower() or "other"
        target = Path(folder) / kind
        target.mkdir(exist_ok=True)
        shutil.move(str(item), str(target / item.name))
        moved[kind] += 1
    return moved


moved = organise("downloads")
lines = [f"{kind}: {n}" for kind, n in sorted(moved.items())]
Path("summary.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
for line in lines:
    print(line)
print("Files left at the top:", sum(1 for p in Path("downloads").iterdir() if p.is_file()))'''

T3_BROKEN = (T3_FIXED
             .replace("from collections import Counter", "from collection import Counter")
             .replace('kind = item.suffix[1:].lower() or "other"', 'kind = item.suffix.lower() or "other"')
             .replace("shutil.move(str(item), str(target / item.name))", "shutil.copy(str(item), str(target / item.name))"))
assert T3_BROKEN.count("collection import") == 1 and "item.suffix.lower()" in T3_BROKEN and "shutil.copy(" in T3_BROKEN

TEST = [
    task("advanced", "Requirements check", "Read `requirements.txt` (skip blank lines and comments). Write `as_tuple(version)`, `parse(line)`, which returns `(name, operator, version)` with operator `==`, `>=` or `\"\"` for a plain name, and `problem(name, op, version)`, which compares with INSTALLED and returns `None` or one of `missing`, `needs VERSION (have X)` (for `==`) or `needs VERSION or newer (have X)` (for `>=`, compared as numbers). Print each package's result, write a `python -m pip install REQUIREMENT` line to `todo.txt` for each problem, then print the summary:\n\n```\nrequests: OK\nflask: needs 3.0.0 or newer (have 2.3.3)\nrich: missing\nnumpy: OK\npandas: needs 2.2.1 (have 2.1.0)\n2 OK, 3 to fix\nWrote todo.txt\n```",
         requirements=["Compare versions as tuples of ints, never as text.", "Define as_tuple, parse and problem."], constraints=TESTRULES,
         starter=mk("requirements.txt", REQS) + 'INSTALLED = {"requests": "2.31.0", "flask": "2.3.3", "numpy": "1.26.10", "pandas": "2.1.0"}\n', solution=T1,
         out="requests: OK\nflask: needs 3.0.0 or newer (have 2.3.3)\nrich: missing\nnumpy: OK\npandas: needs 2.2.1 (have 2.1.0)\n2 OK, 3 to fix\nWrote todo.txt",
         tests=[T("todo.txt", "_file('todo.txt')", "python -m pip install flask>=3.0.0\npython -m pip install rich\npython -m pip install pandas==2.2.1\n", hidden=True),
                T("parse", "[list(parse('a==1.0')), list(parse(' b >= 2.1 ')), list(parse('c'))]", [["a", "==", "1.0"], ["b", ">=", "2.1"], ["c", "", ""]], hidden=True),
                T("problem", "[problem('numpy', '>=', '1.9.0'), problem('numpy', '>=', '1.27.0'), problem('flask', '==', '2.3.3'), problem('zzz', '', '')]", [None, "needs 1.27.0 or newer (have 1.26.10)", None, "missing"], hidden=True),
                T("as_tuple", "as_tuple('10.2.0')", [10, 2, 0], hidden=True)],
         hints=["Check for == and >= in the line to split it.", "numpy 1.26.10 is newer than 1.26.0: compare tuples, not strings."]),
    task("advanced", "Visit report", "Each line of `visits.log` is `PAGE SECONDS`; lines that don't fit are bad. Write `read_visits(filename)` returning the list of `(page, seconds)` pairs and the number of bad lines. Use `Counter` for the top 3 pages (ties in alphabetical order), `statistics` for the mean and median time, and `defaultdict(list)` to find each page's average time. Save `report.json` (indent=2) with `visits`, `bad`, `top` (`[page, count]` lists), `mean`, `median` and `averages` (page to average, rounded to 1 place). Print:\n\n```\nVisits: 8 (2 bad lines)\nTop pages:\n  home: 4\n  shop: 2\n  about: 1\nMean time: 18.0s\nMedian time: 13.0s\nLongest average: shop (37.5s)\nSaved report.json\n```",
         requirements=["Use Counter, defaultdict and the statistics module.", "Define read_visits."], constraints=TESTRULES,
         starter=mk("visits.log", LOG) + "import json\nimport statistics\nfrom collections import Counter, defaultdict\n", solution=T2,
         out="Visits: 8 (2 bad lines)\nTop pages:\n  home: 4\n  shop: 2\n  about: 1\nMean time: 18.0s\nMedian time: 13.0s\nLongest average: shop (37.5s)\nSaved report.json",
         tests=[T("report.json", "__import__('json').loads(_file('report.json'))", {"visits": 8, "bad": 2, "top": [["home", 4], ["shop", 2], ["about", 1]], "mean": 18.0, "median": 13.0, "averages": {"about": 5.0, "blog": 20.0, "home": 11.0, "shop": 37.5}}, hidden=True),
                T("read_visits", "(open('v2.log', 'w').write('a 1\\nb\\nc 2 3\\nd 4\\n'), [list(v) for v in read_visits('v2.log')[0]], read_visits('v2.log')[1])[1:]", [[["a", 1], ["d", 4]], 2], hidden=True),
                T("tools", "'Counter' in _SOURCE and 'defaultdict' in _SOURCE and 'statistics.' in _SOURCE", True, hidden=True)],
         hints=["parts[1].isdigit() tells you whether the time is a whole number.", "sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:3]"]),
    task("advanced", "Repair the file organiser", "This program moves each file in `downloads` into a subfolder named after its extension (`cat.jpg` → `downloads/jpg/cat.jpg`; files with no extension go to `other`), saves the counts in `summary.txt` and prints them. It has three bugs: a module name is misspelt, the folder names keep the dot (`.jpg`), and the files are copied instead of moved. Fix it so it prints:\n\n```\ndocx: 1\njpg: 2\nother: 1\ntxt: 2\nFiles left at the top: 0\n```",
         requirements=["Fix every bug; keep the function, the file names and the messages."], constraints=TESTRULES,
         starter=T3_BROKEN + "\n", solution=T3_FIXED,
         out="docx: 1\njpg: 2\nother: 1\ntxt: 2\nFiles left at the top: 0",
         tests=[T("summary.txt", "_file('summary.txt')", "docx: 1\njpg: 2\nother: 1\ntxt: 2\n", hidden=True),
                T("moved", "sorted(p.relative_to('downloads').as_posix() for p in Path('downloads').rglob('*') if p.is_file())", ["docx/essay.docx", "jpg/cat.jpg", "jpg/dog.jpg", "other/README", "txt/list.txt", "txt/notes.txt"], hidden=True),
                T("organise()", "(__import__('os').makedirs('d2', exist_ok=True), open('d2/a.PY', 'w').close(), dict(organise('d2')), sorted(p.name for p in Path('d2').iterdir()))[2:]", [{"py": 1}, ["py"]], hidden=True)],
         hints=["Read the error message first: which module can't be found?", "suffix[1:] drops the dot; shutil.move leaves nothing behind."]),
]

FILEMANAGER = r'''"""filemanager.py: a command-line file manager that works inside one folder."""
import shutil
from collections import Counter
from pathlib import Path

# Every command works inside this folder, never outside it
ROOT = Path("files")
HELP = "Commands: ls [FOLDER], mkdir NAME, write NAME TEXT, cat NAME, cp SRC DST, mv SRC DST, rm NAME, find TEXT, stats, tree, help, quit"
# The words each command needs after its name
USAGE = {"mkdir": "mkdir NAME", "write": "write NAME TEXT", "cat": "cat NAME", "cp": "cp SRC DST",
         "mv": "mv SRC DST", "rm": "rm NAME", "find": "find TEXT", "ls": "ls [FOLDER]"}
COUNTS = {"mkdir": [1], "cat": [1], "rm": [1], "find": [1], "cp": [2], "mv": [2], "ls": [0, 1]}


def safe_path(name):
    """Return the path for name inside ROOT, or None if it would point at ROOT or outside it."""
    path = ROOT / name
    # Resolving turns ".." and links into a real location we can check
    if ROOT.resolve() not in path.resolve().parents:
        return None
    return path


def size_text(n):
    """Return a size such as '1 byte' or '12 bytes'."""
    return f"{n} byte" if n == 1 else f"{n} bytes"


def sorted_items(folder):
    """Return a folder's contents: subfolders first, then files, each in name order."""
    return sorted(folder.iterdir(), key=lambda p: (p.is_file(), p.name))


def list_folder(folder):
    """Return one line per item in folder, or ['(empty)']."""
    lines = []
    for item in sorted_items(folder):
        if item.is_dir():
            lines.append(f"{item.name}/")
        else:
            lines.append(f"{item.name} ({size_text(item.stat().st_size)})")
    return lines or ["(empty)"]


def find_files(root, text):
    """Return the paths, relative to root and written with /, of files whose name contains text in any case."""
    return sorted(p.relative_to(root).as_posix() for p in root.rglob("*")
                  if p.is_file() and text.lower() in p.name.lower())


def folder_stats(root):
    """Return the number of files and folders, the total bytes and a Counter of file types under root."""
    files = [p for p in root.rglob("*") if p.is_file()]
    folders = [p for p in root.rglob("*") if p.is_dir()]
    types = Counter(p.suffix.lower() or "(none)" for p in files)
    return {"files": len(files), "folders": len(folders),
            "bytes": sum(p.stat().st_size for p in files), "types": types}


def tree_lines(folder, depth):
    """Return the contents of folder as lines indented two spaces per level."""
    lines = []
    for item in sorted_items(folder):
        if item.is_dir():
            lines.append("  " * depth + item.name + "/")
            lines.extend(tree_lines(item, depth + 1))
        else:
            lines.append("  " * depth + item.name)
    return lines


def destination(src, dst):
    """Return where src ends up: inside dst if dst is a folder, otherwise dst itself."""
    return dst / src.name if dst.is_dir() else dst


def copy_or_move(command, names):
    """Copy (cp) or move (mv) one file or folder, after checking both names."""
    src, dst = safe_path(names[0]), safe_path(names[1])
    if src is None or dst is None:
        print("Not allowed:", names[0] if src is None else names[1])
    elif command == "cp" and not src.is_file():
        print("No such file:", names[0])
    elif not src.exists():
        print("No such file or folder:", names[0])
    elif destination(src, dst).exists():
        print("Already exists:", destination(src, dst).relative_to(ROOT).as_posix())
    elif command == "cp":
        shutil.copy(src, destination(src, dst))
        print(f"Copied {names[0]} to {names[1]}")
    else:
        shutil.move(str(src), str(destination(src, dst)))
        print(f"Moved {names[0]} to {names[1]}")


def remove(name):
    """Delete a file, or a folder with everything in it."""
    path = safe_path(name)
    if path is None:
        print("Not allowed:", name)
    elif path.is_file():
        path.unlink()
        print("Deleted", name)
    elif path.is_dir():
        count = folder_stats(path)["files"]
        shutil.rmtree(path)
        print(f"Deleted folder {name} ({count} files)")
    else:
        print("No such file or folder:", name)


def write(name, text):
    """Save text and a newline in a file, making any folders it needs."""
    path = safe_path(name)
    if path is None:
        print("Not allowed:", name)
    elif path.is_dir():
        print(f"{name} is a folder")
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text + "\n", encoding="utf-8")
        print(f"Saved {name} ({size_text(path.stat().st_size)})")


def show_stats():
    """Print the counts, the total size and the file types, most common first."""
    stats = folder_stats(ROOT)
    print(f"Files: {stats['files']}, folders: {stats['folders']}, total: {size_text(stats['bytes'])}")
    types = sorted(stats["types"].items(), key=lambda pair: (-pair[1], pair[0]))
    print("Types:", ", ".join(f"{kind} {n}" for kind, n in types) if types else "none")


def run(line):
    """Carry out one command line. Return False when it's time to quit."""
    words = line.split()
    command, args = words[0].lower(), words[1:]
    if command == "quit":
        print("Goodbye!")
        return False
    if command in COUNTS and len(args) not in COUNTS[command] or command == "write" and len(args) < 2:
        print("Usage:", USAGE[command])
    elif command == "help":
        print(HELP)
    elif command == "ls":
        folder = safe_path(args[0]) if args else ROOT
        if folder is None or not folder.is_dir():
            print("No such folder:", args[0])
        else:
            for text in list_folder(folder):
                print(text)
    elif command == "mkdir":
        path = safe_path(args[0])
        if path is None:
            print("Not allowed:", args[0])
        elif path.exists():
            print("Already exists:", args[0])
        else:
            path.mkdir(parents=True)
            print("Created folder", args[0])
    elif command == "write":
        # Everything after the name is the text, spaces included
        name, text = line.split(maxsplit=2)[1:]
        write(name, text)
    elif command == "cat":
        path = safe_path(args[0])
        if path is None or not path.is_file():
            print("No such file:", args[0])
        else:
            print(path.read_text(encoding="utf-8"), end="")
    elif command in ("cp", "mv"):
        copy_or_move(command, args)
    elif command == "rm":
        remove(args[0])
    elif command == "find":
        print("\n".join(find_files(ROOT, args[0])) or "No matches")
    elif command == "stats":
        show_stats()
    elif command == "tree":
        print(f"{ROOT}/")
        for text in tree_lines(ROOT, 1):
            print(text)
    else:
        print("Unknown command (type help)")
    return True


def main():
    """Make the folder if needed, then run commands until quit."""
    ROOT.mkdir(exist_ok=True)
    print("=== FILE MANAGER ===")
    print(f"Working in {ROOT}/")
    print(HELP)
    while True:
        line = input("> ").strip()
        if line and not run(line):
            break


if __name__ == "__main__":
    main()'''

HELP = "Commands: ls [FOLDER], mkdir NAME, write NAME TEXT, cat NAME, cp SRC DST, mv SRC DST, rm NAME, find TEXT, stats, tree, help, quit"
HEAD = ["=== FILE MANAGER ===", "Working in files/", HELP]
RESET = "__import__('shutil').rmtree('files', ignore_errors=True)"

SESSION = "ls\nmkdir notes\nwrite notes/todo.txt buy milk\nwrite notes/ideas.md build a game\nwrite hello.txt Hello, world!\nls\nls notes\ncat notes/todo.txt\ncp hello.txt notes\ncp hello.txt notes\ncp hello.txt copy.txt\ncat missing.txt\nmv copy.txt notes/old.txt\nfind TXT\nmkdir archive\nmv notes archive\ntree\nstats\nrm archive/notes/hello.txt\nrm ../secret.txt\ncp hello.txt\nfly\nrm archive\nls\nquit\n"


def lines_after(session, start=3):
    """Test expression: reset the folder, run a session and return its lines from `start`."""
    return f"({RESET}, run_program({session!r}))[1].split(chr(10))[{start}:]"


PROJECT = project(
    "File management application",
    "Build a command-line file manager that creates, reads, copies, moves, finds and deletes files and folders, all safely inside one `files` folder. It reports statistics with a Counter and draws the folder as a tree. It brings Module 12 together: pathlib, shutil and collections from the standard library, small reusable functions, and a module that only starts its menu when run directly.",
    objectives=[
        "Use pathlib and shutil to manage real files and folders.",
        "Use collections.Counter to summarise data.",
        "Keep every path safely inside one folder.",
        "Write a program that is also an importable module, using `if __name__ == \"__main__\":`.",
    ],
    requirements=[
        "Starts with a docstring and has at least three comments; every function has a docstring.",
        "Imports `shutil`, `Counter` from collections and `Path` from pathlib. A constant `ROOT = Path(\"files\")` names the working folder, which `main()` creates if it's missing.",
        "The menu starts only through `if __name__ == \"__main__\": main()`.",
        "`safe_path(name)` returns `ROOT / name`, or `None` if that path (once resolved) is ROOT itself or outside ROOT. Every command that takes a name uses it and prints `Not allowed: NAME` when it returns None (`cat` and `ls` print their own not-found message instead).",
        "`size_text(n)` returns `1 byte` or `N bytes`. `list_folder(folder)` returns one line per item: folders as `NAME/` first, then files as `NAME (SIZE)`, each group in name order, or `[\"(empty)\"]`.",
        "`find_files(root, text)` returns the sorted paths (relative to root, written with `/`) of files whose name contains text in any case. `folder_stats(root)` returns a dictionary with `files`, `folders`, `bytes` and `types` (a Counter of lower-case extensions, `(none)` for files without one), counting everything inside root.",
        "Commands after the prompt `> ` until `quit` (which prints `Goodbye!`): `help`; `ls [FOLDER]`; `mkdir NAME` (`Created folder NAME` or `Already exists: NAME`); `write NAME TEXT` (saves TEXT and a newline, making folders as needed: `Saved NAME (SIZE)`); `cat NAME` (prints the file, or `No such file: NAME`); `cp SRC DST` and `mv SRC DST` (into DST if it's a folder: `Copied SRC to DST`, `Moved SRC to DST`; `cp` needs a file, `mv` also moves folders; an existing target prints `Already exists: PATH`); `rm NAME` (`Deleted NAME`, or `Deleted folder NAME (N files)` for a folder and everything in it); `find TEXT` (one path per line, or `No matches`); `stats`; `tree`.",
        "Missing sources print `No such file or folder: NAME` (`No such folder: NAME` for ls). The wrong number of words prints `Usage: ` and the command's pattern from the help line; anything else prints `Unknown command (type help)`.",
        "`stats` prints `Files: N, folders: M, total: SIZE` and `Types: ` with each extension and count, most common first, ties in alphabetical order (or `Types: none`). `tree` prints `files/` then every item indented two spaces per level, folders first.",
    ],
    features=[
        "Create, read, copy, move and delete files and folders.",
        "Search by name and summarise the folder with a Counter.",
        "A tree view of the whole folder.",
        "A safety check that never lets a command touch anything outside `files`.",
    ],
    steps=[
        "Create `filemanager.py` with the docstring, imports, ROOT and the help text.",
        "Write `safe_path` and `size_text`, and test them with names such as `a.txt`, `../x` and `.`.",
        "Write `list_folder`, `find_files`, `folder_stats` and a tree function, and test them on a small folder.",
        "Write `main()` with the command loop: start with ls, mkdir, write and cat, then cp, mv, rm, find, stats and tree.",
        "Add the usage and error messages, and finish with `if __name__ == \"__main__\": main()`.",
        "Run the sample session after deleting the files folder, and compare every line.",
    ],
    expected=D('''
        === FILE MANAGER ===
        Working in files/
        Commands: ls [FOLDER], mkdir NAME, write NAME TEXT, cat NAME, cp SRC DST, mv SRC DST, rm NAME, find TEXT, stats, tree, help, quit
        > ls
        (empty)
        > mkdir notes
        Created folder notes
        > write notes/todo.txt buy milk
        Saved notes/todo.txt (9 bytes)
        > write notes/ideas.md build a game
        Saved notes/ideas.md (13 bytes)
        > write hello.txt Hello, world!
        Saved hello.txt (14 bytes)
        > ls
        notes/
        hello.txt (14 bytes)
        > ls notes
        ideas.md (13 bytes)
        todo.txt (9 bytes)
        > cat notes/todo.txt
        buy milk
        > cp hello.txt notes
        Copied hello.txt to notes
        > cp hello.txt notes
        Already exists: notes/hello.txt
        > cp hello.txt copy.txt
        Copied hello.txt to copy.txt
        > cat missing.txt
        No such file: missing.txt
        > mv copy.txt notes/old.txt
        Moved copy.txt to notes/old.txt
        > find TXT
        hello.txt
        notes/hello.txt
        notes/old.txt
        notes/todo.txt
        > mkdir archive
        Created folder archive
        > mv notes archive
        Moved notes to archive
        > tree
        files/
          archive/
            notes/
              hello.txt
              ideas.md
              old.txt
              todo.txt
          hello.txt
        > stats
        Files: 5, folders: 2, total: 64 bytes
        Types: .txt 4, .md 1
        > rm archive/notes/hello.txt
        Deleted archive/notes/hello.txt
        > rm ../secret.txt
        Not allowed: ../secret.txt
        > cp hello.txt
        Usage: cp SRC DST
        > fly
        Unknown command (type help)
        > rm archive
        Deleted folder archive (3 files)
        > ls
        hello.txt (14 bytes)
        > quit
        Goodbye!
    ''').rstrip("\n"),
    testing=[
        "Delete the files folder, run the sample commands and compare every line with the expected output.",
        "Run it again and type `ls`: hello.txt is still there, because the files are real.",
        "Try names such as `../x.txt`, `/tmp/x` and `.`: each must print `Not allowed`.",
        "Import your module from another program: the menu must not start.",
        "Submit: sample tests check the first lines and the line count; hidden tests run other sessions, look at the files left in the folder and call your functions.",
    ],
    assessment=[
        "Correct output for the sample session (30%).",
        "Correct output and files for other sessions, including the safety checks (35%).",
        "Correct results from safe_path, size_text, list_folder, find_files and folder_stats (20%).",
        "Docstrings, comments, the __main__ check and use of pathlib, shutil and Counter (15%).",
        "Pass mark: all tests pass.",
    ],
    constraints=["Use only what Modules 1 to 12 taught.", "No command may read, change or delete anything outside the files folder."],
    stdin=SESSION,
    starter=r'''"""filemanager.py: a command-line file manager that works inside one folder."""
import shutil
from collections import Counter
from pathlib import Path

# Every command works inside this folder, never outside it
ROOT = Path("files")
HELP = "Commands: ls [FOLDER], mkdir NAME, write NAME TEXT, cat NAME, cp SRC DST, mv SRC DST, rm NAME, find TEXT, stats, tree, help, quit"


def safe_path(name):
    """Return the path for name inside ROOT, or None if it would point at ROOT or outside it."""
    # TODO: compare ROOT.resolve() with the resolved path's parents
    return None


def size_text(n):
    """Return a size such as '1 byte' or '12 bytes'."""
    # TODO


def main():
    """Make the folder if needed, then run commands until quit."""
    ROOT.mkdir(exist_ok=True)
    print("=== FILE MANAGER ===")
    print(f"Working in {ROOT}/")
    print(HELP)
    # TODO: the command loop


if __name__ == "__main__":
    main()
''',
    solution=FILEMANAGER,
    tests=[T("quit at once", f"({RESET}, run_program('quit\\n'))[1].split(chr(10))", HEAD + ["> quit", "Goodbye!"], hidden=True),
           T("write, ls and cat", lines_after("write a.txt hi\nwrite b/c.md x y\nls\ncat a.txt\nls b\nquit\n"),
             ["> write a.txt hi", "Saved a.txt (3 bytes)", "> write b/c.md x y", "Saved b/c.md (4 bytes)", "> ls", "b/", "a.txt (3 bytes)", "> cat a.txt", "hi", "> ls b", "c.md (4 bytes)", "> quit", "Goodbye!"], hidden=True),
           T("files on disk", f"({RESET}, run_program('write a.txt hi\\nmkdir d\\ncp a.txt d\\nmv a.txt d/z.txt\\nquit\\n'), sorted(p.relative_to('files').as_posix() for p in Path('files').rglob('*')), _file('files/d/z.txt'))[2:]",
             [["d", "d/a.txt", "d/z.txt"], "hi\n"], hidden=True),
           T("kept between runs", f"({RESET}, run_program('write keep.txt 1\\nquit\\n'), run_program('ls\\nquit\\n'))[2].split(chr(10))[3:5]", ["> ls", "keep.txt (2 bytes)"], hidden=True),
           T("safety", lines_after("rm ..\nrm .\nwrite ../x_out.txt hi\ncat ../x_out.txt\nmkdir /tmp/zz_fm\ncp ../x a\nquit\n") + " + [__import__('os').path.exists('x_out.txt')]",
             ["> rm ..", "Not allowed: ..", "> rm .", "Not allowed: .", "> write ../x_out.txt hi", "Not allowed: ../x_out.txt", "> cat ../x_out.txt", "No such file: ../x_out.txt", "> mkdir /tmp/zz_fm", "Not allowed: /tmp/zz_fm", "> cp ../x a", "Not allowed: ../x", "> quit", "Goodbye!", False], hidden=True),
           T("errors and usage", lines_after("cat nope\nrm nope\nls nope\nmkdir\nwrite a.txt\ncp a b c\nmv x y\nfind zz\nstats\nhello\nhelp\nquit\n"),
             ["> cat nope", "No such file: nope", "> rm nope", "No such file or folder: nope", "> ls nope", "No such folder: nope", "> mkdir", "Usage: mkdir NAME", "> write a.txt", "Usage: write NAME TEXT", "> cp a b c", "Usage: cp SRC DST", "> mv x y", "No such file or folder: x", "> find zz", "No matches", "> stats", "Files: 0, folders: 0, total: 0 bytes", "Types: none", "> hello", "Unknown command (type help)", "> help", HELP, "> quit", "Goodbye!"], hidden=True),
           T("stats, tree and find", lines_after("write a.txt 1234\nwrite b/c.TXT x\nwrite b/d/e x\nwrite f.md abc\nstats\ntree\nfind E\nrm b\nls\nquit\n", 11),
             ["> stats", "Files: 4, folders: 2, total: 13 bytes", "Types: .txt 2, (none) 1, .md 1", "> tree", "files/", "  b/", "    d/", "      e", "    c.TXT", "  a.txt", "  f.md", "> find E", "b/d/e", "> rm b", "Deleted folder b (2 files)", "> ls", "a.txt (5 bytes)", "f.md (4 bytes)", "> quit", "Goodbye!"], hidden=True),
           T("functions", f"({RESET}, ROOT.mkdir(), (ROOT / 'x').mkdir(), (ROOT / 'x' / 'Big.TXT').write_text('abcd'), (ROOT / 'y').write_text(''), [size_text(1), size_text(0), safe_path('../q'), safe_path('.'), safe_path('a/b').as_posix(), list_folder(ROOT), list_folder(ROOT / 'x'), find_files(ROOT, 'big'), {{k: (dict(v) if k == 'types' else v) for k, v in folder_stats(ROOT).items()}}])[5]",
             ["1 byte", "0 bytes", None, None, "files/a/b", ["x/", "y (0 bytes)"], ["Big.TXT (4 bytes)"], ["x/Big.TXT"], {"files": 2, "folders": 1, "bytes": 4, "types": {".txt": 1, "(none)": 1}}], hidden=True),
           T("starts with a docstring", "isinstance(_tree().body[0], __import__('ast').Expr) and isinstance(_tree().body[0].value.value, str)", True, hidden=True),
           T("three comments", "_comments() >= 3", True, hidden=True),
           T("__main__ check and modules", "'__main__' in _SOURCE and {'shutil', 'collections', 'pathlib'} <= _imported() and 'Counter(' in _SOURCE", True, hidden=True)],
    hints=["Write and test safe_path first: every command depends on it.", "Path.rglob(\"*\") visits everything inside a folder, at every level.", "Sort folder contents with key=lambda p: (p.is_file(), p.name) to put folders first."],
)

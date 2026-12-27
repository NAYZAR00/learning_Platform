"""Module 12, lessons 5-6: pip and Virtual environments."""
from lib import *
from m11_l1_2 import INP, mk
from m11_l3_4 import wrote
from m12_l1_2 import MOD, imports

PIPC = MOD + ["The exercises run without internet, so they work with package names, versions and files instead of installing anything."]

REQS = "# web tools\nrequests==2.31.0\n\nflask>=3.0\nrich\n# data\npandas==2.2.1\n"

L5 = lesson(
    title="pip",
    minutes=40,
    objectives=[
        "Explain what PyPI and pip are.",
        "Install, upgrade and remove packages with pip commands.",
        "Read and compare version numbers.",
        "Record a project's packages in requirements.txt.",
        "Check from Python whether a package is installed.",
    ],
    intro=P("""
        The standard library is big, but the wider Python world is far bigger: over half a million packages for web apps, games, data science, AI and more.

        They live on **PyPI**, the Python Package Index, and **pip** is the tool that downloads and installs them.
    """),
    definition=P("""
        **pip** is Python's package installer. You run it in a terminal (not inside a Python program):

        ```
        python -m pip install requests
        ```

        It downloads the package from **PyPI**, installs it, and installs anything it depends on. Then `import requests` works.
    """),
    why=P("""
        - **Power**: use expert-built tools instead of writing everything yourself.
        - **Repeatable**: a `requirements.txt` lets anyone install the same packages.
        - **Up to date**: upgrade a package with one command.
    """),
    how=P("""
        1. `python -m pip install NAME` installs the newest version.
        2. `python -m pip install NAME==1.2.3` installs an exact version.
        3. `python -m pip install --upgrade NAME` upgrades; `python -m pip uninstall NAME` removes.
        4. `python -m pip list` shows what's installed; `python -m pip freeze > requirements.txt` saves exact versions.
        5. `python -m pip install -r requirements.txt` installs everything in the file.

        Writing `python -m pip` (rather than plain `pip`) makes sure pip installs into the Python you actually run.
    """),
    syntax=dict(
        code=D('''
            # In a terminal, not in Python:
            #   python -m pip install requests==2.31.0
            #   python -m pip freeze > requirements.txt

            import importlib.util
            print(importlib.util.find_spec("json") is not None)
        '''),
        notes=[
            "pip commands go in a terminal...",
            "...this installs an exact version...",
            "...this saves what's installed.",
            "From Python you can check what's installed.",
            "True: json is available.",
        ],
    ),
    explanation=[
        dict(heading="PyPI and pip", body=P("""
            - **PyPI** (pypi.org) is the public library of Python packages.
            - **pip** downloads from it and installs into your Python.
            - A package's **install name** and **import name** can differ: `pip install beautifulsoup4`, then `import bs4`.
        """)),
        dict(heading="Installing packages", body=P("""
            ```
            python -m pip install rich
            python -m pip install --upgrade rich
            python -m pip uninstall rich
            python -m pip show rich        # version, summary, dependencies
            ```

            Only install packages you trust: anyone can publish to PyPI, so check the name carefully.
        """)),
        dict(heading="Versions", body=P("""
            Versions look like `MAJOR.MINOR.PATCH`, e.g. `2.31.0`:

            - **patch**: bug fixes
            - **minor**: new features, nothing broken
            - **major**: changes that can break your code

            Compare versions as numbers, not text: `"1.10.0" < "1.9.0"` is True as text but wrong as versions. Split on dots and compare tuples of ints.
        """)),
        dict(heading="requirements.txt", body=P("""
            ```
            # requirements.txt
            requests==2.31.0     # exactly this version
            flask>=3.0           # this version or newer
            rich                 # any version
            ```

            Commit it with your code. Others run `python -m pip install -r requirements.txt` to get the same packages.
        """)),
        dict(heading="Checking what's installed", body=P("""
            ```
            import importlib.util
            importlib.util.find_spec("pandas") is not None   # installed?

            try:
                import rich
            except ModuleNotFoundError:
                print("Run: python -m pip install rich")
            ```
        """)),
    ],
    examples=[
        example("Is it installed?", '''
            import importlib.util

            for name in ["json", "surely_not_a_package_xyz"]:
                found = importlib.util.find_spec(name) is not None
                print(name, "installed" if found else "missing")
        ''', "json installed\nsurely_not_a_package_xyz missing", [
            "find_spec looks for a module without importing it.",
            "Two names to check.",
            "None means Python can't find it.",
            "Report each one.",
        ]),
        example("Reading a pinned requirement", '''
            line = "requests==2.31.0"
            name, version = line.split("==")
            print(name, version)
        ''', "requests 2.31.0", [
            "A line from requirements.txt.",
            "Split at ==.",
            "The package and its exact version.",
        ]),
        example("Comparing versions properly", '''
            a, b = "1.10.0", "1.9.0"
            print(a > b)
            print(tuple(int(p) for p in a.split(".")) > tuple(int(p) for p in b.split(".")))
        ''', "False\nTrue", [
            "Two versions: 1.10 is newer.",
            "As text, \"1\" < \"9\", so this is wrong.",
            "As tuples of numbers, (1, 10, 0) > (1, 9, 0): right.",
        ]),
        example("Reading requirements.txt", '''
            with open("requirements.txt", "w", encoding="utf-8") as f:
                f.write("# tools\\nrequests==2.31.0\\n\\nrich\\n")

            with open("requirements.txt", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#"):
                        print(line)
        ''', "requests==2.31.0\nrich", [
            "Setup: a small requirements file...",
            "...with a comment and a blank line.",
            "Read it.",
            "Each line...",
            "...without spaces and newlines.",
            "Skip blanks and comments...",
            "...and show the requirements.",
        ]),
        example("Building pip commands", '''
            packages = ["requests", "rich"]
            print("python -m pip install " + " ".join(packages))
            print("python -m pip install -r requirements.txt")
        ''', "python -m pip install requests rich\npython -m pip install -r requirements.txt", [
            "Packages a project needs.",
            "One command installs them all.",
            "Or install from the file.",
        ]),
    ],
    applications=[
        dict(title="Web apps", body="flask and django are installed with pip."),
        dict(title="Data science", body="pandas, numpy and matplotlib come from PyPI."),
        dict(title="Games", body="pygame for graphics and sound."),
        dict(title="Sharing projects", body="requirements.txt tells others what to install."),
    ],
    comparison=dict(
        title="Requirement styles",
        intro="How strict to be.",
        columns=["Line", "Means", "Use when"],
        rows=[
            ["`rich`", "any version", "quick experiments"],
            ["`flask>=3.0`", "3.0 or newer", "libraries that should allow upgrades"],
            ["`requests==2.31.0`", "exactly this", "apps that must behave the same everywhere"],
        ],
    ),
    mistakes=[
        mistake("Running pip inside Python", '''
            >>> pip install requests      # SyntaxError
        ''', '''
            $ python -m pip install requests
        ''', "pip is a terminal command."),
        mistake("Comparing versions as text", '''
            "1.10.0" > "1.9.0"      # False
        ''', '''
            (1, 10, 0) > (1, 9, 0)  # True
        ''', "Turn versions into tuples of ints."),
        mistake("A misspelt package name", '''
            pip install reqeusts     # a different (maybe harmful) package
        ''', '''
            pip install requests
        ''', "Check names carefully: typo-squatting is real."),
        mistake("Forgetting to record packages", '''
            # works on your computer, fails on your friend's
        ''', '''
            python -m pip freeze > requirements.txt
        ''', "Keep requirements.txt with your code."),
    ],
    best=[
        "Use python -m pip so pip matches your Python.",
        "Pin exact versions for apps you ship.",
        "Keep requirements.txt with your code.",
        "Install only packages you trust, spelt correctly.",
        "Install into a virtual environment (next lesson).",
    ],
    summary=[
        "PyPI hosts packages; pip installs them.",
        "pip install, --upgrade, uninstall, list, show and freeze.",
        "Versions are MAJOR.MINOR.PATCH; compare them as numbers.",
        "requirements.txt records what a project needs.",
        "importlib.util.find_spec checks whether something is installed.",
    ],
    quiz=[
        output('''
            print("1.10.0" > "1.9.0")
        ''', ["False", "True", "Error"], 0, "Text is compared character by character: \"1\" < \"9\".",
            whys={1: "That's true for versions, not for text.", 2: "Strings can be compared."}, topic="Versions"),
        output('''
            v = "2.31.0"
            print(tuple(int(p) for p in v.split(".")))
        ''', ["(2, 31, 0)", "('2', '31', '0')", "[2, 31, 0]"], 0, "A tuple of ints.",
            whys={1: "int() converts each part.", 2: "tuple() makes a tuple."}, topic="Versions"),
        output('''
            import importlib.util
            print(importlib.util.find_spec("no_such_pkg_q1"))
        ''', ["None", "False", "ModuleNotFoundError"], 0, "find_spec returns None when nothing is found.",
            whys={1: "It returns None, not False.", 2: "find_spec doesn't raise."}, topic="Checking what's installed"),
        output('''
            line = "flask>=3.0"
            print(line.split(">="))
        ''', ["['flask', '3.0']", "['flask>=3.0']", "('flask', '3.0')"], 0, "Split at the operator.",
            whys={1: "The line contains >=.", 2: "split returns a list."}, topic="requirements.txt"),
        choice("Where do you type `python -m pip install rich`?", ["In a terminal", "Inside a Python program", "In requirements.txt", "On pypi.org"], 0,
               "pip is a command-line tool.", whys={1: "It's not Python code.", 2: "That file only lists names.", 3: "The website is where packages live."}, topic="Installing packages"),
        choice("Which line installs everything a project lists?", ["python -m pip install -r requirements.txt", "python -m pip install requirements.txt", "python -m pip freeze", "import requirements"], 0,
               "-r reads the file.", whys={1: "Without -r pip looks for a package called requirements.txt.", 2: "freeze lists what's installed.", 3: "That's not how files are read."}, topic="requirements.txt"),
        error('''
            line = "rich"
            name, version = line.split("==")
            print(name)
        ''', 1, "An unpinned line has no ==, so there's only one part to unpack.", raises="ValueError", topic="requirements.txt"),
        blanks("Complete the code so it prints `True` for an installed module.", '''
            import importlib.___
            print(importlib.util.find_spec("csv") ___ None)
        ''', ["util", "is not", "is", "metadata"], ["util", "is not"], "find_spec(...) is not None", expect="True", topic="Checking what's installed"),
        match([["pip install x", "Adds a package"], ["pip uninstall x", "Removes a package"], ["pip freeze", "Lists exact installed versions"], ["pip install -r file", "Installs from a list"]],
              prompt="Match each command to what it does.", topic="Installing packages"),
        arrange("Arrange the lines so the program prints `newer`.", ['a = "1.10.0"', 'b = "1.9.0"', 'ta = tuple(int(p) for p in a.split("."))', 'tb = tuple(int(p) for p in b.split("."))', 'print("newer" if ta > tb else "older")'],
                "Convert both, then compare.", expect="newer", topic="Versions"),
        write("Print the install command for the packages `rich` and `pandas` (in that order), joined with spaces after `python -m pip install`.", "python -m pip install rich pandas", '''
            packages = ["rich", "pandas"]
            print("python -m pip install " + " ".join(packages))
        ''', "\" \".join(packages)", topic="PyPI and pip"),
    ],
    tasks=[
        task("easy", "Installed or missing", "Use `importlib.util.find_spec` to print whether each module in NAMES is installed:\n\n```\njson: installed\ncsv: installed\nmade_up_pkg_xyz: missing\n```",
             requirements=["Use find_spec."], constraints=PIPC, starter='NAMES = ["json", "csv", "made_up_pkg_xyz"]\n',
             solution='import importlib.util\n\nNAMES = ["json", "csv", "made_up_pkg_xyz"]\nfor name in NAMES:\n    found = importlib.util.find_spec(name) is not None\n    print(f"{name}: {\'installed\' if found else \'missing\'}")', out="json: installed\ncsv: installed\nmade_up_pkg_xyz: missing", tests=[T("find_spec", "_calls('find_spec') >= 1", True, hidden=True)], hints=["import importlib.util", "find_spec(name) is not None"]),
        task("easy", "Read a pin", "Split the requirement PIN into the package and its version:\n\n```\nPackage: flask\nVersion: 3.0.2\n```",
             requirements=["Split at ==."], constraints=PIPC, starter='PIN = "flask==3.0.2"\n',
             solution='PIN = "flask==3.0.2"\nname, version = PIN.split("==")\nprint("Package:", name)\nprint("Version:", version)', out="Package: flask\nVersion: 3.0.2", hints=["PIN.split(\"==\")", "Unpack into two names."]),
        task("easy", "One install command", "Print one pip command that installs every package in PACKAGES:\n\n```\npython -m pip install requests rich pandas\n```",
             requirements=["Use join."], constraints=PIPC, starter='PACKAGES = ["requests", "rich", "pandas"]\n',
             solution='PACKAGES = ["requests", "rich", "pandas"]\nprint("python -m pip install " + " ".join(PACKAGES))', out="python -m pip install requests rich pandas", tests=[T("join", "_calls('join') >= 1", True, hidden=True)], hints=["\" \".join(PACKAGES)", "Start with \"python -m pip install \"."]),
        task("easy", "Version to numbers", "Write `as_tuple(version)` that turns `\"2.31.0\"` into `(2, 31, 0)`. Print it for each version in VERSIONS:\n\n```\n(2, 31, 0)\n(1, 10, 2)\n(3, 0, 0)\n```",
             requirements=["Return a tuple of ints."], constraints=PIPC, starter='VERSIONS = ["2.31.0", "1.10.2", "3.0.0"]\n',
             solution='VERSIONS = ["2.31.0", "1.10.2", "3.0.0"]\n\n\ndef as_tuple(version):\n    return tuple(int(part) for part in version.split("."))\n\n\nfor v in VERSIONS:\n    print(as_tuple(v))', out="(2, 31, 0)\n(1, 10, 2)\n(3, 0, 0)", tests=[T("other", "as_tuple('10.0')", (10, 0), hidden=True)], hints=["version.split(\".\")", "tuple(int(part) for part in ...)"]),
        task("easy", "Write requirements.txt", "Write PINS to `requirements.txt` as `name==version` lines in alphabetical order, then print the count:\n\n```\nWrote 3 requirements\n```",
             requirements=["Sorted by name."], constraints=PIPC, starter='PINS = {"rich": "13.7.1", "flask": "3.0.2", "requests": "2.31.0"}\n',
             solution='PINS = {"rich": "13.7.1", "flask": "3.0.2", "requests": "2.31.0"}\nwith open("requirements.txt", "w", encoding="utf-8") as f:\n    for name in sorted(PINS):\n        f.write(f"{name}=={PINS[name]}\\n")\nprint("Wrote", len(PINS), "requirements")', out="Wrote 3 requirements", tests=[wrote("requirements.txt", "flask==3.0.2\nrequests==2.31.0\nrich==13.7.1\n")], hints=["sorted(PINS) gives the names in order.", "f\"{name}=={PINS[name]}\\n\""]),
        task("intermediate", "List the requirements", "Read `requirements.txt`, skipping blank lines and comments, and print the package names (without versions or operators) and the count:\n\n```\nrequests\nflask\nrich\npandas\n4 packages\n```",
             requirements=["Handle ==, >= and plain names."], constraints=PIPC, starter=mk("requirements.txt", REQS),
             solution=mk("requirements.txt", REQS) + 'names = []\nwith open("requirements.txt", encoding="utf-8") as f:\n    for line in f:\n        line = line.strip()\n        if not line or line.startswith("#"):\n            continue\n        for op in ["==", ">="]:\n            line = line.split(op)[0]\n        names.append(line)\nfor name in names:\n    print(name)\nprint(len(names), "packages")',
             out="requests\nflask\nrich\npandas\n4 packages", tests=[T("strip", "'#' in _SOURCE", True, hidden=True)], hints=["Skip lines that are empty or start with #.", "split(\"==\")[0] keeps the name."]),
        task("intermediate", "Which is newer?", "Write `newer(a, b)` that returns the newer of two versions, comparing tuples of ints. Print it for each pair:\n\n```\n1.10.0\n2.0.1\n3.2.0\n```",
             requirements=["Compare as numbers, not text."], constraints=PIPC, starter='PAIRS = [("1.10.0", "1.9.2"), ("2.0.0", "2.0.1"), ("3.2.0", "3.2.0")]\n',
             solution='PAIRS = [("1.10.0", "1.9.2"), ("2.0.0", "2.0.1"), ("3.2.0", "3.2.0")]\n\n\ndef as_tuple(version):\n    return tuple(int(p) for p in version.split("."))\n\n\ndef newer(a, b):\n    return a if as_tuple(a) >= as_tuple(b) else b\n\n\nfor a, b in PAIRS:\n    print(newer(a, b))', out="1.10.0\n2.0.1\n3.2.0", tests=[T("tricky", "newer('0.9.9', '0.10.0')", "0.10.0", hidden=True)], hints=["Text comparison gets 1.10 vs 1.9 wrong.", "Compare tuples of ints."]),
        task("intermediate", "Parse any requirement", "Write `parse(line)` returning `(name, operator, version)`: operator is `==`, `>=` or `<=`, or `(name, \"\", \"\")` for a plain name. Print it for LINES:\n\n```\n('requests', '==', '2.31.0')\n('flask', '>=', '3.0')\n('numpy', '<=', '1.26.4')\n('rich', '', '')\n```",
             requirements=["Check each operator."], constraints=PIPC, starter='LINES = ["requests==2.31.0", "flask>=3.0", "numpy<=1.26.4", "rich"]\n',
             solution='LINES = ["requests==2.31.0", "flask>=3.0", "numpy<=1.26.4", "rich"]\n\n\ndef parse(line):\n    for op in ["==", ">=", "<="]:\n        if op in line:\n            name, version = line.split(op)\n            return (name.strip(), op, version.strip())\n    return (line.strip(), "", "")\n\n\nfor line in LINES:\n    print(parse(line))',
             out="('requests', '==', '2.31.0')\n('flask', '>=', '3.0')\n('numpy', '<=', '1.26.4')\n('rich', '', '')", tests=[T("spaces", "parse(' pandas == 2.2.1 ')", ("pandas", "==", "2.2.1"), hidden=True)], hints=["Try each operator in turn.", "Strip spaces from both parts."]),
        task("intermediate", "Outdated packages", "Compare INSTALLED with LATEST and print the packages that need upgrading, alphabetically, as `name: old -> new`, then the count:\n\n```\nflask: 2.3.3 -> 3.0.2\nrequests: 2.30.0 -> 2.31.0\n2 to upgrade\n```",
             requirements=["Compare versions as numbers."], constraints=PIPC, starter='INSTALLED = {"requests": "2.30.0", "rich": "13.7.1", "flask": "2.3.3", "numpy": "1.26.10"}\nLATEST = {"requests": "2.31.0", "rich": "13.7.1", "flask": "3.0.2", "numpy": "1.26.4"}\n',
             solution='INSTALLED = {"requests": "2.30.0", "rich": "13.7.1", "flask": "2.3.3", "numpy": "1.26.10"}\nLATEST = {"requests": "2.31.0", "rich": "13.7.1", "flask": "3.0.2", "numpy": "1.26.4"}\n\n\ndef as_tuple(version):\n    return tuple(int(p) for p in version.split("."))\n\n\ncount = 0\nfor name in sorted(INSTALLED):\n    old, new = INSTALLED[name], LATEST[name]\n    if as_tuple(new) > as_tuple(old):\n        print(f"{name}: {old} -> {new}")\n        count += 1\nprint(count, "to upgrade")',
             out="flask: 2.3.3 -> 3.0.2\nrequests: 2.30.0 -> 2.31.0\n2 to upgrade", hints=["numpy 1.26.10 is newer than 1.26.4: text comparison would get this wrong.", "Only print when the latest is bigger."]),
        task("intermediate", "Tidy a freeze", "FREEZE is the output of `pip freeze`, in a messy order with mixed case. Write it to `requirements.txt` in lower case, sorted by name, and print the count:\n\n```\nSaved 4 pinned packages\n```",
             requirements=["Lower case, sorted."], constraints=PIPC, starter='FREEZE = "Rich==13.7.1\\nrequests==2.31.0\\nFlask==3.0.2\\nclick==8.1.7\\n"\n',
             solution='FREEZE = "Rich==13.7.1\\nrequests==2.31.0\\nFlask==3.0.2\\nclick==8.1.7\\n"\nlines = sorted(line.lower() for line in FREEZE.splitlines() if line)\nwith open("requirements.txt", "w", encoding="utf-8") as f:\n    for line in lines:\n        f.write(line + "\\n")\nprint("Saved", len(lines), "pinned packages")', out="Saved 4 pinned packages", tests=[wrote("requirements.txt", "click==8.1.7\nflask==3.0.2\nrequests==2.31.0\nrich==13.7.1\n")], hints=["splitlines() gives one line each.", "sorted(line.lower() for ...)"]),
        task("advanced", "Does it satisfy?", "Write `satisfies(version, spec)` where spec is an operator (`==`, `!=`, `>=`, `<=`, `>`, `<`) followed by a version. Compare as tuples. Print the TABLE results:\n\n```\n2.31.0 ==2.31.0 True\n2.31.0 >=3.0.0 False\n1.10.0 >1.9.0 True\n3.0.0 <3.0.0 False\n1.2.3 !=1.2.4 True\n```",
             requirements=["Check two-character operators before one-character ones."], constraints=PIPC, starter='TABLE = [("2.31.0", "==2.31.0"), ("2.31.0", ">=3.0.0"), ("1.10.0", ">1.9.0"), ("3.0.0", "<3.0.0"), ("1.2.3", "!=1.2.4")]\n',
             solution='TABLE = [("2.31.0", "==2.31.0"), ("2.31.0", ">=3.0.0"), ("1.10.0", ">1.9.0"), ("3.0.0", "<3.0.0"), ("1.2.3", "!=1.2.4")]\n\n\ndef as_tuple(version):\n    return tuple(int(p) for p in version.split("."))\n\n\ndef satisfies(version, spec):\n    for op in ["==", "!=", ">=", "<=", ">", "<"]:\n        if spec.startswith(op):\n            v, target = as_tuple(version), as_tuple(spec[len(op):])\n            if op == "==":\n                return v == target\n            if op == "!=":\n                return v != target\n            if op == ">=":\n                return v >= target\n            if op == "<=":\n                return v <= target\n            if op == ">":\n                return v > target\n            return v < target\n    raise ValueError(f"bad spec: {spec}")\n\n\nfor version, spec in TABLE:\n    print(version, spec, satisfies(version, spec))',
             out="2.31.0 ==2.31.0 True\n2.31.0 >=3.0.0 False\n1.10.0 >1.9.0 True\n3.0.0 <3.0.0 False\n1.2.3 !=1.2.4 True", tests=[T("more", "[satisfies('2.0.0', '<=2.0.0'), satisfies('0.10.0', '<0.9.0'), _raises(satisfies, '1.0.0', '~1.0.0')]", [True, False, "ValueError"], hidden=True)], hints=["Check \">=\" before \">\", or \">=3\" looks like \">\" plus \"=3\".", "spec[len(op):] is the version part."]),
        task("advanced", "Check an environment", "For each requirement in REQUIRED (`name==version`), print `OK`, `missing` or `wrong version (have X)` using INSTALLED, then a summary:\n\n```\nrequests: OK\nflask: wrong version (have 2.3.3)\nrich: missing\npandas: OK\n2 of 4 OK\n```",
             requirements=["Compare each requirement with INSTALLED."], constraints=PIPC, starter='REQUIRED = ["requests==2.31.0", "flask==3.0.2", "rich==13.7.1", "pandas==2.2.1"]\nINSTALLED = {"requests": "2.31.0", "flask": "2.3.3", "pandas": "2.2.1", "numpy": "1.26.4"}\n',
             solution='REQUIRED = ["requests==2.31.0", "flask==3.0.2", "rich==13.7.1", "pandas==2.2.1"]\nINSTALLED = {"requests": "2.31.0", "flask": "2.3.3", "pandas": "2.2.1", "numpy": "1.26.4"}\nok = 0\nfor req in REQUIRED:\n    name, version = req.split("==")\n    have = INSTALLED.get(name)\n    if have is None:\n        print(f"{name}: missing")\n    elif have != version:\n        print(f"{name}: wrong version (have {have})")\n    else:\n        print(f"{name}: OK")\n        ok += 1\nprint(f"{ok} of {len(REQUIRED)} OK")',
             out="requests: OK\nflask: wrong version (have 2.3.3)\nrich: missing\npandas: OK\n2 of 4 OK", hints=["INSTALLED.get(name) is None when missing.", "Count the OK ones."]),
        task("advanced", "Merge two lists", "Two teammates have their own requirements files. Merge them into `requirements.txt` (sorted, one line per package). If they pin different versions, keep the newer and print a warning:\n\n```\nflask: 2.3.3 vs 3.0.2, keeping 3.0.2\nMerged 4 packages\n```",
             requirements=["Compare versions as tuples."], constraints=PIPC, starter=mk("ana.txt", "requests==2.31.0\nflask==2.3.3\n") + mk("ben.txt", "flask==3.0.2\nrich==13.7.1\nclick==8.1.7\n"),
             solution=mk("ana.txt", "requests==2.31.0\nflask==2.3.3\n") + mk("ben.txt", "flask==3.0.2\nrich==13.7.1\nclick==8.1.7\n") + 'def as_tuple(version):\n    return tuple(int(p) for p in version.split("."))\n\n\nmerged = {}\nfor filename in ["ana.txt", "ben.txt"]:\n    with open(filename, encoding="utf-8") as f:\n        for line in f:\n            name, version = line.strip().split("==")\n            if name in merged and merged[name] != version:\n                keep = max(merged[name], version, key=as_tuple)\n                print(f"{name}: {merged[name]} vs {version}, keeping {keep}")\n                version = keep\n            merged[name] = version\nwith open("requirements.txt", "w", encoding="utf-8") as f:\n    for name in sorted(merged):\n        f.write(f"{name}=={merged[name]}\\n")\nprint("Merged", len(merged), "packages")',
             out="flask: 2.3.3 vs 3.0.2, keeping 3.0.2\nMerged 4 packages", tests=[wrote("requirements.txt", "click==8.1.7\nflask==3.0.2\nrequests==2.31.0\nrich==13.7.1\n")], hints=["A dictionary from name to version.", "max(a, b, key=as_tuple) picks the newer."]),
        task("debugging", "Fix: text comparison", "The program says 1.9.0 is the newest, because it compares versions as text. Compare tuples of ints instead:\n\n```\nNewest: 1.10.0\n```",
             requirements=["Keep max()."], constraints=PIPC, starter='VERSIONS = ["1.2.0", "1.10.0", "1.9.0"]\nprint("Newest:", max(VERSIONS))\n',
             solution='VERSIONS = ["1.2.0", "1.10.0", "1.9.0"]\nprint("Newest:", max(VERSIONS, key=lambda v: tuple(int(p) for p in v.split("."))))', out="Newest: 1.10.0", hints=["max can take a key function.", "key=lambda v: tuple(int(p) for p in v.split(\".\"))"]),
        task("debugging", "Fix: comments and blanks", "The program crashes on the comment and blank lines in requirements.txt. Skip them:\n\n```\nrequests 2.31.0\npandas 2.2.1\n```",
             requirements=["Keep the split at ==."], constraints=PIPC, starter=mk("requirements.txt", "# pinned\nrequests==2.31.0\n\npandas==2.2.1\n") + 'with open("requirements.txt", encoding="utf-8") as f:\n    for line in f:\n        name, version = line.strip().split("==")\n        print(name, version)\n',
             solution=mk("requirements.txt", "# pinned\nrequests==2.31.0\n\npandas==2.2.1\n") + 'with open("requirements.txt", encoding="utf-8") as f:\n    for line in f:\n        line = line.strip()\n        if not line or line.startswith("#"):\n            continue\n        name, version = line.split("==")\n        print(name, version)', out="requests 2.31.0\npandas 2.2.1", hints=["Strip the line first.", "continue past empty lines and comments."]),
        task("real-world", "Requirements editor", "Commands until `quit`: `add NAME==VERSION` (adds or replaces), `remove NAME`, `list` (sorted, or `No packages`), `save` (writes requirements.txt sorted and prints `Saved N`). Bad commands print `Unknown command`:\n\n```\n> add rich==13.7.1\n> add flask==3.0.2\n> add flask==3.0.3\n> list\nflask==3.0.3\nrich==13.7.1\n> remove rich\n> save\nSaved 1\n> fly\nUnknown command\n> quit\n```",
             requirements=["Keep the packages in a dictionary."], constraints=PIPC + INP, stdin="add rich==13.7.1\nadd flask==3.0.2\nadd flask==3.0.3\nlist\nremove rich\nsave\nfly\nquit\n", starter="",
             solution='packages = {}\nwhile True:\n    parts = input("> ").split()\n    if parts == ["quit"]:\n        break\n    if len(parts) == 2 and parts[0] == "add" and "==" in parts[1]:\n        name, version = parts[1].split("==")\n        packages[name] = version\n    elif len(parts) == 2 and parts[0] == "remove":\n        packages.pop(parts[1], None)\n    elif parts == ["list"]:\n        if not packages:\n            print("No packages")\n        for name in sorted(packages):\n            print(f"{name}=={packages[name]}")\n    elif parts == ["save"]:\n        with open("requirements.txt", "w", encoding="utf-8") as f:\n            for name in sorted(packages):\n                f.write(f"{name}=={packages[name]}\\n")\n        print("Saved", len(packages))\n    else:\n        print("Unknown command")',
             out="> add rich==13.7.1\n> add flask==3.0.2\n> add flask==3.0.3\n> list\nflask==3.0.3\nrich==13.7.1\n> remove rich\n> save\nSaved 1\n> fly\nUnknown command\n> quit", sample_lines=2,
             tests=[wrote("requirements.txt", "flask==3.0.3\n"), T("empty", "run_program('list\\nadd rich\\nquit\\n')", "> list\nNo packages\n> add rich\nUnknown command\n> quit", hidden=True)], hints=["A dictionary from name to version.", "pop(name, None) removes without an error."]),
    ],
    challenge=challenge("Intermediate", "Pin report",
        "Read `requirements.txt` (skip comments and blanks) and sort the packages into pinned (`==`), ranged (`>=`, `<=`) and unpinned. Print each group:\n\n```\nPinned: requests, pandas\nRanged: flask\nUnpinned: rich\n```",
        requirements=["Check == before the others."], constraints=PIPC, starter=mk("requirements.txt", REQS),
        solution=mk("requirements.txt", REQS) + 'groups = {"Pinned": [], "Ranged": [], "Unpinned": []}\nwith open("requirements.txt", encoding="utf-8") as f:\n    for line in f:\n        line = line.strip()\n        if not line or line.startswith("#"):\n            continue\n        if "==" in line:\n            groups["Pinned"].append(line.split("==")[0])\n        elif ">=" in line or "<=" in line:\n            groups["Ranged"].append(line.replace("<=", ">=").split(">=")[0])\n        else:\n            groups["Unpinned"].append(line)\nfor group, names in groups.items():\n    print(f"{group}: {\', \'.join(names)}")',
        out="Pinned: requests, pandas\nRanged: flask\nUnpinned: rich", hints=["Skip blank lines and comments.", "Collect names in three lists."]),
)

CFG = "home = /usr/local/bin\ninclude-system-site-packages = false\nversion = 3.12.4\nexecutable = /usr/local/bin/python3.12\ncommand = /usr/local/bin/python3 -m venv /home/sam/quiz/.venv\n"

L6 = lesson(
    title="Virtual environments",
    minutes=35,
    objectives=[
        "Explain why each project should have its own environment.",
        "Create a virtual environment with `python -m venv`.",
        "Activate and deactivate it on Windows, macOS and Linux.",
        "Tell from Python whether a virtual environment is active.",
        "Share a project with requirements.txt instead of the environment folder.",
    ],
    intro=P("""
        Project A needs `flask` version 2; project B needs version 3. If both install into the same Python, one of them breaks.

        A **virtual environment** gives each project its own private set of packages, so they never get in each other's way.
    """),
    definition=P("""
        A **virtual environment** (venv) is a folder containing a link to Python plus its own place for installed packages:

        ```
        python -m venv .venv
        ```

        While it's **activated**, `python` and `pip` use that folder, so installs only affect this project.
    """),
    why=P("""
        - **No clashes**: different projects can need different versions.
        - **Clean**: your main Python stays tidy.
        - **Reproducible**: `pip freeze` lists exactly this project's packages.
    """),
    how=P("""
        1. In the project folder: `python -m venv .venv` (`.venv` is the usual name).
        2. Activate it: `.venv\\Scripts\\activate` on Windows, `source .venv/bin/activate` on macOS and Linux. The prompt shows `(.venv)`.
        3. Install packages with `python -m pip install ...`: they go into `.venv`.
        4. `python -m pip freeze > requirements.txt` records them.
        5. `deactivate` returns to the normal Python. Never put `.venv` in git: share requirements.txt instead.
    """),
    syntax=dict(
        code=D('''
            # Terminal (macOS / Linux):
            #   python -m venv .venv
            #   source .venv/bin/activate
            #   python -m pip install -r requirements.txt

            import sys
            print("In a venv:", sys.prefix != sys.base_prefix)
        '''),
        notes=[
            "Commands for a terminal...",
            "...create the environment...",
            "...switch it on...",
            "...install the project's packages.",
            "From Python you can tell whether one is active.",
            "False here: no venv is active.",
        ],
    ),
    explanation=[
        dict(heading="Why virtual environments", body=P("""
            Without them, every project shares one set of packages. Upgrading for one project can silently break another. With one venv per project, each has exactly what it needs.
        """)),
        dict(heading="Creating a venv", body=P("""
            ```
            python -m venv .venv
            ```

            This makes a `.venv` folder with `pyvenv.cfg` (settings), `bin/` or `Scripts/` (python, pip, activate) and `lib/` (installed packages). From Python: `import venv; venv.create(".venv", with_pip=True)`.
        """)),
        dict(heading="Activating and deactivating", body=P("""
            | System | Activate |
            |---|---|
            | Windows (PowerShell / cmd) | `.venv\\Scripts\\activate` |
            | macOS / Linux | `source .venv/bin/activate` |

            Type `deactivate` to leave. Editors like VS Code can pick the venv for you.
        """)),
        dict(heading="Inside a venv", body=P("""
            ```
            import sys
            sys.prefix        # the environment's folder when active
            sys.base_prefix   # the Python it was made from
            ```

            They differ only inside a venv, so `sys.prefix != sys.base_prefix` tells you whether one is active.
        """)),
        dict(heading="Working with a team", body=P("""
            ```
            .gitignore:        .venv/
            requirements.txt:  requests==2.31.0
            ```

            A teammate clones the code, creates their own venv, and runs `python -m pip install -r requirements.txt`. The venv folder itself is never shared: it's specific to one computer.
        """)),
    ],
    examples=[
        example("Am I in a venv?", '''
            import sys

            print("In a virtual environment:", sys.prefix != sys.base_prefix)
        ''', "In a virtual environment: False", [
            "sys knows where Python lives.",
            "Equal prefixes: the normal Python is running.",
        ]),
        example("Making one from Python", '''
            import os
            import venv

            venv.create("demo_env", with_pip=False)
            print(os.path.exists(os.path.join("demo_env", "pyvenv.cfg")))
            with open(os.path.join("demo_env", "pyvenv.cfg"), encoding="utf-8") as f:
                print("include-system-site-packages = false" in f.read())
        ''', "True\nTrue", [
            "File tools.",
            "The venv module does what python -m venv does.",
            "Create an environment (without pip, to be quick).",
            "Its settings file exists...",
            "...open it...",
            "...it keeps packages separate from the main Python.",
        ]),
        example("Activation commands", '''
            COMMANDS = {
                "windows": r".venv\\Scripts\\activate",
                "macos": "source .venv/bin/activate",
                "linux": "source .venv/bin/activate",
            }
            print(COMMANDS["windows"])
            print(COMMANDS["linux"])
        ''', ".venv\\Scripts\\activate\nsource .venv/bin/activate", [
            "One command per system.",
            "Windows uses Scripts and backslashes.",
            "macOS...",
            "...and Linux use bin and source.",
            "The end of the dictionary.",
            "Windows.",
            "Linux.",
        ]),
        example("Reading pyvenv.cfg", '''
            with open("pyvenv.cfg", "w", encoding="utf-8") as f:
                f.write("home = /usr/bin\\ninclude-system-site-packages = false\\nversion = 3.12.4\\n")

            settings = {}
            with open("pyvenv.cfg", encoding="utf-8") as f:
                for line in f:
                    key, value = line.split(" = ")
                    settings[key] = value.strip()
            print(settings["version"], settings["include-system-site-packages"])
        ''', "3.12.4 false", [
            "Setup: a sample settings file...",
            "...like the one in every venv.",
            "An empty dictionary.",
            "Read the file.",
            "Each line...",
            "...is key = value.",
            "Store it.",
            "The Python version and the isolation setting.",
        ]),
        example("A .gitignore for the venv", '''
            with open(".gitignore", "w", encoding="utf-8") as f:
                f.write(".venv/\\n__pycache__/\\n")

            with open(".gitignore", encoding="utf-8") as f:
                print(f.read(), end="")
        ''', ".venv/\n__pycache__/", [
            "Tell git which folders to leave out...",
            "...the venv and Python's cache.",
            "Read it back...",
            "...two lines.",
        ]),
    ],
    applications=[
        dict(title="Every project", body="One .venv per project is the professional habit."),
        dict(title="Teams", body="Same requirements.txt, separate venvs, same results."),
        dict(title="Trying packages", body="Experiment in a throwaway venv, then delete the folder."),
        dict(title="Old projects", body="Keep an old project working with its old versions."),
    ],
    comparison=dict(
        title="Global Python versus a venv",
        intro="Where pip install puts things.",
        columns=["", "Global Python", "Virtual environment"],
        rows=[
            ["Packages shared by", "every project", "one project"],
            ["Version clashes", "likely", "avoided"],
            ["sys.prefix == sys.base_prefix", "True", "False"],
            ["Delete to reset", "hard", "delete the folder"],
        ],
    ),
    mistakes=[
        mistake("Installing before activating", '''
            python -m venv .venv
            python -m pip install flask     # goes into the global Python
        ''', '''
            python -m venv .venv
            source .venv/bin/activate
            python -m pip install flask
        ''', "Activate first."),
        mistake("Committing the venv folder", '''
            git add .venv
        ''', '''
            echo ".venv/" >> .gitignore
            git add requirements.txt
        ''', "Share requirements.txt, not the environment."),
        mistake("Windows path on macOS", '''
            .venv\\Scripts\\activate        # macOS: no such file
        ''', '''
            source .venv/bin/activate
        ''', "Windows uses Scripts; macOS and Linux use bin."),
        mistake("Forgetting which Python is running", '''
            # VS Code uses the global Python; imports fail
        ''', '''
            # Pick the .venv interpreter in the editor
        ''', "Check with sys.prefix or the editor's interpreter picker."),
    ],
    best=[
        "Create a .venv in every project folder.",
        "Activate before installing.",
        "Keep .venv out of git; commit requirements.txt.",
        "Use python -m pip so you install into the active Python.",
        "If an environment breaks, delete it and recreate it.",
    ],
    summary=[
        "A venv gives a project its own packages.",
        "python -m venv .venv creates one.",
        "Activate with Scripts\\activate (Windows) or source bin/activate.",
        "sys.prefix != sys.base_prefix inside a venv.",
        "Share requirements.txt, never the venv folder.",
    ],
    quiz=[
        output('''
            import sys
            print(sys.prefix == sys.base_prefix)
        ''', ["True", "False", "None"], 0, "No virtual environment is active here, so they're equal.",
            whys={1: "They differ only inside a venv.", 2: "== gives True or False."}, topic="Inside a venv"),
        output('''
            def activate(system):
                if system == "windows":
                    return r".venv\\Scripts\\activate"
                return "source .venv/bin/activate"

            print(activate("macos"))
        ''', ["source .venv/bin/activate", ".venv\\Scripts\\activate", "None"], 0, "Everything except Windows uses bin.",
            whys={1: "That's for Windows.", 2: "The function always returns a command."}, topic="Activating and deactivating"),
        output('''
            line = "include-system-site-packages = false"
            key, value = line.split(" = ")
            print(value == "false")
        ''', ["True", "False", "false"], 0, "The value part is the text false.",
            whys={1: "The text matches.", 2: "== gives a bool."}, topic="Creating a venv"),
        output('''
            ignore = [".venv/", "__pycache__/"]
            print(".venv/" in ignore, "requirements.txt" in ignore)
        ''', ["True False", "True True", "False False"], 0, "The venv is ignored; requirements.txt is shared.",
            whys={1: "requirements.txt must be committed.", 2: ".venv/ is in the list."}, topic="Working with a team"),
        choice("Which command creates a virtual environment called .venv?", ["python -m venv .venv", "pip install venv", "python .venv", "venv activate"], 0,
               "The venv module makes it.", whys={1: "venv is built in.", 2: "That would run a file.", 3: "That's not a command."}, topic="Creating a venv"),
        choice("Why use a virtual environment?", ["So each project has its own packages and versions", "To make Python run faster", "To get internet access", "Because pip doesn't work without one"], 0,
               "Isolation avoids clashes.", whys={1: "Speed is the same.", 2: "Unrelated.", 3: "pip works either way, but installs globally."}, topic="Why virtual environments"),
        error('''
            settings = {}
            for line in ["home = /usr/bin", "broken line"]:
                key, value = line.split(" = ")
                settings[key] = value
        ''', 2, "\"broken line\" has no \" = \" to split at.", raises="ValueError", topic="Creating a venv"),
        blanks("Complete the function so it says whether a venv is active.", '''
            import sys
            def in_venv():
                return sys.___ != sys.___
            print(in_venv())
        ''', ["prefix", "base_prefix", "path", "argv"], ["prefix", "base_prefix"], "Compare prefix with base_prefix.", expect="False", topic="Inside a venv"),
        match([["python -m venv .venv", "Create"], ["source .venv/bin/activate", "Activate on macOS/Linux"], [".venv\\Scripts\\activate", "Activate on Windows"], ["deactivate", "Leave"]],
              prompt="Match each command to what it does.", topic="Activating and deactivating"),
        arrange("Arrange the steps a teammate follows, as printed lines, so the program prints them in order.", ['print("1. python -m venv .venv")', 'print("2. activate it")', 'print("3. python -m pip install -r requirements.txt")'],
                "Create, activate, install.", expect="1. python -m venv .venv\n2. activate it\n3. python -m pip install -r requirements.txt", topic="Working with a team"),
        write("Write `python_path(env, system)` returning `ENV\\\\Scripts\\\\python.exe` on `windows` and `ENV/bin/python` otherwise, then print it for `.venv` on `linux`.", ".venv/bin/python", '''
            def python_path(env, system):
                if system == "windows":
                    return env + "\\\\Scripts\\\\python.exe"
                return env + "/bin/python"

            print(python_path(".venv", "linux"))
        ''', "Windows uses Scripts and .exe.", topic="Inside a venv"),
    ],
    tasks=[
        task("easy", "Am I in one?", "Write `in_venv()` that returns True when a virtual environment is active. Print the answer as yes or no:\n\n```\nVirtual environment: no\n```",
             requirements=["Compare sys.prefix with sys.base_prefix."], constraints=PIPC, starter="import sys\n",
             solution='import sys\n\n\ndef in_venv():\n    return sys.prefix != sys.base_prefix\n\n\nprint("Virtual environment:", "yes" if in_venv() else "no")', out="Virtual environment: no",
             tests=[T("pretend venv", "(lambda s, old: (setattr(s, 'base_prefix', '/elsewhere'), in_venv(), setattr(s, 'base_prefix', old))[1])(__import__('sys'), __import__('sys').base_prefix)", True, hidden=True)], hints=["They differ only inside a venv.", "\"yes\" if in_venv() else \"no\""]),
        task("easy", "How do I activate?", "Ask for the system (`windows`, `macos` or `linux`) and print the activate command for `.venv`, or `Unknown system`:\n\n```\nSystem: windows\n.venv\\Scripts\\activate\n```",
             requirements=["Handle all three systems."], constraints=PIPC + INP, stdin="windows\n", starter="",
             solution='system = input("System: ").strip().lower()\nif system == "windows":\n    print(r".venv\\Scripts\\activate")\nelif system in ("macos", "linux"):\n    print("source .venv/bin/activate")\nelse:\n    print("Unknown system")', out="System: windows\n.venv\\Scripts\\activate", sample_lines=2,
             tests=[T("mac", "run_program('macOS\\n').split(chr(10))[1]", "source .venv/bin/activate", hidden=True), T("other", "run_program('amiga\\n').split(chr(10))[1]", "Unknown system", hidden=True)], hints=["A raw string r\"...\" keeps backslashes.", "lower() makes macOS match macos."]),
        task("easy", "The create command", "Write `create_command(name)` returning the command that creates a venv with that name. Print it for `.venv` and `env2`:\n\n```\npython -m venv .venv\npython -m venv env2\n```",
             requirements=["Return the text."], constraints=PIPC, starter="",
             solution='def create_command(name):\n    return f"python -m venv {name}"\n\n\nprint(create_command(".venv"))\nprint(create_command("env2"))', out="python -m venv .venv\npython -m venv env2", tests=[T("call", "create_command('x')", "python -m venv x", hidden=True)], hints=["An f-string.", "python -m venv NAME"]),
        task("easy", "Ignore the venv", "Write `.gitignore` containing `.venv/` and `__pycache__/` (one per line), then print the file:\n\n```\n.venv/\n__pycache__/\n```",
             requirements=["One entry per line."], constraints=PIPC, starter="",
             solution='with open(".gitignore", "w", encoding="utf-8") as f:\n    f.write(".venv/\\n__pycache__/\\n")\nwith open(".gitignore", encoding="utf-8") as f:\n    print(f.read(), end="")', out=".venv/\n__pycache__/", tests=[wrote(".gitignore", ".venv/\n__pycache__/\n")], hints=["Write both lines with \\n.", "print(..., end=\"\")"]),
        task("easy", "Is there a venv here?", "Print `Found a virtual environment in .venv` if `.venv/pyvenv.cfg` exists, otherwise `No virtual environment`:\n\n```\nFound a virtual environment in .venv\n```",
             requirements=["Check for pyvenv.cfg."], constraints=PIPC, starter='# Setup: a pretend .venv folder\nimport os\nos.makedirs(".venv", exist_ok=True)\nwith open(os.path.join(".venv", "pyvenv.cfg"), "w", encoding="utf-8") as setup:\n    setup.write("include-system-site-packages = false\\n")\n\n',
             solution='# Setup: a pretend .venv folder\nimport os\nos.makedirs(".venv", exist_ok=True)\nwith open(os.path.join(".venv", "pyvenv.cfg"), "w", encoding="utf-8") as setup:\n    setup.write("include-system-site-packages = false\\n")\n\nif os.path.exists(os.path.join(".venv", "pyvenv.cfg")):\n    print("Found a virtual environment in .venv")\nelse:\n    print("No virtual environment")',
             out="Found a virtual environment in .venv", tests=[T("branch", "'No virtual environment' in _SOURCE", True, hidden=True)], hints=["Every venv has a pyvenv.cfg.", "os.path.exists(os.path.join(\".venv\", \"pyvenv.cfg\"))"]),
        task("intermediate", "Read pyvenv.cfg", "Read `.venv/pyvenv.cfg` into a dictionary (each line is `key = value`) and print some settings:\n\n```\nPython 3.12.4\nShares system packages: false\nMade with: python3 -m venv\n```",
             requirements=["Build a dictionary first."], constraints=PIPC, starter='# Setup: a sample .venv/pyvenv.cfg\nimport os\nos.makedirs(".venv", exist_ok=True)\nwith open(os.path.join(".venv", "pyvenv.cfg"), "w", encoding="utf-8") as setup:\n    setup.write(' + repr(CFG) + ')\n\n',
             solution='# Setup: a sample .venv/pyvenv.cfg\nimport os\nos.makedirs(".venv", exist_ok=True)\nwith open(os.path.join(".venv", "pyvenv.cfg"), "w", encoding="utf-8") as setup:\n    setup.write(' + repr(CFG) + ')\n\nsettings = {}\nwith open(os.path.join(".venv", "pyvenv.cfg"), encoding="utf-8") as f:\n    for line in f:\n        key, value = line.strip().split(" = ", 1)\n        settings[key] = value\nprint("Python", settings["version"])\nprint("Shares system packages:", settings["include-system-site-packages"])\nprint("Made with:", " ".join(os.path.basename(w) for w in settings["command"].split()[:3]))',
             out="Python 3.12.4\nShares system packages: false\nMade with: python3 -m venv", hints=["split(\" = \", 1) splits only at the first one.", "os.path.basename of the first word gives python3."]),
        task("intermediate", "Find the environments", "The `projects` folder has several subfolders. Print the ones that contain a `pyvenv.cfg` (sorted), then the count:\n\n```\napp_env\ngame_env\n2 environments\n```",
             requirements=["Use os.listdir and os.path.exists."], constraints=PIPC, starter='# Setup: a projects folder with two venvs\nimport os\nimport shutil\nshutil.rmtree("projects", ignore_errors=True)\nfor name in ["game_env", "notes", "app_env", "docs"]:\n    os.makedirs(os.path.join("projects", name))\nfor name in ["game_env", "app_env"]:\n    with open(os.path.join("projects", name, "pyvenv.cfg"), "w", encoding="utf-8") as setup:\n        setup.write("version = 3.12.4\\n")\n\n',
             solution='# Setup: a projects folder with two venvs\nimport os\nimport shutil\nshutil.rmtree("projects", ignore_errors=True)\nfor name in ["game_env", "notes", "app_env", "docs"]:\n    os.makedirs(os.path.join("projects", name))\nfor name in ["game_env", "app_env"]:\n    with open(os.path.join("projects", name, "pyvenv.cfg"), "w", encoding="utf-8") as setup:\n        setup.write("version = 3.12.4\\n")\n\nfound = [name for name in sorted(os.listdir("projects")) if os.path.exists(os.path.join("projects", name, "pyvenv.cfg"))]\nfor name in found:\n    print(name)\nprint(len(found), "environments")',
             out="app_env\ngame_env\n2 environments", hints=["Sort os.listdir(\"projects\").", "Check os.path.join(\"projects\", name, \"pyvenv.cfg\")."]),
        task("intermediate", "Make a real venv", "Use `venv.create(\"tools_env\", with_pip=False)` to create an environment, then print whether its pyvenv.cfg exists and its include-system-site-packages setting:\n\n```\npyvenv.cfg: True\ninclude-system-site-packages: false\n```",
             requirements=["Use the venv module."], constraints=PIPC, starter="import os\nimport venv\n",
             solution='import os\nimport venv\n\nvenv.create("tools_env", with_pip=False)\ncfg = os.path.join("tools_env", "pyvenv.cfg")\nprint("pyvenv.cfg:", os.path.exists(cfg))\nwith open(cfg, encoding="utf-8") as f:\n    for line in f:\n        key, value = line.strip().split(" = ", 1)\n        if key == "include-system-site-packages":\n            print(f"{key}: {value}")',
             out="pyvenv.cfg: True\ninclude-system-site-packages: false", tests=[T("create", "_calls('create') >= 1", True, hidden=True)], hints=["venv.create(\"tools_env\", with_pip=False)", "Read the cfg line by line."]),
        task("intermediate", "Setup script", "Write `setup.sh` for macOS/Linux with the commands to create `.venv`, activate it and install from requirements.txt, one per line. Print it with line numbers:\n\n```\n1 python -m venv .venv\n2 source .venv/bin/activate\n3 python -m pip install -r requirements.txt\n```",
             requirements=["Write the file, then read it back."], constraints=PIPC, starter='STEPS = ["python -m venv .venv", "source .venv/bin/activate", "python -m pip install -r requirements.txt"]\n',
             solution='STEPS = ["python -m venv .venv", "source .venv/bin/activate", "python -m pip install -r requirements.txt"]\nwith open("setup.sh", "w", encoding="utf-8") as f:\n    for step in STEPS:\n        f.write(step + "\\n")\nwith open("setup.sh", encoding="utf-8") as f:\n    for n, line in enumerate(f, start=1):\n        print(n, line.strip())',
             out="1 python -m venv .venv\n2 source .venv/bin/activate\n3 python -m pip install -r requirements.txt", tests=[wrote("setup.sh", "python -m venv .venv\nsource .venv/bin/activate\npython -m pip install -r requirements.txt\n")], hints=["Write each step with \\n.", "enumerate(f, start=1)"]),
        task("intermediate", "Where's python?", "Write `python_path(env, system)`: on `windows` it's `ENV\\Scripts\\python.exe`, otherwise `ENV/bin/python`. Print it for each case:\n\n```\n.venv\\Scripts\\python.exe\n.venv/bin/python\nenv2/bin/python\n```",
             requirements=["Build the text yourself (os.path.join uses this computer's separator)."], constraints=PIPC, starter='CASES = [(".venv", "windows"), (".venv", "linux"), ("env2", "macos")]\n',
             solution='CASES = [(".venv", "windows"), (".venv", "linux"), ("env2", "macos")]\n\n\ndef python_path(env, system):\n    if system == "windows":\n        return env + "\\\\Scripts\\\\python.exe"\n    return env + "/bin/python"\n\n\nfor env, system in CASES:\n    print(python_path(env, system))',
             out=".venv\\Scripts\\python.exe\n.venv/bin/python\nenv2/bin/python", tests=[T("call", "python_path('x', 'windows')", "x\\Scripts\\python.exe", hidden=True)], hints=["\"\\\\\" is one backslash in a normal string.", "Windows uses Scripts and .exe."]),
        task("advanced", "Compare two environments", "A and B are `pip freeze` outputs from two venvs. Print the packages only in A, only in B, and those with different versions (all sorted):\n\n```\nOnly in A: click\nOnly in B: numpy, rich\nDifferent: flask (2.3.3 vs 3.0.2)\n```",
             requirements=["Turn each freeze into a dictionary."], constraints=PIPC, starter='A = "flask==2.3.3\\nrequests==2.31.0\\nclick==8.1.7\\n"\nB = "requests==2.31.0\\nflask==3.0.2\\nrich==13.7.1\\nnumpy==1.26.4\\n"\n',
             solution='A = "flask==2.3.3\\nrequests==2.31.0\\nclick==8.1.7\\n"\nB = "requests==2.31.0\\nflask==3.0.2\\nrich==13.7.1\\nnumpy==1.26.4\\n"\n\n\ndef to_dict(freeze):\n    return dict(line.split("==") for line in freeze.splitlines() if line)\n\n\na, b = to_dict(A), to_dict(B)\nprint("Only in A:", ", ".join(sorted(set(a) - set(b))))\nprint("Only in B:", ", ".join(sorted(set(b) - set(a))))\ndiff = [f"{n} ({a[n]} vs {b[n]})" for n in sorted(set(a) & set(b)) if a[n] != b[n]]\nprint("Different:", ", ".join(diff))',
             out="Only in A: click\nOnly in B: numpy, rich\nDifferent: flask (2.3.3 vs 3.0.2)", tests=[T("to_dict", "to_dict('x==1\\n\\ny==2\\n')", {"x": "1", "y": "2"}, hidden=True)], hints=["dict(line.split(\"==\") for line in ...)", "Set differences and intersections."]),
        task("advanced", "Project health check", "Check the `quiz_app` folder and print a report: requirements.txt present, a venv present (`.venv/pyvenv.cfg`), and `.venv/` listed in `.gitignore`. Then `Ready to share` or `N problem(s)`:\n\n```\nrequirements.txt: yes\nvirtual environment: yes\n.venv ignored by git: no\n1 problem(s)\n```",
             requirements=["Check each item with os.path.exists or by reading the file."], constraints=PIPC, starter='# Setup: a project folder\nimport os\nimport shutil\nshutil.rmtree("quiz_app", ignore_errors=True)\nos.makedirs(os.path.join("quiz_app", ".venv"))\nfor name, text in [("requirements.txt", "rich==13.7.1\\n"), (".gitignore", "__pycache__/\\n"), (os.path.join(".venv", "pyvenv.cfg"), "version = 3.12.4\\n")]:\n    with open(os.path.join("quiz_app", name), "w", encoding="utf-8") as setup:\n        setup.write(text)\n\n',
             solution='# Setup: a project folder\nimport os\nimport shutil\nshutil.rmtree("quiz_app", ignore_errors=True)\nos.makedirs(os.path.join("quiz_app", ".venv"))\nfor name, text in [("requirements.txt", "rich==13.7.1\\n"), (".gitignore", "__pycache__/\\n"), (os.path.join(".venv", "pyvenv.cfg"), "version = 3.12.4\\n")]:\n    with open(os.path.join("quiz_app", name), "w", encoding="utf-8") as setup:\n        setup.write(text)\n\n\ndef ignored(folder):\n    path = os.path.join(folder, ".gitignore")\n    if not os.path.exists(path):\n        return False\n    with open(path, encoding="utf-8") as f:\n        return any(line.strip() in (".venv", ".venv/") for line in f)\n\n\nchecks = {\n    "requirements.txt": os.path.exists(os.path.join("quiz_app", "requirements.txt")),\n    "virtual environment": os.path.exists(os.path.join("quiz_app", ".venv", "pyvenv.cfg")),\n    ".venv ignored by git": ignored("quiz_app"),\n}\nfor name, ok in checks.items():\n    print(f"{name}: {\'yes\' if ok else \'no\'}")\nproblems = list(checks.values()).count(False)\nprint("Ready to share" if problems == 0 else f"{problems} problem(s)")',
             out="requirements.txt: yes\nvirtual environment: yes\n.venv ignored by git: no\n1 problem(s)", tests=[T("ignored", "(open(os.path.join('quiz_app', '.gitignore'), 'a').write('.venv/\\n'), ignored('quiz_app'))[1]", True, hidden=True)], hints=["Write a small ignored(folder) function.", "Count the checks that are False."]),
        task("advanced", "Newest allowed version", "Write `pick(available, low, high)` that returns the newest version in `available` that is at least `low` and below `high` (compare as tuples), or None. Print it for each case:\n\n```\n2.9.1\n3.0.2\nNone\n```",
             requirements=["Compare versions as tuples."], constraints=PIPC, starter='AVAILABLE = ["1.9.0", "2.0.0", "2.9.1", "3.0.0", "3.0.2"]\n',
             solution='AVAILABLE = ["1.9.0", "2.0.0", "2.9.1", "3.0.0", "3.0.2"]\n\n\ndef as_tuple(version):\n    return tuple(int(p) for p in version.split("."))\n\n\ndef pick(available, low, high):\n    allowed = [v for v in available if as_tuple(low) <= as_tuple(v) < as_tuple(high)]\n    return max(allowed, key=as_tuple) if allowed else None\n\n\nprint(pick(AVAILABLE, "2.0.0", "3.0.0"))\nprint(pick(AVAILABLE, "3.0.0", "4.0.0"))\nprint(pick(AVAILABLE, "4.0.0", "5.0.0"))',
             out="2.9.1\n3.0.2\nNone", tests=[T("tricky", "pick(['0.9.0', '0.10.0', '0.11.1'], '0.9.0', '0.11.0')", "0.10.0", hidden=True)], hints=["Filter, then max with key=as_tuple.", "Return None when nothing is allowed."]),
        task("debugging", "Fix: backwards check", "`in_venv` is the wrong way round: it says yes outside a venv. Fix it:\n\n```\nVirtual environment: no\n```",
             requirements=["Keep the function."], constraints=PIPC, starter='import sys\n\n\ndef in_venv():\n    return sys.prefix == sys.base_prefix\n\n\nprint("Virtual environment:", "yes" if in_venv() else "no")\n',
             solution='import sys\n\n\ndef in_venv():\n    return sys.prefix != sys.base_prefix\n\n\nprint("Virtual environment:", "yes" if in_venv() else "no")', out="Virtual environment: no", hints=["Inside a venv the prefixes differ.", "Use !="]),
        task("debugging", "Fix: Windows path", "On Windows the activate script is in `Scripts`, not `bin`. Fix the Windows branch:\n\n```\n.venv\\Scripts\\activate\nsource .venv/bin/activate\n```",
             requirements=["Keep the macOS/Linux branch."], constraints=PIPC, starter='def activate(system):\n    if system == "windows":\n        return r".venv\\bin\\activate"\n    return "source .venv/bin/activate"\n\n\nprint(activate("windows"))\nprint(activate("linux"))\n',
             solution='def activate(system):\n    if system == "windows":\n        return r".venv\\Scripts\\activate"\n    return "source .venv/bin/activate"\n\n\nprint(activate("windows"))\nprint(activate("linux"))', out=".venv\\Scripts\\activate\nsource .venv/bin/activate", hints=["Windows venvs use a Scripts folder.", "r\".venv\\Scripts\\activate\""]),
        task("real-world", "New project assistant", "Ask for a project name, the system and the packages (comma separated). Write `requirements.txt` (one package per line, sorted) and print the steps to get started:\n\n```\nProject: weather\nSystem: linux\nPackages: requests, rich\n1. mkdir weather && cd weather\n2. python -m venv .venv\n3. source .venv/bin/activate\n4. python -m pip install -r requirements.txt\nrequirements.txt: 2 packages\n```",
             requirements=["Use the right activate command for the system."], constraints=PIPC + INP, stdin="weather\nlinux\nrequests, rich\n", starter="",
             solution='name = input("Project: ").strip()\nsystem = input("System: ").strip().lower()\npackages = sorted(p.strip() for p in input("Packages: ").split(",") if p.strip())\nwith open("requirements.txt", "w", encoding="utf-8") as f:\n    for p in packages:\n        f.write(p + "\\n")\nactivate = r".venv\\Scripts\\activate" if system == "windows" else "source .venv/bin/activate"\nsteps = [f"mkdir {name} && cd {name}", "python -m venv .venv", activate, "python -m pip install -r requirements.txt"]\nfor n, step in enumerate(steps, start=1):\n    print(f"{n}. {step}")\nprint("requirements.txt:", len(packages), "packages")',
             out="Project: weather\nSystem: linux\nPackages: requests, rich\n1. mkdir weather && cd weather\n2. python -m venv .venv\n3. source .venv/bin/activate\n4. python -m pip install -r requirements.txt\nrequirements.txt: 2 packages", sample_lines=3,
             tests=[wrote("requirements.txt", "requests\nrich\n"), T("windows", "run_program('game\\nWindows\\npygame,,rich\\n').split(chr(10))[5:]", ["3. .venv\\Scripts\\activate", "4. python -m pip install -r requirements.txt", "requirements.txt: 2 packages"], hidden=True)], hints=["split(\",\") then strip each name, skipping empty ones.", "Choose the activate command from the system."]),
    ],
    challenge=challenge("Intermediate", "Environment card",
        "Read `pyvenv.cfg` and print a card with the Python version, whether system packages are shared (`yes`/`no`) and the home folder:\n\n```\n+ venv ---------------\n| Python: 3.12.4\n| Shared: no\n| Home: /usr/local/bin\n+---------------------\n```",
        requirements=["Read the settings into a dictionary."], constraints=PIPC, starter=mk("pyvenv.cfg", CFG),
        solution=mk("pyvenv.cfg", CFG) + 'settings = {}\nwith open("pyvenv.cfg", encoding="utf-8") as f:\n    for line in f:\n        key, value = line.strip().split(" = ", 1)\n        settings[key] = value\nprint("+ venv ---------------")\nprint("| Python:", settings["version"])\nprint("| Shared:", "yes" if settings["include-system-site-packages"] == "true" else "no")\nprint("| Home:", settings["home"])\nprint("+---------------------")',
        out="+ venv ---------------\n| Python: 3.12.4\n| Shared: no\n| Home: /usr/local/bin\n+---------------------", hints=["split(\" = \", 1)", "\"yes\" if ... == \"true\" else \"no\""]),
)

"""Module 16, lessons 9-10: Dependency management and API integration."""
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD
from m16_l7_8 import S

L9 = lesson(
    title="Dependency management",
    minutes=45,
    objectives=[
        "Install packages with pip inside a virtual environment.",
        "Record a project's dependencies in requirements.txt and pyproject.toml.",
        "Read version numbers and choose sensible version specifiers.",
        "Explain direct and indirect dependencies, and lock files.",
        "Keep dependencies up to date and safe.",
    ],
    intro=P("""
        "It works on my machine!" Often the reason is a **dependency**: a package your project needs, in a version other people don't have. Managing dependencies means writing down exactly what your project needs, so anyone can install the same things.

        Module 12 introduced pip and virtual environments. Here you'll use them the way professional projects do.
    """),
    definition=P("""
        A **dependency** is a package your project needs to run. **Dependency management** covers:

        - **declaring** what you need (`pyproject.toml`, `requirements.txt`);
        - **constraining** versions with specifiers such as `requests>=2.31,<3`;
        - **locking** the exact versions that were tested;
        - **isolating** each project in its own virtual environment.

        **Direct** dependencies are the ones you import. **Indirect** (transitive) ones are what *they* need.
    """),
    why=P("""
        - **Reproducible**: everyone, and every server, gets the same versions.
        - **No clashes**: two projects can need different versions of one package.
        - **Safe upgrades**: you decide when versions change, and test first.
        - **Security**: you know what you use, so you can fix known problems.
    """),
    how=P("""
        1. Create and activate a virtual environment for the project.
        2. Install what you need: `python -m pip install requests`.
        3. Declare it, with a version range, in `pyproject.toml` or `requirements.txt`.
        4. Commit those files to Git, but never the `.venv` folder.
        5. On another computer, create an environment and install from the file.
    """),
    syntax=dict(
        code=D('''
            python -m venv .venv
            source .venv/bin/activate
            python -m pip install "requests>=2.31,<3"
            python -m pip install -r requirements.txt
            python -m pip freeze > requirements.lock.txt
            python -m pip list --outdated
            python -m pip install --upgrade requests
            deactivate
        '''),
        notes=[
            "Create an environment in the folder .venv.",
            "Activate it (on Windows: .venv\\Scripts\\activate).",
            "Install a package in a version range. The quotes stop the shell reading > and <.",
            "Install everything a file lists.",
            "Write down the exact version of everything installed.",
            "Which packages have newer versions?",
            "Upgrade one package on purpose, then run your tests.",
            "Leave the environment.",
        ],
    ),
    explanation=[
        dict(heading="Packages and pip", body=P("""
            **PyPI** (pypi.org) is the public index of Python packages, and **pip** installs from it:

            | Command | Does |
            |---|---|
            | `pip install NAME` | install a package and what it needs |
            | `pip show NAME` | version, and what it requires |
            | `pip list` | everything installed |
            | `pip uninstall NAME` | remove it |

            `python -m pip` makes sure you use the pip that belongs to this Python. The install name and import name can differ: `pip install beautifulsoup4`, then `import bs4`.

            Anyone can upload to PyPI, so check the spelling before installing: attackers publish packages with nearly the same names (**typosquatting**).
        """)),
        dict(heading="requirements.txt", body=P("""
            A plain list, one requirement per line:

            ```
            # web
            requests>=2.31,<3
            flask==3.0.3
            ```

            - `==` **pins** an exact version: predictable, but you must update it yourself.
            - A **range** accepts bug fixes automatically.

            Lines starting with `#` are comments. Projects often keep a second file, such as `requirements-dev.txt`, for tools only developers need, like pytest.
        """)),
        dict(heading="Version numbers and specifiers", body=P("""
            Many packages follow **semantic versioning**, `MAJOR.MINOR.PATCH`:

            | Part | Goes up when |
            |---|---|
            | **major** (2.4.1 → 3.0.0) | something changed that can break your code |
            | **minor** (2.4.1 → 2.5.0) | new features, old code still works |
            | **patch** (2.4.1 → 2.4.2) | bug fixes only |

            | Specifier | Accepts |
            |---|---|
            | `==2.4.1` | only 2.4.1 |
            | `>=2.4,<3` | 2.4 up to, but not including, 3 |
            | `~=2.4.1` | 2.4.1 or later, but only 2.4.x |
            | `!=2.4.3` | anything except 2.4.3 |

            Compare versions as **numbers**, never as text: `"2.10" < "2.9"` is True for strings! Real projects use the `packaging` library for this.
        """)),
        dict(heading="pyproject.toml", body=P("""
            The modern standard file describes the project **and** its dependencies:

            ```
            [project]
            name = "shop"
            version = "1.2.0"
            requires-python = ">=3.11"
            dependencies = ["requests>=2.31,<3"]

            [project.optional-dependencies]
            dev = ["pytest>=8"]
            ```

            - `pip install -e .` installs the project so that your edits take effect at once.
            - `pip install -e ".[dev]"` adds the optional `dev` group.

            Python reads the file with `tomllib`. Tools such as pytest keep their settings in it too.
        """)),
        dict(heading="Lock files and staying safe", body=P("""
            Ranges say what *should* work; a **lock file** records what was actually tested: the exact version of every package, including indirect ones. `pip freeze` makes a simple one; tools such as **uv**, **Poetry** and **pip-tools** make better ones.

            - **Applications** should be deployed from a lock file.
            - **Libraries** should declare ranges, so they fit alongside other packages.

            Update regularly in small steps: upgrade, run the tests, commit. `pip-audit` reports packages with known security problems. And every dependency is code you must trust, so don't add one for something you can write in five lines.
        """)),
    ],
    examples=[
        example("Versions are not text", '''
            def parse(version):
                return tuple(int(part) for part in version.split("."))

            print("2.10.0" > "2.9.0")
            print(parse("2.10.0") > parse("2.9.0"))
            versions = ["1.10.0", "1.2.0", "1.9.3"]
            print(sorted(versions))
            print(sorted(versions, key=parse))
        ''', "False\nTrue\n['1.10.0', '1.2.0', '1.9.3']\n['1.2.0', '1.9.3', '1.10.0']", [
            "Turn a version into numbers.",
            "'2.10.0' becomes (2, 10, 0).",
            "As text, '1' comes before '9': wrong!",
            "As numbers, 10 is more than 9.",
            "Three versions.",
            "Text order puts 1.10.0 first.",
            "The right order.",
        ]),
        example("Checking a specifier", '''
            def parse(version):
                return tuple(int(part) for part in version.split("."))

            def fits(version, low, below):
                return parse(low) <= parse(version) < parse(below)

            for version in ["2.30.0", "2.31.0", "2.99.1", "3.0.0"]:
                print(version, fits(version, "2.31.0", "3.0.0"))
        ''', "2.30.0 False\n2.31.0 True\n2.99.1 True\n3.0.0 False", [
            "Versions as numbers.",
            "...",
            "The rule >=low,<below.",
            "Tuples compare part by part.",
            "Four versions to test against >=2.31.0,<3.0.0.",
            "The lower limit is included, the upper one isn't.",
        ]),
        example("Reading requirements.txt", '''
            import re

            text = """
            # web
            requests>=2.31,<3
            flask==3.0.3   # pinned
            rich
            """

            for line in text.splitlines():
                line = line.split("#")[0].strip()
                if not line:
                    continue
                name, spec = re.match(r"([\\w-]+)(.*)", line).groups()
                print(f"{name}: {spec or 'any version'}")
        ''', "requests: >=2.31,<3\nflask: ==3.0.3\nrich: any version", [
            "Regular expressions from Module 10.",
            "The contents of a small file.",
            "A comment.",
            "A range.",
            "A pin, with a comment.",
            "No specifier.",
            "...",
            "Line by line...",
            "...drop comments and spaces...",
            "...and skip...",
            "...empty lines.",
            "The name, then the rest.",
            "No specifier means any version.",
        ]),
        example("Reading pyproject.toml", '''
            import tomllib

            text = """
            [project]
            name = "shop"
            version = "1.2.0"
            dependencies = ["requests>=2.31,<3", "rich"]

            [project.optional-dependencies]
            dev = ["pytest>=8"]
            """

            project = tomllib.loads(text)["project"]
            print(project["name"], project["version"])
            print(project["dependencies"])
            print(project["optional-dependencies"]["dev"])
        ''', "shop 1.2.0\n['requests>=2.31,<3', 'rich']\n['pytest>=8']", [
            "Reads TOML (Python 3.11+).",
            "A small pyproject.toml.",
            "The project table.",
            "Its name...",
            "...and version.",
            "What it needs to run.",
            "A table inside project.",
            "What developers need.",
            "...",
            "TOML becomes ordinary dictionaries.",
            "Name and version.",
            "The dependencies are a list of strings.",
            "The dev group.",
        ]),
        example("Direct and indirect dependencies", '''
            requires = {
                "shop": ["requests", "rich"],
                "requests": ["urllib3", "idna", "certifi"],
                "rich": ["pygments"],
            }

            def everything(package):
                found = set()
                to_visit = [package]
                while to_visit:
                    for needed in requires.get(to_visit.pop(), []):
                        if needed not in found:
                            found.add(needed)
                            to_visit.append(needed)
                return sorted(found)

            print(len(requires["shop"]), "direct")
            print(everything("shop"))
        ''', "2 direct\n['certifi', 'idna', 'pygments', 'requests', 'rich', 'urllib3']", [
            "Who needs what (simplified).",
            "Our project needs two packages...",
            "...requests needs three more...",
            "...and rich needs one.",
            "...",
            "A graph search, as in Module 15.",
            "What we've found.",
            "Where to look next.",
            "While there's something to look at...",
            "...look at everything it needs.",
            "Is it new?",
            "Remember it...",
            "...and look at its needs later.",
            "In alphabetical order.",
            "Only two were asked for...",
            "...but six are installed. A lock file records all six.",
        ]),
    ],
    applications=[
        dict(title="Joining a team", body="One command installs everything a new developer needs."),
        dict(title="Deployment", body="Servers install from the lock file, so they run what was tested."),
        dict(title="Security alerts", body="GitHub's Dependabot reads these files and suggests safe upgrades."),
        dict(title="Research", body="Pinned versions let others repeat an analysis exactly."),
    ],
    comparison=dict(
        title="Three files",
        intro="They answer different questions.",
        columns=["File", "Says", "Typical content"],
        rows=[
            ["pyproject.toml", "what the project is and needs", "requests>=2.31,<3"],
            ["requirements.txt", "what to install here", "ranges or pins"],
            ["A lock file", "exactly what was tested", "every package, exact versions"],
        ],
    ),
    mistakes=[
        mistake("Installing without a virtual environment", '''
            pip install flask          # goes into the shared Python
        ''', '''
            python -m venv .venv
            source .venv/bin/activate
            python -m pip install flask
        ''', "Projects would share, and fight over, the same versions."),
        mistake("Comparing versions as text", '''
            if version >= "3.9":        # "3.12" >= "3.9" is False!
        ''', '''
            if parse(version) >= (3, 9):
        ''', "Text compares character by character."),
        mistake("Declaring no versions at all", '''
            requests
        ''', '''
            requests>=2.31,<3
        ''', "A future major version could break your program."),
        mistake("Committing .venv to Git", '''
            git add .venv
        ''', '''
            echo ".venv/" >> .gitignore
            git add requirements.txt
        ''', "Environments are large and tied to one computer; share the list instead."),
    ],
    best=[
        "Use one virtual environment per project.",
        "Declare direct dependencies with sensible ranges.",
        "Deploy applications from a lock file with exact versions.",
        "Upgrade often, in small steps, and run the tests each time.",
        "Check a package's name, popularity and upkeep before adding it.",
    ],
    summary=[
        "Dependencies are packages your project needs, directly or indirectly.",
        "requirements.txt and pyproject.toml declare them; commit both to Git.",
        "MAJOR.MINOR.PATCH: a new major version may break your code.",
        "Specifiers such as >=2.31,<3 and ~=2.4.1 choose acceptable versions.",
        "Lock files record exact versions so installs can be repeated.",
    ],
    quiz=[
        output('''
            print("3.12" > "3.9", (3, 12) > (3, 9))
        ''', ["False True", "True True", "False False"], 0, "As text '1' < '9'; as numbers 12 > 9.",
            whys={1: "Text compares '1' with '9'.", 2: "The tuples compare numbers."}, topic="Version numbers and specifiers"),
        output('''
            import tomllib
            data = tomllib.loads('[project]\\nname = "shop"\\ndependencies = ["rich", "flask"]')
            print(data["project"]["name"], len(data["project"]["dependencies"]))
        ''', ["shop 2", "project 2", "shop 1"], 0, "The project table holds a name and a list of two.",
            whys={1: "project is the table's name.", 2: "There are two dependencies."}, topic="pyproject.toml"),
        choice("A package goes from 2.4.1 to 3.0.0. What does semantic versioning tell you?", ["It may break your code", "Only bugs were fixed", "Features were added safely", "Nothing changed"], 0,
               "A new major version signals breaking changes.", whys={1: "That's a patch: 2.4.2.", 2: "That's a minor version: 2.5.0.", 3: "The number changed for a reason."}, topic="Version numbers and specifiers"),
        choice("Which version does `requests>=2.31,<3` accept?", ["2.32.4", "3.0.0", "2.30.0", "1.9.0"], 0,
               "At least 2.31 and below 3.", whys={1: "3 is excluded.", 2: "Below 2.31.", 3: "Far below 2.31."}, topic="requirements.txt"),
        choice("Why use `python -m pip` rather than just `pip`?", ["It uses the pip of the Python you're running", "It's faster", "It works offline", "It installs everything"], 0,
               "So packages go where that Python can find them.", whys={1: "The speed is the same.", 2: "Both download.", 3: "It installs what you name."}, topic="Packages and pip"),
        choice("What does a lock file add?", ["The exact version of every package, including indirect ones", "A password", "Faster code", "The project's README"], 0,
               "So the same set can be installed again.", whys={1: "Nothing is encrypted.", 2: "The code is the same.", 3: "That's a separate file."}, topic="Lock files and staying safe"),
        error('''
            def parse(version):
                return tuple(int(part) for part in version.split("."))
            print(parse("2.31.0"))
            print(parse("3.0.0rc1"))
        ''', 1, "int('0rc1') fails: pre-release versions need a real parser such as packaging.", raises="ValueError", topic="Version numbers and specifiers"),
        blanks("Complete the check so it prints `True`.", '''
            def parse(version):
                return ___(int(part) for part in version.___("."))
            print(parse("2.10.0") > parse("2.9.9"))
        ''', ["tuple", "split", "str", "join"], ["tuple", "split"], "Split at the dots, convert to numbers, collect in a tuple.", expect="True", topic="Version numbers and specifiers"),
        match([["==2.4.1", "Exactly this version"], ["~=2.4.1", "2.4.1 or later, within 2.4"], ["!=2.4.1", "Anything but this version"], [">=2.4,<3", "From 2.4 up to, not including, 3"]],
              prompt="Match each specifier to what it accepts.", topic="Version numbers and specifiers"),
        arrange("Arrange the lines so the program prints the names in the file: `['flask', 'rich']`.", ["text = \"# web\\nflask\\nrich\"", "lines = text.splitlines()", "names = [line for line in lines if not line.startswith(\"#\")]", "print(names)"],
                "Split into lines, drop comments, print.", expect="['flask', 'rich']", topic="requirements.txt"),
        write("Print the newest of the versions `1.9.0`, `1.10.2` and `1.10.0`:\n\n```\n1.10.2\n```", "1.10.2", '''
            versions = ["1.9.0", "1.10.2", "1.10.0"]
            print(max(versions, key=lambda v: [int(part) for part in v.split(".")]))
        ''', "Use max with a key that turns each version into numbers.", starter='versions = ["1.9.0", "1.10.2", "1.10.0"]\n', topic="Version numbers and specifiers"),
    ],
    tasks=[
        task("easy", "Parse a version", "Write `parse(version)` that turns `2.31.0` into `(2, 31, 0)`, adding zeros when parts are missing:\n\n```\n(2, 31, 0)\n(3, 0, 0)\nTrue\n```",
             requirements=["Always return three numbers."], constraints=MOD, starter="",
             solution=S('''
                 def parse(version):
                     parts = [int(part) for part in version.split(".")]
                     while len(parts) < 3:
                         parts.append(0)
                     return tuple(parts)


                 print(parse("2.31.0"))
                 print(parse("3"))
                 print(parse("2.10") > parse("2.9.9"))
             '''), out="(2, 31, 0)\n(3, 0, 0)\nTrue",
             tests=[T("more", "[parse('0.5'), parse('10.0.12'), parse('1.0') == parse('1')]", [[0, 5, 0], [10, 0, 12], True], hidden=True)],
             hints=["Split at the dots and convert each part.", "Append zeros until there are three parts."]),
        task("easy", "What kind of release?", "Write `release_type(old, new)` returning `major`, `minor`, `patch` or `same` for three-part versions:\n\n```\n2.4.1 -> 3.0.0: major\n2.4.1 -> 2.5.0: minor\n2.4.1 -> 2.4.2: patch\n```",
             requirements=["Compare the parts from left to right."], constraints=MOD, starter="",
             solution=S('''
                 def release_type(old, new):
                     for name, a, b in zip(("major", "minor", "patch"), old.split("."), new.split(".")):
                         if a != b:
                             return name
                     return "same"


                 for new in ["3.0.0", "2.5.0", "2.4.2"]:
                     print(f"2.4.1 -> {new}: {release_type('2.4.1', new)}")
             '''), out="2.4.1 -> 3.0.0: major\n2.4.1 -> 2.5.0: minor\n2.4.1 -> 2.4.2: patch",
             tests=[T("more", "[release_type('1.0.0', '1.0.0'), release_type('1.9.9', '1.10.0'), release_type('0.1.0', '1.1.0')]", ["same", "minor", "major"], hidden=True)],
             hints=["The first part that differs decides.", "zip the names with both lists of parts."]),
        task("easy", "The next version", "Write `bump(version, part)`: `major` resets minor and patch to 0, `minor` resets patch, `patch` adds one:\n\n```\n3.0.0\n2.5.0\n2.4.2\n```",
             requirements=["Return a string."], constraints=MOD, starter="",
             solution=S('''
                 def bump(version, part):
                     major, minor, patch = (int(n) for n in version.split("."))
                     if part == "major":
                         return f"{major + 1}.0.0"
                     if part == "minor":
                         return f"{major}.{minor + 1}.0"
                     return f"{major}.{minor}.{patch + 1}"


                 for part in ["major", "minor", "patch"]:
                     print(bump("2.4.1", part))
             '''), out="3.0.0\n2.5.0\n2.4.2",
             tests=[T("carry", "[bump('0.9.9', 'patch'), bump('0.9.9', 'minor'), bump('9.1.1', 'major')]", ["0.9.10", "0.10.0", "10.0.0"], hidden=True)],
             hints=["Everything to the right of the bumped part becomes 0.", "9 + 1 is 10: versions don't carry over."]),
        task("easy", "Clean a requirements file", "Write `read_requirements(text)` returning the requirement lines without comments (including ones at the end of a line), blank lines or extra spaces:\n\n```\n['requests>=2.31,<3', 'flask==3.0.3', 'rich']\n```",
             requirements=["Keep the order."], constraints=MOD, starter='TEXT = "# web\\nrequests>=2.31,<3\\n\\n  flask==3.0.3  # pinned\\nrich\\n"\n',
             solution=S('''
                 TEXT = "# web\\nrequests>=2.31,<3\\n\\n  flask==3.0.3  # pinned\\nrich\\n"


                 def read_requirements(text):
                     lines = [line.split("#")[0].strip() for line in text.splitlines()]
                     return [line for line in lines if line]


                 print(read_requirements(TEXT))
             '''), out="['requests>=2.31,<3', 'flask==3.0.3', 'rich']",
             tests=[T("only comments", "[read_requirements('# a\\n#b\\n'), read_requirements('x\\ny # z # w')]", [[], ["x", "y"]], hidden=True)],
             hints=["line.split('#')[0] keeps what's before the comment.", "Empty strings are falsy."]),
        task("easy", "What's missing?", "Given the needed package names and what's installed (`{name: version}`), write `missing(needed, installed)`. Names ignore capitals, and `_` equals `-`. Return the missing names, sorted, in lower case with `-`:\n\n```\n['python-dateutil', 'rich']\n```",
             requirements=["Write a normalise(name) helper."], constraints=MOD, starter='NEEDED = ["Flask", "rich", "python_dateutil", "typing_extensions"]\nINSTALLED = {"flask": "3.0.3", "typing-extensions": "4.12.2"}\n',
             solution=S('''
                 NEEDED = ["Flask", "rich", "python_dateutil", "typing_extensions"]
                 INSTALLED = {"flask": "3.0.3", "typing-extensions": "4.12.2"}


                 def normalise(name):
                     return name.lower().replace("_", "-")


                 def missing(needed, installed):
                     have = {normalise(name) for name in installed}
                     return sorted({normalise(name) for name in needed} - have)


                 print(missing(NEEDED, INSTALLED))
             '''), out="['python-dateutil', 'rich']",
             tests=[T("other side", "[missing(['a-b'], {'A_B': '1'}), missing(['X', 'x'], {})]", [[], ["x"]], hidden=True)],
             hints=["Normalise both sides before comparing.", "Set difference: needed - have."]),
        task("intermediate", "Split a requirement", "Write `split_requirement(line)` returning `(name, [(operator, version), ...])` for lines such as `requests>=2.31,<3`:\n\n```\n('requests', [('>=', '2.31'), ('<', '3')])\n('rich', [])\n```",
             requirements=["Operators: ==, !=, >=, <=, ~=, > and <."], constraints=MOD, starter="import re\n",
             solution=S('''
                 import re

                 OPERATOR = r"(==|!=|>=|<=|~=|>|<)"


                 def split_requirement(line):
                     name = re.match(r"[\\w-]+", line).group()
                     return name, re.findall(OPERATOR + r"\\s*([\\d.]+)", line[len(name):])


                 print(split_requirement("requests>=2.31,<3"))
                 print(split_requirement("rich"))
             '''), out="('requests', [('>=', '2.31'), ('<', '3')])\n('rich', [])",
             tests=[T("more", "[split_requirement('a-b ~= 1.4.2'), split_requirement('x!=2.0, >1')]", [["a-b", [["~=", "1.4.2"]]], ["x", [["!=", "2.0"], [">", "1"]]]], hidden=True)],
             hints=["Put >= before > in the pattern, or > matches first.", "findall with two groups returns a list of pairs."]),
        task("intermediate", "Does it satisfy?", "Write `satisfies(version, spec)` for comma-separated rules using `==`, `!=`, `>=`, `<=`, `>` and `<`. An empty spec accepts everything:\n\n```\n2.32.4 True\n3.0.0 False\n2.31 True\n```",
             requirements=["Treat 2.31 and 2.31.0 as equal."], constraints=MOD, starter="import operator\nimport re\n",
             solution=S('''
                 import operator
                 import re

                 OPERATORS = {"==": operator.eq, "!=": operator.ne, ">=": operator.ge,
                              "<=": operator.le, ">": operator.gt, "<": operator.lt}


                 def parse(version):
                     parts = [int(part) for part in version.split(".")]
                     return tuple(parts + [0] * (3 - len(parts)))


                 def satisfies(version, spec):
                     rules = re.findall(r"(==|!=|>=|<=|>|<)\\s*([\\d.]+)", spec)
                     return all(OPERATORS[op](parse(version), parse(limit)) for op, limit in rules)


                 for version in ["2.32.4", "3.0.0", "2.31"]:
                     print(version, satisfies(version, ">=2.31.0,<3"))
             '''), out="2.32.4 True\n3.0.0 False\n2.31 True",
             tests=[T("more", "[satisfies('1.0', ''), satisfies('2.10', '>2.9'), satisfies('1.2.3', '!=1.2.3'), satisfies('1.5', '==1.5.0'), satisfies('1.0.1', '<=1.0')]", [True, True, False, True, False], hidden=True)],
             hints=["The operator module turns '>=' into operator.ge.", "all() of an empty list is True."]),
        task("intermediate", "The newest version that fits", "Write `best(versions, low, below)` returning the newest version with low <= version < below, or None:\n\n```\n2.10.1\nNone\n```",
             requirements=["Compare as numbers."], constraints=MOD, starter='VERSIONS = ["2.9.0", "2.10.1", "3.0.0", "2.10.0", "1.9.9"]\n',
             solution=S('''
                 VERSIONS = ["2.9.0", "2.10.1", "3.0.0", "2.10.0", "1.9.9"]


                 def parse(version):
                     return tuple(int(part) for part in version.split("."))


                 def best(versions, low, below):
                     fitting = [v for v in versions if parse(low) <= parse(v) < parse(below)]
                     return max(fitting, key=parse, default=None)


                 print(best(VERSIONS, "2.0.0", "3.0.0"))
                 print(best(VERSIONS, "4.0.0", "5.0.0"))
             '''), out="2.10.1\nNone",
             tests=[T("limits", "[best(VERSIONS, '3.0.0', '4.0.0'), best(VERSIONS, '1.0.0', '2.9.0'), best([], '1.0.0', '2.0.0')]", ["3.0.0", "1.9.9", None], hidden=True)],
             hints=["Filter first, then take the maximum.", "max(..., default=None) handles an empty list."]),
        task("intermediate", "Report on a project", "Write `describe(toml_text)` returning lines with the name and version, the number of dependencies, and each optional group with its size:\n\n```\nshop 1.2.0\n2 dependencies\ndev: 1\ndocs: 2\n```",
             requirements=["Missing tables count as empty; a missing version is 0.0.0."], constraints=MOD,
             starter='import tomllib\n\nTEXT = """\n[project]\nname = "shop"\nversion = "1.2.0"\ndependencies = ["requests>=2.31,<3", "rich"]\n\n[project.optional-dependencies]\ndev = ["pytest>=8"]\ndocs = ["sphinx", "furo"]\n"""\n',
             solution='import tomllib\n\nTEXT = """\n[project]\nname = "shop"\nversion = "1.2.0"\ndependencies = ["requests>=2.31,<3", "rich"]\n\n[project.optional-dependencies]\ndev = ["pytest>=8"]\ndocs = ["sphinx", "furo"]\n"""\n\n\ndef describe(toml_text):\n    project = tomllib.loads(toml_text)["project"]\n    lines = [f"{project[\'name\']} {project.get(\'version\', \'0.0.0\')}"]\n    lines.append(f"{len(project.get(\'dependencies\', []))} dependencies")\n    for group, items in project.get("optional-dependencies", {}).items():\n        lines.append(f"{group}: {len(items)}")\n    return lines\n\n\nprint("\\n".join(describe(TEXT)))',
             out="shop 1.2.0\n2 dependencies\ndev: 1\ndocs: 2",
             tests=[T("small", "describe('[project]\\nname = \"x\"')", ["x 0.0.0", "0 dependencies"], hidden=True)],
             hints=["tomllib.loads(text)['project'] is a dict.", "Use .get(key, default) for what may be missing."]),
        task("intermediate", "Compare two lock files", "Write `changes(old, new)` for `{name: version}` dicts, returning sorted lines: `+ name version` (added), `- name version` (removed) and `~ name old -> new` (changed), sorted by package name:\n\n```\n~ flask 3.0.2 -> 3.0.3\n+ httpx 0.27.0\n- requests 2.31.0\n```",
             requirements=["Skip packages that haven't changed."], constraints=MOD, starter='OLD = {"flask": "3.0.2", "requests": "2.31.0", "rich": "13.7.1"}\nNEW = {"rich": "13.7.1", "httpx": "0.27.0", "flask": "3.0.3"}\n',
             solution=S('''
                 OLD = {"flask": "3.0.2", "requests": "2.31.0", "rich": "13.7.1"}
                 NEW = {"rich": "13.7.1", "httpx": "0.27.0", "flask": "3.0.3"}


                 def changes(old, new):
                     lines = []
                     for name in sorted(old.keys() | new.keys()):
                         if name not in old:
                             lines.append(f"+ {name} {new[name]}")
                         elif name not in new:
                             lines.append(f"- {name} {old[name]}")
                         elif old[name] != new[name]:
                             lines.append(f"~ {name} {old[name]} -> {new[name]}")
                     return lines


                 print("\\n".join(changes(OLD, NEW)))
             '''), out="~ flask 3.0.2 -> 3.0.3\n+ httpx 0.27.0\n- requests 2.31.0",
             tests=[T("nothing", "[changes(OLD, OLD), changes({}, {'a': '1'})]", [[], ["+ a 1"]], hidden=True)],
             hints=["old.keys() | new.keys() is every name.", "Three cases: only new, only old, both but different."]),
        task("advanced", "Install order", "A package must be installed after everything it needs. Write `install_order(requires, package)` returning the names in order (needs first, in listed order, each once), and raising `ValueError` with `circular dependency: NAME` for a circle:\n\n```\n['urllib3', 'idna', 'requests', 'pygments', 'rich', 'shop']\ncircular dependency: a\n```",
             requirements=["Packages not in the dictionary need nothing."], constraints=MOD, starter='REQUIRES = {"shop": ["requests", "rich"], "requests": ["urllib3", "idna"], "rich": ["pygments", "idna"]}\n',
             solution=S('''
                 REQUIRES = {"shop": ["requests", "rich"], "requests": ["urllib3", "idna"], "rich": ["pygments", "idna"]}


                 def install_order(requires, package):
                     order = []
                     in_progress = set()

                     def visit(name):
                         if name in order:
                             return
                         if name in in_progress:
                             raise ValueError(f"circular dependency: {name}")
                         in_progress.add(name)
                         for needed in requires.get(name, []):
                             visit(needed)
                         order.append(name)

                     visit(package)
                     return order


                 print(install_order(REQUIRES, "shop"))
                 try:
                     install_order({"a": ["b"], "b": ["a"]}, "a")
                 except ValueError as error:
                     print(error)
             '''), out="['urllib3', 'idna', 'requests', 'pygments', 'rich', 'shop']\ncircular dependency: a",
             tests=[T("shared", "install_order({'x': ['y', 'z'], 'y': ['w'], 'z': ['w']}, 'x')", ["w", "y", "z", "x"], hidden=True), T("alone", "install_order({}, 'solo')", ["solo"], hidden=True)],
             hints=["Visit what a package needs before adding the package.", "Meeting a package you haven't finished yet means a circle."]),
        task("advanced", "Combine the rules", "Two packages need the same dependency. Each rule is `(low, below)`: at least low, less than below. Write `combine(rules)` returning the tightest `(low, below)`, or raising `ValueError('no version fits')` when they conflict:\n\n```\n('2.10.0', '3.0.0')\nno version fits\n```",
             requirements=["Compare as numbers."], constraints=MOD, starter="",
             solution=S('''
                 def parse(version):
                     return tuple(int(part) for part in version.split("."))


                 def combine(rules):
                     low = max((rule[0] for rule in rules), key=parse)
                     below = min((rule[1] for rule in rules), key=parse)
                     if parse(low) >= parse(below):
                         raise ValueError("no version fits")
                     return low, below


                 print(combine([("2.9.0", "4.0.0"), ("2.10.0", "3.0.0")]))
                 try:
                     combine([("1.0.0", "2.0.0"), ("2.0.0", "3.0.0")])
                 except ValueError as error:
                     print(error)
             '''), out="('2.10.0', '3.0.0')\nno version fits",
             tests=[T("three", "combine([('1.0.0', '10.0.0'), ('1.2.0', '9.0.0'), ('1.1.0', '11.0.0')])", ["1.2.0", "9.0.0"], hidden=True), T("conflict", "_message(combine, [('5.0.0', '6.0.0'), ('1.0.0', '2.0.0')])", "no version fits", hidden=True)],
             hints=["The largest lower limit and the smallest upper limit win.", "If low isn't below the upper limit, nothing fits."]),
        task("advanced", "Resolve versions", "Write `resolve(index, wanted)`: for each package, in order, choose the newest available version that meets **every** rule. `wanted` is a list of `(name, low, below)` and a package can appear several times. Return `{name: version}`, or raise `ValueError` with `cannot resolve NAME`:\n\n```\n{'web': '2.4.0', 'log': '1.10.0'}\ncannot resolve web\n```",
             requirements=["Keep the order in which names first appear."], constraints=MOD, starter='INDEX = {"web": ["2.0.0", "2.4.0", "3.1.0"], "log": ["1.9.0", "1.10.0"]}\n',
             solution=S('''
                 INDEX = {"web": ["2.0.0", "2.4.0", "3.1.0"], "log": ["1.9.0", "1.10.0"]}


                 def parse(version):
                     return tuple(int(part) for part in version.split("."))


                 def resolve(index, wanted):
                     rules = {}
                     for name, low, below in wanted:
                         rules.setdefault(name, []).append((parse(low), parse(below)))
                     chosen = {}
                     for name, limits in rules.items():
                         fitting = [v for v in index.get(name, [])
                                    if all(low <= parse(v) < below for low, below in limits)]
                         if not fitting:
                             raise ValueError(f"cannot resolve {name}")
                         chosen[name] = max(fitting, key=parse)
                     return chosen


                 print(resolve(INDEX, [("web", "2.0.0", "4.0.0"), ("log", "1.0.0", "2.0.0"), ("web", "1.0.0", "3.0.0")]))
                 try:
                     resolve(INDEX, [("web", "3.0.0", "4.0.0"), ("web", "2.0.0", "3.0.0")])
                 except ValueError as error:
                     print(error)
             '''), out="{'web': '2.4.0', 'log': '1.10.0'}\ncannot resolve web",
             tests=[T("unknown", "_message(resolve, INDEX, [('nope', '1.0.0', '2.0.0')])", "cannot resolve nope", hidden=True), T("newest", "resolve(INDEX, [('web', '1.0.0', '9.0.0')])", {"web": "3.1.0"}, hidden=True)],
             hints=["First collect all the rules for each package.", "Then filter the index and take the newest."]),
        task("debugging", "Fix: the wrong newest version", "This picks 1.9.0 as the newest because it compares text. Fix `newest`:\n\n```\n1.10.0\n```",
             requirements=["Return the original string."], constraints=MOD,
             starter='def newest(versions):\n    return max(versions)\n\n\nprint(newest(["1.2.0", "1.10.0", "1.9.0"]))\n',
             solution='def newest(versions):\n    return max(versions, key=lambda version: [int(part) for part in version.split(".")])\n\n\nprint(newest(["1.2.0", "1.10.0", "1.9.0"]))',
             out="1.10.0", tests=[T("more", "[newest(['9.0', '10.0']), newest(['0.0.9', '0.0.11', '0.0.2'])]", ["10.0", "0.0.11"], hidden=True)],
             hints=["max takes a key function.", "Turn each version into a list of ints."]),
        task("debugging", "Fix: too strict, too loose", "The rule should be `>=2.4.0,<3.0.0`, but this check refuses 2.4.0 itself and accepts 3.0.0. Fix both ends:\n\n```\n[False, True, True, False]\n```",
             requirements=["Keep the parse function."], constraints=MOD,
             starter='def parse(version):\n    return tuple(int(part) for part in version.split("."))\n\n\ndef accepts(version):\n    return parse("2.4.0") < parse(version) <= parse("3.0.0")\n\n\nprint([accepts(v) for v in ["2.3.9", "2.4.0", "2.99.0", "3.0.0"]])\n',
             solution='def parse(version):\n    return tuple(int(part) for part in version.split("."))\n\n\ndef accepts(version):\n    return parse("2.4.0") <= parse(version) < parse("3.0.0")\n\n\nprint([accepts(v) for v in ["2.3.9", "2.4.0", "2.99.0", "3.0.0"]])',
             out="[False, True, True, False]", tests=[T("more", "[accepts('2.10.0'), accepts('3.0.1'), accepts('2.4.1')]", [True, False, True], hidden=True)],
             hints=[">= includes the limit.", "< leaves it out."]),
        task("real-world", "An upgrade adviser", "Read `NAME INSTALLED LATEST` lines until `done` and advise: `up to date`, `safe to upgrade` (minor or patch) or `check the changes first` (major). Finish with a count of the packages to upgrade:\n\n```\nPackage: flask 3.0.2 3.0.3\nflask: safe to upgrade (3.0.2 -> 3.0.3)\nPackage: rich 13.7.1 13.7.1\nrich: up to date\nPackage: numpy 1.26.4 2.0.0\nnumpy: check the changes first (1.26.4 -> 2.0.0)\nPackage: done\n2 to upgrade\n```",
             requirements=["Write advise(name, installed, latest).", "An installed version newer than the latest is also up to date."], constraints=MOD + INP, stdin="flask 3.0.2 3.0.3\nrich 13.7.1 13.7.1\nnumpy 1.26.4 2.0.0\ndone\n", starter="",
             solution=S('''
                 def parse(version):
                     return tuple(int(part) for part in version.split("."))


                 def advise(name, installed, latest):
                     old, new = parse(installed), parse(latest)
                     if old >= new:
                         return f"{name}: up to date"
                     advice = "safe to upgrade" if old[0] == new[0] else "check the changes first"
                     return f"{name}: {advice} ({installed} -> {latest})"


                 count = 0
                 while True:
                     line = input("Package: ").strip()
                     if line == "done":
                         break
                     message = advise(*line.split())
                     print(message)
                     if "->" in message:
                         count += 1
                 print(f"{count} to upgrade")
             '''), out="Package: flask 3.0.2 3.0.3\nflask: safe to upgrade (3.0.2 -> 3.0.3)\nPackage: rich 13.7.1 13.7.1\nrich: up to date\nPackage: numpy 1.26.4 2.0.0\nnumpy: check the changes first (1.26.4 -> 2.0.0)\nPackage: done\n2 to upgrade", sample_lines=2,
             tests=[T("numbers", "[advise('a', '1.9.0', '1.10.0'), advise('b', '2.0.0', '1.0.0')]", ["a: safe to upgrade (1.9.0 -> 1.10.0)", "b: up to date"], hidden=True), T("none", "run_program('done\\n').split(chr(10))[-1]", "0 to upgrade", hidden=True)],
             hints=["advise(*line.split()) passes the three words.", "Compare the first numbers to spot a major change."]),
    ],
    challenge=challenge("Intermediate", "Check an environment",
        "Compare a project's rules with what's installed. For each `(name, low, below)` print `ok`, `missing` or `wrong version`:\n\n```\nflask 3.0.3: ok\nrequests: missing\nrich 12.0.0: wrong version (need >=13.0.0,<14.0.0)\n```",
        requirements=["Write check_environment(rules, installed) returning the lines."], constraints=MOD,
        starter='RULES = [("flask", "3.0.0", "4.0.0"), ("requests", "2.31.0", "3.0.0"), ("rich", "13.0.0", "14.0.0")]\nINSTALLED = {"flask": "3.0.3", "rich": "12.0.0"}\n',
        solution=S('''
            RULES = [("flask", "3.0.0", "4.0.0"), ("requests", "2.31.0", "3.0.0"), ("rich", "13.0.0", "14.0.0")]
            INSTALLED = {"flask": "3.0.3", "rich": "12.0.0"}


            def parse(version):
                return tuple(int(part) for part in version.split("."))


            def check_environment(rules, installed):
                lines = []
                for name, low, below in rules:
                    version = installed.get(name)
                    if version is None:
                        lines.append(f"{name}: missing")
                    elif parse(low) <= parse(version) < parse(below):
                        lines.append(f"{name} {version}: ok")
                    else:
                        lines.append(f"{name} {version}: wrong version (need >={low},<{below})")
                return lines


            print("\\n".join(check_environment(RULES, INSTALLED)))
        '''), out="flask 3.0.3: ok\nrequests: missing\nrich 12.0.0: wrong version (need >=13.0.0,<14.0.0)",
        tests=[T("numbers", "check_environment([('a', '1.9.0', '2.0.0')], {'a': '1.10.0'})", ["a 1.10.0: ok"], hidden=True), T("upper limit", "check_environment([('a', '1.0.0', '2.0.0')], {'a': '2.0.0'})", ["a 2.0.0: wrong version (need >=1.0.0,<2.0.0)"], hidden=True)],
        hints=["installed.get(name) is None when it's missing.", "Compare parsed versions, never text."]),
)

NET = ["No real network: the code runner is offline, so use the fake replies given."]

L10 = lesson(
    title="API integration",
    minutes=50,
    objectives=[
        "Explain what a web API, a request and a response are.",
        "Build URLs, headers and JSON bodies for requests.",
        "Read JSON replies safely.",
        "Handle status codes, errors, retries and rate limits.",
        "Write an API client that can be tested without a network.",
    ],
    intro=P("""
        Weather in an app, "Pay now" in a shop, a map in a taxi service: programs get these from other programs through **APIs**. Your Python code can do the same: send a request over the internet, get data back as JSON.

        The code runner for this course has no internet access, so the exercises use **fake replies**. That isn't a trick: it's how professionals test API code too.
    """),
    definition=P("""
        An **API** (application programming interface) is a set of rules for programs to talk to each other. A **web API** uses HTTP:

        - the **request** has a method (`GET`), a URL, headers and sometimes a body;
        - the **response** has a status code (`200`), headers and usually a **JSON** body.

        In a **REST** API, URLs name things and methods say what to do with them:

        ```
        GET    /tasks       list the tasks
        GET    /tasks/7     read one
        POST   /tasks       create one
        PATCH  /tasks/7     change part of it
        DELETE /tasks/7     delete it
        ```
    """),
    why=P("""
        - **Live data**: weather, prices, maps and news.
        - **Services you don't have to build**: payments, email, translation.
        - **Automation**: connect tools that weren't made for each other.
        - **Structure**: phone app, website and scripts can share one API.
    """),
    how=P("""
        1. Read the API's documentation: address, methods, limits and how to sign in.
        2. Build the request: URL, query parameters, headers, body.
        3. Send it with a **timeout**.
        4. Check the status code before you use the data.
        5. Turn the JSON into your own objects, and handle what can go wrong.
    """),
    syntax=dict(
        code=D('''
            import json
            import os
            from urllib.parse import urlencode
            from urllib.request import Request, urlopen

            url = "https://api.example.com/tasks?" + urlencode({"done": "false", "page": 1})
            headers = {"Authorization": "Bearer " + os.environ["TASKS_TOKEN"]}
            request = Request(url, headers=headers)
            with urlopen(request, timeout=10) as response:
                tasks = json.load(response)
            print(len(tasks))
        '''),
        notes=[
            "The reply is JSON.",
            "The secret token is in the environment.",
            "Builds the ?key=value part safely.",
            "Python's built-in HTTP client.",
            "The address and the query parameters.",
            "Who we are. Never write the token in the code.",
            "The request, not yet sent.",
            "Send it. The timeout stops it waiting for ever.",
            "Read the JSON into Python data.",
            "Ordinary lists and dicts from here on.",
        ],
    ),
    explanation=[
        dict(heading="Requests and responses", body=P("""
            | Method | Meaning | Safe to repeat? |
            |---|---|---|
            | `GET` | read | yes |
            | `POST` | create | no: you might create two |
            | `PUT` | replace | yes |
            | `PATCH` | change part | it depends |
            | `DELETE` | delete | yes |

            Most projects use the third-party package **requests** because it reads better:

            ```
            import requests
            response = requests.get(url, params={"page": 1}, timeout=10)
            response.raise_for_status()
            tasks = response.json()
            ```

            The ideas are the same as with `urllib`, which needs no installation.
        """)),
        dict(heading="Building requests", body=P("""
            Let `urlencode` build the query, because spaces, `&` and accents must be escaped:

            ```
            urlencode({"q": "fish & chips"})      # q=fish+%26+chips
            ```

            Use `quote` for a value inside the path. A JSON body is text turned into bytes, with a header that says what it is:

            ```
            Request(url, method="POST",
                    data=json.dumps({"title": "Buy milk"}).encode(),
                    headers={"Content-Type": "application/json"})
            ```

            **API keys** are passwords: read them from the environment, send them in a header rather than the URL, and never commit or log them.
        """)),
        dict(heading="Reading JSON responses", body=P("""
            `json.loads(text)` gives dicts and lists. Don't trust the shape: fields can be missing or `null`:

            ```
            city = data.get("address", {}).get("city", "unknown")
            ```

            Convert the reply to your own type **in one place**. If the API renames a field, one function changes:

            ```
            def task_from_json(data):
                return Task(id=data["id"], title=data["title"], done=data.get("completed", False))
            ```

            Long lists come in **pages**: keep asking for the next page until there isn't one.
        """)),
        dict(heading="Status codes and errors", body=P("""
            | Code | Means | What to do |
            |---|---|---|
            | 200, 201, 204 | OK, created, no content | use the result |
            | 400, 422 | your request is wrong | fix it; don't retry |
            | 401, 403 | not signed in, not allowed | check the key |
            | 404 | doesn't exist | tell the user |
            | 429 | too many requests | wait, then retry |
            | 500–599 | the server's problem | retry a few times |

            Retry only problems that can pass, a limited number of times, waiting longer each time (**exponential backoff**: 1, 2, 4 seconds). Respect a `Retry-After` header.

            No reply at all (no connection, a timeout) raises an exception instead: catch it and give a helpful message.
        """)),
        dict(heading="Testable API clients", body=P("""
            Put everything about one API in a **client** class, and pass in the function that really sends requests:

            ```
            class TaskClient:
                def __init__(self, send):
                    self.send = send

                def titles(self):
                    status, data = self.send("GET", "/tasks")
                    ...
            ```

            In production `send` uses the network; in tests it's a small fake that returns prepared replies. The tests are fast, free and work offline, and you can produce errors that are hard to cause for real. This is **dependency injection**, covered in the next lesson.
        """)),
    ],
    examples=[
        example("Building a URL", '''
            from urllib.parse import parse_qs, quote, urlencode, urlsplit

            params = {"q": "fish & chips", "page": 2}
            url = f"https://api.example.com/cities/{quote('São Paulo')}/places?{urlencode(params)}"
            print(url)
            parts = urlsplit(url)
            print(parts.netloc, parse_qs(parts.query))
        ''', "https://api.example.com/cities/S%C3%A3o%20Paulo/places?q=fish+%26+chips&page=2\napi.example.com {'q': ['fish & chips'], 'page': ['2']}", [
            "Tools for making and reading URLs.",
            "The query parameters.",
            "quote for the path, urlencode for the query.",
            "Spaces, & and ã are escaped.",
            "Take a URL apart...",
            "...to get the host and the original values.",
        ]),
        example("Preparing a request", '''
            import json
            from urllib.request import Request

            body = json.dumps({"title": "Buy milk"}).encode("utf-8")
            request = Request(
                "https://api.example.com/tasks",
                data=body,
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            print(request.get_method(), request.full_url)
            print(request.data)
        ''', "POST https://api.example.com/tasks\nb'{\"title\": \"Buy milk\"}'", [
            "For the body.",
            "Describes a request.",
            "Python data → JSON text → bytes.",
            "Only prepared: nothing is sent until urlopen.",
            "Where.",
            "What we send.",
            "What kind of data it is.",
            "Create something.",
            "...",
            "Check the method and address.",
            "The bytes that would travel.",
        ]),
        example("From JSON to your own type", '''
            import json
            from dataclasses import dataclass

            @dataclass
            class City:
                name: str
                temperature: float
                wind: float | None

            def city_from_json(data):
                current = data["current"]
                return City(data["name"], current["temp_c"], current.get("wind_kph"))

            reply = '{"name": "Oslo", "current": {"temp_c": 4.5}}'
            print(city_from_json(json.loads(reply)))
        ''', "City(name='Oslo', temperature=4.5, wind=None)", [
            "Reads JSON.",
            "For a small class.",
            "Our own type...",
            "...with our own names.",
            "Always there.",
            "Always there.",
            "May be missing.",
            "One place that knows the API's format.",
            "A nested dictionary.",
            "get gives None for a missing field.",
            "What the server might send.",
            "The rest of the program uses City, never raw JSON.",
        ]),
        example("Retrying with backoff", '''
            replies = [(503, None), (429, None), (200, {"rate": 1.17})]

            def send(path):
                return replies.pop(0)

            def get_with_retry(path, attempts=4):
                wait = 1
                for attempt in range(1, attempts + 1):
                    status, data = send(path)
                    if status == 200:
                        return data
                    if status != 429 and status < 500:
                        raise RuntimeError(f"request failed: {status}")
                    print(f"attempt {attempt}: {status}, waiting {wait}s")
                    wait *= 2
                raise RuntimeError("the service isn't answering")

            print(get_with_retry("/rate"))
        ''', "attempt 1: 503, waiting 1s\nattempt 2: 429, waiting 2s\n{'rate': 1.17}", [
            "Prepared replies: two problems, then success.",
            "A fake network...",
            "...that gives the next reply.",
            "Try a limited number of times.",
            "The first pause.",
            "Up to four attempts.",
            "Ask.",
            "It worked...",
            "...so stop.",
            "A 400 or 404 won't fix itself...",
            "...so don't retry it.",
            "Real code would call time.sleep(wait) here.",
            "Wait twice as long next time.",
            "Give up in the end.",
            "The third attempt succeeds.",
        ]),
        example("A client with a fake", '''
            class TaskClient:
                def __init__(self, send):
                    self.send = send

                def open_titles(self):
                    titles = []
                    page = 1
                    while page:
                        status, data = self.send("GET", f"/tasks?page={page}")
                        if status != 200:
                            raise RuntimeError(f"API error {status}")
                        titles += [t["title"] for t in data["items"] if not t["done"]]
                        page = data["next"]
                    return titles

            def fake_send(method, path):
                pages = {
                    "/tasks?page=1": {"items": [{"title": "Milk", "done": False}], "next": 2},
                    "/tasks?page=2": {"items": [{"title": "Post", "done": True}, {"title": "Call Bo", "done": False}], "next": None},
                }
                return 200, pages[path]

            print(TaskClient(fake_send).open_titles())
        ''', "['Milk', 'Call Bo']", [
            "Everything about this API in one class.",
            "How to send is passed in...",
            "...and kept.",
            "Collect from every page.",
            "...",
            "Start at page 1.",
            "Until there's no next page...",
            "...ask for one...",
            "...check the status...",
            "...and stop on a problem.",
            "Keep the unfinished tasks.",
            "None ends the loop.",
            "...",
            "The fake: same arguments, prepared answers.",
            "Two pages.",
            "The first points to page 2.",
            "The second is the last.",
            "...",
            "Always OK.",
            "The client can't tell the difference: no network needed.",
        ]),
    ],
    applications=[
        dict(title="Payments", body="Shops send card payments to a provider's API instead of handling cards themselves."),
        dict(title="AI assistants", body="Programs send text to a language model's API and receive an answer."),
        dict(title="Company tools", body="A script copies new orders from the shop to the accounts system every hour."),
        dict(title="Mobile apps", body="Almost every app is a screen in front of a web API."),
    ],
    comparison=dict(
        title="API or web scraping?",
        intro="Two ways to get data from a website.",
        columns=["", "API", "Scraping"],
        rows=[
            ["Made for programs", "yes", "no: you read pages made for people"],
            ["Format", "JSON", "HTML you must search"],
            ["When the site's design changes", "keeps working", "often breaks"],
            ["Rules", "documented, usually with limits", "check the site's terms first"],
        ],
    ),
    mistakes=[
        mistake("No timeout", '''
            urlopen(request)
        ''', '''
            urlopen(request, timeout=10)
        ''', "Without one your program can wait for ever."),
        mistake("Building the query by hand", '''
            url = base + "?q=" + text        # breaks for "fish & chips"
        ''', '''
            url = base + "?" + urlencode({"q": text})
        ''', "Special characters must be escaped."),
        mistake("Using the data without checking the status", '''
            data = response.json()
            print(data["items"])             # KeyError when the reply is an error
        ''', '''
            response.raise_for_status()
            print(response.json()["items"])
        ''', "Error replies have a different shape."),
        mistake("Retrying everything for ever", '''
            while True:
                status, data = send(path)
        ''', '''
            for attempt in range(3):         # and only for 429 and 5xx
                status, data = send(path)
        ''', "You'd overload the service, and a 404 never becomes a 200."),
    ],
    best=[
        "Always set a timeout and check the status code.",
        "Keep keys in the environment and send them in headers.",
        "Convert JSON to your own types in one function.",
        "Retry only 429 and 5xx, a few times, with growing waits.",
        "Pass the sending function into the client so tests can use a fake.",
    ],
    summary=[
        "A web API answers HTTP requests, usually with JSON.",
        "Methods say what to do; URLs say to what.",
        "urlencode and json.dumps build requests safely.",
        "2xx is success, 4xx is your mistake, 5xx is the server's.",
        "Clients that accept a send function are easy to test offline.",
    ],
    quiz=[
        output('''
            from urllib.parse import urlencode
            print(urlencode({"q": "a b", "n": 5}))
        ''', ["q=a+b&n=5", "q=a b&n=5", "{'q': 'a b', 'n': 5}"], 0, "Spaces become + and pairs are joined with &.",
            whys={1: "A URL can't contain a space.", 2: "The result is text for a URL."}, topic="Building requests"),
        output('''
            import json
            data = json.loads('{"name": "Ana", "address": null}')
            print(data.get("address"), data.get("phone", "none"))
        ''', ["None none", "null none", "None None"], 0, "null becomes None; a missing key gives the default.",
            whys={1: "JSON null is Python's None.", 2: "The default for phone is 'none'."}, topic="Reading JSON responses"),
        choice("Which request creates a new task in a REST API?", ["POST /tasks", "GET /tasks", "DELETE /tasks/1", "GET /tasks/new"], 0,
               "POST to the collection creates an item.", whys={1: "That lists them.", 2: "That removes one.", 3: "GET only reads."}, topic="Requests and responses"),
        choice("You get status 404. What should the program do?", ["Report that it doesn't exist; don't retry", "Retry until it works", "Create a new API key", "Ignore it"], 0,
               "Asking again gives the same answer.", whys={1: "A 404 doesn't fix itself.", 2: "401 or 403 would suggest that.", 3: "Later code would use bad data."}, topic="Status codes and errors"),
        choice("Where should an API key be kept?", ["In an environment variable", "In the code", "In the README", "In the URL"], 0,
               "Out of the code and out of Git.", whys={1: "It would be committed.", 2: "Everyone could read it.", 3: "URLs end up in logs."}, topic="Building requests"),
        choice("Why pass `send` into an API client?", ["Tests can use a fake instead of the network", "It makes requests faster", "It hides the API key", "HTTP requires it"], 0,
               "The client works with any function of the same shape.", whys={1: "The speed is the same.", 2: "That's a separate matter.", 3: "It's a design choice."}, topic="Testable API clients"),
        error('''
            import json
            reply = '{"error": "not found"}'
            data = json.loads(reply)
            print(data["items"])
        ''', 3, "An error reply has no items: check the status first.", raises="KeyError", topic="Reading JSON responses"),
        blanks("Complete the body of a POST request so the program prints `b'{\"id\": 1}'`.", '''
            import json
            body = json.___({"id": 1}).___()
            print(body)
        ''', ["dumps", "encode", "loads", "decode"], ["dumps", "encode"], "Python data to JSON text, then to bytes.", expect="b'{\"id\": 1}'", topic="Building requests"),
        match([["201", "Created"], ["401", "Not signed in"], ["429", "Too many requests"], ["500", "The server failed"]],
              prompt="Match each status code to its meaning.", topic="Status codes and errors"),
        arrange("Arrange the lines so the client is tested with a fake and prints `21`.", ["def temperature(send):", "    status, data = send(\"/weather\")", "    return data[\"temp\"]", "def fake_send(path):", "    return 200, {\"temp\": 21}", "print(temperature(fake_send))"],
                "The code, the fake, then the call.", expect="21", topic="Testable API clients"),
        write("The reply below is JSON. Print the title of every task that isn't done:\n\n```\nMilk\nCall Bo\n```", "Milk\nCall Bo", '''
            import json

            reply = '[{"title": "Milk", "done": false}, {"title": "Post", "done": true}, {"title": "Call Bo", "done": false}]'
            for item in json.loads(reply):
                if not item["done"]:
                    print(item["title"])
        ''', "json.loads gives a list of dictionaries.", starter='import json\n\nreply = \'[{"title": "Milk", "done": false}, {"title": "Post", "done": true}, {"title": "Call Bo", "done": false}]\'\n', topic="Reading JSON responses"),
    ],
    tasks=[
        task("easy", "Build a search URL", "Write `search_url(base, **params)` that adds the parameters with `urlencode`, leaving out any that are None (and the `?` when there are none):\n\n```\nhttps://api.example.com/books?q=war+%26+peace&page=2\nhttps://api.example.com/books\n```",
             requirements=["Use urlencode."], constraints=MOD, starter='from urllib.parse import urlencode\n\nBASE = "https://api.example.com/books"\n',
             solution=S('''
                 from urllib.parse import urlencode

                 BASE = "https://api.example.com/books"


                 def search_url(base, **params):
                     used = {name: value for name, value in params.items() if value is not None}
                     return f"{base}?{urlencode(used)}" if used else base


                 print(search_url(BASE, q="war & peace", page=2, author=None))
                 print(search_url(BASE))
             '''), out="https://api.example.com/books?q=war+%26+peace&page=2\nhttps://api.example.com/books",
             tests=[T("zero is kept", "search_url('u', page=0, q='é')", "u?page=0&q=%C3%A9", hidden=True)],
             hints=["Filter with `is not None`, so 0 stays.", "urlencode takes a dictionary."]),
        task("easy", "What does the status mean?", "Write `explain(status)`: 200–299 `success`, 429 `slow down`, 400–499 `fix the request`, 500–599 `server problem`, anything else `unexpected`:\n\n```\n201 success\n404 fix the request\n429 slow down\n503 server problem\n```",
             requirements=["Check 429 before the other 4xx codes."], constraints=MOD, starter="",
             solution=S('''
                 def explain(status):
                     if status == 429:
                         return "slow down"
                     if 200 <= status < 300:
                         return "success"
                     if 400 <= status < 500:
                         return "fix the request"
                     if 500 <= status < 600:
                         return "server problem"
                     return "unexpected"


                 for status in [201, 404, 429, 503]:
                     print(status, explain(status))
             '''), out="201 success\n404 fix the request\n429 slow down\n503 server problem",
             tests=[T("edges", "[explain(s) for s in (200, 299, 302, 499, 599, 600)]", ["success", "success", "unexpected", "fix the request", "server problem", "unexpected"], hidden=True)],
             hints=["200 <= status < 300 covers every success.", "The special case comes first."]),
        task("easy", "Read a weather reply", "Write `summary(text)` that turns a JSON reply into one line. `wind` may be missing: then leave that part out:\n\n```\nOslo: 4.5°C, wind 12 km/h\nCairo: 31°C\n```",
             requirements=["Use json.loads."], constraints=MOD, starter='import json\n\nREPLIES = [\'{"city": "Oslo", "current": {"temp": 4.5, "wind": 12}}\', \'{"city": "Cairo", "current": {"temp": 31}}\']\n',
             solution=S('''
                 import json

                 REPLIES = ['{"city": "Oslo", "current": {"temp": 4.5, "wind": 12}}', '{"city": "Cairo", "current": {"temp": 31}}']


                 def summary(text):
                     data = json.loads(text)
                     current = data["current"]
                     line = f"{data['city']}: {current['temp']}°C"
                     if current.get("wind") is not None:
                         line += f", wind {current['wind']} km/h"
                     return line


                 for reply in REPLIES:
                     print(summary(reply))
             '''), out="Oslo: 4.5°C, wind 12 km/h\nCairo: 31°C",
             tests=[T("calm and null", "[summary('{\"city\": \"A\", \"current\": {\"temp\": 1, \"wind\": 0}}'), summary('{\"city\": \"B\", \"current\": {\"temp\": 2, \"wind\": null}}')]", ["A: 1°C, wind 0 km/h", "B: 2°C"], hidden=True)],
             hints=["The temperature is inside data['current'].", "A wind of 0 should still be shown."]),
        task("easy", "Prepare a POST", "Write `create_request(url, data)` returning a `urllib.request.Request` with method POST, the JSON body as bytes and the header `Content-Type: application/json`. It isn't sent:\n\n```\nPOST https://api.example.com/tasks\n{'title': 'Buy milk'}\napplication/json\n```",
             requirements=["Don't call urlopen."], constraints=MOD + NET, starter="import json\nfrom urllib.request import Request\n",
             solution=S('''
                 import json
                 from urllib.request import Request


                 def create_request(url, data):
                     return Request(url, data=json.dumps(data).encode("utf-8"),
                                    headers={"Content-Type": "application/json"}, method="POST")


                 request = create_request("https://api.example.com/tasks", {"title": "Buy milk"})
                 print(request.get_method(), request.full_url)
                 print(json.loads(request.data))
                 print(request.get_header("Content-type"))
             '''), out="POST https://api.example.com/tasks\n{'title': 'Buy milk'}\napplication/json",
             tests=[T("bytes", "(lambda r: [isinstance(r.data, bytes), json.loads(r.data)])(create_request('http://x', {'a': [1, None]}))", [True, {"a": [1, None]}], hidden=True)],
             hints=["json.dumps(data).encode() makes the bytes.", "Request(url, data=..., headers=..., method='POST')"]),
        task("easy", "Hide the key", "Logs must never show API keys. Write `safe_headers(headers)` returning a copy where the value of `Authorization` or `X-Api-Key` (any capitals) is `***`:\n\n```\n{'Authorization': '***', 'Accept': 'application/json'}\nTrue\n```",
             requirements=["Don't change the original."], constraints=MOD, starter='HEADERS = {"Authorization": "Bearer test-token", "Accept": "application/json"}\n',
             solution=S('''
                 HEADERS = {"Authorization": "Bearer test-token", "Accept": "application/json"}
                 SECRET = {"authorization", "x-api-key"}


                 def safe_headers(headers):
                     return {name: "***" if name.lower() in SECRET else value for name, value in headers.items()}


                 print(safe_headers(HEADERS))
                 print(HEADERS["Authorization"].startswith("Bearer"))
             '''), out="{'Authorization': '***', 'Accept': 'application/json'}\nTrue",
             tests=[T("capitals", "safe_headers({'X-API-KEY': 'abc', 'x': 'y'})", {"X-API-KEY": "***", "x": "y"}, hidden=True)],
             hints=["Compare name.lower() with a set of secret names.", "A dict comprehension makes a new dict."]),
        task("intermediate", "From JSON to objects", "Write a dataclass `Task(id, title, done)` and `task_from_json(data)`: the API calls the fields `id`, `name` and `completed` (missing means False). Raise `ValueError` with `bad task: missing FIELD` when id or name is missing:\n\n```\nTask(id=1, title='Milk', done=True)\nTask(id=2, title='Post', done=False)\nbad task: missing name\n```",
             requirements=["Check id before name."], constraints=MOD, starter="from dataclasses import dataclass\n",
             solution=S('''
                 from dataclasses import dataclass


                 @dataclass
                 class Task:
                     id: int
                     title: str
                     done: bool = False


                 def task_from_json(data):
                     for field in ("id", "name"):
                         if field not in data:
                             raise ValueError(f"bad task: missing {field}")
                     return Task(data["id"], data["name"], data.get("completed", False))


                 print(task_from_json({"id": 1, "name": "Milk", "completed": True}))
                 print(task_from_json({"id": 2, "name": "Post"}))
                 try:
                     task_from_json({"id": 3})
                 except ValueError as error:
                     print(error)
             '''), out="Task(id=1, title='Milk', done=True)\nTask(id=2, title='Post', done=False)\nbad task: missing name",
             tests=[T("extra fields", "repr(task_from_json({'id': 5, 'name': 'x', 'colour': 'red'}))", "Task(id=5, title='x', done=False)", hidden=True), T("missing id", "_message(task_from_json, {})", "bad task: missing id", hidden=True)],
             hints=["Loop over the required fields first.", "Your names (title, done) can differ from the API's."]),
        task("intermediate", "Read every page", "`send(path)` returns `(status, data)` where data has `items` and `next` (the next path, or None). Write `fetch_all(send, path)` that collects all the items, raising `RuntimeError` with `API error STATUS` if a page fails:\n\n```\n['a', 'b', 'c']\n['/items', '/items?page=2']\n```",
             requirements=["Follow `next` until it's None."], constraints=MOD + NET,
             starter='PAGES = {"/items": {"items": ["a", "b"], "next": "/items?page=2"}, "/items?page=2": {"items": ["c"], "next": None}}\nasked = []\n\n\ndef fake_send(path):\n    asked.append(path)\n    return (200, PAGES[path]) if path in PAGES else (404, {})\n',
             solution=S('''
                 PAGES = {"/items": {"items": ["a", "b"], "next": "/items?page=2"}, "/items?page=2": {"items": ["c"], "next": None}}
                 asked = []


                 def fake_send(path):
                     asked.append(path)
                     return (200, PAGES[path]) if path in PAGES else (404, {})


                 def fetch_all(send, path):
                     items = []
                     while path:
                         status, data = send(path)
                         if status != 200:
                             raise RuntimeError(f"API error {status}")
                         items += data["items"]
                         path = data["next"]
                     return items


                 print(fetch_all(fake_send, "/items"))
                 print(asked)
             '''), out="['a', 'b', 'c']\n['/items', '/items?page=2']",
             tests=[T("error", "_message(fetch_all, fake_send, '/nope')", "API error 404", hidden=True), T("three pages", "fetch_all(lambda p: (200, {'items': [p], 'next': p - 1 if p > 1 else None}), 3)", [3, 2, 1], hidden=True)],
             hints=["while path: ends when next is None.", "Check the status before reading items."]),
        task("intermediate", "Retry sensibly", "Write `get_with_retry(send, path, attempts=3, sleep=time.sleep)`. Return the data for 200; for 429 or 5xx, sleep 1, 2, 4... seconds and try again (no sleep after the last attempt); for anything else raise `RuntimeError('request failed: STATUS')` at once. When attempts run out raise `RuntimeError('gave up: STATUS')`:\n\n```\n{'ok': True} [1, 2]\ngave up: 503 [1, 2]\nrequest failed: 404 []\n```",
             requirements=["Call the sleep function you're given."], constraints=MOD + NET,
             starter="import time\n\n\ndef replies(*items):\n    \"\"\"Make a fake send that gives these (status, data) replies in order.\"\"\"\n    queue = list(items)\n    return lambda path: queue.pop(0)\n",
             solution=S('''
                 import time


                 def replies(*items):
                     """Make a fake send that gives these (status, data) replies in order."""
                     queue = list(items)
                     return lambda path: queue.pop(0)


                 def get_with_retry(send, path, attempts=3, sleep=time.sleep):
                     wait = 1
                     for attempt in range(1, attempts + 1):
                         status, data = send(path)
                         if status == 200:
                             return data
                         if status != 429 and not 500 <= status < 600:
                             raise RuntimeError(f"request failed: {status}")
                         if attempt < attempts:
                             sleep(wait)
                             wait *= 2
                     raise RuntimeError(f"gave up: {status}")


                 for send in [replies((500, None), (429, None), (200, {"ok": True})),
                              replies((503, None), (503, None), (503, None)),
                              replies((404, None))]:
                     waits = []
                     try:
                         print(get_with_retry(send, "/x", sleep=waits.append), waits)
                     except RuntimeError as error:
                         print(error, waits)
             '''), out="{'ok': True} [1, 2]\ngave up: 503 [1, 2]\nrequest failed: 404 []",
             tests=[T("five attempts", "(lambda w: [_message(get_with_retry, replies(*[(500, None)] * 5), '/', 5, w.append), w])([])", ["gave up: 500", [1, 2, 4, 8]], hidden=True), T("first time", "(lambda w: [get_with_retry(replies((200, 1)), '/', 3, w.append), w])([])", [1, []], hidden=True)],
             hints=["waits.append works as a fake sleep: it only records.", "Only 429 and 500–599 are worth retrying."]),
        task("intermediate", "Remember the answers", "APIs limit how often you may ask. Write a class `CachedClient(send)` with `get(path)` that returns the data and asks the API only once per path. Failed replies raise `RuntimeError('API error STATUS')` and aren't remembered:\n\n```\n1.17\n1.17\n1 request\n```",
             requirements=["Keep the answers in a dictionary."], constraints=MOD + NET,
             starter='asked = []\n\n\ndef fake_send(path):\n    asked.append(path)\n    return (200, 1.17) if path == "/rate" else (500, None)\n',
             solution=S('''
                 asked = []


                 def fake_send(path):
                     asked.append(path)
                     return (200, 1.17) if path == "/rate" else (500, None)


                 class CachedClient:
                     def __init__(self, send):
                         self.send = send
                         self.cache = {}

                     def get(self, path):
                         if path not in self.cache:
                             status, data = self.send(path)
                             if status != 200:
                                 raise RuntimeError(f"API error {status}")
                             self.cache[path] = data
                         return self.cache[path]


                 client = CachedClient(fake_send)
                 print(client.get("/rate"))
                 print(client.get("/rate"))
                 print(len(asked), "request")
             '''), out="1.17\n1.17\n1 request",
             tests=[T("errors aren't kept", "(lambda c, n: [_message(c.get, '/bad'), _message(c.get, '/bad'), len(asked) - n])(CachedClient(fake_send), len(asked))", ["API error 500", "API error 500", 2], hidden=True),
                    T("None is an answer", "(lambda calls: (lambda c: [c.get('/n'), c.get('/n'), len(calls)])(CachedClient(lambda p: (calls.append(p), (200, None))[1])))([])", [None, None, 1], hidden=True)],
             hints=["Check `path not in self.cache`, because an answer can be None.", "Store the data only after checking the status."]),
        task("intermediate", "Which request goes where?", "Write `route(method, path)` for a tasks API, returning `(action, id)`: `GET /tasks` list, `POST /tasks` create, `GET /tasks/7` read, `PATCH /tasks/7` update, `DELETE /tasks/7` delete. An unknown path gives `('not found', None)`; a known path with the wrong method gives `('method not allowed', None)`:\n\n```\n('list', None)\n('read', 7)\n('method not allowed', None)\n('not found', None)\n```",
             requirements=["The id must be digits and is returned as an int."], constraints=MOD, starter="",
             solution=S('''
                 COLLECTION = {"GET": "list", "POST": "create"}
                 ITEM = {"GET": "read", "PATCH": "update", "DELETE": "delete"}


                 def route(method, path):
                     parts = path.strip("/").split("/")
                     if parts == ["tasks"]:
                         actions, task_id = COLLECTION, None
                     elif len(parts) == 2 and parts[0] == "tasks" and parts[1].isdigit():
                         actions, task_id = ITEM, int(parts[1])
                     else:
                         return "not found", None
                     if method not in actions:
                         return "method not allowed", None
                     return actions[method], task_id


                 print(route("GET", "/tasks"))
                 print(route("GET", "/tasks/7"))
                 print(route("DELETE", "/tasks"))
                 print(route("GET", "/users"))
             '''), out="('list', None)\n('read', 7)\n('method not allowed', None)\n('not found', None)",
             tests=[T("more", "[route('PATCH', '/tasks/12'), route('POST', '/tasks'), route('POST', '/tasks/1'), route('GET', '/tasks/x'), route('GET', '/tasks/1/2'), route('DELETE', '/tasks/3')]",
                      [["update", 12], ["create", None], ["method not allowed", None], ["not found", None], ["not found", None], ["delete", 3]], hidden=True)],
             hints=["Decide on the path first, then look up the method.", "One dictionary per kind of path."]),
        task("advanced", "A complete client", "Write `TaskClient(send, token)` where `send(method, path, headers, body)` returns `(status, body_text)`. `create(title)` POSTs JSON `{\"title\": ...}` to `/tasks` and returns the new id; `finish(task_id)` PATCHes `/tasks/ID` with `{\"done\": true}`; `delete(task_id)` returns True for 204 and False for 404. Every request has the header `Authorization: Bearer TOKEN`; other failures raise `ApiError` with `METHOD PATH failed: STATUS`:\n\n```\n7\nTrue\nFalse\nPOST /tasks failed: 422\n```",
             requirements=["Send bodies as JSON text (None when there's no body).", "ApiError inherits from Exception."], constraints=MOD + NET,
             starter='import json\n\nsent = []\n\n\ndef fake_send(method, path, headers, body):\n    sent.append((method, path, headers.get("Authorization"), body))\n    if method == "POST":\n        if json.loads(body)["title"]:\n            return 201, \'{"id": 7}\'\n        return 422, "{}"\n    if path == "/tasks/7":\n        return (204, "") if method == "DELETE" else (200, "{}")\n    return 404, "{}"\n',
             solution=S('''
                 import json

                 sent = []


                 def fake_send(method, path, headers, body):
                     sent.append((method, path, headers.get("Authorization"), body))
                     if method == "POST":
                         if json.loads(body)["title"]:
                             return 201, '{"id": 7}'
                         return 422, "{}"
                     if path == "/tasks/7":
                         return (204, "") if method == "DELETE" else (200, "{}")
                     return 404, "{}"


                 class ApiError(Exception):
                     """The API refused a request."""


                 class TaskClient:
                     def __init__(self, send, token):
                         self.send = send
                         self.headers = {"Authorization": f"Bearer {token}"}

                     def request(self, method, path, data=None, allowed=(200, 201, 204)):
                         body = None if data is None else json.dumps(data)
                         status, text = self.send(method, path, self.headers, body)
                         if status not in allowed:
                             raise ApiError(f"{method} {path} failed: {status}")
                         return status, json.loads(text) if text else None

                     def create(self, title):
                         return self.request("POST", "/tasks", {"title": title})[1]["id"]

                     def finish(self, task_id):
                         self.request("PATCH", f"/tasks/{task_id}", {"done": True})

                     def delete(self, task_id):
                         return self.request("DELETE", f"/tasks/{task_id}", allowed=(204, 404))[0] == 204


                 client = TaskClient(fake_send, "test-token")
                 print(client.create("Buy milk"))
                 client.finish(7)
                 print(client.delete(7))
                 print(client.delete(8))
                 try:
                     client.create("")
                 except ApiError as error:
                     print(error)
             '''), out="7\nTrue\nFalse\nPOST /tasks failed: 422",
             tests=[T("what was sent", "(sent.clear(), TaskClient(fake_send, 't').finish(7), sent[0][:3], json.loads(sent[0][3]))[2:]", [["PATCH", "/tasks/7", "Bearer t"], {"done": True}], hidden=True),
                    T("finish fails", "_message(TaskClient(fake_send, 't').finish, 9)", "PATCH /tasks/9 failed: 404", hidden=True), T("no body", "(sent.clear(), TaskClient(fake_send, 't').delete(7), sent[0][3])[2]", None, hidden=True), T("error type", "issubclass(ApiError, Exception)", True, hidden=True)],
             hints=["One request method can add the headers and check the status for all the others.", "A 204 reply has no text, so don't parse it."]),
        task("advanced", "Stay under the limit", "Write `RateLimiter(limit, seconds, clock, sleep)` whose `wait()` allows at most `limit` calls in any `seconds`-long window. When the limit is reached it sleeps until the oldest call has left the window. A fake clock makes this testable:\n\n```\n[0, 0, 10, 10, 20]\n```",
             requirements=["Use a deque of call times.", "Never call the real time functions."], constraints=MOD,
             starter='from collections import deque\n\n\nclass FakeTime:\n    def __init__(self):\n        self.now = 0\n\n    def clock(self):\n        return self.now\n\n    def sleep(self, seconds):\n        self.now += seconds\n',
             solution=S('''
                 from collections import deque


                 class FakeTime:
                     def __init__(self):
                         self.now = 0

                     def clock(self):
                         return self.now

                     def sleep(self, seconds):
                         self.now += seconds


                 class RateLimiter:
                     def __init__(self, limit, seconds, clock, sleep):
                         self.limit = limit
                         self.seconds = seconds
                         self.clock = clock
                         self.sleep = sleep
                         self.calls = deque()

                     def forget_old(self):
                         while self.calls and self.calls[0] <= self.clock() - self.seconds:
                             self.calls.popleft()

                     def wait(self):
                         self.forget_old()
                         if len(self.calls) >= self.limit:
                             self.sleep(self.calls[0] + self.seconds - self.clock())
                             self.forget_old()
                         self.calls.append(self.clock())


                 fake = FakeTime()
                 limiter = RateLimiter(2, 10, fake.clock, fake.sleep)
                 times = []
                 for _ in range(5):
                     limiter.wait()
                     times.append(fake.now)
                 print(times)
             '''), out="[0, 0, 10, 10, 20]",
             tests=[T("spread out", "(lambda f: (lambda r: [(r.wait(), f.now, f.sleep(4))[1] for _ in range(5)])(RateLimiter(2, 10, f.clock, f.sleep)))(FakeTime())", [0, 4, 10, 14, 20], hidden=True), T("slow calls never wait", "(lambda f: (lambda r: [(r.wait(), f.now, f.sleep(20))[1] for _ in range(3)])(RateLimiter(1, 10, f.clock, f.sleep)))(FakeTime())", [0, 20, 40], hidden=True)],
             hints=["Remove calls older than the window from the left.", "Sleep for oldest + seconds - now."]),
        task("advanced", "Combine two APIs", "`users(path)` and `orders(path)` are two fake APIs returning `(status, data)`. Write `report(users, orders, ids)` returning a line per user: total of their orders, or a message when one API fails. A missing user must not stop the report:\n\n```\nAna: 2 orders, £35.50\nuser 2: not found\nCy: orders unavailable\n```",
             requirements=["GET `/users/ID` gives `{\"name\": ...}`; `/orders?user=ID` gives a list of `{\"total\": ...}`.", "Not found means 404 from users; any non-200 from orders means unavailable. Other user failures: `user ID: unavailable`."], constraints=MOD + NET,
             starter='USERS = {"/users/1": {"name": "Ana"}, "/users/3": {"name": "Cy"}}\nORDERS = {"/orders?user=1": [{"total": 20}, {"total": 15.5}]}\n\n\ndef users(path):\n    return (200, USERS[path]) if path in USERS else (404, None)\n\n\ndef orders(path):\n    return (200, ORDERS[path]) if path in ORDERS else (503, None)\n',
             solution=S('''
                 USERS = {"/users/1": {"name": "Ana"}, "/users/3": {"name": "Cy"}}
                 ORDERS = {"/orders?user=1": [{"total": 20}, {"total": 15.5}]}


                 def users(path):
                     return (200, USERS[path]) if path in USERS else (404, None)


                 def orders(path):
                     return (200, ORDERS[path]) if path in ORDERS else (503, None)


                 def user_line(users, orders, user_id):
                     status, user = users(f"/users/{user_id}")
                     if status == 404:
                         return f"user {user_id}: not found"
                     if status != 200:
                         return f"user {user_id}: unavailable"
                     status, items = orders(f"/orders?user={user_id}")
                     if status != 200:
                         return f"{user['name']}: orders unavailable"
                     total = sum(item["total"] for item in items)
                     return f"{user['name']}: {len(items)} orders, £{total:.2f}"


                 def report(users, orders, ids):
                     return [user_line(users, orders, user_id) for user_id in ids]


                 print("\\n".join(report(users, orders, [1, 2, 3])))
             '''), out="Ana: 2 orders, £35.50\nuser 2: not found\nCy: orders unavailable",
             tests=[T("other failures", "report(lambda p: (500, None), orders, [4])", ["user 4: unavailable"], hidden=True), T("no orders", "report(users, lambda p: (200, []), [3])", ["Cy: 0 orders, £0.00"], hidden=True)],
             hints=["Write a function for one user, then loop.", "Check each status before using that API's data."]),
        task("debugging", "Fix: using an error reply", "This crashes with a KeyError when the API answers 404, because it never checks the status. Return `unknown` for anything but 200:\n\n```\nParis\nunknown\n```",
             requirements=["Don't use try/except."], constraints=MOD + NET,
             starter='REPLIES = {"/capital/fr": (200, {"name": "Paris"}), "/capital/xx": (404, {"error": "no such country"})}\n\n\ndef capital(code):\n    status, data = REPLIES[f"/capital/{code}"]\n    return data["name"]\n\n\nprint(capital("fr"))\nprint(capital("xx"))\n',
             solution='REPLIES = {"/capital/fr": (200, {"name": "Paris"}), "/capital/xx": (404, {"error": "no such country"})}\n\n\ndef capital(code):\n    status, data = REPLIES[f"/capital/{code}"]\n    if status != 200:\n        return "unknown"\n    return data["name"]\n\n\nprint(capital("fr"))\nprint(capital("xx"))',
             out="Paris\nunknown", tests=[T("a server error", "(REPLIES.update({'/capital/zz': (500, {'name': 'oops'})}), capital('zz'))[1]", "unknown", hidden=True)],
             hints=["An error reply has a different shape.", "Look at status before data."]),
        task("debugging", "Fix: a broken search", "Searching for `R&D jobs` finds nothing, because the URL is built by joining text. Fix `search_url` with `urlencode`:\n\n```\n/search?q=R%26D+jobs&page=1\n{'q': ['R&D jobs'], 'page': ['1']}\n```",
             requirements=["Use urlencode."], constraints=MOD,
             starter='from urllib.parse import parse_qs, urlencode, urlsplit\n\n\ndef search_url(text, page):\n    return "/search?q=" + text + "&page=" + str(page)\n\n\nurl = search_url("R&D jobs", 1)\nprint(url)\nprint(parse_qs(urlsplit(url).query))\n',
             solution='from urllib.parse import parse_qs, urlencode, urlsplit\n\n\ndef search_url(text, page):\n    return "/search?" + urlencode({"q": text, "page": page})\n\n\nurl = search_url("R&D jobs", 1)\nprint(url)\nprint(parse_qs(urlsplit(url).query))',
             out="/search?q=R%26D+jobs&page=1\n{'q': ['R&D jobs'], 'page': ['1']}", tests=[T("other characters", "parse_qs(urlsplit(search_url('50% = half?', 2)).query)", {"q": ["50% = half?"], "page": ["2"]}, hidden=True)],
             hints=["& separates parameters, so it must be escaped inside a value.", "urlencode takes a dict of all the parameters."]),
        task("real-world", "A currency converter", "Rates come from an API; here `fetch(code)` is a fake for it. Read `AMOUNT FROM TO` until `quit` and convert through the euro rates, asking for each currency **only once**:\n\n```\n> 100 USD EUR\n100.00 USD = 92.59 EUR\n> 50 eur jpy\n50.00 EUR = 8000.00 JPY\n> 10 USD XXX\nunknown currency: XXX\n> ten USD EUR\nuse: AMOUNT FROM TO\n> quit\nAPI requests: 4\n```",
             requirements=["amount / rate(FROM) * rate(TO); currencies ignore capitals.", "Failed lookups count as requests and aren't remembered."], constraints=MOD + NET + INP, stdin="100 USD EUR\n50 eur jpy\n10 USD XXX\nten USD EUR\nquit\n",
             starter='RATES = {"EUR": 1.0, "USD": 1.08, "JPY": 160.0}\nrequests_made = 0\n\n\ndef fetch(code):\n    """Pretend to ask the API for one rate: returns (status, data)."""\n    global requests_made\n    requests_made += 1\n    if code in RATES:\n        return 200, {"code": code, "rate": RATES[code]}\n    return 404, {"error": "unknown"}\n',
             solution=S('''
                 RATES = {"EUR": 1.0, "USD": 1.08, "JPY": 160.0}
                 requests_made = 0


                 def fetch(code):
                     """Pretend to ask the API for one rate: returns (status, data)."""
                     global requests_made
                     requests_made += 1
                     if code in RATES:
                         return 200, {"code": code, "rate": RATES[code]}
                     return 404, {"error": "unknown"}


                 cache = {}


                 def rate(code):
                     if code not in cache:
                         status, data = fetch(code)
                         if status != 200:
                             raise LookupError(f"unknown currency: {code}")
                         cache[code] = data["rate"]
                     return cache[code]


                 def convert(text):
                     try:
                         amount, source, target = text.upper().split()
                         amount = float(amount)
                     except ValueError:
                         return "use: AMOUNT FROM TO"
                     try:
                         result = amount / rate(source) * rate(target)
                     except LookupError as error:
                         return str(error)
                     return f"{amount:.2f} {source} = {result:.2f} {target}"


                 while True:
                     line = input("> ").strip()
                     if line == "quit":
                         break
                     print(convert(line))
                 print("API requests:", requests_made)
             '''), out="> 100 USD EUR\n100.00 USD = 92.59 EUR\n> 50 eur jpy\n50.00 EUR = 8000.00 JPY\n> 10 USD XXX\nunknown currency: XXX\n> ten USD EUR\nuse: AMOUNT FROM TO\n> quit\nAPI requests: 4", sample_lines=2,
             tests=[T("cached", "run_program('1 USD USD\\n2 USD USD\\nquit\\n').split(chr(10))[-1]", "API requests: 1", hidden=True), T("bad input", "run_program('5 USD\\nquit\\n').split(chr(10))[1]", "use: AMOUNT FROM TO", hidden=True)],
             hints=["Keep the rates you've fetched in a dictionary.", "Validate the line before asking the API."]),
    ],
    challenge=challenge("Intermediate", "Is the API still the same?",
        "APIs change without warning. Write `check_shape(data, shape)` that compares a reply with the expected types, returning sorted problems: `missing: FIELD` or `FIELD: expected TYPE, got TYPE`:\n\n```\n['missing: email', 'price: expected float, got str']\n[]\n```",
        requirements=["Extra fields are fine.", "An int is acceptable where a float is expected."], constraints=MOD,
        starter='SHAPE = {"id": int, "price": float, "email": str}\n',
        solution=S('''
            SHAPE = {"id": int, "price": float, "email": str}


            def check_shape(data, shape):
                problems = []
                for field, expected in shape.items():
                    if field not in data:
                        problems.append(f"missing: {field}")
                        continue
                    actual = type(data[field])
                    if actual is not expected and not (expected is float and actual is int):
                        problems.append(f"{field}: expected {expected.__name__}, got {actual.__name__}")
                return sorted(problems)


            print(check_shape({"id": 1, "price": "9.99"}, SHAPE))
            print(check_shape({"id": 1, "price": 10, "email": "a@example.com", "new": True}, SHAPE))
        '''), out="['missing: email', 'price: expected float, got str']\n[]",
        tests=[T("null and bool", "check_shape({'id': True, 'price': None, 'email': ''}, SHAPE)", ["id: expected int, got bool", "price: expected float, got NoneType"], hidden=True)],
        hints=["type(value).__name__ is the type's name.", "Compare with `is`, because isinstance(True, int) is True."]),
)

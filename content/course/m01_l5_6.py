"""Module 01, lessons 5-6: Python installation and Python IDEs."""
from lib import *

SETUP_RULES = ["Use `print()`, text, numbers, and the `sys` and `platform` modules.",
               "Our code runner uses Python 3.12 on Linux; tests compare with the real values there."]
EDITOR_RULES = ["Use `print()`, text, numbers, comments (`#`) and the `keyword` module.",
                "Spelling, spaces and capital letters in the output must match exactly."]

L5 = lesson(
    title="Python installation",
    minutes=40,
    objectives=[
        "Install a current version of Python 3 on Windows, macOS or Linux.",
        "Check which Python version is installed, from the terminal and from code.",
        "Explain what PATH, pip and the Python launcher are.",
        "Use the `sys` and `platform` modules to inspect your Python.",
    ],
    intro=P("""
        So far you've run code in this academy's built-in editor, which runs Python for you. To build real projects on your own computer, you need Python installed there too.

        Installing Python takes about five minutes. This lesson walks you through it on each operating system, shows how to check it worked, and teaches you to ask Python about itself from inside a program.
    """),
    definition=P("""
        **Installing Python** means putting the Python interpreter, its standard library and its tools (such as **pip**, the package installer, and **IDLE**, a simple editor) onto your computer, so you can run `.py` files there.

        - **Terminal** (also called command line, shell or Command Prompt): a text window where you type commands to your computer.
        - **PATH**: the list of folders your computer searches when you type a command such as `python`.
        - **pip**: Python's tool for installing extra packages from PyPI.
    """),
    why=P("""
        - **Real projects need it.** Files, folders, packages and long-running programs all need a local Python.
        - **Version matters.** Code written for a newer Python may not run on an older one. You must know your version.
        - **Avoiding a classic problem.** Most beginner setup problems come from PATH: "python is not recognized as a command". Understanding PATH fixes them.
        - **Professional habit.** Developers check versions all the time, both in the terminal and in code.
    """),
    how=P("""
        **Windows**

        - Go to **python.org/downloads** and download the latest Python 3 installer.
        - Run it and **tick "Add python.exe to PATH"** at the bottom of the first screen. This is the most important step.
        - Click **Install Now**, then open a new Command Prompt and type `python --version`.
        - Windows also installs the **Python launcher** `py`: `py --version` works too.

        **macOS**

        - macOS may include an old system Python; don't use it for your projects.
        - Download the macOS installer from **python.org/downloads** and run it (or use Homebrew: `brew install python`).
        - Open Terminal and type `python3 --version`.

        **Linux**

        - Most Linux systems already include Python 3. Check with `python3 --version`.
        - If needed, install it with the package manager, for example `sudo apt install python3 python3-pip` on Ubuntu.

        **Checking it works**

        Type `python3` (or `python` on Windows) on its own to start the **interactive interpreter**. You'll see the version and a `>>>` prompt. Type `print("It works!")`, press Enter, then type `exit()` to leave.
    """),
    syntax=dict(
        code=D('''
            # In the terminal (not Python code):
            #   python --version      (Windows)
            #   python3 --version     (macOS and Linux)

            # In Python code:
            import sys
            print(sys.version_info.major)   # 3
            print(sys.version_info >= (3, 10))
            import platform
            print(platform.python_version())
        '''),
        notes=[
            "Terminal commands and Python code are different things: never type `python --version` inside a Python file.",
            "`sys.version_info` holds the version as numbers: `.major`, `.minor` and `.micro`.",
            "`sys.version_info >= (3, 10)` asks \"is this Python 3.10 or newer?\" and answers `True` or `False`.",
            "`platform.python_version()` gives the version as text, like `3.12.16`.",
        ],
    ),
    explanation=[
        dict(heading="Choosing a version", body=P("""
            Always install the **latest stable Python 3** release from python.org. Avoid versions marked "pre-release" or "beta". Python 2 is no longer supported. Each Python 3 version is supported for about five years, so a recent version keeps getting security fixes.
        """)),
        dict(heading="What PATH does", body=P("""
            When you type `python` in a terminal, your computer looks through the folders listed in PATH for a program with that name. If Python's folder isn't in PATH, you see an error such as *"python is not recognized as an internal or external command"*. The fix on Windows is to re-run the installer, choose **Modify**, and tick **Add Python to environment variables**.
        """)),
        dict(heading="python, python3 and py", body=P("""
            On macOS and Linux the command is usually `python3`, because `python` may point to nothing or to an old version. On Windows it's `python` or the launcher `py`. They all start the same interpreter. When this course says "run `python file.py`", use whichever works on your computer.
        """)),
        dict(heading="pip comes with Python", body=P("""
            Python includes **pip**, which installs packages from PyPI: `python3 -m pip install requests` (macOS/Linux) or `py -m pip install requests` (Windows). Writing `-m pip` makes sure pip installs into the same Python you run. You'll use pip a lot in Module 12.
        """)),
        dict(heading="Asking Python about itself", body=P("""
            The `sys` module describes the running interpreter. `sys.version_info.major` is `3`, `sys.version_info.minor` is, for example, `12`. `sys.platform` names the operating system (`win32`, `darwin` for macOS, or `linux`), and `sys.executable` is where the interpreter lives. Programs use these to check they're running on a suitable Python.
        """)),
    ],
    examples=[
        example("The full version text", '''
            import sys
            print(sys.version)
        ''', "3.12.16 (main, Nov 24 2026, 05:07:37) [GCC 14.2.0]", [
            "Loads the `sys` module, which describes the running Python.",
            "`sys.version` is a long text: the version number, build date and the compiler used to build Python.",
        ], note="Output from our code runner; your computer shows its own version.", varies=True),
        example("Just the version number", '''
            import platform
            print(platform.python_version())
        ''', "3.12.16", [
            "The `platform` module describes the computer and the Python running on it.",
            "`python_version()` gives major.minor.micro as text.",
        ], note="Output from our code runner.", varies=True),
        example("Version parts as numbers", '''
            import sys
            print("Major:", sys.version_info.major)
            print("Minor:", sys.version_info.minor)
            print("Micro:", sys.version_info.micro)
        ''', "Major: 3\nMinor: 12\nMicro: 16", [
            "Load `sys`.",
            "The major version: 3 for every modern Python.",
            "The minor version: a new one each October.",
            "The micro version: bug-fix releases within a minor version.",
        ], note="Output from our code runner.", varies=True),
        example("Is this Python new enough?", '''
            import sys
            print("Python 3.8 or newer:", sys.version_info >= (3, 8))
        ''', "Python 3.8 or newer: True", [
            "Load `sys`.",
            "`(3, 8)` means version 3.8. `>=` asks \"greater than or equal?\". Any Python from 3.8 on answers True.",
        ]),
        example("Terminal commands are just text in Python", '''
            print("To check your version, open a terminal and type:")
            print("python3 --version")
        ''', "To check your version, open a terminal and type:\npython3 --version", [
            "An instruction for the reader.",
            "Inside Python, `python3 --version` is only text to show; you type the real command in a terminal, not in a .py file.",
        ]),
    ],
    applications=[
        dict(title="Setting up a new laptop", body="Developers install Python, check the version and set up an editor on their first day at a new job."),
        dict(title="Servers", body="Web servers and AI training machines run Linux with a specific Python version chosen to match the project."),
        dict(title="Version checks in programs", body="Programs and installers check `sys.version_info` and stop with a clear message if the Python is too old."),
        dict(title="Support tickets", body="When reporting a bug, people include their Python version and operating system, found exactly as in this lesson."),
    ],
    comparison=dict(
        title="Installing on each operating system",
        intro="The steps differ slightly per system.",
        columns=["", "Windows", "macOS", "Linux"],
        rows=[
            ["Where to get it", "python.org installer (or Microsoft Store)", "python.org installer or Homebrew", "Usually pre-installed; package manager"],
            ["Command", "`python` or `py`", "`python3`", "`python3`"],
            ["Key step", "Tick \"Add python.exe to PATH\"", "Use the new Python, not the old system one", "Install `python3-pip` if pip is missing"],
            ["`sys.platform`", "`win32`", "`darwin`", "`linux`"],
        ],
    ),
    mistakes=[
        mistake("Forgetting \"Add python.exe to PATH\" on Windows", "", "", "Then the terminal can't find Python. Re-run the installer, choose Modify, and add Python to the environment variables."),
        mistake("Typing terminal commands inside Python", '''
            python --version
        ''', '''
            import platform
            print(platform.python_version())
        ''', "`python --version` is for the terminal. Inside a .py file Python reads it as maths and stops with `NameError: name 'python' is not defined`. Use `sys` or `platform` instead."),
        mistake("Installing a package into the wrong Python", "", "", "If `pip install` works but `import` fails, pip may belong to another Python. Use `python3 -m pip install name` so pip matches the Python you run."),
        mistake("Using Python 2", "", "", "Some old computers still have Python 2 as `python`. Check with `python --version`, and use `python3` instead."),
    ],
    best=[
        "Install the latest stable Python 3 from python.org.",
        "On Windows, always tick \"Add python.exe to PATH\".",
        "Check your version with `python3 --version` (or `py --version`) right after installing.",
        "Install packages with `python3 -m pip install …` so they go into the right Python.",
        "Write down the Python version a project needs (Module 16 shows the standard way).",
    ],
    summary=[
        "Download Python 3 from python.org; on Windows tick \"Add python.exe to PATH\".",
        "Check the version in a terminal with `python --version`, `python3 --version` or `py --version`.",
        "PATH is the list of folders the terminal searches for commands.",
        "pip, Python's package installer, comes with Python; run it as `python3 -m pip`.",
        "In code, `sys.version_info`, `sys.platform` and `platform.python_version()` describe the running Python.",
    ],
    quiz=[
        choice("Where should you download Python from?", ["python.org", "Any website that offers it", "An email attachment", "Python 2 is fine from anywhere"], 0,
               "python.org is the official home of Python.",
               whys={1: "Unofficial downloads can contain malware.", 2: "Never install software from email attachments.", 3: "Python 2 is unsupported; install Python 3 from python.org."}, topic="Downloading"),
        choice("On Windows, which installer option prevents \"python is not recognized\" errors?", ["Add python.exe to PATH", "Install for all users", "Customize installation", "Disable path length limit"], 0,
               "PATH tells Windows where to find `python`.",
               whys={1: "That decides who can use Python, not whether the terminal finds it.", 2: "Customizing doesn't add Python to PATH unless you choose it.", 3: "That helps with long folder names, not with finding Python."}, topic="PATH"),
        choice("Which command checks your Python version on macOS or Linux?", ["python3 --version", "print(version)", "pip version python", "python3 -check"], 0,
               "`python3 --version` prints the installed version.",
               whys={1: "That's Python code, not a terminal command, and `version` isn't defined.", 2: "pip installs packages; this isn't a valid pip command.", 3: "There is no -check option."}, topic="Checking the version"),
        output('''
            import sys
            print(sys.version_info.major)
        ''', ["3", "3.12", "Python 3"], 0, "`.major` is just the first number of the version: 3.",
            whys={1: "That would need both major and minor.", 2: "`.major` is a number; no word Python."}, topic="sys module"),
        output('''
            import sys
            print(sys.version_info >= (3, 0))
        ''', ["True", "False", "3.0"], 0, "Every Python 3 version is at least (3, 0), so the answer is True.",
            whys={1: "Python 3.x is always 3.0 or newer.", 2: "A comparison answers True or False."}, topic="Version checks"),
        blanks("Complete the code to print the version as text, like 3.12.16.", '''
            import ___
            print(platform.___())
        ''', ["platform", "python_version", "sys", "version"], ["platform", "python_version"],
            "`platform.python_version()` returns the version as text.", topic="platform module"),
        error('''
            import sys
            python --version
            print(sys.version_info.major)
        ''', 1, "`python --version` is a terminal command. Inside a Python file, Python reads it as a sum (`python` minus minus `version`) and stops with `NameError: name 'python' is not defined`.", raises="NameError", topic="Terminal vs Python"),
        match([["pip", "Installs packages"], ["PATH", "Folders the terminal searches for commands"], ["IDLE", "A simple editor that comes with Python"], ["py", "The Python launcher on Windows"]],
              prompt="Match each name to what it does.", topic="Tools"),
        arrange("Build a program that prints the major version number.", ["import sys", "print(sys.version_info.major)"],
                "Import first, then use `sys`.", expect="3", distractors=["print(sys.major)"], topic="sys module"),
        write("Print `True` if the running Python is 3.6 or newer, using `sys.version_info`.", "True", '''
            import sys
            print(sys.version_info >= (3, 6))
        ''', "Compare `sys.version_info` with `(3, 6)` using `>=`.", topic="Version checks"),
    ],
    tasks=[
        task("easy", "Major version", "Print the major version number of the running Python using `sys.version_info.major`.",
             requirements=["Import `sys`.", "Print just the number."], constraints=SETUP_RULES, starter="",
             solution="import sys\nprint(sys.version_info.major)", out="3", out_src=["str(sys.version_info.major)"],
             tests=[T("imports sys", "_imports('sys')", True, hidden=True)], hints=["`import sys` first.", "print(sys.version_info.major)"]),
        task("easy", "Version as text", "Print the Python version with a label, using `platform.python_version()`:\n\n```\nPython version: 3.12.16\n```\n\n(Your numbers come from our code runner.)",
             requirements=["Use `platform.python_version()`."], constraints=SETUP_RULES, starter="",
             solution='import platform\nprint("Python version:", platform.python_version())', out="Python version: 3.12.16",
             out_src=["'Python version: ' + platform.python_version()"],
             tests=[T("asks platform", "_calls('python_version')", 1, hidden=True)], hints=["`import platform` first.", "Label, comma, then `platform.python_version()`."]),
        task("easy", "Install steps", "Print the three main installation steps:\n\n```\n1. Download Python from python.org\n2. Run the installer\n3. Check with python3 --version\n```",
             requirements=["Three lines exactly as shown."], constraints=SETUP_RULES, starter="",
             solution='print("1. Download Python from python.org")\nprint("2. Run the installer")\nprint("3. Check with python3 --version")',
             out="1. Download Python from python.org\n2. Run the installer\n3. Check with python3 --version", hints=["It's all text.", "One `print()` per line."]),
        task("easy", "Minor version", "Print the minor version with a label:\n\n```\nMinor version: 12\n```",
             requirements=["Use `sys.version_info.minor`."], constraints=SETUP_RULES, starter="",
             solution='import sys\nprint("Minor version:", sys.version_info.minor)', out="Minor version: 12",
             out_src=["'Minor version: ' + str(sys.version_info.minor)"], tests=[T("doesn't type the number", "_typed(12)", False, hidden=True)],
             hints=["`.minor` is the second number.", "Label, comma, `sys.version_info.minor`."]),
        task("easy", "Windows tip", "Print the most important tip for installing on Windows, exactly:\n\n```\nTick \"Add python.exe to PATH\"\n```",
             requirements=["The output contains double quotes."], constraints=SETUP_RULES, starter="",
             solution="print('Tick \"Add python.exe to PATH\"')", out='Tick "Add python.exe to PATH"',
             hints=["Wrap text containing double quotes in single quotes.", "print('Tick \"Add python.exe to PATH\"')"]),
        task("intermediate", "Version parts", "Print the three parts of the version:\n\n```\nMajor: 3\nMinor: 12\nMicro: 16\n```",
             requirements=["Use `.major`, `.minor` and `.micro`."], constraints=SETUP_RULES, starter="",
             solution='import sys\nprint("Major:", sys.version_info.major)\nprint("Minor:", sys.version_info.minor)\nprint("Micro:", sys.version_info.micro)',
             out="Major: 3\nMinor: 12\nMicro: 16",
             out_src=["'Major: ' + str(sys.version_info.major)", "'Minor: ' + str(sys.version_info.minor)", "'Micro: ' + str(sys.version_info.micro)"],
             hints=["Three lines with labels.", "`sys.version_info.micro` is the bug-fix number."]),
        task("intermediate", "New enough?", "This course needs Python 3.10 or newer. Print whether the running Python qualifies:\n\n```\nPython 3.10 or newer: True\n```",
             requirements=["Compare `sys.version_info` with `(3, 10)` using `>=`.", "Don't type True."], constraints=SETUP_RULES, starter="",
             solution='import sys\nprint("Python 3.10 or newer:", sys.version_info >= (3, 10))', out="Python 3.10 or newer: True",
             out_src=["'Python 3.10 or newer: ' + str(sys.version_info >= (3, 10))"],
             tests=[T("Python works it out", "_has('Compare')", True, hidden=True)], hints=["`(3, 10)` means version 3.10.", "sys.version_info >= (3, 10)"]),
        task("intermediate", "Which system?", "Print which operating system our code runner uses, with `sys.platform`:\n\n```\nRunning on: linux\n```",
             requirements=["Use `sys.platform`; don't type linux."], constraints=SETUP_RULES, starter="",
             solution='import sys\nprint("Running on:", sys.platform)', out="Running on: linux", out_src=["'Running on: ' + sys.platform"],
             tests=[T("doesn't type the answer", "_quoted('linux')", False, hidden=True)], hints=["`sys.platform` is text like 'linux', 'win32' or 'darwin'.", "Label, comma, sys.platform."]),
        task("intermediate", "Where is Python?", "Print where the Python interpreter is installed, using `sys.executable`.",
             requirements=["Print `sys.executable`."], constraints=SETUP_RULES, starter="",
             solution="import sys\nprint(sys.executable)", out="/usr/local/bin/python", out_src=["sys.executable"],
             hints=["`sys.executable` is a path to the python program.", "print(sys.executable)"]),
        task("intermediate", "pip's version", "pip comes with Python. Print its version:\n\n```\npip 25.0.1\n```",
             requirements=["Import `pip` and print `pip.__version__` after the word pip."], constraints=SETUP_RULES + ["`__version__` has two underscores on each side."], starter="",
             solution='import pip\nprint("pip", pip.__version__)', out="pip 25.0.1", out_src=["'pip ' + pip.__version__"],
             tests=[T("imports pip", "_imports('pip')", True, hidden=True)], hints=["`import pip`", "print(\"pip\", pip.__version__)"]),
        task("advanced", "Installation report", "Print this report about the running Python. Every value must come from `sys` or `platform`:\n\n```\nPython version: 3.12.16\nMajor: 3\nAt least 3.10: True\nPlatform: linux\n```",
             requirements=["Four lines.", "Nothing typed by hand except the labels."], constraints=SETUP_RULES, starter="",
             solution='import sys\nimport platform\nprint("Python version:", platform.python_version())\nprint("Major:", sys.version_info.major)\nprint("At least 3.10:", sys.version_info >= (3, 10))\nprint("Platform:", sys.platform)',
             out="Python version: 3.12.16\nMajor: 3\nAt least 3.10: True\nPlatform: linux",
             out_src=["'Python version: ' + platform.python_version()", "'Major: ' + str(sys.version_info.major)", "'At least 3.10: ' + str(sys.version_info >= (3, 10))", "'Platform: ' + sys.platform"],
             tests=[T("doesn't type values", "_quoted('linux') or _quoted('3.12')", False, hidden=True)],
             hints=["Import both modules at the top.", "Each line: a label, a comma, a value from sys or platform."]),
        task("advanced", "Release year", "Since Python 3.9 (2020), a new minor version comes out every October, so the release year is `2011 + minor`. Print:\n\n```\nThis is Python 3.12\nReleased in: 2023\n```\n\nFor the first line, give `print()` the minor version as a separate value, and use `sep=\"\"` so Python doesn't add spaces: `print(\"This is Python 3.\", minor, sep=\"\")`.",
             requirements=["Calculate the year from `sys.version_info.minor`.", "Use `sep=\"\"` on the first line."], constraints=SETUP_RULES, starter="",
             solution='import sys\nprint("This is Python 3.", sys.version_info.minor, sep="")\nprint("Released in:", 2011 + sys.version_info.minor)',
             out="This is Python 3.12\nReleased in: 2023",
             out_src=["'This is Python 3.' + str(sys.version_info.minor)", "'Released in: ' + str(2011 + sys.version_info.minor)"],
             tests=[T("doesn't type the year", "_typed(2023)", False, hidden=True)],
             hints=["`sep=\"\"` puts nothing between values.", "2011 + sys.version_info.minor"]),
        task("advanced", "Course readiness", "Print three yes/no checks. `==` asks \"are these equal?\":\n\n```\nPython 3: True\nAt least 3.8: True\nOlder than 3.0: False\n```",
             requirements=["Line 1 uses `sys.version_info.major == 3`.", "Lines 2 and 3 compare `sys.version_info` with `(3, 8)` and `(3, 0)`."], constraints=SETUP_RULES, starter="",
             solution='import sys\nprint("Python 3:", sys.version_info.major == 3)\nprint("At least 3.8:", sys.version_info >= (3, 8))\nprint("Older than 3.0:", sys.version_info < (3, 0))',
             out="Python 3: True\nAt least 3.8: True\nOlder than 3.0: False",
             out_src=["'Python 3: ' + str(sys.version_info.major == 3)", "'At least 3.8: ' + str(sys.version_info >= (3, 8))", "'Older than 3.0: ' + str(sys.version_info < (3, 0))"],
             tests=[T("Python works it out", "_quoted('True') or _quoted('False')", False, hidden=True)],
             hints=["`<` means \"less than\".", "sys.version_info < (3, 0)"]),
        task("debugging", "Fix: wrong module", "This program should print the major version but crashes with `ModuleNotFoundError`. Fix it.",
             requirements=["Fix the import line."], constraints=SETUP_RULES,
             starter="import system\nprint(system.version_info.major)\n", solution="import sys\nprint(sys.version_info.major)", out="3",
             out_src=["str(sys.version_info.major)"], hints=["The module is called `sys`.", "Change both lines to use `sys`."]),
        task("debugging", "Fix: capital letter", "This program crashes with `AttributeError`. It should print `Minor: 12` (the real minor version).",
             requirements=["Fix the attribute name."], constraints=SETUP_RULES,
             starter='import sys\nprint("Minor:", sys.version_info.Minor)\n', solution='import sys\nprint("Minor:", sys.version_info.minor)', out="Minor: 12",
             out_src=["'Minor: ' + str(sys.version_info.minor)"], hints=["Attribute names are case-sensitive.", "`.minor`, lower case."]),
        task("real-world", "Setup checker", "IT teams run a setup checker on new laptops. Write one that prints:\n\n```\n=== Python setup check ===\nVersion: 3.12.16\nPlatform: linux\nPython 3: True\nAt least 3.10: True\n==========================\n```\n\nEvery value must come from `sys` or `platform`. The bottom line has 26 `=` signs.",
             requirements=["Six lines.", "Values from `sys` and `platform`."], constraints=SETUP_RULES, starter="",
             solution='import sys\nimport platform\nprint("=== Python setup check ===")\nprint("Version:", platform.python_version())\nprint("Platform:", sys.platform)\nprint("Python 3:", sys.version_info.major == 3)\nprint("At least 3.10:", sys.version_info >= (3, 10))\nprint("==========================")',
             out="=== Python setup check ===\nVersion: 3.12.16\nPlatform: linux\nPython 3: True\nAt least 3.10: True\n==========================",
             out_src=["'=== Python setup check ==='", "'Version: ' + platform.python_version()", "'Platform: ' + sys.platform",
                      "'Python 3: ' + str(sys.version_info.major == 3)", "'At least 3.10: ' + str(sys.version_info >= (3, 10))", "'=' * 26"],
             tests=[T("doesn't type values", "_quoted('linux') or _quoted('3.12') or _quoted('True')", False, hidden=True)], sample_lines=2,
             hints=["Import sys and platform.", "`==` compares; `>=` compares versions.", "Count the `=` signs: 26."]),
    ],
    challenge=challenge("Intermediate", "Version calculator",
        "Print facts about the running Python, all calculated:\n\n```\nMajor: 3\nMinor: 12\nNext version: 3.13\nMinor versions since 3.0: 12\nSupported by this course: True\n```\n\nThe next version is the minor plus 1 (use `sep=\"\"` as in the exercises). The course supports 3.10 or newer.",
        requirements=["Five lines.", "Nothing typed except labels."], constraints=SETUP_RULES, starter="",
        solution='import sys\nprint("Major:", sys.version_info.major)\nprint("Minor:", sys.version_info.minor)\nprint("Next version: 3.", sys.version_info.minor + 1, sep="")\nprint("Minor versions since 3.0:", sys.version_info.minor)\nprint("Supported by this course:", sys.version_info >= (3, 10))',
        out="Major: 3\nMinor: 12\nNext version: 3.13\nMinor versions since 3.0: 12\nSupported by this course: True",
        out_src=["'Major: ' + str(sys.version_info.major)", "'Minor: ' + str(sys.version_info.minor)", "'Next version: 3.' + str(sys.version_info.minor + 1)",
                 "'Minor versions since 3.0: ' + str(sys.version_info.minor)", "'Supported by this course: ' + str(sys.version_info >= (3, 10))"],
        tests=[T("doesn't type values", "_typed(12, 13) or _quoted('True')", False, hidden=True)],
        hints=["sys.version_info.minor + 1", "print(\"Next version: 3.\", value, sep=\"\")", "sys.version_info >= (3, 10)"]),
)

L6 = lesson(
    title="Python IDEs",
    minutes=40,
    objectives=[
        "Explain the difference between a text editor, a code editor and an IDE.",
        "Compare IDLE, VS Code, PyCharm, Jupyter and Thonny and pick one to start with.",
        "Use the features editors give you: syntax highlighting, autocomplete, error underlines and a run button.",
        "Write comments, and fix the errors an editor would underline.",
    ],
    intro=P("""
        You could write Python in Notepad, but it would be like writing an essay without spell-check. Programmers use tools that colour the code, suggest names as you type, underline mistakes before you run anything, and run the program with one click.

        In this lesson you'll meet the most popular Python tools, learn what each feature does, and practise the habits these tools encourage: comments, tidy code, and fixing underlined errors.
    """),
    definition=P("""
        An **IDE** (Integrated Development Environment) is an application that puts everything for writing software in one window: an editor, a way to run code, a debugger, a terminal and project tools.

        - **Text editor**: edits plain text (Notepad, TextEdit). No help with code.
        - **Code editor**: a text editor made for code: colours, autocomplete, extensions (VS Code, Sublime Text).
        - **IDE**: a code editor plus built-in running, debugging, testing and project tools (PyCharm). With the Python extension, VS Code works as an IDE too.
        - **Notebook**: a document mixing code cells, results, charts and notes (Jupyter). Popular in data science and AI.
    """),
    why=P("""
        - **Fewer mistakes.** Editors underline errors as you type.
        - **Faster work.** Autocomplete finishes names for you; a run button saves typing commands.
        - **Easier debugging.** A **debugger** lets you pause a program and look at its values line by line.
        - **Professional skill.** Every software team uses these tools; being comfortable with one is expected.
    """),
    how=P("""
        The popular choices:

        - **IDLE**: comes with Python. Very simple: an editor and an interactive shell. Good for the first days.
        - **Thonny**: built for beginners, with a simple debugger that shows each step.
        - **VS Code** (Visual Studio Code): free, from Microsoft, the most popular code editor. Install the **Python extension** for running, debugging and Jupyter notebooks.
        - **PyCharm**: a full IDE made for Python by JetBrains. Powerful for big projects.
        - **Jupyter Notebook / JupyterLab**: run code in cells and see results, tables and charts right underneath. The favourite tool of data scientists.
        - **Online editors**: like this academy's editor, Google Colab or Replit: nothing to install.

        Features you'll use every day:

        - **Syntax highlighting**: keywords, text and numbers get different colours, so mistakes stand out.
        - **Autocomplete**: suggestions as you type, for example `pri` → `print`.
        - **Linting**: a **linter** checks your code and underlines problems before you run it.
        - **Run button and terminal**: run the file and see the output in the same window.
        - **Debugger**: set a **breakpoint** on a line, run, and the program pauses there so you can inspect it.
    """),
    syntax=dict(
        code=D('''
            """A docstring: describes what this file does."""

            # A comment: Python ignores everything after the #
            print("Hello")  # comments can follow code too

            import keyword
            print(keyword.iskeyword("if"))   # True: highlighted as a keyword
        '''),
        notes=[
            "A `#` starts a **comment**: a note for humans. Python ignores it. Editors show comments in grey.",
            "A text in triple quotes at the very top of a file is a **docstring**: the file's description.",
            "**Keywords** are words with a special meaning in Python (`if`, `for`, `import`...). Editors colour them, and you can't use them as names.",
            "The shortcut to comment a line in most editors is Ctrl + / (Cmd + / on a Mac).",
        ],
    ),
    explanation=[
        dict(heading="Which one should you start with?", body=P("""
            For this course: use the academy's editor for exercises. On your own computer, start with **VS Code + the Python extension** or **Thonny**. Add **Jupyter** when you reach data science. All of them run the same Python, so your code works everywhere.
        """)),
        dict(heading="Keywords and syntax highlighting", body=P("""
            Python has 35 reserved **keywords**, such as `if`, `for`, `while`, `import`, `True` and `None`. Your editor colours them because they're part of the language's grammar. Interesting detail: `print` is *not* a keyword; it's a built-in function, so many editors colour it differently. The `keyword` module can tell you whether a word is a keyword.
        """)),
        dict(heading="Comments", body=P("""
            Comments explain *why* code does something. Python skips them entirely. To stop a line from running without deleting it, put `#` in front of it; programmers call this **commenting out** a line.
        """)),
        dict(heading="Errors your editor catches", body=P("""
            A red squiggly line usually means a **syntax error** (Python can't understand the line): a missing quote, a bracket that's never closed, or a line indented by accident. A yellow line is a warning, such as a name that's never used. Fix red lines before running.
        """)),
        dict(heading="Scripts versus notebooks and the shell", body=P("""
            In the interactive shell (`>>>`) and in Jupyter, typing `2 + 3` shows `5` automatically. In a script (a `.py` file) nothing is shown unless you call `print()`. Keep this in mind when you copy code from a notebook into a file.
        """)),
    ],
    examples=[
        example("Comments are ignored", '''
            # This program greets the reader
            print("Hello!")  # shows a greeting
            # print("This line is commented out")
        ''', "Hello!", [
            "A full-line comment: a note for humans. Python skips it.",
            "Code first, then a comment after `#` on the same line.",
            "A commented-out line: it won't run until you remove the `#`.",
        ]),
        example("Is it a keyword?", '''
            import keyword
            print(keyword.iskeyword("if"))
            print(keyword.iskeyword("print"))
        ''', "True\nFalse", [
            "The `keyword` module knows Python's reserved words.",
            "`if` is a keyword, so the answer is True.",
            "`print` is a built-in function, not a keyword: False.",
        ]),
        example("Counting the keywords", '''
            import keyword
            print("Python keywords:", len(keyword.kwlist))
        ''', "Python keywords: 35", [
            "Load the module.",
            "`keyword.kwlist` is the list of all keywords; `len` counts them.",
        ]),
        example("A docstring describes the file", '''
            """Shows a greeting for new students."""
            print(__doc__)
        ''', "Shows a greeting for new students.", [
            "A text in triple quotes as the first line is the file's docstring. Editors show it when you hover over the file's name.",
            "`__doc__` (two underscores each side) holds that docstring, so printing it shows the description.",
        ]),
        example("Scripts need print()", '''
            2 + 3
            print(2 + 3)
        ''', "5", [
            "In a script this calculates 5 and throws the answer away: nothing is shown. (In the shell or Jupyter it would be displayed.)",
            "`print` shows the result, so 5 appears once.",
        ], note="That's why the output has only one line."),
    ],
    applications=[
        dict(title="Software teams", body="Companies agree on an editor setup (formatter, linter, extensions) so everyone's code looks the same."),
        dict(title="Data science", body="Analysts explore data in Jupyter notebooks, mixing code, charts and explanations in one document."),
        dict(title="AI research", body="Researchers run experiments in Google Colab notebooks on free cloud GPUs."),
        dict(title="Teaching", body="Teachers use Thonny because its debugger shows each step of a program visually."),
    ],
    comparison=dict(
        title="Python tools compared",
        intro="All of them run the same Python; they differ in how much they help.",
        columns=["Tool", "Type", "Best for", "Cost"],
        rows=[
            ["IDLE", "Simple editor + shell", "Your first programs", "Free, comes with Python"],
            ["Thonny", "Beginner IDE", "Learning, step-by-step debugging", "Free"],
            ["VS Code", "Code editor (IDE with extensions)", "Almost everything", "Free"],
            ["PyCharm", "Full IDE", "Large projects", "Free Community edition; paid Professional"],
            ["Jupyter", "Notebook", "Data science and AI experiments", "Free"],
            ["Google Colab", "Online notebook", "AI with free GPUs, no install", "Free tier"],
        ],
    ),
    mistakes=[
        mistake("Ignoring the red underline", '''
            print("Hello"
            print("World")
        ''', '''
            print("Hello")
            print("World")
        ''', "The red line marks a bracket that's never closed. Python stops with `SyntaxError: '(' was never closed`."),
        mistake("Indenting a line by accident", '''
            print("one")
                print("two")
        ''', '''
            print("one")
            print("two")
        ''', "Extra spaces at the start of a line cause `IndentationError: unexpected indent`."),
        mistake("Expecting a script to show values like a notebook", '''
            10 * 5
        ''', '''
            print(10 * 5)
        ''', "Only the shell and notebooks display results automatically. Scripts need `print()`."),
        mistake("Naming your file after a module", "", "", "A file called `math.py` or `keyword.py` hides the real module, and imports break. Choose names like `my_math_test.py`."),
    ],
    best=[
        "Pick one editor and learn its shortcuts: run, comment line (Ctrl + /), and find.",
        "Install the Python extension in VS Code, and turn on format-on-save.",
        "Fix red underlines before running.",
        "Write comments that explain *why*, not *what*: the code already says what.",
        "Save files with the `.py` extension so the editor knows they're Python.",
    ],
    summary=[
        "Text editors edit text; code editors add colours and suggestions; IDEs add running, debugging and project tools.",
        "Popular choices: IDLE, Thonny, VS Code, PyCharm, Jupyter and online notebooks such as Colab.",
        "Syntax highlighting, autocomplete, linting, a run button and a debugger help you write correct code faster.",
        "`#` starts a comment; a triple-quoted text at the top of a file is a docstring.",
        "Python has 35 keywords; `print` isn't one of them.",
    ],
    quiz=[
        choice("What is an IDE?", ["An application with an editor, a way to run code, a debugger and more in one window", "A kind of Python error", "A Python version", "A website for downloading Python"], 0,
               "IDE means Integrated Development Environment: everything for developing software in one place.",
               whys={1: "Errors are exceptions, not IDEs.", 2: "Versions are numbers like 3.12.", 3: "That's python.org."}, topic="IDE"),
        choice("Which tool is most popular with data scientists for mixing code, results and charts?", ["Jupyter Notebook", "Notepad", "IDLE", "The Windows Command Prompt"], 0,
               "Jupyter shows results and charts right under each code cell.",
               whys={1: "Notepad is a plain text editor with no code features.", 2: "IDLE is a simple editor, not a notebook.", 3: "The Command Prompt runs commands; it doesn't mix code and charts."}, topic="Notebooks"),
        choice("What does a linter do?", ["Checks your code and underlines problems before you run it", "Makes your code run faster", "Translates Python into English", "Deletes comments"], 0,
               "A linter reads your code and warns about mistakes and style problems.",
               whys={1: "Linters don't change speed.", 2: "No tool does that.", 3: "Linters leave comments alone."}, topic="Editor features"),
        output('''
            # print("A")
            print("B")  # print("C")
        ''', ["B", "A\nB", "B\nC"], 0, "Everything after `#` is a comment. Only `print(\"B\")` runs.",
            whys={1: "Line 1 is commented out.", 2: "`print(\"C\")` is inside a comment."}, topic="Comments"),
        output('''
            import keyword
            print(keyword.iskeyword("for"), keyword.iskeyword("For"))
        ''', ["True False", "True True", "False False"], 0, "`for` is a keyword; `For` with a capital letter isn't, because Python is case-sensitive.",
            whys={1: "Capital letters matter: `For` isn't a keyword.", 2: "`for` (lower case) is a keyword."}, topic="Keywords"),
        blanks("Complete the code: a comment line, then a greeting.", '''
            ___ Greet the user
            print("Hi")
        ''', ["#", "//", "--", "**"], ["#"], "Python comments start with `#`. `//` is a comment in other languages but floor division in Python.", expect="Hi", topic="Comments"),
        error('''
            print("Start")
            print("Middle"
            print("End")
        ''', 1, "Line 2 opens a bracket and never closes it. An editor would underline it in red.", raises="SyntaxError", topic="Editor errors"),
        match([["VS Code", "Popular free code editor"], ["PyCharm", "Full Python IDE by JetBrains"], ["Thonny", "Beginner IDE with a simple debugger"],
               ["IDLE", "Editor that comes with Python"]], prompt="Match each tool to its description.", topic="Tools"),
        arrange("Build a script that prints 12. Leave out the line that wouldn't show anything in a script.", ["# Multiply two numbers", "print(3 * 4)"],
                "In a script, a bare expression like `3 * 4` shows nothing; `print` is needed.", expect="12", distractors=["3 * 4"], topic="Scripts"),
        write("Write a program that starts with a comment line and then prints `Comments are notes for humans.`", "Comments are notes for humans.", '''
            # A program about comments
            print("Comments are notes for humans.")
        ''', "A comment line starts with #. Then one print().", topic="Comments"),
    ],
    tasks=[
        task("easy", "My first comment", "Write a program that has a comment line and prints `Hello from my editor`.",
             requirements=["At least one comment.", "Print the line exactly."], constraints=EDITOR_RULES, starter="",
             solution='# My first program in an editor\nprint("Hello from my editor")', out="Hello from my editor",
             tests=[T("has a comment", "_comments() >= 1", True)], hints=["A comment starts with #.", "Put it on the line above the print."]),
        task("easy", "Count the keywords", "Print how many keywords Python has, using the `keyword` module:\n\n```\n35\n```",
             requirements=["Use `len(keyword.kwlist)`."], constraints=EDITOR_RULES, starter="",
             solution="import keyword\nprint(len(keyword.kwlist))", out="35", out_src=["str(len(keyword.kwlist))"],
             tests=[T("doesn't type the number", "_typed(35)", False, hidden=True)], hints=["`import keyword`", "len(keyword.kwlist)"]),
        task("easy", "Is if a keyword?", "Print whether `if` is a keyword, using `keyword.iskeyword`.",
             requirements=["Use `keyword.iskeyword(\"if\")`."], constraints=EDITOR_RULES, starter="",
             solution='import keyword\nprint(keyword.iskeyword("if"))', out="True", tests=[T("asks keyword", "_calls('iskeyword')", 1, hidden=True)],
             hints=["The word goes in quotes.", "print(keyword.iskeyword(\"if\"))"]),
        task("easy", "Four tools", "Print four Python tools, one per line:\n\n```\nIDLE\nThonny\nVS Code\nJupyter\n```",
             requirements=["Four lines exactly."], constraints=EDITOR_RULES, starter="",
             solution='print("IDLE")\nprint("Thonny")\nprint("VS Code")\nprint("Jupyter")', out="IDLE\nThonny\nVS Code\nJupyter", hints=["Four `print()` calls.", "VS Code has a space."]),
        task("easy", "Explain with comments", "Add a comment above **each** of the two `print()` lines saying what it does. The output stays:\n\n```\nGood morning\nTime to code\n```",
             requirements=["At least two comments.", "The output doesn't change."], constraints=EDITOR_RULES,
             starter='print("Good morning")\nprint("Time to code")\n',
             solution='# Greet the user\nprint("Good morning")\n# Remind them what to do\nprint("Time to code")', out="Good morning\nTime to code",
             tests=[T("two comments", "_comments() >= 2", True)], hints=["One comment line above each print.", "Comments start with #."]),
        task("intermediate", "Keyword or not?", "Check three words with `keyword.iskeyword` and print:\n\n```\nif: True\nprint: False\npython: False\n```",
             requirements=["Three calls to `keyword.iskeyword`.", "Don't type True or False."], constraints=EDITOR_RULES, starter="",
             solution='import keyword\nprint("if:", keyword.iskeyword("if"))\nprint("print:", keyword.iskeyword("print"))\nprint("python:", keyword.iskeyword("python"))',
             out="if: True\nprint: False\npython: False", tests=[T("asks keyword three times", "_calls('iskeyword')", 3, hidden=True)],
             hints=["Label, comma, `keyword.iskeyword(\"...\")`.", "`print` is a built-in function, not a keyword."]),
        task("intermediate", "Header comment", "Professional files start with a header. Write three comment lines (program name, author, date) and then print `Program started`.",
             requirements=["At least three comments.", "Print `Program started`."], constraints=EDITOR_RULES, starter="",
             solution='# Program: hello.py\n# Author: Ana\n# Date: 2026-01-15\nprint("Program started")', out="Program started",
             tests=[T("three comments", "_comments() >= 3", True)], hints=["Each comment line starts with #.", "Then one print()."]),
        task("intermediate", "Docstring", "Give the file a docstring, `\"\"\"Prints its own description.\"\"\"`, as the first line, then print it with `print(__doc__)`.",
             requirements=["The first line is a triple-quoted docstring.", "Print `__doc__`."], constraints=EDITOR_RULES, starter="",
             solution='"""Prints its own description."""\nprint(__doc__)', out="Prints its own description.",
             tests=[T("prints __doc__", "'__doc__' in _SOURCE", True, hidden=True)], hints=["Triple quotes: three double-quote marks.", "`__doc__` has two underscores on each side."]),
        task("intermediate", "Tidy up", "This code works but breaks common style rules that editors flag. Rewrite it with no space between `print` and `(`, no spaces just inside the brackets, and one space after each comma. The output stays:\n\n```\nTotal: 12\n```",
             requirements=["Write `print(\"Total:\", 5 + 7)` style code."], constraints=EDITOR_RULES, starter='print ( "Total:" ,5 + 7 )\n',
             solution='print("Total:", 5 + 7)', out="Total: 12",
             tests=[T("no space before (", "'print (' in _SOURCE", False), T("no space inside brackets", "'( ' in _SOURCE or ' )' in _SOURCE", False, hidden=True),
                    T("space after comma", "' ,' in _SOURCE or ',5' in _SOURCE", False, hidden=True)],
             hints=["Python doesn't care about these spaces; people and linters do.", "print(\"Total:\", 5 + 7)"]),
        task("intermediate", "Case matters", "Use `keyword.iskeyword` to show that keywords are case-sensitive:\n\n```\nTrue: True\ntrue: False\n```",
             requirements=["Check the words `True` and `true`."], constraints=EDITOR_RULES, starter="",
             solution='import keyword\nprint("True:", keyword.iskeyword("True"))\nprint("true:", keyword.iskeyword("true"))', out="True: True\ntrue: False",
             tests=[T("asks keyword twice", "_calls('iskeyword')", 2, hidden=True)], hints=["The words go in quotes.", "Only `True` with a capital T is a keyword."]),
        task("advanced", "From notebook to script", "This code was copied from a Jupyter notebook, where each result showed automatically. In a script it prints nothing. Make it print both results:\n\n```\n4\n10\n```",
             requirements=["Keep the calculations; wrap them in `print()`."], constraints=EDITOR_RULES, starter="2 + 2\n5 * 2\n",
             solution="print(2 + 2)\nprint(5 * 2)", out="4\n10", tests=[T("two print() calls", "_calls('print')", 2, hidden=True)],
             hints=["Scripts only show what you print.", "print(2 + 2)"]),
        task("advanced", "Comment it out", "The third line is a debugging message that shouldn't appear any more. **Comment it out** (don't delete it). The output must be:\n\n```\nLoading data\nDone\n```",
             requirements=["Keep the debug line as a comment."], constraints=EDITOR_RULES,
             starter='print("Loading data")\nprint("Done")\nprint("DEBUG: 42 rows")\n',
             solution='print("Loading data")\nprint("Done")\n# print("DEBUG: 42 rows")', out="Loading data\nDone",
             tests=[T("the debug line is still there as a comment", "'DEBUG' in _comment_text()", True)],
             hints=["Put # at the start of the line.", "Shortcut in most editors: Ctrl + / (Cmd + / on a Mac)."]),
        task("advanced", "Tool guide", "Print this guide exactly, with the columns lined up:\n\n```\nTool      Best for\nIDLE      first programs\nThonny    step-by-step debugging\nVS Code   everyday projects\nJupyter   data and AI\n```",
             requirements=["Five lines; the second column starts at character 11."], constraints=EDITOR_RULES, starter="",
             solution='print("Tool      Best for")\nprint("IDLE      first programs")\nprint("Thonny    step-by-step debugging")\nprint("VS Code   everyday projects")\nprint("Jupyter   data and AI")',
             out="Tool      Best for\nIDLE      first programs\nThonny    step-by-step debugging\nVS Code   everyday projects\nJupyter   data and AI",
             hints=["Pad every tool name with spaces to 10 characters.", "\"VS Code\" is 7 characters, so 3 spaces follow it."]),
        task("debugging", "Fix: unclosed bracket", "Your editor underlines this program in red. Fix it so it prints:\n\n```\nHello\nWorld\n```",
             requirements=["Fix the syntax error."], constraints=EDITOR_RULES, starter='print("Hello"\nprint("World")\n',
             solution='print("Hello")\nprint("World")', out="Hello\nWorld", hints=["`'(' was never closed`", "Add the missing `)` on line 1."]),
        task("debugging", "Fix: unexpected indent", "This program fails with `IndentationError`. Fix it so it prints:\n\n```\nStep 1\nStep 2\n```",
             requirements=["Fix the indentation."], constraints=EDITOR_RULES, starter='print("Step 1")\n    print("Step 2")\n',
             solution='print("Step 1")\nprint("Step 2")', out="Step 1\nStep 2", hints=["Lines here should start at the left edge.", "Delete the spaces before the second print."]),
        task("real-world", "New developer checklist", "A team gives new developers a script that prints their setup checklist. Write it with a docstring at the top and at least two comments. It must print:\n\n```\nNew developer checklist\n1. Install Python 3.12 or newer\n2. Install VS Code and the Python extension\n3. Create a project folder\n4. Run hello.py\nPython keywords to learn: 35\n```\n\nThe last number comes from `len(keyword.kwlist)`.",
             requirements=["A docstring on the first line.", "At least two comments.", "Calculate the keyword count."], constraints=EDITOR_RULES, starter="",
             solution='"""Prints the setup checklist for new developers."""\nimport keyword\n\n# The steps, in order\nprint("New developer checklist")\nprint("1. Install Python 3.12 or newer")\nprint("2. Install VS Code and the Python extension")\nprint("3. Create a project folder")\nprint("4. Run hello.py")\n# Count the keywords instead of typing the number\nprint("Python keywords to learn:", len(keyword.kwlist))',
             out="New developer checklist\n1. Install Python 3.12 or newer\n2. Install VS Code and the Python extension\n3. Create a project folder\n4. Run hello.py\nPython keywords to learn: 35",
             out_src=["'New developer checklist'", "'1. Install Python 3.12 or newer'", "'2. Install VS Code and the Python extension'", "'3. Create a project folder'",
                      "'4. Run hello.py'", "'Python keywords to learn: ' + str(len(keyword.kwlist))"],
             tests=[T("two comments", "_comments() >= 2", True, hidden=True), T("starts with a docstring", "_tree().body[0].value.value.__class__ is str", True, hidden=True),
                    T("doesn't type 35", "_typed(35)", False, hidden=True)], sample_lines=2,
             hints=["The docstring must be the very first line.", "import keyword", "len(keyword.kwlist)"]),
    ],
    challenge=challenge("Intermediate", "Keyword detective",
        "Check five words with `keyword.iskeyword` and print the results:\n\n```\nfor: True\nFor: False\nprint: False\nlambda: True\nmatch: False\n```\n\n`match` surprises people: it's a **soft keyword**, special only in some places, so `iskeyword` says False.",
        requirements=["Five lines.", "Five calls to `keyword.iskeyword`; don't type True or False."], constraints=EDITOR_RULES, starter="",
        solution='import keyword\nprint("for:", keyword.iskeyword("for"))\nprint("For:", keyword.iskeyword("For"))\nprint("print:", keyword.iskeyword("print"))\nprint("lambda:", keyword.iskeyword("lambda"))\nprint("match:", keyword.iskeyword("match"))',
        out="for: True\nFor: False\nprint: False\nlambda: True\nmatch: False",
        tests=[T("asks keyword five times", "_calls('iskeyword')", 5, hidden=True), T("doesn't type the answers", "_quoted('True') or _quoted('False')", False, hidden=True)],
        hints=["Label, comma, check.", "Each word goes in quotes.", "Capital letters matter."]),
)

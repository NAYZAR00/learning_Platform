"""Module 01 assessments: the exam pool, the practical programming test and the module project.

Each exam attempt draws EXAM_SIZE questions from EXAM, spread across the
lessons; `lesson` says which lesson a question tests (for weak-topic reports)."""
from lib import *

EXAM_SIZE = 20

def q(lesson, question):
    question["lesson"] = lesson
    return question

EXAM = [
    # ---- Lesson 1: What is Python?
    q(1, choice("Python is described as \"high-level\". What does that mean?", [
        "It looks close to human language and hides machine details",
        "It can only be used by experts",
        "It runs only on powerful computers",
        "It is the newest programming language",
    ], 0, "High-level languages hide details such as memory addresses and read more like English.",
        whys={1: "High-level languages are usually easier for beginners.", 2: "Python runs on everything from tiny boards to supercomputers.", 3: "Python dates from 1991."}, topic="What Python is")),
    q(1, choice("What is \"source code\"?", ["The text of a program that a person writes", "The output a program shows", "A secret password", "The computer's machine code"], 0,
        "Source code is the human-written text the interpreter reads.",
        whys={1: "Output is what the program shows.", 2: "Source code isn't a password.", 3: "Machine code is what the processor runs."}, topic="Key words")),
    q(1, output('''
        print(9 / 3)
    ''', ["3.0", "3", "9 / 3"], 0, "Division with `/` always gives a float: 3.0.",
        whys={1: "`/` always shows a decimal point.", 2: "Without quotes, Python calculates."}, topic="Python as a calculator")),
    q(1, error('''
        print("Welcome")
        print(Welcome back)
        print("Bye")
    ''', 1, "Line 2 has text without quotes.", raises="SyntaxError", topic="Text vs numbers")),
    q(1, output('''
        print("Total:", 4 * 25)
    ''', ["Total: 100", "Total:100", "Total: 4 * 25"], 0, "Python calculates 4 * 25 and puts a space after the label.",
        whys={1: "A comma in print() adds a space.", 2: "The sum isn't in quotes, so it's calculated."}, topic="Labels and values")),
    # ---- Lesson 2: History of Python
    q(2, choice("In which year was Python first released?", ["1991", "2000", "2008", "1985"], 0,
        "Python 0.9.0 was published in February 1991.",
        whys={1: "2000 is Python 2.0.", 2: "2008 is Python 3.0.", 3: "Guido started in 1989; the first release was 1991."}, topic="Timeline")),
    q(2, choice("Which statement about Python 2 is true?", [
        "It stopped receiving updates, even security fixes, in 2020",
        "It is the recommended version for beginners",
        "It is faster and newer than Python 3",
        "Python 2 and Python 3 code are always identical",
    ], 0, "Python 2 reached its end of life on 1 January 2020.",
        whys={1: "Beginners should use Python 3.", 2: "Python 3 is newer (2008) and supported.", 3: "Printing, division and text all changed."}, topic="Python 2 vs 3")),
    q(2, output('''
        print(7 / 2)
    ''', ["3.5", "3", "3.0"], 0, "Python 3's `/` gives the exact answer, 3.5. Python 2 used to give 3.",
        whys={1: "That was Python 2's behaviour.", 2: "7 / 2 is 3.5, not 3.0."}, topic="Python 2 vs 3")),
    q(2, blanks("Complete the code to print the number of years between 2008 and 2026.", '''
        print(___ - ___)
    ''', ["2026", "2008", "1991", "2020"], ["2026", "2008"], "Later year minus earlier year: 2026 - 2008 = 18.", expect="18", topic="Calculating with years")),
    q(2, choice("What is a PEP?", ["A document proposing a change or new feature for Python", "A Python error message", "A type of Python file", "A Python version number"], 0,
        "PEP stands for Python Enhancement Proposal.",
        whys={1: "Errors are exceptions such as NameError.", 2: "Python files end in .py.", 3: "Versions are numbers such as 3.12."}, topic="Python's community")),
    # ---- Lesson 3: Features of Python
    q(3, output('''
        print(type("3.5"))
    ''', ["<class 'str'>", "<class 'float'>", "3.5"], 0, "The quotes make it a string, even though it looks like a number.",
        whys={1: "It would be a float without the quotes.", 2: "`type()` shows the type, not the value."}, topic="Dynamic typing")),
    q(3, output('''
        print(10 ** 3)
    ''', ["1000", "30", "13"], 0, "`**` is power: 10 × 10 × 10 = 1000.",
        whys={1: "That would be 10 * 3.", 2: "That would be 10 + 3."}, topic="Power operator")),
    q(3, choice("Which feature means Python groups code with spaces at the start of lines?", ["Indentation", "Dynamic typing", "Batteries included", "Cross-platform"], 0,
        "Python uses indentation instead of curly brackets.",
        whys={1: "Dynamic typing is about types.", 2: "Batteries included is about the standard library.", 3: "Cross-platform means it runs on Windows, macOS and Linux."}, topic="Indentation")),
    q(3, error('''
        import math
        print(math.sqrt(9))
        print(Math.pi)
    ''', 2, "Python is case-sensitive: the module is `math`, so `Math` is a NameError.", raises="NameError", topic="Standard library")),
    q(3, arrange("Arrange the lines to print the square root of 64.", ["import math", "print(math.sqrt(64))"],
        "`import` must come before the module is used.", expect="8.0", distractors=["print(sqrt(64))"], topic="Standard library")),
    # ---- Lesson 4: Python applications
    q(4, choice("Which library is mainly used for data analysis?", ["pandas", "Django", "Pygame", "MicroPython"], 0,
        "pandas is the standard data analysis library.",
        whys={1: "Django builds websites.", 2: "Pygame makes games.", 3: "MicroPython runs on tiny devices."}, topic="Libraries")),
    q(4, output('''
        print(min([8, 3, 9]), max([8, 3, 9]))
    ''', ["3 9", "9 3", "8 9"], 0, "`min` gives the smallest (3), `max` the biggest (9).",
        whys={1: "The order is min then max.", 2: "8 isn't the smallest."}, topic="Built-in functions")),
    q(4, output('''
        print(round(2.678, 1))
    ''', ["2.7", "2.6", "3"], 0, "Rounded to one decimal place, 2.678 becomes 2.7.",
        whys={1: "2.678 is closer to 2.7.", 2: "The second value, 1, keeps one decimal place."}, topic="Built-in functions")),
    q(4, blanks("Complete the code to print the average of the list.", '''
        print(sum([4, 8, 6]) / ___([4, 8, 6]))
    ''', ["len", "sum", "max", "count"], ["len"], "Average = sum / number of values, and `len` counts values.", expect="6.0", topic="Averages")),
    q(4, choice("In a neural network, what is a neuron's weighted sum?", [
        "Each input multiplied by its weight, all added together",
        "The biggest input",
        "The number of inputs",
        "The inputs added together, ignoring the weights",
    ], 0, "Inputs × weights, added up (plus a bias): the core calculation of neural networks.",
        whys={1: "That's max(), not a weighted sum.", 2: "That's len().", 3: "The weights are what make it a weighted sum."}, topic="AI")),
    # ---- Lesson 5: Python installation
    q(5, choice("What does PATH do?", ["Lists the folders the terminal searches for commands like python", "Stores your Python files", "Installs packages", "Checks your code for errors"], 0,
        "If Python's folder isn't in PATH, the terminal can't find `python`.",
        whys={1: "Files can be anywhere; PATH is about finding programs.", 2: "pip installs packages.", 3: "Linters check code."}, topic="PATH")),
    q(5, choice("Which command installs a package into the Python you run with python3?", ["python3 -m pip install requests", "install requests", "print(pip install requests)", "python3 --install requests"], 0,
        "`-m pip` runs the pip that belongs to that Python.",
        whys={1: "There's no command called `install` by itself.", 2: "That's not valid Python.", 3: "There is no --install option."}, topic="pip")),
    q(5, output('''
        import sys
        print(sys.version_info.major >= 3)
    ''', ["True", "False", "3"], 0, "Every modern Python has major version 3, so the comparison is True.",
        whys={1: "3 >= 3 is true.", 2: "A comparison gives True or False, not a number."}, topic="Version checks")),
    q(5, error('''
        import sys
        print(sys.version_info.minor)
        print(sys.versioninfo.major)
    ''', 2, "The attribute is `version_info` with an underscore; `versioninfo` raises AttributeError.", raises="AttributeError", topic="sys module")),
    q(5, choice("On Windows, which command starts the Python launcher?", ["py", "python3.exe --launch", "launch-python", "pip"], 0,
        "The Python launcher is called `py`.",
        whys={1: "There's no --launch option.", 2: "That command doesn't exist.", 3: "pip installs packages."}, topic="Tools")),
    # ---- Lesson 6: Python IDEs
    q(6, choice("Which tool is a notebook that mixes code, results and charts?", ["Jupyter", "IDLE", "Notepad", "pip"], 0,
        "Jupyter notebooks show results under each code cell.",
        whys={1: "IDLE is a simple editor and shell.", 2: "Notepad is a plain text editor.", 3: "pip installs packages."}, topic="Notebooks")),
    q(6, output('''
        print("A")  # print("B")
        # print("C")
    ''', ["A", "A\nB", "A\nB\nC"], 0, "Everything after # is a comment, so only `print(\"A\")` runs.",
        whys={1: "`print(\"B\")` is inside a comment.", 2: "Both B and C are commented out."}, topic="Comments")),
    q(6, output('''
        import keyword
        print(keyword.iskeyword("print"))
    ''', ["False", "True", "print"], 0, "`print` is a built-in function, not a keyword.",
        whys={1: "Keywords are words like if, for, import.", 2: "iskeyword answers True or False."}, topic="Keywords")),
    q(6, choice("What does a debugger let you do?", ["Pause a running program and inspect it line by line", "Install Python", "Delete bugs automatically", "Translate code into another language"], 0,
        "A debugger stops at breakpoints so you can look at values step by step.",
        whys={1: "Installers do that.", 2: "You still fix bugs yourself; the debugger helps you find them.", 3: "That's not a debugger's job."}, topic="Editor features")),
    q(6, error('''
        print("One")
            print("Two")
        print("Three")
    ''', 1, "Line 2 is indented for no reason, which is an IndentationError.", raises="IndentationError", topic="Editor errors")),
    # ---- Lesson 7: First Python program
    q(7, output('''
        print("x", "y", sep="")
        print("z")
    ''', ["xy\nz", "x y\nz", "xyz"], 0, "`sep=\"\"` removes the space; the second print starts a new line.",
        whys={1: "sep is empty, so no space.", 2: "The first print still ends with a new line."}, topic="sep and end")),
    q(7, output(r'''
        print("a\tb")
    ''', ["a\tb", "a b", "atb"], 0, "`\\t` is a tab character between a and b.",
        whys={1: "A tab isn't the same as one space.", 2: "The backslash makes \\t a tab, not the letter t."}, topic="Escape characters")),
    q(7, output('''
        print("-" * 5 + ">")
    ''', ["----->", "-5>", "- - - - - >"], 0, "`*` repeats the dash 5 times, then `+` adds the arrow head.",
        whys={1: "`*` repeats; it doesn't show the number.", 2: "Repetition adds no spaces."}, topic="Repetition")),
    q(7, error('''
        print("Name:", "Ana")
        print("Age: " + 30)
        print("City:", "Lima")
    ''', 1, "Text and a number can't be joined with `+`: TypeError.", raises="TypeError", topic="Joining text")),
    q(7, blanks("Complete the code so the two prints appear on one line as `Hello World`.", '''
        print("Hello", ___=" ")
        print("World")
    ''', ["end", "sep", "line", "next"], ["end"], "`end=\" \"` replaces the new line with a space.", expect="Hello World", topic="sep and end")),
    # ---- Lesson 8: Running Python programs
    q(8, output('''
        print("one")
        print("two" + 2)
        print("three")
    ''', ["one", "one\ntwo2\nthree", "Nothing is printed"], 0, "Line 1 runs; line 2 raises TypeError, so the program stops before line 3.",
        whys={1: "`\"two\" + 2` is an error, and the program stops there.", 2: "This is a runtime error, so line 1 has already run."}, topic="Runtime errors")),
    q(8, output('''
        print("start")
        print("end"
    ''', ["Nothing is printed", "start", "start\nend"], 0, "A syntax error anywhere means nothing runs at all.",
        whys={1: "Syntax is checked before any line runs.", 2: "The missing bracket is a SyntaxError."}, prompt="What does this script print?", topic="Syntax vs runtime")),
    q(8, choice("Where in a traceback do you find the type of error?", ["On the last line", "On the first line", "In the file name", "Tracebacks don't say"], 0,
        "The last line names the error and explains it.",
        whys={1: "The first line just says a traceback follows.", 2: "The file name says where, not what.", 3: "The last line always does."}, topic="Tracebacks")),
    q(8, choice("A program runs without any error message but prints a wrong total. What kind of error is that?", ["A logic error", "A syntax error", "A NameError", "An IndentationError"], 0,
        "Logic errors give wrong results with no message; only testing finds them.",
        whys={1: "Syntax errors stop the program before it starts.", 2: "NameErrors show a traceback.", 3: "IndentationErrors stop the program too."}, topic="Logic errors")),
    q(8, arrange("Arrange the lines so the script prints a title and then the result of 6 × 7.", ['print("Answer")', "print(6 * 7)"],
        "Scripts run top to bottom; a bare `6 * 7` would show nothing.", expect="Answer\n42", distractors=["6 * 7"], topic="Order")),
]

TESTRULES = ["Use only what Module 1 taught: `print()` (with `sep`/`end`), text, numbers, maths, `+`/`*` on text, comments, `sys` and `math`.",
             "Hints and Pip are switched off during the test."]

TEST = [
    task("advanced", "Python fact card", "Print this fact card. Python must calculate both numbers: Python's age in 2026 (from 1991) and the hours in a 36-week course studied 2 hours a day (36 × 7 × 2).\n\n```\nLanguage: Python\nCreated by: Guido van Rossum\nAge in 2026: 35\nCourse hours: 504\n```",
         requirements=["Four lines exactly.", "Calculate 35 and 504."], constraints=TESTRULES, starter="",
         solution='print("Language: Python")\nprint("Created by: Guido van Rossum")\nprint("Age in 2026:", 2026 - 1991)\nprint("Course hours:", 36 * 7 * 2)',
         out="Language: Python\nCreated by: Guido van Rossum\nAge in 2026: 35\nCourse hours: 504",
         tests=[T("Python calculates", "_typed(35, 504)", False, hidden=True)],
         hints=["Labels, then commas, then calculations.", "36 * 7 * 2"]),
    task("advanced", "Version banner", "Print a banner around the running Python's version. The borders are 20 `=` signs made with `*`; the middle line uses `sep=\"\"`:\n\n```\n====================\nRunning Python 3.12\n====================\n```",
         requirements=["Three lines.", "The version comes from `sys.version_info`.", "Borders by repetition."], constraints=TESTRULES, starter="",
         solution='import sys\nprint("=" * 20)\nprint("Running Python ", sys.version_info.major, ".", sys.version_info.minor, sep="")\nprint("=" * 20)',
         out="====================\nRunning Python 3.12\n====================",
         out_src=["'=' * 20", "'Running Python ' + str(sys.version_info.major) + '.' + str(sys.version_info.minor)", "'=' * 20"],
         tests=[T("borders by repetition", "_quoted('=====')", False, hidden=True), T("version from sys", "_quoted('3.12')", False, hidden=True)],
         hints=["print(\"=\" * 20)", "print(\"Running Python \", major, \".\", minor, sep=\"\")"]),
    task("advanced", "Repair the script", "This script has four bugs. Fix them so it prints:\n\n```\nCircle report\nRadius: 2\nArea: 12.57\nDone\n```\n\nThe area is pi × radius², rounded to 2 decimal places.",
         requirements=["Fix every error; keep the calculations."], constraints=TESTRULES,
         starter='import Math\nprint("Circle report)\nprint("Radius: " + 2)\nprint("Area:", round(math.pi * 2 ** 2, 2))\nprnt("Done")\n',
         solution='import math\nprint("Circle report")\nprint("Radius:", 2)\nprint("Area:", round(math.pi * 2 ** 2, 2))\nprint("Done")',
         out="Circle report\nRadius: 2\nArea: 12.57\nDone", tests=[T("Python calculates", "_typed(12.57)", False, hidden=True)],
         hints=["Start with the syntax error: Python reports it first.", "Module names are lower case."]),
]

PROJECT = project(
    "Python Academy welcome kiosk",
    "Build the program that runs on a welcome kiosk at a Python school. When it starts, it prints a framed welcome screen with facts about the course and the Python it's running on. It brings together everything from Module 1: printing, text tricks, maths, comments, a docstring and the `sys` module.",
    objectives=[
        "Plan and write a complete, well-structured Python script.",
        "Produce precise output with `print()`, `sep`, repetition and joining.",
        "Let Python calculate values instead of typing them.",
        "Read information about the running Python with `sys`.",
    ],
    requirements=[
        "Starts with a docstring, then `import sys`.",
        "At least three comments explaining the parts of the program.",
        "Every border and the progress bar are built with `*` repetition.",
        "Study hours are calculated: 36 weeks × 7 days × 2 hours.",
        "The Python version comes from `sys.version_info`.",
        "The output matches the expected output exactly.",
    ],
    features=[
        "A framed title, 40 characters wide inside the frame.",
        "Student and course details.",
        "Calculated study hours.",
        "The Python version running the kiosk.",
        "A progress bar for Module 1.",
        "A closing message showing how to run the program again.",
    ],
    steps=[
        "Create `kiosk.py` and write the docstring and `import sys`.",
        "Print the top border: `\"+\" + \"-\" * 40 + \"+\"`.",
        "Print the title line: the title has 23 characters, so put 8 spaces before it and 9 after (with `\" \" * n`) inside the `|` sides.",
        "Print the border again, then the student and course lines.",
        "Calculate the study hours with `36 * 7 * 2`.",
        "Print the version with `sep=\"\"` so `3.12` has no spaces.",
        "Build the progress bar with `\"#\" * 10`.",
        "Print the bottom border and the closing line. Run, compare with the expected output, fix, repeat.",
    ],
    expected=D('''
        +----------------------------------------+
        |        PYTHON ACADEMY: WELCOME         |
        +----------------------------------------+
        Student: Ana Garcia
        Course: Python Programming
        Modules: 16
        Study hours: 504
        Python running this kiosk: 3.12
        Module 1 progress: [##########] 100%
        +----------------------------------------+
        Type python3 kiosk.py to run me again.
    ''').rstrip("\n"),
    testing=[
        "Run the program and compare every line with the expected output, character by character.",
        "Check that no border, title padding or progress bar is typed by hand.",
        "Check that 504 and the version are calculated, not typed.",
        "Submit: sample tests check the first lines and the line count; hidden tests check every line and the code's structure.",
    ],
    assessment=[
        "Correct output: every line matches (60%).",
        "Calculations by Python, not typed (15%).",
        "Structure: docstring, import, comments (15%).",
        "Clean code: repetition for borders and bar, clear labels (10%).",
        "Pass mark: all tests pass.",
    ],
    constraints=["Use only what Module 1 taught."],
    starter='"""kiosk.py: the Python Academy welcome screen."""\nimport sys\n\n# Your code here\n',
    solution='"""kiosk.py: the Python Academy welcome screen."""\nimport sys\n\n# Title frame\nprint("+" + "-" * 40 + "+")\nprint("|" + " " * 8 + "PYTHON ACADEMY: WELCOME" + " " * 9 + "|")\nprint("+" + "-" * 40 + "+")\n\n# Student and course details\nprint("Student: Ana Garcia")\nprint("Course: Python Programming")\nprint("Modules:", 16)\nprint("Study hours:", 36 * 7 * 2)\n\n# Facts about the running Python\nprint("Python running this kiosk: ", sys.version_info.major, ".", sys.version_info.minor, sep="")\nprint("Module 1 progress: [" + "#" * 10 + "] 100%")\n\n# Closing\nprint("+" + "-" * 40 + "+")\nprint("Type python3 kiosk.py to run me again.")',
    out=None,
    out_src=["'+' + '-' * 40 + '+'", "'|        PYTHON ACADEMY: WELCOME         |'", "'+' + '-' * 40 + '+'", "'Student: Ana Garcia'", "'Course: Python Programming'",
             "'Modules: 16'", "'Study hours: 504'", "'Python running this kiosk: ' + str(sys.version_info.major) + '.' + str(sys.version_info.minor)",
             "'Module 1 progress: [##########] 100%'", "'+' + '-' * 40 + '+'", "'Type python3 kiosk.py to run me again.'"],
    tests=[T("starts with a docstring", "isinstance(_tree().body[0], __import__('ast').Expr) and isinstance(_tree().body[0].value.value, str)", True, hidden=True),
           T("imports sys", "_imports('sys')", True, hidden=True), T("three comments", "_comments() >= 3", True, hidden=True),
           T("borders by repetition", "_quoted('-----')", False, hidden=True), T("padding by repetition", "_quoted('    ')", False, hidden=True),
           T("bar by repetition", "_quoted('###')", False, hidden=True), T("hours calculated", "_typed(504)", False, hidden=True),
           T("version from sys", "_quoted('3.12')", False, hidden=True)],
    hints=["Build the frame first and run it before adding the rest.", "Title line: \"|\" + \" \" * 8 + title + \" \" * 9 + \"|\"",
           "print(\"Python running this kiosk: \", major, \".\", minor, sep=\"\")"],
)
PROJECT["examples"] = [dict(input="(the program takes no input)", output=PROJECT["project"]["expected"],
                            explain="On our code runner (Python 3.12). The version line shows the Python that runs your code.")]

"""Module 01, lessons 7-8: First Python program and Running Python programs."""
from lib import *

FIRST = ["Use `print()` (with `sep=` and `end=`), text, numbers, `+` and `*` on text, escape characters and comments.",
         "Spelling, spaces and capital letters in the output must match exactly."]
RUN = ["Use everything from this module: `print()`, text, numbers, maths, comments and `import`.",
       "Spelling, spaces and capital letters in the output must match exactly."]

L7 = lesson(
    title="First Python program",
    minutes=45,
    objectives=[
        "Write, save and run a complete Python program in a `.py` file.",
        "Control output with `print()`: several values, `sep=`, `end=` and empty lines.",
        "Use quotes, escape characters (`\\n`, `\\t`, `\\\"`, `\\\\`) and triple-quoted text.",
        "Build text with `+` (joining) and `*` (repeating).",
    ],
    intro=P("""
        You've already run single lines of Python. Now it's time to write a real **program**: a file with a name, a description, comments, and several instructions that work together to produce neat output.

        In this lesson you'll learn everything `print()` can do, how to put tricky characters such as quotes and new lines into text, and how to build banners and boxes out of repeated characters. By the end you'll have written a complete, tidy first program.
    """),
    definition=P("""
        A **Python program** (also called a **script**) is a text file whose name ends in `.py` and that contains Python instructions. Running it means asking the interpreter to carry out those instructions from top to bottom.

        - A **string** is a piece of text in quotes: `"Hello"`. (Short for "string of characters".)
        - An **escape character** is a backslash `\\` followed by a letter or symbol that stands for something hard to type, such as `\\n` for a new line.
        - `print()` can take several **arguments** (values in the brackets, separated by commas) and two optional settings: `sep` (what goes between values) and `end` (what goes after the last one).
    """),
    why=P("""
        - **Every program starts here.** Output is how a program talks to people, so clean output matters in every project.
        - **Real files.** Saving code in `.py` files is how all real software is written, shared and reused.
        - **Precision.** Learning exactly how `print()` places spaces and new lines saves you from many small output bugs later.
        - **Foundations.** Strings, `+`, `*` and escape characters come back in every module of this course.
    """),
    how=P("""
        Writing your first program, step by step:

        - Create a folder for your course work, for example `python-course`.
        - In your editor, create a new file called `hello.py`. The `.py` ending tells the editor and the computer it's Python.
        - Type your program, then save.
        - Run it: press your editor's Run button, or open a terminal in that folder and type `python3 hello.py` (or `py hello.py` on Windows).
        - Read the output. Change something, save, and run again.

        A tidy program has three parts, in this order:

        - A **docstring** at the top saying what the program does.
        - Any `import` lines.
        - The instructions, with **comments** explaining anything that isn't obvious.
    """),
    syntax=dict(
        code=D(r'''
            print(value1, value2, value3)       # values separated by spaces
            print(value1, value2, sep="-")      # separated by "-" instead
            print(value, end="")                # don't start a new line after
            print()                             # an empty line
            print("Line 1\nLine 2")             # \n is a new line inside text
            print("Ha" * 3)                     # HaHaHa
            print("Py" + "thon")                # Python
        '''),
        notes=[
            "`sep` (separator) defaults to one space; `end` defaults to a new line, `\\n`.",
            "Escape characters: `\\n` new line, `\\t` tab, `\\\"` double quote, `\\'` single quote, `\\\\` backslash.",
            "Text can use `'single'`, `\"double\"` or `\"\"\"triple\"\"\"` quotes. Triple quotes can span several lines.",
            "`+` joins two strings; `*` repeats a string a number of times.",
        ],
    ),
    explanation=[
        dict(heading="Several values in one print()", body=P("""
            `print("Score:", 10, "points")` shows `Score: 10 points`. Python converts each value to text and puts the `sep` between them, which is a space unless you say otherwise. `print("a", "b", sep="")` shows `ab`; `sep=", "` shows `a, b`.
        """)),
        dict(heading="Staying on the same line with end", body=P("""
            After printing, `print()` normally moves to a new line because `end` is `"\\n"`. With `end=""` or `end=" "` the next `print()` continues on the same line. That's useful for progress messages such as `Loading... done`.
        """)),
        dict(heading="Escape characters", body=P("""
            Some characters can't be typed directly inside quotes. A backslash starts an **escape sequence**:

            - `\\n` starts a new line: `print("one\\ntwo")` prints two lines.
            - `\\t` inserts a tab, handy for rough columns.
            - `\\"` puts a double quote inside double-quoted text.
            - `\\\\` prints one backslash, needed for Windows paths like `C:\\\\Users`.
        """)),
        dict(heading="Joining and repeating strings", body=P("""
            `+` between two strings glues them together with nothing in between: `"Py" + "thon"` is `"Python"`. `*` between a string and a whole number repeats it: `"-" * 10` is ten dashes. Repetition is perfect for lines and borders, and it means you never have to count characters by hand.

            You can't `+` a string and a number: `"Age: " + 25` is a `TypeError`. Use a comma in `print()` instead: `print("Age:", 25)`.
        """)),
        dict(heading="Triple-quoted text", body=P("""
            Text inside `\"\"\"` ... `\"\"\"` can run over several lines, and the line breaks are kept. It's great for menus, poems, help messages and docstrings.
        """)),
    ],
    examples=[
        example("A complete first program", '''
            """hello.py: my first Python program."""

            # Greet the reader
            print("Hello, World!")
            print("This is my first Python program.")
        ''', "Hello, World!\nThis is my first Python program.", [
            "The docstring: one line saying what the file is.",
            "A comment explaining the next lines. Python ignores it.",
            "The classic first output.",
            "A second instruction runs after the first, on a new line.",
        ]),
        example("sep and end", '''
            print("2026", "12", "17", sep="-")
            print("Loading", end="...")
            print("done")
            print("a", "b", "c", sep=", ")
        ''', "2026-12-17\nLoading...done\na, b, c", [
            "`sep=\"-\"` puts a dash between the three values instead of a space.",
            "`end=\"...\"` replaces the new line with three dots, so the next print continues on this line.",
            "This continues the same line, then ends normally with a new line.",
            "A comma and a space between values.",
        ]),
        example("Escape characters", r'''
            print("Line one\nLine two")
            print("Name:\tAna")
            print("She said \"hi\"")
            print("C:\\Users\\Ana")
        ''', "Line one\nLine two\nName:\tAna\nShe said \"hi\"\nC:\\Users\\Ana", [
            "`\\n` inside the text starts a new line, so one print shows two lines.",
            "`\\t` inserts a tab after `Name:`.",
            "`\\\"` puts double quotes inside double-quoted text.",
            "`\\\\` prints a single backslash, as in a Windows folder path.",
        ]),
        example("Banners with + and *", '''
            print("=" * 20)
            print("  " + "MY FIRST PROGRAM")
            print("=" * 20)
        ''', "====================\n  MY FIRST PROGRAM\n====================", [
            "Repeats `=` twenty times: no counting by hand.",
            "Joins two spaces and the title with `+`, so the title is indented.",
            "The same line again closes the banner.",
        ]),
        example("Triple-quoted text", '''
            print("""Menu
            1. Start
            2. Quit""")
        ''', "Menu\n1. Start\n2. Quit", [
            "Triple quotes start a text that can continue over several lines.",
            "The line break and this line are part of the text.",
            "The text ends at the closing triple quotes, and print shows all three lines.",
        ]),
    ],
    applications=[
        dict(title="Command-line tools", body="Tools such as pip and git print neat, aligned messages; they use exactly these techniques."),
        dict(title="Progress messages", body="Installers print `Downloading... done` using `end=` to stay on one line."),
        dict(title="Reports and receipts", body="Shops and scripts print receipts with dotted lines and columns built with `*` and `+`."),
        dict(title="Log files", body="Programs print timestamps and messages separated with `sep=` into log files that engineers read when things go wrong."),
    ],
    comparison=dict(
        title="Ways to put text together",
        intro="There are several ways to combine pieces of text. They behave differently.",
        columns=["Way", "Example", "Output", "Notes"],
        rows=[
            ["Commas in print", "`print(\"a\", \"b\")`", "`a b`", "Adds the `sep` (a space). Works with numbers too."],
            ["`sep=`", "`print(\"a\", \"b\", sep=\"\")`", "`ab`", "Choose what goes between values."],
            ["`+`", "`print(\"a\" + \"b\")`", "`ab`", "Only joins text with text."],
            ["`*`", "`print(\"ab\" * 3)`", "`ababab`", "Repeats text a whole number of times."],
            ["f-strings (Module 5)", "`print(f\"{x} items\")`", "`3 items`", "The most flexible; coming later."],
        ],
    ),
    mistakes=[
        mistake("Adding a number to text", '''
            print("Age: " + 25)
        ''', '''
            print("Age:", 25)
        ''', "`+` can't join text and a number: `TypeError: can only concatenate str (not \"int\") to str`. Use a comma."),
        mistake("Quotes inside quotes", '''
            print("She said "hi"")
        ''', '''
            print('She said "hi"')
        ''', "The second `\"` ends the text early, causing a SyntaxError. Use the other kind of quote outside, or escape with `\\\"`."),
        mistake("A single backslash in a path", r'''
            print("C:\new_folder")
        ''', r'''
            print("C:\\new_folder")
        ''', "`\\n` in `\\new` becomes a new line! Write `\\\\` for a real backslash."),
        mistake("Forgetting commas between values", '''
            print("2026" "12" "17", sep="-")
        ''', '''
            print("2026", "12", "17", sep="-")
        ''', "Strings next to each other without commas are silently joined into one value, `20261217`, so `sep` has nothing to separate."),
    ],
    best=[
        "Start every program with a docstring saying what it does.",
        "Name files in lower case with underscores: `first_program.py`, not `First Program.py`.",
        "Use `*` for lines and borders instead of typing characters by hand.",
        "Prefer commas in `print()` over `+` when mixing text and numbers.",
        "Choose the outer quotes that avoid escaping: `'He said \"hi\"'`.",
    ],
    summary=[
        "A Python program is a `.py` file run from top to bottom: `python3 hello.py`.",
        "`print()` separates values with `sep` (a space) and ends with `end` (a new line).",
        "Escape characters: `\\n` new line, `\\t` tab, `\\\"` quote, `\\\\` backslash.",
        "`+` joins strings, `*` repeats them; text and numbers can't be joined with `+`.",
        "Triple quotes make text that spans several lines.",
    ],
    quiz=[
        output('''
            print("a", "b", "c", sep="-")
        ''', ["a-b-c", "a b c", "abc-"], 0, "`sep=\"-\"` replaces the usual space between values with a dash.",
            whys={1: "That's the default separator; here it's changed to -.", 2: "sep goes between values, not after them."}, topic="sep and end"),
        output('''
            print("Hi", end="!")
            print("Bye")
        ''', ["Hi!Bye", "Hi!\nBye", "Hi\nBye!"], 0, "`end=\"!\"` replaces the new line, so Bye continues on the same line.",
            whys={1: "There's no new line after Hi! because `end` replaced it.", 2: "`end` belongs to the first print, not the second."}, topic="sep and end"),
        output(r'''
            print("Ho" * 3)
        ''', ["HoHoHo", "Ho Ho Ho", "Ho3"], 0, "`*` repeats the text three times with nothing in between.",
            whys={1: "Repetition doesn't add spaces.", 2: "`*` repeats; it doesn't join the number."}, topic="Repetition"),
        choice("Which line prints a single backslash?", [r'print("\\")', r'print("\")', 'print("/")', "print(\\)"], 0,
               "`\\\\` inside a string is an escape sequence for one backslash.",
               whys={1: "`\\\"` escapes the quote, so the text never ends: SyntaxError.", 2: "That's a forward slash.", 3: "A backslash outside quotes isn't valid."}, topic="Escape characters"),
        choice("What does `\\n` do inside a string?", ["Starts a new line", "Prints the letter n", "Ends the program", "Adds a tab"], 0,
               "`\\n` is the newline escape character.",
               whys={1: "The backslash changes its meaning.", 2: "Nothing in a string ends the program.", 3: "That's `\\t`."}, topic="Escape characters"),
        blanks("Complete the code so it prints `10:30` using sep.", '''
            print("10", "30", ___=":")
        ''', ["sep", "end", "join", "split"], ["sep"], "`sep` sets what goes between the values.", expect="10:30", topic="sep and end"),
        error('''
            print("Total:", 5)
            print("Items: " + 3)
            print("Done")
        ''', 1, "Line 2 tries to join text and a number with `+`, which is a TypeError. Use a comma: `print(\"Items:\", 3)`.", raises="TypeError", topic="Joining text"),
        match([[r"\n", "New line"], [r"\t", "Tab"], [r"\\", "One backslash"], ['\\"', "A double quote"]], prompt="Match each escape sequence to what it prints.", topic="Escape characters"),
        arrange("Arrange the lines to print a boxed title.", ['print("+" + "-" * 6 + "+")', 'print("| Menu |")', 'print("+" + "-" * 6 + "+")'],
                "Top border, title, bottom border.", expect="+------+\n| Menu |\n+------+", topic="Repetition"),
        write("With **one** `print()` and `\\n`, print `Ready` and `Set` on two lines.", "Ready\nSet", r'''
            print("Ready\nSet")
        ''', "Put `\\n` between the two words inside the quotes.", topic="Escape characters"),
    ],
    tasks=[
        task("easy", "Hello, World!", "Write your first complete program. It prints:\n\n```\nHello, World!\nThis is my first program.\n```",
             requirements=["Two lines exactly."], constraints=FIRST, starter='"""hello.py: my first program."""\n',
             solution='"""hello.py: my first program."""\nprint("Hello, World!")\nprint("This is my first program.")', out="Hello, World!\nThis is my first program.",
             hints=["Keep the docstring; add two print lines below it.", "Check the comma and the full stops."]),
        task("easy", "Date with dashes", "Print today's date in the form `2026-12-17` by giving `print()` three values and `sep=\"-\"`.",
             requirements=["Three separate values.", "Use `sep`."], constraints=FIRST, starter="",
             solution='print("2026", "12", "17", sep="-")', out="2026-12-17", tests=[T("uses sep", "'sep' in _SOURCE", True, hidden=True)],
             hints=["print(\"2026\", \"12\", \"17\", sep=...)", "sep=\"-\""]),
        task("easy", "Loading…", "Use `end=` so two `print()` calls produce one line:\n\n```\nLoading...done\n```",
             requirements=["Two `print()` calls.", "Use `end=\"...\"` on the first."], constraints=FIRST, starter="",
             solution='print("Loading", end="...")\nprint("done")', out="Loading...done",
             tests=[T("two print() calls", "_calls('print')", 2, hidden=True), T("uses end", "'end' in _SOURCE", True, hidden=True)],
             hints=["`end` replaces the new line.", "print(\"Loading\", end=\"...\")"]),
        task("easy", "Two lines, one print", "Print these two lines using only **one** `print()` and the `\\n` escape:\n\n```\nLine 1\nLine 2\n```",
             requirements=["Exactly one `print()`."], constraints=FIRST, starter="",
             solution=r'print("Line 1\nLine 2")', out="Line 1\nLine 2", tests=[T("one print()", "_calls('print')", 1)],
             hints=["`\\n` inside the text starts a new line.", r'print("Line 1\nLine 2")']),
        task("easy", "Tab it", "Print a name label separated by a tab: `Name:`, a tab, then `Ana`.",
             requirements=["Use the `\\t` escape."], constraints=FIRST, starter="",
             solution=r'print("Name:\tAna")', out="Name:\tAna", hints=["`\\t` is a tab.", r'print("Name:\tAna")']),
        task("intermediate", "Windows path", "Print this Windows folder path exactly:\n\n```\nC:\\Users\\Ana\\Documents\n```",
             requirements=["Each backslash must appear once in the output."], constraints=FIRST, starter="",
             solution=r'print("C:\\Users\\Ana\\Documents")', out="C:\\Users\\Ana\\Documents",
             hints=["A single backslash starts an escape sequence.", "Write `\\\\` for each backslash."]),
        task("intermediate", "Banner", "Print this banner. Make the lines of `=` with `*` (repetition), not by typing them:\n\n```\n====================\n  MY FIRST PROGRAM\n====================\n```",
             requirements=["Use `\"=\" * 20`."], constraints=FIRST, starter="",
             solution='print("=" * 20)\nprint("  MY FIRST PROGRAM")\nprint("=" * 20)', out="====================\n  MY FIRST PROGRAM\n====================",
             tests=[T("uses repetition", "_quoted('=====')", False, hidden=True)], hints=["\"=\" * 20 makes 20 equals signs.", "The title starts with two spaces."]),
        task("intermediate", "Join the pieces", "Use `+` to join four strings into `Hello, World!`: `\"Hello\"`, `\", \"`, `\"World\"` and `\"!\"`.",
             requirements=["Join four strings with `+` inside one `print()`."], constraints=FIRST, starter="",
             solution='print("Hello" + ", " + "World" + "!")', out="Hello, World!",
             tests=[T("joins with +", "_quoted('Hello, World')", False, hidden=True), T("uses +", "_has('BinOp')", True, hidden=True)],
             hints=["`+` glues strings with nothing between them.", "print(\"Hello\" + \", \" + \"World\" + \"!\")"]),
        task("intermediate", "A short poem", "Print this poem with **one** `print()` and triple quotes:\n\n```\nRoses are red,\nPython is neat,\nprint() shows output,\nand that's pretty sweet.\n```",
             requirements=["One `print()` with a triple-quoted string."], constraints=FIRST, starter="",
             solution='print("""Roses are red,\nPython is neat,\nprint() shows output,\nand that\'s pretty sweet.""")',
             out="Roses are red,\nPython is neat,\nprint() shows output,\nand that's pretty sweet.", tests=[T("one print()", "_calls('print')", 1, hidden=True)],
             hints=["Triple quotes keep line breaks.", "Start with print(\"\"\" and end with \"\"\")."]),
        task("intermediate", "One value per line", "Print `red`, `green` and `blue` on three lines with **one** `print()` call, using `sep`.",
             requirements=["One `print()` with three values and a `sep`."], constraints=FIRST, starter="",
             solution=r'print("red", "green", "blue", sep="\n")', out="red\ngreen\nblue",
             tests=[T("one print()", "_calls('print')", 1, hidden=True)], hints=["sep can be any text, even a new line.", r'sep="\n"']),
        task("advanced", "Progress bar", "Print a progress bar showing 70%: 7 `#` signs and 3 `-` signs between square brackets:\n\n```\n[#######---] 70%\n```",
             requirements=["Build it with `*` and `+`."], constraints=FIRST, starter="",
             solution='print("[" + "#" * 7 + "-" * 3 + "] 70%")', out="[#######---] 70%",
             tests=[T("uses repetition", "_quoted('###')", False, hidden=True)], hints=["\"#\" * 7", "Join the pieces with +."]),
        task("advanced", "Café receipt", "Print this receipt. The dotted lines must be made with `\".\" * n`, and Python must add up the total:\n\n```\nCoffee ........ 3.5\nSandwich ...... 4.25\nCake .......... 2.0\nTotal: 9.75\n```\n\nEach item name plus its dots is 15 characters long.",
             requirements=["Use `\".\" * n` for the dots.", "Calculate 9.75 as 3.5 + 4.25 + 2.0."], constraints=FIRST, starter="",
             solution='print("Coffee " + "." * 8, 3.5)\nprint("Sandwich " + "." * 6, 4.25)\nprint("Cake " + "." * 10, 2.0)\nprint("Total:", 3.5 + 4.25 + 2.0)',
             out="Coffee ........ 3.5\nSandwich ...... 4.25\nCake .......... 2.0\nTotal: 9.75",
             tests=[T("dots by repetition", "_quoted('....')", False, hidden=True), T("Python adds it up", "_typed(9.75)", False, hidden=True)],
             hints=["\"Coffee \" is 7 characters, so it needs 8 dots.", "A comma between the dots and the price adds the space.", "print(\"Total:\", 3.5 + 4.25 + 2.0)"]),
        task("advanced", "Pyramid", "Print this pyramid with repetition. Each row is some spaces then some stars:\n\n```\n   *\n  ***\n *****\n*******\n```",
             requirements=["Use `\" \" * n + \"*\" * m` for each row."], constraints=FIRST, starter="",
             solution='print(" " * 3 + "*" * 1)\nprint(" " * 2 + "*" * 3)\nprint(" " * 1 + "*" * 5)\nprint(" " * 0 + "*" * 7)', out="   *\n  ***\n *****\n*******",
             tests=[T("uses repetition", "_quoted('***')", False, hidden=True)], hints=["Row 1: 3 spaces and 1 star.", "Each row has one space fewer and two stars more."]),
        task("debugging", "Fix: quotes inside quotes", "This program has a SyntaxError. Fix it so it prints:\n\n```\nShe said \"Python is fun\"\n```",
             requirements=["The output must include the double quotes."], constraints=FIRST,
             starter='print("She said "Python is fun"")\n', solution="print('She said \"Python is fun\"')", out='She said "Python is fun"',
             hints=["The second \" ends the text too early.", "Use single quotes outside, or escape the inner quotes with \\\"."]),
        task("debugging", "Fix: the date", "This program should print `2026-12-17`, but it prints `20261217`. Find the bug.",
             requirements=["Keep `sep=\"-\"`."], constraints=FIRST,
             starter='print("2026" "12" "17", sep="-")\n', solution='print("2026", "12", "17", sep="-")', out="2026-12-17",
             tests=[T("keeps sep", "'sep' in _SOURCE", True, hidden=True)], hints=["How many values does print() get here?", "Strings without commas between them are joined into one."]),
        task("real-world", "Business card", "Print a business card for a developer. The top and bottom borders are 30 `*` signs made with repetition:\n\n```\n******************************\n*  ANA GARCIA                *\n*  Python Developer          *\n*  ana@example.com           *\n******************************\n```",
             requirements=["Five lines exactly; each line is 30 characters.", "Borders made with `*`."], constraints=FIRST, starter='"""Prints a business card."""\n',
             solution='"""Prints a business card."""\n# Top border\nprint("*" * 30)\nprint("*  ANA GARCIA                *")\nprint("*  Python Developer          *")\nprint("*  ana@example.com           *")\n# Bottom border\nprint("*" * 30)',
             out="******************************\n*  ANA GARCIA                *\n*  Python Developer          *\n*  ana@example.com           *\n******************************",
             tests=[T("borders by repetition", "_quoted('*****')", False, hidden=True)], sample_lines=2,
             hints=["print(\"*\" * 30)", "Every middle line is 30 characters: count the spaces before the closing *.", "Python's `len(\"...\")` can count characters for you while you test."]),
    ],
    challenge=challenge("Advanced", "Framed title",
        "Print this framed title. Build every border and every run of spaces with `*` repetition; type only the title itself and the corner/side characters:\n\n```\n+------------------+\n|                  |\n|  PYTHON ACADEMY  |\n|                  |\n+------------------+\n```\n\nThe inside is 18 characters wide: 2 spaces, the 14-letter title, 2 spaces.",
        requirements=["Five lines exactly.", "No runs of dashes or spaces typed by hand."], constraints=FIRST, starter="",
        solution='print("+" + "-" * 18 + "+")\nprint("|" + " " * 18 + "|")\nprint("|" + " " * 2 + "PYTHON ACADEMY" + " " * 2 + "|")\nprint("|" + " " * 18 + "|")\nprint("+" + "-" * 18 + "+")',
        out="+------------------+\n|                  |\n|  PYTHON ACADEMY  |\n|                  |\n+------------------+",
        tests=[T("dashes by repetition", "_quoted('---')", False, hidden=True), T("spaces by repetition", "_quoted('   ')", False, hidden=True),
               T("uses + and *", "_has('BinOp')", True, hidden=True)],
        hints=["\"+\" + \"-\" * 18 + \"+\"", "\"|\" + \" \" * 18 + \"|\"", "The middle line: \"|\" + \" \" * 2 + \"PYTHON ACADEMY\" + \" \" * 2 + \"|\""]),
)

L8 = lesson(
    title="Running Python programs",
    minutes=45,
    objectives=[
        "Run Python in four ways: the interactive shell, a script file, an editor's Run button and a notebook.",
        "Explain how the interpreter runs a script from top to bottom and when it stops.",
        "Read a traceback to find an error's type, line and cause.",
        "Tell syntax errors from runtime errors and fix both.",
    ],
    intro=P("""
        Writing code is only half the job; you also need to run it and understand what happens when it runs. Sometimes it works first time. Often it stops with a red error message.

        In this lesson you'll learn the different ways to run Python, what the interpreter does step by step, and how to read error messages calmly, which is one of the most valuable skills a programmer has.
    """),
    definition=P("""
        **Running** (or **executing**) a program means the interpreter carries out its instructions.

        - The **interactive shell** (or **REPL**: Read, Evaluate, Print, Loop) runs one line at a time at a `>>>` prompt and shows each result immediately.
        - A **script** is a `.py` file run as a whole: `python3 my_script.py`.
        - A **traceback** is the error report Python prints when a program crashes: where it happened and what went wrong.
        - A **syntax error** is found *before* the program starts; a **runtime error** (an **exception**) happens *while* it runs.
    """),
    why=P("""
        - **Every program needs running.** You'll run code hundreds of times a day.
        - **Errors are normal.** Professional programmers see errors constantly; the skill is fixing them quickly.
        - **Choosing the right tool.** The shell is great for quick experiments, scripts for real programs, notebooks for data exploration.
        - **Automation.** Scripts run from the terminal can be scheduled to run by themselves, for example every night.
    """),
    how=P("""
        **1. The interactive shell.** Type `python3` (or `py`) in a terminal. At the `>>>` prompt, type `2 + 3` and press Enter: the shell shows `5` straight away. Type `exit()` to leave.

        **2. A script.** Save code in `report.py`, open a terminal in the same folder and type `python3 report.py`. The interpreter:

        - reads the whole file and checks the syntax. One syntax error and *nothing* runs;
        - then runs the instructions from the top, one by one;
        - stops at the end of the file, or at the first runtime error. Lines before the error have already run, so their output is still shown.

        **3. The Run button** in VS Code, PyCharm, Thonny or this academy's editor does the same as step 2 for you.

        **4. Notebooks** (Jupyter, Colab) run one cell at a time and show the last value of each cell automatically.

        Useful extras: `python3 -c "print(6 * 7)"` runs one line of code from the terminal; `python3 -m module_name` runs a module as a program (you've seen `python3 -m pip`).
    """),
    syntax=dict(
        code=D('''
            # In a terminal:
            #   python3 report.py          run a script
            #   python3                    start the interactive shell (>>>)
            #   python3 -c "print(42)"     run one line
            #   python3 -m pip --version   run a module as a program

            # Reading a traceback:
            # Traceback (most recent call last):
            #   File "report.py", line 3, in <module>
            #     print(10 / 0)
            # ZeroDivisionError: division by zero
        '''),
        notes=[
            "The **last line** of a traceback is the most important: the error type and a short explanation.",
            "The `File ..., line N` line tells you where it happened.",
            "Always fix the first error first: later errors are often caused by it.",
        ],
    ),
    explanation=[
        dict(heading="The shell versus a script", body=P("""
            In the shell, every expression you type is printed automatically: type `"Hi" * 2` and you see `'HiHi'` (with quotes, because the shell shows the value as Python would write it). In a script, nothing is shown unless you `print()` it, and `print` shows text without quotes. Copying shell examples into a script? Add `print()`.
        """)),
        dict(heading="Syntax errors: nothing runs", body=P("""
            Before running anything, Python reads the whole file. If one line breaks the grammar (a missing bracket or quote, a misspelled keyword, a bad indent), Python reports a `SyntaxError` (or `IndentationError`) and **no line runs at all**, not even the correct ones at the top.
        """)),
        dict(heading="Runtime errors: everything before still ran", body=P("""
            If the syntax is fine, Python starts running. When a line fails, for example dividing by zero, Python stops there and prints a traceback. Output from earlier lines stays on the screen. Common runtime errors:

            - `NameError`: a name Python doesn't know, often a typo such as `prnt`.
            - `TypeError`: an operation on the wrong kind of value, such as `"Age: " + 25`.
            - `ZeroDivisionError`: dividing by zero.
            - `ModuleNotFoundError`: importing a module that doesn't exist (or isn't installed).
        """)),
        dict(heading="Logic errors: no message at all", body=P("""
            The hardest bugs give no error. The program runs and prints a *wrong answer*, for example `2026 - 1991` written as `1991 - 2026`. Only testing your output against what you expect will catch them. That's why the exercises in this course check your output.
        """)),
        dict(heading="__name__ and the main program", body=P("""
            When you run a file directly, Python sets the special name `__name__` to `"__main__"`. When the file is imported by another file instead, `__name__` is the file's own name. In Module 9 you'll use this with `if __name__ == "__main__":` to write files that work both as programs and as modules.
        """)),
    ],
    examples=[
        example("Top to bottom", '''
            print("Step 1: start")
            print("Step 2: work")
            print("Step 3: finish")
        ''', "Step 1: start\nStep 2: work\nStep 3: finish", [
            "The interpreter runs this line first.",
            "Then this one.",
            "Then this one, and the program ends because there are no more lines.",
        ]),
        example("A script must print", '''
            7 * 6
            print(7 * 6)
        ''', "42", [
            "In the shell this would show 42; in a script the result is calculated and thrown away.",
            "`print` makes the result visible.",
        ], note="In the shell (>>>), typing `7 * 6` shows 42 right away."),
        example("A runtime error stops the program", '''
            print("Before the error")
            print(10 / 0)
            print("This line never runs")
        ''', "Before the error", [
            "Runs normally, so its output appears.",
            "Dividing by zero is impossible: Python stops here with `ZeroDivisionError: division by zero` and a traceback pointing at line 2.",
            "Never reached, because the program already stopped.",
        ], note="After the output, Python prints the traceback, ending in: ZeroDivisionError: division by zero"),
        example("The program's own name", '''
            print("This file is running as:", __name__)
        ''', "This file is running as: __main__", [
            "`__name__` is set to `__main__` when you run a file directly (rather than import it).",
        ]),
        example("A well-structured script", '''
            """report.py: prints a short daily report."""
            import sys

            # Main program
            print("Daily report")
            print("Python", sys.version_info.major, "is running this script.")
            print("Lines of output:", 3)
        ''', "Daily report\nPython 3 is running this script.\nLines of output: 3", [
            "The docstring says what the script does.",
            "Imports come next.",
            "A comment marks where the main program starts.",
            "The first line of output.",
            "Uses `sys` to show the running Python's major version.",
            "The last instruction; then the script ends and you're back at the terminal prompt.",
        ]),
    ],
    applications=[
        dict(title="Scheduled jobs", body="Servers run scripts automatically every night (with tools like cron) to back up data or send reports."),
        dict(title="Quick checks in the shell", body="Developers open the shell to test a calculation or try a function before putting it in a program."),
        dict(title="Data notebooks", body="Data scientists run notebook cells one by one, looking at results as they go."),
        dict(title="Reading crash reports", body="When a service crashes, engineers read the traceback in its log to find the failing line."),
    ],
    comparison=dict(
        title="Ways to run Python",
        intro="Each way suits a different job.",
        columns=["Way", "How", "Shows results automatically?", "Best for"],
        rows=[
            ["Interactive shell", "`python3`, then type at `>>>`", "Yes", "Quick experiments"],
            ["Script", "`python3 file.py`", "No: use `print()`", "Real programs, automation"],
            ["Editor Run button", "Click Run", "No: use `print()`", "Writing and testing programs"],
            ["Notebook", "Run a cell (Shift + Enter)", "Yes, the last value of each cell", "Data science and AI"],
            ["One-liner", "`python3 -c \"...\"`", "No", "Tiny commands in the terminal"],
        ],
    ),
    mistakes=[
        mistake("Typing `python3 file.py` inside the shell", '''
            >>> python3 report.py
        ''', "", "Commands such as `python3 report.py` go in the terminal, not after `>>>`. Type `exit()` first to leave the shell."),
        mistake("Running from the wrong folder", "", "", "`can't open file 'report.py': No such file or directory` means the terminal is in a different folder. Move there with `cd`, or give the full path."),
        mistake("Reading only the top of a traceback", "", "", "The last line says what went wrong; the `line N` above it says where. Start reading from the bottom."),
        mistake("Misspelling a name", '''
            prnt("Hello")
        ''', '''
            print("Hello")
        ''', "`NameError: name 'prnt' is not defined. Did you mean: 'print'?` Python even suggests the fix."),
    ],
    best=[
        "Save before you run; many \"my change didn't work\" problems are unsaved files.",
        "Run often, after small changes, so you know which change caused an error.",
        "Read tracebacks from the bottom: error type, then line number.",
        "Fix the first error, then run again.",
        "Check your output against what you expected, to catch logic errors.",
    ],
    summary=[
        "Run Python in the shell (`>>>`), as a script (`python3 file.py`), with a Run button, or in a notebook.",
        "Scripts run from top to bottom and only show what you `print()`.",
        "A syntax error stops anything from running; a runtime error stops the program at that line.",
        "A traceback's last line gives the error type; the line above it gives the line number.",
        "Logic errors give wrong answers without any message; test your output.",
    ],
    quiz=[
        choice("You type `python3 report.py` in a terminal. What happens?", ["Python runs the instructions in report.py from top to bottom", "Python opens report.py in an editor", "Python deletes report.py", "Nothing: you must use the Run button"], 0,
               "That command runs the script.",
               whys={1: "Editors open files; `python3` runs them.", 2: "Running never deletes the file.", 3: "The terminal command and the Run button both work."}, topic="Running scripts"),
        output('''
            print("A")
            print(1 / 0)
            print("B")
        ''', ["A", "A\nB", "B"], 0, "Line 1 runs, then line 2 raises ZeroDivisionError and the program stops before line 3.",
            whys={1: "The program stops at the error, so B is never printed.", 2: "A runs before the error and stays on screen."}, topic="Runtime errors"),
        output('''
            "Hello" * 2
            print("Done")
        ''', ["Done", "HelloHello\nDone", "'HelloHello'\nDone"], 0, "In a script, the first line's result isn't shown because it isn't printed.",
            whys={1: "Only the shell shows bare expressions automatically.", 2: "That's what the shell would show, not a script."}, topic="Shell vs script"),
        choice("A file has a syntax error on its last line. What runs?", ["Nothing: Python checks the whole file first", "Every line except the last", "Only the first line", "Everything; the error is ignored"], 0,
               "Syntax is checked before any line runs, so a syntax error anywhere means nothing runs.",
               whys={1: "That's how runtime errors behave, not syntax errors.", 2: "No line runs at all.", 3: "Python never ignores syntax errors."}, topic="Syntax vs runtime"),
        choice("Which part of a traceback tells you the kind of error?", ["The last line", "The first line, 'Traceback (most recent call last)'", "The file name", "There is none"], 0,
               "The last line names the error type, such as `ZeroDivisionError`, and explains it.",
               whys={1: "That line only says a traceback follows.", 2: "The file name says where, not what.", 3: "The last line always gives it."}, topic="Tracebacks"),
        blanks("Complete the terminal command that runs the script `game.py`.", '''
            ___ game.py
        ''', ["python3", "run", "print", "open"], ["python3"], "`python3 file.py` (or `py file.py` on Windows) runs a script.", topic="Running scripts"),
        error('''
            print("Start")
            prnt("Middle")
            print("End")
        ''', 1, "`prnt` is misspelled. Python stops with `NameError: name 'prnt' is not defined` after printing Start.", raises="NameError", topic="Runtime errors"),
        match([["SyntaxError", "Python can't understand the code; nothing runs"], ["NameError", "A name Python doesn't know"],
               ["ZeroDivisionError", "Dividing by zero"], ["TypeError", "An operation on the wrong kind of value"]], prompt="Match each error to its cause.", topic="Error types"),
        arrange("A script should print a header, a result, then a footer. Put the lines in order.", ['print("--- Result ---")', "print(6 * 7)", 'print("--- End ---")'],
                "Scripts run top to bottom, so the header line must come first.", expect="--- Result ---\n42\n--- End ---", distractors=["6 * 7"], topic="Order"),
        write("Write a script that prints the value of `__name__` with the label `Running as:`.", "Running as: __main__", '''
            print("Running as:", __name__)
        ''', "print(\"Running as:\", __name__): two underscores on each side.", topic="__name__"),
    ],
    tasks=[
        task("easy", "Running as main", "Print the special name `__name__` to see how your file is being run.",
             requirements=["Print `__name__`."], constraints=RUN, starter="", solution="print(__name__)", out="__main__",
             tests=[T("doesn't type it", "_quoted('__main__')", False, hidden=True)], hints=["Two underscores on each side.", "print(__name__)"]),
        task("easy", "Put them in order", "The lines are in the wrong order. Rearrange them so the program prints:\n\n```\nFirst\nSecond\nThird\n```",
             requirements=["Reorder the lines; don't change them."], constraints=RUN, starter='print("Third")\nprint("First")\nprint("Second")\n',
             solution='print("First")\nprint("Second")\nprint("Third")', out="First\nSecond\nThird", hints=["Python runs from top to bottom.", "First goes at the top."]),
        task("easy", "Make it visible", "This was typed into the shell, where it showed `Hello`. As a script it prints nothing. Fix it.",
             requirements=["Print `Hello`."], constraints=RUN, starter='"Hello"\n', solution='print("Hello")', out="Hello",
             hints=["Scripts only show what you print.", "print(\"Hello\")"]),
        task("easy", "The run command", "Print the terminal command that runs a script called `hello.py` on macOS or Linux:\n\n```\npython3 hello.py\n```",
             requirements=["Print the command as text."], constraints=RUN, starter="", solution='print("python3 hello.py")', out="python3 hello.py",
             hints=["It's just text here.", "print(\"python3 hello.py\")"]),
        task("easy", "Ways to run", "Print four ways to run Python:\n\n```\n1. Interactive shell\n2. Script file\n3. Run button\n4. Notebook\n```",
             requirements=["Four lines exactly."], constraints=RUN, starter="",
             solution='print("1. Interactive shell")\nprint("2. Script file")\nprint("3. Run button")\nprint("4. Notebook")',
             out="1. Interactive shell\n2. Script file\n3. Run button\n4. Notebook", hints=["One print per line.", "Check the numbering."]),
        task("intermediate", "Shell to script", "These lines worked in the shell, which showed every result. Turn them into a script that prints the same three results:\n\n```\n15\npypy\n3.5\n```",
             requirements=["Keep the three calculations."], constraints=RUN, starter='10 + 5\n"py" * 2\n7 / 2\n',
             solution='print(10 + 5)\nprint("py" * 2)\nprint(7 / 2)', out="15\npypy\n3.5",
             tests=[T("Python calculates", "_typed(15, 'pypy', 3.5)", False, hidden=True)], hints=["Wrap each line in print().", "print shows text without quotes."]),
        task("intermediate", "Fix: NameError", "This program prints `Start` and then crashes with `NameError`. Fix it so it prints:\n\n```\nStart\nDone\n```",
             requirements=["Fix the misspelled name."], constraints=RUN, starter='print("Start")\nprin("Done")\n',
             solution='print("Start")\nprint("Done")', out="Start\nDone", hints=["Read the traceback's last line.", "`prin` should be `print`."]),
        task("intermediate", "Fix: division by zero", "10 sweets are shared equally between 2 children, but the program divides by zero and crashes. Fix it to print:\n\n```\nEach child gets: 5.0\n```",
             requirements=["Divide 10 by the number of children."], constraints=RUN, starter='print("Each child gets:", 10 / 0)\n',
             solution='print("Each child gets:", 10 / 2)', out="Each child gets: 5.0", tests=[T("Python divides", "_typed(5.0, 5)", False, hidden=True)],
             hints=["ZeroDivisionError: dividing by zero is impossible.", "There are 2 children."]),
        task("intermediate", "Fix: TypeError", "This program crashes with `TypeError: can only concatenate str (not \"int\") to str`. Fix it to print:\n\n```\nAge: 25\n```",
             requirements=["Keep 25 as a number."], constraints=RUN, starter='print("Age: " + 25)\n', solution='print("Age:", 25)', out="Age: 25",
             tests=[T("25 stays a number", "_number(25)", True, hidden=True)], hints=["Text and numbers can't be joined with +.", "Use a comma instead."]),
        task("intermediate", "Finish the job", "This program prints `Start`, then stops with an error before the other lines. Fix line 2 so all three lines print:\n\n```\nStart\nMiddle 1\nEnd\n```",
             requirements=["Fix only line 2."], constraints=RUN, starter='print("Start")\nprint("Middle" + 1)\nprint("End")\n',
             solution='print("Start")\nprint("Middle", 1)\nprint("End")', out="Start\nMiddle 1\nEnd", hints=["A runtime error stops everything after it.", "Use a comma between the text and the number."]),
        task("advanced", "Traceback reader", "A colleague's program crashed with this traceback:\n\n```\nTraceback (most recent call last):\n  File \"sales.py\", line 7, in <module>\n    print(total / days)\nZeroDivisionError: division by zero\n```\n\nPrint a short diagnosis:\n\n```\nFile: sales.py\nLine: 7\nError: ZeroDivisionError\nCause: division by zero\n```",
             requirements=["Four lines exactly."], constraints=RUN, starter="",
             solution='print("File: sales.py")\nprint("Line:", 7)\nprint("Error: ZeroDivisionError")\nprint("Cause: division by zero")',
             out="File: sales.py\nLine: 7\nError: ZeroDivisionError\nCause: division by zero", hints=["The file and line are in the `File ...` line.", "The error type and cause are on the last line."]),
        task("advanced", "A proper script", "Write a well-structured script: a docstring first, then `import sys`, a comment, and the main code. It prints:\n\n```\nRunning as: __main__\nPython 3\n```\n\nThe values come from `__name__` and `sys.version_info.major`.",
             requirements=["Docstring first, then the import.", "At least one comment.", "No values typed by hand."], constraints=RUN, starter="",
             solution='"""A well-structured script."""\nimport sys\n\n# Main program\nprint("Running as:", __name__)\nprint("Python", sys.version_info.major)',
             out="Running as: __main__\nPython 3", out_src=["'Running as: ' + __name__", "'Python ' + str(sys.version_info.major)"],
             tests=[T("has a comment", "_comments() >= 1", True, hidden=True), T("imports sys", "_imports('sys')", True, hidden=True),
                    T("starts with a docstring", "isinstance(_tree().body[0], __import__('ast').Expr) and isinstance(_tree().body[0].value.value, str)", True, hidden=True)],
             hints=["The docstring is a triple-quoted string on line 1.", "print(\"Python\", sys.version_info.major)"]),
        task("advanced", "Three bugs", "This program has three bugs: a syntax error, a name error and a type error. Python shows only one at a time, so fix, run, repeat. When it works it prints:\n\n```\nReport\nItems: 4\nPrice: 2.5\n```",
             requirements=["Fix all three lines."], constraints=RUN, starter='print("Report"\nprnt("Items:", 4)\nprint("Price: " + 2.5)\n',
             solution='print("Report")\nprint("Items:", 4)\nprint("Price:", 2.5)', out="Report\nItems: 4\nPrice: 2.5",
             hints=["The syntax error comes first: a missing bracket.", "Then the misspelled print.", "Then text + number: use a comma."]),
        task("debugging", "Fix: incomplete sum", "This program stops with `SyntaxError: invalid syntax`. It should print `Total: 8`, the sum of 5 and 3.",
             requirements=["Complete the sum."], constraints=RUN, starter='print("Total:", 5 + )\n', solution='print("Total:", 5 + 3)', out="Total: 8",
             tests=[T("Python adds", "_typed(8)", False, hidden=True)], hints=["Something is missing after the +.", "5 + 3"]),
        task("debugging", "Fix: missing comma", "This program should print `Result: 2.5` (10 divided by 4) but has a syntax error. Fix it.",
             requirements=["Keep the division."], constraints=RUN, starter='print("Result:" 10 / 4)\n', solution='print("Result:", 10 / 4)', out="Result: 2.5",
             tests=[T("Python divides", "_typed(2.5)", False, hidden=True)], hints=["Values in print() are separated by commas.", "Add a comma after the label."]),
        task("real-world", "Nightly report", "A company runs a script every night that prints a log of its work. Write it. Python must calculate the success rate: (files processed - errors) / files processed × 100.\n\n```\n[START] Nightly report\nFiles processed: 120\nErrors found: 3\nSuccess rate: 97.5 %\n[END] Report finished\n```",
             requirements=["Five lines exactly.", "Calculate 97.5."], constraints=RUN, starter='"""nightly_report.py: runs every night at 02:00."""\n',
             solution='"""nightly_report.py: runs every night at 02:00."""\nprint("[START] Nightly report")\nprint("Files processed:", 120)\nprint("Errors found:", 3)\nprint("Success rate:", (120 - 3) / 120 * 100, "%")\nprint("[END] Report finished")',
             out="[START] Nightly report\nFiles processed: 120\nErrors found: 3\nSuccess rate: 97.5 %\n[END] Report finished",
             tests=[T("Python calculates", "_typed(97.5)", False, hidden=True)], sample_lines=2,
             hints=["Brackets make Python subtract first: (120 - 3) / 120 * 100.", "The % sign is a separate value after a comma."]),
    ],
    challenge=challenge("Expert", "Launch checklist",
        "This launch checklist program has **four** bugs: a syntax error, a name error, a type error and a logic error (a formula that gives the wrong answer without any message). Fix them all. The working program prints:\n\n```\n=== Launch checklist ===\nFuel: 100 %\nCrew: 3\nDistance to Moon: 384400 km\nTravel time at 5000 km/h: 76.88 hours\nStatus: GO\n========================\n```",
        requirements=["Seven lines exactly.", "Travel time = distance / speed, calculated by Python.", "The bottom border is made with `*`."], constraints=RUN,
        starter='print("=== Launch checklist ===")\nprint("Fuel:", 100, "%)\nprint("Crew: " + 3)\nprint("Distance to Moon:", 384400, "km")\nprint("Travel time at 5000 km/h:", 5000 / 384400, "hours")\nPrint("Status: GO")\nprint("=" * 24)\n',
        solution='print("=== Launch checklist ===")\nprint("Fuel:", 100, "%")\nprint("Crew:", 3)\nprint("Distance to Moon:", 384400, "km")\nprint("Travel time at 5000 km/h:", 384400 / 5000, "hours")\nprint("Status: GO")\nprint("=" * 24)',
        out="=== Launch checklist ===\nFuel: 100 %\nCrew: 3\nDistance to Moon: 384400 km\nTravel time at 5000 km/h: 76.88 hours\nStatus: GO\n========================",
        tests=[T("Python calculates the time", "_typed(76.88)", False, hidden=True), T("border by repetition", "_quoted('=====')", False, hidden=True)], sample_lines=2,
        hints=["Python reports the syntax error first: look for a quote that's never closed.", "Time = distance / speed: which number should be on top?", "`Print` with a capital P doesn't exist."]),
)

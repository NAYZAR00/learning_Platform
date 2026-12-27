"""Module 02, lessons 1-2: Python syntax and Comments."""
from lib import *

SYN = ["Use what you know so far: `print()`, text, numbers, maths, `import`, and the syntax from this lesson.",
       "Spelling, spaces and capital letters in the output must match exactly."]
COM = ["Use `print()`, text, numbers, maths and comments.",
       "Spelling, spaces and capital letters in the output must match exactly."]
LINES = "len([l for l in _SOURCE.splitlines() if l.strip()])"
IFS = "sum(type(n).__name__ == 'If' for n in __import__('ast').walk(_tree()))"
DOCSTRING = "bool(_tree().body) and type(_tree().body[0]).__name__ == 'Expr' and isinstance(getattr(_tree().body[0].value, 'value', None), str)"

L1 = lesson(
    title="Python syntax",
    minutes=45,
    objectives=[
        "Explain what syntax is and why Python is strict about it.",
        "Write statements one per line, and split long ones safely inside brackets.",
        "Use indentation correctly and recognise an `IndentationError`.",
        "Remember that Python is case-sensitive and know what keywords are.",
        "Read a `SyntaxError` message and find the line to fix.",
    ],
    intro=P("""
        Every language has rules. In English we put a full stop at the end of a sentence and a capital letter at the start. Python has rules too, and they are called its **syntax**.

        The good news: Python's rules are few and simple, which is one reason it's so popular with beginners. The less good news: the interpreter is strict. A missing quote or an extra space at the start of a line stops the whole program before it runs a single instruction.

        In this lesson you'll learn the handful of rules every Python program follows, and how to read the error messages Python gives you when a rule is broken.
    """),
    definition=P("""
        **Syntax** is the set of rules that decides how Python code must be written so the interpreter can understand it.

        - A **statement** is one complete instruction, such as `print("Hi")`. Python normally runs one statement per line, from top to bottom.
        - **Indentation** is the spaces at the start of a line. Python uses it to show which lines belong together in a **block**.
        - A **keyword** is a word Python reserves for itself, such as `if`, `for`, `True` and `import`. You can't use keywords as names.
        - A **SyntaxError** is the error Python gives when code breaks the rules. It's found before the program starts.
    """),
    why=P("""
        - **No syntax, no program.** If one line breaks the rules, nothing in the file runs, not even the lines above it.
        - **Readable by design.** Python's rules (one statement per line, meaningful indentation) force code to look tidy, so it's easier to read and share.
        - **Faster fixing.** Knowing the rules lets you read error messages and fix problems in seconds instead of guessing.
        - **Everything builds on it.** Every later topic, from loops to classes, uses these same rules.
    """),
    how=P("""
        When you run a file, Python works in two steps:

        - **Parsing.** It reads the whole file and checks the syntax. If a rule is broken, it stops with a `SyntaxError` (or `IndentationError`) and shows the line. Nothing has run yet.
        - **Running.** If the syntax is fine, it carries out the statements from top to bottom. Errors found now (such as using a name that doesn't exist) are **runtime errors**: the lines before them have already run.

        The main rules:

        - One statement per line. (A `;` can put two on one line, but it's rarely a good idea.)
        - A long statement can continue on the next line while a bracket `(` is still open.
        - Lines in the same block have the same indentation, usually 4 spaces. A line that ends with `:` starts a new block.
        - Capital letters matter: `print` works, `Print` doesn't.
    """),
    syntax=dict(
        code=D('''
            print("one statement per line")
            print("a"); print("b")              # two statements, rarely a good idea

            total = (1 + 2 + 3                  # a bracket is still open...
                     + 4 + 5)                   # ...so the statement continues

            if total > 10:                      # a line ending in : starts a block
                print("big")                    # indented 4 spaces: inside the block
            print("done")                       # back at the left: after the block
        '''),
        notes=[
            "Python reads top to bottom, one statement per line.",
            "Inside `()`, `[]` or `{}` you can break a line anywhere between values.",
            "Use 4 spaces for each level of indentation, and never mix tabs and spaces.",
            "Names and keywords are case-sensitive: `True` is a keyword, `true` isn't.",
        ],
    ),
    explanation=[
        dict(heading="Statements and lines", body=P("""
            A Python program is a list of statements. Python runs the first line, then the second, and so on. Blank lines are ignored, so you can use them to separate parts of your program, like paragraphs in a story.

            You may put two statements on one line with a semicolon: `print("a"); print("b")`. It works, but the style guide for Python (PEP 8) advises against it, because it hides statements from the reader.
        """)),
        dict(heading="Long lines", body=P("""
            Lines longer than about 79 characters are hard to read. While a bracket is open, Python knows the statement isn't finished, so you can continue on the next line:

            ```
            print("Total:",
                  10 + 20 + 30)
            ```

            You can also end a line with a backslash `\\` to continue it, but brackets are safer: a single space after the backslash breaks it.
        """)),
        dict(heading="Indentation and blocks", body=P("""
            Many languages use `{` and `}` to group lines. Python uses indentation. A line ending with a colon `:` (such as `if 10 > 5:`) introduces a **block**, and the indented lines below it belong to that block. The block ends when the indentation goes back.

            Indenting a line for no reason is an error too: `IndentationError: unexpected indent`. You'll use blocks a lot from Module 6 on; for now, remember that spaces at the start of a line mean something in Python.
        """)),
        dict(heading="Case sensitivity and keywords", body=P("""
            `print`, `Print` and `PRINT` are three different names to Python, and only the first one is the built-in function. The same goes for your own names later: `score` and `Score` are different.

            Python 3.12 has 35 **keywords**, such as `if`, `else`, `for`, `while`, `def`, `class`, `import`, `True`, `False` and `None`. They have special meanings, so you can't use them as names. The `keyword` module lists them: `keyword.kwlist`.
        """)),
        dict(heading="Reading a SyntaxError", body=P("""
            When the syntax is wrong, Python shows the file, the **line number**, the line itself, often a `^` pointing at the problem, and a short message such as `unterminated string literal` or `'(' was never closed`.

            Go to that line first. If it looks fine, check the line just **above** it: a bracket or quote opened there may be the real cause.
        """)),
    ],
    examples=[
        example("Top to bottom", '''
            print("Step 1: wake up")
            print("Step 2: drink water")
            print("Step 3: write Python")
        ''', "Step 1: wake up\nStep 2: drink water\nStep 3: write Python", [
            "The first statement runs first.",
            "Then the second, on its own line.",
            "Then the third. Order in the file is order on the screen.",
        ]),
        example("Capital letters matter", '''
            name = "Ana"
            Name = "Bo"
            print(name)
            print(Name)
        ''', "Ana\nBo", [
            "Stores the text \"Ana\" under the name `name`. (Variables are the next lesson's topic.)",
            "`Name` with a capital N is a completely different name.",
            "Shows the value of `name`.",
            "Shows the value of `Name`: a different value.",
        ], note="Python treats every capital letter as part of the name, so `name` and `Name` never get mixed up."),
        example("A long statement over several lines", '''
            total = (12 + 15 + 9
                     + 22 + 30)
            print("Cups sold:", total)
        ''', "Cups sold: 88", [
            "The bracket opens and isn't closed on this line, so the statement continues.",
            "The rest of the sum. The bracket closes here, ending the statement.",
            "Shows the label and the total.",
        ]),
        example("Python's keywords", '''
            import keyword
            print(len(keyword.kwlist))
            print(keyword.iskeyword("for"))
            print(keyword.iskeyword("score"))
        ''', "35\nTrue\nFalse", [
            "Loads the `keyword` module, which knows Python's reserved words.",
            "`keyword.kwlist` is the list of keywords and `len()` counts them: 35 in Python 3.12.",
            "`for` is a keyword, so this shows `True`.",
            "`score` is not, so it's free to use as a name.",
        ]),
        example("Indentation makes a block", '''
            if 10 > 5:
                print("Ten is bigger than five")
                print("This line is in the block too")
            print("This line always runs")
        ''', "Ten is bigger than five\nThis line is in the block too\nThis line always runs", [
            "The colon starts a block: the indented lines below run only if `10 > 5` is true.",
            "Indented 4 spaces: inside the block.",
            "Same indentation: still inside the block.",
            "Back at the left edge: after the block, so it always runs.",
        ], note="You'll study `if` properly in Module 6. Here it just shows how indentation groups lines."),
    ],
    applications=[
        dict(title="Team projects", body="Python's strict layout means code written by different people looks the same, so teams can read each other's work quickly."),
        dict(title="Automatic checking", body="Editors and tools such as linters check syntax as you type and underline mistakes before you even run the program."),
        dict(title="Data science notebooks", body="Long calculations are split over several lines inside brackets to keep notebooks readable."),
        dict(title="Configuration scripts", body="Short scripts that set up servers rely on clean one-statement-per-line code so mistakes are easy to spot."),
    ],
    comparison=dict(
        title="Syntax error, indentation error or runtime error?",
        intro="Python's errors come at different moments. Knowing which kind you have tells you where to look.",
        columns=["Error", "When it happens", "Example", "Do earlier lines run?"],
        rows=[
            ["`SyntaxError`", "While Python reads the file", "`print(\"Hi)`", "No, nothing runs"],
            ["`IndentationError`", "While Python reads the file", "A line indented for no reason", "No, nothing runs"],
            ["`NameError`", "While running", "`Print(\"Hi\")`", "Yes, lines above it ran"],
            ["`TypeError`", "While running", "`\"Age: \" + 5`", "Yes, lines above it ran"],
        ],
    ),
    mistakes=[
        mistake("A capital letter in print", '''
            Print("Hello")
        ''', '''
            print("Hello")
        ''', "`Print` isn't defined: `NameError: name 'Print' is not defined`. Python's names are case-sensitive."),
        mistake("An unexpected indent", '''
            print("one")
              print("two")
        ''', '''
            print("one")
            print("two")
        ''', "Spaces at the start of a line mean \"this belongs to a block\". With no block to belong to, it's an `IndentationError`."),
        mistake("A bracket left open", '''
            print("Total:", (10 + 20)
            print("Done")
        ''', '''
            print("Total:", (10 + 20))
            print("Done")
        ''', "Python keeps reading the next line as part of the first statement, then gets confused. The error may point at line 2, but the fix is on line 1."),
        mistake("Splitting a line outside brackets", '''
            total = 10 + 20
                + 30
        ''', '''
            total = (10 + 20
                     + 30)
        ''', "With no open bracket, the first line is a complete statement, and the indented `+ 30` is an `IndentationError`. Wrap long expressions in brackets."),
    ],
    best=[
        "Write one statement per line; avoid semicolons.",
        "Indent with 4 spaces. Set your editor to insert spaces when you press Tab.",
        "Keep lines under about 79 characters; split longer ones inside brackets.",
        "Use blank lines to separate the parts of a program.",
        "When you see an error, read the line number and message before changing anything.",
    ],
    summary=[
        "Syntax is the set of rules for writing Python code.",
        "Python runs statements top to bottom, one per line.",
        "Indentation groups lines into blocks; unexpected spaces cause an `IndentationError`.",
        "Python is case-sensitive and has 35 keywords you can't use as names.",
        "A `SyntaxError` stops the program before anything runs; check the reported line and the one above it.",
    ],
    quiz=[
        choice("What is Python's **syntax**?", ["The rules for how Python code must be written", "The output a program shows", "The speed of a program", "A list of Python's errors"], 0,
               "Syntax is the grammar of a programming language.",
               whys={1: "Output is what the program prints.", 2: "Syntax isn't about speed.", 3: "Errors happen when the syntax rules are broken; they aren't the rules."}, topic="What syntax is"),
        output('''
            print("A"); print("B")
        ''', ["A\nB", "A B", "AB"], 0, "A semicolon separates two statements; each `print()` ends with a new line.",
            whys={1: "These are two separate print() calls, each on its own line.", 2: "Each print() ends with a new line."}, topic="Statements and lines"),
        output('''
            if 2 > 3:
                print("inside")
            print("outside")
        ''', ["outside", "inside\noutside", "inside"], 0, "2 > 3 is false, so the indented block is skipped. The last line isn't indented, so it always runs.",
            whys={1: "The block only runs when the condition is true, and 2 > 3 is false.", 2: "The unindented line is outside the block, so it runs."}, topic="Indentation"),
        choice("Which name can you **not** use for your own values?", ["for", "four", "For_me", "score"], 0,
               "`for` is a keyword; the others are ordinary names.",
               whys={1: "`four` isn't a keyword.", 2: "Keywords are case-sensitive, and `For_me` isn't one.", 3: "`score` is free to use."}, topic="Keywords"),
        error('''
            print("Start")
            Print("Hello")
            print("End")
        ''', 1, "Line 2 uses `Print` with a capital P, which doesn't exist: `NameError`. Python is case-sensitive.", raises="NameError", topic="Case sensitivity"),
        error('''
            print("one")
                print("two")
            print("three")
        ''', 1, "Line 2 is indented for no reason, so Python stops with `IndentationError: unexpected indent` before running anything.", raises="IndentationError", topic="Indentation"),
        blanks("Complete the code so it prints `True`: `while` is a keyword.", '''
            import keyword
            print(keyword.___("while"))
        ''', ["iskeyword", "kwlist", "keyword", "is_key"], ["iskeyword"], "`keyword.iskeyword(word)` answers True or False.", expect="True", topic="Keywords"),
        match([["SyntaxError", "The code breaks Python's rules"], ["IndentationError", "Spaces at the start of a line are wrong"], ["NameError", "A name Python doesn't know"], ["Statement", "One complete instruction"]],
              prompt="Match each word to its meaning.", topic="Errors"),
        arrange("Arrange the lines so the program prints `15`.", ["total = (1 + 2 + 3", "         + 4 + 5)", "print(total)"],
                "The sum starts with an open bracket, continues on the next line, and is printed last.", expect="15", topic="Long lines"),
        write("Write **one line** of code that prints `Hello` and then `World` on two lines, using two `print()` calls separated by a semicolon.", "Hello\nWorld", '''
            print("Hello"); print("World")
        ''', "`print(\"Hello\"); print(\"World\")`", topic="Statements and lines"),
    ],
    tasks=[
        task("easy", "Ready, set, go", "Print three lines, one statement per line:\n\n```\nReady\nSet\nGo!\n```",
             requirements=["Three `print()` statements, one per line."], constraints=SYN, starter="",
             solution='print("Ready")\nprint("Set")\nprint("Go!")', out="Ready\nSet\nGo!", tests=[T("three statements", "_calls('print')", 3, hidden=True)],
             hints=["One print() per line.", "Check the exclamation mark on the last line."]),
        task("easy", "Count the keywords", "Use the `keyword` module to print how many keywords Python has. Don't type the number: let Python count `keyword.kwlist`.",
             requirements=["`import keyword`.", "Use `len(keyword.kwlist)`."], constraints=SYN, starter="",
             solution='import keyword\nprint(len(keyword.kwlist))', out="35", tests=[T("Python counts", "_typed(35)", False, hidden=True)],
             hints=["import keyword", "print(len(keyword.kwlist))"]),
        task("easy", "Keyword or not?", "Use `keyword.iskeyword()` to check two words, printing the answer for `class` and then for `python`:\n\n```\nTrue\nFalse\n```",
             requirements=["Call `keyword.iskeyword()` twice."], constraints=SYN, starter="import keyword\n",
             solution='import keyword\nprint(keyword.iskeyword("class"))\nprint(keyword.iskeyword("python"))', out="True\nFalse",
             tests=[T("asks Python twice", "_calls('iskeyword')", 2, hidden=True)], hints=["keyword.iskeyword(\"class\") gives True or False.", "Print each answer."]),
        task("easy", "Two statements, one line", "Write **one line of code** that prints `Hello` and `World` on two lines, using two `print()` calls and a semicolon.",
             requirements=["Exactly one line of code.", "Two `print()` calls."], constraints=SYN, starter="",
             solution='print("Hello"); print("World")', out="Hello\nWorld",
             tests=[T("one line of code", LINES, 1), T("two print() calls", "_calls('print')", 2, hidden=True)],
             hints=["A semicolon separates two statements.", "print(\"Hello\"); print(\"World\")"]),
        task("easy", "A sum over two lines", "Print the sum of 1, 2, 3, 4, 5 and 6, writing the `print(...)` statement over **two lines** (break it inside the brackets). Let Python add them up.",
             requirements=["The statement spans two lines.", "Python calculates 21."], constraints=SYN, starter="",
             solution='print(1 + 2 + 3\n      + 4 + 5 + 6)', out="21",
             tests=[T("two lines", LINES + " >= 2", True), T("Python adds it up", "_typed(21)", False, hidden=True)],
             hints=["While a bracket is open, the statement continues on the next line.", "print(1 + 2 + 3\n      + 4 + 5 + 6)"]),
        task("intermediate", "An indented block", "Write an `if 3 > 2:` block containing two indented `print()` lines, then one line that isn't indented:\n\n```\nThree is bigger\nIndentation matters\nDone\n```",
             requirements=["Use `if 3 > 2:` and indent the block with 4 spaces.", "The last print is outside the block."], constraints=SYN, starter="",
             solution='if 3 > 2:\n    print("Three is bigger")\n    print("Indentation matters")\nprint("Done")', out="Three is bigger\nIndentation matters\nDone",
             tests=[T("uses an if block", IFS, 1, hidden=True)], hints=["The line `if 3 > 2:` ends with a colon.", "Indent the two block lines by 4 spaces; leave the last one at the left."]),
        task("intermediate", "The skipped block", "Write an `if 2 > 3:` block that would print `You won't see this`, followed by an unindented line that prints `Only this line shows`. Run it and notice which line appears.",
             requirements=["The block's `print()` must be in your code.", "Only one line is printed."], constraints=SYN, starter="",
             solution='if 2 > 3:\n    print("You won\'t see this")\nprint("Only this line shows")', out="Only this line shows",
             tests=[T("uses an if block", IFS, 1, hidden=True), T("the hidden line is in the code", "_quoted(\"You won't see this\")", True, hidden=True)],
             hints=["2 > 3 is false, so the block is skipped.", "Use double quotes around text with an apostrophe."]),
        task("intermediate", "Weekly coffee total", "A café sold 12, 15, 9, 22, 30, 18 and 11 cups of coffee this week. Print the total, writing the sum over **at least three lines** inside the brackets of `print()`.",
             requirements=["The statement spans three or more lines.", "Python adds up the numbers."], constraints=SYN, starter="",
             solution='print(12 + 15\n      + 9 + 22\n      + 30 + 18 + 11)', out="117",
             tests=[T("three or more lines", LINES + " >= 3", True), T("Python adds it up", "_typed(117)", False, hidden=True)],
             hints=["Open the bracket, and break the line after a `+`.", "Keep the bracket open until the last number."]),
        task("intermediate", "Keyword checker", "Print, one per line, whether each of these words is a keyword: `if`, `else`, `print`, `True`.\n\n```\nTrue\nTrue\nFalse\nTrue\n```",
             requirements=["Use `keyword.iskeyword()` for each word."], constraints=SYN, starter="import keyword\n",
             solution='import keyword\nprint(keyword.iskeyword("if"))\nprint(keyword.iskeyword("else"))\nprint(keyword.iskeyword("print"))\nprint(keyword.iskeyword("True"))',
             out="True\nTrue\nFalse\nTrue", tests=[T("asks Python four times", "_calls('iskeyword')", 4, hidden=True)],
             hints=["`print` is a function in Python 3, not a keyword.", "`True` with a capital T is a keyword."]),
        task("intermediate", "Backslash continuation", "Print the sum of 100, 200 and 300, continuing the line with a backslash `\\` at the end of the first line.",
             requirements=["The first line ends with a backslash.", "Python adds up the numbers."], constraints=SYN, starter="",
             solution='print(100 + 200 \\\n      + 300)', out="600",
             tests=[T("ends a line with a backslash", "_SOURCE.count(chr(92) + chr(10)) >= 1", True), T("Python adds it up", "_typed(600)", False, hidden=True)],
             hints=["Nothing, not even a space, may follow the backslash.", "print(100 + 200 \\\n      + 300)"]),
        task("advanced", "Two blocks", "Write two `if` blocks, one after the other: the first prints `10 is bigger than 3` when `10 > 3`; the second prints `3 is bigger than 10` when `3 > 10`. Finish with an unindented `Checked both`.\n\n```\n10 is bigger than 3\nChecked both\n```",
             requirements=["Two separate `if` blocks.", "The final line is outside both blocks."], constraints=SYN, starter="",
             solution='if 10 > 3:\n    print("10 is bigger than 3")\nif 3 > 10:\n    print("3 is bigger than 10")\nprint("Checked both")', out="10 is bigger than 3\nChecked both",
             tests=[T("two if blocks", IFS, 2, hidden=True), T("both messages are in the code", "_quoted('3 is bigger than 10')", True, hidden=True)],
             hints=["Each block starts with `if ...:` at the left edge.", "The second block is skipped, but its line must still be in your code."]),
        task("advanced", "Hard and soft keywords", "Python also has **soft keywords**, which are only special in certain places. Print four lines: the number of keywords, the number of soft keywords (`keyword.softkwlist`), whether `match` is a keyword, and whether it's a soft keyword (`keyword.issoftkeyword`).\n\n```\n35\n4\nFalse\nTrue\n```",
             requirements=["Let Python count and check everything."], constraints=SYN, starter="import keyword\n",
             solution='import keyword\nprint(len(keyword.kwlist))\nprint(len(keyword.softkwlist))\nprint(keyword.iskeyword("match"))\nprint(keyword.issoftkeyword("match"))',
             out="35\n4\nFalse\nTrue", tests=[T("Python counts", "_typed(35, 4)", False, hidden=True)],
             hints=["len(keyword.softkwlist)", "keyword.issoftkeyword(\"match\")"]),
        task("advanced", "Untangle the code", "This program works, but it crams three statements onto one line. Rewrite it with one statement per line and **no semicolons**, keeping the output:\n\n```\nSum: 55\nAverage: 5.5\nDone\n```",
             requirements=["No semicolons.", "Three `print()` lines.", "Python still calculates both numbers."], constraints=SYN,
             starter='print("Sum:", 1+2+3+4+5+6+7+8+9+10);print("Average:", (1+2+3+4+5+6+7+8+9+10)/10);print("Done")\n',
             solution='print("Sum:", 1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 + 10)\nprint("Average:", (1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 + 10) / 10)\nprint("Done")',
             out="Sum: 55\nAverage: 5.5\nDone", tests=[T("no semicolons", "';' in _SOURCE", False), T("Python calculates", "_typed(55, 5.5)", False, hidden=True)],
             hints=["Put each statement on its own line.", "Spaces around `+` make sums easier to read."]),
        task("debugging", "Fix: capital letters", "This program stops with a `NameError`. Fix it so it prints:\n\n```\nHello\nWorld\n```",
             requirements=["Keep both lines."], constraints=SYN, starter='Print("Hello")\nprint("World")\n',
             solution='print("Hello")\nprint("World")', out="Hello\nWorld", hints=["Read the error: which name is unknown?", "Python is case-sensitive."]),
        task("debugging", "Fix: unexpected indent", "This program stops with an `IndentationError` before printing anything. Fix it so it prints three lines:\n\n```\nLine 1\nLine 2\nLine 3\n```",
             requirements=["Keep all three statements."], constraints=SYN, starter='print("Line 1")\n    print("Line 2")\nprint("Line 3")\n',
             solution='print("Line 1")\nprint("Line 2")\nprint("Line 3")', out="Line 1\nLine 2\nLine 3",
             hints=["There's no block here, so no line should be indented.", "Remove the spaces before the second print."]),
        task("real-world", "Server status board", "A small script shows the status of a website's servers. Print this board. The `=` lines are made with repetition, and the number of users is the sum of 640, 512 and 368 (one per region), written over two lines inside brackets:\n\n```\n============\nSTATUS BOARD\n============\nWeb server: OK\nDatabase: OK\nUsers online: 1520\n```",
             requirements=["Six lines exactly.", "Borders with `\"=\" * 12`.", "The user total is calculated over two lines."], constraints=SYN, starter="",
             solution='print("=" * 12)\nprint("STATUS BOARD")\nprint("=" * 12)\nprint("Web server: OK")\nprint("Database: OK")\nprint("Users online:",\n      640 + 512 + 368)',
             out="============\nSTATUS BOARD\n============\nWeb server: OK\nDatabase: OK\nUsers online: 1520", sample_lines=2,
             tests=[T("borders by repetition", "_quoted('====')", False, hidden=True), T("Python adds the users", "_typed(1520)", False, hidden=True),
                    T("seven or more lines of code", LINES + " >= 7", True, hidden=True)],
             hints=["\"=\" * 12 makes the border.", "Break the last print() after the comma: print(\"Users online:\",\\n      640 + 512 + 368)"]),
    ],
    challenge=challenge("Beginner", "Syntax doctor",
        "This program has four syntax mistakes. Fix every one so it prints:\n\n```\nPython syntax check\nCase matters\nNo extra spaces\nAll fixed!\n```",
        requirements=["Four lines exactly.", "Keep four `print()` statements."], constraints=SYN,
        starter='print("Python syntax check)\nPrint("Case matters")\n  print("No extra spaces")\nprint("All fixed!"\n',
        solution='print("Python syntax check")\nprint("Case matters")\nprint("No extra spaces")\nprint("All fixed!")',
        out="Python syntax check\nCase matters\nNo extra spaces\nAll fixed!", tests=[T("four statements", "_calls('print')", 4, hidden=True)],
        hints=["Python reports one syntax error at a time: fix it, run again.", "Look for a missing quote, a missing bracket, a capital letter and extra spaces."]),
)

L2 = lesson(
    title="Comments",
    minutes=40,
    objectives=[
        "Write full-line comments, inline comments and block comments.",
        "Write a docstring at the top of a file and read it with `__doc__`.",
        "Comment out code to switch it off while testing.",
        "Tell a helpful comment from a useless one.",
    ],
    intro=P("""
        Code tells the computer **what** to do. Comments tell people **why**.

        Six months from now you will open a program you wrote and wonder what on earth `print(240 * 7.5 / 100)` was for. A short comment such as `# fuel used: litres per 100 km` saves that headache, for you and for everyone else who reads your code.

        In this lesson you'll learn every kind of comment Python has, how programmers use them to switch code on and off, and what makes a comment genuinely useful.
    """),
    definition=P("""
        A **comment** is text in your code that Python ignores. It starts with a hash sign `#` and runs to the end of the line.

        - A **full-line comment** takes a whole line: `# Work out the total`.
        - An **inline comment** sits after code on the same line: `print(60 * 24)  # minutes in a day`.
        - A **block comment** is several full-line comments in a row, explaining something bigger.
        - A **docstring** is a string in triple quotes at the very top of a file (and later, of functions and classes). It describes what the file does, and Python keeps it in `__doc__`.
    """),
    why=P("""
        - **Code is read far more often than it's written.** Comments make it quicker to understand.
        - **They record decisions.** "Why 7.5?" is answered by `# the car uses 7.5 litres per 100 km`.
        - **Testing.** Commenting out a line switches it off without deleting it.
        - **Teamwork and tools.** Docstrings feed help pages and documentation tools; `TODO` comments mark unfinished work that editors can list.
    """),
    how=P("""
        When Python reads a line, it stops paying attention at a `#` that isn't inside quotes. Everything after it is skipped.

        - `#` inside a string is just a character: `print("#1")` prints `#1`.
        - Python doesn't have a special multi-line comment. Use several `#` lines.
        - A triple-quoted string on its own line isn't run as code either, but it isn't a comment: Python creates it and throws it away. At the top of a file it becomes the docstring.
        - Comments don't slow your program down: Python skips them while reading the file.
    """),
    syntax=dict(
        code=D('''
            """report.py: prints the monthly sales report."""   # docstring: first line of the file

            # A full-line comment explains the next part.
            print(1200 + 950)  # an inline comment: two spaces, #, one space

            # A block comment is several lines.
            # Use it for longer explanations.
            # print("switched off")   <- commented-out code
        '''),
        notes=[
            "Put a space after `#`: `# like this`.",
            "Inline comments: at least two spaces before the `#`.",
            "The docstring is the first statement in the file, in triple quotes.",
            "Most editors comment out the selected lines with Ctrl + / (Cmd + / on a Mac).",
        ],
    ),
    explanation=[
        dict(heading="Full-line and inline comments", body=P("""
            A full-line comment usually describes the code **below** it. An inline comment explains one line, and should be short. PEP 8, Python's style guide, asks for at least two spaces before the `#` of an inline comment and one space after it.
        """)),
        dict(heading="Block comments", body=P("""
            For a longer explanation, use several comment lines in a row, each starting with `#`. Keep them at the same indentation as the code they describe. Use them for the tricky parts of a program, not for every line.
        """)),
        dict(heading="Docstrings", body=P("""
            The first statement of a file can be a string in triple quotes. It's called the **docstring**, and it should say what the file is for. Python stores it in the variable `__doc__`, and tools such as `help()` and documentation generators read it. You'll write docstrings for functions in Module 9.
        """)),
        dict(heading="Commenting out code", body=P("""
            Putting `#` in front of a line of code switches it off. Programmers do this all the time while testing: to stop a line that crashes, to try an alternative, or to keep a debugging `print()` for later. Remember to clean up: old commented-out code left in a finished program confuses readers.
        """)),
        dict(heading="Good comments and bad comments", body=P("""
            A good comment explains **why**, or something the code can't say by itself:

            - Good: `print(240 * 7.5 / 100)  # fuel in litres: 7.5 l per 100 km`
            - Useless: `print(2 + 2)  # print 2 plus 2` (it just repeats the code)
            - Harmful: a comment that is out of date and says something the code no longer does.

            `# TODO:` marks something still to do; many editors list all TODOs for you.
        """)),
    ],
    examples=[
        example("Full-line and inline comments", '''
            # Work out the area of a room
            print(4 * 5)  # length times width, in square metres
        ''', "20", [
            "A full-line comment: Python ignores the whole line.",
            "The code runs; everything from `#` onwards is ignored.",
        ]),
        example("Switching a line off", '''
            print("This runs")
            # print("This is switched off")
            print("This runs too")
        ''', "This runs\nThis runs too", [
            "Runs normally.",
            "Commented out: Python skips it, so nothing is printed.",
            "Runs normally.",
        ]),
        example("# inside text", '''
            print("Use # for comments")  # this part is a comment
            print("#1 fan of Python")
        ''', "Use # for comments\n#1 fan of Python", [
            "The first `#` is inside quotes, so it's part of the text; the second starts a comment.",
            "A `#` inside a string is just a character.",
        ]),
        example("A docstring and a block comment", '''
            """area.py: works out the area of a rectangle."""

            # Measurements are in metres.
            # Change them to try other rooms.
            print("Area:", 3 * 4)
        ''', "Area: 12", [
            "The docstring: the first statement says what the file does.",
            "A block comment, line 1.",
            "A block comment, line 2.",
            "The only line that prints.",
        ]),
        example("Reading your own docstring", '''
            """tools.py: small helpers for the course."""
            print(__doc__)
        ''', "tools.py: small helpers for the course.", [
            "Python stores this first string as the file's docstring.",
            "`__doc__` holds the docstring, so the program prints its own description.",
        ]),
    ],
    applications=[
        dict(title="Open-source projects", body="Large projects such as NumPy have docstrings for every file and function; they are turned automatically into the documentation websites you read."),
        dict(title="Debugging", body="Developers comment out lines to find which one causes a problem, then switch them back on."),
        dict(title="Code reviews", body="Teams read each other's code before it's accepted; comments explaining tricky decisions make reviews faster."),
        dict(title="Task tracking", body="`# TODO` and `# FIXME` comments mark unfinished work, and editors such as VS Code can list them all."),
    ],
    comparison=dict(
        title="Comments, docstrings and strings",
        intro="These look similar but behave differently.",
        columns=["Kind", "Looks like", "What Python does", "Use it for"],
        rows=[
            ["Comment", "`# text`", "Ignores it completely", "Explaining code to people"],
            ["Inline comment", "`code  # text`", "Runs the code, ignores the rest", "A short note about one line"],
            ["Docstring", "`\"\"\"text\"\"\"` as the first statement", "Stores it in `__doc__`", "Describing a file (later: functions)"],
            ["String in code", "`print(\"#1\")`", "Uses it as a value", "Text your program shows or uses"],
        ],
    ),
    mistakes=[
        mistake("Forgetting the #", '''
            Show a greeting
            print("Hello")
        ''', '''
            # Show a greeting
            print("Hello")
        ''', "Without `#`, Python tries to run the sentence as code: `SyntaxError: invalid syntax`."),
        mistake("Comments that repeat the code", '''
            print(60 * 24)  # print 60 times 24
        ''', '''
            print(60 * 24)  # minutes in a day
        ''', "The first comment adds nothing. Say what the number means, not what the operator does."),
        mistake("Commenting out the wrong part", '''
            print("Total:", 5 + 5)  # print("Bonus:", 10)
        ''', '''
            print("Total:", 5 + 5)
            print("Bonus:", 10)
        ''', "Code after `#` on the same line never runs. Put each statement on its own line."),
        mistake("Using // or /* */ for comments", '''
            // calculate the total
            print(10 + 20)
        ''', '''
            # calculate the total
            print(10 + 20)
        ''', "`//` and `/* */` are comments in other languages. In Python, `//` is floor division, so this is a SyntaxError."),
    ],
    best=[
        "Explain why, not what: the code already says what.",
        "Start every file with a one-line docstring.",
        "Keep comments short and up to date; delete wrong ones.",
        "Write `# ` with a space, and two spaces before inline comments.",
        "Remove commented-out code before you share or submit a finished program.",
    ],
    summary=[
        "A comment starts with `#` and runs to the end of the line; Python ignores it.",
        "Comments can be full-line, inline or block comments.",
        "A docstring is a triple-quoted string at the top of a file, stored in `__doc__`.",
        "`#` inside quotes is ordinary text.",
        "Good comments explain why; commenting out code switches it off for testing.",
    ],
    quiz=[
        choice("What does Python do with a comment?", ["Ignores it", "Prints it", "Runs it as code", "Saves it in a file"], 0,
               "Comments are for people; Python skips them.",
               whys={1: "Only print() shows text.", 2: "That's exactly what a comment prevents.", 3: "Comments aren't saved anywhere special."}, topic="What comments are"),
        output('''
            print("A")
            # print("B")
            print("C")
        ''', ["A\nC", "A\nB\nC", "A"], 0, "The middle line is commented out, so only A and C are printed.",
            whys={1: "Line 2 starts with #, so it doesn't run.", 2: "Commenting out one line doesn't stop the rest."}, topic="Commenting out code"),
        output('''
            print("Price: #5")  # sale price
        ''', ["Price: #5", "Price:", "Price: #5  # sale price"], 0, "The first `#` is inside quotes, so it's text; the second starts the comment.",
            whys={1: "A # inside quotes is part of the text.", 2: "The comment after the code isn't printed."}, topic="# inside strings"),
        choice("Which comment is most useful?", ["`# 7.5 litres per 100 km: our car's fuel use`", "`# multiply`", "`# this is a comment`", "`# print the number`"], 0,
               "It explains where the number comes from, which the code can't say.",
               whys={1: "The code already shows the multiplication.", 2: "It says nothing about the code.", 3: "It repeats what print() obviously does."}, topic="Good comments"),
        error('''
            # Greeting program
            print("Hello")
            This line explains the next one
            print("Bye")
        ''', 2, "Line 3 is an explanation without `#`, so Python tries to run it: `SyntaxError`.", raises="SyntaxError", topic="Writing comments"),
        blanks("Complete the code so the first line is a comment.", '''
            ___ say hello
            print("hi")
        ''', ["#", "//", "--", "/*"], ["#"], "Python comments start with `#`.", expect="hi", topic="Writing comments"),
        output('''
            """notes.py: my notes."""
            print(__doc__)
        ''', ["notes.py: my notes.", "Nothing is printed", "__doc__"], 0, "The first string in the file is the docstring, and `__doc__` holds it.",
            whys={1: "print(__doc__) shows the docstring.", 2: "Without quotes, __doc__ is a name whose value is printed."}, topic="Docstrings"),
        match([["# text", "A full-line comment"], ["code  # text", "An inline comment"], ['"""text""" at the top', "A docstring"], ["# TODO", "Work still to do"]],
              prompt="Match each piece of code to what it is.", topic="Kinds of comments"),
        arrange("Arrange the lines into a tidy program that prints `Area: 12`.", ['"""area.py: room area."""', "# Sizes in metres", 'print("Area:", 3 * 4)'],
                "Docstring first, then the comment, then the code it explains.", expect="Area: 12", topic="Docstrings"),
        write("Write a program whose first line is a comment and which then prints `Commented!`.", "Commented!", '''
            # This program shows a message
            print("Commented!")
        ''', "Start with `#`, then a new line with `print()`.", topic="Writing comments"),
    ],
    tasks=[
        task("easy", "Your first comment", "Write a comment on the first line, then print:\n\n```\nComments help people\n```",
             requirements=["At least one comment."], constraints=COM, starter="",
             solution='# Show why comments matter\nprint("Comments help people")', out="Comments help people",
             tests=[T("has a comment", "_comments() >= 1", True)], hints=["A comment starts with #.", "Then print() on the next line."]),
        task("easy", "Minutes in a day", "Print the number of minutes in a day (60 × 24), with an **inline comment** explaining the number.",
             requirements=["One `print()` with an inline comment.", "Python calculates 1440."], constraints=COM, starter="",
             solution='print(60 * 24)  # minutes in a day', out="1440",
             tests=[T("has a comment", "_comments() >= 1", True), T("Python calculates", "_typed(1440)", False, hidden=True)],
             hints=["Put `  # ...` after the code on the same line.", "print(60 * 24)  # minutes in a day"]),
        task("easy", "Switch it off", "Comment out the middle line (don't delete it) so the program prints only:\n\n```\nLine A\nLine C\n```",
             requirements=["Keep the middle line, commented out."], constraints=COM, starter='print("Line A")\nprint("Line B")\nprint("Line C")\n',
             solution='print("Line A")\n# print("Line B")\nprint("Line C")', out="Line A\nLine C",
             tests=[T("Line B is commented out", "'Line B' in _comment_text()", True)], hints=["Put # at the start of the line.", "# print(\"Line B\")"]),
        task("easy", "Hashes in text", "Print these two lines. The `#` signs are part of the text:\n\n```\nRoom #12\n#python\n```",
             requirements=["Two lines exactly."], constraints=COM, starter="",
             solution='print("Room #12")\nprint("#python")', out="Room #12\n#python",
             hints=["A # inside quotes is just a character.", "print(\"#python\")"]),
        task("easy", "Docstring first", "Start the file with the docstring `\"\"\"greet.py: says hello.\"\"\"`, then print `Hello!`.",
             requirements=["The first statement is a docstring."], constraints=COM, starter="",
             solution='"""greet.py: says hello."""\nprint("Hello!")', out="Hello!", tests=[T("starts with a docstring", DOCSTRING, True)],
             hints=["Triple quotes: \"\"\"...\"\"\"", "The docstring must be the first line of code."]),
        task("intermediate", "Explain the steps", "Print these three lines, with a comment above each `print()` explaining it. Let Python calculate every number:\n\n```\nSeconds in an hour: 3600\nSeconds in a day: 86400\nSeconds in a week: 604800\n```",
             requirements=["At least three comments.", "Python calculates every number."], constraints=COM, starter="",
             solution='# 60 seconds in a minute, 60 minutes in an hour\nprint("Seconds in an hour:", 60 * 60)\n# 24 hours in a day\nprint("Seconds in a day:", 60 * 60 * 24)\n# 7 days in a week\nprint("Seconds in a week:", 60 * 60 * 24 * 7)',
             out="Seconds in an hour: 3600\nSeconds in a day: 86400\nSeconds in a week: 604800",
             tests=[T("three comments", "_comments() >= 3", True), T("Python calculates", "_typed(3600, 86400, 604800)", False, hidden=True)],
             hints=["60 * 60 is an hour.", "Multiply by 24, then by 7."]),
        task("intermediate", "Print your own docstring", "Write the docstring `\"\"\"notes.py: practice with comments.\"\"\"` and print it using `__doc__` (don't type the text twice).",
             requirements=["A docstring first.", "Print it with `print(__doc__)`."], constraints=COM, starter="",
             solution='"""notes.py: practice with comments."""\nprint(__doc__)', out="notes.py: practice with comments.",
             tests=[T("starts with a docstring", DOCSTRING, True, hidden=True), T("uses __doc__", "'__doc__' in _SOURCE", True)],
             hints=["Python keeps the docstring in __doc__.", "print(__doc__)"]),
        task("intermediate", "Comment out the crash", "This program crashes on its second line. Comment that line out (don't delete it) so the rest runs:\n\n```\nStart\nEnd\n```",
             requirements=["Keep the crashing line as a comment."], constraints=COM, starter='print("Start")\nprint(10 / 0)\nprint("End")\n',
             solution='print("Start")\n# print(10 / 0)\nprint("End")', out="Start\nEnd",
             tests=[T("the crash is commented out", "'10 / 0' in _comment_text()", True)], hints=["Dividing by zero is the crash.", "Put # in front of it."]),
        task("intermediate", "Leave TODOs", "Write a program with at least two `# TODO:` comments describing features to add later, and print:\n\n```\nVersion 1 works\n```",
             requirements=["Two or more `TODO` comments."], constraints=COM, starter="",
             solution='# TODO: ask for the user\'s name\n# TODO: add a goodbye message\nprint("Version 1 works")', out="Version 1 works",
             tests=[T("two TODO comments", "_comment_text().count('TODO') >= 2", True)], hints=["# TODO: ...", "Write each TODO on its own line."]),
        task("intermediate", "A block comment", "Four friends share a 24-euro pizza. Write a block comment of **at least three lines** explaining the calculation, then print:\n\n```\nEach person pays: 6.0\n```",
             requirements=["Three or more comment lines.", "Python calculates 24 / 4."], constraints=COM, starter="",
             solution='# The pizza costs 24 euros.\n# Four friends share it equally,\n# so each pays the price divided by 4.\nprint("Each person pays:", 24 / 4)', out="Each person pays: 6.0",
             tests=[T("three comments", "_comments() >= 3", True), T("Python calculates", "_typed(6.0, 6)", False, hidden=True)],
             hints=["Each comment line starts with #.", "24 / 4 gives 6.0."]),
        task("advanced", "Self-documenting budget", "Write a monthly budget program with a docstring and **at least four comments**. Python adds up the total:\n\n```\nRent: 900\nFood: 350\nTransport: 120\nTotal: 1370\n```",
             requirements=["A docstring first.", "Four or more comments.", "Python calculates the total."], constraints=COM, starter="",
             solution='"""budget.py: my monthly spending."""\n# Housing\nprint("Rent:", 900)\n# Groceries and eating out\nprint("Food:", 350)\n# Bus pass\nprint("Transport:", 120)\n# Everything added up\nprint("Total:", 900 + 350 + 120)',
             out="Rent: 900\nFood: 350\nTransport: 120\nTotal: 1370", sample_lines=2,
             tests=[T("starts with a docstring", DOCSTRING, True, hidden=True), T("four comments", "_comments() >= 4", True, hidden=True), T("Python adds it up", "_typed(1370)", False, hidden=True)],
             hints=["Start with \"\"\"budget.py: ...\"\"\"", "print(\"Total:\", 900 + 350 + 120)"]),
        task("advanced", "Another module's docstring", "Modules have docstrings too. Import `math` and print its docstring with `print(math.__doc__)`. On our code runner it prints:\n\n```\nThis module provides access to the mathematical functions\ndefined by the C standard.\n```",
             requirements=["Use `math.__doc__`; don't type the text."], constraints=COM, starter="",
             solution='import math\nprint(math.__doc__)', out="This module provides access to the mathematical functions\ndefined by the C standard.",
             out_src=["__import__('math').__doc__.split(chr(10))[0]", "__import__('math').__doc__.split(chr(10))[1]"],
             tests=[T("uses math.__doc__", "'__doc__' in _SOURCE", True, hidden=True), T("doesn't type the text", "_quoted('C standard')", False, hidden=True)],
             hints=["import math", "print(math.__doc__)"]),
        task("advanced", "Comment the trip", "This program works but has no explanations. Add a docstring and **at least four comments** without changing its output:\n\n```\nDistance: 240 km\nTime: 3.0 hours\nFuel: 18.0 litres\n```",
             requirements=["Same output.", "A docstring and four or more comments."], constraints=COM,
             starter='print("Distance:", 240, "km")\nprint("Time:", 240 / 80, "hours")\nprint("Fuel:", 240 * 7.5 / 100, "litres")\n',
             solution='"""trip.py: a quick road trip calculator."""\n# The trip is 240 km long.\nprint("Distance:", 240, "km")\n# We drive at 80 km per hour on average.\nprint("Time:", 240 / 80, "hours")\n# The car uses 7.5 litres per 100 km.\n# Fuel = distance x 7.5 / 100\nprint("Fuel:", 240 * 7.5 / 100, "litres")',
             out="Distance: 240 km\nTime: 3.0 hours\nFuel: 18.0 litres",
             tests=[T("starts with a docstring", DOCSTRING, True), T("four comments", "_comments() >= 4", True, hidden=True)],
             hints=["Explain where 80 and 7.5 come from.", "The docstring goes first, above everything."]),
        task("debugging", "Fix: missing #", "This program stops with a `SyntaxError`. Fix it so it prints `Hello`, keeping the explanation as a comment.",
             requirements=["Keep the explanation as a comment."], constraints=COM, starter='Prints a greeting\nprint("Hello")\n',
             solution='# Prints a greeting\nprint("Hello")', out="Hello", tests=[T("keeps the explanation", "'greeting' in _comment_text()", True, hidden=True)],
             hints=["The first line isn't code.", "Comments start with #."]),
        task("debugging", "Fix: the hidden statement", "This program should print two lines, but the second statement is accidentally inside a comment. Fix it:\n\n```\nTotal: 10\nBonus: 10\n```",
             requirements=["Two `print()` statements, each on its own line."], constraints=COM, starter='print("Total:", 5 + 5)  # print("Bonus:", 10)\n',
             solution='print("Total:", 5 + 5)\nprint("Bonus:", 10)', out="Total: 10\nBonus: 10",
             hints=["Everything after # is ignored.", "Move the second print() onto its own line."]),
        task("real-world", "Pancake recipe script", "A cooking blog's script scales a pancake recipe. Per person it uses 50 g flour, 125 ml milk and 1 egg. Write it for 4 people with a docstring and comments, letting Python calculate the amounts:\n\n```\nPancakes for 4\nFlour: 200 g\nMilk: 500 ml\nEggs: 4\n```",
             requirements=["A docstring and at least two comments.", "Python calculates every amount."], constraints=COM, starter="",
             solution='"""pancakes.py: scales the pancake recipe."""\n# Amounts per person: 50 g flour, 125 ml milk, 1 egg\nprint("Pancakes for 4")\n# Multiply each amount by 4 people\nprint("Flour:", 50 * 4, "g")\nprint("Milk:", 125 * 4, "ml")\nprint("Eggs:", 1 * 4)',
             out="Pancakes for 4\nFlour: 200 g\nMilk: 500 ml\nEggs: 4", sample_lines=2,
             tests=[T("starts with a docstring", DOCSTRING, True, hidden=True), T("two comments", "_comments() >= 2", True, hidden=True), T("Python calculates", "_typed(200, 500)", False, hidden=True)],
             hints=["print(\"Flour:\", 50 * 4, \"g\")", "Comments can explain where 50 and 125 come from."]),
    ],
    challenge=challenge("Easy", "Documented converter",
        "Write a temperature converter from scratch. It needs a docstring, at least three comments including one **inline** comment, and Python must calculate each result with `°F = °C × 9 / 5 + 32`:\n\n```\n0 C = 32.0 F\n100 C = 212.0 F\n25 C = 77.0 F\n```",
        requirements=["A docstring first.", "Three or more comments, one of them inline.", "Python calculates each result."], constraints=COM, starter="",
        solution='"""convert.py: Celsius to Fahrenheit."""\n# Formula: F = C x 9 / 5 + 32\nprint(0, "C =", 0 * 9 / 5 + 32, "F")  # freezing point\n# Boiling point of water\nprint(100, "C =", 100 * 9 / 5 + 32, "F")\nprint(25, "C =", 25 * 9 / 5 + 32, "F")',
        out="0 C = 32.0 F\n100 C = 212.0 F\n25 C = 77.0 F",
        tests=[T("starts with a docstring", DOCSTRING, True, hidden=True), T("three comments", "_comments() >= 3", True, hidden=True),
               T("an inline comment", "any(l.split('#')[0].strip() and '#' in l for l in _SOURCE.splitlines() if not l.strip().startswith('#'))", True, hidden=True),
               T("Python calculates", "_typed(212, 77, 212.0, 77.0)", False, hidden=True)],
        hints=["print(0, \"C =\", 0 * 9 / 5 + 32, \"F\")", "An inline comment goes after code on the same line.", "Two spaces, then # and the comment."]),
)

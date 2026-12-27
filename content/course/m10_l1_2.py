"""Module 10, lessons 1-2: Syntax errors and Runtime errors."""
from lib import *

ERR = ["Use what you know so far, up to this lesson's error handling.",
       "Spelling, spaces and capital letters in the output must match exactly.",
       "Function names must match exactly: the tests call them."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]


def defines(*names):
    """Hidden test: these functions are defined with def."""
    return " and ".join(f"any(type(n).__name__ == 'FunctionDef' and n.name == '{n}' for n in __import__('ast').walk(_tree()))" for n in names)


L1 = lesson(
    title="Syntax errors",
    minutes=35,
    objectives=[
        "Explain what a syntax error is and when Python finds it.",
        "Read a SyntaxError message and find the line it points to.",
        "Recognise the most common syntax mistakes.",
        "Fix IndentationError problems.",
        "Fix several syntax errors in one program, one at a time.",
    ],
    intro=P("""
        Every programmer sees error messages every day. They aren't a sign you're bad at programming; they're Python telling you exactly what it couldn't understand.

        This module is about errors: finding them, handling them and even raising your own. It starts with the first kind you meet: **syntax errors**, where the code isn't valid Python at all.
    """),
    definition=P("""
        A **syntax error** is code that breaks Python's grammar rules: a missing colon, an unclosed bracket, a missing quote, a keyword used as a name.

        Python checks the **whole file before running any of it**. If it finds a syntax error, nothing runs, not even the lines before the mistake:

        ```
          File "main.py", line 2
            if x > 3
                    ^
        SyntaxError: expected ':'
        ```
    """),
    why=P("""
        - **They stop everything**: one missing colon means none of your program runs.
        - **They're the easiest to fix**: Python tells you the line and usually what's missing.
        - **Reading the message well** saves a lot of guessing.
    """),
    how=P("""
        A syntax error message has three parts:

        1. **Where**: the file and line number;
        2. **The code**, with a `^` under the spot where Python got confused;
        3. **What**: the error type (`SyntaxError` or `IndentationError`) and a short description.

        The mistake is usually **on that line or just before it**. An unclosed bracket, for example, is reported where the bracket was opened.

        Fix the first error, run again, and repeat: Python reports one syntax error at a time.
    """),
    syntax=dict(
        code=D('''
            score = 72
            if score >= 50:
                print("Pass")
            print(f"Score: {score}")
        '''),
        notes=[
            "A normal assignment.",
            "if needs a colon at the end.",
            "The block is indented four spaces.",
            "Brackets, quotes and braces all close.",
        ],
    ),
    explanation=[
        dict(heading="What a syntax error is", body=P("""
            Python reads your code like a strict grammar checker. If a line doesn't follow the rules, it refuses to start:

            ```
            print("Start")
            print("Hi"
            ```

            Even `Start` isn't printed: the file is checked before anything runs.
        """)),
        dict(heading="Reading the error message", body=P("""
            ```
              File "main.py", line 4
                print("total", total
                     ^
            SyntaxError: '(' was never closed
            ```

            - **line 4**: where to look;
            - the `^` points at the opening bracket;
            - the message says what's wrong.

            Modern Python messages are very specific: `expected ':'`, `unterminated string literal`, `invalid syntax. Maybe you meant '==' or ':=' instead of '='?`.
        """)),
        dict(heading="Common syntax errors", body=P("""
            | Mistake | Example | Message |
            |---|---|---|
            | Missing colon | `if x > 3` | `expected ':'` |
            | Unclosed bracket | `print("hi"` | `'(' was never closed` |
            | Missing quote | `print("hi)` | `unterminated string literal` |
            | `=` instead of `==` | `if x = 5:` | `invalid syntax. Maybe you meant '=='...` |
            | Keyword as a name | `class = "9B"` | `invalid syntax` |
            | Mismatched brackets | `[1, 2)` | `closing parenthesis ')' does not match opening parenthesis '['` |
        """)),
        dict(heading="Indentation errors", body=P("""
            Indentation is part of Python's grammar, so mistakes are `IndentationError` (a kind of syntax error):

            ```
            for n in range(3):
            print(n)
            ```

            ```
            IndentationError: expected an indented block after 'for' statement on line 1
            ```

            Other forms: `unexpected indent` (a line indented for no reason) and `unindent does not match any outer indentation level` (inconsistent spaces).
        """)),
        dict(heading="Fixing syntax errors", body=P("""
            1. Go to the line in the message (and the line before it).
            2. Look where the `^` points.
            3. Fix that one thing and run again.
            4. Repeat until it runs.

            Editors help: they colour strings and brackets, so an unclosed quote often turns the rest of the file one colour.
        """)),
    ],
    examples=[
        example("Colons after headers", '''
            temperature = 31
            if temperature > 30:
                print("Hot")
            for day in ["Mon", "Tue"]:
                print(day)
        ''', "Hot\nMon\nTue", [
            "A plain assignment needs no colon.",
            "if ... ends with a colon.",
            "Indented block.",
            "for ... ends with a colon.",
            "Indented block.",
        ]),
        example("Brackets that close", '''
            prices = [2.5, 4.0, 1.25]
            total = sum(prices)
            print("Total:", round(total, 2))
            print({"items": len(prices)})
        ''', "Total: 7.75\n{'items': 3}", [
            "Square brackets open and close.",
            "Round brackets around the argument.",
            "Nested brackets: each one closes.",
            "Braces inside round brackets.",
        ]),
        example("Quotes that match", '''
            name = "Ana"
            print('She said "hi"')
            print(f"Welcome, {name}!")
            print("It's sunny")
        ''', "She said \"hi\"\nWelcome, Ana!\nIt's sunny", [
            "Double quotes at both ends.",
            "Single quotes can hold double ones.",
            "The f-string's braces close too.",
            "Double quotes can hold an apostrophe.",
        ]),
        example("Comparing with ==", '''
            answer = 42
            if answer == 42:
                print("Correct")
            guess = answer
            print(guess)
        ''', "Correct\n42", [
            "= stores a value.",
            "== compares two values.",
            "Runs when they're equal.",
            "= again: assignment.",
            "Prints it.",
        ]),
        example("Consistent indentation", '''
            def report(marks):
                for mark in marks:
                    if mark >= 50:
                        print(mark, "pass")
                    else:
                        print(mark, "fail")

            report([72, 41])
        ''', "72 pass\n41 fail", [
            "Level 0: the def line.",
            "Level 1: four spaces.",
            "Level 2: eight spaces.",
            "Level 3: twelve spaces.",
            "else lines up with its if.",
            "Its block is level 3 again.",
            "Back to level 0.",
        ]),
    ],
    applications=[
        dict(title="Every program", body="Syntax errors are the first check on any code you write."),
        dict(title="Copying code", body="Pasted code often loses indentation or quotes."),
        dict(title="Code review", body="Reading error messages carefully saves teammates' time."),
        dict(title="Editors", body="Colour highlighting and bracket matching spot many syntax errors as you type."),
    ],
    comparison=dict(
        title="Syntax errors versus other errors",
        intro="When does Python complain?",
        columns=["", "Syntax error", "Runtime error", "Logical error"],
        rows=[
            ["Found", "before running", "while running", "never (wrong answer)"],
            ["Any code runs?", "no", "yes, until the error", "yes, all of it"],
            ["Message", "SyntaxError", "e.g. ZeroDivisionError", "none"],
            ["Next lesson", "this one", "lesson 2", "lesson 3"],
        ],
    ),
    mistakes=[
        mistake("Looking only at the reported line", '''
            names = ["Ana", "Ben"
            print(names)
        ''', '''
            names = ["Ana", "Ben"]
            print(names)
        ''', "The bracket opened on line 1 is the real problem."),
        mistake("Fixing everything at once", '''
            # changing many lines before running again
        ''', '''
            # fix one error, run, then fix the next
        ''', "Python reports one syntax error at a time; follow it."),
        mistake("Mixing tabs and spaces", '''
            if ok:
            \tprint("tab")
                print("spaces")
        ''', '''
            if ok:
                print("spaces")
                print("spaces")
        ''', "Use four spaces everywhere."),
        mistake("Smart quotes from documents", '''
            print(“Hello”)
        ''', '''
            print("Hello")
        ''', "Curly quotes from word processors aren't Python quotes."),
    ],
    best=[
        "Read the whole message: line, caret and description.",
        "Check the line before the reported one too.",
        "Fix one error at a time and run again.",
        "Indent with four spaces, never tabs.",
        "Type brackets and quotes in pairs.",
    ],
    summary=[
        "Syntax errors are code that isn't valid Python.",
        "They're found before anything runs.",
        "The message gives the line, a caret and a description.",
        "IndentationError is a kind of syntax error.",
        "Fix them one at a time.",
    ],
    quiz=[
        error('''
            x = 5
            if x > 3
                print("big")
        ''', 1, "The if line needs a colon.", raises="SyntaxError", topic="Common syntax errors"),
        error('''
            total = 4 + 5
            print("total", total
            print("done")
        ''', 1, "The bracket opened on line 2 never closes.", raises="SyntaxError", topic="Reading the error message"),
        output('''
            print("A")
            if 2 > 1:
                print("B")
        ''', ["A\nB", "A", "SyntaxError"], 0, "This code is valid, so it all runs.",
            whys={1: "2 > 1 is True.", 2: "There's nothing wrong with it."}, topic="Fixing syntax errors"),
        choice("A file has a syntax error on line 10. What happens to lines 1 to 9?", ["None of them run", "They run, then the error appears", "Only print lines run", "Python skips line 10"], 0,
               "The whole file is checked before any of it runs.",
               whys={1: "That's a runtime error.", 2: "Nothing runs at all.", 3: "Python never skips broken lines."}, topic="What a syntax error is"),
        choice("Which message means a block is missing its indentation?", ["IndentationError: expected an indented block", "SyntaxError: expected ':'", "NameError: name 'x' is not defined", "SyntaxError: unterminated string literal"], 0,
               "IndentationError is about the spaces at the start of lines.",
               whys={1: "That's a missing colon.", 2: "That's a runtime error.", 3: "That's a missing quote."}, topic="Indentation errors"),
        error('''
            for n in range(3):
            print(n)
        ''', 1, "The loop body isn't indented.", raises="IndentationError", topic="Indentation errors"),
        blanks("Fix the code so it prints `even`.", '''
            n = 4
            if n % 2 ___ 0___
                print("even")
        ''', ["==", ":", "=", ";"], ["==", ":"], "Compare with == and end the header with a colon.", expect="even", topic="Common syntax errors"),
        match([["expected ':'", "A header line is missing its colon"], ["'(' was never closed", "A bracket isn't closed"], ["unterminated string literal", "A quote is missing"], ["expected an indented block", "A block isn't indented"]],
              prompt="Match each message to its cause.", topic="Reading the error message"),
        arrange("Arrange the lines into a valid program that prints `ok`.", ["status = 200", "if status == 200:", '    print("ok")'],
                "Assign, then the if with its colon, then the indented block.", expect="ok", topic="Fixing syntax errors"),
        write("This line has a syntax error: `print(\"Hello, world)`. Write the fixed version.", "Hello, world", '''
            print("Hello, world")
        ''', "Close the string with a quote before the bracket.", topic="Common syntax errors"),
    ],
    tasks=[
        task("easy", "Missing colon", "Fix the syntax error so the program prints:\n\n```\nyes\n```",
             requirements=["Keep the if."], constraints=ERR, starter='if 5 > 3\n    print("yes")\n',
             solution='if 5 > 3:\n    print("yes")', out="yes", hints=["Look at the end of the if line.", "Headers end with a colon."]),
        task("easy", "Unclosed bracket", "Fix the syntax error so the program prints:\n\n```\ntotal: 9\n```",
             requirements=["Keep both brackets in the print."], constraints=ERR, starter='print("total:", (4 + 5)\n',
             solution='print("total:", (4 + 5))', out="total: 9", hints=["Count the opening and closing brackets.", "print( needs its own )."]),
        task("easy", "Missing quote", "Fix the syntax error so the program prints:\n\n```\nHello\n```",
             requirements=["Keep the print."], constraints=ERR, starter='print("Hello)\n',
             solution='print("Hello")', out="Hello", hints=["Strings need a quote at both ends.", "Put \" before the )."]),
        task("easy", "Indent the loop", "Fix the IndentationError so the program prints:\n\n```\n1\n2\n3\n```",
             requirements=["Keep the for loop."], constraints=ERR, starter="for n in range(1, 4):\nprint(n)\n",
             solution="for n in range(1, 4):\n    print(n)", out="1\n2\n3", hints=["The loop body must be indented.", "Four spaces before print."]),
        task("easy", "Compare, don't assign", "Fix the syntax error so the program prints:\n\n```\nfive\n```",
             requirements=["Keep the if."], constraints=ERR, starter='x = 5\nif x = 5:\n    print("five")\n',
             solution='x = 5\nif x == 5:\n    print("five")', out="five", hints=["= stores, == compares.", "if x == 5:"]),
        task("intermediate", "Fix the function", "This function has two syntax errors. Fix them so it prints:\n\n```\nHi, Ana!\nHi, Ben!\n```",
             requirements=["Keep the function and both calls."], constraints=ERR, starter='def greet(name)\n    print(f"Hi, {name}!"\n\ngreet("Ana")\ngreet("Ben")\n',
             solution='def greet(name):\n    print(f"Hi, {name}!")\n\ngreet("Ana")\ngreet("Ben")', out="Hi, Ana!\nHi, Ben!",
             tests=[T("function", "output_of(greet, 'Cy')", "Hi, Cy!", hidden=True)], hints=["Fix the first error, then run again.", "def lines need a colon; print needs its ) back."]),
        task("intermediate", "Three mistakes", "This program has three syntax errors. Fix them so it works for any name and age:\n\n```\nName: Ana\nAge: 14\nAna will be 15 next year\n```",
             requirements=["Keep the input prompts."], constraints=ERR + INP, starter='name = input("Name: ")\nage = int(input("Age: ")\nnext = age + 1\nprint(f"{name} will be {next} next year)\nif next > 100\n    print("Wow!")\n', stdin="Ana\n14\n",
             solution='name = input("Name: ")\nage = int(input("Age: "))\nnext = age + 1\nprint(f"{name} will be {next} next year")\nif next > 100:\n    print("Wow!")', out="Name: Ana\nAge: 14\nAna will be 15 next year", sample_lines=2,
             tests=[T("old", "run_program('Bo\\n100\\n')", "Name: Bo\nAge: 100\nBo will be 101 next year\nWow!", hidden=True)], hints=["Line 2 is missing a bracket.", "Check the quotes on line 4 and the colon on line 5."]),
        task("intermediate", "Mismatched brackets", "Fix the brackets so the program prints:\n\n```\n[1, 2, 3]\n{'a': 1}\n(4, 5)\n```",
             requirements=["Keep a list, a dictionary and a tuple."], constraints=ERR, starter="nums = [1, 2, 3)\nletters = {\"a\": 1]\npair = (4, 5}\nprint(nums)\nprint(letters)\nprint(pair)\n",
             solution='nums = [1, 2, 3]\nletters = {"a": 1}\npair = (4, 5)\nprint(nums)\nprint(letters)\nprint(pair)', out="[1, 2, 3]\n{'a': 1}\n(4, 5)",
             tests=[T("types", "[type(nums).__name__, type(letters).__name__, type(pair).__name__]", ["list", "dict", "tuple"], hidden=True)], hints=["Each closing bracket must match its opening one.", "[ ], { }, ( )."]),
        task("intermediate", "Keyword as a name", "`class` is a Python keyword, so it can't be a variable name. Rename the variable to `form` so the program prints:\n\n```\nAna is in 9B\n```",
             requirements=["Use the name form."], constraints=ERR, starter='class = "9B"\nprint("Ana is in", class)\n',
             solution='form = "9B"\nprint("Ana is in", form)', out="Ana is in 9B", tests=[T("form", "'form' in _assigned()", True, hidden=True)], hints=["Keywords like class, for and if are reserved.", "Rename it in both places."]),
        task("intermediate", "Fix the elif chain", "Fix the syntax errors in this grade program:\n\n```\nMark: 65\nB\n```",
             requirements=["Keep the chain of conditions."], constraints=ERR + INP, starter='mark = int(input("Mark: "))\nif mark >= 70:\n    print("A")\nelse if mark >= 60\n    print("B")\nelse:\n    print("C")\n', stdin="65\n",
             solution='mark = int(input("Mark: "))\nif mark >= 70:\n    print("A")\nelif mark >= 60:\n    print("B")\nelse:\n    print("C")', out="Mark: 65\nB",
             tests=[T("A", "run_program('70\\n')", "Mark: 70\nA", hidden=True), T("C", "run_program('3\\n')", "Mark: 3\nC", hidden=True)], hints=["Python writes else if as elif.", "The elif line needs a colon."]),
        task("advanced", "Fix the shop program", "This program has four syntax errors. Fix them so it prints a bill for any quantity:\n\n```\nQuantity: 3\n3 x pen = £3.60\nThanks for shopping!\n```",
             requirements=["Keep the function and its call."], constraints=ERR + INP, stdin="3\n",
             starter='PRICE = 1.20\n\ndef bill(qty)\n    total = qty * PRICE\n    print(f"{qty} x pen = £{total:.2f}")\n    if total > 10:\n    print("Free delivery!")\n\nqty = int(input("Quantity: ")\nbill(qty)\nprint("Thanks for shopping!)\n',
             solution='PRICE = 1.20\n\ndef bill(qty):\n    total = qty * PRICE\n    print(f"{qty} x pen = £{total:.2f}")\n    if total > 10:\n        print("Free delivery!")\n\nqty = int(input("Quantity: "))\nbill(qty)\nprint("Thanks for shopping!")',
             out="Quantity: 3\n3 x pen = £3.60\nThanks for shopping!",
             tests=[T("delivery", "run_program('10\\n')", "Quantity: 10\n10 x pen = £12.00\nFree delivery!\nThanks for shopping!", hidden=True)], hints=["Run, fix the reported error, run again.", "Look for a colon, an indent, a bracket and a quote."]),
        task("advanced", "Fix the nested blocks", "Fix the indentation so the program prints a 3 by 3 times table:\n\n```\n1 2 3\n2 4 6\n3 6 9\n```",
             requirements=["Keep the function and the nested loops."], constraints=ERR,
             starter='def table(size):\n    for row in range(1, size + 1):\n    line = []\n        for col in range(1, size + 1):\n            line.append(str(row * col))\n      print(" ".join(line))\n\ntable(3)\n',
             solution='def table(size):\n    for row in range(1, size + 1):\n        line = []\n        for col in range(1, size + 1):\n            line.append(str(row * col))\n        print(" ".join(line))\n\ntable(3)', out="1 2 3\n2 4 6\n3 6 9",
             tests=[T("other", "output_of(table, 2)", "1 2\n2 4", hidden=True)], hints=["Everything inside the outer loop is indented 8 spaces.", "The print belongs to the outer loop, after the inner loop."]),
        task("advanced", "Fix the f-strings", "The f-strings have syntax errors. Fix them so the program prints:\n\n```\nItem: lamp\nPrice: £24.99\nIn stock: True\n```",
             requirements=["Keep the three f-strings."], constraints=ERR,
             starter='item = {"name": "lamp", "price": 24.99, "stock": 3}\nprint(f"Item: {item["name"]}")\nprint(f"Price: £{item[\'price\']:.2f")\nprint(f"In stock: {item[\'stock\'] > 0")\n',
             solution='item = {"name": "lamp", "price": 24.99, "stock": 3}\nprint(f"Item: {item[\'name\']}")\nprint(f"Price: £{item[\'price\']:.2f}")\nprint(f"In stock: {item[\'stock\'] > 0}")', out="Item: lamp\nPrice: £24.99\nIn stock: True",
             tests=[T("f-strings", "_has('JoinedStr')", True, hidden=True)], hints=["Inside a double-quoted f-string, use single quotes for keys.", "Every { needs its }."]),
        task("debugging", "Fix: return outside a function", "Python says `'return' outside function`. The return belongs inside `double`. Fix the indentation:\n\n```\n10\n```",
             requirements=["Keep the function."], constraints=ERR, starter="def double(n):\n    result = n * 2\nreturn result\n\nprint(double(5))\n",
             solution="def double(n):\n    result = n * 2\n    return result\n\nprint(double(5))", out="10", tests=[T("value", "double(7)", 14, hidden=True)], hints=["return only works inside a function.", "Indent it to match result."]),
        task("debugging", "Fix: missing comma", "There's no syntax error here, but a missing comma joins two strings, so the list has the wrong length. Fix it:\n\n```\n['red', 'green', 'blue']\n3\n```",
             requirements=["Keep the list."], constraints=ERR, starter='colours = ["red", "green" "blue"]\nprint(colours)\nprint(len(colours))\n',
             solution='colours = ["red", "green", "blue"]\nprint(colours)\nprint(len(colours))', out="['red', 'green', 'blue']\n3", hints=["Two strings next to each other are joined.", "Add a comma after \"green\"."]),
        task("real-world", "Fix the receipt printer", "This till program has five syntax errors. Fix them. It reads `item price` lines until `done` and prints a receipt:\n\n```\nItem: tea 1.50\nItem: cake 2.75\nItem: done\ntea        £1.50\ncake       £2.75\nTotal      £4.25\n```",
             requirements=["Keep the function and the loop."], constraints=ERR + INP, stdin="tea 1.50\ncake 2.75\ndone\n",
             starter='def line(label, amount)\n    print(f"{label:<10} £{amount:.2f}")\n\nitems = [\nwhile True:\n    entry = input("Item: ")\n    if entry == "done":\n        break\n    name, price = entry.split()\n    items.append((name, float(price))\ntotal = 0\nfor name, price in items:\n    line(name, price)\n    total += price\nline("Total, total)\n',
             solution='def line(label, amount):\n    print(f"{label:<10} £{amount:.2f}")\n\nitems = []\nwhile True:\n    entry = input("Item: ")\n    if entry == "done":\n        break\n    name, price = entry.split()\n    items.append((name, float(price)))\ntotal = 0\nfor name, price in items:\n    line(name, price)\n    total += price\nline("Total", total)',
             out="Item: tea 1.50\nItem: cake 2.75\nItem: done\ntea        £1.50\ncake       £2.75\nTotal      £4.25", sample_lines=2,
             tests=[T("empty", "run_program('done\\n')", "Item: done\nTotal      £0.00", hidden=True)], hints=["Fix one error at a time, running in between.", "Check the def colon, the empty list, the append brackets and the last string."]),
    ],
    challenge=challenge("Intermediate", "Average of the numbers",
        "This program should read whole numbers until `done` and print their count and average. It has four syntax errors. Fix them:\n\n```\nNumber: 4\nNumber: 9\nNumber: 5\nNumber: done\nCount: 3\nAverage: 6.0\n```\n\nWith no numbers it prints `No numbers`.",
        requirements=["Keep the structure."], constraints=ERR + INP, stdin="4\n9\n5\ndone\n",
        starter='nums = []\nwhile True\n    text = input("Number: ")\n    if text == "done":\n        break\n    nums.append(int(text)\nif len(nums) = 0:\n    print("No numbers")\nelse:\n    print("Count:", len(nums))\n    print(f"Average: {sum(nums) / len(nums):.1f})\n',
        solution='nums = []\nwhile True:\n    text = input("Number: ")\n    if text == "done":\n        break\n    nums.append(int(text))\nif len(nums) == 0:\n    print("No numbers")\nelse:\n    print("Count:", len(nums))\n    print(f"Average: {sum(nums) / len(nums):.1f}")',
        out="Number: 4\nNumber: 9\nNumber: 5\nNumber: done\nCount: 3\nAverage: 6.0", sample_lines=2,
        tests=[T("none", "run_program('done\\n')", "Number: done\nNo numbers", hidden=True)],
        hints=["Fix the error Python reports, then run again.", "A colon, a bracket, == and a quote."]),
)

L2 = lesson(
    title="Runtime errors",
    minutes=40,
    objectives=[
        "Explain what a runtime error (exception) is.",
        "Read a traceback from the bottom up.",
        "Recognise common exception types and their causes.",
        "Follow a traceback through function calls.",
        "Prevent runtime errors by checking values first.",
    ],
    intro=P("""
        Your code is valid Python, it starts running, prints a few lines... and then stops with a red message. That's a **runtime error**: something went wrong while the program was running.

        Dividing by zero, a missing dictionary key, an index past the end of a list: these only show up when the code actually meets the bad value.
    """),
    definition=P("""
        A **runtime error**, also called an **exception**, happens while the program runs. Python stops at that line and prints a **traceback**:

        ```
        Traceback (most recent call last):
          File "main.py", line 3, in <module>
            print(10 / count)
                  ~~~^~~~~~~
        ZeroDivisionError: division by zero
        ```

        Lines before the error have already run. Lines after it don't.
    """),
    why=P("""
        - **They depend on data**: code that works for one input can crash for another.
        - **Users cause them**: typing `abc` where a number is expected.
        - **Tracebacks are maps**: they tell you exactly where and why.
    """),
    how=P("""
        Read a traceback **from the bottom up**:

        1. The **last line** names the exception type and gives a message: `KeyError: 'Ben'`.
        2. The lines above show **where**: the file, line number and the code on that line.
        3. If functions were involved, each call appears as its own frame, with the line where the error actually happened **last**.

        Then ask: what value was wrong, and where did it come from?

        To **prevent** many runtime errors, check before acting: `if count != 0`, `if key in data`, `if text.isdigit()`, `if i < len(items)`. In lesson 4 you'll learn `try`/`except` to **handle** them instead.
    """),
    syntax=dict(
        code=D('''
            scores = {"Ana": 85}
            name = "Ben"
            if name in scores:
                print(scores[name])
            else:
                print("No score for", name)
        '''),
        notes=[
            "A dictionary with one key.",
            "A name that isn't in it.",
            "Check before looking it up...",
            "...so this can't raise KeyError.",
            "Otherwise...",
            "...a friendly message.",
        ],
    ),
    explanation=[
        dict(heading="What a runtime error is", body=P("""
            ```
            print("Start")
            print(10 / 0)
            print("End")
            ```

            `Start` is printed, then `ZeroDivisionError` stops the program; `End` never appears. Unlike a syntax error, the code was valid.
        """)),
        dict(heading="Reading a traceback", body=P("""
            ```
            Traceback (most recent call last):
              File "main.py", line 2, in <module>
                print(ages["Ben"])
                      ~~~~^^^^^^^
            KeyError: 'Ben'
            ```

            Bottom line: **what** (`KeyError`, the key `'Ben'`). Above: **where** (line 2, `<module>` means top-level code). The `^` marks the part that failed.
        """)),
        dict(heading="Common exception types", body=P("""
            | Exception | Cause | Example |
            |---|---|---|
            | `NameError` | name not defined | `print(totl)` |
            | `TypeError` | wrong type for an operation | `"Age: " + 14` |
            | `ValueError` | right type, bad value | `int("abc")` |
            | `ZeroDivisionError` | dividing by zero | `5 / 0` |
            | `IndexError` | index past the end | `[1, 2][5]` |
            | `KeyError` | missing dictionary key | `{}["x"]` |
            | `AttributeError` | no such method | `None.upper()` |
        """)),
        dict(heading="Errors inside functions", body=P("""
            ```
            Traceback (most recent call last):
              File "main.py", line 6, in <module>
                print(average([]))
              File "main.py", line 2, in average
                return sum(nums) / len(nums)
            ZeroDivisionError: division by zero
            ```

            Read the frames top to bottom to follow the calls: line 6 called `average`, which failed on line 2. The cause is often the **argument** passed in (`[]`).
        """)),
        dict(heading="Preventing runtime errors", body=P("""
            Check the risky value first:

            ```
            if count != 0:                 # ZeroDivisionError
            if key in data:                # KeyError
            value = data.get(key, 0)       # KeyError
            if text.isdigit():             # ValueError from int()
            if 0 <= i < len(items):        # IndexError
            str(14)                        # TypeError in "Age: " + 14
            ```

            This is sometimes called **look before you leap**.
        """)),
    ],
    examples=[
        example("Checking before dividing", '''
            def average(nums):
                if len(nums) == 0:
                    return 0
                return sum(nums) / len(nums)

            print(average([4, 8]))
            print(average([]))
        ''', "6.0\n0", [
            "A function that divides.",
            "An empty list would divide by zero...",
            "...so return 0 instead.",
            "Safe now.",
            "Normal case.",
            "No ZeroDivisionError.",
        ]),
        example("Safe dictionary lookups", '''
            ages = {"Ana": 14, "Cy": 13}
            print(ages.get("Ben", "unknown"))
            if "Cy" in ages:
                print(ages["Cy"])
        ''', "unknown\n13", [
            "Two keys.",
            "get gives a default instead of KeyError.",
            "Or check with in first...",
            "...then index safely.",
        ]),
        example("Converting types", '''
            age = 14
            print("Age: " + str(age))
            text = "42"
            print(int(text) + 1)
        ''', "Age: 14\n43", [
            "An int.",
            "str() avoids TypeError with +.",
            "A string of digits.",
            "int() turns it into a number.",
        ]),
        example("Checking input", '''
            text = input("Number: ")
            if text.isdigit():
                print(int(text) * 2)
            else:
                print("That isn't a whole number")
        ''', "Number: ten\nThat isn't a whole number", [
            "Typed text.",
            "Only digits?",
            "Safe to convert.",
            "Otherwise...",
            "...no ValueError, just a message.",
        ], stdin="ten\n"),
        example("Staying inside a list", '''
            colours = ["red", "green", "blue"]
            for i in [0, 2, 5]:
                if i < len(colours):
                    print(i, colours[i])
                else:
                    print(i, "is out of range")
        ''', "0 red\n2 blue\n5 is out of range", [
            "Three items: indexes 0 to 2.",
            "Some indexes to try.",
            "Check the index first.",
            "Safe.",
            "Otherwise...",
            "...no IndexError.",
        ]),
    ],
    applications=[
        dict(title="User input", body="Check typed values before converting them."),
        dict(title="Data files", body="Missing fields cause KeyError and IndexError."),
        dict(title="Calculations", body="Averages, rates and percentages can divide by zero."),
        dict(title="Debugging", body="The traceback is the first thing to read when a program crashes."),
    ],
    comparison=dict(
        title="Common exceptions and how to prevent them",
        intro="Look before you leap.",
        columns=["Exception", "Typical cause", "Check first"],
        rows=[
            ["ZeroDivisionError", "dividing by a count of 0", "`if count != 0`"],
            ["KeyError", "missing dictionary key", "`if key in d` or `d.get(key)`"],
            ["IndexError", "index too big", "`if i < len(items)`"],
            ["ValueError", "`int(\"abc\")`", "`if text.isdigit()`"],
            ["TypeError", "`\"a\" + 1`", "convert with `str()` or `int()`"],
        ],
    ),
    mistakes=[
        mistake("Reading the traceback from the top", '''
            # focusing on "Traceback (most recent call last)"
        ''', '''
            # start with the last line: the type and message
        ''', "The bottom line says what went wrong."),
        mistake("Off-by-one loops", '''
            for i in range(len(items) + 1):
                print(items[i])          # IndexError on the last pass
        ''', '''
            for i in range(len(items)):
                print(items[i])
        ''', "Valid indexes go up to len - 1."),
        mistake("Forgetting a function returns None", '''
            def shout(s):
                print(s.upper())
            shout("hi").lower()      # AttributeError: 'NoneType'
        ''', '''
            def shout(s):
                return s.upper()
            shout("hi").lower()
        ''', "'NoneType' object has no attribute usually means a missing return."),
        mistake("Joining text and numbers with +", '''
            print("Total: " + 12)
        ''', '''
            print("Total: " + str(12))
        ''', "Convert the number, or use commas or an f-string."),
    ],
    best=[
        "Read tracebacks from the bottom up.",
        "Find the bad value, then where it came from.",
        "Check risky values before using them.",
        "Use `.get()` for optional dictionary keys.",
        "Test with unusual input: empty, zero, text, huge numbers.",
    ],
    summary=[
        "Runtime errors (exceptions) happen while the code runs.",
        "Code before the error has run; code after hasn't.",
        "The traceback's last line gives the type and message.",
        "Frames show the path through function calls.",
        "Checking values first prevents many exceptions.",
    ],
    quiz=[
        error('''
            ages = {"Ana": 14}
            print(ages["Ana"])
            print(ages["Ben"])
        ''', 2, "Ben isn't a key.", raises="KeyError", topic="Common exception types"),
        error('''
            items = [10, 20, 30]
            total = 0
            for i in range(4):
                total += items[i]
        ''', 3, "i reaches 3, past the last index (2).", raises="IndexError", topic="Common exception types"),
        error('''
            def average(nums):
                return sum(nums) / len(nums)

            print(average([]))
        ''', 1, "The error happens inside average, on the division.", raises="ZeroDivisionError", topic="Errors inside functions"),
        output('''
            data = {"x": 1}
            print(data.get("y", 0) + data.get("x", 0))
        ''', ["1", "KeyError", "0"], 0, "get returns 0 for y and 1 for x.",
            whys={1: "get never raises KeyError.", 2: "x is 1."}, topic="Preventing runtime errors"),
        output('''
            text = "12a"
            if text.isdigit():
                print(int(text))
            else:
                print("bad")
        ''', ["bad", "12", "ValueError"], 0, "12a isn't all digits, so int() is never called.",
            whys={1: "isdigit() is False.", 2: "The check prevents the error."}, topic="Preventing runtime errors"),
        choice("Which line of a traceback tells you the kind of error?", ["The last line", "The first line", "The line with File", "The line with the caret"], 0,
               "The last line has the exception type and message.",
               whys={1: "That just says Traceback.", 2: "That says where.", 3: "That marks the spot."}, topic="Reading a traceback"),
        choice("`print(\"Start\")` runs, then line 2 raises an exception. What happens to line 3?", ["It doesn't run", "It runs anyway", "It runs before line 2", "Python skips line 2 and runs it"], 0,
               "An unhandled exception stops the program.",
               whys={1: "The program has stopped.", 2: "Code runs in order.", 3: "Exceptions aren't skipped."}, topic="What a runtime error is"),
        blanks("Complete the code so it prints `unknown` without an error.", '''
            prices = {"tea": 1.5}
            print(prices.___("cake", "___"))
        ''', ["get", "unknown", "pop", "none"], ["get", "unknown"], "get returns a default for a missing key.", expect="unknown", topic="Preventing runtime errors"),
        match([["int(\"abc\")", "ValueError"], ["5 / 0", "ZeroDivisionError"], ["\"a\" + 1", "TypeError"], ["[1][3]", "IndexError"]],
              prompt="Match each expression to the exception it raises.", topic="Common exception types"),
        arrange("Arrange the lines so the program prints `No score` without an error.", ['scores = {"Ana": 85}', 'if "Ben" in scores:', '    print(scores["Ben"])', "else:", '    print("No score")'],
                "Check with in before indexing.", expect="No score", topic="Reading a traceback"),
        write("`count` is 0, so `print(10 / count)` would crash. Set `count = 0`, then print `10 / count` only if count isn't 0, otherwise print `No items`.", "No items", '''
            count = 0
            if count != 0:
                print(10 / count)
            else:
                print("No items")
        ''', "Check count != 0 before dividing.", topic="What a runtime error is"),
    ],
    tasks=[
        task("easy", "Fix the NameError", "This raises `NameError: name 'totl' is not defined`. Fix it:\n\n```\n15\n```",
             requirements=["Keep the variable total."], constraints=ERR, starter="total = 7 + 8\nprint(totl)\n",
             solution="total = 7 + 8\nprint(total)", out="15", hints=["Read the name in the message.", "It's misspelled."]),
        task("easy", "Fix the TypeError", "This raises `TypeError: can only concatenate str (not \"int\") to str`. Fix it:\n\n```\nAge: 14\n```",
             requirements=["Keep the + between the parts."], constraints=ERR, starter='age = 14\nprint("Age: " + age)\n',
             solution='age = 14\nprint("Age: " + str(age))', out="Age: 14", tests=[T("plus", "_has('BinOp')", True, hidden=True)], hints=["You can't + a string and a number.", "str(age)"]),
        task("easy", "Fix the IndexError", "This raises `IndexError: list index out of range`. Fix the loop:\n\n```\nred\ngreen\nblue\n```",
             requirements=["Keep the index loop."], constraints=ERR, starter='colours = ["red", "green", "blue"]\nfor i in range(len(colours) + 1):\n    print(colours[i])\n',
             solution='colours = ["red", "green", "blue"]\nfor i in range(len(colours)):\n    print(colours[i])', out="red\ngreen\nblue", hints=["Indexes go from 0 to len - 1.", "Remove the + 1."]),
        task("easy", "Fix the KeyError", "This raises `KeyError: 'cake'`. Use `.get()` so a missing item shows 0:\n\n```\n1.5\n0\n```",
             requirements=["Use .get()."], constraints=ERR, starter='prices = {"tea": 1.5}\nprint(prices["tea"])\nprint(prices["cake"])\n',
             solution='prices = {"tea": 1.5}\nprint(prices.get("tea", 0))\nprint(prices.get("cake", 0))', out="1.5\n0", tests=[T("get", "_calls('get') >= 1", True, hidden=True)], hints=["get(key, default)", "prices.get(\"cake\", 0)"]),
        task("easy", "Fix the ValueError", "This raises `ValueError: invalid literal for int() with base 10: '3.5'`. Fix the conversion:\n\n```\nHours: 3.5\nMinutes: 210.0\n```",
             requirements=["Keep the input."], constraints=ERR + INP, starter='hours = int(input("Hours: "))\nprint("Minutes:", hours * 60)\n', stdin="3.5\n",
             solution='hours = float(input("Hours: "))\nprint("Minutes:", hours * 60)', out="Hours: 3.5\nMinutes: 210.0",
             tests=[T("whole", "run_program('2\\n')", "Hours: 2\nMinutes: 120.0", hidden=True)], hints=["3.5 isn't a whole number.", "float() accepts decimals."]),
        task("intermediate", "Safe division", "Write `safe_divide(a, b)` that returns `a / b`, or `None` when b is 0. Print three results:\n\n```\n2.5\nNone\n-3.0\n```",
             requirements=["No exception for b = 0."], constraints=ERR, starter="",
             solution="def safe_divide(a, b):\n    if b == 0:\n        return None\n    return a / b\n\nprint(safe_divide(10, 4))\nprint(safe_divide(1, 0))\nprint(safe_divide(9, -3))", out="2.5\nNone\n-3.0",
             tests=[T("zero", "_raises(safe_divide, 5, 0)", None, hidden=True), T("value", "safe_divide(0, 5)", 0.0, hidden=True)], hints=["Check b before dividing.", "return None"]),
        task("intermediate", "Safe index", "Write `item_at(items, i)` returning the item at index i, or `\"none\"` when i is outside the list (negative indexes that exist are fine):\n\n```\nb\nc\nnone\nnone\n```",
             requirements=["Never raise IndexError."], constraints=ERR, starter='LETTERS = ["a", "b", "c"]\n',
             solution='LETTERS = ["a", "b", "c"]\n\ndef item_at(items, i):\n    if -len(items) <= i < len(items):\n        return items[i]\n    return "none"\n\nprint(item_at(LETTERS, 1))\nprint(item_at(LETTERS, -1))\nprint(item_at(LETTERS, 3))\nprint(item_at(LETTERS, -4))', out="b\nc\nnone\nnone",
             tests=[T("empty", "item_at([], 0)", "none", hidden=True), T("first", "item_at([9], -1)", 9, hidden=True)], hints=["Valid indexes run from -len to len - 1.", "-len(items) <= i < len(items)"]),
        task("intermediate", "Ask until it's a number", "Write `ask_int(prompt)` that keeps asking until the answer is all digits, printing `Please type a whole number` otherwise, and returns the int. Use it to read an age:\n\n```\nAge: fourteen\nPlease type a whole number\nAge: 14\nNext year you'll be 15\n```",
             requirements=["No ValueError for any input."], constraints=ERR + INP, starter="", stdin="fourteen\n14\n",
             solution='def ask_int(prompt):\n    while True:\n        text = input(prompt)\n        if text.isdigit():\n            return int(text)\n        print("Please type a whole number")\n\nage = ask_int("Age: ")\nprint(f"Next year you\'ll be {age + 1}")',
             out="Age: fourteen\nPlease type a whole number\nAge: 14\nNext year you'll be 15", sample_lines=2,
             tests=[T("several", "run_program('\\n-3\\n2.5\\n9\\n').split(chr(10))[-1]", "Next year you'll be 10", hidden=True)], hints=["isdigit() is True only for digits.", "Loop until it is, then return."]),
        task("intermediate", "Safe price lookup", "Write `price_of(item)` that returns `ITEM: £P` (2 decimals) or `ITEM: not sold here`. Read items until `done`:\n\n```\nItem: tea\ntea: £1.50\nItem: pizza\npizza: not sold here\nItem: done\n```",
             requirements=["No KeyError."], constraints=ERR + INP, starter='MENU = {"tea": 1.5, "coffee": 2.2, "cake": 2.75}\n', stdin="tea\npizza\ndone\n",
             solution='MENU = {"tea": 1.5, "coffee": 2.2, "cake": 2.75}\n\ndef price_of(item):\n    if item in MENU:\n        return f"{item}: £{MENU[item]:.2f}"\n    return f"{item}: not sold here"\n\nwhile True:\n    item = input("Item: ")\n    if item == "done":\n        break\n    print(price_of(item))',
             out="Item: tea\ntea: £1.50\nItem: pizza\npizza: not sold here\nItem: done", sample_lines=2,
             tests=[T("cake", "price_of('cake')", "cake: £2.75", hidden=True)], hints=["if item in MENU:", "Return a message for missing items."]),
        task("intermediate", "Fix the function's TypeError", "`describe` raises `TypeError` because it adds numbers to text. Fix it so it returns the description:\n\n```\nAna is 14 and in form 9B\n```",
             requirements=["describe must return a string."], constraints=ERR, starter='def describe(name, age, form):\n    return name + " is " + age + " and in form " + form\n\nprint(describe("Ana", 14, "9B"))\n',
             solution='def describe(name, age, form):\n    return name + " is " + str(age) + " and in form " + form\n\nprint(describe("Ana", 14, "9B"))', out="Ana is 14 and in form 9B",
             tests=[T("other", "describe('Bo', 9, '5A')", "Bo is 9 and in form 5A", hidden=True)], hints=["age is an int.", "str(age)"]),
        task("advanced", "Safe average", "Write `average(values)` that averages only the numbers (int or float) in the list and returns `None` if there are none:\n\n```\n6.0\nNone\nNone\n```",
             requirements=["Never raise an exception."], constraints=ERR, starter="",
             solution='def average(values):\n    nums = [v for v in values if isinstance(v, (int, float)) and not isinstance(v, bool)]\n    if not nums:\n        return None\n    return sum(nums) / len(nums)\n\nprint(average([4, "x", 8, None]))\nprint(average([]))\nprint(average(["a", "b"]))',
             out="6.0\nNone\nNone",
             tests=[T("floats", "average([1.5, 2.5])", 2.0, hidden=True), T("no error", "_raises(average, [None, [], {}])", None, hidden=True)], hints=["isinstance(v, (int, float))", "Check for an empty list before dividing."]),
        task("advanced", "Robust calculator", "Read lines like `6 / 3` until `done`. Print the result, or `Bad number`, `Unknown operator` or `Cannot divide by zero`. Numbers may be negative or decimal. Write `is_number(text)` to check them (no try/except yet):\n\n```\nSum: 6 / 4\n1.5\nSum: 2 x 3\nUnknown operator\nSum: 5 / 0\nCannot divide by zero\nSum: -2.5 + ten\nBad number\nSum: done\n```",
             requirements=["Never crash, whatever is typed."], constraints=ERR + INP, starter="", stdin="6 / 4\n2 x 3\n5 / 0\n-2.5 + ten\ndone\n",
             solution='def is_number(text):\n    digits = text.removeprefix("-").replace(".", "", 1)\n    return digits.isdigit()\n\nwhile True:\n    line = input("Sum: ")\n    if line == "done":\n        break\n    parts = line.split()\n    if len(parts) != 3 or not is_number(parts[0]) or not is_number(parts[2]):\n        print("Bad number")\n        continue\n    a, op, b = float(parts[0]), parts[1], float(parts[2])\n    if op == "+":\n        print(a + b)\n    elif op == "-":\n        print(a - b)\n    elif op == "*":\n        print(a * b)\n    elif op == "/":\n        if b == 0:\n            print("Cannot divide by zero")\n        else:\n            print(a / b)\n    else:\n        print("Unknown operator")',
             out="Sum: 6 / 4\n1.5\nSum: 2 x 3\nUnknown operator\nSum: 5 / 0\nCannot divide by zero\nSum: -2.5 + ten\nBad number\nSum: done", sample_lines=2,
             tests=[T("is_number", "[is_number('3'), is_number('-3.5'), is_number('.5'), is_number('1.2.3'), is_number('-'), is_number('')]", [True, True, True, False, False, False], hidden=True),
                    T("short line", "run_program('5\\ndone\\n')", "Sum: 5\nBad number\nSum: done", hidden=True)],
             hints=["Remove one leading - and one . then check isdigit().", "Check the divisor before dividing."]),
        task("advanced", "Traceback reader", "Write `read_traceback(tb)` that takes a traceback as text and returns a tuple: the exception name, its message and the line number of the **last** `File` line. Print it for TB:\n\n```\n('ZeroDivisionError', 'division by zero', 2)\n```",
             requirements=["Work from the text only."], constraints=ERR,
             starter='TB = """Traceback (most recent call last):\n  File "main.py", line 6, in <module>\n    print(average([]))\n  File "main.py", line 2, in average\n    return sum(nums) / len(nums)\nZeroDivisionError: division by zero"""\n',
             solution='TB = """Traceback (most recent call last):\n  File "main.py", line 6, in <module>\n    print(average([]))\n  File "main.py", line 2, in average\n    return sum(nums) / len(nums)\nZeroDivisionError: division by zero"""\n\ndef read_traceback(tb):\n    lines = tb.strip().split("\\n")\n    name, message = lines[-1].split(": ", 1)\n    line_no = None\n    for line in lines:\n        if line.strip().startswith("File"):\n            line_no = int(line.split("line ")[1].split(",")[0])\n    return name, message, line_no\n\nprint(read_traceback(TB))',
             out="('ZeroDivisionError', 'division by zero', 2)",
             tests=[T("key error", "read_traceback('Traceback (most recent call last):\\n  File \"a.py\", line 14, in <module>\\n    x = d[\"k\"]\\nKeyError: \\'k\\'')", ("KeyError", "'k'", 14), hidden=True)],
             hints=["The last line is NAME: MESSAGE; split on \": \" once.", "For each File line, take the number after \"line \"."]),
        task("debugging", "Fix: missing return", "This raises `AttributeError: 'NoneType' object has no attribute 'lower'`. Fix `shout`:\n\n```\nHELLO!\nhello!\n```",
             requirements=["shout returns its result."], constraints=ERR, starter='def shout(text):\n    print(text.upper() + "!")\n\nloud = shout("hello")\nprint(loud)\nprint(loud.lower())\n',
             solution='def shout(text):\n    return text.upper() + "!"\n\nloud = shout("hello")\nprint(loud)\nprint(loud.lower())', out="HELLO!\nhello!",
             tests=[T("value", "shout('a')", "A!", hidden=True)], hints=["'NoneType' means the value is None.", "A function without return gives None."]),
        task("debugging", "Fix: empty average", "`report([])` raises `ZeroDivisionError`. Make it print `No marks` instead:\n\n```\nAverage: 70.0\nNo marks\n```",
             requirements=["Check before dividing."], constraints=ERR, starter='def report(marks):\n    print(f"Average: {sum(marks) / len(marks):.1f}")\n\nreport([60, 80])\nreport([])\n',
             solution='def report(marks):\n    if not marks:\n        print("No marks")\n        return\n    print(f"Average: {sum(marks) / len(marks):.1f}")\n\nreport([60, 80])\nreport([])', out="Average: 70.0\nNo marks",
             tests=[T("one", "output_of(report, [5])", "Average: 5.0", hidden=True)], hints=["An empty list has length 0.", "Check if not marks first."]),
        task("real-world", "Gradebook lookup", "Read `name subject` until `done` and print the mark, or `No student called NAME`, or `NAME has no SUBJECT mark`. Bad lines (not two words) print `Type a name and a subject`:\n\n```\nLookup: ana maths\nAna maths: 82\nLookup: ana art\nAna has no art mark\nLookup: zed maths\nNo student called Zed\nLookup: ana\nType a name and a subject\nLookup: done\n```",
             requirements=["Never crash."], constraints=ERR + INP, starter='MARKS = {"Ana": {"maths": 82, "science": 74}, "Ben": {"maths": 65}}\n', stdin="ana maths\nana art\nzed maths\nana\ndone\n",
             solution='MARKS = {"Ana": {"maths": 82, "science": 74}, "Ben": {"maths": 65}}\n\nwhile True:\n    line = input("Lookup: ")\n    if line == "done":\n        break\n    parts = line.split()\n    if len(parts) != 2:\n        print("Type a name and a subject")\n        continue\n    name, subject = parts[0].title(), parts[1].lower()\n    if name not in MARKS:\n        print("No student called", name)\n    elif subject not in MARKS[name]:\n        print(f"{name} has no {subject} mark")\n    else:\n        print(f"{name} {subject}: {MARKS[name][subject]}")',
             out="Lookup: ana maths\nAna maths: 82\nLookup: ana art\nAna has no art mark\nLookup: zed maths\nNo student called Zed\nLookup: ana\nType a name and a subject\nLookup: done", sample_lines=2,
             tests=[T("ben", "run_program('BEN MATHS\\ndone\\n')", "Lookup: BEN MATHS\nBen maths: 65\nLookup: done", hidden=True), T("too many", "run_program('a b c\\ndone\\n').split(chr(10))[1]", "Type a name and a subject", hidden=True)],
             hints=["Check the number of words first.", "Then check name in MARKS, then subject in MARKS[name]."]),
    ],
    challenge=challenge("Intermediate", "Settings parser",
        "Write `parse(lines)` that turns `key=value` strings into a dictionary, skipping bad lines. It returns the dictionary and a list of problems: `line N: no =` or `line N: empty key` (N counts from 1). Values that are all digits become ints:\n\n```\n{'width': 80, 'theme': 'dark'}\n['line 2: no =', 'line 4: empty key']\n```",
        requirements=["Never raise an exception."], constraints=ERR, starter='LINES = ["width=80", "colour", "theme=dark", "=5"]\n',
        solution='LINES = ["width=80", "colour", "theme=dark", "=5"]\n\ndef parse(lines):\n    settings = {}\n    problems = []\n    for n, line in enumerate(lines, start=1):\n        if "=" not in line:\n            problems.append(f"line {n}: no =")\n            continue\n        key, value = line.split("=", 1)\n        key = key.strip()\n        if not key:\n            problems.append(f"line {n}: empty key")\n            continue\n        value = value.strip()\n        settings[key] = int(value) if value.isdigit() else value\n    return settings, problems\n\nsettings, problems = parse(LINES)\nprint(settings)\nprint(problems)',
        out="{'width': 80, 'theme': 'dark'}\n['line 2: no =', 'line 4: empty key']",
        tests=[T("empty", "parse([])", ({}, []), hidden=True), T("equals in value", "parse(['a=b=c'])", ({"a": "b=c"}, []), hidden=True)],
        hints=["Check for = before splitting.", "split(\"=\", 1) keeps any later = in the value."]),
)

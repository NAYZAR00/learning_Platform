"""Module 16, lessons 3-4: Debugging and Logging."""
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD


def LOGS(call):
    """Test expression: run `call` with a capturing handler on the root logger and
    return the captured records as 'LEVEL name message' lines."""
    lg = "__import__('logging')"
    return (f"(lambda h: (h.setFormatter({lg}.Formatter('%(levelname)s %(name)s %(message)s')), "
            f"{lg}.getLogger().addHandler(h), {call}, {lg}.getLogger().removeHandler(h), "
            f"h.stream.getvalue().splitlines())[4])({lg}.StreamHandler(__import__('io').StringIO()))")


L3 = lesson(
    title="Debugging",
    minutes=45,
    objectives=[
        "Read a traceback from the bottom up to find where and why code failed.",
        "Use print debugging with f-string `=` to see values.",
        "Catch wrong assumptions early with `assert`.",
        "Step through code with the pdb debugger.",
        "Find bugs methodically by narrowing the problem down.",
    ],
    intro=P("""
        Every programmer writes bugs; professionals are just good at finding them. **Debugging** is the skill of going from "it doesn't work" to "line 14 divides by an empty list's length" quickly and calmly.

        This lesson gives you a toolkit: tracebacks tell you where things broke, prints and the debugger show you what your variables really hold, assertions catch wrong assumptions, and a methodical approach narrows any bug down.
    """),
    definition=P("""
        **Debugging** is finding and fixing the cause of wrong behaviour. A bug is either:

        - an **error** that stops the program (Python shows a **traceback**), or
        - a **wrong result** with no error at all (harder: you must compare what happens with what should happen).

        The loop is always the same: **reproduce** the bug, **locate** it, **understand** the cause, **fix** it, and **check** the fix (ideally with a test).
    """),
    why=P("""
        - **Time**: most programming time goes on finding problems, not typing code.
        - **Confidence**: understanding a bug's cause means the fix really fixes it.
        - **Quality**: methodical debugging finds related bugs too.
    """),
    how=P("""
        1. Reproduce the bug with the smallest input that shows it.
        2. Read the traceback from the bottom: the error type and message, then the line.
        3. Look at the values: `print(f"{x=}")` or pause with `breakpoint()`.
        4. Check assumptions with `assert` and narrow the problem down by halving.
        5. Fix the cause, not the symptom, and add a test so it can't come back.
    """),
    syntax=dict(
        code=D('''
            def average(values):
                assert values, "need at least one value"
                print(f"DEBUG {values=}")
                breakpoint()
                return sum(values) / len(values)
        '''),
        notes=[
            "A function with a bug to hunt.",
            "Stop with a clear message if the assumption is wrong.",
            "Print a variable's name and value.",
            "Pause here in the pdb debugger.",
            "The line under investigation.",
        ],
    ),
    explanation=[
        dict(heading="Reading tracebacks", body=P("""
            A traceback lists the calls that led to an error, **oldest first**. Read it from the **bottom**:

            ```
            Traceback (most recent call last):
              File "shop.py", line 12, in <module>
                print(report(orders))
              File "shop.py", line 8, in report
                return total / count
            ZeroDivisionError: division by zero
            ```

            1. The last line gives the **error type** and **message**.
            2. The frame above it is the **line that failed** (line 8, in `report`).
            3. Earlier frames show **how the program got there**.

            The failing line isn't always the buggy line: here the real bug may be wherever `count` became 0.
        """)),
        dict(heading="Print debugging", body=P("""
            The quickest tool: print what the code is really working with.

            ```
            print(f"{price=} {quantity=}")   # price=4.5 quantity='2'
            ```

            The `=` inside an f-string prints the expression and its value, with `repr` (so you can see that `'2'` is a string). Print **types** too (`type(x)`), print **before and after** a suspicious line, and remove the prints when you're done (or turn them into logging, next lesson).
        """)),
        dict(heading="Assertions", body=P("""
            `assert condition, message` raises `AssertionError` when the condition is False:

            ```
            assert 0 <= percent <= 100, f"bad percent: {percent}"
            ```

            Assertions state what **must** be true at a point in the code, so a wrong assumption fails loudly, right where it happens, instead of causing a strange result later. Use them for programmer mistakes, not for checking user input (Python can be run with assertions switched off using `-O`).
        """)),
        dict(heading="The pdb debugger", body=P("""
            `breakpoint()` pauses the program and opens **pdb**, Python's debugger. At the `(Pdb)` prompt you can type:

            | Command | Does |
            |---|---|
            | `p expr` | print a value |
            | `n` | run the next line |
            | `s` | step into a function call |
            | `c` | continue to the next breakpoint |
            | `l` | list the code around the current line |
            | `q` | quit |

            Editors like VS Code and PyCharm have the same features with buttons: click in the margin to set a breakpoint, then step and inspect variables.
        """)),
        dict(heading="Finding bugs step by step", body=P("""
            When you can't see the bug, narrow it down:

            - **Reproduce** it reliably, with the smallest input you can.
            - **Halve** the problem: does it fail with the first half of the data? The second? Comment out half the code? (`git bisect` does this across versions.)
            - **Check assumptions** one by one: is the file what you think? Is that a string or a number?
            - **Explain it** out loud, line by line ("rubber duck debugging"): the bug often appears as you say what each line does.
            - **Change one thing at a time**, and re-run.
        """)),
    ],
    examples=[
        example("Reading a traceback in code", '''
            import traceback

            def average(values):
                return sum(values) / len(values)

            def report(groups):
                for name, values in groups.items():
                    print(name, average(values))

            try:
                report({"a": [1, 2], "b": []})
            except ZeroDivisionError as error:
                for frame in traceback.extract_tb(error.__traceback__):
                    print(f"line {frame.lineno} in {frame.name}")
                print(type(error).__name__ + ":", error)
        ''', "a 1.5\nline 11 in <module>\nline 8 in report\nline 4 in average\nZeroDivisionError: division by zero", [
            "Tools for working with tracebacks.",
            "The function that fails...",
            "...when values is empty.",
            "The caller.",
            "Each group...",
            "...prints its average.",
            "Run it...",
            "...group b is empty.",
            "Catch the error.",
            "Each frame of the traceback, oldest first...",
            "...its line and function.",
            "The last line of a traceback.",
        ]),
        example("Print debugging with =", '''
            def apply_discount(price, percent):
                discount = price * percent / 100
                print(f"DEBUG {price=} {percent=} {discount=}")
                return price - discount

            print(apply_discount(80, 25))
            print(apply_discount(80, 0.25))
        ''', "DEBUG price=80 percent=25 discount=20.0\n60.0\nDEBUG price=80 percent=0.25 discount=0.2\n79.8", [
            "A function with a suspicious result.",
            "The calculation.",
            "Show every value by name.",
            "The result.",
            "25 percent: right.",
            "The debug line shows the caller passed 0.25 instead of 25.",
        ]),
        example("Assertions catch wrong assumptions", '''
            def average(values):
                assert values, "average() needs at least one value"
                result = sum(values) / len(values)
                assert min(values) <= result <= max(values)
                return result

            print(average([4, 8]))
            try:
                average([])
            except AssertionError as error:
                print("AssertionError:", error)
        ''', "6.0\nAssertionError: average() needs at least one value", [
            "Check the input first.",
            "An empty list fails here, with a clear message.",
            "The calculation.",
            "A sanity check on the result.",
            "...",
            "Works.",
            "Try an empty list...",
            "...stops at the assertion...",
            "...instead of a confusing ZeroDivisionError.",
            "The message we wrote.",
        ]),
        example("Stepping with pdb", '''
            def total(prices):
                result = 0
                for price in prices:
                    breakpoint()
                    result += price
                return result

            print(total([3, 4]))
        ''', "> shop.py(5)total()\n-> result += price\n(Pdb) p price, result\n(3, 0)\n(Pdb) c\n> shop.py(5)total()\n-> result += price\n(Pdb) p price, result\n(4, 3)\n(Pdb) c\n7", [
            "The function to inspect.",
            "...",
            "Each price...",
            "...pause here every time round the loop.",
            "The line pdb stops on.",
            "...",
            "Run it: we type p price, result and c at each (Pdb) prompt.",
        ], note="The debugger shows the file name and line it stopped at (here as if the code were saved in shop.py); on our runner the names differ.", varies=True, stdin="p price, result\nc\np price, result\nc\n"),
        example("Halving to find a bad record", '''
            records = ["3", "7", "x", "5", "12"]

            def parse_all(items):
                return [int(item) for item in items]

            def find_bad(items):
                """Halve the list until one failing item is left."""
                while len(items) > 1:
                    half = items[:len(items) // 2]
                    try:
                        parse_all(half)
                        items = items[len(items) // 2:]
                    except ValueError:
                        items = half
                return items[0]

            print("Bad record:", find_bad(records))
        ''', "Bad record: x", [
            "One record breaks the parser.",
            "The code that fails.",
            "...",
            "Narrow it down.",
            "The docstring.",
            "Until one item is left...",
            "...take the first half.",
            "Does it work?",
            "...",
            "Yes: the bad item is in the second half.",
            "No:",
            "...it's in the first half.",
            "The culprit.",
            "Found in a few steps, even in a long list.",
        ]),
    ],
    applications=[
        dict(title="Production errors", body="Tracebacks from error reports point straight to the failing code."),
        dict(title="Data problems", body="Halving a big file finds the one bad row."),
        dict(title="Editors", body="VS Code and PyCharm debuggers set breakpoints and show variables."),
        dict(title="Regressions", body="git bisect halves the history to find the change that broke something."),
    ],
    comparison=dict(
        title="Debugging tools",
        intro="Which tool to reach for.",
        columns=["Tool", "Best for", "Drawback"],
        rows=[
            ["Traceback", "where an error happened", "only for errors"],
            ["print(f'{x=}')", "quick look at values", "must be removed afterwards"],
            ["assert", "catching wrong assumptions early", "switched off with -O"],
            ["pdb / editor debugger", "stepping and exploring", "slower to set up"],
            ["Halving", "large inputs or long histories", "needs a reliable reproduction"],
        ],
    ),
    mistakes=[
        mistake("Reading the traceback from the top", '''
            # Looking at the first frame: "line 12, in <module>"
        ''', '''
            # Start at the bottom: the error, then the line that failed
        ''', "The bottom says what went wrong and where."),
        mistake("Changing several things at once", '''
            # Rewrote three functions; now it works (or breaks) and nobody knows why
        ''', '''
            # One change, re-run, keep or undo
        ''', "Change one thing at a time."),
        mistake("Using assert to check user input", '''
            assert age.isdigit(), "type a number"
        ''', '''
            if not age.isdigit():
                print("Type a number")
        ''', "Assertions can be switched off; validate input with if."),
        mistake("Hiding errors with a bare except", '''
            try:
                process(order)
            except:
                pass
        ''', '''
            try:
                process(order)
            except ValueError as error:
                print("Bad order:", error)
        ''', "Silenced errors become mysteries."),
    ],
    best=[
        "Reproduce the bug with the smallest input first.",
        "Read tracebacks from the bottom up.",
        "Print values with f'{x=}' or inspect them in a debugger.",
        "State assumptions with assert.",
        "Fix the cause, then add a test so the bug can't return.",
    ],
    summary=[
        "Debugging: reproduce, locate, understand, fix, check.",
        "A traceback's last line is the error; the frame above is where it happened.",
        "print(f'{x=}') shows names, values and quotes.",
        "assert stops the program when an assumption is false.",
        "breakpoint() opens pdb; halving narrows any problem down.",
    ],
    quiz=[
        output('''
            price = "4"
            quantity = 3
            print(f"{price=} {quantity=}")
            print(price * quantity)
        ''', ["price='4' quantity=3\n444", "price=4 quantity=3\n12", "price='4' quantity=3\n12"], 0, "The quotes reveal that price is a string, so * repeats it.",
            whys={1: "= shows repr, so strings keep their quotes.", 2: "A string times 3 is repeated, not multiplied."}, topic="Print debugging"),
        output('''
            def check_age(age):
                assert age >= 0, "age can't be negative"
                return age
            try:
                check_age(-2)
            except AssertionError as e:
                print("Caught:", e)
        ''', ["Caught: age can't be negative", "-2", "Caught: AssertionError"], 0, "The assertion fails and its message is the error text.",
            whys={1: "The assertion stops it first.", 2: "str(e) is the message."}, topic="Assertions"),
        choice("Where should you start reading a traceback?", ["At the bottom: the error type and message", "At the top", "In the middle", "Only the first frame"], 0,
               "The last line says what went wrong; the frame above says where.", whys={1: "The top is the oldest call.", 2: "Start from the end.", 3: "That's where it began, not where it failed."}, topic="Reading tracebacks"),
        choice("In pdb, which command runs the next line?", ["n", "c", "p", "q"], 0,
               "n is next; c continues; p prints; q quits.", whys={1: "c runs until the next breakpoint.", 2: "p prints a value.", 3: "q quits."}, topic="The pdb debugger"),
        choice("What does `breakpoint()` do?", ["Pauses the program and opens the debugger", "Stops the program with an error", "Prints the traceback", "Skips the next line"], 0,
               "It starts pdb at that line.", whys={1: "No error is raised.", 2: "It opens an interactive prompt.", 3: "It pauses; nothing is skipped."}, topic="The pdb debugger"),
        choice("A bug only shows up with a 10,000-line file. What's a good first step?", ["Halve the file until the smallest failing part is found", "Rewrite the program", "Add try/except: pass", "Read all 10,000 lines"], 0,
               "Narrow the problem down to a small reproduction.", whys={1: "You'd still not know the cause.", 2: "That hides the bug.", 3: "Too slow."}, topic="Finding bugs step by step"),
        error('''
            def ratio(a, b):
                return a / b
            values = [4, 0]
            print(ratio(values[0], values[1]))
        ''', 1, "The traceback's last frame is the division; b is 0.", raises="ZeroDivisionError", topic="Reading tracebacks"),
        blanks("Complete the debugging line so it prints `total=12`.", '''
            total = 12
            print(f"{total___}")
        ''', ["=", ":", "!", "+"], ["="], "f'{x=}' prints the name and value.", expect="total=12", topic="Print debugging"),
        match([["p x", "Print a value"], ["n", "Run the next line"], ["s", "Step into a call"], ["c", "Continue running"]],
              prompt="Match each pdb command to what it does.", topic="The pdb debugger"),
        arrange("Arrange the lines so the assertion guards the input and the program prints `2.5`.", ["def half(n):", "    assert n >= 0, \"n must not be negative\"", "    return n / 2", "print(half(5))"],
                "Check the assumption before using the value.", expect="2.5", topic="Assertions"),
        write("Write `find_first_bad(items)` that returns the first item that `int()` can't convert, and print it for `[\"1\", \"2\", \"three\", \"4\"]`:\n\n```\nthree\n```", "three", '''
            def find_first_bad(items):
                for item in items:
                    try:
                        int(item)
                    except ValueError:
                        return item
                return None

            print(find_first_bad(["1", "2", "three", "4"]))
        ''', "Try int() on each item and return the one that raises ValueError.", topic="Finding bugs step by step"),
    ],
    tasks=[
        task("easy", "Show the values", "Print the loop's variables on every step using the f-string `=` specifier, then the result:\n\n```\nn=1 result=1\nn=2 result=2\nn=3 result=6\nn=4 result=24\n24\n```",
             requirements=["Use f'{n=} {result=}'."], constraints=MOD, starter="result = 1\nfor n in range(1, 5):\n    result *= n\nprint(result)\n",
             solution="result = 1\nfor n in range(1, 5):\n    result *= n\n    print(f\"{n=} {result=}\")\nprint(result)",
             out="n=1 result=1\nn=2 result=2\nn=3 result=6\nn=4 result=24\n24", tests=[T("uses =", "'n=}' in _SOURCE.replace(' ', '')", True, hidden=True)],
             hints=["Put the print inside the loop, after the multiplication.", "f'{n=}' prints n=1."]),
        task("easy", "Describe the error", "Write `describe(func, *args)` that calls `func(*args)` and returns `OK: RESULT`, or `ERRORTYPE: MESSAGE` if it raises:\n\n```\nOK: 2.0\nZeroDivisionError: division by zero\nValueError: invalid literal for int() with base 10: 'x'\n```",
             requirements=["Catch Exception and use type(error).__name__."], constraints=MOD, starter="",
             solution="def describe(func, *args):\n    try:\n        return f\"OK: {func(*args)}\"\n    except Exception as error:\n        return f\"{type(error).__name__}: {error}\"\n\n\ndef divide(a, b):\n    return a / b\n\n\nprint(describe(divide, 4, 2))\nprint(describe(divide, 1, 0))\nprint(describe(int, \"x\"))",
             out="OK: 2.0\nZeroDivisionError: division by zero\nValueError: invalid literal for int() with base 10: 'x'", tests=[T("more", "[describe(len, [1, 2]), describe(lambda: {}['k'])]", ["OK: 2", "KeyError: 'k'"], hidden=True)],
             hints=["Wrap the call in try/except Exception as error.", "type(error).__name__ is the error's name."]),
        task("easy", "Guard with assertions", "Write `set_volume(level)` that asserts `0 <= level <= 10` with the message `volume must be 0-10, got LEVEL` and returns `Volume: LEVEL`:\n\n```\nVolume: 7\nAssertionError: volume must be 0-10, got 12\n```",
             requirements=["Use assert with a message."], constraints=MOD, starter="",
             solution="def set_volume(level):\n    assert 0 <= level <= 10, f\"volume must be 0-10, got {level}\"\n    return f\"Volume: {level}\"\n\n\nprint(set_volume(7))\ntry:\n    set_volume(12)\nexcept AssertionError as error:\n    print(\"AssertionError:\", error)",
             out="Volume: 7\nAssertionError: volume must be 0-10, got 12", tests=[T("negative", "_message(set_volume, -1)", "volume must be 0-10, got -1", hidden=True), T("edges", "[set_volume(0), set_volume(10)]", ["Volume: 0", "Volume: 10"], hidden=True), T("assert", "_has('Assert')", True, hidden=True)],
             hints=["assert condition, message", "Use an f-string for the message."]),
        task("easy", "Read a traceback", "Write `summary(traceback_text)` that returns `(error_type, message, line_number)` from a traceback's text: the last line holds the error, and the last `line N` holds the line number:\n\n```\n('ZeroDivisionError', 'division by zero', 8)\n```",
             requirements=["Use re or string methods."], constraints=MOD,
             starter="import re\n\nTEXT = \"\"\"Traceback (most recent call last):\n  File \"shop.py\", line 12, in <module>\n    print(report(orders))\n  File \"shop.py\", line 8, in report\n    return total / count\nZeroDivisionError: division by zero\"\"\"\n",
             solution="import re\n\nTEXT = \"\"\"Traceback (most recent call last):\n  File \"shop.py\", line 12, in <module>\n    print(report(orders))\n  File \"shop.py\", line 8, in report\n    return total / count\nZeroDivisionError: division by zero\"\"\"\n\n\ndef summary(traceback_text):\n    last = traceback_text.strip().splitlines()[-1]\n    error_type, message = last.split(\": \", 1)\n    line = int(re.findall(r\"line (\\d+)\", traceback_text)[-1])\n    return error_type, message, line\n\n\nprint(summary(TEXT))",
             out="('ZeroDivisionError', 'division by zero', 8)", tests=[T("another", "summary('Traceback (most recent call last):\\n  File \"a.py\", line 3, in <module>\\n    x[5]\\nIndexError: list index out of range')", ["IndexError", "list index out of range", 3], hidden=True)],
             hints=["splitlines()[-1] is the error line; split it once on ': '.", "re.findall(r'line (\\d+)', text)[-1] is the failing line."]),
        task("easy", "Find the first bad value", "Write `first_bad(values)` that returns `(index, value)` of the first value `float()` can't convert, or None:\n\n```\n(2, '3,5')\nNone\n```",
             requirements=["Use try/except ValueError."], constraints=MOD, starter="",
             solution="def first_bad(values):\n    for index, value in enumerate(values):\n        try:\n            float(value)\n        except ValueError:\n            return index, value\n    return None\n\n\nprint(first_bad([\"1.5\", \"2\", \"3,5\", \"x\"]))\nprint(first_bad([\"1\", \"2\"]))",
             out="(2, '3,5')\nNone", tests=[T("first", "first_bad(['a'])", [0, "a"], hidden=True)],
             hints=["enumerate gives the index.", "Return as soon as float() fails."]),
        task("intermediate", "A debug decorator", "Write a decorator `debug` that prints `CALL name(args)` before and `RETURN value` after each call (arguments shown with repr, separated by `, `):\n\n```\nCALL add(2, 3)\nRETURN 5\nCALL greet('Ana')\nRETURN 'Hi Ana'\n```",
             requirements=["Use functools.wraps."], constraints=MOD, starter="import functools\n",
             solution="import functools\n\n\ndef debug(func):\n    @functools.wraps(func)\n    def wrapper(*args):\n        shown = \", \".join(repr(a) for a in args)\n        print(f\"CALL {func.__name__}({shown})\")\n        result = func(*args)\n        print(f\"RETURN {result!r}\")\n        return result\n    return wrapper\n\n\n@debug\ndef add(a, b):\n    return a + b\n\n\n@debug\ndef greet(name):\n    return f\"Hi {name}\"\n\n\nadd(2, 3)\ngreet(\"Ana\")",
             out="CALL add(2, 3)\nRETURN 5\nCALL greet('Ana')\nRETURN 'Hi Ana'", tests=[T("other", "output_of(lambda: debug(lambda: None)())", "CALL <lambda>()\nRETURN None", hidden=True), T("wraps", "add.__name__", "add", hidden=True)],
             hints=["The wrapper prints, calls func, prints again and returns the result.", "repr shows strings in quotes."]),
        task("intermediate", "The call chain", "Write `call_chain(func, *args)` that calls the function and, if it raises, returns the list of function names in the traceback (use `traceback.extract_tb`), or `[]` if it succeeds:\n\n```\n['call_chain', 'outer', 'middle', 'inner']\n[]\n```",
             requirements=["Use traceback.extract_tb(error.__traceback__)."], constraints=MOD, starter="import traceback\n",
             solution="import traceback\n\n\ndef call_chain(func, *args):\n    try:\n        func(*args)\n    except Exception as error:\n        return [frame.name for frame in traceback.extract_tb(error.__traceback__)]\n    return []\n\n\ndef inner(n):\n    return 10 / n\n\n\ndef middle(n):\n    return inner(n)\n\n\ndef outer(n):\n    return middle(n)\n\n\nprint(call_chain(outer, 0))\nprint(call_chain(outer, 2))",
             out="['call_chain', 'outer', 'middle', 'inner']\n[]", tests=[T("direct", "call_chain(int, 'x')", ["call_chain"], hidden=True)],
             hints=["Each frame has a .name.", "The first frame is call_chain itself, where the try is."]),
        task("intermediate", "Compare expected and actual", "Write `first_difference(expected, actual)` that compares two texts line by line and returns `line N: expected 'A', got 'B'` for the first difference (a missing line shows as `'(nothing)'`), or `same`:\n\n```\nline 2: expected 'b = 2', got 'b = 3'\nline 3: expected 'c', got '(nothing)'\nsame\n```",
             requirements=["Handle texts of different lengths."], constraints=MOD, starter="",
             solution="def first_difference(expected, actual):\n    want = expected.split(\"\\n\")\n    got = actual.split(\"\\n\")\n    for number in range(max(len(want), len(got))):\n        a = want[number] if number < len(want) else \"(nothing)\"\n        b = got[number] if number < len(got) else \"(nothing)\"\n        if a != b:\n            return f\"line {number + 1}: expected {a!r}, got {b!r}\"\n    return \"same\"\n\n\nprint(first_difference(\"a = 1\\nb = 2\", \"a = 1\\nb = 3\"))\nprint(first_difference(\"a\\nb\\nc\", \"a\\nb\"))\nprint(first_difference(\"x\", \"x\"))",
             out="line 2: expected 'b = 2', got 'b = 3'\nline 3: expected 'c', got '(nothing)'\nsame", tests=[T("extra line", "first_difference('a', 'a\\nb')", "line 2: expected '(nothing)', got 'b'", hidden=True)],
             hints=["Loop up to the longer length.", "Use '(nothing)' when a text has run out of lines."]),
        task("intermediate", "Check the invariants", "Write `validate_account(account)` that asserts the account's rules and returns True: the balance is never negative (`balance must not be negative`), and the history adds up to the balance (`history doesn't match balance`):\n\n```\nTrue\nhistory doesn't match balance\nbalance must not be negative\n```",
             requirements=["Use assert with these messages."], constraints=MOD, starter="",
             solution="def validate_account(account):\n    assert account[\"balance\"] >= 0, \"balance must not be negative\"\n    assert sum(account[\"history\"]) == account[\"balance\"], \"history doesn't match balance\"\n    return True\n\n\nprint(validate_account({\"balance\": 30, \"history\": [50, -20]}))\nfor account in [{\"balance\": 30, \"history\": [50]}, {\"balance\": -5, \"history\": [-5]}]:\n    try:\n        validate_account(account)\n    except AssertionError as error:\n        print(error)",
             out="True\nhistory doesn't match balance\nbalance must not be negative", tests=[T("empty", "validate_account({'balance': 0, 'history': []})", True, hidden=True), T("message", "_message(validate_account, {'balance': 1, 'history': []})", "history doesn't match balance", hidden=True)],
             hints=["Check the balance first.", "sum(history) should equal the balance."]),
        task("intermediate", "Bisect the versions", "Like `git bisect`: VERSIONS are in order, all good up to some version and all bad after it. Write `first_bad_version(versions, is_good)` using binary search that returns `(version, checks)`, counting calls to is_good:\n\n```\n('1.6', 3)\n```",
             requirements=["Binary search, not a loop over every version."], constraints=MOD, starter="VERSIONS = [\"1.0\", \"1.1\", \"1.2\", \"1.3\", \"1.4\", \"1.5\", \"1.6\", \"1.7\"]\nBROKEN_FROM = \"1.6\"\n\n\ndef works(version):\n    return VERSIONS.index(version) < VERSIONS.index(BROKEN_FROM)\n",
             solution="VERSIONS = [\"1.0\", \"1.1\", \"1.2\", \"1.3\", \"1.4\", \"1.5\", \"1.6\", \"1.7\"]\nBROKEN_FROM = \"1.6\"\n\n\ndef works(version):\n    return VERSIONS.index(version) < VERSIONS.index(BROKEN_FROM)\n\n\ndef first_bad_version(versions, is_good):\n    low, high = 0, len(versions) - 1\n    checks = 0\n    while low < high:\n        mid = (low + high) // 2\n        checks += 1\n        if is_good(versions[mid]):\n            low = mid + 1\n        else:\n            high = mid\n    return versions[low], checks\n\n\nprint(first_bad_version(VERSIONS, works))",
             out="('1.6', 3)", tests=[T("first", "first_bad_version(list('abcdefgh'), lambda v: False)", ["a", 3], hidden=True), T("last", "first_bad_version(list(range(100)), lambda v: v < 99)", [99, 6], hidden=True)],
             hints=["If the middle version is good, the first bad one is after it.", "Otherwise it's the middle one or before."]),
        task("advanced", "Shrink the failing input", "Write `shrink(items, fails)` that makes a failing input as small as possible: try removing each item in turn; if the input still fails without it, leave it out. Repeat until no single item can be removed. Return the small list:\n\n```\n[3, 0]\n['<', '>']\n```",
             requirements=["fails(items) returns True when the bug happens."], constraints=MOD, starter="",
             solution="def shrink(items, fails):\n    items = list(items)\n    changed = True\n    while changed:\n        changed = False\n        for i in range(len(items)):\n            smaller = items[:i] + items[i + 1:]\n            if fails(smaller):\n                items = smaller\n                changed = True\n                break\n    return items\n\n\ndef crashes(numbers):\n    try:\n        for a, b in zip(numbers, numbers[1:]):\n            a / b\n        return False\n    except ZeroDivisionError:\n        return True\n\n\nprint(shrink([5, 2, 8, 3, 0, 9], crashes))\nprint(shrink(list(\"a<b>c\"), lambda chars: \"<\" in chars and \">\" in chars))",
             out="[3, 0]\n['<', '>']", tests=[T("already small", "shrink([1], lambda x: len(x) == 1)", [1], hidden=True), T("count", "shrink(range(10), lambda x: sum(x) >= 17)", [8, 9], hidden=True)],
             hints=["Try the list without item i; keep the smaller list if it still fails.", "Start again after every successful removal."]),
        task("advanced", "Errors with context", "Write `load_settings(lines)` that turns `key=value` lines into a dict with int values. On a bad line raise `SettingsError(\"line N: TEXT\")` **from** the original error, so the cause is kept. Print the error and its cause's type:\n\n```\n{'width': 80, 'height': 24}\nline 2: depth=deep\ncaused by ValueError\n```",
             requirements=["Define class SettingsError(Exception).", "Use raise ... from error."], constraints=MOD, starter="",
             solution="class SettingsError(Exception):\n    pass\n\n\ndef load_settings(lines):\n    settings = {}\n    for number, line in enumerate(lines, start=1):\n        try:\n            key, value = line.split(\"=\")\n            settings[key] = int(value)\n        except ValueError as error:\n            raise SettingsError(f\"line {number}: {line}\") from error\n    return settings\n\n\nprint(load_settings([\"width=80\", \"height=24\"]))\ntry:\n    load_settings([\"width=80\", \"depth=deep\"])\nexcept SettingsError as error:\n    print(error)\n    print(\"caused by\", type(error.__cause__).__name__)",
             out="{'width': 80, 'height': 24}\nline 2: depth=deep\ncaused by ValueError",
             tests=[T("no equals", "[_raises(load_settings, ['a=1', 'b']), _message(load_settings, ['a=1', 'b'])]", ["SettingsError", "line 2: b"], hidden=True),
                    T("raise from", "any(getattr(n, 'cause', None) is not None for n in __import__('ast').walk(_tree()))", True, hidden=True)],
             hints=["Catch ValueError around the split and int().", "raise SettingsError(...) from error keeps the original as __cause__."]),
        task("advanced", "Trace a function's lines", "Write `trace_lines(func, *args)` that records which lines of `func` run, using `sys.settrace`, and returns `(result, line_offsets)` where offsets count from the `def` line (0):\n\n```\n(6, [1, 2, 3, 2, 3, 2, 3, 2, 4])\n```",
             requirements=["Remove the tracer with sys.settrace(None) afterwards."], constraints=MOD, starter="import sys\n",
             solution="import sys\n\n\ndef trace_lines(func, *args):\n    offsets = []\n    first = func.__code__.co_firstlineno\n\n    def tracer(frame, event, arg):\n        if frame.f_code is func.__code__ and event == \"line\":\n            offsets.append(frame.f_lineno - first)\n        return tracer\n\n    sys.settrace(tracer)\n    try:\n        result = func(*args)\n    finally:\n        sys.settrace(None)\n    return result, offsets\n\n\ndef total(numbers):\n    result = 0\n    for n in numbers:\n        result += n\n    return result\n\n\nprint(trace_lines(total, [1, 2, 3]))",
             out="(6, [1, 2, 3, 2, 3, 2, 3, 2, 4])", tests=[T("empty", "trace_lines(total, [])", [0, [1, 2, 4]], hidden=True)],
             hints=["func.__code__.co_firstlineno is the def line.", "The tracer must return itself to keep tracing inside the call."]),
        task("debugging", "Fix: off by one", "`total_to(n)` should add 1 + 2 + ... + n, but it misses n. Fix it:\n\n```\n15\n5050\n```",
             requirements=["Keep the loop."], constraints=MOD,
             starter="def total_to(n):\n    total = 0\n    for number in range(1, n):\n        total += number\n    return total\n\n\nprint(total_to(5))\nprint(total_to(100))\n",
             solution="def total_to(n):\n    total = 0\n    for number in range(1, n + 1):\n        total += number\n    return total\n\n\nprint(total_to(5))\nprint(total_to(100))",
             out="15\n5050", tests=[T("one", "total_to(1)", 1, hidden=True)], hints=["Print each number to see which are added.", "range stops before its end value."]),
        task("debugging", "Fix: the shared default list", "Each call to `add_score` should start a new list unless one is passed, but they all share one. Fix the mutable default argument:\n\n```\n['Ana: 5']\n['Bo: 7']\n```",
             requirements=["Use None as the default."], constraints=MOD,
             starter="def add_score(name, score, scores=[]):\n    scores.append(f\"{name}: {score}\")\n    return scores\n\n\nprint(add_score(\"Ana\", 5))\nprint(add_score(\"Bo\", 7))\n",
             solution="def add_score(name, score, scores=None):\n    if scores is None:\n        scores = []\n    scores.append(f\"{name}: {score}\")\n    return scores\n\n\nprint(add_score(\"Ana\", 5))\nprint(add_score(\"Bo\", 7))",
             out="['Ana: 5']\n['Bo: 7']", tests=[T("passed list", "add_score('C', 1, ['x'])", ["x", "C: 1"], hidden=True)],
             hints=["The default list is created once, when the function is defined.", "Default to None and make a new list inside."]),
        task("real-world", "A calculator that never crashes", "Read lines `A OP B` until `quit`. Print the result, or `Error on line N: TYPE: MESSAGE` for any problem, and keep going. `debug on` makes it also print `DEBUG a=... op=... b=...` before each result:\n\n```\n> 6 / 3\n2.0\n> debug on\n> 5 / 0\nDEBUG a=5.0 op='/' b=0.0\nError on line 3: ZeroDivisionError: float division by zero\n> 2 ^ 3\nDEBUG a=2.0 op='^' b=3.0\nError on line 4: ValueError: unknown operator ^\n> quit\n```",
             requirements=["Write calculate(a, op, b) that raises ValueError for unknown operators."], constraints=MOD + INP, stdin="6 / 3\ndebug on\n5 / 0\n2 ^ 3\nquit\n", starter="",
             solution="def calculate(a, op, b):\n    if op == \"+\":\n        return a + b\n    if op == \"-\":\n        return a - b\n    if op == \"*\":\n        return a * b\n    if op == \"/\":\n        return a / b\n    raise ValueError(f\"unknown operator {op}\")\n\n\ndebug = False\nnumber = 0\nwhile True:\n    line = input(\"> \").strip()\n    number += 1\n    if line == \"quit\":\n        break\n    if line == \"debug on\":\n        debug = True\n        continue\n    try:\n        left, op, right = line.split()\n        a, b = float(left), float(right)\n        if debug:\n            print(f\"DEBUG {a=} {op=} {b=}\")\n        print(calculate(a, op, b))\n    except Exception as error:\n        print(f\"Error on line {number}: {type(error).__name__}: {error}\")",
             out="> 6 / 3\n2.0\n> debug on\n> 5 / 0\nDEBUG a=5.0 op='/' b=0.0\nError on line 3: ZeroDivisionError: float division by zero\n> 2 ^ 3\nDEBUG a=2.0 op='^' b=3.0\nError on line 4: ValueError: unknown operator ^\n> quit", sample_lines=2,
             tests=[T("bad input", "run_program('two + 2\\nquit\\n').split(chr(10))[1]", "Error on line 1: ValueError: could not convert string to float: 'two'", hidden=True), T("calculate", "[calculate(2, '*', 3), _raises(calculate, 1, '%', 2)]", [6, "ValueError"], hidden=True)],
             hints=["Count every line you read, including commands.", "Wrap the parsing and calculation in one try."]),
    ],
    challenge=challenge("Intermediate", "Report every broken row",
        "Check every CSV row `name,age,score` and report each broken one as `row N: TYPE: MESSAGE` (ValueError for bad numbers, `ValueError: expected 3 fields, got K` for the wrong count), then `K of N rows OK`:\n\n```\nrow 2: ValueError: invalid literal for int() with base 10: 'ten'\nrow 4: ValueError: expected 3 fields, got 2\n2 of 4 rows OK\n```",
        requirements=["Write parse_row(text) that raises ValueError."], constraints=MOD, starter="ROWS = [\"Ana,31,88\", \"Bo,ten,70\", \"Cy,25,91\", \"Dee,40\"]\n",
        solution="ROWS = [\"Ana,31,88\", \"Bo,ten,70\", \"Cy,25,91\", \"Dee,40\"]\n\n\ndef parse_row(text):\n    fields = text.split(\",\")\n    if len(fields) != 3:\n        raise ValueError(f\"expected 3 fields, got {len(fields)}\")\n    name, age, score = fields\n    return name, int(age), int(score)\n\n\ngood = 0\nfor number, row in enumerate(ROWS, start=1):\n    try:\n        parse_row(row)\n        good += 1\n    except ValueError as error:\n        print(f\"row {number}: {type(error).__name__}: {error}\")\nprint(f\"{good} of {len(ROWS)} rows OK\")",
        out="row 2: ValueError: invalid literal for int() with base 10: 'ten'\nrow 4: ValueError: expected 3 fields, got 2\n2 of 4 rows OK", tests=[T("parse", "[parse_row('A,1,2'), _message(parse_row, 'a,b,c,d')]", [["A", 1, 2], "expected 3 fields, got 4"], hidden=True)],
        hints=["Check the field count before converting.", "Keep going after each error."]),
)

LOGCFG = 'logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(levelname)s %(name)s: %(message)s", force=True)'

L4 = lesson(
    title="Logging",
    minutes=45,
    objectives=[
        "Explain why logging is better than print for real programs.",
        "Choose the right log level for a message.",
        "Configure logging's level, format and destination.",
        "Use named loggers in each module.",
        "Log errors and send logs to files with handlers.",
    ],
    intro=P("""
        When a program runs on a server at 3 a.m., nobody is watching its prints. **Logging** records what a program does (starting, saving, warning, failing) with a **level**, a **time** and the **place** it came from, so you can find out later what happened.

        Python's built-in `logging` module is used by almost every library and application. Learn it once and you can read and control the logs of everything you use.
    """),
    definition=P("""
        **Logging** means recording events while a program runs. The `logging` module has:

        - **loggers** that your code calls: `logger.info("Saved %s", name)`;
        - **levels** that say how important each message is: DEBUG, INFO, WARNING, ERROR, CRITICAL;
        - **handlers** that decide where messages go (the screen, a file...);
        - **formatters** that decide what each line looks like.

        Unlike `print`, you can switch messages on and off by level and send them anywhere, without touching the code that logs them.
    """),
    why=P("""
        - **Control**: show DEBUG detail while developing, only WARNING and above in production.
        - **History**: logs saved to files tell you what happened before a crash.
        - **Context**: each line can carry the time, level and module automatically.
    """),
    how=P("""
        1. `import logging` and create a logger: `logger = logging.getLogger(__name__)`.
        2. Configure logging **once**, at the start of the program: `logging.basicConfig(level=logging.INFO, format=...)`.
        3. Log with the right level: `logger.debug(...)`, `.info(...)`, `.warning(...)`, `.error(...)`, `.critical(...)`.
        4. Pass values as arguments: `logger.info("Order %s saved", order_id)`.
        5. In an `except` block, use `logger.exception(...)` to include the traceback.
    """),
    syntax=dict(
        code=D('''
            import logging

            logger = logging.getLogger(__name__)
            logging.basicConfig(level=logging.INFO,
                                format="%(asctime)s %(levelname)s %(name)s: %(message)s")
            logger.info("Loaded %d orders", 12)
            try:
                1 / 0
            except ZeroDivisionError:
                logger.exception("Could not calculate the average")
        '''),
        notes=[
            "The built-in logging module.",
            "A logger named after this module.",
            "Configure once: show INFO and above...",
            "...with the time, level, logger name and message.",
            "Values are passed as arguments, not formatted yourself.",
            "Something that fails...",
            "...",
            "...is caught...",
            "...and logged at ERROR level with the full traceback.",
        ],
    ),
    explanation=[
        dict(heading="Why logging", body=P("""
            | print | logging |
            |---|---|
            | always shown | shown or hidden by level |
            | goes to the screen | screen, files, servers... |
            | no context | time, level, module, line |
            | must be deleted later | can stay in the code |

            Use `print` for a program's real output (what the user asked for). Use logging for **information about the running program**: what it's doing, warnings and errors.
        """)),
        dict(heading="Log levels", body=P("""
            | Level | Use for |
            |---|---|
            | `DEBUG` | detail for developers: values, steps |
            | `INFO` | normal events: started, saved, sent |
            | `WARNING` | something unexpected, but the program carries on |
            | `ERROR` | something failed |
            | `CRITICAL` | the program can't continue |

            A logger shows messages **at or above** its level. The default level is WARNING, which is why `logging.info(...)` shows nothing until you configure it.
        """)),
        dict(heading="Configuring logging", body=P("""
            Configure once, at the start of the program (not in library modules):

            ```
            logging.basicConfig(
                level=logging.DEBUG,
                format="%(asctime)s %(levelname)-8s %(name)s: %(message)s",
                filename="app.log",      # or stream=sys.stdout
            )
            ```

            Useful format fields: `%(asctime)s` (time), `%(levelname)s`, `%(name)s` (the logger), `%(message)s`, `%(lineno)d`. `basicConfig` does nothing if logging is already configured, unless you pass `force=True`.

            Write `logger.info("User %s logged in", name)`, not an f-string: the text is only built if the message is actually shown.
        """)),
        dict(heading="Named loggers", body=P("""
            `logging.getLogger(name)` returns a logger with that name; `getLogger(__name__)` names it after the module (like `shop.orders`). Names with dots form a **hierarchy**: `shop.orders` passes its messages up to `shop` and then to the **root** logger, whose handlers print them.

            ```
            logging.getLogger("shop.payments").setLevel(logging.WARNING)   # quieter
            logging.getLogger("urllib3").setLevel(logging.ERROR)            # a noisy library
            ```

            Named loggers let you turn the detail up or down for one part of a program.
        """)),
        dict(heading="Logging exceptions and handlers", body=P("""
            Inside `except`, `logger.exception("message")` logs at ERROR level **and** adds the traceback, so the log shows what went wrong and where.

            **Handlers** send records to destinations, each with its own level and format:

            ```
            screen = logging.StreamHandler()
            screen.setLevel(logging.WARNING)
            log_file = logging.FileHandler("app.log")
            log_file.setLevel(logging.DEBUG)
            logger.addHandler(screen)
            logger.addHandler(log_file)
            ```

            Now everything goes to the file but only warnings reach the screen. `RotatingFileHandler` starts a new file when one gets too big.
        """)),
    ],
    examples=[
        example("First log messages", '''
            import logging
            import sys

            logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(levelname)s %(message)s", force=True)
            logging.debug("Not shown: below INFO")
            logging.info("Server started")
            logging.warning("Disk %d%% full", 91)
        ''', "INFO Server started\nWARNING Disk 91% full", [
            "The logging module.",
            "We log to the screen's standard output here.",
            "Show INFO and above, as 'LEVEL message'; force replaces any earlier setup.",
            "Hidden: DEBUG is below INFO.",
            "A normal event.",
            "%d is filled in with 91; %% is a percent sign.",
        ]),
        example("Levels filter messages", '''
            import logging
            import sys

            logging.basicConfig(stream=sys.stdout, level=logging.WARNING, format="%(levelname)s: %(message)s", force=True)
            for level in [logging.DEBUG, logging.INFO, logging.WARNING, logging.ERROR, logging.CRITICAL]:
                logging.log(level, "a message at level %s", level)
        ''', "WARNING: a message at level 30\nERROR: a message at level 40\nCRITICAL: a message at level 50", [
            "The module.",
            "...",
            "Only WARNING and above.",
            "Levels are numbers: 10, 20, 30, 40, 50.",
            "Log at each level: the first two are filtered out.",
        ]),
        example("Named loggers", '''
            import logging
            import sys

            logging.basicConfig(stream=sys.stdout, level=logging.DEBUG, format="%(levelname)s %(name)s: %(message)s", force=True)
            orders = logging.getLogger("shop.orders")
            payments = logging.getLogger("shop.payments")
            payments.setLevel(logging.WARNING)

            orders.debug("Checking basket of %d items", 3)
            payments.info("Card accepted")
            payments.error("Card %s declined", "...4242")
            shop = logging.getLogger("shop")
            print(orders.parent is shop, shop.parent.name)
        ''', "DEBUG shop.orders: Checking basket of 3 items\nERROR shop.payments: Card ...4242 declined\nTrue root", [
            "The module.",
            "...",
            "Everything from DEBUG, with each logger's name.",
            "A logger for the orders code...",
            "...and one for payments.",
            "Make payments quieter.",
            "Shown: orders allows DEBUG.",
            "Hidden: payments now needs WARNING.",
            "Shown.",
            "The logger for the whole shop.",
            "Dots make a hierarchy: shop.orders → shop → root.",
        ]),
        example("Logging errors", '''
            import logging
            import sys

            logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(levelname)s %(message)s", force=True)
            logger = logging.getLogger("prices")

            def parse_price(text):
                try:
                    return float(text)
                except ValueError as error:
                    logger.error("Bad price %r: %s", text, error)
                    return None

            print([parse_price(t) for t in ["2.5", "free", "4"]])
        ''', "ERROR Bad price 'free': could not convert string to float: 'free'\n[2.5, None, 4.0]", [
            "The module.",
            "...",
            "Show INFO and above.",
            "This module's logger.",
            "A parser that keeps going.",
            "Try to convert...",
            "...",
            "...when it fails...",
            "...log what and why at ERROR level...",
            "...and carry on.",
            "The log line appears while the list is built.",
        ]),
        example("Screen and file handlers", '''
            import logging
            import sys
            from pathlib import Path

            logger = logging.getLogger("backup")
            logger.setLevel(logging.DEBUG)
            screen = logging.StreamHandler(sys.stdout)
            screen.setLevel(logging.WARNING)
            log_file = logging.FileHandler("backup.log", mode="w")
            log_file.setFormatter(logging.Formatter("%(levelname)s %(message)s"))
            logger.addHandler(screen)
            logger.addHandler(log_file)

            logger.debug("Checking %d folders", 3)
            logger.warning("photos is empty")
            log_file.close()
            print("--- backup.log ---")
            print(Path("backup.log").read_text().rstrip())
        ''', "photos is empty\n--- backup.log ---\nDEBUG Checking 3 folders\nWARNING photos is empty", [
            "The module.",
            "...",
            "To read the file back.",
            "A logger for the backup code.",
            "It lets everything through...",
            "...the screen handler...",
            "...only shows warnings.",
            "The file handler...",
            "...records everything, with the level.",
            "Attach both.",
            "...",
            "Only in the file.",
            "On the screen and in the file.",
            "Finish writing the file.",
            "Show what the file holds.",
            "Every message, with its level.",
        ]),
    ],
    applications=[
        dict(title="Web servers", body="Every request is logged with its time, path and status code."),
        dict(title="Scheduled jobs", body="Nightly scripts log to files so failures can be investigated."),
        dict(title="Libraries", body="requests, Django and pandas log through the same module, so you can control their detail."),
        dict(title="Monitoring", body="Tools collect ERROR logs from many servers and raise alerts."),
    ],
    comparison=dict(
        title="Which level?",
        intro="Choosing the level for a message.",
        columns=["Message", "Level"],
        rows=[
            ["x=4, list has 3 items", "DEBUG"],
            ["Server started on port 8000", "INFO"],
            ["Config file missing, using defaults", "WARNING"],
            ["Could not send email to ana@example.com", "ERROR"],
            ["Database unreachable, shutting down", "CRITICAL"],
        ],
    ),
    mistakes=[
        mistake("Expecting INFO messages with no configuration", '''
            import logging
            logging.info("Started")     # nothing appears
        ''', '''
            import logging
            logging.basicConfig(level=logging.INFO)
            logging.info("Started")
        ''', "The default level is WARNING."),
        mistake("Formatting the message yourself", '''
            logger.debug(f"Basket: {expensive_summary(basket)}")
        ''', '''
            logger.debug("Basket: %s", basket)
        ''', "Arguments are only formatted if the message is shown."),
        mistake("Configuring after logging", '''
            logging.warning("Starting")          # sets up a default handler
            logging.basicConfig(level=logging.DEBUG)   # ignored
        ''', '''
            logging.basicConfig(level=logging.DEBUG)
            logging.warning("Starting")
        ''', "basicConfig only works the first time (unless force=True)."),
        mistake("Logging an error without the traceback", '''
            except Exception:
                logger.error("Failed")
        ''', '''
            except Exception:
                logger.exception("Failed")
        ''', "exception() includes what went wrong and where."),
    ],
    best=[
        "Use logging for information about the program, print for its output.",
        "Create loggers with logging.getLogger(__name__).",
        "Configure logging once, at program start.",
        "Pass values as arguments: logger.info('Saved %s', name).",
        "Use logger.exception in except blocks.",
    ],
    summary=[
        "Logging records events with a level, a time and a source.",
        "Levels: DEBUG, INFO, WARNING, ERROR, CRITICAL; the default shows WARNING and above.",
        "basicConfig sets the level, format and destination once.",
        "Named loggers form a hierarchy you can tune part by part.",
        "Handlers send records to the screen, files and more; exception() adds the traceback.",
    ],
    quiz=[
        output('''
            import logging, sys
            logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(levelname)s %(message)s", force=True)
            logging.debug("a")
            logging.info("b")
            logging.error("c")
        ''', ["INFO b\nERROR c", "DEBUG a\nINFO b\nERROR c", "ERROR c"], 0, "DEBUG is below INFO, so only b and c are shown.",
            whys={1: "The level is INFO.", 2: "INFO messages are shown at level INFO."}, topic="Log levels"),
        output('''
            import logging, sys
            logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(name)s|%(message)s", force=True)
            logging.getLogger("shop.cart").info("Added %d items", 2)
        ''', ["shop.cart|Added 2 items", "root|Added 2 items", "shop|Added %d items"], 0, "The format shows the logger's name and the filled-in message.",
            whys={1: "The record keeps the name of the logger that made it.", 2: "%d is replaced by the argument."}, topic="Named loggers"),
        choice("Why doesn't `logging.info(\"Started\")` show anything in a new program?", ["The default level is WARNING", "INFO is broken", "It goes to a file", "You need print as well"], 0,
               "Configure a lower level with basicConfig.", whys={1: "It works once configured.", 2: "The default is the screen (stderr).", 3: "Logging works on its own."}, topic="Log levels"),
        choice("Which level fits `Config file missing, using defaults`?", ["WARNING", "DEBUG", "ERROR", "CRITICAL"], 0,
               "Unexpected, but the program carries on.", whys={1: "It's more important than detail.", 2: "Nothing failed.", 3: "The program continues."}, topic="Log levels"),
        choice("What does `logger.exception(\"Failed\")` add compared with `logger.error(\"Failed\")`?", ["The traceback of the current exception", "A higher level", "An email alert", "Nothing"], 0,
               "Use it inside except blocks.", whys={1: "Both log at ERROR.", 2: "Handlers decide where logs go.", 3: "It includes the traceback."}, topic="Logging exceptions and handlers"),
        choice("When should you use print instead of logging?", ["For the program's actual output to the user", "For errors", "For debug details", "Never"], 0,
               "Logging is for information about the running program.", whys={1: "Log errors.", 2: "Use logger.debug.", 3: "Real output still uses print."}, topic="Why logging"),
        error('''
            import logging
            logger = logging.getLogger("app")
            logger.infos("Ready")
        ''', 2, "The method is info, not infos.", raises="AttributeError", topic="Configuring logging"),
        blanks("Complete the code so it prints `WARNING low stock: 2`.", '''
            import logging, sys
            logging.basicConfig(stream=sys.stdout, ___=logging.INFO, format="%(levelname)s %(message)s", force=True)
            logging.___("low stock: %d", 2)
        ''', ["level", "warning", "info", "stream"], ["level", "warning"], "Set the level; log at WARNING.", expect="WARNING low stock: 2", topic="Configuring logging"),
        match([["DEBUG", "Values and steps for developers"], ["INFO", "Normal events"], ["ERROR", "Something failed"], ["CRITICAL", "The program can't continue"]],
              prompt="Match each level to what it's for.", topic="Log levels"),
        arrange("Arrange the lines so the program prints `INFO ready`.", ["import logging, sys", "logging.basicConfig(stream=sys.stdout, level=logging.INFO, format=\"%(levelname)s %(message)s\", force=True)", "logger = logging.getLogger(\"app\")", "logger.info(\"ready\")"],
                "Configure first, then log.", expect="INFO ready", topic="Configuring logging"),
        write("Log to standard output with the format `%(levelname)s:%(name)s:%(message)s` and level DEBUG, then log `connected` at DEBUG from a logger named `db`:\n\n```\nDEBUG:db:connected\n```", "DEBUG:db:connected", '''
            import logging
            import sys

            logging.basicConfig(stream=sys.stdout, level=logging.DEBUG, format="%(levelname)s:%(name)s:%(message)s", force=True)
            logging.getLogger("db").debug("connected")
        ''', "basicConfig(stream=sys.stdout, level=logging.DEBUG, format=...), then getLogger('db').debug(...).", topic="Named loggers"),
    ],
    tasks=[
        task("easy", "First logs", "Configure logging to standard output at level INFO with the format `%(levelname)s: %(message)s` (use `force=True`), then log `Starting` (INFO), `Low battery: 15%` (WARNING, with 15 passed as an argument) and `Details` (DEBUG, which shouldn't appear):\n\n```\nINFO: Starting\nWARNING: Low battery: 15%\n```",
             requirements=["Pass 15 as an argument."], constraints=MOD, starter="import logging\nimport sys\n",
             solution="import logging\nimport sys\n\nlogging.basicConfig(stream=sys.stdout, level=logging.INFO, format=\"%(levelname)s: %(message)s\", force=True)\nlogging.info(\"Starting\")\nlogging.warning(\"Low battery: %d%%\", 15)\nlogging.debug(\"Details\")",
             out="INFO: Starting\nWARNING: Low battery: 15%", tests=[T("logging calls", "_calls('info') + _calls('warning') + _calls('debug')", 3, hidden=True), T("no print", "_calls('print')", 0, hidden=True)],
             hints=["%% writes a percent sign in a logging message with arguments.", "DEBUG is below INFO, so it's filtered out."]),
        task("easy", "Pick the level", "Write `log_temperature(celsius)` that logs, from a logger named `sensor`: below 0 → WARNING `Freezing: -3°C`, above 40 → ERROR `Too hot: 45°C`, otherwise INFO `OK: 20°C`:\n\n```\nINFO sensor: OK: 20°C\nWARNING sensor: Freezing: -3°C\nERROR sensor: Too hot: 45°C\n```",
             requirements=["Use logger.info/warning/error with arguments."], constraints=MOD, starter="import logging\nimport sys\n\n" + LOGCFG + "\n",
             solution="import logging\nimport sys\n\n" + LOGCFG + "\nlogger = logging.getLogger(\"sensor\")\n\n\ndef log_temperature(celsius):\n    if celsius < 0:\n        logger.warning(\"Freezing: %d°C\", celsius)\n    elif celsius > 40:\n        logger.error(\"Too hot: %d°C\", celsius)\n    else:\n        logger.info(\"OK: %d°C\", celsius)\n\n\nfor value in [20, -3, 45]:\n    log_temperature(value)",
             out="INFO sensor: OK: 20°C\nWARNING sensor: Freezing: -3°C\nERROR sensor: Too hot: 45°C", tests=[T("edges", LOGS("[log_temperature(t) for t in (0, 40, 41)]"), ["INFO sensor OK: 0°C", "INFO sensor OK: 40°C", "ERROR sensor Too hot: 41°C"], hidden=True)],
             hints=["logger = logging.getLogger('sensor')", "One if/elif/else choosing the level."]),
        task("easy", "Arguments, not f-strings", "Rewrite the logging calls so the values are passed as arguments (`%s`, `%d`, `%.2f`) instead of f-strings:\n\n```\nINFO orders: Order 1042 for Ana\nINFO orders: Total £18.50\n```",
             requirements=["No f-strings in logging calls."], constraints=MOD,
             starter="import logging\nimport sys\n\n" + LOGCFG + "\nlogger = logging.getLogger(\"orders\")\norder_id, name, total = 1042, \"Ana\", 18.5\nlogger.info(f\"Order {order_id} for {name}\")\nlogger.info(f\"Total £{total:.2f}\")\n",
             solution="import logging\nimport sys\n\n" + LOGCFG + "\nlogger = logging.getLogger(\"orders\")\norder_id, name, total = 1042, \"Ana\", 18.5\nlogger.info(\"Order %d for %s\", order_id, name)\nlogger.info(\"Total £%.2f\", total)",
             out="INFO orders: Order 1042 for Ana\nINFO orders: Total £18.50", tests=[T("no f-strings", "not _has('JoinedStr')", True, hidden=True)],
             hints=["logger.info('Order %d for %s', order_id, name)", "%.2f formats two decimal places."]),
        task("easy", "A named logger", "Create a logger named `library.loans` and log `Book 'Dune' borrowed by Bo` at INFO with arguments. Then print the logger's parent's name:\n\n```\nINFO library.loans: Book 'Dune' borrowed by Bo\nroot\n```",
             requirements=["Use logging.getLogger('library.loans')."], constraints=MOD, starter="import logging\nimport sys\n\n" + LOGCFG + "\n",
             solution="import logging\nimport sys\n\n" + LOGCFG + "\nloans = logging.getLogger(\"library.loans\")\nloans.info(\"Book %r borrowed by %s\", \"Dune\", \"Bo\")\nprint(loans.parent.name)",
             out="INFO library.loans: Book 'Dune' borrowed by Bo\nroot", tests=[T("logger", "'library.loans' in logging.root.manager.loggerDict", True, hidden=True)],
             hints=["%r shows the title in quotes.", "No logger called 'library' exists, so the parent is root."]),
        task("easy", "Only the important ones", "Configure the level to WARNING and log each of the MESSAGES at its level with `logging.log(level, text)`. Only the warnings and errors should appear:\n\n```\nWARNING: Retrying upload\nERROR: Upload failed\n```",
             requirements=["Use logging.log in a loop."], constraints=MOD,
             starter="import logging\nimport sys\n\nMESSAGES = [(logging.DEBUG, \"Opening file\"), (logging.INFO, \"Uploading\"), (logging.WARNING, \"Retrying upload\"), (logging.ERROR, \"Upload failed\")]\n",
             solution="import logging\nimport sys\n\nMESSAGES = [(logging.DEBUG, \"Opening file\"), (logging.INFO, \"Uploading\"), (logging.WARNING, \"Retrying upload\"), (logging.ERROR, \"Upload failed\")]\n\nlogging.basicConfig(stream=sys.stdout, level=logging.WARNING, format=\"%(levelname)s: %(message)s\", force=True)\nfor level, text in MESSAGES:\n    logging.log(level, text)",
             out="WARNING: Retrying upload\nERROR: Upload failed", tests=[T("loop", "_has('For') and _calls('log') == 1", True, hidden=True)],
             hints=["level=logging.WARNING in basicConfig.", "for level, text in MESSAGES: logging.log(level, text)"]),
        task("intermediate", "Different detail for each part", "Configure DEBUG for everything, then make the `app.web` logger show only WARNING and above while `app.db` shows everything. Log the four messages so the output is:\n\n```\nDEBUG app.db: Query took 12 ms\nWARNING app.web: Slow page /search\n```",
             requirements=["Set the level on the app.web logger only."], constraints=MOD, starter="import logging\nimport sys\n",
             solution="import logging\nimport sys\n\nlogging.basicConfig(stream=sys.stdout, level=logging.DEBUG, format=\"%(levelname)s %(name)s: %(message)s\", force=True)\ndb = logging.getLogger(\"app.db\")\nweb = logging.getLogger(\"app.web\")\nweb.setLevel(logging.WARNING)\n\ndb.debug(\"Query took %d ms\", 12)\nweb.info(\"GET /home\")\nweb.warning(\"Slow page %s\", \"/search\")\nweb.debug(\"Headers sent\")",
             out="DEBUG app.db: Query took 12 ms\nWARNING app.web: Slow page /search", tests=[T("levels", "[logging.getLogger('app.web').level, logging.getLogger('app.db').level]", [30, 0], hidden=True)],
             hints=["web.setLevel(logging.WARNING)", "app.db keeps level NOTSET (0), so the root's DEBUG applies."]),
        task("intermediate", "Log to a file", "Send logs to `app.log` (mode `w`) with the format `%(levelname)s %(message)s` at level DEBUG, log `start`, `step 1` (both DEBUG) and `done` (INFO), close the handlers with `logging.shutdown()`, then print the file:\n\n```\nDEBUG start\nDEBUG step 1\nINFO done\n```",
             requirements=["Use basicConfig with filename and filemode."], constraints=MOD, starter="import logging\n",
             solution="import logging\n\nlogging.basicConfig(filename=\"app.log\", filemode=\"w\", level=logging.DEBUG, format=\"%(levelname)s %(message)s\", force=True)\nlogging.debug(\"start\")\nlogging.debug(\"step 1\")\nlogging.info(\"done\")\nlogging.shutdown()\nwith open(\"app.log\", encoding=\"utf-8\") as log:\n    print(log.read().rstrip())",
             out="DEBUG start\nDEBUG step 1\nINFO done", tests=[T("the file", "_file('app.log')", "DEBUG start\nDEBUG step 1\nINFO done\n", hidden=True)],
             hints=["basicConfig(filename='app.log', filemode='w', ...)", "Read the file after logging.shutdown()."]),
        task("intermediate", "From print to logging", "Replace the prints inside `transfer` with logging from a logger named `bank`: a DEBUG message before, INFO on success and ERROR when the balance is too low. The function returns True or False; only the final results are printed:\n\n```\nDEBUG bank: Transfer 30 from balance 100\nINFO bank: Transferred 30\nDEBUG bank: Transfer 500 from balance 100\nERROR bank: Not enough money: 500 > 100\nTrue False\n```",
             requirements=["No print inside transfer."], constraints=MOD,
             starter="import logging\nimport sys\n\nlogging.basicConfig(stream=sys.stdout, level=logging.DEBUG, format=\"%(levelname)s %(name)s: %(message)s\", force=True)\n\n\ndef transfer(balance, amount):\n    print(\"about to transfer\", amount, \"from\", balance)\n    if amount > balance:\n        print(\"not enough money\")\n        return False\n    print(\"ok\")\n    return True\n\n\nprint(transfer(100, 30), transfer(100, 500))\n",
             solution="import logging\nimport sys\n\nlogging.basicConfig(stream=sys.stdout, level=logging.DEBUG, format=\"%(levelname)s %(name)s: %(message)s\", force=True)\nlogger = logging.getLogger(\"bank\")\n\n\ndef transfer(balance, amount):\n    logger.debug(\"Transfer %d from balance %d\", amount, balance)\n    if amount > balance:\n        logger.error(\"Not enough money: %d > %d\", amount, balance)\n        return False\n    logger.info(\"Transferred %d\", amount)\n    return True\n\n\nprint(transfer(100, 30), transfer(100, 500))",
             out="DEBUG bank: Transfer 30 from balance 100\nINFO bank: Transferred 30\nDEBUG bank: Transfer 500 from balance 100\nERROR bank: Not enough money: 500 > 100\nTrue False",
             tests=[T("logs", LOGS("transfer(5, 5)"), ["DEBUG bank Transfer 5 from balance 5", "INFO bank Transferred 5"], hidden=True), T("one print", "_calls('print')", 1, hidden=True)],
             hints=["logger = logging.getLogger('bank')", "Keep the final print outside the function."]),
        task("intermediate", "Count messages by level", "Write a handler class `CountingHandler(logging.Handler)` whose `emit(record)` counts records by `record.levelname` in a dict `self.counts`. Attach it to the root logger, log the messages, and print the counts:\n\n```\n{'INFO': 2, 'WARNING': 1, 'ERROR': 1}\n```",
             requirements=["Call super().__init__() in __init__."], constraints=MOD, starter="import logging\n",
             solution="import logging\n\n\nclass CountingHandler(logging.Handler):\n    def __init__(self):\n        super().__init__()\n        self.counts = {}\n\n    def emit(self, record):\n        self.counts[record.levelname] = self.counts.get(record.levelname, 0) + 1\n\n\ncounter = CountingHandler()\nroot = logging.getLogger()\nroot.setLevel(logging.INFO)\nroot.addHandler(counter)\nlogging.info(\"start\")\nlogging.warning(\"slow\")\nlogging.info(\"saved\")\nlogging.error(\"failed\")\nlogging.debug(\"hidden\")\nprint(counter.counts)",
             out="{'INFO': 2, 'WARNING': 1, 'ERROR': 1}", tests=[T("fresh", "(lambda h: (logging.getLogger('zz').addHandler(h), logging.getLogger('zz').critical('x'), h.counts)[2])(CountingHandler())", {"CRITICAL": 1}, hidden=True)],
             hints=["emit is called once per record that passes the levels.", "The root logger's level decides which records arrive."]),
        task("intermediate", "Log and carry on", "Write `safe_divide(a, b)` that returns `a / b`, or logs the ERROR `Cannot divide A by B` from a logger named `maths` and returns None:\n\n```\nERROR maths: Cannot divide 5 by 0\n[2.0, None, 0.5]\n```",
             requirements=["Catch ZeroDivisionError."], constraints=MOD, starter="import logging\nimport sys\n\n" + LOGCFG + "\n",
             solution="import logging\nimport sys\n\n" + LOGCFG + "\nlogger = logging.getLogger(\"maths\")\n\n\ndef safe_divide(a, b):\n    try:\n        return a / b\n    except ZeroDivisionError:\n        logger.error(\"Cannot divide %s by %s\", a, b)\n        return None\n\n\nprint([safe_divide(4, 2), safe_divide(5, 0), safe_divide(1, 2)])",
             out="ERROR maths: Cannot divide 5 by 0\n[2.0, None, 0.5]", tests=[T("logged", LOGS("safe_divide(1, 0)"), ["ERROR maths Cannot divide 1 by 0"], hidden=True), T("value", "safe_divide(9, 3)", 3.0, hidden=True)],
             hints=["Log inside the except block.", "The log line appears before the list, because the list is printed once every call has finished."]),
        task("advanced", "Analyse a log file", "Each LOG line is `DATE TIME LEVEL LOGGER: MESSAGE`. Write `log_summary(lines)` returning `(counts by level, the logger with the most ERROR lines)` and print it, followed by every ERROR message:\n\n```\n{'INFO': 3, 'ERROR': 3, 'WARNING': 1}\nmost errors: db\ndb: timeout\nweb: 500 on /cart\ndb: timeout\n```",
             requirements=["Use split with maxsplit."], constraints=MOD,
             starter="LOG = \"\"\"2026-01-05 10:00:01 INFO web: started\n2026-01-05 10:00:04 ERROR db: timeout\n2026-01-05 10:00:09 INFO web: GET /\n2026-01-05 10:01:00 ERROR web: 500 on /cart\n2026-01-05 10:01:30 WARNING db: slow query\n2026-01-05 10:02:00 ERROR db: timeout\n2026-01-05 10:02:05 INFO web: GET /about\"\"\".splitlines()\n",
             solution="LOG = \"\"\"2026-01-05 10:00:01 INFO web: started\n2026-01-05 10:00:04 ERROR db: timeout\n2026-01-05 10:00:09 INFO web: GET /\n2026-01-05 10:01:00 ERROR web: 500 on /cart\n2026-01-05 10:01:30 WARNING db: slow query\n2026-01-05 10:02:00 ERROR db: timeout\n2026-01-05 10:02:05 INFO web: GET /about\"\"\".splitlines()\n\n\ndef parse(line):\n    date, time, level, rest = line.split(\" \", 3)\n    name, message = rest.split(\": \", 1)\n    return level, name, message\n\n\ndef log_summary(lines):\n    counts = {}\n    errors = {}\n    for level, name, _ in map(parse, lines):\n        counts[level] = counts.get(level, 0) + 1\n        if level == \"ERROR\":\n            errors[name] = errors.get(name, 0) + 1\n    worst = max(errors, key=errors.get) if errors else None\n    return counts, worst\n\n\ncounts, worst = log_summary(LOG)\nprint(counts)\nprint(\"most errors:\", worst)\nfor level, name, message in map(parse, LOG):\n    if level == \"ERROR\":\n        print(f\"{name}: {message}\")",
             out="{'INFO': 3, 'ERROR': 3, 'WARNING': 1}\nmost errors: db\ndb: timeout\nweb: 500 on /cart\ndb: timeout", tests=[T("no errors", "log_summary(['2026-01-01 00:00:00 INFO a: b: c'])", [{"INFO": 1}, None], hidden=True)],
             hints=["line.split(' ', 3) gives date, time, level and the rest.", "Split the rest once on ': ' (messages may contain ': ')."]),
        task("advanced", "JSON log lines", "Write `JsonFormatter(logging.Formatter)` whose `format(record)` returns `json.dumps({\"level\": ..., \"logger\": ..., \"message\": record.getMessage()})`. Use it on a stdout handler for the logger `api` and log two messages:\n\n```\n{\"level\": \"INFO\", \"logger\": \"api\", \"message\": \"GET /users 200\"}\n{\"level\": \"WARNING\", \"logger\": \"api\", \"message\": \"slow: 1.8 s\"}\n```",
             requirements=["Override format."], constraints=MOD, starter="import json\nimport logging\nimport sys\n",
             solution="import json\nimport logging\nimport sys\n\n\nclass JsonFormatter(logging.Formatter):\n    def format(self, record):\n        return json.dumps({\"level\": record.levelname, \"logger\": record.name, \"message\": record.getMessage()})\n\n\nhandler = logging.StreamHandler(sys.stdout)\nhandler.setFormatter(JsonFormatter())\nlogger = logging.getLogger(\"api\")\nlogger.setLevel(logging.INFO)\nlogger.addHandler(handler)\nlogger.info(\"GET %s %d\", \"/users\", 200)\nlogger.warning(\"slow: %.1f s\", 1.8)",
             out="{\"level\": \"INFO\", \"logger\": \"api\", \"message\": \"GET /users 200\"}\n{\"level\": \"WARNING\", \"logger\": \"api\", \"message\": \"slow: 1.8 s\"}",
             tests=[T("format", "JsonFormatter().format(logging.LogRecord('x', logging.ERROR, 'f.py', 1, 'n=%d', (5,), None))", "{\"level\": \"ERROR\", \"logger\": \"x\", \"message\": \"n=5\"}", hidden=True)],
             hints=["record.getMessage() fills in the arguments.", "record.levelname and record.name are the other fields."]),
        task("advanced", "Hide card numbers", "Write a `logging.Filter` subclass `MaskCards` whose `filter(record)` replaces any 16-digit number in the message with `************` + its last 4 digits (`record.msg = ...; record.args = ()`) and returns True. Add it to the `payments` logger:\n\n```\nINFO payments: Charging card ************4242 £20\nINFO payments: Refund to ************1881\n```",
             requirements=["Use re.sub on record.getMessage()."], constraints=MOD, starter="import logging\nimport re\nimport sys\n\n" + LOGCFG + "\n",
             solution="import logging\nimport re\nimport sys\n\n" + LOGCFG + "\n\n\nclass MaskCards(logging.Filter):\n    def filter(self, record):\n        record.msg = re.sub(r\"\\d{12}(\\d{4})\", r\"************\\1\", record.getMessage())\n        record.args = ()\n        return True\n\n\npayments = logging.getLogger(\"payments\")\npayments.addFilter(MaskCards())\npayments.info(\"Charging card %s £%d\", \"4111111111114242\", 20)\npayments.info(\"Refund to 5500000000001881\")",
             out="INFO payments: Charging card ************4242 £20\nINFO payments: Refund to ************1881", tests=[T("masked", LOGS("logging.getLogger('payments').info('card %s', '1234567812345678')"), ["INFO payments card ************5678"], hidden=True)],
             hints=["\\d{12}(\\d{4}) captures the last four digits.", "Set record.args = () after building the message yourself."]),
        task("debugging", "Fix: the missing messages", "The INFO messages never appear. Fix the configuration so they do:\n\n```\nINFO: Loading 3 files\nINFO: Done\n```",
             requirements=["Keep the format."], constraints=MOD,
             starter="import logging\nimport sys\n\nlogging.basicConfig(stream=sys.stdout, format=\"%(levelname)s: %(message)s\", force=True)\nlogging.info(\"Loading %d files\", 3)\nlogging.info(\"Done\")\n",
             solution="import logging\nimport sys\n\nlogging.basicConfig(stream=sys.stdout, level=logging.INFO, format=\"%(levelname)s: %(message)s\", force=True)\nlogging.info(\"Loading %d files\", 3)\nlogging.info(\"Done\")",
             out="INFO: Loading 3 files\nINFO: Done", hints=["What level does logging use if you don't set one?", "Add level=logging.INFO."]),
        task("debugging", "Fix: configured too late", "The program logs a warning before configuring logging, so Python sets up its own default (to the error stream) and the later `basicConfig` is ignored. Move the configuration to the top (don't use force here):\n\n```\nWARNING main: Config missing, using defaults\nINFO main: Ready\n```",
             requirements=["No force=True."], constraints=MOD,
             starter="import logging\nimport sys\n\nlogger = logging.getLogger(\"main\")\nlogging.getLogger().handlers.clear()\nlogger.warning(\"Config missing, using defaults\")\nlogging.basicConfig(stream=sys.stdout, level=logging.INFO, format=\"%(levelname)s %(name)s: %(message)s\")\nlogger.info(\"Ready\")\n",
             solution="import logging\nimport sys\n\nlogger = logging.getLogger(\"main\")\nlogging.getLogger().handlers.clear()\nlogging.basicConfig(stream=sys.stdout, level=logging.INFO, format=\"%(levelname)s %(name)s: %(message)s\")\nlogger.warning(\"Config missing, using defaults\")\nlogger.info(\"Ready\")",
             out="WARNING main: Config missing, using defaults\nINFO main: Ready", tests=[T("no force", "'force' not in _SOURCE", True, hidden=True)],
             hints=["The first log message without configuration installs a default.", "Call basicConfig before any logging."]),
        task("real-world", "Order importer with logs", "Read orders `ITEM QTY PRICE` until `done`. Log INFO `Accepted ITEM x QTY` for good lines and WARNING `Skipped line N: TEXT` for bad ones (wrong field count or numbers), from the logger `importer`. At the end log INFO `Imported K orders, total £T`:\n\n```\nOrder: pens 3 1.20\nINFO importer: Accepted pens x 3\nOrder: paper x 4.00\nWARNING importer: Skipped line 2: paper x 4.00\nOrder: ink 2 9.50\nINFO importer: Accepted ink x 2\nOrder: done\nINFO importer: Imported 2 orders, total £22.60\n```",
             requirements=["Write parse_order(text) returning (item, qty, price) or raising ValueError."], constraints=MOD + INP, stdin="pens 3 1.20\npaper x 4.00\nink 2 9.50\ndone\n",
             starter="import logging\nimport sys\n\n" + LOGCFG + "\n",
             solution="import logging\nimport sys\n\n" + LOGCFG + "\nlogger = logging.getLogger(\"importer\")\n\n\ndef parse_order(text):\n    item, qty, price = text.split()\n    return item, int(qty), float(price)\n\n\ntotal = 0\naccepted = 0\nnumber = 0\nwhile True:\n    line = input(\"Order: \").strip()\n    if line == \"done\":\n        break\n    number += 1\n    try:\n        item, qty, price = parse_order(line)\n    except ValueError:\n        logger.warning(\"Skipped line %d: %s\", number, line)\n        continue\n    accepted += 1\n    total += qty * price\n    logger.info(\"Accepted %s x %d\", item, qty)\nlogger.info(\"Imported %d orders, total £%.2f\", accepted, total)",
             out="Order: pens 3 1.20\nINFO importer: Accepted pens x 3\nOrder: paper x 4.00\nWARNING importer: Skipped line 2: paper x 4.00\nOrder: ink 2 9.50\nINFO importer: Accepted ink x 2\nOrder: done\nINFO importer: Imported 2 orders, total £22.60", sample_lines=2,
             tests=[T("parse", "[parse_order('a 1 2'), _raises(parse_order, 'a 1')]", [["a", 1, 2.0], "ValueError"], hidden=True), T("none", "run_program('done\\n').split(chr(10))[-1]", "INFO importer: Imported 0 orders, total £0.00", hidden=True)],
             hints=["Unpacking the wrong number of fields raises ValueError too.", "Keep a line counter for the warning."]),
    ],
    challenge=challenge("Intermediate", "Errors per hour",
        "From log lines `HH:MM LEVEL message`, count ERROR lines per hour with a dict and print the hours in order as `HH:00 N errors`:\n\n```\n09:00 2 errors\n11:00 1 errors\n```",
        requirements=["Ignore other levels."], constraints=MOD, starter="LINES = [\"09:05 ERROR disk full\", \"09:40 INFO saved\", \"09:59 ERROR timeout\", \"10:15 WARNING slow\", \"11:02 ERROR timeout\"]\n",
        solution="LINES = [\"09:05 ERROR disk full\", \"09:40 INFO saved\", \"09:59 ERROR timeout\", \"10:15 WARNING slow\", \"11:02 ERROR timeout\"]\n\n\ndef errors_per_hour(lines):\n    counts = {}\n    for line in lines:\n        time, level, _ = line.split(\" \", 2)\n        if level == \"ERROR\":\n            hour = time[:2]\n            counts[hour] = counts.get(hour, 0) + 1\n    return counts\n\n\nfor hour, count in sorted(errors_per_hour(LINES).items()):\n    print(f\"{hour}:00 {count} errors\")",
        out="09:00 2 errors\n11:00 1 errors", tests=[T("count", "errors_per_hour(['23:59 ERROR x y z'])", {"23": 1}, hidden=True)],
        hints=["split(' ', 2) gives time, level and the message.", "The hour is the first two characters."]),
)

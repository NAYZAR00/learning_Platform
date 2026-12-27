"""Module 03, lessons 5-6: None and Type checking."""
from lib import *

NONE = ["Use what you know so far plus `None`, `is None`, `is not None`, `or` for defaults, `bool()` and `type()`.",
        "Spelling, spaces and capital letters in the output must match exactly."]
TC = ["Use what you know so far plus `type()`, `isinstance()`, `.__name__` and `str.isdigit()`.",
      "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]

L5 = lesson(
    title="None",
    minutes=40,
    objectives=[
        "Explain what `None` means and that its type is `NoneType`.",
        "Use `None` as a placeholder for \"no value yet\".",
        "Test for it with `is None` and `is not None`.",
        "Know that `None` is falsy but is not `0`, `\"\"` or `False`.",
        "Recognise the `TypeError` that comes from using `None` as if it were a value.",
    ],
    intro=P("""
        Sometimes there's simply nothing there. A customer hasn't chosen a delivery date yet. A search found no match. A sensor didn't send a reading. How does a program say "no value"?

        Using `0` or `""` is tempting, but they are real values: a score of 0 is very different from no score at all. Python has a special value for "nothing": `None`.
    """),
    definition=P("""
        `None` is Python's way of saying **"no value"**. It's the only value of the type `NoneType`.

        - `None` is a keyword, written with a capital N.
        - There is exactly **one** `None` object in a running program, so you test for it with `is`: `x is None`.
        - `None` is falsy: `bool(None)` is `False`.
        - Functions that don't return anything give back `None`: `print()` does this.
    """),
    why=P("""
        - **Honest data.** `None` separates "unknown" from real values like 0 or the empty string.
        - **Placeholders.** Variables can start as `None` and be filled in later.
        - **Results that may be missing.** Searches and lookups often return `None` when nothing was found.
        - **Reading errors.** `'NoneType' object has no attribute…` is one of the most common Python error messages; knowing `None` makes it easy to fix.
    """),
    how=P("""
        `None` is a single object that Python creates once. Every `None` in your program is that same object, which is why `is` (same object) is the right test, rather than `==` (equal value).

        Most operations don't work with `None`: `None + 1` raises `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'`. That's usually a sign that a value you expected was never set.

        `None` prints as `None` and converts to the string `"None"` with `str()`.
    """),
    syntax=dict(
        code=D('''
            winner = None                   # no winner yet
            print(winner)                   # None
            print(type(winner))             # <class 'NoneType'>

            print(winner is None)           # True
            print(winner is not None)       # False
            print(bool(winner))             # False

            result = print("Hi")            # print() returns None
            print(result is None)           # True
        '''),
        notes=[
            "Write `None` with a capital N.",
            "Test with `is None` / `is not None`, not `== None`.",
            "`None` is falsy, but `None == 0` and `None == \"\"` are both `False`.",
            "`value or default` replaces a falsy value with a default.",
        ],
    ),
    explanation=[
        dict(heading="A value for \"nothing\"", body=P("""
            `None` represents the absence of a value. It's useful when a variable must exist but doesn't have a meaningful value yet:

            ```
            fastest_lap = None     # no laps driven yet
            ```

            Later code sets it to a real number. Until then, anyone reading it can tell there's no data, which `0` couldn't tell them.
        """)),
        dict(heading="Testing with is", body=P("""
            `x is None` asks "is x the None object?". It's clearer and safer than `x == None`, and it's what PEP 8 recommends. The opposite is `x is not None`.

            You'll study `is` properly with identity operators in Module 4. For now: always use `is` with `None`, and `==` for ordinary values.
        """)),
        dict(heading="None is not zero", body=P("""
            `None` is falsy, like `0`, `""` and `False`, but it isn't equal to any of them: `None == 0` is `False`. This matters: "no score yet" (`None`) and "scored zero" (`0`) both look falsy, but only `is None` tells them apart.
        """)),
        dict(heading="Defaults with or", body=P("""
            `a or b` gives `a` if it's truthy, otherwise `b`. That makes a handy default:

            ```
            name = input("Name: ") or "Guest"
            ```

            If the user just presses Enter, `input()` returns `""`, which is falsy, so `name` becomes `"Guest"`. Be careful: `or` also replaces `0`, so use it only when 0 isn't a valid value.
        """)),
        dict(heading="Where None comes from", body=P("""
            You'll meet `None` from:

            - functions with no `return` (like `print()`), Module 9;
            - lookups that find nothing, such as `dictionary.get("missing")` (Module 8) or a regex search with no match;
            - optional settings that weren't given.

            When you see `'NoneType' object …` in an error, look for the variable that was `None` when you expected a value.
        """)),
    ],
    examples=[
        example("Nothing yet", '''
            winner = None
            print(winner)
            print(type(winner))
        ''', "None\n<class 'NoneType'>", [
            "No winner has been decided yet.",
            "None prints as the word None.",
            "Its type is NoneType.",
        ]),
        example("Testing for None", '''
            score = None
            print(score is None)
            score = 0
            print(score is None)
        ''', "True\nFalse", [
            "No score recorded.",
            "is None says True.",
            "Now there's a real score: zero.",
            "0 is a value, so is None says False.",
        ]),
        example("print() gives back None", '''
            result = print("Saved")
            print(result)
        ''', "Saved\nNone", [
            "print() shows Saved, but returns nothing, so result is None.",
            "Printing result shows None.",
        ]),
        example("None, zero and empty are different", '''
            print(bool(None), bool(0), bool(""))
            print(None == 0, None == "")
        ''', "False False False\nFalse False", [
            "All three are falsy...",
            "...but None isn't equal to 0 or to the empty string.",
        ]),
        example("A default with or", '''
            nickname = input("Nickname: ") or "Guest"
            print("Welcome,", nickname)
        ''', "Nickname: \nWelcome, Guest", [
            "The user just presses Enter: input() gives \"\", which is falsy, so or picks \"Guest\".",
            "The default name is used.",
        ], stdin="\n", note="Type a nickname in the Typed input box and run it again: then the nickname is used."),
    ],
    applications=[
        dict(title="Forms and databases", body="Empty fields are stored as `None` (NULL in SQL), so \"not answered\" differs from 0 or an empty string."),
        dict(title="Search results", body="A search that finds nothing often returns `None`, and the caller checks `if result is None`."),
        dict(title="Optional settings", body="Functions accept `timeout=None` to mean \"no limit\" unless a number is given."),
        dict(title="Data science", body="pandas shows missing values as `None` or NaN; cleaning data means finding and filling them."),
    ],
    comparison=dict(
        title="None and other falsy values",
        intro="All of these are falsy, but they mean different things.",
        columns=["Value", "Type", "Meaning", "`x is None`"],
        rows=[
            ["`None`", "`NoneType`", "No value at all", "True"],
            ["`0`", "`int`", "The number zero", "False"],
            ["`\"\"`", "`str`", "Text with no characters", "False"],
            ["`False`", "`bool`", "The answer \"no\"", "False"],
        ],
    ),
    mistakes=[
        mistake("Lower-case none", '''
            result = none
        ''', '''
            result = None
        ''', "`none` isn't defined: NameError. The keyword is `None`."),
        mistake("Doing maths with None", '''
            total = None
            print(total + 5)
        ''', '''
            total = 0
            print(total + 5)
        ''', "`None + 5` is a TypeError. Start counters at 0; use None only when \"no value\" is the meaning."),
        mistake("Using == None", '''
            print(value == None)
        ''', '''
            print(value is None)
        ''', "It usually works, but `is None` is the correct, recommended test."),
        mistake("Using or when 0 is valid", '''
            goals = 0
            shown = goals or "unknown"   # "unknown"!
        ''', '''
            goals = 0
            shown = goals if goals is not None else "unknown"
        ''', "`or` replaces every falsy value, including 0. (The `if ... else` form is Module 6's ternary operator.)"),
    ],
    best=[
        "Use `None` for \"no value yet\", not 0 or \"\".",
        "Test with `is None` and `is not None`.",
        "Start counters and totals at 0, not None.",
        "Use `value or default` only when no falsy value is valid.",
        "When you see a NoneType error, find where the value should have been set.",
    ],
    summary=[
        "`None` means \"no value\"; its type is `NoneType`.",
        "There's only one `None`, so test with `is None`.",
        "`None` is falsy but not equal to 0, \"\" or False.",
        "Functions without a return value, like `print()`, give `None`.",
        "Operations on `None` usually raise `TypeError`.",
    ],
    quiz=[
        choice("What does `None` represent?", ["The absence of a value", "The number zero", "An empty string", "An error"], 0,
               "None means there is no value.",
               whys={1: "0 is a real number.", 2: "\"\" is a real (empty) string.", 3: "None is a normal value, not an error."}, topic="A value for nothing"),
        output('''
            x = None
            print(type(x))
        ''', ["<class 'NoneType'>", "<class 'None'>", "None"], 0, "The type of None is NoneType.",
            whys={1: "The type is called NoneType.", 2: "type() shows the type, not the value."}, topic="A value for nothing"),
        output('''
            print(None == 0, bool(None))
        ''', ["False False", "True False", "False True"], 0, "None isn't 0, and None is falsy.",
            whys={1: "None is not equal to 0.", 2: "None is falsy."}, topic="None is not zero"),
        output('''
            r = print("A")
            print(r is None)
        ''', ["A\nTrue", "A\nFalse", "True"], 0, "print() shows A and returns None.",
            whys={1: "print() always returns None.", 2: "The first print still shows A."}, topic="Where None comes from"),
        output('''
            name = "" or "Guest"
            print(name)
        ''', ["Guest", "", "False"], 0, "The empty string is falsy, so or picks \"Guest\".",
            whys={1: "or replaces the falsy empty string.", 2: "or returns one of the values, not a boolean."}, topic="Defaults with or"),
        error('''
            bonus = None
            total = 100
            print(total + bonus)
        ''', 2, "Adding None to a number is a TypeError.", raises="TypeError", topic="Where None comes from"),
        blanks("Complete the code so it prints `True`.", '''
            reply = None
            print(reply ___ None)
        ''', ["is", "=", "in", "not"], ["is"], "Test for None with is.", expect="True", topic="Testing with is"),
        match([["None", "No value"], ["0", "The number zero"], ['""', "Empty text"], ["False", "The answer no"]],
              prompt="Match each value to its meaning.", topic="None is not zero"),
        arrange("Arrange the lines so the program prints `False`.", ["choice = None", 'choice = "tea"', "print(choice is None)"],
                "Start with None, set a real value, then test.", expect="False", topic="Testing with is"),
        write("Create `result = None` and print whether it is None using `is`.", "True", '''
            result = None
            print(result is None)
        ''', "print(result is None)", topic="Testing with is"),
    ],
    tasks=[
        task("easy", "No value yet", "Create `fastest_lap = None` and print it and its type:\n\n```\nNone\n<class 'NoneType'>\n```",
             requirements=["Assign `None`."], constraints=NONE, starter="",
             solution='fastest_lap = None\nprint(fastest_lap)\nprint(type(fastest_lap))', out="None\n<class 'NoneType'>",
             tests=[T("creates fastest_lap", "'fastest_lap' in _assigned()", True)], hints=["fastest_lap = None", "type(fastest_lap)"]),
        task("easy", "Is it None?", "With `answer = None`, print `answer is None` and `answer is not None`:\n\n```\nTrue\nFalse\n```",
             requirements=["Use `is` and `is not`."], constraints=NONE, starter="answer = None\n",
             solution='answer = None\nprint(answer is None)\nprint(answer is not None)', out="True\nFalse",
             tests=[T("uses is not", "'is not None' in _SOURCE", True, hidden=True)], hints=["answer is None", "answer is not None"]),
        task("easy", "Falsy but different", "Print `bool(None)`, then whether `None == 0`, then whether `None == False`:\n\n```\nFalse\nFalse\nFalse\n```",
             requirements=["Three lines."], constraints=NONE, starter="",
             solution='print(bool(None))\nprint(None == 0)\nprint(None == False)', out="False\nFalse\nFalse", hints=["bool(None)", "None isn't equal to 0 or False."]),
        task("easy", "What print() returns", "Store the result of `print(\"Hello\")` in `r`, then print `r` and `r is None`:\n\n```\nHello\nNone\nTrue\n```",
             requirements=["Store `print()`'s result."], constraints=NONE, starter="",
             solution='r = print("Hello")\nprint(r)\nprint(r is None)', out="Hello\nNone\nTrue", tests=[T("stores r", "'r' in _assigned()", True)],
             hints=["r = print(\"Hello\")", "print(r is None)"]),
        task("easy", "Fill in later", "Start `delivery_date` as `None`, print whether it is set (`is not None`), then set it to `\"Monday\"` and print the same check and the date:\n\n```\nSet: False\nSet: True\nMonday\n```",
             requirements=["Assign `delivery_date` twice."], constraints=NONE, starter="",
             solution='delivery_date = None\nprint("Set:", delivery_date is not None)\ndelivery_date = "Monday"\nprint("Set:", delivery_date is not None)\nprint(delivery_date)', out="Set: False\nSet: True\nMonday",
             tests=[T("assigned twice", "_assigned().count('delivery_date')", 2, hidden=True)], hints=["delivery_date is not None", "Assign \"Monday\" between the checks."]),
        task("intermediate", "Default name", "Ask for a nickname. If the user just presses Enter, use `\"Guest\"` (use `or`):\n\n```\nNickname: Ana\nWelcome, Ana!\n```",
             requirements=["Use `or` for the default."], constraints=NONE + INP, starter="", stdin="Ana\n",
             solution='nickname = input("Nickname: ") or "Guest"\nprint("Welcome, " + nickname + "!")', out="Nickname: Ana\nWelcome, Ana!",
             tests=[T("works for an empty answer", "run_program('\\n')", "Nickname: \nWelcome, Guest!", hidden=True)], hints=["input(...) or \"Guest\"", "An empty string is falsy."]),
        task("intermediate", "None or zero?", "With `score_a = None` (not played) and `score_b = 0` (played, scored nothing), print for each whether it is falsy and whether it is None:\n\n```\nA falsy: True\nA is None: True\nB falsy: True\nB is None: False\n```",
             requirements=["Use `not` for falsy and `is None`."], constraints=NONE, starter="score_a = None\nscore_b = 0\n",
             solution='score_a = None\nscore_b = 0\nprint("A falsy:", not score_a)\nprint("A is None:", score_a is None)\nprint("B falsy:", not score_b)\nprint("B is None:", score_b is None)', out="A falsy: True\nA is None: True\nB falsy: True\nB is None: False",
             hints=["not score_a is True when score_a is falsy.", "score_b is None"]),
        task("intermediate", "City or unknown", "Ask for a city; an empty answer means unknown. Print the city (or `unknown`) and whether a city was given:\n\n```\nCity: Lima\nCity: Lima\nGiven: True\n```",
             requirements=["Use `or` for the default.", "Use `bool()` for Given."], constraints=NONE + INP, starter="", stdin="Lima\n",
             solution='answer = input("City: ")\nprint("City:", answer or "unknown")\nprint("Given:", bool(answer))', out="City: Lima\nCity: Lima\nGiven: True",
             tests=[T("works for an empty answer", "run_program('\\n')", "City: \nCity: unknown\nGiven: False", hidden=True)], hints=["answer or \"unknown\"", "bool(answer)"]),
        task("intermediate", "Type of nothing", "Print `type(None)`, `str(None)` and `len(str(None))`:\n\n```\n<class 'NoneType'>\nNone\n4\n```",
             requirements=["Three lines."], constraints=NONE, starter="",
             solution='print(type(None))\nprint(str(None))\nprint(len(str(None)))', out="<class 'NoneType'>\nNone\n4", hints=["str(None) is the text \"None\".", "It has 4 characters."]),
        task("intermediate", "The only None", "There's only one `None`. Create `a = None` and `b = None` and print `a is b` and `a == b`:\n\n```\nTrue\nTrue\n```",
             requirements=["Two variables."], constraints=NONE, starter="",
             solution='a = None\nb = None\nprint(a is b)\nprint(a == b)', out="True\nTrue", tests=[T("two variables", "{'a', 'b'} <= set(_assigned())", True)], hints=["a is b", "Both names refer to the same object."]),
        task("advanced", "Optional discount", "Ask for a price and a discount code. An empty code means no discount, stored as `None`; any code gives 10% off. Print:\n\n```\nPrice: 80\nDiscount code: SAVE10\nCode: SAVE10\nTo pay: 72.0\n```\n\nFor an empty code: `Code: None` and the full price.",
             requirements=["Store an empty code as `None` with `or None`.", "Use `is None` / `is not None`."], constraints=NONE + INP, starter="", stdin="80\nSAVE10\n",
             solution='price = float(input("Price: "))\ncode = input("Discount code: ") or None\nprint("Code:", code)\nprint("To pay:", round(price * (1 - 0.1 * (code is not None)), 2))',
             out="Price: 80\nDiscount code: SAVE10\nCode: SAVE10\nTo pay: 72.0", sample_lines=2,
             tests=[T("works for no code", "run_program('80\\n\\n')", "Price: 80\nDiscount code: \nCode: None\nTo pay: 80.0", hidden=True), T("uses None", "'None' in _SOURCE", True, hidden=True)],
             hints=["code = input(...) or None", "(code is not None) is 1 or 0, so price * (1 - 0.1 * (code is not None)) takes 10% off only when there is a code."]),
        task("advanced", "Counting answers", "Ask three yes/no-style questions where an empty answer means \"skipped\". Print how many were answered, using `bool()` and adding the results:\n\n```\nQ1: yes\nQ2: no\nQ3: maybe\nAnswered: 3\n```\n\nIf the user presses Enter at Q2 without typing, it shows `Answered: 2`.",
             requirements=["Add `bool()` results."], constraints=NONE + INP, starter="", stdin="yes\nno\nmaybe\n",
             solution='a = input("Q1: ")\nb = input("Q2: ")\nc = input("Q3: ")\nprint("Answered:", bool(a) + bool(b) + bool(c))', out="Q1: yes\nQ2: no\nQ3: maybe\nAnswered: 3", sample_lines=2,
             tests=[T("works with Q2 skipped", "run_program('yes\\n\\nno\\n')", "Q1: yes\nQ2: \nQ3: no\nAnswered: 2", hidden=True), T("works for all skipped", "run_program('\\n\\n\\n')", "Q1: \nQ2: \nQ3: \nAnswered: 0", hidden=True)],
             hints=["bool(\"\") is False, which counts as 0.", "bool(a) + bool(b) + bool(c)"]),
        task("advanced", "Missing reading", "A weather station sends `None` when a sensor fails. With `morning = 14.5`, `noon = None` and `evening = 11.0`, print how many readings there are and their average, counting only real readings (use `is not None` as 1/0 and `or 0` to add):\n\n```\nReadings: 2\nAverage: 12.75\n```",
             requirements=["Don't type the count or average."], constraints=NONE, starter="morning = 14.5\nnoon = None\nevening = 11.0\n",
             solution='morning = 14.5\nnoon = None\nevening = 11.0\ncount = (morning is not None) + (noon is not None) + (evening is not None)\ntotal = (morning or 0) + (noon or 0) + (evening or 0)\nprint("Readings:", count)\nprint("Average:", total / count)',
             out="Readings: 2\nAverage: 12.75", tests=[T("Python calculates", "_typed(2, 12.75, 25.5)", False, hidden=True)],
             hints=["(noon is not None) is False, which counts as 0.", "noon or 0 gives 0 for a missing reading."]),
        task("debugging", "Fix: lower-case none", "This program stops with a `NameError`. Fix it:\n\n```\nNone\n```",
             requirements=["Keep the variable `result`."], constraints=NONE, starter='result = none\nprint(result)\n',
             solution='result = None\nprint(result)', out="None", hints=["Keywords are case-sensitive.", "None"]),
        task("debugging", "Fix: None in a sum", "This counter starts at `None` and crashes with `TypeError`. Fix it so it prints:\n\n```\nPoints: 15\n```",
             requirements=["Keep the two `+=` lines."], constraints=NONE, starter='points = None\npoints += 10\npoints += 5\nprint("Points:", points)\n',
             solution='points = 0\npoints += 10\npoints += 5\nprint("Points:", points)', out="Points: 15", hints=["Counters start at 0.", "None + 10 isn't allowed."]),
        task("real-world", "Profile summary", "A profile page shows optional details. Ask for a name (required), a phone number and a website (both optional: empty means not given, store as `None`). Print:\n\n```\nName: Ana\nPhone: 555-0199\nWebsite: ana.dev\nPhone given: True\nWebsite given: True\n```\n\nIf the user presses Enter at Phone without typing, it shows `Phone given: False`.",
             requirements=["Optional answers become `None` with `or None`.", "Use `is not None` for the checks."], constraints=NONE + INP, starter="", stdin="Ana\n555-0199\nana.dev\n",
             solution='name = input("Name: ")\nphone = input("Phone: ") or None\nwebsite = input("Website: ") or None\nprint("Phone given:", phone is not None)\nprint("Website given:", website is not None)',
             out="Name: Ana\nPhone: 555-0199\nWebsite: ana.dev\nPhone given: True\nWebsite given: True", sample_lines=2,
             tests=[T("works with no phone", "run_program('Ana\\n\\nana.dev\\n')", "Name: Ana\nPhone: \nWebsite: ana.dev\nPhone given: False\nWebsite given: True", hidden=True), T("works with a phone, no website", "run_program('Bo\\n555-0101\\n\\n')", "Name: Bo\nPhone: 555-0101\nWebsite: \nPhone given: True\nWebsite given: False", hidden=True),
                    T("uses is not None", "_SOURCE.count('is not None') >= 2", True, hidden=True)],
             hints=["phone = input(\"Phone: \") or None", "phone is not None"]),
    ],
    challenge=challenge("Easy", "Best time so far",
        "A race app starts with `best = None` (no time yet). Ask for two lap times in seconds. Print `best` before any lap, then after each lap set `best` to the lap time if `best is None` or the lap is faster. Use `min()` and `or` to keep it on one line per lap: `best = min(lap, best or lap)`.\n\n```\nBest: None\nLap 1: 62.4\nBest: 62.4\nLap 2: 59.8\nBest: 59.8\n```",
        requirements=["Start with `best = None`.", "Update `best` after each lap."], constraints=NONE + INP + ["`min(a, b)` gives the smaller value."], starter="best = None\n", stdin="62.4\n59.8\n",
        solution='best = None\nprint("Best:", best)\nlap = float(input("Lap 1: "))\nbest = min(lap, best or lap)\nprint("Best:", best)\nlap = float(input("Lap 2: "))\nbest = min(lap, best or lap)\nprint("Best:", best)',
        out="Best: None\nLap 1: 62.4\nBest: 62.4\nLap 2: 59.8\nBest: 59.8", sample_lines=2,
        tests=[T("works when lap 2 is slower", "run_program('58\\n61.5\\n')", "Best: None\nLap 1: 58\nBest: 58.0\nLap 2: 61.5\nBest: 58.0", hidden=True)],
        hints=["best or lap is lap while best is None.", "best = min(lap, best or lap)"]),
)

L6 = lesson(
    title="Type checking",
    minutes=45,
    objectives=[
        "Find a value's type with `type()` and its name with `type(x).__name__`.",
        "Check a type with `isinstance()`, including against several types.",
        "Explain why `isinstance()` is usually better than `type(x) == ...`.",
        "Check whether typed text is a whole number with `str.isdigit()` before converting.",
        "Use type checks to understand and fix `TypeError`s.",
    ],
    intro=P("""
        You now know five types: `int`, `float`, `str`, `bool` and `NoneType`. Most bugs in beginners' programs come from a value having a different type than expected: text where a number should be, `None` where a value should be.

        **Type checking** is asking a value "what are you?" before using it. In this lesson you'll learn Python's two tools for that, `type()` and `isinstance()`, and how to check typed input before converting it.
    """),
    definition=P("""
        **Type checking** means finding out, or testing, what type a value has.

        - `type(x)` returns the type itself: `type(3)` is `int`, shown as `<class 'int'>`.
        - `isinstance(x, int)` returns `True` or `False`: is x an `int` (or a subtype of it)?
        - `isinstance(x, (int, float))` checks against several types at once.
        - `type(x).__name__` gives the type's name as a string, such as `'int'`.
    """),
    why=P("""
        - **Fewer crashes.** Checking before converting or calculating avoids `TypeError` and `ValueError`.
        - **Debugging.** Printing `type(x)` is the quickest way to see why an operation fails.
        - **Flexible code.** Functions can behave sensibly whether they get an int or a float.
        - **Validating input.** Everything typed is a string; checking it looks like a number first makes programs friendlier.
    """),
    how=P("""
        Python is **dynamically typed**: variables have no fixed type, but every **value** does. Python checks types when an operation runs: `"3" + 4` fails at that moment, with `TypeError`.

        `type()` gives the exact type. `isinstance()` also accepts **subtypes**: `bool` is a subtype of `int`, so `isinstance(True, int)` is `True`, while `type(True) == int` is `False`. That's why `isinstance()` is the usual choice: it answers "can I treat this as an int?".

        For text, `"42".isdigit()` is `True` only if every character is a digit (and there's at least one). It's `False` for `"-5"`, `"4.5"` and `""`, so it's a check for non-negative whole numbers.
    """),
    syntax=dict(
        code=D('''
            x = 42
            print(type(x))                          # <class 'int'>
            print(type(x).__name__)                 # int
            print(type(x) == int)                   # True

            print(isinstance(x, int))               # True
            print(isinstance(4.5, (int, float)))    # True: either type
            print(isinstance(True, int))            # True: bool is a kind of int

            print("2024".isdigit(), "20.5".isdigit())   # True False
        '''),
        notes=[
            "`type(x)` gives the exact type; `isinstance(x, T)` asks \"is it a T (or a subtype)?\".",
            "Pass a tuple of types to `isinstance()` to accept several.",
            "`.isdigit()` checks text before `int()` converts it.",
            "Type names such as `int` are written without quotes.",
        ],
    ),
    explanation=[
        dict(heading="type()", body=P("""
            `type(value)` returns the value's class. Printed, it shows `<class 'int'>`; `type(value).__name__` gives just `'int'`, which is nicer in messages.

            You can compare it: `type(x) == float`. But this exact comparison ignores subtypes, which is rarely what you want.
        """)),
        dict(heading="isinstance()", body=P("""
            `isinstance(value, type)` returns a boolean. It's the recommended way to test a type because it respects subtypes, and it can check several types at once:

            ```
            isinstance(price, (int, float))   # any kind of number
            ```

            The second argument is a tuple (types in brackets, separated by commas).
        """)),
        dict(heading="The bool surprise", body=P("""
            Because `bool` is built on `int`, `isinstance(True, int)` is `True`. If you need to exclude booleans (for example, a score must be a real number, not `True`), check `type(x) == int` or `isinstance(x, int) and not isinstance(x, bool)`.
        """)),
        dict(heading="Checking text before converting", body=P("""
            `int("abc")` raises `ValueError`. Before converting user input, you can check it:

            - `text.isdigit()`: all characters are digits 0-9 (non-negative whole numbers).
            - `text.isalpha()`: all characters are letters.
            - `text.isspace()`: all characters are spaces.

            In Module 6 you'll use these checks with `if` to ask again; in Module 10, `try`/`except` catches failed conversions.
        """)),
        dict(heading="Duck typing", body=P("""
            Python programmers often prefer to just **use** a value and handle errors, rather than checking types everywhere ("if it walks like a duck and quacks like a duck, it's a duck"). Type checks are most useful at the edges of a program: input, files and data from other systems.
        """)),
    ],
    examples=[
        example("What type is it?", '''
            print(type(7))
            print(type(7.0))
            print(type("7"))
            print(type(7 == 7))
        ''', "<class 'int'>\n<class 'float'>\n<class 'str'>\n<class 'bool'>", [
            "A whole number: int.",
            "A decimal point: float.",
            "Quotes: str.",
            "A comparison: bool.",
        ]),
        example("Type names for messages", '''
            value = 3.5
            print("value is a", type(value).__name__)
        ''', "value is a float", [
            "A float.",
            "__name__ gives the type's name as plain text.",
        ]),
        example("isinstance() with several types", '''
            a, b = 10, "10"
            print(isinstance(a, (int, float)))
            print(isinstance(b, (int, float)))
        ''', "True\nFalse", [
            "An int and a string that looks like one.",
            "a is one of the number types.",
            "b is a str, so False.",
        ]),
        example("type() == vs isinstance()", '''
            flag = True
            print(type(flag) == int)
            print(isinstance(flag, int))
        ''', "False\nTrue", [
            "A boolean.",
            "Its exact type is bool, not int.",
            "But bool is a kind of int, so isinstance() says True.",
        ]),
        example("Checking input before converting", '''
            text = input("Age: ")
            print("Digits only:", text.isdigit())
            print("Type before int():", type(text).__name__)
        ''', "Age: 2O\nDigits only: False\nType before int(): str", [
            "The user typed 2 and a capital O by mistake.",
            "isdigit() spots it: converting would fail.",
            "input() always gives a str.",
        ], stdin="2O\n", note="Change the typed input to 20 and run it again."),
    ],
    applications=[
        dict(title="Input validation", body="Command-line tools check that typed arguments are numbers before using them."),
        dict(title="Data cleaning", body="Data scientists check column types to find numbers stored as text."),
        dict(title="Libraries", body="Library functions use `isinstance()` to accept both ints and floats, or to give clear error messages."),
        dict(title="Type hints and checkers", body="Large projects add type hints (`age: int`) and run tools like mypy to find type errors before the code runs."),
    ],
    comparison=dict(
        title="type() and isinstance()",
        intro="Two ways to ask about a type.",
        columns=["", "`type(x) == T`", "`isinstance(x, T)`"],
        rows=[
            ["Returns", "`True`/`False` (after comparing)", "`True`/`False`"],
            ["Subtypes count?", "No", "Yes"],
            ["`True` and `int`", "False", "True"],
            ["Several types", "Needs `or`", "`isinstance(x, (int, float))`"],
            ["Typical use", "Exact checks, printing a type", "Most type checks"],
        ],
    ),
    mistakes=[
        mistake("Quotes around the type", '''
            print(isinstance(5, "int"))
        ''', '''
            print(isinstance(5, int))
        ''', "The second argument is the type itself, not its name: TypeError."),
        mistake("Comparing with the printed form", '''
            print(type(5) == "<class 'int'>")   # False
        ''', '''
            print(type(5) == int)   # True
        ''', "`type()` returns a type, not text, so comparing with a string is always False."),
        mistake("Forgetting the bool subtype", '''
            done = True
            print(isinstance(done, int))   # True!
        ''', '''
            done = True
            print(type(done) == int)   # False
        ''', "Booleans pass `isinstance(x, int)`. Use an exact check when booleans must be excluded."),
        mistake("Expecting isdigit() to accept negatives and decimals", '''
            print("-5".isdigit(), "2.5".isdigit())   # False False
        ''', '''
            print("5".isdigit(), "25".isdigit())   # True True
        ''', "`isdigit()` accepts only the characters 0-9, so signs and points fail it."),
    ],
    best=[
        "Use `isinstance()` for most type checks.",
        "Pass a tuple to accept several types: `(int, float)`.",
        "Use `type(x).__name__` in messages.",
        "Check typed text (`isdigit()`) before converting it.",
        "When an operation fails, print the types involved first.",
    ],
    summary=[
        "Every value has a type; `type(x)` returns it.",
        "`isinstance(x, T)` checks a type and accepts subtypes.",
        "`bool` is a subtype of `int`.",
        "`type(x).__name__` gives the name as text.",
        "`str.isdigit()` checks whether text holds only digits.",
    ],
    quiz=[
        output('''
            print(type(3 / 3).__name__)
        ''', ["float", "int", "<class 'float'>"], 0, "/ always gives a float, and __name__ gives the plain name.",
            whys={1: "/ always gives a float.", 2: "__name__ gives just the name."}, topic="type()"),
        output('''
            print(isinstance(False, int), type(False) == int)
        ''', ["True False", "False False", "True True"], 0, "bool is a subtype of int, so isinstance says True; the exact type is bool.",
            whys={1: "isinstance accepts subtypes.", 2: "type(False) is bool, not int."}, topic="The bool surprise"),
        output('''
            print(isinstance("5", (int, float)))
        ''', ["False", "True", "5"], 0, "\"5\" is a string, not one of the number types.",
            whys={1: "Quotes make it a str.", 2: "isinstance returns a boolean."}, topic="isinstance()"),
        output('''
            print("007".isdigit(), "".isdigit())
        ''', ["True False", "False False", "True True"], 0, "All digits: True; the empty string has no digits: False.",
            whys={1: "Leading zeros are still digits.", 2: "isdigit() needs at least one character."}, topic="Checking text before converting"),
        choice("Which check is True for both `4` and `4.5`?", ["isinstance(x, (int, float))", "type(x) == int", "isinstance(x, float)", "x.isdigit()"], 0,
               "A tuple of types accepts either.",
               whys={1: "4.5 is a float.", 2: "4 is an int.", 3: "Numbers don't have isdigit(); that's a string method."}, topic="isinstance()"),
        error('''
            x = 12
            print(type(x))
            print(isinstance(x, "int"))
        ''', 2, "The type must be given without quotes: TypeError.", raises="TypeError", topic="isinstance()"),
        blanks("Complete the code so it prints `str`.", '''
            print(type("hi").___)
        ''', ["__name__", "name", "__type__", "__str__"], ["__name__"], "type(x).__name__ is the type's name.", expect="str", topic="type()"),
        match([["type(x)", "The exact type"], ["isinstance(x, T)", "True if x is a T or a subtype"], ["type(x).__name__", "The type's name as text"], ["s.isdigit()", "True if the text is all digits"]],
              prompt="Match each tool to what it gives.", topic="type()"),
        arrange("Arrange the lines so the program prints `True`.", ['text = "2024"', "ok = text.isdigit()", "print(ok)"],
                "Store the text, check it, then print the result.", expect="True", topic="Checking text before converting"),
        write("Print whether `3.0` is an instance of `float`.", "True", '''
            print(isinstance(3.0, float))
        ''', "print(isinstance(3.0, float))", topic="isinstance()"),
    ],
    tasks=[
        task("easy", "Five types", "Print the type names of `5`, `5.0`, `\"5\"`, `5 > 3` and `None`, one per line, using `type(...).__name__`:\n\n```\nint\nfloat\nstr\nbool\nNoneType\n```",
             requirements=["Use `.__name__`."], constraints=TC, starter="",
             solution='print(type(5).__name__)\nprint(type(5.0).__name__)\nprint(type("5").__name__)\nprint(type(5 > 3).__name__)\nprint(type(None).__name__)', out="int\nfloat\nstr\nbool\nNoneType",
             tests=[T("uses __name__", "_SOURCE.count('__name__')", 5, hidden=True)], hints=["type(5).__name__", "The type of None is NoneType."]),
        task("easy", "Is it a number?", "With `a = 12`, `b = 3.5` and `c = \"12\"`, print whether each is an `int` or `float`:\n\n```\nTrue\nTrue\nFalse\n```",
             requirements=["Use `isinstance()` with `(int, float)`."], constraints=TC, starter='a = 12\nb = 3.5\nc = "12"\n',
             solution='a = 12\nb = 3.5\nc = "12"\nprint(isinstance(a, (int, float)))\nprint(isinstance(b, (int, float)))\nprint(isinstance(c, (int, float)))', out="True\nTrue\nFalse",
             tests=[T("three isinstance calls", "_calls('isinstance')", 3, hidden=True)], hints=["isinstance(a, (int, float))", "c is a string."]),
        task("easy", "Exact or not", "With `flag = True`, print `type(flag) == bool`, `type(flag) == int` and `isinstance(flag, int)`:\n\n```\nTrue\nFalse\nTrue\n```",
             requirements=["Two `type()` comparisons and one `isinstance()`."], constraints=TC, starter="flag = True\n",
             solution='flag = True\nprint(type(flag) == bool)\nprint(type(flag) == int)\nprint(isinstance(flag, int))', out="True\nFalse\nTrue",
             hints=["type() gives the exact type.", "isinstance accepts subtypes."]),
        task("easy", "Describe a value", "With `value = 9.81`, print a sentence with the value and its type name:\n\n```\n9.81 is a float\n```",
             requirements=["Use `type(value).__name__`."], constraints=TC, starter="value = 9.81\n",
             solution='value = 9.81\nprint(value, "is a", type(value).__name__)', out="9.81 is a float",
             tests=[T("uses __name__", "'__name__' in _SOURCE", True), T("doesn't type float", "_quoted('float')", False, hidden=True)], hints=["type(value).__name__", "print(value, \"is a\", ...)"]),
        task("easy", "Digits only?", "Print `.isdigit()` for `\"2024\"`, `\"20.5\"`, `\"-3\"` and `\"\"` on one line:\n\n```\nTrue False False False\n```",
             requirements=["Four `isdigit()` calls."], constraints=TC, starter="",
             solution='print("2024".isdigit(), "20.5".isdigit(), "-3".isdigit(), "".isdigit())', out="True False False False",
             tests=[T("four isdigit calls", "_calls('isdigit')", 4, hidden=True)], hints=["\"2024\".isdigit()", "Points and signs aren't digits."]),
        task("intermediate", "Check before converting", "Ask for a quantity and print whether it's all digits and what type `input()` gave:\n\n```\nQuantity: 12\nAll digits: True\nType: str\n```",
             requirements=["Use `.isdigit()` and `type().__name__`."], constraints=TC + INP, starter="", stdin="12\n",
             solution='text = input("Quantity: ")\nprint("All digits:", text.isdigit())\nprint("Type:", type(text).__name__)', out="Quantity: 12\nAll digits: True\nType: str",
             tests=[T("works for twelve", "run_program('twelve\\n')", "Quantity: twelve\nAll digits: False\nType: str", hidden=True)], hints=["text.isdigit()", "input() always gives a str."]),
        task("intermediate", "Before and after", "Ask for a number, convert it with `int()`, and print the type before and after converting:\n\n```\nNumber: 7\nBefore: str\nAfter: int\n```",
             requirements=["Use `type().__name__` twice."], constraints=TC + INP, starter="", stdin="7\n",
             solution='text = input("Number: ")\nnumber = int(text)\nprint("Before:", type(text).__name__)\nprint("After:", type(number).__name__)', out="Number: 7\nBefore: str\nAfter: int",
             tests=[T("works for 100", "run_program('100\\n')", "Number: 100\nBefore: str\nAfter: int", hidden=True)], hints=["Keep both the text and the number.", "type(number).__name__"]),
        task("intermediate", "Results of operations", "Print the type names of `7 + 2`, `7 / 2`, `7 // 2`, `7 * 2.0` and `\"7\" * 2`:\n\n```\nint\nfloat\nint\nfloat\nstr\n```",
             requirements=["Use `type().__name__`."], constraints=TC, starter="",
             solution='print(type(7 + 2).__name__)\nprint(type(7 / 2).__name__)\nprint(type(7 // 2).__name__)\nprint(type(7 * 2.0).__name__)\nprint(type("7" * 2).__name__)', out="int\nfloat\nint\nfloat\nstr",
             hints=["/ always gives a float.", "A string times an int is a repeated string."]),
        task("intermediate", "Letters only", "Ask for a first name and print whether it contains only letters, using `.isalpha()`:\n\n```\nFirst name: Ana\nLetters only: True\n```",
             requirements=["Use `.isalpha()`."], constraints=TC + INP, starter="", stdin="Ana\n",
             solution='name = input("First name: ")\nprint("Letters only:", name.isalpha())', out="First name: Ana\nLetters only: True",
             tests=[T("works for Ana2", "run_program('Ana2\\n')", "First name: Ana2\nLetters only: False", hidden=True), T("works for Ana Lu", "run_program('Ana Lu\\n')", "First name: Ana Lu\nLetters only: False", hidden=True)],
             hints=["name.isalpha()", "Spaces aren't letters."]),
        task("intermediate", "Real numbers only", "A score must be an `int` but not a `bool`. With `a = 7` and `b = True`, print the check for both:\n\n```\n7 valid: True\nTrue valid: False\n```",
             requirements=["Use `isinstance(x, int) and not isinstance(x, bool)`."], constraints=TC, starter="a = 7\nb = True\n",
             solution='a = 7\nb = True\nprint(a, "valid:", isinstance(a, int) and not isinstance(a, bool))\nprint(b, "valid:", isinstance(b, int) and not isinstance(b, bool))', out="7 valid: True\nTrue valid: False",
             tests=[T("uses isinstance with bool", "_SOURCE.count('isinstance') >= 4", True, hidden=True)], hints=["isinstance(a, int) and not isinstance(a, bool)", "Do the same for b."]),
        task("advanced", "Safe conversion", "Ask for an age. If the text is all digits, `int()` is safe. Print the check, then the age next year without ever converting bad text. The trick: `True` is 1 and `False` is 0, so `text * valid` is the text or `\"\"`, and `int(\"0\" + text * valid)` is the age or 0:\n\n```\nAge: 30\nValid: True\nNext year: 31\n```\n\nFor invalid text such as `thirty`, the next year shows `1`.",
             requirements=["Never call `int()` on text that isn't all digits."], constraints=TC + INP, starter="", stdin="30\n",
             solution='text = input("Age: ")\nvalid = text.isdigit()\nprint("Valid:", valid)\nprint("Next year:", int("0" + text * valid) + 1)', out="Age: 30\nValid: True\nNext year: 31",
             tests=[T("works for thirty", "run_program('thirty\\n')", "Age: thirty\nValid: False\nNext year: 1", hidden=True)],
             hints=["text * valid is text when valid is True, and \"\" when False.", "\"0\" + \"\" is \"0\"."]),
        task("advanced", "Type report", "With `items = 42, 3.14, \"hi\", True, None` unpacked into `a, b, c, d, e`, print each value with its type name and whether it's a number (`int` or `float`, and not `bool`):\n\n```\n42 int True\n3.14 float True\nhi str False\nTrue bool False\nNone NoneType False\n```",
             requirements=["Use multiple assignment.", "Use `type().__name__` and `isinstance()`."], constraints=TC, starter="",
             solution='a, b, c, d, e = 42, 3.14, "hi", True, None\nprint(a, type(a).__name__, isinstance(a, (int, float)) and not isinstance(a, bool))\nprint(b, type(b).__name__, isinstance(b, (int, float)) and not isinstance(b, bool))\nprint(c, type(c).__name__, isinstance(c, (int, float)) and not isinstance(c, bool))\nprint(d, type(d).__name__, isinstance(d, (int, float)) and not isinstance(d, bool))\nprint(e, type(e).__name__, isinstance(e, (int, float)) and not isinstance(e, bool))',
             out="42 int True\n3.14 float True\nhi str False\nTrue bool False\nNone NoneType False", sample_lines=2,
             tests=[T("doesn't type the names", "_quoted('NoneType') or _quoted('float')", False, hidden=True)], hints=["a, b, c, d, e = 42, 3.14, \"hi\", True, None", "isinstance(x, (int, float)) and not isinstance(x, bool)"]),
        task("advanced", "Whole or decimal?", "Ask for a number with `float()`. Print it, and whether it's a whole number using the float method `.is_integer()`:\n\n```\nNumber: 4.0\n4.0 whole: True\n```",
             requirements=["Use `.is_integer()`."], constraints=TC + INP, starter="", stdin="4.0\n",
             solution='n = float(input("Number: "))\nprint(n, "whole:", n.is_integer())', out="Number: 4.0\n4.0 whole: True",
             tests=[T("works for 2.5", "run_program('2.5\\n')", "Number: 2.5\n2.5 whole: False", hidden=True), T("works for 7", "run_program('7\\n')", "Number: 7\n7.0 whole: True", hidden=True)],
             hints=["n = float(input(...))", "n.is_integer()"]),
        task("debugging", "Fix: quoted type", "This crashes with `TypeError: isinstance() arg 2 must be a type…`. Fix it:\n\n```\nTrue\n```",
             requirements=["Keep `isinstance()`."], constraints=TC, starter='price = 4.5\nprint(isinstance(price, "float"))\n',
             solution='price = 4.5\nprint(isinstance(price, float))', out="True", hints=["Types are written without quotes.", "float"]),
        task("debugging", "Fix: comparing with text", "This prints `False`, because `type()` doesn't return text. Fix it:\n\n```\nTrue\n```",
             requirements=["Keep the `type()` call."], constraints=TC, starter='n = 10\nprint(type(n) == "int")\n',
             solution='n = 10\nprint(type(n) == int)', out="True", hints=["Compare with the type itself.", "int, without quotes"]),
        task("real-world", "Order form check", "An order form checks its fields. Ask for a product name and a quantity. Print whether the name is letters only, whether the quantity is all digits, and whether the whole form is valid:\n\n```\nProduct: pens\nQuantity: 12\nName OK: True\nQuantity OK: True\nForm valid: True\n```",
             requirements=["Use `.isalpha()` and `.isdigit()`.", "Combine with `and`."], constraints=TC + INP, starter="", stdin="pens\n12\n",
             solution='product = input("Product: ")\nquantity = input("Quantity: ")\nname_ok = product.isalpha()\nquantity_ok = quantity.isdigit()\nprint("Name OK:", name_ok)\nprint("Quantity OK:", quantity_ok)\nprint("Form valid:", name_ok and quantity_ok)',
             out="Product: pens\nQuantity: 12\nName OK: True\nQuantity OK: True\nForm valid: True", sample_lines=2,
             tests=[T("works for a bad quantity", "run_program('pens\\ntwelve\\n')", "Product: pens\nQuantity: twelve\nName OK: True\nQuantity OK: False\nForm valid: False", hidden=True)],
             hints=["name_ok = product.isalpha()", "name_ok and quantity_ok"]),
    ],
    challenge=challenge("Intermediate", "What did you type?",
        "Ask for anything and classify it: print whether it's all digits, all letters, letters and digits only, and its length:\n\n```\nType something: Python3\nDigits: False\nLetters: False\nLetters and digits: True\nLength: 7\n```\n\n`.isalnum()` checks letters and digits together.",
        requirements=["Use `.isdigit()`, `.isalpha()` and `.isalnum()`."], constraints=TC + INP, starter="", stdin="Python3\n",
        solution='text = input("Type something: ")\nprint("Digits:", text.isdigit())\nprint("Letters:", text.isalpha())\nprint("Letters and digits:", text.isalnum())\nprint("Length:", len(text))',
        out="Type something: Python3\nDigits: False\nLetters: False\nLetters and digits: True\nLength: 7", sample_lines=2,
        tests=[T("works for 2024", "run_program('2024\\n')", "Type something: 2024\nDigits: True\nLetters: False\nLetters and digits: True\nLength: 4", hidden=True),
               T("works for hi there", "run_program('hi there\\n')", "Type something: hi there\nDigits: False\nLetters: False\nLetters and digits: False\nLength: 8", hidden=True)],
        hints=["text.isalnum()", "A space is neither a letter nor a digit."]),
)

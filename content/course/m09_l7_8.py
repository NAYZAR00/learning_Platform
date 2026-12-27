"""Module 09, lessons 7-8: Keyword arguments and *args."""
from lib import *
from m09_l1_2 import FN, INP, defines
from m09_l5_6 import no_print_in

HAS_KW = "any(type(n).__name__ == 'Call' and n.keywords for n in __import__('ast').walk(_tree()))"
HAS_STAR = "any(type(n).__name__ == 'FunctionDef' and n.args.vararg for n in __import__('ast').walk(_tree()))"

L7 = lesson(
    title="Keyword arguments",
    minutes=35,
    objectives=[
        "Pass arguments by name with `name=value`.",
        "Mix positional and keyword arguments in the right order.",
        "Skip some default parameters and set others.",
        "Use keyword arguments to make calls readable.",
        "Recognise keyword arguments in built-ins like `print` and `sorted`.",
    ],
    intro=P("""
        Which is clearer: `make_order("tea", 2, True, False)` or `make_order("tea", qty=2, milk=True, sugar=False)`?

        **Keyword arguments** name each value at the call. Order stops mattering, and anyone reading the call knows exactly what each value means.
    """),
    definition=P("""
        A **keyword argument** is an argument passed as `parameter_name=value`:

        ```
        def describe(name, age):
            print(name, "is", age)

        describe(age=14, name="Ana")    # order doesn't matter
        ```

        Arguments without names are **positional**. You've already used keywords: `print("a", end="")`, `sorted(x, reverse=True)`.
    """),
    why=P("""
        - **Readable calls**: `send(to="Ana", urgent=True)` explains itself.
        - **Skip defaults**: set only the option you need.
        - **Fewer order mistakes**: names can't be swapped by accident.
    """),
    how=P("""
        Python first fills parameters from positional arguments, left to right. Then it matches each keyword argument to the parameter with that name. Anything still unfilled uses its default; if there's no default, it's a `TypeError`.

        Rules:

        - Positional arguments must come **before** keyword arguments: `f(1, b=2)` is fine, `f(a=1, 2)` is a `SyntaxError`.
        - A parameter can't get two values: `f(1, a=1)` is a `TypeError`.
        - The name must exist: `f(colour=1)` for a function without `colour` is a `TypeError`.
    """),
    syntax=dict(
        code=D('''
            def order(drink, size="medium", milk=False):
                return f"{size} {drink}" + (" with milk" if milk else "")

            print(order("tea"))
            print(order("coffee", milk=True))
            print(order(size="large", drink="mocha"))
        '''),
        notes=[
            "One required and two optional parameters.",
            "Build the description.",
            "Positional only.",
            "Skip size, set milk by name.",
            "All by name, any order.",
        ],
    ),
    explanation=[
        dict(heading="Naming arguments", body=P("""
            ```
            def rect(width, height):
                return width * height

            rect(width=3, height=4)
            rect(height=4, width=3)    # the same
            ```
        """)),
        dict(heading="Mixing positional and keyword", body=P("""
            ```
            rect(3, height=4)      # fine
            rect(width=3, 4)       # SyntaxError
            ```

            Positional first, then keywords. A common pattern: required values by position, options by name.
        """)),
        dict(heading="Skipping defaults", body=P("""
            ```
            def line(char="-", length=10, end="|"):
                return char * length + end

            line(length=3)        # '---|'
            line(end="")          # '----------'
            ```

            Without keywords you'd have to repeat every earlier default to reach a later one.
        """)),
        dict(heading="Keyword errors", body=P("""
            - `rect(3, width=4)`: `got multiple values for argument 'width'`
            - `rect(3, depth=4)`: `got an unexpected keyword argument 'depth'`
            - `rect(width=3)`: `missing 1 required positional argument: 'height'`
        """)),
        dict(heading="Keywords in built-ins", body=P("""
            | Call | Keyword |
            |---|---|
            | `print("a", "b", sep="-")` | separator |
            | `print("x", end="")` | line ending |
            | `sorted(words, key=len, reverse=True)` | sort options |
            | `round(x, ndigits=2)` | decimal places |
        """)),
    ],
    examples=[
        example("Any order", '''
            def describe(name, age):
                return f"{name} is {age}"

            print(describe("Ana", 14))
            print(describe(age=15, name="Ben"))
        ''', "Ana is 14\nBen is 15", [
            "Two parameters.",
            "Build the text.",
            "Positional.",
            "By name, swapped order.",
        ]),
        example("Skipping a default", '''
            def line(char="-", length=10):
                return char * length

            print(line(length=4))
            print(line("*", length=6))
        ''', "----\n******", [
            "Two defaults.",
            "Repeat.",
            "Keep char, change length.",
            "Positional then keyword.",
        ]),
        example("Readable options", '''
            def order(drink, size="medium", milk=False):
                text = f"{size} {drink}"
                if milk:
                    text += " with milk"
                return text

            print(order("latte", milk=True))
            print(order("tea", size="small"))
        ''', "medium latte with milk\nsmall tea", [
            "Options with defaults.",
            "Start the description.",
            "Optional extra.",
            "Add it.",
            "Return it.",
            "Only milk changed.",
            "Only size changed.",
        ]),
        example("Built-in keywords", '''
            print("a", "b", "c", sep="-")
            print("no newline", end="|")
            print()
            print(sorted(["kiwi", "fig", "banana"], key=len, reverse=True))
        ''', "a-b-c\nno newline|\n['banana', 'kiwi', 'fig']", [
            "sep joins the values.",
            "end replaces the newline.",
            "Finish the line.",
            "Two keywords for sorted.",
        ]),
        example("Mixing styles", '''
            def rect(width, height):
                return width * height

            print(rect(2, height=5))
            print(rect(height=2, width=5))
        ''', "10\n10", [
            "Two parameters.",
            "Area.",
            "Mix: positional first.",
            "All keywords.",
        ]),
    ],
    applications=[
        dict(title="Options", body="`export(data, format=\"csv\", header=True)`."),
        dict(title="Settings", body="`start_game(level=3, sound=False)`."),
        dict(title="Printing", body="`print(..., sep=\", \", end=\"\")`."),
        dict(title="Sorting", body="`sorted(items, key=..., reverse=True)`."),
    ],
    comparison=dict(
        title="Positional versus keyword arguments",
        intro="Calling `def f(a, b=2, c=3):`.",
        columns=["Call", "a", "b", "c"],
        rows=[
            ["`f(1)`", "1", "2", "3"],
            ["`f(1, 5)`", "1", "5", "3"],
            ["`f(1, c=9)`", "1", "2", "9"],
            ["`f(c=9, a=1)`", "1", "2", "9"],
        ],
    ),
    mistakes=[
        mistake("Keyword before positional", '''
            area(width=3, 4)
        ''', '''
            area(3, height=4)
        ''', "Positional arguments must come first: SyntaxError."),
        mistake("Misspelled keyword", '''
            order("tea", mlk=True)
        ''', '''
            order("tea", milk=True)
        ''', "Unknown names raise TypeError."),
        mistake("Giving a value twice", '''
            describe("Ana", name="Ben")
        ''', '''
            describe("Ana", age=14)
        ''', "name already got Ana by position: TypeError."),
        mistake("Long chains of positional flags", '''
            save(data, True, False, True)
        ''', '''
            save(data, backup=True, compress=False, overwrite=True)
        ''', "Name boolean options so the call explains itself."),
    ],
    best=[
        "Pass required values by position, options by keyword.",
        "Always name True/False arguments.",
        "Use the exact parameter names.",
        "Don't mix styles more than needed.",
        "Write keyword arguments without spaces: `milk=True`.",
    ],
    summary=[
        "Keyword arguments are `name=value` at the call.",
        "Their order doesn't matter.",
        "Positional arguments come before keyword ones.",
        "Keywords let you skip some defaults.",
        "Wrong or repeated names raise TypeError.",
    ],
    quiz=[
        output('''
            def show(a, b):
                print(a, b)

            show(b=1, a=2)
        ''', ["2 1", "1 2", "An error"], 0, "a is 2 and b is 1, whatever the order.",
            whys={1: "Keywords match by name.", 2: "Any order is fine."}, topic="Naming arguments"),
        output('''
            def line(c="-", n=5):
                return c * n

            print(line(n=2), line("x", n=1))
        ''', ["-- x", "xx -", "----- x"], 0, "n=2 keeps c as -.",
            whys={1: "c defaults to -.", 2: "n is set to 2."}, topic="Skipping defaults"),
        output('''
            print("a", "b", sep="")
            print("c", end="!")
            print()
        ''', ["ab\nc!", "a b\nc!", "ab\nc\n!"], 0, "sep=\"\" joins with nothing; end replaces the newline.",
            whys={1: "sep is empty.", 2: "end=\"!\" stays on the same line."}, topic="Keywords in built-ins"),
        output('''
            def f(a, b=2, c=3):
                return a + b * c

            print(f(1, c=10))
        ''', ["21", "13", "31"], 0, "1 + 2 * 10.",
            whys={1: "c is 10, not 3.", 2: "* before +."}, topic="Mixing positional and keyword"),
        choice("Which call is a SyntaxError?", ["f(a=1, 2)", "f(1, b=2)", "f(b=2, a=1)", "f(1, 2)"], 0,
               "Positional arguments can't follow keyword ones.",
               whys={1: "Positional then keyword: fine.", 2: "All keywords: fine.", 3: "All positional: fine."}, topic="Mixing positional and keyword"),
        error('''
            def rect(width, height):
                return width * height

            print(rect(3, width=4))
        ''', 3, "width gets 3 by position and 4 by keyword.", raises="TypeError", topic="Keyword errors"),
        blanks("Complete the call so it prints `large tea`.", '''
            def order(drink, size="medium"):
                return f"{size} {drink}"

            print(order("tea", ___="large"))
        ''', ["size", "drink", "large", "medium"], ["size"], "Name the parameter you're setting.", expect="large tea", topic="Skipping defaults"),
        match([["f(1, 2)", "Both positional"], ["f(1, b=2)", "Positional then keyword"], ["f(b=2, a=1)", "Both keyword, any order"], ["f(a=1, 2)", "SyntaxError"]],
              prompt="Match each call to how its arguments are passed.", topic="Mixing positional and keyword"),
        arrange("Arrange the lines so the program prints `***`.", ['def line(c="-", n=5):', "    return c * n", 'print(line(n=3, c="*"))'],
                "Define with defaults, call with keywords.", expect="***", topic="Naming arguments"),
        write('Print the words `red`, `green`, `blue` on one line separated by ` / ` using print\'s `sep` keyword.', "red / green / blue", '''
            print("red", "green", "blue", sep=" / ")
        ''', 'print("red", "green", "blue", sep=" / ")', topic="Keywords in built-ins"),
    ],
    tasks=[
        task("easy", "Call by name", "Call `describe` using keyword arguments only, with age first:\n\n```\nCy is 13\n```",
             requirements=["Both arguments as keywords."], constraints=FN, starter='def describe(name, age):\n    return f"{name} is {age}"\n',
             solution='def describe(name, age):\n    return f"{name} is {age}"\n\nprint(describe(age=13, name="Cy"))', out="Cy is 13", tests=[T("keywords", HAS_KW, True, hidden=True)], hints=["Write name=value for each argument.", "describe(age=13, name=\"Cy\")"]),
        task("easy", "Skip a default", "Call `line` changing only the length to 7:\n\n```\n-------\n```",
             requirements=["Use length=."], constraints=FN, starter='def line(char="-", length=10):\n    return char * length\n',
             solution='def line(char="-", length=10):\n    return char * length\n\nprint(line(length=7))', out="-------", tests=[T("keyword", "'length=7' in _SOURCE.replace(' ', '')", True, hidden=True)], hints=["line(length=7)", "char keeps its default."]),
        task("easy", "print's sep", "Print the date parts joined by `/` using one print and `sep`:\n\n```\n18/12/2026\n```",
             requirements=["Use sep=."], constraints=FN, starter="day, month, year = 18, 12, 2026\n",
             solution='day, month, year = 18, 12, 2026\nprint(day, month, year, sep="/")', out="18/12/2026", tests=[T("sep", "'sep=' in _SOURCE", True, hidden=True)], hints=["sep replaces the space print puts between values.", "print(a, b, c, sep=\"/\")"]),
        task("easy", "print's end", "Print the numbers 1 to 5 on one line separated by commas, using a loop and `end`, then finish the line:\n\n```\n1,2,3,4,5,\n```",
             requirements=["Use end=."], constraints=FN, starter="",
             solution='for n in range(1, 6):\n    print(n, end=",")\nprint()', out="1,2,3,4,5,", tests=[T("end", "'end=' in _SOURCE", True, hidden=True)], hints=["print(n, end=\",\")", "A final print() ends the line."]),
        task("easy", "Sorted by length", "Print the words sorted longest first using `sorted` with `key` and `reverse`:\n\n```\n['banana', 'cherry', 'kiwi', 'fig']\n```",
             requirements=["Use key=len and reverse=True."], constraints=FN, starter='WORDS = ["fig", "banana", "kiwi", "cherry"]\n',
             solution='WORDS = ["fig", "banana", "kiwi", "cherry"]\nprint(sorted(WORDS, key=len, reverse=True))', out="['banana', 'cherry', 'kiwi', 'fig']", hints=["sorted(WORDS, key=len, reverse=True)", "Equal lengths keep their order."]),
        task("intermediate", "Coffee order", "Define `order(drink, size=\"medium\", milk=False, sugar=0)` returning e.g. `small latte, milk, 2 sugars`. Show three orders using keywords:\n\n```\nmedium tea\nlarge latte, milk\nsmall coffee, 2 sugars\n```",
             requirements=["Options by keyword."], constraints=FN, starter="",
             solution='def order(drink, size="medium", milk=False, sugar=0):\n    parts = [f"{size} {drink}"]\n    if milk:\n        parts.append("milk")\n    if sugar:\n        parts.append(f"{sugar} sugar" + ("s" if sugar > 1 else ""))\n    return ", ".join(parts)\n\nprint(order("tea"))\nprint(order("latte", size="large", milk=True))\nprint(order("coffee", sugar=2, size="small"))', out="medium tea\nlarge latte, milk\nsmall coffee, 2 sugars",
             tests=[T("one sugar", "order('tea', sugar=1)", "medium tea, 1 sugar", hidden=True), T("keywords", HAS_KW, True, hidden=True)], hints=["Build a list of parts.", "\", \".join(parts)"]),
        task("intermediate", "Box options", "Define `box(text, border=\"*\", padding=1)` returning a 3-line box. Print `box(\"Hi\")` and `box(\"Hi\", padding=3, border=\"#\")`:\n\n```\n******\n* Hi *\n******\n##########\n#   Hi   #\n##########\n```",
             requirements=["Use keywords in the second call."], constraints=FN, starter="",
             solution='def box(text, border="*", padding=1):\n    inner = " " * padding + text + " " * padding\n    edge = border * (len(inner) + 2)\n    return f"{edge}\\n{border}{inner}{border}\\n{edge}"\n\nprint(box("Hi"))\nprint(box("Hi", padding=3, border="#"))', out="******\n* Hi *\n******\n##########\n#   Hi   #\n##########",
             tests=[T("zero", "box('x', padding=0)", "***\n*x*\n***", hidden=True)], hints=["inner = spaces + text + spaces", "The edge is len(inner) + 2 long."]),
        task("intermediate", "Report line", "Define `report(name, score, out_of=100, show_percent=False)`. Read a name and score and print the line with and without the percentage:\n\n```\nName: Ana\nScore: 42\nAna: 42/50\nAna: 42/50 (84%)\n```\n\n(Use `out_of=50`.)",
             requirements=["Call with out_of= and show_percent= keywords."], constraints=FN + INP, starter="", stdin="Ana\n42\n",
             solution='def report(name, score, out_of=100, show_percent=False):\n    text = f"{name}: {score}/{out_of}"\n    if show_percent:\n        text += f" ({round(score / out_of * 100)}%)"\n    return text\n\nname = input("Name: ")\nscore = int(input("Score: "))\nprint(report(name, score, out_of=50))\nprint(report(name, score, out_of=50, show_percent=True))', out="Name: Ana\nScore: 42\nAna: 42/50\nAna: 42/50 (84%)", sample_lines=2,
             tests=[T("default", "report('Bo', 7)", "Bo: 7/100", hidden=True), T("percent", "report('Bo', 1, 3, True)", "Bo: 1/3 (33%)", hidden=True)], hints=["Add the percentage only when asked.", "round(score / out_of * 100)"]),
        task("intermediate", "Table row", "Print each row of DATA with `print` using `sep=\" | \"`, then a final line `3 rows` using `end` to avoid the newline before printing `!`:\n\n```\nAna | 14 | 9B\nBen | 15 | 10A\nCy | 13 | 8C\n3 rows!\n```",
             requirements=["Use sep and end."], constraints=FN, starter='DATA = [("Ana", 14, "9B"), ("Ben", 15, "10A"), ("Cy", 13, "8C")]\n',
             solution='DATA = [("Ana", 14, "9B"), ("Ben", 15, "10A"), ("Cy", 13, "8C")]\nfor name, age, form in DATA:\n    print(name, age, form, sep=" | ")\nprint(len(DATA), "rows", end="")\nprint("!")', out="Ana | 14 | 9B\nBen | 15 | 10A\nCy | 13 | 8C\n3 rows!",
             tests=[T("sep end", "'sep=' in _SOURCE and 'end=' in _SOURCE", True, hidden=True)], hints=["print(name, age, form, sep=\" | \")", "end=\"\" keeps the line open."]),
        task("intermediate", "Sort records", "Sort the students by mark, highest first, using `sorted` with `key=` and `reverse=` keywords. `MARK` is a helper that returns a record's mark:\n\n```\nCy 91\nAna 85\nBen 70\n```",
             requirements=["Pass key=MARK."], constraints=FN, starter='STUDENTS = [("Ana", 85), ("Ben", 70), ("Cy", 91)]\n\ndef MARK(record):\n    return record[1]\n',
             solution='STUDENTS = [("Ana", 85), ("Ben", 70), ("Cy", 91)]\n\ndef MARK(record):\n    return record[1]\n\nfor name, mark in sorted(STUDENTS, key=MARK, reverse=True):\n    print(name, mark)', out="Cy 91\nAna 85\nBen 70",
             tests=[T("key", "'key=MARK' in _SOURCE.replace(' ', '')", True, hidden=True)], hints=["key=MARK passes the function itself.", "reverse=True"]),
        task("advanced", "Flexible formatter", "Define `fmt_list(items, sep=\", \", last=\" and \", quote=False)` that joins items like English. Show:\n\n```\napples, pears and plums\n\"a\", \"b\" or \"c\"\nsolo\na and b\n```",
             requirements=["Handle 1 and 2 items."], constraints=FN, starter="",
             solution='def fmt_list(items, sep=", ", last=" and ", quote=False):\n    if quote:\n        items = [f\'"{x}"\' for x in items]\n    if len(items) == 1:\n        return items[0]\n    return sep.join(items[:-1]) + last + items[-1]\n\nprint(fmt_list(["apples", "pears", "plums"]))\nprint(fmt_list(["a", "b", "c"], last=" or ", quote=True))\nprint(fmt_list(["solo"]))\nprint(fmt_list(["a", "b"]))',
             out="apples, pears and plums\n\"a\", \"b\" or \"c\"\nsolo\na and b",
             tests=[T("sep", "fmt_list(['x', 'y', 'z'], sep='; ')", "x; y and z", hidden=True)], hints=["sep.join(items[:-1]) + last + items[-1]", "One item: return it alone."]),
        task("advanced", "Ticket builder", "Define `ticket(name, seat, row=\"A\", vip=False, price=10.0)`. Read lines like `Ana 4 row=C vip=yes` (options optional, in any order) until `done`, and print each ticket:\n\n```\nTicket: Ana 4 row=C vip=yes\nAna: seat C4, VIP, £15.00\nTicket: Ben 7\nBen: seat A7, £10.00\nTicket: done\n```\n\n(VIP adds 50% to the price.)",
             requirements=["Build the call from the options."], constraints=FN + INP, starter="", stdin="Ana 4 row=C vip=yes\nBen 7\ndone\n",
             solution='def ticket(name, seat, row="A", vip=False, price=10.0):\n    if vip:\n        price *= 1.5\n    extra = ", VIP" if vip else ""\n    return f"{name}: seat {row}{seat}{extra}, £{price:.2f}"\n\nwhile True:\n    line = input("Ticket: ")\n    if line == "done":\n        break\n    parts = line.split()\n    row = "A"\n    vip = False\n    for option in parts[2:]:\n        key, value = option.split("=")\n        if key == "row":\n            row = value\n        elif key == "vip":\n            vip = value == "yes"\n    print(ticket(parts[0], int(parts[1]), row=row, vip=vip))',
             out="Ticket: Ana 4 row=C vip=yes\nAna: seat C4, VIP, £15.00\nTicket: Ben 7\nBen: seat A7, £10.00\nTicket: done", sample_lines=2,
             tests=[T("price", "ticket('Cy', 1, price=20, vip=True)", "Cy: seat A1, VIP, £30.00", hidden=True), T("order", "run_program('Dee 2 vip=no row=B\\ndone\\n').split(chr(10))[1]", "Dee: seat B2, £10.00", hidden=True)], hints=["Split each option on =.", "Call with row= and vip= keywords."]),
        task("advanced", "Summary options", "Define `summary(nums, places=1, show_min=False, show_max=False)` returning `Mean: M` plus optional `| Min: X` and `| Max: Y`. Read numbers and print three summaries:\n\n```\nNumbers: 3 8 4\nMean: 5.0\nMean: 5.00 | Max: 8\nMean: 5.0 | Min: 3 | Max: 8\n```",
             requirements=["Use keywords in the calls."], constraints=FN + INP, starter="", stdin="3 8 4\n",
             solution='def summary(nums, places=1, show_min=False, show_max=False):\n    text = f"Mean: {sum(nums) / len(nums):.{places}f}"\n    if show_min:\n        text += f" | Min: {min(nums)}"\n    if show_max:\n        text += f" | Max: {max(nums)}"\n    return text\n\nnums = [int(p) for p in input("Numbers: ").split()]\nprint(summary(nums))\nprint(summary(nums, places=2, show_max=True))\nprint(summary(nums, show_min=True, show_max=True))',
             out="Numbers: 3 8 4\nMean: 5.0\nMean: 5.00 | Max: 8\nMean: 5.0 | Min: 3 | Max: 8",
             tests=[T("min only", "summary([1, 2], show_min=True)", "Mean: 1.5 | Min: 1", hidden=True)], hints=["f\"{value:.{places}f}\"", "Add each part only when asked."]),
        task("debugging", "Fix: keyword first", "This is a SyntaxError. Fix the call:\n\n```\n12\n```",
             requirements=["Keep height as a keyword."], constraints=FN, starter="def area(width, height):\n    return width * height\n\nprint(area(height=4, 3))\n",
             solution="def area(width, height):\n    return width * height\n\nprint(area(3, height=4))", out="12", hints=["Positional arguments come first.", "area(3, height=4)"]),
        task("debugging", "Fix: wrong name", "This raises a TypeError: unexpected keyword. Fix the call:\n\n```\nlarge tea\n```",
             requirements=["Keep the function."], constraints=FN, starter='def order(drink, size="medium"):\n    return f"{size} {drink}"\n\nprint(order("tea", sise="large"))\n',
             solution='def order(drink, size="medium"):\n    return f"{size} {drink}"\n\nprint(order("tea", size="large"))', out="large tea", hints=["Check the spelling.", "size="]),
        task("real-world", "Email builder", "Define `email(to, subject, body=\"\", cc=None, urgent=False)` returning the email as lines: `To:`, optional `Cc:`, `Subject:` (with `[URGENT] ` in front when urgent), a blank line and the body. Print two emails:\n\n```\nTo: ana@school.test\nSubject: Trip\n\nBring a packed lunch.\n---\nTo: office@school.test\nCc: head@school.test\nSubject: [URGENT] Heating\n\nIt's broken.\n```",
             requirements=["Call with keyword arguments."], constraints=FN, starter="",
             solution='def email(to, subject, body="", cc=None, urgent=False):\n    lines = [f"To: {to}"]\n    if cc:\n        lines.append(f"Cc: {cc}")\n    prefix = "[URGENT] " if urgent else ""\n    lines.append(f"Subject: {prefix}{subject}")\n    lines.append("")\n    lines.append(body)\n    return "\\n".join(lines)\n\nprint(email("ana@school.test", "Trip", body="Bring a packed lunch."))\nprint("---")\nprint(email("office@school.test", "Heating", body="It\'s broken.", cc="head@school.test", urgent=True))',
             out="To: ana@school.test\nSubject: Trip\n\nBring a packed lunch.\n---\nTo: office@school.test\nCc: head@school.test\nSubject: [URGENT] Heating\n\nIt's broken.",
             tests=[T("plain", "email('a@b.test', 'Hi')", "To: a@b.test\nSubject: Hi\n\n", hidden=True), T("keywords", HAS_KW, True, hidden=True)], hints=["Build a list of lines.", "\"\\n\".join(lines)"]),
    ],
    challenge=challenge("Intermediate", "Countdown timer text",
        "Define `timer(seconds, show_hours=False, sep=\":\")` returning `MM:SS`, or `HH:MM:SS` with show_hours. Read seconds and print three versions:\n\n```\nSeconds: 3725\n62:05\n01:02:05\n01.02.05\n```",
        requirements=["Keyword arguments in the calls."], constraints=FN + INP, starter="", stdin="3725\n",
        solution='def timer(seconds, show_hours=False, sep=":"):\n    if show_hours:\n        h = seconds // 3600\n        m = seconds % 3600 // 60\n        s = seconds % 60\n        return sep.join([f"{h:02}", f"{m:02}", f"{s:02}"])\n    return sep.join([f"{seconds // 60:02}", f"{seconds % 60:02}"])\n\nsecs = int(input("Seconds: "))\nprint(timer(secs))\nprint(timer(secs, show_hours=True))\nprint(timer(secs, sep=".", show_hours=True))',
        out="Seconds: 3725\n62:05\n01:02:05\n01.02.05",
        tests=[T("zero", "timer(0)", "00:00", hidden=True), T("sep", "timer(61, sep='-')", "01-01", hidden=True)],
        hints=["// and % split the time.", ":02 pads with zeros."]),
)

L8 = lesson(
    title="*args",
    minutes=35,
    objectives=[
        "Accept any number of positional arguments with `*args`.",
        "Loop over `args` as a tuple.",
        "Combine regular parameters with `*args`.",
        "Unpack a list into separate arguments with `*` at the call.",
        "Know when *args is a good fit.",
    ],
    intro=P("""
        `print("a")`, `print("a", "b")`, `print("a", "b", "c", "d")`: print takes **any** number of values. So do `max(3, 9, 4)` and `min(...)`.

        With `*args` your functions can do the same.
    """),
    definition=P("""
        A parameter written with a star, `*args`, collects **all extra positional arguments** into a tuple:

        ```
        def total(*numbers):
            return sum(numbers)

        total(1, 2)          # numbers = (1, 2)
        total(5, 5, 5, 5)    # numbers = (5, 5, 5, 5)
        total()              # numbers = ()
        ```

        The name after the star can be anything; `args` is just the convention.
    """),
    why=P("""
        - **Natural calls**: `average(4, 8, 6)` instead of `average([4, 8, 6])`.
        - **Flexible helpers**: logging, formatting and maths functions often take any number of values.
        - **Passing lists on**: `*` at the call spreads a list into separate arguments.
    """),
    how=P("""
        Regular parameters are filled first, then everything left over goes into the star parameter:

        ```
        def greet(greeting, *names):
            for name in names:
                print(greeting, name)

        greet("Hi", "Ana", "Ben")    # greeting="Hi", names=("Ana", "Ben")
        ```

        Inside the function, `args` is an ordinary **tuple**: loop over it, use `len()`, index it.

        At a call, `*` does the opposite: `total(*[1, 2, 3])` is the same as `total(1, 2, 3)`.
    """),
    syntax=dict(
        code=D('''
            def average(*nums):
                if not nums:
                    return 0
                return sum(nums) / len(nums)

            print(average(4, 8, 6))
            scores = [70, 80]
            print(average(*scores))
        '''),
        notes=[
            "nums collects every argument.",
            "No arguments: an empty tuple.",
            "Use it like any tuple.",
            "Call with separate values...",
            "",
            "...or spread a list with *.",
        ],
    ),
    explanation=[
        dict(heading="Collecting arguments", body=P("""
            ```
            def show(*args):
                print(args)

            show(1, "two", 3.0)   # (1, 'two', 3.0)
            show()                # ()
            ```

            Always a tuple, even with one or zero values.
        """)),
        dict(heading="Looping over args", body=P("""
            ```
            def shout(*words):
                for w in words:
                    print(w.upper())
            ```

            Everything you know about tuples applies: `len(args)`, `args[0]`, `sum(args)`, `max(args)`.
        """)),
        dict(heading="Regular parameters with *args", body=P("""
            ```
            def label(title, *items):
                print(title + ":", ", ".join(items))

            label("Fruit", "apple", "pear")
            ```

            Required parameters go before `*args`. Any parameter written **after** `*args` can only be passed by keyword: `def f(*args, sep=" ")`.
        """)),
        dict(heading="Unpacking at the call", body=P("""
            ```
            nums = [3, 9, 4]
            print(max(*nums))      # 9: same as max(3, 9, 4)
            print(*nums)           # 3 9 4
            print(*nums, sep=",")  # 3,9,4
            ```
        """)),
        dict(heading="When to use *args", body=P("""
            Use `*args` when callers naturally list values one by one (`add(1, 2, 3)`). If the data already lives in a list, a normal list parameter is often clearer (`add_all(numbers)`).
        """)),
    ],
    examples=[
        example("Any number of values", '''
            def total(*nums):
                return sum(nums)

            print(total(1, 2))
            print(total(4, 4, 4, 4))
            print(total())
        ''', "3\n16\n0", [
            "Collect every argument.",
            "nums is a tuple.",
            "Two values.",
            "Four values.",
            "None: an empty tuple.",
        ]),
        example("It's a tuple", '''
            def inspect(*args):
                print(type(args).__name__, len(args), args)

            inspect("a", 2)
            inspect()
        ''', "tuple 2 ('a', 2)\ntuple 0 ()", [
            "Any arguments.",
            "Type, length and content.",
            "Two values.",
            "None.",
        ]),
        example("A required parameter first", '''
            def greet(greeting, *names):
                for name in names:
                    print(f"{greeting}, {name}!")

            greet("Hi", "Ana", "Ben")
            greet("Hello")
        ''', "Hi, Ana!\nHi, Ben!", [
            "greeting first, then the rest.",
            "Loop over the rest.",
            "One line each.",
            "greeting=Hi, names=(Ana, Ben).",
            "No names: nothing printed.",
        ]),
        example("Keyword after *args", '''
            def join_all(*words, sep=" "):
                return sep.join(words)

            print(join_all("a", "b", "c"))
            print(join_all("a", "b", "c", sep="-"))
        ''', "a b c\na-b-c", [
            "sep must be given by keyword.",
            "Join the tuple.",
            "Default separator.",
            "Named separator.",
        ]),
        example("Unpacking a list", '''
            def biggest(*nums):
                return max(nums)

            scores = [62, 91, 75]
            print(biggest(*scores))
            print(*scores, sep=" | ")
        ''', "91\n62 | 91 | 75", [
            "Any number of values.",
            "The largest.",
            "A list.",
            "* spreads it into arguments.",
            "Works with print too.",
        ]),
    ],
    applications=[
        dict(title="Maths helpers", body="`average(*values)`, `product(*nums)`."),
        dict(title="Logging", body="`log(level, *messages)`."),
        dict(title="Formatting", body="`bullet_list(*items)`."),
        dict(title="Forwarding", body="`print(*row, sep=\",\")` to print a list as CSV."),
    ],
    comparison=dict(
        title="*args versus a list parameter",
        intro="Two ways to sum values.",
        columns=["", "`def total(*nums)`", "`def total(nums)`"],
        rows=[
            ["Call with values", "`total(1, 2, 3)`", "`total([1, 2, 3])`"],
            ["Call with a list", "`total(*my_list)`", "`total(my_list)`"],
            ["Inside, nums is", "a tuple", "whatever was passed"],
            ["No values", "`total()`", "`total([])`"],
        ],
    ),
    mistakes=[
        mistake("Passing a list without *", '''
            def total(*nums):
                return sum(nums)
            total([1, 2, 3])      # nums = ([1, 2, 3],): TypeError in sum
        ''', '''
            def total(*nums):
                return sum(nums)
            total(*[1, 2, 3])
        ''', "Without * the whole list is one argument."),
        mistake("Required parameter after *args", '''
            def greet(*names, greeting):
                ...
            greet("Ana", "Hi")      # TypeError: greeting missing
        ''', '''
            def greet(greeting, *names):
                ...
            greet("Hi", "Ana")
        ''', "Parameters after *args need keywords."),
        mistake("Trying to change args", '''
            def f(*args):
                args.append(1)       # AttributeError
        ''', '''
            def f(*args):
                items = list(args)
                items.append(1)
        ''', "args is a tuple; convert it to change it."),
        mistake("Forgetting the empty case", '''
            def average(*nums):
                return sum(nums) / len(nums)    # ZeroDivisionError for average()
        ''', '''
            def average(*nums):
                if not nums:
                    return 0
                return sum(nums) / len(nums)
        ''', "*args can be empty."),
    ],
    best=[
        "Call it `*args` unless a clearer name fits (`*numbers`, `*names`).",
        "Handle the empty tuple.",
        "Put required parameters before *args.",
        "Use `*` at the call to pass a list's items.",
        "Prefer a list parameter when callers already have a list.",
    ],
    summary=[
        "`*args` collects extra positional arguments into a tuple.",
        "It can be empty.",
        "Required parameters come first; later ones are keyword-only.",
        "`*list` at a call spreads the items into arguments.",
        "print, max and min use the same idea.",
    ],
    quiz=[
        output('''
            def count(*args):
                return len(args)

            print(count(1, 2, 3), count())
        ''', ["3 0", "1 0", "3 1"], 0, "Three values, then none.",
            whys={1: "Each value goes into the tuple.", 2: "No arguments gives an empty tuple."}, topic="Collecting arguments"),
        output('''
            def f(first, *rest):
                print(first, rest)

            f(1, 2, 3)
        ''', ["1 (2, 3)", "(1, 2, 3) ()", "1 [2, 3]"], 0, "first takes 1; the rest is a tuple.",
            whys={1: "first is filled first.", 2: "rest is a tuple, not a list."}, topic="Regular parameters with *args"),
        output('''
            nums = [4, 1, 7]
            print(*nums)
            print(max(*nums))
        ''', ["4 1 7\n7", "[4, 1, 7]\n7", "4 1 7\n[4, 1, 7]"], 0, "* spreads the list into separate arguments.",
            whys={1: "*nums prints the items, not the list.", 2: "max returns 7."}, topic="Unpacking at the call"),
        output('''
            def join(*words, sep="+"):
                return sep.join(words)

            print(join("a", "b"), join("x", sep="-"))
        ''', ["a+b x", "a b x", "a+b x-"], 0, "One word has no separator.",
            whys={1: "sep defaults to +.", 2: "join adds separators only between items."}, topic="Regular parameters with *args"),
        choice("Inside `def f(*args):`, what type is `args`?", ["tuple", "list", "dict", "str"], 0,
               "*args always collects a tuple.",
               whys={1: "It's a tuple, so it can't be appended to.", 2: "That's **kwargs (next lesson).", 3: "It holds the values, whatever they are."}, topic="Collecting arguments"),
        error('''
            def total(*nums):
                return sum(nums)

            print(total([1, 2]))
        ''', 1, "nums is ([1, 2],), and sum can't add a list to 0. The error is raised inside total.", raises="TypeError", topic="Unpacking at the call"),
        blanks("Complete the code so it prints `6`.", '''
            def product(___nums):
                result = 1
                for n in nums:
                    result *= n
                return result

            print(product(___[1, 2, 3]))
        ''', ["*", "*", "**", "&"], ["*", "*"], "A star in the header and at the call.", expect="6", topic="Unpacking at the call"),
        match([["def f(*args)", "Collects extra values"], ["f(*lst)", "Spreads a list into arguments"], ["args inside f", "A tuple"], ["f()", "args is ()"]],
              prompt="Match each piece to what it means.", topic="Collecting arguments"),
        arrange("Arrange the lines so the program prints `Hi Ana` then `Hi Ben`.", ["def greet(*names):", "    for n in names:", '        print("Hi", n)', 'greet("Ana", "Ben")'],
                "Collect, loop, print, call.", expect="Hi Ana\nHi Ben", topic="Looping over args"),
        write("Define `biggest(*nums)` that returns the largest value, then print `biggest(4, 11, 7)`.", "11", '''
            def biggest(*nums):
                return max(nums)

            print(biggest(4, 11, 7))
        ''', "def biggest(*nums):\n    return max(nums)\n\nprint(biggest(4, 11, 7))", topic="Looping over args"),
    ],
    tasks=[
        task("easy", "Total of anything", "Define `total(*nums)` that returns their sum. Print `total(1, 2, 3)` and `total()`:\n\n```\n6\n0\n```",
             requirements=["Use *nums."], constraints=FN, starter="",
             solution="def total(*nums):\n    return sum(nums)\n\nprint(total(1, 2, 3))\nprint(total())", out="6\n0",
             tests=[T("value", "total(10, 20, 30, 40)", 100, hidden=True), T("star", HAS_STAR, True, hidden=True)], hints=["def total(*nums):", "sum(nums)"]),
        task("easy", "How many?", "Define `count(*items)` that returns how many arguments it got. Print three calls:\n\n```\n3\n1\n0\n```",
             requirements=["Use len."], constraints=FN, starter="",
             solution='def count(*items):\n    return len(items)\n\nprint(count("a", "b", "c"))\nprint(count(5))\nprint(count())', out="3\n1\n0",
             tests=[T("value", "count(*range(7))", 7, hidden=True)], hints=["items is a tuple.", "len(items)"]),
        task("easy", "Shout them all", "Define `shout(*words)` that prints each word in capitals. Call it with three words:\n\n```\nHEY\nYOU\nTHERE\n```",
             requirements=["Loop over the tuple."], constraints=FN, starter="",
             solution='def shout(*words):\n    for w in words:\n        print(w.upper())\n\nshout("hey", "you", "there")', out="HEY\nYOU\nTHERE",
             tests=[T("output", "output_of(shout, 'a', 'b')", "A\nB", hidden=True)], hints=["for w in words:", "w.upper()"]),
        task("easy", "Spread a list", "Use `*` to pass the list to `max` and to `print` with `sep=\", \"`:\n\n```\n91\n62, 91, 75\n```",
             requirements=["Use * at both calls."], constraints=FN, starter="SCORES = [62, 91, 75]\n",
             solution='SCORES = [62, 91, 75]\nprint(max(*SCORES))\nprint(*SCORES, sep=", ")', out="91\n62, 91, 75", tests=[T("star", "_SOURCE.count('*SCORES') >= 2", True, hidden=True)], hints=["max(*SCORES)", "print(*SCORES, sep=\", \")"]),
        task("easy", "Average", "Define `average(*nums)` returning the mean, or 0 with no numbers. Print `average(2, 4, 9)` and `average()`:\n\n```\n5.0\n0\n```",
             requirements=["Handle no arguments."], constraints=FN, starter="",
             solution="def average(*nums):\n    if not nums:\n        return 0\n    return sum(nums) / len(nums)\n\nprint(average(2, 4, 9))\nprint(average())", out="5.0\n0",
             tests=[T("value", "average(1)", 1.0, hidden=True)], hints=["if not nums: return 0", "sum / len"]),
        task("intermediate", "Greeting list", "Define `greet(greeting, *names)` that prints the greeting for each name, or `Nobody to greet` if there are none:\n\n```\nHello, Ana!\nHello, Ben!\nNobody to greet\n```",
             requirements=["A required parameter before *names."], constraints=FN, starter="",
             solution='def greet(greeting, *names):\n    if not names:\n        print("Nobody to greet")\n    for name in names:\n        print(f"{greeting}, {name}!")\n\ngreet("Hello", "Ana", "Ben")\ngreet("Hi")', out="Hello, Ana!\nHello, Ben!\nNobody to greet",
             tests=[T("one", "output_of(greet, 'Yo', 'Cy')", "Yo, Cy!", hidden=True)], hints=["def greet(greeting, *names):", "Check if names is empty."]),
        task("intermediate", "Product", "Define `product(*nums)` returning all numbers multiplied (1 when there are none). Read numbers and pass them with `*`:\n\n```\nNumbers: 2 3 4\nProduct: 24\n```",
             requirements=["Spread the input list with *."], constraints=FN + INP, starter="", stdin="2 3 4\n",
             solution='def product(*nums):\n    result = 1\n    for n in nums:\n        result *= n\n    return result\n\nnums = [int(p) for p in input("Numbers: ").split()]\nprint("Product:", product(*nums))', out="Numbers: 2 3 4\nProduct: 24",
             tests=[T("empty", "product()", 1, hidden=True), T("star call", "'product(*' in _SOURCE", True, hidden=True)], hints=["Start at 1.", "product(*nums)"]),
        task("intermediate", "Bullet list", "Define `bullets(title, *items, marker=\"-\")` returning the title and each item on its own line with the marker:\n\n```\nShopping\n- milk\n- eggs\nSteps\n* mix\n* bake\n```",
             requirements=["marker is keyword-only."], constraints=FN, starter="",
             solution='def bullets(title, *items, marker="-"):\n    lines = [title]\n    for item in items:\n        lines.append(f"{marker} {item}")\n    return "\\n".join(lines)\n\nprint(bullets("Shopping", "milk", "eggs"))\nprint(bullets("Steps", "mix", "bake", marker="*"))', out="Shopping\n- milk\n- eggs\nSteps\n* mix\n* bake",
             tests=[T("empty", "bullets('X')", "X", hidden=True)], hints=["marker comes after *items.", "Join lines with \\n."]),
        task("intermediate", "Longest word", "Define `longest(*words)` returning the longest word (first on a tie), or an empty string when there are none:\n\n```\nbanana\n\n```",
             requirements=["Handle no words."], constraints=FN, starter="",
             solution='def longest(*words):\n    best = ""\n    for w in words:\n        if len(w) > len(best):\n            best = w\n    return best\n\nprint(longest("fig", "banana", "kiwi"))\nprint(longest())', out="banana\n",
             tests=[T("tie", "longest('ab', 'cd')", "ab", hidden=True), T("empty", "longest()", "", hidden=True)], hints=["Start with \"\".", "Replace only when longer."]),
        task("intermediate", "CSV line", "Define `csv_line(*values)` returning the values joined by commas (convert each to a string). Print it for each row:\n\n```\nAna,14,9B\nBen,15,10A\n```",
             requirements=["Call with *row."], constraints=FN, starter='ROWS = [("Ana", 14, "9B"), ("Ben", 15, "10A")]\n',
             solution='ROWS = [("Ana", 14, "9B"), ("Ben", 15, "10A")]\n\ndef csv_line(*values):\n    return ",".join([str(v) for v in values])\n\nfor row in ROWS:\n    print(csv_line(*row))', out="Ana,14,9B\nBen,15,10A",
             tests=[T("value", "csv_line(1, 2.5, 'x')", "1,2.5,x", hidden=True)], hints=["str() each value.", "csv_line(*row)"]),
        task("advanced", "Stats", "Define `stats(*nums)` returning a dictionary with `count`, `min`, `max` and `mean` (1 decimal), or `{\"count\": 0}` with no numbers. Read numbers and print each entry:\n\n```\nNumbers: 4 10 7\ncount: 3\nmin: 4\nmax: 10\nmean: 7.0\n```",
             requirements=["Return a dictionary."], constraints=FN + INP, starter="", stdin="4 10 7\n",
             solution='def stats(*nums):\n    if not nums:\n        return {"count": 0}\n    return {"count": len(nums), "min": min(nums), "max": max(nums), "mean": round(sum(nums) / len(nums), 1)}\n\nnums = [int(p) for p in input("Numbers: ").split()]\nfor key, value in stats(*nums).items():\n    print(f"{key}: {value}")', out="Numbers: 4 10 7\ncount: 3\nmin: 4\nmax: 10\nmean: 7.0",
             tests=[T("empty", "stats()", {"count": 0}, hidden=True), T("value", "stats(1, 2)", {"count": 2, "min": 1, "max": 2, "mean": 1.5}, hidden=True)], hints=["Return a dict.", "stats(*nums)"]),
        task("advanced", "Logger", "Define `log(level, *parts, sep=\" \")` returning `[LEVEL] ` plus the parts (as strings) joined by sep. Print three log lines:\n\n```\n[INFO] Server started on port 8080\n[WARN] Disk at 91 %\n[ERROR] code=500|path=/home\n```",
             requirements=["Level in capitals; sep keyword-only."], constraints=FN, starter="",
             solution='def log(level, *parts, sep=" "):\n    return f"[{level.upper()}] " + sep.join([str(p) for p in parts])\n\nprint(log("info", "Server started on port", 8080))\nprint(log("warn", "Disk at", 91, "%"))\nprint(log("error", "code=500", "path=/home", sep="|"))',
             out="[INFO] Server started on port 8080\n[WARN] Disk at 91 %\n[ERROR] code=500|path=/home",
             tests=[T("no parts", "log('debug')", "[DEBUG] ", hidden=True)], hints=["level.upper()", "sep.join of strings."]),
        task("advanced", "Merge lists", "Define `merge(*lists)` that returns one sorted list of all the items without duplicates. Print a merge of three lists:\n\n```\n[1, 2, 3, 5, 8]\n[]\n```",
             requirements=["Each argument is a list."], constraints=FN, starter="",
             solution="def merge(*lists):\n    items = set()\n    for lst in lists:\n        items.update(lst)\n    return sorted(items)\n\nprint(merge([3, 1], [5, 3, 2], [8, 1]))\nprint(merge())", out="[1, 2, 3, 5, 8]\n[]",
             tests=[T("one", "merge([2, 2, 1])", [1, 2], hidden=True)], hints=["A set removes duplicates.", "sorted(...) returns a list."]),
        task("debugging", "Fix: list without star", "This raises a TypeError. Fix the call, not the function:\n\n```\n15\n```",
             requirements=["Keep *nums."], constraints=FN, starter="def total(*nums):\n    return sum(nums)\n\nvalues = [4, 5, 6]\nprint(total(values))\n",
             solution="def total(*nums):\n    return sum(nums)\n\nvalues = [4, 5, 6]\nprint(total(*values))", out="15", hints=["Without *, the list is one argument.", "total(*values)"]),
        task("debugging", "Fix: empty average", "`average()` crashes with ZeroDivisionError. Make it return 0:\n\n```\n3.0\n0\n```",
             requirements=["Keep *nums."], constraints=FN, starter="def average(*nums):\n    return sum(nums) / len(nums)\n\nprint(average(2, 4))\nprint(average())\n",
             solution="def average(*nums):\n    if not nums:\n        return 0\n    return sum(nums) / len(nums)\n\nprint(average(2, 4))\nprint(average())", out="3.0\n0", hints=["*args can be empty.", "if not nums: return 0"]),
        task("real-world", "Restaurant bill", "Define `bill(*prices, service=0.1, people=1)` returning the amount each person pays (prices plus service, split). Read prices and the number of people and print the share:\n\n```\nPrices: 12.50 8.00 15.25\nPeople: 2\nEach pays: £19.66\n```",
             requirements=["Spread the prices with *; pass people by keyword."], constraints=FN + INP, starter="", stdin="12.50 8.00 15.25\n2\n",
             solution='def bill(*prices, service=0.1, people=1):\n    return sum(prices) * (1 + service) / people\n\nprices = [float(p) for p in input("Prices: ").split()]\npeople = int(input("People: "))\nprint(f"Each pays: £{bill(*prices, people=people):.2f}")',
             out="Prices: 12.50 8.00 15.25\nPeople: 2\nEach pays: £19.66", sample_lines=2,
             tests=[T("no service", "bill(10, 20, service=0)", 30, hidden=True), T("value", "bill(100, people=4)", 27.5, hidden=True)], hints=["sum(prices) * (1 + service) / people", "bill(*prices, people=people)"]),
    ],
    challenge=challenge("Intermediate", "Table printer",
        "Define `table(*rows, width=8)` that prints each row's cells left-aligned in columns of the given width (strip the trailing spaces). Print the header and two rows:\n\n```\nName    Age     Form\nAna     14      9B\nBen     15      10A\n```",
        requirements=["Each row is a tuple passed as its own argument."], constraints=FN, starter="",
        solution='def table(*rows, width=8):\n    for row in rows:\n        line = "".join([f"{str(cell):<{width}}" for cell in row])\n        print(line.rstrip())\n\ntable(("Name", "Age", "Form"), ("Ana", 14, "9B"), ("Ben", 15, "10A"))',
        out="Name    Age     Form\nAna     14      9B\nBen     15      10A",
        tests=[T("width", "output_of(table, ('a', 'b'), width=3)", "a  b", hidden=True)],
        hints=["f\"{cell:<{width}}\"", "rstrip() removes the trailing spaces."]),
)

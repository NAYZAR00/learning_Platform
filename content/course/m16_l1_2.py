"""Module 16, lessons 1-2: Clean code and PEP 8."""
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD

# Hidden style tests shared by Module 16.
SNAKE = T("function names in snake_case",
          "all(__import__('re').fullmatch('[a-z_][a-z0-9_]*', n.name) for n in __import__('ast').walk(_tree()) if isinstance(n, __import__('ast').FunctionDef))",
          True, hidden=True)
SHORT = T("lines of at most 79 characters", "max(map(len, _SOURCE.splitlines()), default=0) <= 79", True, hidden=True)
FOUR = T("indented with 4 spaces", "all('\\t' not in l and (len(l) - len(l.lstrip(' '))) % 4 == 0 for l in _SOURCE.splitlines())", True, hidden=True)
NO_NESTED_IF = T("no if inside another if",
                 "not any(isinstance(c, __import__('ast').If) for n in __import__('ast').walk(_tree()) if isinstance(n, __import__('ast').If) for c in n.body)",
                 True, hidden=True)

L1 = lesson(
    title="Clean code",
    minutes=40,
    objectives=[
        "Choose names that explain what values and functions are for.",
        "Split long code into small functions that each do one job.",
        "Remove repetition with loops, functions and named constants.",
        "Flatten nested conditions with guard clauses.",
        "Write comments and docstrings that help the next reader.",
    ],
    intro=P("""
        Code is read far more often than it is written: by teammates, by reviewers and by you in six months' time. **Clean code** is code that is easy to read, easy to change and hard to break.

        You already know enough Python to write almost anything. This module is about writing it like a professional, and this lesson starts with the everyday habits: good names, small functions, no repetition, simple conditions and helpful comments.
    """),
    definition=P("""
        **Clean code** does what it says, says what it does and contains nothing surprising. In practice:

        - names explain **what** something is (`unpaid_invoices`, not `l2`);
        - each function does **one** job and is short enough to read at a glance;
        - every fact lives in **one** place (a constant, a function), so a change is made once;
        - conditions are flat and the normal path is easy to follow;
        - comments explain **why**, docstrings explain **how to use** it.
    """),
    why=P("""
        - **Fewer bugs**: clear code hides fewer mistakes.
        - **Faster changes**: you find the right place to edit, and edit it once.
        - **Teamwork**: others can review and extend your code without asking you.
    """),
    how=P("""
        1. Rename anything whose purpose isn't obvious from its name.
        2. When a function does several things, move each thing into its own function.
        3. When you copy and paste, make a loop, a function or a constant instead.
        4. Handle special cases first and `return` early, so the main path isn't nested.
        5. Add a docstring to every function and a comment wherever the reason isn't obvious.
    """),
    syntax=dict(
        code=D('''
            FREE_DELIVERY_FROM = 50


            def delivery_fee(subtotal):
                """Return the delivery fee for an order subtotal in pounds."""
                if subtotal >= FREE_DELIVERY_FROM:
                    return 0
                return 4.99
        '''),
        notes=[
            "A named constant instead of a magic number.",
            "A name that says what the function returns.",
            "A docstring: how to use it.",
            "The special case first...",
            "...returns early.",
            "The normal path isn't nested.",
        ],
    ),
    explanation=[
        dict(heading="Meaningful names", body=P("""
            A good name makes a comment unnecessary:

            | Unclear | Clear |
            |---|---|
            | `d` | `days_overdue` |
            | `lst` | `unpaid_invoices` |
            | `calc(x)` | `order_total(items)` |
            | `flag` | `is_member` |

            Name variables after what they hold, functions after what they do (a verb: `send_invoice`) or return (`order_total`), and booleans as questions (`is_open`, `has_stock`). Short names are fine for tiny scopes, like `i` in a two-line loop.
        """)),
        dict(heading="Small functions", body=P("""
            A function should do **one job** at **one level of detail**. A 60-line function that reads a file, parses it, calculates and prints is four functions waiting to be separated:

            ```
            def report(path):
                lines = read_lines(path)
                orders = [parse_order(line) for line in lines]
                return format_report(summarise(orders))
            ```

            Small functions are easier to name, test and reuse. If you can't name a function without "and", it does too much.
        """)),
        dict(heading="Don't repeat yourself", body=P("""
            **DRY** means every piece of knowledge lives in one place:

            - repeated blocks → a **loop** or a **function**;
            - repeated numbers like `0.2` or `50` (**magic numbers**) → a named **constant** such as `VAT_RATE = 0.2`;
            - repeated checks → a helper like `require_positive(value)`.

            Copies drift apart: someone updates one copy and forgets the other. With one copy, there's nothing to forget.
        """)),
        dict(heading="Simple control flow", body=P("""
            Deep nesting is hard to follow. **Guard clauses** deal with special cases first and return early:

            ```
            def can_borrow(member, book):
                if member is None:
                    return "No member"
                if member.fines > 0:
                    return "Pay fines first"
                return "OK"
            ```

            Other simplifications: return a condition directly (`return age >= 18`, not `if ...: return True else: return False`), and use a dictionary instead of a long `if`/`elif` chain of fixed values.
        """)),
        dict(heading="Comments and docstrings", body=P("""
            - A **docstring** (the string on the first line of a function, class or module) says what it does and how to use it. `help()` and editors show it.
            - A **comment** explains **why** something is done, not what the code obviously does.

            ```
            # Bad: says what the code says
            total = total + 1   # add 1 to total

            # Good: says why
            days += 1   # orders leave the next working day
            ```

            Out-of-date comments are worse than none: update them with the code.
        """)),
    ],
    examples=[
        example("Names that explain", '''
            def calc(l):
                t = 0
                for x in l:
                    t += x[1] * x[2]
                return t

            def order_total(items):
                total = 0
                for name, price, quantity in items:
                    total += price * quantity
                return total

            basket = [("tea", 2.5, 2), ("milk", 1.2, 1)]
            print(calc(basket), order_total(basket))
        ''', "6.2 6.2", [
            "What does calc calculate? What is l?",
            "t for total?",
            "x is an item, but x[1] and x[2] hide what they are.",
            "Price times quantity, if you know the layout.",
            "...",
            "The same code with clear names.",
            "Clearly a running total.",
            "Unpacking names every part of an item.",
            "Reads like a sentence.",
            "...",
            "The data.",
            "Same answer; only one version explains itself.",
        ]),
        example("One job per function", '''
            def parse(line):
                name, score = line.split(",")
                return name.strip(), int(score)

            def average(scores):
                return sum(scores) / len(scores)

            def report(lines):
                results = [parse(line) for line in lines]
                best = max(results, key=lambda r: r[1])
                mean = average([score for _, score in results])
                return f"Best: {best[0]} ({best[1]}), average {mean:.1f}"

            print(report(["Ana, 82", "Bo, 91", "Cy, 77"]))
        ''', "Best: Bo (91), average 83.3", [
            "Job 1: turn a line into data.",
            "Split it...",
            "...and clean it up.",
            "Job 2: a calculation.",
            "Easy to test on its own.",
            "Job 3: put the pieces together.",
            "Parse every line.",
            "The highest score.",
            "The mean, reusing average().",
            "Format the result.",
            "Each function is short enough to read at a glance.",
        ]),
        example("Constants instead of magic numbers", '''
            VAT_RATE = 0.2
            FREE_DELIVERY_FROM = 50
            DELIVERY_FEE = 4.99

            def checkout(subtotal):
                tax = subtotal * VAT_RATE
                delivery = 0 if subtotal >= FREE_DELIVERY_FROM else DELIVERY_FEE
                return round(subtotal + tax + delivery, 2)

            for subtotal in [20, 50, 80]:
                print(subtotal, "->", checkout(subtotal))
        ''', "20 -> 28.99\n50 -> 60.0\n80 -> 96.0", [
            "Each number gets a name...",
            "...so readers know what 50 means...",
            "...and a price change happens in one place.",
            "The calculation.",
            "No unexplained 0.2.",
            "No unexplained 50 or 4.99.",
            "The total.",
            "A loop instead of three copied lines.",
            "Free delivery from £50.",
        ]),
        example("Guard clauses", '''
            def can_borrow(member, book):
                if member is None:
                    return "No member"
                if member["fines"] > 0:
                    return "Pay fines first"
                if book["on_loan"]:
                    return "Book is out"
                return "OK"

            ana = {"fines": 0}
            bo = {"fines": 2}
            print(can_borrow(ana, {"on_loan": False}))
            print(can_borrow(bo, {"on_loan": False}))
            print(can_borrow(ana, {"on_loan": True}))
            print(can_borrow(None, {"on_loan": False}))
        ''', "OK\nPay fines first\nBook is out\nNo member", [
            "Each problem is checked first...",
            "No member?",
            "...stop straight away.",
            "Fines?",
            "...stop.",
            "Book out?",
            "...stop.",
            "Only the normal case is left: no nesting.",
            "A member with no fines.",
            "A member who owes £2.",
            "All fine.",
            "The fines guard.",
            "The book guard.",
            "The first guard.",
        ]),
        example("Docstrings and helpful comments", '''
            def shipping_days(country):
                """Return the delivery time in working days for a country code."""
                # Orders leave the warehouse the next working day, so add 1.
                base = {"UK": 1, "FR": 3}.get(country, 7)
                return base + 1

            print(shipping_days("UK"), shipping_days("JP"))
            print(shipping_days.__doc__)
        ''', "2 8\nReturn the delivery time in working days for a country code.", [
            "A clear function name.",
            "The docstring: what it returns and what to pass.",
            "A comment that explains WHY there's a + 1.",
            "A dictionary instead of an if chain; 7 days elsewhere.",
            "The extra day the comment explains.",
            "UK: 1 + 1, elsewhere: 7 + 1.",
            "The docstring is stored on the function (help() shows it).",
        ]),
    ],
    applications=[
        dict(title="Code reviews", body="Teams check names, function size and repetition before merging changes."),
        dict(title="Maintenance", body="Most professional work is changing existing code, which clean code makes safe."),
        dict(title="Onboarding", body="New teammates learn a clean codebase in days, not weeks."),
        dict(title="Testing", body="Small, single-job functions are the easiest to test."),
    ],
    comparison=dict(
        title="Code smells and their fixes",
        intro="A **code smell** is a sign that code could be cleaner.",
        columns=["Smell", "Fix"],
        rows=[
            ["Unclear names (`x`, `data2`, `do_it`)", "Rename after what it is or does"],
            ["Long function doing several jobs", "Extract small functions"],
            ["Copied and pasted blocks", "A loop or a function"],
            ["Magic numbers (`0.2`, `86400`)", "Named constants"],
            ["Deep nesting", "Guard clauses and early returns"],
            ["Comments that repeat the code", "Better names; comment the why"],
        ],
    ),
    mistakes=[
        mistake("Names that need a comment", '''
            d = 14   # days until the loan is due
        ''', '''
            days_until_due = 14
        ''', "Put the meaning in the name."),
        mistake("Copying code and changing one number", '''
            uk_total = price * 1.2 + 4.99
            eu_total = price * 1.2 + 9.99
        ''', '''
            def total(price, delivery):
                return price * (1 + VAT_RATE) + delivery
        ''', "One function, one place to change."),
        mistake("Nesting instead of returning early", '''
            if user:
                if user.active:
                    if user.paid:
                        send(user)
        ''', '''
            if not user or not user.active or not user.paid:
                return
            send(user)
        ''', "Handle the exits first; keep the main path flat."),
        mistake("Returning True or False the long way", '''
            if age >= 18:
                return True
            else:
                return False
        ''', '''
            return age >= 18
        ''', "A comparison already is True or False."),
    ],
    best=[
        "Name things after what they are or do; booleans as questions.",
        "Keep functions short, with one job each.",
        "Replace repeated code with loops, functions and named constants.",
        "Use guard clauses so the normal path isn't nested.",
        "Give every function a docstring; comment the why, not the what.",
    ],
    summary=[
        "Clean code is easy to read, change and test.",
        "Good names remove the need for most comments.",
        "Small single-job functions are easy to name, test and reuse.",
        "DRY: every fact in one place, using loops, functions and constants.",
        "Guard clauses and docstrings make the flow and purpose clear.",
    ],
    quiz=[
        output('''
            def ticket_price(age):
                if age < 5:
                    return 0
                if age < 16:
                    return 6
                return 10
            print(ticket_price(3), ticket_price(12), ticket_price(40))
        ''', ["0 6 10", "0 10 10", "6 6 10"], 0, "Each guard returns as soon as it matches.",
            whys={1: "12 is under 16.", 2: "3 is under 5, so it's free."}, topic="Simple control flow"),
        output('''
            PRICES = {"tea": 2, "cake": 3}
            for item in ["tea", "cake", "tea"]:
                print(item, PRICES[item])
        ''', ["tea 2\ncake 3\ntea 2", "tea 2\ncake 3", "2\n3\n2"], 0, "One loop replaces three copied print lines.",
            whys={1: "The loop runs once per item in the list.", 2: "The item name is printed too."}, topic="Don't repeat yourself"),
        choice("Which is the best name for a list of invoices that haven't been paid?", ["unpaid_invoices", "list2", "data", "x"], 0,
               "It says exactly what the list holds.", whys={1: "Numbers in names say nothing.", 2: "Too vague.", 3: "Meaningless outside a tiny loop."}, topic="Meaningful names"),
        choice("What is a magic number?", ["An unexplained number written straight into the code", "A random number", "A very large number", "A number in a constant"], 0,
               "Like `0.2` with no name: readers must guess what it means.", whys={1: "It's about meaning, not randomness.", 2: "Any unexplained number counts.", 3: "A named constant is the fix."}, topic="Don't repeat yourself"),
        choice("What should a comment usually explain?", ["Why the code does something", "What each line obviously does", "Who wrote it", "Nothing: comments are bad"], 0,
               "Good names show the what; comments add the why.", whys={1: "That repeats the code.", 2: "Version control records that.", 3: "Why-comments are valuable."}, topic="Comments and docstrings"),
        choice("A function is called `load_and_check_and_save`. What does the name suggest?", ["It does several jobs and should be split", "It's well named", "It should be a class", "It needs a docstring"], 0,
               "An 'and' in a function name is a sign of several jobs.", whys={1: "It does too much.", 2: "Splitting into functions is enough.", 3: "A docstring won't make it do less."}, topic="Small functions"),
        error('''
            def order_total(items):
                total = 0
                for price, quantity in items:
                    total += price * quantity
                return t
            print(order_total([(2, 3)]))
        ''', 4, "The variable was renamed to total, but this line still uses the old name t.", raises="NameError", topic="Meaningful names"),
        blanks("Complete the code so it uses the named constant and prints `24.0`.", '''
            VAT_RATE = 0.2
            def with_vat(___):
                return price * (1 + ___)
            print(with_vat(20))
        ''', ["price", "VAT_RATE", "0.2", "x"], ["price", "VAT_RATE"], "Use the constant's name, not the bare number.", expect="24.0", topic="Don't repeat yourself"),
        match([["Unclear names", "Rename after the purpose"], ["Long function", "Extract smaller functions"], ["Copied blocks", "Use a loop or function"], ["Deep nesting", "Guard clauses"]],
              prompt="Match each code smell to its fix.", topic="Small functions"),
        arrange("Arrange the lines so the function uses guard clauses and the program prints `Too short`.", ["def check_password(text):", "    if len(text) < 8:", "        return \"Too short\"", "    if text.isalpha():", "        return \"Add a number\"", "    return \"OK\"", "print(check_password(\"cat\"))"],
                "Special cases first, then the normal result.", expect="Too short", topic="Simple control flow"),
        write("Write `area(width, height)` with a docstring `Return the area of a rectangle.`, then print `area(3, 4)` and the docstring:\n\n```\n12\nReturn the area of a rectangle.\n```", "12\nReturn the area of a rectangle.", '''
            def area(width, height):
                """Return the area of a rectangle."""
                return width * height

            print(area(3, 4))
            print(area.__doc__)
        ''', "The docstring is the first line inside the function; it's stored in area.__doc__.", topic="Comments and docstrings"),
    ],
    tasks=[
        task("easy", "Rename for clarity", "The starter works, but its names explain nothing. Rewrite it as `average_temperature(readings)` with clear names, keeping the output:\n\n```\nAverage: 14.5\n```",
             requirements=["Define average_temperature(readings).", "No one-letter names except in a tiny loop."], constraints=MOD,
             starter="def f(l):\n    t = 0\n    for x in l:\n        t += x\n    return t / len(l)\n\n\nd = [12, 15, 17, 14]\nprint(\"Average:\", f(d))\n",
             solution="def average_temperature(readings):\n    total = 0\n    for reading in readings:\n        total += reading\n    return total / len(readings)\n\n\ndaily_readings = [12, 15, 17, 14]\nprint(\"Average:\", average_temperature(daily_readings))",
             out="Average: 14.5", tests=[T("works", "average_temperature([10, 20])", 15.0, hidden=True), T("no f", "'def f(' not in _SOURCE", True, hidden=True)],
             hints=["The function averages temperature readings.", "Rename l, t, x and d after what they hold."]),
        task("easy", "Name the magic numbers", "Write `to_seconds(hours, minutes, seconds)` using the constants `SECONDS_PER_MINUTE = 60` and `MINUTES_PER_HOUR = 60` (no bare 60 or 3600 in the calculation):\n\n```\n3723\n86400\n```",
             requirements=["Define the two constants and use them."], constraints=MOD, starter="",
             solution="SECONDS_PER_MINUTE = 60\nMINUTES_PER_HOUR = 60\n\n\ndef to_seconds(hours, minutes, seconds):\n    \"\"\"Return the total number of seconds.\"\"\"\n    total_minutes = hours * MINUTES_PER_HOUR + minutes\n    return total_minutes * SECONDS_PER_MINUTE + seconds\n\n\nprint(to_seconds(1, 2, 3))\nprint(to_seconds(24, 0, 0))",
             out="3723\n86400", tests=[T("constants", "[SECONDS_PER_MINUTE, MINUTES_PER_HOUR]", [60, 60], hidden=True), T("one 60 each", "_SOURCE.count('60') == 2 and '3600' not in _SOURCE", True, hidden=True), T("more", "to_seconds(0, 1, 1)", 61, hidden=True)],
             hints=["Write each 60 once, as a constant.", "hours → minutes → seconds."]),
        task("easy", "Split the function", "Write three small functions: `parse_price(text)` (`\"£12.50\"` → 12.5), `apply_discount(price, percent)` (rounded to 2 places) and `format_price(price)` (`£10.00`). Then print the discounted prices:\n\n```\n£10.00\n£4.50\n```",
             requirements=["Each function does one job."], constraints=MOD, starter="",
             solution="def parse_price(text):\n    return float(text.lstrip(\"£\"))\n\n\ndef apply_discount(price, percent):\n    return round(price * (100 - percent) / 100, 2)\n\n\ndef format_price(price):\n    return f\"£{price:.2f}\"\n\n\nfor text, percent in [(\"£12.50\", 20), (\"£5.00\", 10)]:\n    print(format_price(apply_discount(parse_price(text), percent)))",
             out="£10.00\n£4.50", tests=[T("parse", "parse_price('£3.25')", 3.25, hidden=True), T("discount", "apply_discount(80, 25)", 60.0, hidden=True), T("format", "format_price(7)", "£7.00", hidden=True)],
             hints=["lstrip('£') removes the pound sign.", "f'£{price:.2f}' shows two decimal places."]),
        task("easy", "Guard clauses", "Write `password_problem(text)` that returns the **first** problem, using guard clauses (no `if` inside another `if`): `Too short` (under 8 characters), `Add a number`, `Add a letter`, or `OK`:\n\n```\nToo short\nAdd a number\nAdd a letter\nOK\n```",
             requirements=["Return early for each problem."], constraints=MOD, starter="",
             solution="def password_problem(text):\n    if len(text) < 8:\n        return \"Too short\"\n    if not any(ch.isdigit() for ch in text):\n        return \"Add a number\"\n    if not any(ch.isalpha() for ch in text):\n        return \"Add a letter\"\n    return \"OK\"\n\n\nfor text in [\"cat\", \"elephants\", \"12345678\", \"tiger2024\"]:\n    print(password_problem(text))",
             out="Too short\nAdd a number\nAdd a letter\nOK", tests=[T("more", "[password_problem('1234567'), password_problem('a1b2c3d4')]", ["Too short", "OK"], hidden=True), NO_NESTED_IF],
             hints=["Check one problem per if and return straight away.", "any(ch.isdigit() for ch in text) finds a digit."]),
        task("easy", "Add docstrings", "Give the module a docstring (`Shapes: area helpers.`) and both functions a docstring, then print each function's docstring:\n\n```\nReturn the area of a circle of this radius.\nReturn the area of a triangle.\n```",
             requirements=["The module docstring is the first line of the file."], constraints=MOD,
             starter="import math\n\n\ndef circle_area(radius):\n    return math.pi * radius ** 2\n\n\ndef triangle_area(base, height):\n    return base * height / 2\n",
             solution="\"\"\"Shapes: area helpers.\"\"\"\nimport math\n\n\ndef circle_area(radius):\n    \"\"\"Return the area of a circle of this radius.\"\"\"\n    return math.pi * radius ** 2\n\n\ndef triangle_area(base, height):\n    \"\"\"Return the area of a triangle.\"\"\"\n    return base * height / 2\n\n\nprint(circle_area.__doc__)\nprint(triangle_area.__doc__)",
             out="Return the area of a circle of this radius.\nReturn the area of a triangle.", tests=[T("module docstring", "__import__('ast').get_docstring(_tree())", "Shapes: area helpers.", hidden=True), T("still works", "triangle_area(4, 5)", 10.0, hidden=True)],
             hints=["A docstring is a string on the first line of the module or function.", "function.__doc__ holds it."]),
        task("intermediate", "Remove the repetition", "The starter repeats the same three lines for every product. Replace them with a loop over the `STOCK` dictionary (one print call in total):\n\n```\napples: 12 (reorder: no)\npears: 3 (reorder: yes)\nplums: 0 (reorder: yes)\n```",
             requirements=["Use a constant REORDER_LEVEL = 5.", "Only one print() call."], constraints=MOD,
             starter="STOCK = {\"apples\": 12, \"pears\": 3, \"plums\": 0}\n\nif STOCK[\"apples\"] < 5:\n    print(\"apples:\", STOCK[\"apples\"], \"(reorder: yes)\")\nelse:\n    print(\"apples:\", STOCK[\"apples\"], \"(reorder: no)\")\nif STOCK[\"pears\"] < 5:\n    print(\"pears:\", STOCK[\"pears\"], \"(reorder: yes)\")\nelse:\n    print(\"pears:\", STOCK[\"pears\"], \"(reorder: no)\")\nif STOCK[\"plums\"] < 5:\n    print(\"plums:\", STOCK[\"plums\"], \"(reorder: yes)\")\nelse:\n    print(\"plums:\", STOCK[\"plums\"], \"(reorder: no)\")\n",
             solution="STOCK = {\"apples\": 12, \"pears\": 3, \"plums\": 0}\nREORDER_LEVEL = 5\n\nfor product, count in STOCK.items():\n    reorder = \"yes\" if count < REORDER_LEVEL else \"no\"\n    print(f\"{product}: {count} (reorder: {reorder})\")",
             out="apples: 12 (reorder: no)\npears: 3 (reorder: yes)\nplums: 0 (reorder: yes)", tests=[T("one print", "_calls('print')", 1, hidden=True), T("constant", "REORDER_LEVEL", 5, hidden=True)],
             hints=["for product, count in STOCK.items():", "Work out 'yes' or 'no' in one line with a conditional expression."]),
        task("intermediate", "Extract a helper", "Both functions repeat the same check. Write `require_positive(value, name)` that raises `ValueError(\"NAME must be positive\")` for values ≤ 0, and use it in both:\n\n```\n12\nwidth must be positive\nrate must be positive\n```",
             requirements=["Both functions call require_positive."], constraints=MOD, starter="",
             solution="def require_positive(value, name):\n    if value <= 0:\n        raise ValueError(f\"{name} must be positive\")\n\n\ndef area(width, height):\n    require_positive(width, \"width\")\n    require_positive(height, \"height\")\n    return width * height\n\n\ndef interest(amount, rate):\n    require_positive(amount, \"amount\")\n    require_positive(rate, \"rate\")\n    return amount * rate / 100\n\n\nprint(area(3, 4))\nfor call in [lambda: area(-1, 4), lambda: interest(100, 0)]:\n    try:\n        call()\n    except ValueError as error:\n        print(error)",
             out="12\nwidth must be positive\nrate must be positive", tests=[T("helper", "[_message(require_positive, 0, 'size'), require_positive(1, 'x')]", ["size must be positive", None], hidden=True), T("used", "_calls('require_positive') >= 4", True, hidden=True), T("interest", "interest(200, 5)", 10.0, hidden=True)],
             hints=["The helper raises; it doesn't need to return anything.", "Call it once per argument."]),
        task("intermediate", "Simplify the conditions", "Write `is_weekend(day)` that returns a comparison directly (no `if`), and `ticket_price(zone)` that uses a dictionary instead of an `if` chain (unknown zones cost 5.0):\n\n```\nTrue False\n2.5 3.8 5.0\n```",
             requirements=["No if statements."], constraints=MOD, starter="",
             solution="ZONE_PRICES = {1: 2.5, 2: 3.8}\n\n\ndef is_weekend(day):\n    return day in (\"Sat\", \"Sun\")\n\n\ndef ticket_price(zone):\n    return ZONE_PRICES.get(zone, 5.0)\n\n\nprint(is_weekend(\"Sun\"), is_weekend(\"Mon\"))\nprint(ticket_price(1), ticket_price(2), ticket_price(9))",
             out="True False\n2.5 3.8 5.0", tests=[T("no if", "not _has('If') and not _has('IfExp')", True, hidden=True), T("more", "[is_weekend('Sat'), ticket_price(2)]", [True, 3.8], hidden=True)],
             hints=["`day in (\"Sat\", \"Sun\")` is already True or False.", "dict.get(key, default)."]),
        task("intermediate", "Pure functions", "Write `with_discount(prices, percent)` that returns a **new** list of discounted prices (rounded to 2 places) and leaves the original list unchanged:\n\n```\n[8.0, 4.0, 2.4]\n[10, 5, 3]\n```",
             requirements=["Don't modify the argument."], constraints=MOD, starter="",
             solution="def with_discount(prices, percent):\n    \"\"\"Return the prices with a percentage taken off.\"\"\"\n    factor = (100 - percent) / 100\n    return [round(price * factor, 2) for price in prices]\n\n\noriginal = [10, 5, 3]\nprint(with_discount(original, 20))\nprint(original)",
             out="[8.0, 4.0, 2.4]\n[10, 5, 3]", tests=[T("unchanged", "(lambda p: (with_discount(p, 50), p)[1])([4, 6])", [4, 6], hidden=True), T("value", "with_discount([1, 2], 10)", [0.9, 1.8], hidden=True)],
             hints=["Build a new list with a comprehension.", "Never assign to prices[i]."]),
        task("intermediate", "Separate the jobs", "Write `summarise(orders)` that returns a dictionary `{\"count\": ..., \"total\": ..., \"biggest\": ...}` (no printing), and `format_summary(summary)` that returns the report as a string. Print the report:\n\n```\n3 orders, total £57.50, biggest £30.00\n```",
             requirements=["summarise calculates; format_summary formats; neither prints."], constraints=MOD,
             starter="ORDERS = [12.5, 30, 15]\n",
             solution="ORDERS = [12.5, 30, 15]\n\n\ndef summarise(orders):\n    return {\"count\": len(orders), \"total\": sum(orders), \"biggest\": max(orders)}\n\n\ndef format_summary(summary):\n    return (f\"{summary['count']} orders, total £{summary['total']:.2f}, \"\n            f\"biggest £{summary['biggest']:.2f}\")\n\n\nprint(format_summary(summarise(ORDERS)))",
             out="3 orders, total £57.50, biggest £30.00", tests=[T("summarise", "summarise([1, 2])", {"count": 2, "total": 3, "biggest": 2}, hidden=True), T("format", "format_summary({'count': 1, 'total': 5, 'biggest': 5})", "1 orders, total £5.00, biggest £5.00", hidden=True), T("one print", "_calls('print')", 1, hidden=True)],
             hints=["Return values; print once at the end.", "{value:.2f} for two decimal places."]),
        task("advanced", "Refactor the grade book", "The starter works but is one tangled block. Refactor it into `parse_line(line)` → `(name, score)`, `grade_for(score)` using a constant `BOUNDARIES = [(70, \"A\"), (60, \"B\"), (50, \"C\")]` (anything lower is `F`) and `class_report(lines)` returning the report lines. Print them, keeping the output:\n\n```\nAna: 74 (A)\nBo: 58 (C)\nCy: 61 (B)\nDee: 40 (F)\nClass average: 58.2\n```",
             requirements=["No function longer than 12 lines.", "Function names in snake_case."], constraints=MOD,
             starter="data = \"Ana,74;Bo,58;Cy,61;Dee,40\"\nt = 0\nn = 0\nfor p in data.split(\";\"):\n    a = p.split(\",\")\n    s = int(a[1])\n    if s >= 70:\n        g = \"A\"\n    else:\n        if s >= 60:\n            g = \"B\"\n        else:\n            if s >= 50:\n                g = \"C\"\n            else:\n                g = \"F\"\n    print(a[0] + \": \" + str(s) + \" (\" + g + \")\")\n    t = t + s\n    n = n + 1\nprint(\"Class average: \" + str(round(t / n, 1)))\n",
             solution="DATA = \"Ana,74;Bo,58;Cy,61;Dee,40\"\nBOUNDARIES = [(70, \"A\"), (60, \"B\"), (50, \"C\")]\n\n\ndef parse_line(line):\n    \"\"\"Turn 'Name,score' into (name, score).\"\"\"\n    name, score = line.split(\",\")\n    return name, int(score)\n\n\ndef grade_for(score):\n    \"\"\"Return the letter grade for a score.\"\"\"\n    for lowest, grade in BOUNDARIES:\n        if score >= lowest:\n            return grade\n    return \"F\"\n\n\ndef class_report(lines):\n    \"\"\"Return one line per student and the class average.\"\"\"\n    results = [parse_line(line) for line in lines]\n    report = [f\"{name}: {score} ({grade_for(score)})\" for name, score in results]\n    average = sum(score for _, score in results) / len(results)\n    report.append(f\"Class average: {round(average, 1)}\")\n    return report\n\n\nfor line in class_report(DATA.split(\";\")):\n    print(line)",
             out="Ana: 74 (A)\nBo: 58 (C)\nCy: 61 (B)\nDee: 40 (F)\nClass average: 58.2",
             tests=[T("parse", "parse_line('Zed,9')", ["Zed", 9], hidden=True), T("grades", "[grade_for(s) for s in (100, 70, 69, 50, 49)]", ["A", "A", "B", "C", "F"], hidden=True),
                    T("report", "class_report(['A,50', 'B,70'])", ["A: 50 (C)", "B: 70 (A)", "Class average: 60.0"], hidden=True),
                    T("short functions", "all(n.end_lineno - n.lineno < 12 for n in __import__('ast').walk(_tree()) if isinstance(n, __import__('ast').FunctionDef))", True, hidden=True), SNAKE],
             hints=["grade_for loops over BOUNDARIES and returns the first grade whose lowest score is reached.", "class_report reuses parse_line and grade_for."]),
        task("advanced", "Commands and questions", "Write a `Basket` class where `add(item, price)` changes the basket and returns nothing, and `total()` and `count()` only answer questions (calling them twice gives the same answer):\n\n```\n2 items, £4.50\n2 items, £4.50\n3 items, £5.70\n```",
             requirements=["add returns None.", "total and count don't change the basket."], constraints=MOD, starter="",
             solution="class Basket:\n    \"\"\"A shopping basket.\"\"\"\n\n    def __init__(self):\n        self.items = []\n\n    def add(self, item, price):\n        \"\"\"Put an item in the basket.\"\"\"\n        self.items.append((item, price))\n\n    def total(self):\n        \"\"\"Return the total price.\"\"\"\n        return round(sum(price for _, price in self.items), 2)\n\n    def count(self):\n        \"\"\"Return how many items there are.\"\"\"\n        return len(self.items)\n\n\nbasket = Basket()\nbasket.add(\"tea\", 2.5)\nbasket.add(\"jam\", 2.0)\nfor _ in range(2):\n    print(f\"{basket.count()} items, £{basket.total():.2f}\")\nbasket.add(\"milk\", 1.2)\nprint(f\"{basket.count()} items, £{basket.total():.2f}\")",
             out="2 items, £4.50\n2 items, £4.50\n3 items, £5.70",
             tests=[T("add returns None", "Basket().add('x', 1)", None, hidden=True), T("questions", "(lambda b: (b.add('a', 1), b.total(), b.total(), b.count(), b.count())[1:])(Basket())", [1, 1, 1, 1], hidden=True)],
             hints=["add appends and returns nothing.", "total adds up the prices without changing anything."]),
        task("advanced", "Configuration in one place", "All the shop's settings should live in one dictionary `SETTINGS = {\"vat\": 0.2, \"free_from\": 50, \"delivery\": 4.99, \"currency\": \"£\"}`. Write `price_line(subtotal)` that uses only SETTINGS (no other numbers or symbols):\n\n```\nSubtotal £20.00 + VAT £4.00 + delivery £4.99 = £28.99\nSubtotal £60.00 + VAT £12.00 + delivery £0.00 = £72.00\n```",
             requirements=["No bare 0.2, 50, 4.99 or £ outside SETTINGS."], constraints=MOD, starter="",
             solution="SETTINGS = {\"vat\": 0.2, \"free_from\": 50, \"delivery\": 4.99, \"currency\": \"£\"}\n\n\ndef money(amount):\n    return f\"{SETTINGS['currency']}{amount:.2f}\"\n\n\ndef price_line(subtotal):\n    vat = subtotal * SETTINGS[\"vat\"]\n    delivery = 0 if subtotal >= SETTINGS[\"free_from\"] else SETTINGS[\"delivery\"]\n    total = subtotal + vat + delivery\n    return (f\"Subtotal {money(subtotal)} + VAT {money(vat)} + \"\n            f\"delivery {money(delivery)} = {money(total)}\")\n\n\nprint(price_line(20))\nprint(price_line(60))",
             out="Subtotal £20.00 + VAT £4.00 + delivery £4.99 = £28.99\nSubtotal £60.00 + VAT £12.00 + delivery £0.00 = £72.00",
             tests=[T("changeable", "(SETTINGS.update(currency='$', vat=0.1), price_line(100))[1]", "Subtotal $100.00 + VAT $10.00 + delivery $0.00 = $110.00", hidden=True),
                    T("one place", "_SOURCE.count('0.2') == 1 and _SOURCE.count('4.99') == 1 and _SOURCE.count('£') == 1", True, hidden=True)],
             hints=["A small money(amount) helper formats with the currency.", "Every number comes from SETTINGS[...]."]),
        task("debugging", "Fix: a name that lies", "`is_valid_email` returns True for **invalid** addresses: the code does the opposite of what its name says. Fix the function so the name tells the truth:\n\n```\nTrue\nFalse\nFalse\n```",
             requirements=["Keep the name; fix the logic."], constraints=MOD,
             starter="def is_valid_email(address):\n    return \"@\" not in address or address.startswith(\"@\")\n\n\nprint(is_valid_email(\"ana@example.com\"))\nprint(is_valid_email(\"ana.example.com\"))\nprint(is_valid_email(\"@example.com\"))\n",
             solution="def is_valid_email(address):\n    return \"@\" in address and not address.startswith(\"@\")\n\n\nprint(is_valid_email(\"ana@example.com\"))\nprint(is_valid_email(\"ana.example.com\"))\nprint(is_valid_email(\"@example.com\"))",
             out="True\nFalse\nFalse", tests=[T("more", "[is_valid_email('a@b'), is_valid_email('ab')]", [True, False], hidden=True)],
             hints=["The function returns the opposite of what it should.", "Valid means: has an @, and doesn't start with one."]),
        task("debugging", "Fix: the copy that drifted", "Someone copied the VAT calculation and updated only one copy, so the two prices disagree. Fix it by putting the rate in one constant `VAT_RATE = 0.2` used by both functions:\n\n```\n12.0\n36.0\n```",
             requirements=["Write 0.2 only once."], constraints=MOD,
             starter="def shop_price(price):\n    return round(price * 1.2, 2)\n\n\ndef online_price(price):\n    return round(price * 1.25, 2)\n\n\nprint(shop_price(10))\nprint(online_price(30))\n",
             solution="VAT_RATE = 0.2\n\n\ndef shop_price(price):\n    return round(price * (1 + VAT_RATE), 2)\n\n\ndef online_price(price):\n    return round(price * (1 + VAT_RATE), 2)\n\n\nprint(shop_price(10))\nprint(online_price(30))",
             out="12.0\n36.0", tests=[T("constant", "VAT_RATE", 0.2, hidden=True), T("no copies", "'1.2' not in _SOURCE and '1.25' not in _SOURCE", True, hidden=True)],
             hints=["The online copy uses the wrong rate.", "Use (1 + VAT_RATE) in both."]),
        task("real-world", "Clean checkout", "Write a tidy checkout: `read_items()` reads lines like `tea 2.50 2` (name, price, quantity) until `done`, `line_total(price, quantity)` returns the cost, and `receipt(items)` returns the receipt lines. Print the receipt:\n\n```\nItem: tea 2.50 2\nItem: cake 3.20 1\nItem: done\ntea x2: £5.00\ncake x1: £3.20\nTotal: £8.20\n```",
             requirements=["Three functions, each with one job and a docstring."], constraints=MOD + INP, stdin="tea 2.50 2\ncake 3.20 1\ndone\n", starter="",
             solution="def read_items():\n    \"\"\"Read (name, price, quantity) lines until done.\"\"\"\n    items = []\n    while True:\n        line = input(\"Item: \").strip()\n        if line == \"done\":\n            return items\n        name, price, quantity = line.split()\n        items.append((name, float(price), int(quantity)))\n\n\ndef line_total(price, quantity):\n    \"\"\"Return the cost of one receipt line.\"\"\"\n    return price * quantity\n\n\ndef receipt(items):\n    \"\"\"Return the receipt lines, ending with the total.\"\"\"\n    lines = [f\"{name} x{quantity}: £{line_total(price, quantity):.2f}\" for name, price, quantity in items]\n    total = sum(line_total(price, quantity) for _, price, quantity in items)\n    lines.append(f\"Total: £{total:.2f}\")\n    return lines\n\n\nfor line in receipt(read_items()):\n    print(line)",
             out="Item: tea 2.50 2\nItem: cake 3.20 1\nItem: done\ntea x2: £5.00\ncake x1: £3.20\nTotal: £8.20", sample_lines=2,
             tests=[T("line_total", "line_total(1.5, 4)", 6.0, hidden=True), T("receipt", "receipt([('pen', 1.0, 3)])", ["pen x3: £3.00", "Total: £3.00"], hidden=True), T("docstrings", "all(f.__doc__ for f in (read_items, line_total, receipt))", True, hidden=True)],
             hints=["read_items returns when the line is done.", "receipt reuses line_total for each line and the total."]),
    ],
    challenge=challenge("Intermediate", "Clean up the inventory script",
        "Rewrite the starter as clean code: a constant `LOW_STOCK = 5`, a function `stock_status(count)` (`out`, `low` or `ok`) with guard clauses, and `stock_report(stock)` returning lines. Keep the output:\n\n```\nbolts: 0 (out)\nnuts: 3 (low)\nscrews: 40 (ok)\n```",
        requirements=["No if inside another if."], constraints=MOD,
        starter="s = {\"bolts\": 0, \"nuts\": 3, \"screws\": 40}\nfor k in s:\n    if s[k] < 5:\n        if s[k] == 0:\n            print(k + \": \" + str(s[k]) + \" (out)\")\n        else:\n            print(k + \": \" + str(s[k]) + \" (low)\")\n    else:\n        print(k + \": \" + str(s[k]) + \" (ok)\")\n",
        solution="STOCK = {\"bolts\": 0, \"nuts\": 3, \"screws\": 40}\nLOW_STOCK = 5\n\n\ndef stock_status(count):\n    \"\"\"Return 'out', 'low' or 'ok' for a stock count.\"\"\"\n    if count == 0:\n        return \"out\"\n    if count < LOW_STOCK:\n        return \"low\"\n    return \"ok\"\n\n\ndef stock_report(stock):\n    \"\"\"Return one line per product.\"\"\"\n    return [f\"{name}: {count} ({stock_status(count)})\" for name, count in stock.items()]\n\n\nfor line in stock_report(STOCK):\n    print(line)",
        out="bolts: 0 (out)\nnuts: 3 (low)\nscrews: 40 (ok)", tests=[T("status", "[stock_status(0), stock_status(4), stock_status(5)]", ["out", "low", "ok"], hidden=True), T("report", "stock_report({'x': 1})", ["x: 1 (low)"], hidden=True), NO_NESTED_IF],
        hints=["Check 0 first, then below LOW_STOCK.", "stock_report returns a list of strings."]),
)

L2 = lesson(
    title="PEP 8",
    minutes=40,
    objectives=[
        "Indent with four spaces and keep lines to 79 characters.",
        "Follow PEP 8's naming conventions for variables, functions, classes and constants.",
        "Use whitespace the way PEP 8 recommends.",
        "Group and order imports.",
        "Know what style checkers and formatters do.",
    ],
    intro=P("""
        **PEP 8** is the official style guide for Python code. PEPs (Python Enhancement Proposals) are the documents that shape the language, and PEP 8 describes how Python code should *look*: indentation, line length, names, spaces and imports.

        Style might seem like decoration, but when every project looks the same, anyone can read any project. Most Python teams require PEP 8 and check it automatically.
    """),
    definition=P("""
        **PEP 8** is a set of conventions for Python code layout and naming. The essentials:

        | Rule | PEP 8 |
        |---|---|
        | Indentation | 4 spaces per level, never tabs |
        | Line length | at most 79 characters |
        | Variables and functions | `snake_case` |
        | Classes | `CapWords` |
        | Constants | `UPPER_CASE` |
        | Imports | at the top, one per line, standard library first |
    """),
    why=P("""
        - **Readability**: consistent code is faster to read.
        - **Teamwork**: no arguments about style; the guide decides.
        - **Tools**: checkers and formatters enforce it for you.
    """),
    how=P("""
        1. Indent with 4 spaces; set your editor to insert spaces for Tab.
        2. Break long lines inside brackets, aligned or indented.
        3. Name things in the right case for what they are.
        4. Put imports at the top: standard library, third-party, then your own modules.
        5. Run a checker (like flake8 or ruff) or a formatter (like black) before you commit.
    """),
    syntax=dict(
        code=D('''
            """Module docstring first."""
            import json
            import math

            MAX_ITEMS = 10


            class ShoppingCart:
                def add_item(self, item_name, quantity=1):
                    total = quantity * 2
                    return total
        '''),
        notes=[
            "The docstring comes before the imports.",
            "Standard-library imports, one per line...",
            "...in alphabetical order.",
            "Constants in UPPER_CASE.",
            "Classes in CapWords, after two blank lines.",
            "Methods and arguments in snake_case; no spaces around = in keyword defaults.",
            "Spaces around operators and after commas.",
            "4 spaces per indentation level.",
        ],
    ),
    explanation=[
        dict(heading="Indentation and line length", body=P("""
            Use **4 spaces** per level. Mixing tabs and spaces raises `TabError` in Python 3.

            Keep lines to **79 characters** so code fits side by side in editors and reviews. Break long lines **inside brackets**, where Python continues the line automatically:

            ```
            total = (price * quantity
                     + delivery_fee
                     - discount)
            message = ("Your order will arrive "
                       "on Friday.")
            ```

            Avoid the backslash `\\` for continuing lines: brackets are clearer and safer.
        """)),
        dict(heading="Naming conventions", body=P("""
            | Kind | Style | Example |
            |---|---|---|
            | Variable, function, method, module | `snake_case` | `order_total`, `send_email()` |
            | Class, exception | `CapWords` | `ShoppingCart`, `PaymentError` |
            | Constant | `UPPER_CASE` | `MAX_RETRIES` |
            | Internal use | leading underscore | `_cache` |

            Never use `l`, `O` or `I` as names (they look like 1 and 0), and don't reuse built-in names like `list`, `sum` or `id`.
        """)),
        dict(heading="Whitespace", body=P("""
            - One space around assignments and comparisons: `x = 1`, `if x == 2:`.
            - A space after commas, none before: `f(a, b)`.
            - No spaces inside brackets: `items[0]`, `f(x)`.
            - No spaces around `=` for keyword arguments and defaults: `f(size=3)`.
            - **Two** blank lines around top-level functions and classes, **one** between methods.
            - No trailing whitespace at the end of lines.
        """)),
        dict(heading="Imports", body=P("""
            Put imports at the **top** of the file, after the module docstring, **one per line**, in three groups separated by a blank line:

            ```
            import json                 # 1. standard library
            import os

            import requests             # 2. third-party packages

            from shop import pricing    # 3. your own modules
            ```

            Avoid `from module import *`: it hides where names come from.
        """)),
        dict(heading="Style checkers and formatters", body=P("""
            Nobody checks PEP 8 by eye:

            | Tool | What it does |
            |---|---|
            | **flake8** / **pycodestyle** | reports problems with codes like `E501 line too long` |
            | **ruff** | a very fast checker (and formatter) |
            | **black** | rewrites your code in one consistent style |
            | **isort** | sorts and groups imports |

            Run them in your editor, before committing, and in continuous integration. PEP 8 also says: "a foolish consistency is the hobgoblin of little minds": break a rule when following it would make the code less readable.
        """)),
    ],
    examples=[
        example("Recognising name styles", '''
            import re

            def style_of(name):
                if re.fullmatch(r"[A-Z][A-Z0-9_]*", name):
                    return "CONSTANT"
                if re.fullmatch(r"[A-Z][a-zA-Z0-9]*", name):
                    return "ClassName"
                if re.fullmatch(r"[a-z_][a-z0-9_]*", name):
                    return "snake_case"
                return "not PEP 8"

            for name in ["MAX_SIZE", "ShoppingCart", "total_price", "totalPrice"]:
                print(f"{name}: {style_of(name)}")
        ''', "MAX_SIZE: CONSTANT\nShoppingCart: ClassName\ntotal_price: snake_case\ntotalPrice: not PEP 8", [
            "Regular expressions describe each style.",
            "Which style is this name in?",
            "All capitals, digits and underscores...",
            "...a constant.",
            "A capital, then letters and digits...",
            "...a class name.",
            "Lower case and underscores...",
            "...a variable or function name.",
            "Anything else breaks the conventions.",
            "Try four names.",
            "camelCase isn't PEP 8 style in Python.",
        ]),
        example("Breaking long lines", '''
            total = (12.50 * 3
                     + 4.25 * 2
                     - 5.00)
            message = ("Your order of 5 items "
                       "will arrive on Friday.")
            print(total)
            print(message)
        ''', "41.0\nYour order of 5 items will arrive on Friday.", [
            "An open bracket lets the line continue...",
            "...with operators at the start of each new line...",
            "...until the bracket closes.",
            "Strings next to each other are joined...",
            "...so long text can be split too.",
            "37.5 + 8.5 - 5.",
            "One sentence.",
        ]),
        example("Finding long lines and trailing spaces", '''
            lines = [
                "def area(width, height):",
                "    return width * height   ",
                "print(area(3, 4)) " + "# " + "x" * 70,
            ]
            for number, line in enumerate(lines, start=1):
                if len(line) > 79:
                    print(f"line {number}: E501 line too long ({len(line)} > 79)")
                if line != line.rstrip():
                    print(f"line {number}: W291 trailing whitespace")
        ''', "line 2: W291 trailing whitespace\nline 3: E501 line too long (90 > 79)", [
            "Three lines of code to check.",
            "Fine.",
            "Spaces at the end.",
            "90 characters long.",
            "...",
            "Number the lines from 1, as editors do.",
            "Longer than PEP 8's limit?",
            "Report it with flake8's code.",
            "Stripping changes it: there were trailing spaces.",
            "Report it.",
        ]),
        example("PEP 8 whitespace", '''
            def bmi(weight_kg, height_m=1.75):
                return round(weight_kg / height_m ** 2, 1)

            readings = {"Ana": 60, "Bo": 82}
            for name, weight in readings.items():
                print(f"{name}: {bmi(weight)}")
            print(bmi(70, height_m=1.8))
        ''', "Ana: 19.6\nBo: 26.8\n21.6", [
            "No spaces around = in a default value.",
            "Spaces around / ; ** binds tightly to its operands.",
            "A space after each colon and comma in a dict.",
            "A space after the comma in the for target.",
            "No spaces inside the brackets.",
            "No spaces around = in a keyword argument.",
        ]),
        example("Imports at the top, grouped", '''
            import json
            import math
            from collections import Counter

            words = "the cat and the hat".split()
            print(math.isqrt(17), Counter(words).most_common(1))
            print(json.dumps({"words": len(words)}))
        ''', "4 [('the', 2)]\n{\"words\": 5}", [
            "Standard library first, one module per line...",
            "...alphabetical...",
            "...from-imports with their group.",
            "Then the code.",
            "Integer square root and the most common word.",
            "JSON text.",
        ]),
    ],
    applications=[
        dict(title="Open source", body="Almost every Python project on GitHub follows PEP 8."),
        dict(title="Team rules", body="Companies add PEP 8 checks to every pull request."),
        dict(title="Editors", body="VS Code and PyCharm underline style problems as you type."),
        dict(title="Formatting on save", body="Formatters like black make style automatic."),
    ],
    comparison=dict(
        title="Common checker codes",
        intro="flake8-style codes you'll see in reports.",
        columns=["Code", "Meaning", "Fix"],
        rows=[
            ["E501", "line too long", "break it inside brackets"],
            ["E111", "indentation not a multiple of 4", "use 4 spaces"],
            ["W291", "trailing whitespace", "delete the spaces"],
            ["E302", "expected 2 blank lines", "two blank lines before def/class"],
            ["E401", "multiple imports on one line", "one import per line"],
            ["N802", "function name should be lowercase", "rename in snake_case"],
        ],
    ),
    mistakes=[
        mistake("camelCase names", '''
            def getTotal(itemList):
                ...
        ''', '''
            def get_total(item_list):
                ...
        ''', "Functions and variables use snake_case in Python."),
        mistake("Several imports on one line", '''
            import os, sys, json
        ''', '''
            import json
            import os
            import sys
        ''', "One import per line, sorted."),
        mistake("Spaces around keyword arguments", '''
            print(total(price = 3, tax = 0.2))
        ''', '''
            print(total(price=3, tax=0.2))
        ''', "No spaces around = in keyword arguments."),
        mistake("Using a built-in name", '''
            list = [3, 1, 2]
            print(list(range(3)))   # TypeError
        ''', '''
            numbers = [3, 1, 2]
            print(list(range(3)))
        ''', "Reusing list, sum or id hides the built-in."),
    ],
    best=[
        "Indent with 4 spaces and keep lines to 79 characters.",
        "snake_case for functions and variables, CapWords for classes, UPPER_CASE for constants.",
        "Imports at the top, one per line, grouped and sorted.",
        "Follow the whitespace rules; never leave trailing spaces.",
        "Let a checker or formatter enforce the style automatically.",
    ],
    summary=[
        "PEP 8 is Python's official style guide.",
        "4-space indents and lines of at most 79 characters.",
        "Names show what something is: snake_case, CapWords or UPPER_CASE.",
        "Consistent whitespace and grouped imports make code easy to scan.",
        "Checkers (flake8, ruff) find problems; formatters (black) fix them.",
    ],
    quiz=[
        output('''
            def style(name):
                if name.isupper():
                    return "constant"
                if name[0].isupper():
                    return "class"
                return "function or variable"
            print(style("MAX_SPEED"), "|", style("Invoice"), "|", style("send_bill"))
        ''', ["constant | class | function or variable", "class | class | function or variable", "constant | constant | class"], 0, "UPPER_CASE, CapWords and snake_case.",
            whys={1: "MAX_SPEED is all capitals: a constant.", 2: "Invoice starts with a capital only."}, topic="Naming conventions"),
        output('''
            text = ("PEP 8 keeps "
                    "lines short")
            print(len(text) <= 79, text)
        ''', ["True PEP 8 keeps lines short", "False PEP 8 keeps lines short", "True PEP 8 keeps"], 0, "The two strings are joined into one.",
            whys={1: "The text is only 23 characters.", 2: "Adjacent strings are joined."}, topic="Indentation and line length"),
        choice("How many spaces does PEP 8 use per indentation level?", ["4", "2", "8", "1 tab"], 0,
               "Four spaces, never tabs.", whys={1: "That's common in other languages.", 2: "Too many.", 3: "PEP 8 says spaces."}, topic="Indentation and line length"),
        choice("Which name follows PEP 8 for a class?", ["PaymentProcessor", "payment_processor", "PAYMENT_PROCESSOR", "paymentProcessor"], 0,
               "Classes use CapWords.", whys={1: "That's for functions and variables.", 2: "That's for constants.", 3: "camelCase isn't used in Python."}, topic="Naming conventions"),
        choice("Which line follows PEP 8 whitespace rules?", ["print(area(width=3, height=4))", "print( area(width = 3,height = 4) )", "print(area(width=3 , height=4))", "print (area(width=3, height=4))"], 0,
               "No spaces inside brackets or around keyword =, one after commas.", whys={1: "Spaces inside brackets and around keyword =.", 2: "No space before a comma.", 3: "No space before the call's bracket."}, topic="Whitespace"),
        choice("What does a formatter like black do?", ["Rewrites your code in a consistent style", "Finds logic bugs", "Runs your tests", "Installs packages"], 0,
               "It formats; checkers report; tests find bugs.", whys={1: "It changes layout, not logic.", 2: "That's pytest.", 3: "That's pip."}, topic="Style checkers and formatters"),
        error('''
            list = ["b", "a"]
            ordered = sorted(list)
            print(list(ordered))
        ''', 2, "The name list now holds a list, so calling list(...) fails: don't reuse built-in names.", raises="TypeError", topic="Naming conventions"),
        blanks("Complete the imports in PEP 8 order so it prints `3.0 2`.", '''
            import ___
            import ___
            print(math.sqrt(9), len(json.loads("[1, 2]")))
        ''', ["json", "math", "os", "sys"], ["json", "math"], "One import per line, alphabetical.", expect="3.0 2", topic="Imports"),
        match([["E501", "Line too long"], ["W291", "Trailing whitespace"], ["E401", "Multiple imports on one line"], ["E111", "Indentation not a multiple of 4"]],
              prompt="Match each checker code to its meaning.", topic="Style checkers and formatters"),
        arrange("Arrange the lines in PEP 8 order so the program prints `2.0`.", ["\"\"\"Square roots.\"\"\"", "import math", "NUMBER = 4", "print(math.sqrt(NUMBER))"],
                "Docstring, imports, constants, then code.", expect="2.0", topic="Imports"),
        write("Write a PEP 8 function `full_name(first_name, last_name)` and print `full_name(\"Ada\", \"Lovelace\")`:\n\n```\nAda Lovelace\n```", "Ada Lovelace", '''
            def full_name(first_name, last_name):
                return f"{first_name} {last_name}"


            print(full_name("Ada", "Lovelace"))
        ''', "snake_case for the function and its arguments; two blank lines after it.", topic="Whitespace"),
    ],
    tasks=[
        task("easy", "PEP 8 names", "Rename everything in the starter to PEP 8 style: the function `getArea` → `get_area`, its arguments, and the constant `scale` → `SCALE`:\n\n```\n24\n```",
             requirements=["snake_case functions and arguments; the constant in UPPER_CASE."], constraints=MOD,
             starter="scale = 2\n\n\ndef getArea(rectWidth, rectHeight):\n    return rectWidth * rectHeight * scale\n\n\nprint(getArea(3, 4))\n",
             solution="SCALE = 2\n\n\ndef get_area(rect_width, rect_height):\n    return rect_width * rect_height * SCALE\n\n\nprint(get_area(3, 4))",
             out="24", tests=[T("renamed", "get_area(1, 1)", 2, hidden=True), T("constant", "SCALE", 2, hidden=True), T("arguments", "__import__('inspect').getfullargspec(get_area).args", ["rect_width", "rect_height"], hidden=True), SNAKE],
             hints=["Insert an underscore before each capital and lower-case it.", "Constants are all capitals."]),
        task("easy", "Four spaces", "The starter is indented with 2 spaces. Re-indent it with 4 spaces per level:\n\n```\nFizz\n4\nBuzz\n```",
             requirements=["Every indent is a multiple of 4 spaces; no tabs."], constraints=MOD,
             starter="for number in range(3, 6):\n  if number % 3 == 0:\n    print(\"Fizz\")\n  elif number % 5 == 0:\n    print(\"Buzz\")\n  else:\n    print(number)\n",
             solution="for number in range(3, 6):\n    if number % 3 == 0:\n        print(\"Fizz\")\n    elif number % 5 == 0:\n        print(\"Buzz\")\n    else:\n        print(number)",
             out="Fizz\n4\nBuzz", tests=[FOUR], hints=["One level is 4 spaces, two levels is 8.", "Most editors can convert indentation for you."]),
        task("easy", "Wrap the long line", "The starter has a line over 79 characters. Break it inside the brackets so every line is at most 79 characters, keeping the output:\n\n```\n['apples', 'bananas', 'cherries', 'dates', 'elderberries', 'figs', 'grapes', 'honeydew']\n```",
             requirements=["No line longer than 79 characters.", "Don't use a backslash."], constraints=MOD,
             starter="fruit = [\"apples\", \"bananas\", \"cherries\", \"dates\", \"elderberries\", \"figs\", \"grapes\", \"honeydew\"]\nprint(fruit)\n",
             solution="fruit = [\n    \"apples\", \"bananas\", \"cherries\", \"dates\",\n    \"elderberries\", \"figs\", \"grapes\", \"honeydew\",\n]\nprint(fruit)",
             out="['apples', 'bananas', 'cherries', 'dates', 'elderberries', 'figs', 'grapes', 'honeydew']", tests=[SHORT, T("no backslash", "chr(92) not in _SOURCE", True, hidden=True)],
             hints=["A list can span several lines between [ and ].", "Indent the continuation lines by 4 spaces."]),
        task("easy", "Constants in capitals", "Rewrite the settings as constants in UPPER_CASE (`MAX_USERS`, `TIMEOUT_SECONDS`, `SITE_NAME`) and use them:\n\n```\nShopRight: up to 100 users, 30 s timeout\n```",
             requirements=["Three UPPER_CASE constants."], constraints=MOD,
             starter="maxUsers = 100\ntimeout_secs = 30\nsitename = \"ShopRight\"\nprint(f\"{sitename}: up to {maxUsers} users, {timeout_secs} s timeout\")\n",
             solution="MAX_USERS = 100\nTIMEOUT_SECONDS = 30\nSITE_NAME = \"ShopRight\"\nprint(f\"{SITE_NAME}: up to {MAX_USERS} users, {TIMEOUT_SECONDS} s timeout\")",
             out="ShopRight: up to 100 users, 30 s timeout", tests=[T("constants", "[MAX_USERS, TIMEOUT_SECONDS, SITE_NAME]", [100, 30, "ShopRight"], hidden=True)],
             hints=["Constants are all capitals with underscores.", "Update the f-string to the new names."]),
        task("easy", "Tidy the imports", "Move the imports to the top, one per line, in alphabetical order (`json`, `math`, `random`):\n\n```\n5.0\n[1, 2]\n```",
             requirements=["Imports first, one per line, sorted."], constraints=MOD,
             starter="import random, math\n\n\ndef hypotenuse(a, b):\n    return math.sqrt(a * a + b * b)\n\n\nprint(hypotenuse(3, 4))\nimport json\nprint(json.loads(\"[1, 2]\"))\nrandom.seed(1)\n",
             solution="import json\nimport math\nimport random\n\n\ndef hypotenuse(a, b):\n    return math.sqrt(a * a + b * b)\n\n\nprint(hypotenuse(3, 4))\nprint(json.loads(\"[1, 2]\"))\nrandom.seed(1)",
             out="5.0\n[1, 2]", tests=[T("at the top", "[type(n).__name__ for n in _tree().body[:3]]", ["Import", "Import", "Import"], hidden=True),
                                    T("one per line, sorted", "[n.names[0].name for n in _tree().body if type(n).__name__ == 'Import' and len(n.names) == 1]", ["json", "math", "random"], hidden=True)],
             hints=["Split `import random, math` into two lines.", "Move `import json` up to the others."]),
        task("intermediate", "Name checker", "Write `follows_pep8(name, kind)` where kind is `\"function\"`, `\"class\"` or `\"constant\"`, returning True if the name has the right style (use `re.fullmatch`):\n\n```\nTrue True True\nFalse False False\n```",
             requirements=["function: [a-z_][a-z0-9_]*, class: [A-Z][a-zA-Z0-9]*, constant: [A-Z][A-Z0-9_]*."], constraints=MOD, starter="import re\n",
             solution="import re\n\nPATTERNS = {\n    \"function\": r\"[a-z_][a-z0-9_]*\",\n    \"class\": r\"[A-Z][a-zA-Z0-9]*\",\n    \"constant\": r\"[A-Z][A-Z0-9_]*\",\n}\n\n\ndef follows_pep8(name, kind):\n    return re.fullmatch(PATTERNS[kind], name) is not None\n\n\nprint(follows_pep8(\"send_mail\", \"function\"), follows_pep8(\"Order\", \"class\"), follows_pep8(\"MAX_SIZE\", \"constant\"))\nprint(follows_pep8(\"sendMail\", \"function\"), follows_pep8(\"order_item\", \"class\"), follows_pep8(\"MaxSize\", \"constant\"))",
             out="True True True\nFalse False False", tests=[T("more", "[follows_pep8('_cache', 'function'), follows_pep8('HTTPError', 'class'), follows_pep8('X2', 'constant'), follows_pep8('2fast', 'function')]", [True, True, True, False], hidden=True)],
             hints=["A dictionary maps each kind to its pattern.", "re.fullmatch returns None when there's no match."]),
        task("intermediate", "Long line finder", "Write `long_lines(text, limit=79)` that returns the numbers (from 1) of lines longer than the limit:\n\n```\n[2]\n[1, 2]\n```",
             requirements=["Use enumerate(..., start=1)."], constraints=MOD, starter="SAMPLE = \"short\\n\" + \"x\" * 80 + \"\\nfine\"\n",
             solution="SAMPLE = \"short\\n\" + \"x\" * 80 + \"\\nfine\"\n\n\ndef long_lines(text, limit=79):\n    return [number for number, line in enumerate(text.splitlines(), start=1) if len(line) > limit]\n\n\nprint(long_lines(SAMPLE))\nprint(long_lines(SAMPLE, limit=4))",
             out="[2]\n[1, 2]", tests=[T("edge", "[long_lines('x' * 79), long_lines(''), long_lines('ab\\nabc', 2)]", [[], [], [2]], hidden=True)],
             hints=["text.splitlines() gives the lines.", "Keep the numbers where len(line) > limit."]),
        task("intermediate", "Trailing whitespace", "Write `strip_trailing(text)` that removes spaces and tabs at the end of every line and returns `(clean_text, lines_changed)`:\n\n```\n'a = 1\\nb = 2\\nc = 3'\n2\n```",
             requirements=["Keep the line breaks between lines."], constraints=MOD, starter="",
             solution="def strip_trailing(text):\n    lines = text.split(\"\\n\")\n    clean = [line.rstrip(\" \\t\") for line in lines]\n    changed = sum(1 for old, new in zip(lines, clean) if old != new)\n    return \"\\n\".join(clean), changed\n\n\nclean, changed = strip_trailing(\"a = 1  \\nb = 2\\nc = 3\\t\")\nprint(repr(clean))\nprint(changed)",
             out="'a = 1\\nb = 2\\nc = 3'\n2", tests=[T("none", "strip_trailing('x\\ny')", ["x\ny", 0], hidden=True), T("blank lines", "strip_trailing('  \\n\\n')", ["\n\n", 1], hidden=True)],
             hints=["Split on '\\n', rstrip each line, join again.", "Count lines whose text changed."]),
        task("intermediate", "Group the imports", "Write `group_imports(modules, third_party)` that returns the import lines in PEP 8 groups: standard library first, then third-party (names in `third_party`), each group sorted, with an empty string between the groups:\n\n```\nimport json\nimport os\n\nimport numpy\nimport requests\n```",
             requirements=["Leave out the blank line when a group is empty."], constraints=MOD, starter="",
             solution="def group_imports(modules, third_party):\n    standard = sorted(m for m in modules if m not in third_party)\n    others = sorted(m for m in modules if m in third_party)\n    groups = [[f\"import {m}\" for m in group] for group in (standard, others) if group]\n    lines = []\n    for group in groups:\n        if lines:\n            lines.append(\"\")\n        lines.extend(group)\n    return lines\n\n\nfor line in group_imports([\"requests\", \"os\", \"numpy\", \"json\"], {\"requests\", \"numpy\"}):\n    print(line)",
             out="import json\nimport os\n\nimport numpy\nimport requests", tests=[T("one group", "group_imports(['sys', 're'], set())", ["import re", "import sys"], hidden=True), T("only third-party", "group_imports(['pandas'], {'pandas'})", ["import pandas"], hidden=True)],
             hints=["Split the modules into two sorted lists.", "Add '' between groups only when both exist."]),
        task("intermediate", "Indentation checker", "Write `bad_indents(text)` returning the line numbers whose indentation uses a tab or isn't a multiple of 4 spaces:\n\n```\n[3, 4]\n```",
             requirements=["Blank lines are fine."], constraints=MOD, starter="CODE = \"def f():\\n    x = 1\\n  y = 2\\n\\tz = 3\\n\\n    return x\"\n",
             solution="CODE = \"def f():\\n    x = 1\\n  y = 2\\n\\tz = 3\\n\\n    return x\"\n\n\ndef bad_indents(text):\n    bad = []\n    for number, line in enumerate(text.split(\"\\n\"), start=1):\n        indent = line[:len(line) - len(line.lstrip())]\n        if \"\\t\" in indent or len(indent) % 4:\n            bad.append(number)\n    return bad\n\n\nprint(bad_indents(CODE))",
             out="[3, 4]", tests=[T("clean", "bad_indents('a\\n    b\\n        c')", [], hidden=True), T("odd", "bad_indents('   x')", [1], hidden=True)],
             hints=["The indent is the part removed by lstrip().", "Check for a tab, then for len(indent) % 4."]),
        task("advanced", "A mini style checker", "Write `lint(source)` that returns problems as `line N: CODE message`, sorted by line then code, for: `E501 line too long` (over 79), `W291 trailing whitespace`, `E111 indentation not a multiple of 4`, and `N802 function name should be lowercase` (any `def` whose name has a capital letter; use `ast`):\n\n```\nline 1: N802 function name should be lowercase\nline 2: E111 indentation not a multiple of 4\nline 3: W291 trailing whitespace\nline 4: E501 line too long\n```",
             requirements=["Use ast for N802; text checks for the rest."], constraints=MOD,
             starter="import ast\n\nCODE = \"def getTotal(items):\\n  total = 0\\n    \\nprint('\" + \"x\" * 80 + \"')\"\n",
             solution="import ast\n\nCODE = \"def getTotal(items):\\n  total = 0\\n    \\nprint('\" + \"x\" * 80 + \"')\"\n\n\ndef text_problems(number, line):\n    found = []\n    if len(line) > 79:\n        found.append((number, \"E501 line too long\"))\n    if line != line.rstrip():\n        found.append((number, \"W291 trailing whitespace\"))\n    indent = len(line) - len(line.lstrip(\" \"))\n    if line.strip() and indent % 4:\n        found.append((number, \"E111 indentation not a multiple of 4\"))\n    return found\n\n\ndef lint(source):\n    problems = []\n    for number, line in enumerate(source.split(\"\\n\"), start=1):\n        problems += text_problems(number, line)\n    for node in ast.walk(ast.parse(source)):\n        if isinstance(node, ast.FunctionDef) and node.name != node.name.lower():\n            problems.append((node.lineno, \"N802 function name should be lowercase\"))\n    return [f\"line {n}: {text}\" for n, text in sorted(problems)]\n\n\nfor problem in lint(CODE):\n    print(problem)",
             out="line 1: N802 function name should be lowercase\nline 2: E111 indentation not a multiple of 4\nline 3: W291 trailing whitespace\nline 4: E501 line too long",
             tests=[T("clean", "lint('def ok():\\n    return 1')", [], hidden=True), T("two on one line", "lint('def Bad():  \\n    pass')", ["line 1: N802 function name should be lowercase", "line 1: W291 trailing whitespace"], hidden=True)],
             hints=["Collect (line, 'CODE message') pairs and sort them.", "ast.walk finds every FunctionDef with its lineno."]),
        task("advanced", "camelCase to snake_case", "Write `to_snake(name)` that converts camelCase and CapWords names to snake_case, keeping runs of capitals together (`HTTPResponse` → `http_response`, `parseURL` → `parse_url`):\n\n```\ntotal_price\nhttp_response\nparse_url\nalready_snake\n```",
             requirements=["Use regular expressions."], constraints=MOD, starter="import re\n",
             solution="import re\n\n\ndef to_snake(name):\n    name = re.sub(r\"([A-Z]+)([A-Z][a-z])\", r\"\\1_\\2\", name)\n    name = re.sub(r\"([a-z0-9])([A-Z])\", r\"\\1_\\2\", name)\n    return name.lower()\n\n\nfor name in [\"totalPrice\", \"HTTPResponse\", \"parseURL\", \"already_snake\"]:\n    print(to_snake(name))",
             out="total_price\nhttp_response\nparse_url\nalready_snake", tests=[T("more", "[to_snake('getHTTPStatusCode'), to_snake('X'), to_snake('userID2Name')]", ["get_http_status_code", "x", "user_id2_name"], hidden=True)],
             hints=["First split a run of capitals from a following Capital+lower: HTTPResponse → HTTP_Response.", "Then put _ between a lower-case letter or digit and a capital."]),
        task("advanced", "Wrap a call like black", "Write `format_call(name, args, width=79)` that returns the call on one line if it fits, or else one argument per line, indented 4 spaces, each followed by a comma (as the formatter black does):\n\n```\nsend(to, subject)\nsend_invoice(\n    customer_email_address,\n    invoice_number_for_this_month,\n    include_pdf_attachment=True,\n)\n```",
             requirements=["Return a string."], constraints=MOD, starter="",
             solution="def format_call(name, args, width=79):\n    one_line = f\"{name}({', '.join(args)})\"\n    if len(one_line) <= width:\n        return one_line\n    inner = \"\".join(f\"    {arg},\\n\" for arg in args)\n    return f\"{name}(\\n{inner})\"\n\n\nprint(format_call(\"send\", [\"to\", \"subject\"]))\nprint(format_call(\"send_invoice\", [\"customer_email_address\", \"invoice_number_for_this_month\", \"include_pdf_attachment=True\"]))",
             out="send(to, subject)\nsend_invoice(\n    customer_email_address,\n    invoice_number_for_this_month,\n    include_pdf_attachment=True,\n)",
             tests=[T("narrow", "format_call('f', ['a', 'b'], width=5)", "f(\n    a,\n    b,\n)", hidden=True), T("exact fit", "format_call('f', ['a'], width=4)", "f(a)", hidden=True), T("no args", "format_call('go', [])", "go()", hidden=True)],
             hints=["Build the one-line version first and measure it.", "Otherwise put each argument on its own line with a trailing comma."]),
        task("debugging", "Fix: the shadowed built-in", "The program names a variable `sum`, so the later call to the built-in `sum()` fails. Rename the variable to `running_total`:\n\n```\n10\n6\n```",
             requirements=["Don't use built-in names for variables."], constraints=MOD,
             starter="sum = 0\nfor number in [1, 2, 3, 4]:\n    sum += number\nprint(sum)\nprint(sum([1, 2, 3]))\n",
             solution="running_total = 0\nfor number in [1, 2, 3, 4]:\n    running_total += number\nprint(running_total)\nprint(sum([1, 2, 3]))",
             out="10\n6", tests=[T("no shadowing", "'sum' not in _assigned()", True, hidden=True)],
             hints=["After `sum = 0`, sum is a number, not the function.", "Rename the variable everywhere it's used for the running total."]),
        task("debugging", "Fix: l looks like 1", "PEP 8 warns never to use `l` as a name because it looks like `1`. Here someone typed `l` where they meant `1`, so the count is wrong. Fix the bug and rename the loop variable to `word`:\n\n```\n4 words\n```",
             requirements=["No variable called l."], constraints=MOD,
             starter="count = 0\nfor l in \"the quick brown fox\".split():\n    count += l\nprint(count, \"words\")\n",
             solution="count = 0\nfor word in \"the quick brown fox\".split():\n    count += 1\nprint(count, \"words\")",
             out="4 words", tests=[T("renamed", "'l' not in _assigned() and not any(getattr(n.target, 'id', '') == 'l' for n in __import__('ast').walk(_tree()) if isinstance(n, __import__('ast').For))", True, hidden=True)],
             hints=["The loop just needs to add 1 for each word.", "for word in ...: count += 1"]),
        task("real-world", "Style report", "Read lines of code until `END` and print a style report: each problem as `line N: CODE message` (E501 over 79 characters, W291 trailing whitespace, E111 indentation not a multiple of 4), then `N problems` (or `Clean!`):\n\n```\n> def f():\n>   return 1\n> END\nline 2: E111 indentation not a multiple of 4\n1 problems\n```",
             requirements=["Write problems_in(number, line) returning a list of messages."], constraints=MOD + INP, stdin="def f():\n  return 1\nEND\n", starter="",
             solution="def problems_in(number, line):\n    found = []\n    if len(line) > 79:\n        found.append(f\"line {number}: E501 line too long\")\n    if line != line.rstrip():\n        found.append(f\"line {number}: W291 trailing whitespace\")\n    indent = len(line) - len(line.lstrip(\" \"))\n    if line.strip() and indent % 4:\n        found.append(f\"line {number}: E111 indentation not a multiple of 4\")\n    return found\n\n\nreport = []\nnumber = 0\nwhile True:\n    line = input(\"> \")\n    if line == \"END\":\n        break\n    number += 1\n    report += problems_in(number, line)\nfor problem in report:\n    print(problem)\nprint(f\"{len(report)} problems\" if report else \"Clean!\")",
             out="> def f():\n>   return 1\n> END\nline 2: E111 indentation not a multiple of 4\n1 problems", sample_lines=2,
             tests=[T("clean", "run_program('x = 1\\nEND\\n').split(chr(10))[-1]", "Clean!", hidden=True), T("helper", "problems_in(7, ' x  ')", ["line 7: W291 trailing whitespace", "line 7: E111 indentation not a multiple of 4"], hidden=True)],
             hints=["Collect every problem, then print them after END.", "Number the lines as you read them."]),
    ],
    challenge=challenge("Intermediate", "Rename to snake_case",
        "Write `rename_all(code)` that finds every `def` and converts camelCase function names to snake_case everywhere they appear in the code (whole words only, using `re.sub` with `\\b`):\n\n```\ndef add_tax(price):\n    return price * 1.2\nprint(add_tax(10))\n```",
        requirements=["Use ast or a regex to find the def names."], constraints=MOD, starter="import re\n\nCODE = \"def addTax(price):\\n    return price * 1.2\\nprint(addTax(10))\"\n",
        solution="import re\n\nCODE = \"def addTax(price):\\n    return price * 1.2\\nprint(addTax(10))\"\n\n\ndef to_snake(name):\n    return re.sub(r\"([a-z0-9])([A-Z])\", r\"\\1_\\2\", name).lower()\n\n\ndef rename_all(code):\n    for name in re.findall(r\"def (\\w+)\", code):\n        code = re.sub(rf\"\\b{name}\\b\", to_snake(name), code)\n    return code\n\n\nprint(rename_all(CODE))",
        out="def add_tax(price):\n    return price * 1.2\nprint(add_tax(10))", tests=[T("two", "rename_all('def getA():\\n    pass\\ndef getAB():\\n    getA()')", "def get_a():\n    pass\ndef get_ab():\n    get_a()", hidden=True)],
        hints=["re.findall(r'def (\\w+)', code) lists the function names.", "\\b stops getA matching inside getAB."]),
)

"""Coding Practice challenge bank.

Each challenge: id, title, category, difficulty (easy/medium/hard), kind (one
of KINDS), description, requirements, examples, constraints, starter,
solution (never sent to learners), hints, tests, and optional setup (shown
with the sample tests) and hidden_setup (server only).

A test is T(name, call, expected_source) or R(name, call, "ExceptionName").
verify_practice.py runs every solution and starter in the sandbox image.
"""
from textwrap import dedent


def D(s):
    return dedent(s).strip("\n") + "\n"


def T(name, call, expected, hidden=False, max_ms=None):
    return {"name": name, "call": call, "expected": expected, "hidden": hidden, "max_ms": max_ms}


def R(name, call, exc, hidden=False):
    return {"name": name, "call": call, "raises": exc, "hidden": hidden}


CATEGORIES = [
    ("fundamentals", "Python Fundamentals"),
    ("types", "Variables and Data Types"),
    ("conditionals", "Conditional Statements"),
    ("loops", "Loops"),
    ("collections", "Lists and Dictionaries"),
    ("functions", "Functions"),
    ("oop", "Object-Oriented Programming"),
    ("algorithms", "Algorithms and Data Structures"),
    ("math", "Mathematics for AI"),
    ("data", "NumPy and Pandas"),
    ("ml", "Machine Learning"),
    ("ai", "AI and Deep Learning"),
]

KINDS = {
    "complete": "Complete the code",
    "fix": "Fix the bugs",
    "predict": "Predict the output",
    "function": "Write a function",
    "algorithm": "Algorithm problem",
    "optimize": "Optimize the code",
    "app": "Build a small app",
}

C = []

# ---------------------------------------------------------------- fundamentals

C.append(dict(
    id="slice-and-dice", title="Slice and dice", category="fundamentals", difficulty="easy", kind="predict",
    description="Read the program in the starter code and work out **exactly** what it prints. "
                "Store your prediction in the `prediction` string, one printed line per line.",
    requirements=["Set `prediction` to the program's output.", "Spaces and capital letters count."],
    examples=[dict(input='print("hi"[0], len("hi"))', output="h 2", explain="print puts a space between its arguments.")],
    constraints=["Reason it out before you run anything: that's the skill being practised."],
    starter=D('''
        # What does this program print?
        #
        #   word = "academy"
        #   print(word[1:4])
        #   print(word[-2:] * 2)
        #   print(len(word) // 2, word.upper()[0])
        #
        # Type the exact output between the triple quotes.
        prediction = """
        """
    '''),
    solution=D('''
        prediction = """
        cad
        mymy
        3 A
        """
    '''),
    hints=["`word[1:4]` takes the characters at positions 1, 2 and 3. Positions start at 0.",
           "`word[-2:]` is the last two characters; `* 2` repeats a string.",
           "`//` divides and drops the remainder; `len(\"academy\")` is 7."],
    tests=[T("three printed lines", "len(prediction.strip().splitlines())", "3"),
           T("exact output", "prediction.strip()", repr("cad\nmymy\n3 A"), hidden=True)],
))

C.append(dict(
    id="temperature-report", title="Temperature report", category="fundamentals", difficulty="medium", kind="fix",
    description="`report(city, temps)` should summarise a list of temperatures, but it crashes and its average is wrong. Find and fix the bugs.",
    requirements=["Return `\"<city>: min <min>, max <max>, average <avg>\"`.",
                  "Round the average to 1 decimal place with `round`.",
                  "An empty list returns `\"<city>: no data\"`."],
    examples=[dict(input='report("Yangon", [30, 32, 34])', output='"Yangon: min 30, max 34, average 32.0"'),
              dict(input='report("Lima", [])', output='"Lima: no data"')],
    constraints=["Temperatures are ints or floats."],
    starter=D('''
        def report(city, temps):
            """Returns 'City: min X, max Y, average Z' with Z rounded to 1 decimal."""
            total = 0
            for i in range(1, len(temps)):
                total += temps[i]
            average = total / len(temps)
            return city + ": min " + min(temps) + ", max " + max(temps) + ", average " + round(average, 1)
    '''),
    solution=D('''
        def report(city, temps):
            if not temps:
                return f"{city}: no data"
            average = sum(temps) / len(temps)
            return f"{city}: min {min(temps)}, max {max(temps)}, average {round(average, 1)}"
    '''),
    hints=["Run it: the first error is a `TypeError`. You can't join a number to a string with `+`.",
           "Look at where the loop starts. Which temperature does it skip?",
           "What does `len(temps)` do to the division when the list is empty? Check for that first."],
    tests=[T("three days", 'report("Yangon", [30, 32, 34])', repr("Yangon: min 30, max 34, average 32.0")),
           T("below zero", 'report("Oslo", [-3, 1, 0, 4])', repr("Oslo: min -3, max 4, average 0.5")),
           T("empty list", 'report("Lima", [])', repr("Lima: no data"), hidden=True),
           T("one day", 'report("Rome", [18])', repr("Rome: min 18, max 18, average 18.0"), hidden=True),
           T("decimals", 'report("Pune", [21.5, 22.25])', repr("Pune: min 21.5, max 22.25, average 21.9"), hidden=True)],
))

C.append(dict(
    id="receipt-printer", title="Receipt printer", category="fundamentals", difficulty="hard", kind="app",
    description="Build the text receipt for a small café. `format_receipt(items, tax_percent)` gets a list of "
                "`(name, quantity, unit_price_in_cents)` and returns the receipt as one string, lines joined with `\\n`.",
    requirements=["One line per item: label `\"<qty> x <name>\"` on the left, the line total on the right.",
                  "Then a line of 24 dashes, then `Subtotal`, `Tax (<p>%)` and `Total` lines.",
                  "Every line is exactly 24 characters: label, spaces, then the amount as `D.CC`.",
                  "If a label is too long, cut it so exactly one space is left before the amount.",
                  "Tax in cents rounds halves up: `(subtotal * tax_percent + 50) // 100`.",
                  "Raise `ValueError` for an empty list or a quantity below 1."],
    examples=[dict(input='format_receipt([("Coffee", 2, 350), ("Bagel", 1, 250)], 8)',
                   output="2 x Coffee          7.00\n1 x Bagel           2.50\n------------------------\n"
                          "Subtotal            9.50\nTax (8%)            0.76\nTotal              10.26")],
    constraints=["Prices are whole cents (ints), so no float rounding is needed.", "`tax_percent` is an int from 0 to 100."],
    starter=D('''
        WIDTH = 24

        def format_receipt(items, tax_percent):
            """Returns the receipt text for [(name, qty, cents), ...]."""
            pass
    '''),
    solution=D('''
        WIDTH = 24

        def _line(label, cents):
            amount = f"{cents // 100}.{cents % 100:02d}"
            label = label[:WIDTH - 1 - len(amount)]
            return label + " " * (WIDTH - len(label) - len(amount)) + amount

        def format_receipt(items, tax_percent):
            if not items:
                raise ValueError("empty receipt")
            lines, subtotal = [], 0
            for name, qty, cents in items:
                if qty < 1:
                    raise ValueError(f"bad quantity for {name}")
                subtotal += qty * cents
                lines.append(_line(f"{qty} x {name}", qty * cents))
            tax = (subtotal * tax_percent + 50) // 100
            lines += ["-" * WIDTH, _line("Subtotal", subtotal),
                      _line(f"Tax ({tax_percent}%)", tax), _line("Total", subtotal + tax)]
            return "\\n".join(lines)
    '''),
    hints=["Write a helper that formats one line from a label and an amount in cents; every line uses it.",
           "`f\"{cents // 100}.{cents % 100:02d}\"` turns 705 into `7.05`. The padding is `24 - len(label) - len(amount)` spaces.",
           "Cut the label to `24 - 1 - len(amount)` characters before padding."],
    setup=D('''
        _CAFE = [("Coffee", 2, 350), ("Bagel", 1, 250)]
    '''),
    tests=[T("first line", 'format_receipt(_CAFE, 8).splitlines()[0]', repr("2 x Coffee" + " " * 10 + "7.00")),
           T("tax line", 'format_receipt(_CAFE, 8).splitlines()[-2]', repr("Tax (8%)" + " " * 12 + "0.76")),
           T("total line", 'format_receipt(_CAFE, 8).splitlines()[-1]', repr("Total" + " " * 14 + "10.26")),
           T("whole receipt", 'format_receipt(_CAFE, 8)', repr("\n".join([
               "2 x Coffee          7.00", "1 x Bagel           2.50", "-" * 24,
               "Subtotal            9.50", "Tax (8%)            0.76", "Total              10.26"])), hidden=True),
           T("long name is cut", 'format_receipt([("Extra large oat milk latte", 1, 595)], 0).splitlines()[0]',
             repr("1 x Extra large oat 5.95"), hidden=True),
           T("tax rounds half up", 'format_receipt([("Tea", 1, 150)], 5).splitlines()[-2]', repr("Tax (5%)" + " " * 12 + "0.08"), hidden=True),
           T("big amounts", 'format_receipt([("Laptop", 1, 129999)], 10).splitlines()[-1]', repr("Total" + " " * 12 + "1429.99"), hidden=True),
           R("empty list", 'format_receipt([], 8)', "ValueError", hidden=True),
           R("zero quantity", 'format_receipt([("Tea", 0, 150)], 8)', "ValueError", hidden=True)],
))

# ---------------------------------------------------------------- types

C.append(dict(
    id="type-label", title="What type is it?", category="types", difficulty="easy", kind="function",
    description="Write `describe(value)` that returns a friendly name for the type of `value`.",
    requirements=['`bool` → `"boolean"`, `int` → `"integer"`, `float` → `"decimal"`, `str` → `"text"`',
                  '`list` → `"list"`, `None` → `"nothing"`, anything else → `"other"`'],
    examples=[dict(input="describe(7)", output='"integer"'), dict(input='describe("7")', output='"text"'),
              dict(input="describe(True)", output='"boolean"')],
    constraints=["Use `isinstance` or `type`, not string tricks."],
    starter=D('''
        def describe(value):
            pass
    '''),
    solution=D('''
        def describe(value):
            if isinstance(value, bool):
                return "boolean"
            if isinstance(value, int):
                return "integer"
            if isinstance(value, float):
                return "decimal"
            if isinstance(value, str):
                return "text"
            if isinstance(value, list):
                return "list"
            if value is None:
                return "nothing"
            return "other"
    '''),
    hints=["`isinstance(value, int)` asks whether value is an int.",
           "Surprise: `isinstance(True, int)` is `True`, because bool is a kind of int.",
           "So check for `bool` before you check for `int`."],
    tests=[T("integer", "describe(7)", repr("integer")), T("text", 'describe("7")', repr("text")),
           T("boolean", "describe(True)", repr("boolean")),
           T("decimal", "describe(3.0)", repr("decimal"), hidden=True), T("None", "describe(None)", repr("nothing"), hidden=True),
           T("list", "describe([1])", repr("list"), hidden=True), T("dict", 'describe({"a": 1})', repr("other"), hidden=True),
           T("False", "describe(False)", repr("boolean"), hidden=True)],
))

C.append(dict(
    id="unit-converter", title="Kilos to grams", category="types", difficulty="medium", kind="complete",
    description="`to_grams(text)` turns a weight written as text into a number of grams. Fill in every `____` gap.",
    requirements=['`"1.5kg"` → `1500.0` and `"250g"` → `250.0`', "Ignore spaces and letter case.",
                  "Any other unit raises `ValueError`."],
    examples=[dict(input='to_grams("1.5kg")', output="1500.0"), dict(input='to_grams(" 0.25 KG ")', output="250.0")],
    constraints=["Only change the `____` gaps."],
    starter=D('''
        def to_grams(text):
            """'1.5kg' -> 1500.0, '250 g' -> 250.0. Raises ValueError for other units."""
            text = text.strip().lower().replace(" ", "")
            if text.endswith("kg"):
                number = ____          # the part before "kg", as a float
                return number * ____
            elif text.endswith("g"):
                return float(____)
            else:
                ____                   # complain about the unit
    '''),
    solution=D('''
        def to_grams(text):
            text = text.strip().lower().replace(" ", "")
            if text.endswith("kg"):
                number = float(text[:-2])
                return number * 1000
            elif text.endswith("g"):
                return float(text[:-1])
            else:
                raise ValueError(f"unknown unit in {text!r}")
    '''),
    hints=["`text[:-2]` is the text without its last two characters.",
           "`float(\"1.5\")` turns text into a number.",
           "`raise ValueError(\"...\")` is how you complain."],
    tests=[T("kilograms", 'to_grams("1.5kg")', "1500"), T("grams", 'to_grams("250g")', "250"),
           T("spaces", 'to_grams("2 kg")', "2000", hidden=True), T("capitals", 'to_grams(" 0.25 KG ")', "250", hidden=True),
           T("small", 'to_grams("10g")', "10", hidden=True), R("pounds", 'to_grams("3lb")', "ValueError", hidden=True)],
))

C.append(dict(
    id="parse-value", title="Text to value", category="types", difficulty="hard", kind="function",
    description="Settings files store everything as text. Write `parse_value(s)` that turns a setting into the right Python value.",
    requirements=['`"true"` / `"false"` (any case) → `True` / `False`', '`"null"`, `"none"` or an empty string → `None`',
                  "Whole numbers → `int` (`\"-12\"` → `-12`); other numbers → `float` (`\"1e3\"` → `1000.0`)",
                  "Text in matching single or double quotes → the text inside (`\"'007'\"` → `\"007\"`)",
                  '`"nan"` and `"inf"` stay text; anything else → the text with outer spaces removed'],
    examples=[dict(input='parse_value(" 42 ")', output="42"), dict(input='parse_value("TRUE")', output="True"),
              dict(input='parse_value("\'007\'")', output="'007'")],
    constraints=["Don't use `eval`."],
    starter=D('''
        def parse_value(s):
            pass
    '''),
    solution=D('''
        def parse_value(s):
            t = s.strip()
            low = t.lower()
            if low in ("true", "false"):
                return low == "true"
            if low in ("null", "none", ""):
                return None
            if len(t) >= 2 and t[0] == t[-1] and t[0] in "'\\"":
                return t[1:-1]
            try:
                return int(t)
            except ValueError:
                pass
            try:
                f = float(t)
            except ValueError:
                return t
            if f != f or f in (float("inf"), float("-inf")):
                return t
            return f
    '''),
    hints=["Strip the text first, and compare a lower-case copy for the words.",
           "Try `int(t)` inside `try`/`except ValueError`, then `float(t)` the same way.",
           "`float(\"nan\")` works, so check the float you got: `f != f` is only true for NaN."],
    setup=D('''
        def _typed(s):
            v = parse_value(s)
            return v, type(v).__name__
    '''),
    tests=[T("integer", '_typed(" 42 ")', "(42, 'int')"), T("float", '_typed("3.5")', "(3.5, 'float')"),
           T("boolean", '_typed("TRUE")', "(True, 'bool')"),
           T("negative float", '_typed("-0.5")', "(-0.5, 'float')", hidden=True), T("exponent", '_typed("1e3")', "(1000.0, 'float')", hidden=True),
           T("null", '_typed("null")', "(None, 'NoneType')", hidden=True), T("empty", '_typed("")', "(None, 'NoneType')", hidden=True),
           T("quoted", '_typed("\'007\'")', "('007', 'str')", hidden=True), T("text", '_typed("hello world ")', "('hello world', 'str')", hidden=True),
           T("nan stays text", '_typed("nan")', "('nan', 'str')", hidden=True), T("negative int", '_typed("-12")', "(-12, 'int')", hidden=True)],
))

# ---------------------------------------------------------------- conditionals

C.append(dict(
    id="letter-grade", title="Letter grades", category="conditionals", difficulty="easy", kind="function",
    description="Write `grade(score)` that turns a test score into a letter.",
    requirements=["90 and up → `\"A\"`, 80 → `\"B\"`, 70 → `\"C\"`, 60 → `\"D\"`, below 60 → `\"F\"`",
                  "A score below 0 or above 100 raises `ValueError`."],
    examples=[dict(input="grade(95)", output='"A"'), dict(input="grade(80)", output='"B"')],
    constraints=["Scores can have decimals, like 89.99."],
    starter=D('''
        def grade(score):
            pass
    '''),
    solution=D('''
        def grade(score):
            if score < 0 or score > 100:
                raise ValueError("score must be 0-100")
            if score >= 90:
                return "A"
            if score >= 80:
                return "B"
            if score >= 70:
                return "C"
            if score >= 60:
                return "D"
            return "F"
    '''),
    hints=["Check the invalid scores first and `raise ValueError`.",
           "Then test from the top grade down with `>=`: the first match wins.",
           "Is 80 a B? Make sure the boundaries use `>=`, not `>`."],
    tests=[T("A", "grade(95)", repr("A")), T("boundary B", "grade(80)", repr("B")), T("F", "grade(59.5)", repr("F")),
           T("100", "grade(100)", repr("A"), hidden=True), T("0", "grade(0)", repr("F"), hidden=True),
           T("C", "grade(70)", repr("C"), hidden=True), T("decimals", "grade(89.99)", repr("B"), hidden=True),
           R("too high", "grade(101)", "ValueError", hidden=True), R("negative", "grade(-1)", "ValueError", hidden=True)],
))

C.append(dict(
    id="leap-years", title="Leap year bugs", category="conditionals", difficulty="medium", kind="fix",
    description="These calendar helpers give wrong answers. Fix them.",
    requirements=["A year is a leap year if it divides by 4, except years that divide by 100, unless they also divide by 400.",
                  "`days_in_month(month, year)` raises `ValueError` for months outside 1–12."],
    examples=[dict(input="is_leap(2024)", output="True"), dict(input="is_leap(1900)", output="False"),
              dict(input="days_in_month(2, 2000)", output="29")],
    constraints=["Keep both functions."],
    starter=D('''
        def is_leap(year):
            if year % 4 == 0:
                return True
            elif year % 100 == 0:
                return False
            elif year % 400 == 0:
                return True
            else:
                return False

        def days_in_month(month, year):
            if month == 2:
                return 29 if is_leap(year) else 28
            elif month in (4, 6, 9, 11):
                return 30
            else:
                return 31
    '''),
    solution=D('''
        def is_leap(year):
            if year % 400 == 0:
                return True
            if year % 100 == 0:
                return False
            return year % 4 == 0

        def days_in_month(month, year):
            if not 1 <= month <= 12:
                raise ValueError("month must be 1-12")
            if month == 2:
                return 29 if is_leap(year) else 28
            if month in (4, 6, 9, 11):
                return 30
            return 31
    '''),
    hints=["Trace `is_leap(1900)`: which branch runs first?",
           "In an if/elif chain only the first true branch runs, so the most specific rule must come first.",
           "`days_in_month(13, 2023)` returns 31 right now. Add a check at the top."],
    tests=[T("2024", "is_leap(2024)", "True"), T("1900", "is_leap(1900)", "False"),
           T("2000", "is_leap(2000)", "True", hidden=True), T("2023", "is_leap(2023)", "False", hidden=True),
           T("February 1900", "days_in_month(2, 1900)", "28", hidden=True), T("February 2000", "days_in_month(2, 2000)", "29", hidden=True),
           T("April", "days_in_month(4, 2023)", "30", hidden=True), T("December", "days_in_month(12, 2023)", "31", hidden=True),
           R("month 13", "days_in_month(13, 2023)", "ValueError", hidden=True), R("month 0", "days_in_month(0, 2023)", "ValueError", hidden=True)],
))

C.append(dict(
    id="shipping-cost", title="Shipping calculator", category="conditionals", difficulty="hard", kind="function",
    description="Write `shipping_cost(weight_kg, zone, express=False)` for a parcel service.",
    requirements=["Zones: `local` costs 3.00 plus 0.50 per extra kg; `national` 5.00 plus 1.00; `international` 12.00 plus 3.00.",
                  "The first kg is included; each started kg after it counts in full (1.2 extra kg is 2).",
                  "Express doubles the price, except `local`, where it adds a flat 4.00.",
                  "Parcels of 20 kg or more get 10% off the final price.",
                  "Weights must be above 0 and at most 30; unknown zones or bad weights raise `ValueError`.",
                  "Return the price rounded to 2 decimals."],
    examples=[dict(input='shipping_cost(2.5, "national")', output="7.0"),
              dict(input='shipping_cost(3, "international", express=True)', output="36.0")],
    constraints=["Use `math.ceil` for started kilograms."],
    starter=D('''
        import math

        def shipping_cost(weight_kg, zone, express=False):
            pass
    '''),
    solution=D('''
        import math

        RATES = {"local": (3.0, 0.5), "national": (5.0, 1.0), "international": (12.0, 3.0)}

        def shipping_cost(weight_kg, zone, express=False):
            if zone not in RATES:
                raise ValueError(f"unknown zone {zone!r}")
            if not 0 < weight_kg <= 30:
                raise ValueError("weight must be above 0 and at most 30 kg")
            base, per_kg = RATES[zone]
            cost = base + max(0, math.ceil(weight_kg - 1)) * per_kg
            if express:
                cost = cost + 4 if zone == "local" else cost * 2
            if weight_kg >= 20:
                cost *= 0.9
            return round(cost, 2)
    '''),
    hints=["Put the zone prices in a dict: `{\"local\": (3.0, 0.5), ...}`.",
           "Extra kilograms: `math.ceil(weight_kg - 1)`, but never below 0.",
           "Apply the rules in order: base price, express, then the 20 kg discount."],
    tests=[T("one kg local", 'shipping_cost(1, "local")', "3.0"), T("national", 'shipping_cost(2.5, "national")', "7.0"),
           T("international express", 'shipping_cost(3, "international", True)', "36.0"),
           T("local express", 'shipping_cost(0.5, "local", True)', "7.0", hidden=True),
           T("heavy discount", 'shipping_cost(20, "national")', "21.6", hidden=True),
           T("everything", 'shipping_cost(25.2, "international", True)', "156.6", hidden=True),
           T("30 kg", 'shipping_cost(30, "local")', "15.75", hidden=True),
           R("zero weight", 'shipping_cost(0, "local")', "ValueError", hidden=True),
           R("too heavy", 'shipping_cost(31, "local")', "ValueError", hidden=True),
           R("unknown zone", 'shipping_cost(5, "mars")', "ValueError", hidden=True)],
))

# ---------------------------------------------------------------- loops

C.append(dict(
    id="count-vowels", title="Vowel counter", category="loops", difficulty="easy", kind="complete",
    description="Finish `count_vowels(text)` by filling the `____` gaps.",
    requirements=["Count a, e, i, o and u, in upper or lower case."],
    examples=[dict(input='count_vowels("Python")', output="1"), dict(input='count_vowels("AEIOU")', output="5")],
    constraints=["Only change the gaps."],
    starter=D('''
        def count_vowels(text):
            """How many of a, e, i, o, u (any case) are in text?"""
            count = 0
            for ch in ____:
                if ch.____() in "aeiou":
                    count ____ 1
            return count
    '''),
    solution=D('''
        def count_vowels(text):
            count = 0
            for ch in text:
                if ch.lower() in "aeiou":
                    count += 1
            return count
    '''),
    hints=["A `for` loop over a string gives you one character at a time.", "Which string method makes a letter lower case?",
           "`count += 1` adds one to count."],
    tests=[T("Python", 'count_vowels("Python")', "1"), T("capitals", 'count_vowels("AEIOU")', "5"),
           T("empty", 'count_vowels("")', "0", hidden=True), T("no vowels", 'count_vowels("rhythm")', "0", hidden=True),
           T("sentence", 'count_vowels("Hello, World!")', "3", hidden=True)],
))

C.append(dict(
    id="collatz-steps", title="Collatz steps", category="loops", difficulty="medium", kind="function",
    description="Start with a number n. If it's even, halve it; if it's odd, make it `3n + 1`. Repeat until you reach 1. "
                "Write `steps(n)` that returns how many steps that takes.",
    requirements=["`steps(1)` is 0.", "Numbers below 1 raise `ValueError`."],
    examples=[dict(input="steps(6)", output="8", explain="6 → 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1")],
    constraints=["Use integer division `//` so the numbers stay ints."],
    starter=D('''
        def steps(n):
            pass
    '''),
    solution=D('''
        def steps(n):
            if n < 1:
                raise ValueError("n must be at least 1")
            count = 0
            while n != 1:
                n = n // 2 if n % 2 == 0 else 3 * n + 1
                count += 1
            return count
    '''),
    hints=["You don't know how many steps there will be, so use `while`, not `for`.",
           "`n % 2 == 0` tells you n is even.", "Count each change of n, not each number you see."],
    tests=[T("six", "steps(6)", "8"), T("one", "steps(1)", "0"), T("seven", "steps(7)", "16", hidden=True),
           T("twenty-seven", "steps(27)", "111", hidden=True), R("zero", "steps(0)", "ValueError", hidden=True)],
))


def _pairs(nums, target):
    from collections import Counter
    seen, n = Counter(), 0
    for x in nums:
        n += seen[target - x]
        seen[x] += 1
    return n


_BIG = [(i * 7919) % 1000 for i in range(4000)]

C.append(dict(
    id="pair-count", title="Fast pair counting", category="loops", difficulty="hard", kind="optimize",
    description="`count_pairs(nums, target)` counts the pairs of positions `i < j` where `nums[i] + nums[j] == target`. "
                "The starter is correct but checks every pair, which is far too slow for 4,000 numbers. Make it fast.",
    requirements=["Same answers as the starter.", "4,000 numbers must take under 100 ms."],
    examples=[dict(input="count_pairs([1, 2, 3, 4, 3], 6)", output="2", explain="2 + 4 and 3 + 3")],
    constraints=["Aim for one pass over the list (O(n))."],
    starter=D('''
        def count_pairs(nums, target):
            count = 0
            for i in range(len(nums)):
                for j in range(i + 1, len(nums)):
                    if nums[i] + nums[j] == target:
                        count += 1
            return count
    '''),
    solution=D('''
        def count_pairs(nums, target):
            seen = {}
            count = 0
            for x in nums:
                count += seen.get(target - x, 0)
                seen[x] = seen.get(x, 0) + 1
            return count
    '''),
    hints=["The double loop does about 8 million checks for 4,000 numbers.",
           "Walk the list once. For each number x, how many earlier numbers would pair with it?",
           "Keep a dict of how often each number has appeared so far: `seen[target - x]` is the number of new pairs."],
    setup=D('''
        _BIG = [(i * 7919) % 1000 for i in range(4000)]
    '''),
    tests=[T("example", "count_pairs([1, 2, 3, 4, 3], 6)", "2"), T("repeats", "count_pairs([1, 1, 1], 2)", "3"),
           T("empty", "count_pairs([], 5)", "0", hidden=True), T("one number", "count_pairs([5], 10)", "0", hidden=True),
           T("negatives", "count_pairs([-1, 7, 3, -3, 4], 4)", "1", hidden=True),
           T("4,000 numbers, fast", "count_pairs(_BIG, 1000)", repr(_pairs(_BIG, 1000)), hidden=True, max_ms=100)],
    time_limit=8,
))

# ---------------------------------------------------------------- collections

C.append(dict(
    id="word-counts", title="Word counts", category="collections", difficulty="easy", kind="function",
    description="Write `word_counts(text)` that returns a dict of how often each word appears.",
    requirements=["Words are separated by whitespace and counted in lower case.",
                  "Remove `. , ! ? ; :` from both ends of each word; skip words that end up empty."],
    examples=[dict(input='word_counts("The cat. the CAT!")', output="{'the': 2, 'cat': 2}")],
    constraints=["Apostrophes inside words stay: `don't` is one word."],
    starter=D('''
        def word_counts(text):
            pass
    '''),
    solution=D('''
        def word_counts(text):
            counts = {}
            for word in text.lower().split():
                word = word.strip(".,!?;:")
                if word:
                    counts[word] = counts.get(word, 0) + 1
            return counts
    '''),
    hints=["`text.split()` splits on any whitespace.", "`word.strip(\".,!?;:\")` removes those characters from both ends.",
           "`counts.get(word, 0) + 1` works even for a new word."],
    tests=[T("example", 'word_counts("The cat. the CAT!")', "{'the': 2, 'cat': 2}"),
           T("empty", 'word_counts("")', "{}", hidden=True), T("punctuation", 'word_counts("Hi, hi; HI?")', "{'hi': 3}", hidden=True),
           T("extra spaces", 'word_counts("a b  c")', "{'a': 1, 'b': 1, 'c': 1}", hidden=True),
           T("only dots", 'word_counts("...")', "{}", hidden=True), T("apostrophe", 'word_counts("Don\'t stop")', "{\"don't\": 1, 'stop': 1}", hidden=True)],
))

C.append(dict(
    id="merge-inventory", title="Inventory merge", category="collections", difficulty="medium", kind="fix",
    description="`merge_inventory(a, b)` should add two stock counts together. It crashes on new items and changes its input. Fix it.",
    requirements=["Return a **new** dict; `a` and `b` must not change.", "Items in only one dict keep their count.",
                  "Leave out items whose total is 0 or less."],
    examples=[dict(input='merge_inventory({"apple": 2}, {"pear": 1})', output="{'apple': 2, 'pear': 1}")],
    constraints=["Counts are ints."],
    starter=D('''
        def merge_inventory(a, b):
            """Returns a new dict with the counts from a and b added together."""
            result = a
            for item in b:
                result[item] = result[item] + b[item]
            return result
    '''),
    solution=D('''
        def merge_inventory(a, b):
            result = dict(a)
            for item, count in b.items():
                result[item] = result.get(item, 0) + count
            return {item: n for item, n in result.items() if n > 0}
    '''),
    hints=["`result = a` doesn't copy: both names point at the same dict. Try `dict(a)`.",
           "`result[item]` fails for a new item. `result.get(item, 0)` doesn't.",
           "Build the answer from the items with a positive count."],
    tests=[T("new item", 'merge_inventory({"apple": 2}, {"pear": 1})', "{'apple': 2, 'pear': 1}"),
           T("input unchanged", '(lambda a: (merge_inventory(a, {"apple": 1}), a)[1])({"apple": 2})', "{'apple': 2}"),
           T("cancel out", 'merge_inventory({"x": 1}, {"x": -1})', "{}", hidden=True),
           T("both empty", "merge_inventory({}, {})", "{}", hidden=True),
           T("mixed", 'merge_inventory({"a": 1, "b": 2}, {"b": 3, "c": 0})', "{'a': 1, 'b': 5}", hidden=True)],
))

C.append(dict(
    id="gradebook", title="Gradebook app", category="collections", difficulty="hard", kind="app",
    description="Build a small `Gradebook` class that a teacher could use.",
    requirements=["`add(student, subject, score)`: scores 0–100, otherwise `ValueError`; adding the same subject again replaces the score.",
                  "`average(student)`: the mean of their scores, rounded to 1 decimal; unknown students raise `KeyError`.",
                  "`top(n)`: up to n `(student, average)` tuples, best average first, ties by name A–Z.",
                  "`subject_report(subject)`: dict of student → score for that subject, students A–Z.",
                  "`remove(student)` deletes a student."],
    examples=[dict(input='g.add("Ana", "math", 90); g.add("Ana", "art", 80); g.average("Ana")', output="85.0")],
    constraints=["Use a dict of dicts: `{student: {subject: score}}`."],
    starter=D('''
        class Gradebook:
            def __init__(self):
                self.scores = {}

            def add(self, student, subject, score):
                pass

            def average(self, student):
                pass

            def top(self, n):
                pass

            def subject_report(self, subject):
                pass

            def remove(self, student):
                pass
    '''),
    solution=D('''
        class Gradebook:
            def __init__(self):
                self.scores = {}

            def add(self, student, subject, score):
                if not 0 <= score <= 100:
                    raise ValueError("score must be 0-100")
                self.scores.setdefault(student, {})[subject] = score

            def average(self, student):
                marks = self.scores[student]
                return round(sum(marks.values()) / len(marks), 1)

            def top(self, n):
                ranked = sorted(self.scores, key=lambda s: (-self.average(s), s))
                return [(s, self.average(s)) for s in ranked[:n]]

            def subject_report(self, subject):
                return {s: marks[subject] for s, marks in sorted(self.scores.items()) if subject in marks}

            def remove(self, student):
                del self.scores[student]
    '''),
    hints=["`self.scores.setdefault(student, {})[subject] = score` creates the inner dict when needed.",
           "`sorted(..., key=lambda s: (-average, s))` sorts high averages first and names A–Z on ties.",
           "`self.scores[student]` raises `KeyError` for you when the student doesn't exist."],
    setup=D('''
        def _book():
            g = Gradebook()
            g.add("Ana", "math", 90); g.add("Ana", "art", 80)
            g.add("Ben", "math", 70)
            g.add("Cy", "math", 85); g.add("Cy", "art", 85)
            return g
    '''),
    tests=[T("average", '_book().average("Ana")', "85.0"), T("top two", "_book().top(2)", "[('Ana', 85.0), ('Cy', 85.0)]"),
           T("replace a score", '(lambda g: (g.add("Ben", "math", 100), g.average("Ben"))[1])(_book())', "100.0", hidden=True),
           R("unknown student", '_book().average("Zed")', "KeyError", hidden=True),
           R("score too high", '_book().add("Ana", "pe", 101)', "ValueError", hidden=True),
           T("subject report", '_book().subject_report("math")', "{'Ana': 90, 'Ben': 70, 'Cy': 85}", hidden=True),
           T("top more than all", "len(_book().top(10))", "3", hidden=True),
           T("remove", '(lambda g: (g.remove("Ana"), g.top(1))[1])(_book())', "[('Cy', 85.0)]", hidden=True),
           T("rounding", '(lambda g: (g.add("Z", "a", 1), g.add("Z", "b", 2), g.add("Z", "c", 2), g.average("Z"))[3])(Gradebook())', "1.7", hidden=True)],
))

# ---------------------------------------------------------------- functions

C.append(dict(
    id="scope-surprise", title="Scope surprise", category="functions", difficulty="easy", kind="predict",
    description="Predict exactly what this program prints. Two of Python's classic surprises are hiding in it.",
    requirements=["Set `prediction` to the program's output, one printed line per line."],
    examples=[dict(input="print(1, 2)", output="1 2")],
    constraints=["Think about which `x` each line uses, and when `box=[]` is created."],
    starter=D('''
        # What does this program print?
        #
        #   x = 10
        #
        #   def change(x):
        #       x = x + 5
        #       return x
        #
        #   def add_item(item, box=[]):
        #       box.append(item)
        #       return len(box)
        #
        #   print(change(x), x)
        #   print(add_item("a"), add_item("b"))
        #
        prediction = """
        """
    '''),
    solution=D('''
        prediction = """
        15 10
        1 2
        """
    '''),
    hints=["Inside `change`, `x` is a parameter: a new local name. Does the outer `x` change?",
           "A default value like `box=[]` is created once, when the function is defined.",
           "So both calls to `add_item` share the same list."],
    tests=[T("two printed lines", "len(prediction.strip().splitlines())", "2"),
           T("exact output", "prediction.strip()", repr("15 10\n1 2"), hidden=True)],
))

C.append(dict(
    id="compose", title="Function pipeline", category="functions", difficulty="medium", kind="complete",
    description="`compose(f, g, h)` returns a new function that applies h, then g, then f. Fill in the gaps.",
    requirements=["`compose(f, g)(x) == f(g(x))`", "`compose()` with no functions returns its input unchanged."],
    examples=[dict(input="compose(str, abs)(-5)", output="'5'"), dict(input="compose(lambda x: x + 1, lambda x: x * 2)(3)", output="7")],
    constraints=["Only change the gaps."],
    starter=D('''
        def compose(*funcs):
            """compose(f, g, h)(x) == f(g(h(x)))."""
            def composed(x):
                for f in ____(funcs):
                    x = ____
                return x
            return ____
    '''),
    solution=D('''
        def compose(*funcs):
            def composed(x):
                for f in reversed(funcs):
                    x = f(x)
                return x
            return composed
    '''),
    hints=["The last function listed runs first. Which built-in walks a sequence backwards?",
           "Each step feeds the current value into the next function.", "`compose` returns the inner function itself, not a call to it."],
    tests=[T("str of abs", "compose(str, abs)(-5)", repr("5")), T("order matters", "compose(lambda x: x + 1, lambda x: x * 2)(3)", "7"),
           T("no functions", "compose()(42)", "42", hidden=True), T("one function", 'compose(len)("abc")', "3", hidden=True),
           T("three functions", "compose(lambda x: x - 1, lambda x: x * x, abs)(-3)", "8", hidden=True)],
))

C.append(dict(
    id="memoize", title="Build a memoizer", category="functions", difficulty="hard", kind="function",
    description="Write a decorator `memoize(fn)` that remembers results, so a call with the same arguments is answered from a cache.",
    requirements=["Cache by the positional arguments.", "The wrapper counts `hits` and `misses` as attributes.",
                  "`wrapper.clear()` empties the cache and resets both counts to 0.",
                  "The wrapper keeps the original function's `__name__`."],
    examples=[dict(input="m = memoize(square); m(3); m(3); m.hits, m.misses", output="(1, 1)")],
    constraints=["Use `functools.wraps`. Arguments are hashable."],
    starter=D('''
        import functools

        def memoize(fn):
            pass
    '''),
    solution=D('''
        import functools

        def memoize(fn):
            cache = {}

            @functools.wraps(fn)
            def wrapper(*args):
                if args in cache:
                    wrapper.hits += 1
                    return cache[args]
                wrapper.misses += 1
                cache[args] = result = fn(*args)
                return result

            def clear():
                cache.clear()
                wrapper.hits = wrapper.misses = 0

            wrapper.hits = wrapper.misses = 0
            wrapper.clear = clear
            return wrapper
    '''),
    hints=["Keep a dict inside `memoize`; the inner function can read and change it.",
           "Functions are objects: `wrapper.hits = 0` gives the wrapper an attribute.",
           "`args` (a tuple) can be the dict key."],
    setup=D('''
        def _factory():
            calls = []
            def square(n):
                calls.append(n)
                return n * n
            return square, calls

        def _demo():
            sq, calls = _factory()
            m = memoize(sq)
            return m(3), m(3), m(4), calls, m.hits, m.misses

        def _clear():
            sq, calls = _factory()
            m = memoize(sq)
            m(2); m(2); m.clear(); m(2)
            return calls, m.hits, m.misses

        def _fib():
            @memoize
            def fib(n):
                return n if n < 2 else fib(n - 1) + fib(n - 2)
            return fib(80)
    '''),
    tests=[T("caches", "_demo()", "(9, 9, 16, [3, 4], 1, 2)"), T("keeps the name", "memoize(abs).__name__", repr("abs")),
           T("clear", "_clear()", "([2, 2], 0, 1)", hidden=True),
           T("two arguments", "(lambda m: (m(1, 2), m(1, 2), m.hits))(memoize(lambda a, b: a + b))", "(3, 3, 1)", hidden=True),
           T("fast fibonacci", "_fib()", "23416728348467685", hidden=True, max_ms=50)],
))

# ---------------------------------------------------------------- oop

C.append(dict(
    id="rectangle", title="Rectangle class", category="oop", difficulty="easy", kind="complete",
    description="Finish the `Rectangle` class by filling the `____` gaps.",
    requirements=["`area()`, `perimeter()` and `is_square()` work as their names say."],
    examples=[dict(input="Rectangle(3, 4).area()", output="12"), dict(input="Rectangle(3, 4).perimeter()", output="14")],
    constraints=["Only change the gaps."],
    starter=D('''
        class Rectangle:
            def __init__(self, width, height):
                if width <= 0 or height <= 0:
                    raise ValueError("sides must be positive")
                self.width = ____
                self.height = ____

            def area(self):
                return ____

            def perimeter(self):
                return ____

            def is_square(self):
                return ____

            def __repr__(self):
                return f"Rectangle({self.width}, {self.height})"
    '''),
    solution=D('''
        class Rectangle:
            def __init__(self, width, height):
                if width <= 0 or height <= 0:
                    raise ValueError("sides must be positive")
                self.width = width
                self.height = height

            def area(self):
                return self.width * self.height

            def perimeter(self):
                return 2 * (self.width + self.height)

            def is_square(self):
                return self.width == self.height

            def __repr__(self):
                return f"Rectangle({self.width}, {self.height})"
    '''),
    hints=["`__init__` stores the arguments on `self`.", "Methods read them back as `self.width` and `self.height`.",
           "`is_square` returns a comparison, which is already True or False."],
    tests=[T("area", "Rectangle(3, 4).area()", "12"), T("perimeter", "Rectangle(3, 4).perimeter()", "14"),
           T("square", "Rectangle(5, 5).is_square()", "True", hidden=True), T("not square", "Rectangle(5, 4).is_square()", "False", hidden=True),
           T("repr", "repr(Rectangle(3, 4))", repr("Rectangle(3, 4)"), hidden=True), R("zero side", "Rectangle(0, 1)", "ValueError", hidden=True)],
))

C.append(dict(
    id="bank-account", title="Bank account bugs", category="oop", difficulty="medium", kind="fix",
    description="This `Account` class has three bugs. One of them makes every account share the same history. Find them all.",
    requirements=["Each account has its own `history` list of `(action, amount)` tuples.",
                  "`withdraw` raises `ValueError` for amounts of 0 or less, or more than the balance.",
                  "A failed withdrawal leaves the balance and history unchanged."],
    examples=[dict(input='a = Account("Ana", 100); a.deposit(50); a.withdraw(30); a.balance', output="120")],
    constraints=["Keep the method names."],
    starter=D('''
        class Account:
            history = []

            def __init__(self, owner, balance=0):
                self.owner = owner
                self.balance = balance

            def deposit(self, amount):
                if amount <= 0:
                    raise ValueError("deposit must be positive")
                self.balance += amount
                self.history.append(("deposit", amount))

            def withdraw(amount):
                if amount > self.balance:
                    raise ValueError("insufficient funds")
                self.balance -= amount
                self.history.append(("withdraw", amount))
    '''),
    solution=D('''
        class Account:
            def __init__(self, owner, balance=0):
                self.owner = owner
                self.balance = balance
                self.history = []

            def deposit(self, amount):
                if amount <= 0:
                    raise ValueError("deposit must be positive")
                self.balance += amount
                self.history.append(("deposit", amount))

            def withdraw(self, amount):
                if amount <= 0:
                    raise ValueError("withdrawal must be positive")
                if amount > self.balance:
                    raise ValueError("insufficient funds")
                self.balance -= amount
                self.history.append(("withdraw", amount))
    '''),
    hints=["Every method needs `self` as its first parameter.",
           "A list written in the class body belongs to the class, so all accounts share it. Create it in `__init__`.",
           "What happens with `withdraw(0)` or `withdraw(-5)`?"],
    setup=D('''
        def _acct():
            a = Account("Ana", 100)
            a.deposit(50)
            a.withdraw(30)
            return a.balance, a.history

        def _failed():
            a = Account("A", 10)
            try:
                a.withdraw(99)
            except ValueError:
                pass
            return a.balance, a.history
    '''),
    tests=[T("deposit and withdraw", "_acct()", "(120, [('deposit', 50), ('withdraw', 30)])"),
           T("own history", '(lambda a, b: (a.deposit(5), b.history)[1])(Account("A"), Account("B"))', "[]"),
           R("too much", 'Account("A", 10).withdraw(20)', "ValueError", hidden=True),
           R("zero", 'Account("A", 10).withdraw(0)', "ValueError", hidden=True),
           R("negative deposit", 'Account("A").deposit(-1)', "ValueError", hidden=True),
           T("failed withdrawal changes nothing", "_failed()", "(10, [])", hidden=True)],
))

C.append(dict(
    id="library", title="Library system", category="oop", difficulty="hard", kind="app",
    description="Build a small library app with two classes: `Book(title, author, isbn)` and `Library`.",
    requirements=["`add_book(book)`: a second book with the same ISBN raises `ValueError`.",
                  "`checkout(isbn, member, day)`: unknown ISBN → `KeyError`; already out → `ValueError`; a member can have at most 3 books (`ValueError`).",
                  "`return_book(isbn, day)` returns the late fee: loans last 14 days, then 0.25 per day, at most 5.00. Returning a book that isn't out → `ValueError`.",
                  "`available()`: titles on the shelf, A–Z. `loans_of(member)`: that member's titles, A–Z."],
    examples=[dict(input='lib.checkout("isbn0", "sam", 1); lib.return_book("isbn0", 20)', output="1.25", explain="Due on day 15, 5 days late.")],
    constraints=["Days are whole numbers."],
    starter=D('''
        class Book:
            def __init__(self, title, author, isbn):
                self.title = title
                self.author = author
                self.isbn = isbn


        class Library:
            LOAN_DAYS = 14
            FEE_PER_DAY = 0.25
            MAX_FEE = 5.0
            MAX_LOANS = 3

            def __init__(self):
                self.books = {}   # isbn -> Book
                self.loans = {}   # isbn -> (member, day)

            def add_book(self, book):
                pass

            def checkout(self, isbn, member, day):
                pass

            def return_book(self, isbn, day):
                pass

            def available(self):
                pass

            def loans_of(self, member):
                pass
    '''),
    solution=D('''
        class Book:
            def __init__(self, title, author, isbn):
                self.title = title
                self.author = author
                self.isbn = isbn


        class Library:
            LOAN_DAYS = 14
            FEE_PER_DAY = 0.25
            MAX_FEE = 5.0
            MAX_LOANS = 3

            def __init__(self):
                self.books = {}
                self.loans = {}

            def add_book(self, book):
                if book.isbn in self.books:
                    raise ValueError("duplicate ISBN")
                self.books[book.isbn] = book

            def checkout(self, isbn, member, day):
                if isbn not in self.books:
                    raise KeyError(isbn)
                if isbn in self.loans:
                    raise ValueError("already checked out")
                if sum(1 for m, _ in self.loans.values() if m == member) >= self.MAX_LOANS:
                    raise ValueError("too many loans")
                self.loans[isbn] = (member, day)

            def return_book(self, isbn, day):
                if isbn not in self.loans:
                    raise ValueError("not checked out")
                _, start = self.loans.pop(isbn)
                late = max(0, day - (start + self.LOAN_DAYS))
                return min(self.MAX_FEE, late * self.FEE_PER_DAY)

            def available(self):
                return sorted(b.title for i, b in self.books.items() if i not in self.loans)

            def loans_of(self, member):
                return sorted(self.books[i].title for i, (m, _) in self.loans.items() if m == member)
    '''),
    hints=["Keep loans in a dict from ISBN to `(member, day)`; a book is out if its ISBN is a key.",
           "The fee: `late = max(0, day - (start + 14))`, then `min(5.0, late * 0.25)`.",
           "Count a member's loans with `sum(1 for m, _ in self.loans.values() if m == member)`."],
    setup=D('''
        def _lib():
            lib = Library()
            for i, t in enumerate(["Dune", "Emma", "Ulysses", "Beloved", "Kindred"]):
                lib.add_book(Book(t, "Author", f"isbn{i}"))
            return lib

        def _out():
            lib = _lib()
            lib.checkout("isbn0", "sam", 1)
            return lib.available(), lib.loans_of("sam")

        def _fee(return_day):
            lib = _lib()
            lib.checkout("isbn0", "sam", 1)
            return lib.return_book("isbn0", return_day)

        def _fourth():
            lib = _lib()
            for i in range(4):
                lib.checkout(f"isbn{i}", "sam", 1)
    '''),
    tests=[T("shelf", "_lib().available()", "['Beloved', 'Dune', 'Emma', 'Kindred', 'Ulysses']"),
           T("checkout", "_out()", "(['Beloved', 'Emma', 'Kindred', 'Ulysses'], ['Dune'])"),
           T("on time", "_fee(15)", "0.0", hidden=True), T("five days late", "_fee(20)", "1.25", hidden=True),
           T("fee cap", "_fee(100)", "5.0", hidden=True),
           R("checked out twice", '(lambda l: (l.checkout("isbn1", "a", 1), l.checkout("isbn1", "b", 2)))(_lib())', "ValueError", hidden=True),
           R("fourth book", "_fourth()", "ValueError", hidden=True),
           R("unknown book", '_lib().checkout("nope", "sam", 1)', "KeyError", hidden=True),
           R("return without loan", '_lib().return_book("isbn1", 5)', "ValueError", hidden=True),
           R("duplicate ISBN", '_lib().add_book(Book("X", "Y", "isbn0"))', "ValueError", hidden=True)],
))

# ---------------------------------------------------------------- algorithms

C.append(dict(
    id="binary-search", title="Binary search", category="algorithms", difficulty="easy", kind="algorithm",
    description="Write `binary_search(items, target)` for a sorted list of distinct numbers. Return the index of `target`, or -1 if it isn't there.",
    requirements=["Halve the search range each step: O(log n).", "Don't use `in`, `.index()` or a loop over every item."],
    examples=[dict(input="binary_search([1, 3, 5, 7], 5)", output="2"), dict(input="binary_search([1, 3, 5, 7], 4)", output="-1")],
    constraints=["Up to 1,000,000 items; 51 searches must finish in 30 ms."],
    starter=D('''
        def binary_search(items, target):
            pass
    '''),
    solution=D('''
        def binary_search(items, target):
            lo, hi = 0, len(items) - 1
            while lo <= hi:
                mid = (lo + hi) // 2
                if items[mid] == target:
                    return mid
                if items[mid] < target:
                    lo = mid + 1
                else:
                    hi = mid - 1
            return -1
    '''),
    hints=["Keep two indexes, `lo` and `hi`, for the part of the list that could still hold the target.",
           "Look at the middle item. If it's too small, the target must be to its right.",
           "Stop when `lo > hi`: the range is empty, so return -1."],
    setup=D('''
        _BIG = list(range(0, 2_000_000, 2))
        def _many():
            return [binary_search(_BIG, t) for t in range(0, 2_000_000, 40_000)] + [binary_search(_BIG, 7)]
    '''),
    tests=[T("found", "binary_search([1, 3, 5, 7], 5)", "2"), T("missing", "binary_search([1, 3, 5, 7], 4)", "-1"),
           T("empty", "binary_search([], 3)", "-1", hidden=True), T("single", "binary_search([9], 9)", "0", hidden=True),
           T("first and last", "(binary_search([2, 4, 6], 2), binary_search([2, 4, 6], 6))", "(0, 2)", hidden=True),
           T("a million items, fast", "_many()", repr([t // 2 for t in range(0, 2_000_000, 40_000)] + [-1]), hidden=True, max_ms=30)],
    time_limit=8,
))

C.append(dict(
    id="balanced-brackets", title="Balanced brackets", category="algorithms", difficulty="medium", kind="algorithm",
    description="Write `is_balanced(s)`: True when every `(`, `[` and `{` is closed by the matching bracket in the right order.",
    requirements=["Ignore every other character.", "An empty string is balanced."],
    examples=[dict(input='is_balanced("(a[b]{c})")', output="True"), dict(input='is_balanced("([)]")', output="False")],
    constraints=["Use a list as a stack."],
    starter=D('''
        def is_balanced(s):
            pass
    '''),
    solution=D('''
        def is_balanced(s):
            pairs = {")": "(", "]": "[", "}": "{"}
            stack = []
            for ch in s:
                if ch in "([{":
                    stack.append(ch)
                elif ch in pairs:
                    if not stack or stack.pop() != pairs[ch]:
                        return False
            return not stack
    '''),
    hints=["Push each opening bracket onto a list.", "A closing bracket must match the most recent opening one: `stack.pop()`.",
           "At the end, anything left on the stack was never closed."],
    tests=[T("nested", 'is_balanced("(a[b]{c})")', "True"), T("crossed", 'is_balanced("([)]")', "False"),
           T("empty", 'is_balanced("")', "True", hidden=True), T("unclosed", 'is_balanced("(((")', "False", hidden=True),
           T("lonely closer", 'is_balanced("}")', "False", hidden=True), T("code", 'is_balanced("x = [1, {2: (3)}]")', "True", hidden=True),
           T("backwards", 'is_balanced(")(")', "False", hidden=True)],
))

C.append(dict(
    id="grid-path", title="Shortest path in a maze", category="algorithms", difficulty="hard", kind="algorithm",
    description="A maze is a list of strings: `S` start, `E` exit, `#` wall, `.` open. You move up, down, left or right. "
                "Write `shortest_path(grid)` that returns the fewest moves from S to E, or -1 if E can't be reached.",
    requirements=["Raise `ValueError` if the grid has no S or no E.", "Big open grids (60 × 60) must take under 200 ms."],
    examples=[dict(input='shortest_path(["S.#", ".##", "..E"])', output="4")],
    constraints=["Breadth-first search finds shortest paths in grids like this."],
    starter=D('''
        from collections import deque

        def shortest_path(grid):
            pass
    '''),
    solution=D('''
        from collections import deque

        def shortest_path(grid):
            start = end = None
            for r, row in enumerate(grid):
                for c, ch in enumerate(row):
                    if ch == "S":
                        start = (r, c)
                    elif ch == "E":
                        end = (r, c)
            if start is None or end is None:
                raise ValueError("the grid needs S and E")
            queue, seen = deque([(start, 0)]), {start}
            while queue:
                (r, c), d = queue.popleft()
                if (r, c) == end:
                    return d
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= nr < len(grid) and 0 <= nc < len(grid[nr]) and grid[nr][nc] != "#" and (nr, nc) not in seen:
                        seen.add((nr, nc))
                        queue.append(((nr, nc), d + 1))
            return -1
    '''),
    hints=["Find S and E first.", "Use a queue (`deque`) of `(position, distance)` and a set of cells you've already queued.",
           "Because BFS explores in order of distance, the first time you reach E is the shortest path."],
    setup=D('''
        _MAZE = ["S.....", "####.#", "...#..", ".#.##.", ".#...E"]
        _OPEN = ["S" + "." * 59] + ["." * 60] * 58 + ["." * 59 + "E"]
    '''),
    tests=[T("small", 'shortest_path(["S.#", ".##", "..E"])', "4"), T("blocked", 'shortest_path(["S#E"])', "-1"),
           T("neighbours", 'shortest_path(["SE"])', "1", hidden=True), T("maze", "shortest_path(_MAZE)", "9", hidden=True),
           T("60 × 60, fast", "shortest_path(_OPEN)", "118", hidden=True, max_ms=200),
           R("no start", 'shortest_path(["..E"])', "ValueError", hidden=True)],
))

# ---------------------------------------------------------------- math

C.append(dict(
    id="dot-product", title="Dot product", category="math", difficulty="easy", kind="function",
    description="The dot product multiplies two vectors position by position and adds it all up. It's the heart of every neural network layer. Write `dot(u, v)`.",
    requirements=["Vectors of different lengths raise `ValueError`.", "Two empty vectors give 0."],
    examples=[dict(input="dot([1, 2, 3], [4, 5, 6])", output="32", explain="1·4 + 2·5 + 3·6")],
    constraints=["Plain Python lists; no NumPy."],
    starter=D('''
        def dot(u, v):
            pass
    '''),
    solution=D('''
        def dot(u, v):
            if len(u) != len(v):
                raise ValueError("vectors must have the same length")
            return sum(a * b for a, b in zip(u, v))
    '''),
    hints=["`zip(u, v)` pairs up the items.", "`sum(a * b for a, b in zip(u, v))` does it in one line.", "Check the lengths first."],
    tests=[T("example", "dot([1, 2, 3], [4, 5, 6])", "32"), T("empty", "dot([], [])", "0"),
           T("decimals", "dot([0.5, 1.5], [2, 4])", "7.0", hidden=True), T("negatives", "dot([-1, 2], [3, -4])", "-11", hidden=True),
           R("different lengths", "dot([1], [1, 2])", "ValueError", hidden=True)],
))

C.append(dict(
    id="cosine-similarity", title="Cosine similarity", category="math", difficulty="medium", kind="function",
    description="Search engines and chatbots compare meaning with cosine similarity: the dot product divided by both lengths. "
                "Write `cosine_similarity(u, v)`.",
    requirements=["Return a float from -1 to 1.", "If either vector is all zeros, return 0.0.",
                  "Different lengths raise `ValueError`."],
    examples=[dict(input="cosine_similarity([1, 2], [2, 4])", output="1.0", explain="Same direction."),
              dict(input="cosine_similarity([1, 0], [0, 1])", output="0.0", explain="At right angles.")],
    constraints=["Use `math.sqrt`; no NumPy."],
    starter=D('''
        import math

        def cosine_similarity(u, v):
            pass
    '''),
    solution=D('''
        import math

        def cosine_similarity(u, v):
            if len(u) != len(v):
                raise ValueError("vectors must have the same length")
            nu = math.sqrt(sum(a * a for a in u))
            nv = math.sqrt(sum(b * b for b in v))
            if nu == 0 or nv == 0:
                return 0.0
            return sum(a * b for a, b in zip(u, v)) / (nu * nv)
    '''),
    hints=["A vector's length is `math.sqrt(sum(x * x for x in u))`.", "Divide the dot product by the two lengths multiplied together.",
           "Check for a zero length before you divide."],
    tests=[T("right angle", "cosine_similarity([1, 0], [0, 1])", "0.0"), T("same direction", "cosine_similarity([1, 2], [2, 4])", "1.0"),
           T("opposite", "cosine_similarity([1, 0], [-1, 0])", "-1.0", hidden=True),
           T("close", "cosine_similarity([3, 4], [4, 3])", "0.96", hidden=True),
           T("zero vector", "cosine_similarity([0, 0], [1, 2])", "0.0", hidden=True),
           R("different lengths", "cosine_similarity([1], [1, 2])", "ValueError", hidden=True)],
))

C.append(dict(
    id="least-squares", title="Line of best fit", category="math", difficulty="hard", kind="function",
    description="Linear regression by hand. Write `fit_line(xs, ys)` returning `(slope, intercept)` of the least-squares line, "
                "and `r_squared(xs, ys)` saying how well that line fits.",
    requirements=["slope = Σ(x − x̄)(y − ȳ) / Σ(x − x̄)², intercept = ȳ − slope · x̄",
                  "R² = 1 − SS_res / SS_tot, and 1.0 when all ys are equal.",
                  "Raise `ValueError` for fewer than 2 points, different lengths, or all xs equal."],
    examples=[dict(input="fit_line([1, 2, 3, 4], [2, 3, 5, 4])", output="(0.8, 1.5)"),
              dict(input="r_squared([1, 2, 3, 4], [2, 3, 5, 4])", output="0.64")],
    constraints=["No NumPy: the point is to see the formula work."],
    starter=D('''
        def fit_line(xs, ys):
            pass

        def r_squared(xs, ys):
            pass
    '''),
    solution=D('''
        def fit_line(xs, ys):
            if len(xs) != len(ys) or len(xs) < 2:
                raise ValueError("need at least 2 points with matching lengths")
            mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
            sxx = sum((x - mx) ** 2 for x in xs)
            if sxx == 0:
                raise ValueError("all xs are equal")
            slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
            return slope, my - slope * mx

        def r_squared(xs, ys):
            slope, intercept = fit_line(xs, ys)
            my = sum(ys) / len(ys)
            ss_tot = sum((y - my) ** 2 for y in ys)
            if ss_tot == 0:
                return 1.0
            ss_res = sum((y - (slope * x + intercept)) ** 2 for x, y in zip(xs, ys))
            return 1 - ss_res / ss_tot
    '''),
    hints=["Work out the two means first.", "Σ(x − x̄)² is 0 exactly when all xs are equal: that's your error check.",
           "For R², predict each y with the line, then compare squared errors with the spread of ys around their mean."],
    tests=[T("perfect line", "fit_line([1, 2, 3], [2, 4, 6])", "(2.0, 0.0)"), T("noisy", "fit_line([1, 2, 3, 4], [2, 3, 5, 4])", "(0.8, 1.5)"),
           T("with intercept", "fit_line([0, 1, 2, 3], [1, 3, 5, 7])", "(2.0, 1.0)", hidden=True),
           T("R² noisy", "r_squared([1, 2, 3, 4], [2, 3, 5, 4])", "0.64", hidden=True),
           T("R² perfect", "r_squared([1, 2, 3], [2, 4, 6])", "1.0", hidden=True),
           T("R² flat", "r_squared([1, 2, 3], [5, 5, 5])", "1.0", hidden=True),
           R("one point", "fit_line([1], [2])", "ValueError", hidden=True), R("same xs", "fit_line([2, 2], [1, 3])", "ValueError", hidden=True),
           R("lengths", "fit_line([1, 2], [1])", "ValueError", hidden=True)],
))

# ---------------------------------------------------------------- data

C.append(dict(
    id="min-max-scale", title="Min–max scaling", category="data", difficulty="easy", kind="function",
    description="Before training, features are often scaled to the range 0–1. Write `normalize(arr)` for a NumPy array.",
    requirements=["Return a new NumPy array: `(x − min) / (max − min)`.", "If all values are equal, return an array of zeros.",
                  "Don't change the input."],
    examples=[dict(input="normalize(np.array([2, 4, 6]))", output="array([0. , 0.5, 1. ])")],
    constraints=["Use NumPy operations, not a Python loop."],
    starter=D('''
        import numpy as np

        def normalize(arr):
            pass
    '''),
    solution=D('''
        import numpy as np

        def normalize(arr):
            arr = np.asarray(arr, dtype=float)
            lo, hi = arr.min(), arr.max()
            if hi == lo:
                return np.zeros_like(arr)
            return (arr - lo) / (hi - lo)
    '''),
    hints=["`arr.min()` and `arr.max()` give the range.", "Arithmetic on an array works on every element at once.",
           "`np.zeros_like(arr)` makes zeros of the same shape."],
    setup=D('''
        import numpy as np
    '''),
    tests=[T("example", "normalize(np.array([2, 4, 6]))", "[0.0, 0.5, 1.0]"),
           T("returns an array", "type(normalize(np.array([1.0, 2.0]))).__name__", repr("ndarray")),
           T("constant", "normalize(np.array([3, 3, 3]))", "[0.0, 0.0, 0.0]", hidden=True),
           T("negatives", "normalize(np.array([-5, 0, 5]))", "[0.0, 0.5, 1.0]", hidden=True),
           T("input unchanged", "(lambda a: (normalize(a), a)[1])(np.array([1.0, 3.0]))", "[1.0, 3.0]", hidden=True)],
))

C.append(dict(
    id="vectorize-totals", title="Vectorize the loop", category="data", difficulty="medium", kind="optimize",
    description="`order_totals` works out price × quantity for each order and gives a discount on orders over 100. "
                "It loops in Python, which is slow for a million orders. Rewrite it with NumPy.",
    requirements=["Same results as the starter (a NumPy float array).", "Exactly 100 gets no discount.",
                  "1,000,000 orders must take under 50 ms."],
    examples=[dict(input="order_totals(np.array([10.0, 60.0]), np.array([2, 2]), 0.5)", output="array([20., 60.])",
                   explain="120 is over 100, so half off.")],
    constraints=["Use `np.where` instead of `if` inside a loop."],
    starter=D('''
        import numpy as np

        def order_totals(prices, quantities, discount):
            """Total per order: price * quantity, minus `discount` (a fraction) on totals over 100."""
            totals = []
            for p, q in zip(prices, quantities):
                t = p * q
                if t > 100:
                    t = t * (1 - discount)
                totals.append(t)
            return np.array(totals, dtype=float)
    '''),
    solution=D('''
        import numpy as np

        def order_totals(prices, quantities, discount):
            totals = np.asarray(prices, dtype=float) * np.asarray(quantities)
            return np.where(totals > 100, totals * (1 - discount), totals)
    '''),
    hints=["`prices * quantities` multiplies whole arrays at once.", "`np.where(condition, a, b)` picks from a where the condition holds, else from b.",
           "No loop, no list: the whole function is two lines."],
    setup=D('''
        import numpy as np
    '''),
    hidden_setup=D('''
        _rng = np.random.default_rng(0)
        _P = _rng.uniform(1, 50, 1_000_000)
        _Q = _rng.integers(1, 10, 1_000_000)
        _T = _P * _Q
        _EXPECTED = np.where(_T > 100, _T * 0.9, _T)
    '''),
    tests=[T("example", "order_totals(np.array([10.0, 60.0]), np.array([2, 2]), 0.5)", "[20.0, 60.0]"),
           T("exactly 100", "order_totals(np.array([50.0]), np.array([2]), 0.5)", "[100.0]", hidden=True),
           T("a million orders, fast", "bool(np.allclose(order_totals(_P, _Q, 0.1), _EXPECTED))", "True", hidden=True, max_ms=50)],
    time_limit=10,
))

C.append(dict(
    id="top-customers", title="Top customers", category="data", difficulty="hard", kind="function",
    description="Write `top_customers(df, n)` for a pandas DataFrame of orders with columns `customer`, `amount` and `status`.",
    requirements=['Only count orders whose status is `"paid"`.', "Total the amount per customer.",
                  "Return up to n `(customer, total)` tuples: highest total first, ties by name A–Z, totals rounded to 2 decimals.",
                  "Don't change the DataFrame."],
    examples=[dict(input="top_customers(orders, 2)", output="[('cy', 50.0), ('ana', 35.5)]")],
    constraints=["Use `groupby`, not a loop over rows."],
    starter=D('''
        import pandas as pd

        def top_customers(df, n):
            pass
    '''),
    solution=D('''
        import pandas as pd

        def top_customers(df, n):
            paid = df[df["status"] == "paid"]
            totals = paid.groupby("customer")["amount"].sum().reset_index()
            totals = totals.sort_values(["amount", "customer"], ascending=[False, True]).head(n)
            return [(c, round(float(a), 2)) for c, a in zip(totals["customer"], totals["amount"])]
    '''),
    hints=["Filter first: `df[df[\"status\"] == \"paid\"]`.",
           "`groupby(\"customer\")[\"amount\"].sum()` gives one total per customer.",
           "`sort_values([\"amount\", \"customer\"], ascending=[False, True])` handles the tie rule."],
    setup=D('''
        import pandas as pd
        _orders = pd.DataFrame({
            "customer": ["ana", "ben", "ana", "cy", "ben", "dee", "cy"],
            "amount": [20.0, 35.5, 15.5, 50.0, 10.0, 5.0, 0.0],
            "status": ["paid", "paid", "paid", "paid", "refunded", "paid", "paid"],
        })
    '''),
    tests=[T("top two", "top_customers(_orders, 2)", "[('cy', 50.0), ('ana', 35.5)]"),
           T("everyone", "top_customers(_orders, 10)", "[('cy', 50.0), ('ana', 35.5), ('ben', 35.5), ('dee', 5.0)]", hidden=True),
           T("none paid", 'top_customers(_orders[_orders["status"] == "refunded"], 3)', "[]", hidden=True),
           T("n is 0", "top_customers(_orders, 0)", "[]", hidden=True),
           T("DataFrame unchanged", "(lambda d: (top_customers(d, 1), len(d), list(d.columns))[1:])(_orders.copy())", "(7, ['customer', 'amount', 'status'])", hidden=True)],
))

# ---------------------------------------------------------------- ml

C.append(dict(
    id="accuracy", title="Accuracy score", category="ml", difficulty="easy", kind="function",
    description="Accuracy is the share of predictions that are right. Write `accuracy(y_true, y_pred)`.",
    requirements=["Return a float from 0 to 1.", "Empty lists or different lengths raise `ValueError`."],
    examples=[dict(input='accuracy(["cat", "dog", "cat"], ["cat", "cat", "cat"])', output="0.6666666666666666")],
    constraints=["No scikit-learn: write it yourself."],
    starter=D('''
        def accuracy(y_true, y_pred):
            pass
    '''),
    solution=D('''
        def accuracy(y_true, y_pred):
            if not y_true or len(y_true) != len(y_pred):
                raise ValueError("need two non-empty lists of the same length")
            return sum(t == p for t, p in zip(y_true, y_pred)) / len(y_true)
    '''),
    hints=["`zip` pairs each true label with its prediction.", "`t == p` is True or False, and True counts as 1 in `sum`.",
           "Divide by the number of labels."],
    tests=[T("two of three", 'accuracy(["cat", "dog", "cat"], ["cat", "cat", "cat"])', "0.6666666666666666"),
           T("perfect", "accuracy([1, 0, 1], [1, 0, 1])", "1.0"),
           T("all wrong", "accuracy([1, 1], [0, 0])", "0.0", hidden=True),
           R("empty", "accuracy([], [])", "ValueError", hidden=True), R("lengths", "accuracy([1], [1, 0])", "ValueError", hidden=True)],
))

C.append(dict(
    id="knn", title="k-nearest neighbours", category="ml", difficulty="medium", kind="algorithm",
    description="Write `knn_predict(train_X, train_y, x, k)`: find the k training points closest to x and return their most common label.",
    requirements=["Use Euclidean distance. When distances tie, the earlier training point counts as closer.",
                  "If labels tie in the vote, return the tied label whose nearest point is closest.",
                  "`k` larger than the training set raises `ValueError`."],
    examples=[dict(input="knn_predict([[0, 0], [1, 0], [5, 5]], ['a', 'a', 'b'], [0.5, 0], 3)", output="'a'")],
    constraints=["No scikit-learn: build it from lists, `math.dist` and sorting."],
    starter=D('''
        import math

        def knn_predict(train_X, train_y, x, k):
            pass
    '''),
    solution=D('''
        import math

        def knn_predict(train_X, train_y, x, k):
            if not 1 <= k <= len(train_X):
                raise ValueError("k must be between 1 and the number of training points")
            order = sorted(range(len(train_X)), key=lambda i: math.dist(train_X[i], x))[:k]
            votes = {}
            for rank, i in enumerate(order):
                label = train_y[i]
                count, first = votes.get(label, (0, rank))
                votes[label] = (count + 1, first)
            return min(votes, key=lambda label: (-votes[label][0], votes[label][1]))
    '''),
    hints=["Sort the training indexes by `math.dist(train_X[i], x)`; Python's sort keeps ties in order.",
           "Take the first k and count the labels.",
           "For the tie rule, remember the rank of each label's first (nearest) point."],
    setup=D('''
        _X = [[0, 0], [1, 0], [0, 1], [5, 5], [6, 5], [5, 6]]
        _y = ["a", "a", "a", "b", "b", "b"]
    '''),
    tests=[T("near a", "knn_predict(_X, _y, [0.5, 0.5], 3)", repr("a")), T("near b", "knn_predict(_X, _y, [5.5, 5.5], 3)", repr("b")),
           T("k = 1", "knn_predict(_X, _y, [4, 4], 1)", repr("b"), hidden=True),
           T("vote tie", 'knn_predict([[0], [2], [10]], ["x", "y", "z"], [1.2], 2)', repr("y"), hidden=True),
           R("k too big", "knn_predict(_X, _y, [0, 0], 7)", "ValueError", hidden=True)],
))

C.append(dict(
    id="pick-k", title="Choose k with cross-validation", category="ml", difficulty="hard", kind="function",
    description="Use scikit-learn to pick the best number of neighbours. Write `best_k(X, y, ks)` that scores a "
                "`KNeighborsClassifier` for each k with 5-fold cross-validation and returns `(best_k, best_mean_accuracy)`.",
    requirements=["Use `cross_val_score(model, X, y, cv=5)` and its mean.", "On a tie, the smaller k wins.",
                  "Round the accuracy to 3 decimals and return it as a Python float."],
    examples=[dict(input="best_k(X, y, [1, 3, 5])", output="(k, accuracy)")],
    constraints=["Default `KNeighborsClassifier` settings apart from `n_neighbors`."],
    starter=D('''
        from sklearn.model_selection import cross_val_score
        from sklearn.neighbors import KNeighborsClassifier

        def best_k(X, y, ks):
            pass
    '''),
    solution=D('''
        from sklearn.model_selection import cross_val_score
        from sklearn.neighbors import KNeighborsClassifier

        def best_k(X, y, ks):
            best = None
            for k in sorted(ks):
                score = cross_val_score(KNeighborsClassifier(n_neighbors=k), X, y, cv=5).mean()
                if best is None or score > best[1]:
                    best = (k, score)
            return best[0], round(float(best[1]), 3)
    '''),
    hints=["Loop over the ks in increasing order and keep the best `(k, score)` so far.",
           "Only replace the best on a strictly higher score: that makes the smaller k win ties.",
           "`.mean()` returns a NumPy float; wrap it in `float()` before rounding."],
    setup=D('''
        from sklearn.datasets import load_iris
        _X, _y = load_iris(return_X_y=True)
    '''),
    hidden_setup=D('''
        from sklearn.datasets import make_classification
        from sklearn.model_selection import cross_val_score as _cvs
        from sklearn.neighbors import KNeighborsClassifier as _KNN
        def _ref(X, y, ks):
            best = None
            for k in sorted(ks):
                s = _cvs(_KNN(n_neighbors=k), X, y, cv=5).mean()
                if best is None or s > best[1]:
                    best = (k, s)
            return best[0], round(float(best[1]), 3)
        _X2, _y2 = make_classification(n_samples=300, n_features=6, random_state=0)
        _KS = [1, 3, 5, 7, 9, 11, 15]
        _R1 = _ref(_X, _y, _KS)
        _R2 = _ref(_X2, _y2, [15, 1, 7, 3])
    '''),
    tests=[T("one choice", "best_k(_X, _y, [1])[0]", "1"), T("returns a float", "type(best_k(_X, _y, [1, 3])[1]).__name__", repr("float")),
           T("iris", "best_k(_X, _y, _KS) == _R1", "True", hidden=True),
           T("unsorted ks", "best_k(_X2, _y2, [15, 1, 7, 3]) == _R2", "True", hidden=True)],
    time_limit=10,
))

# ---------------------------------------------------------------- ai

C.append(dict(
    id="relu", title="ReLU activation", category="ai", difficulty="easy", kind="function",
    description="ReLU is the most common activation in deep learning: negative numbers become 0, others stay. Write `relu(xs)` for a list.",
    requirements=["Return a new list; don't change the input."],
    examples=[dict(input="relu([-2, 0, 3.5])", output="[0, 0, 3.5]")],
    constraints=["Plain Python."],
    starter=D('''
        def relu(xs):
            pass
    '''),
    solution=D('''
        def relu(xs):
            return [x if x > 0 else 0 for x in xs]
    '''),
    hints=["A list comprehension builds the new list.", "`max(0, x)` or `x if x > 0 else 0`.", "Return the new list."],
    tests=[T("example", "relu([-2, 0, 3.5])", "[0, 0, 3.5]"), T("empty", "relu([])", "[]", hidden=True),
           T("input unchanged", "(lambda a: (relu(a), a)[1])([-1, 1])", "[-1, 1]", hidden=True)],
))

C.append(dict(
    id="neuron-step", title="Train one neuron", category="ai", difficulty="medium", kind="complete",
    description="A single neuron with a sigmoid: `predict` gives a probability, and `train_step` nudges the weights "
                "towards the target with one step of gradient descent. Fill in the gaps.",
    requirements=["`predict`: sigmoid of (weights · inputs + bias).",
                  "`train_step`: error = prediction − target; each weight moves by −lr · error · input; the bias by −lr · error.",
                  "Return `(new_weights, new_bias)`, without changing the inputs."],
    examples=[dict(input="predict([0, 0], 0, [1, 1])", output="0.5"),
              dict(input="train_step([0, 0], 0, [1, 2], 1, 0.1)", output="([0.05, 0.1], 0.05)")],
    constraints=["Only change the gaps."],
    starter=D('''
        import math

        def sigmoid(z):
            return 1 / (1 + math.exp(-z))

        def predict(weights, bias, inputs):
            z = ____
            return sigmoid(z)

        def train_step(weights, bias, inputs, target, lr):
            p = predict(weights, bias, inputs)
            error = ____
            new_weights = [w - lr * error * x for w, x in ____]
            new_bias = ____
            return new_weights, new_bias
    '''),
    solution=D('''
        import math

        def sigmoid(z):
            return 1 / (1 + math.exp(-z))

        def predict(weights, bias, inputs):
            z = sum(w * x for w, x in zip(weights, inputs)) + bias
            return sigmoid(z)

        def train_step(weights, bias, inputs, target, lr):
            p = predict(weights, bias, inputs)
            error = p - target
            new_weights = [w - lr * error * x for w, x in zip(weights, inputs)]
            new_bias = bias - lr * error
            return new_weights, new_bias
    '''),
    hints=["z is a dot product plus the bias.", "The error is prediction minus target, so it's negative when the prediction is too low.",
           "The list comprehension needs pairs of weights and inputs: `zip`."],
    setup=D('''
        def _learns():
            w, b = [0.0, 0.0], 0.0
            for _ in range(200):
                w, b = train_step(w, b, [1, 2], 1, 0.5)
            return predict(w, b, [1, 2]) > 0.9
    '''),
    tests=[T("untrained", "predict([0, 0], 0, [1, 1])", "0.5"), T("weighted", "predict([1, -1], 0.5, [2, 1])", "0.8175744761936437"),
           T("one step", "train_step([0, 0], 0, [1, 2], 1, 0.1)", "([0.05, 0.1], 0.05)", hidden=True),
           T("it learns", "_learns()", "True", hidden=True)],
))

C.append(dict(
    id="attention", title="Scaled dot-product attention", category="ai", difficulty="hard", kind="function",
    description="Attention is the core of transformers like the models behind chatbots. Write `attention(Q, K, V, mask=None)` with NumPy: "
                "softmax(Q·Kᵀ / √d) · V.",
    requirements=["Q is (n, d), K is (m, d), V is (m, dv); the result is (n, dv).",
                  "The softmax must be numerically stable: huge scores must not give `nan`.",
                  "`mask` (n, m) of booleans: False positions get no attention.",
                  "Mismatched shapes raise `ValueError`."],
    examples=[dict(input="attention(np.zeros((1, 2)), np.ones((3, 2)), np.array([[1.], [2.], [3.]]))", output="array([[2.]])",
                   explain="Equal scores: the average of V.")],
    constraints=["NumPy only; no loops over rows needed."],
    starter=D('''
        import numpy as np

        def attention(Q, K, V, mask=None):
            pass
    '''),
    solution=D('''
        import numpy as np

        def attention(Q, K, V, mask=None):
            Q, K, V = (np.asarray(a, dtype=float) for a in (Q, K, V))
            if Q.ndim != 2 or K.ndim != 2 or V.ndim != 2 or Q.shape[1] != K.shape[1] or K.shape[0] != V.shape[0]:
                raise ValueError("shapes don't match")
            scores = Q @ K.T / np.sqrt(Q.shape[1])
            if mask is not None:
                scores = np.where(mask, scores, -np.inf)
            scores = scores - scores.max(axis=1, keepdims=True)
            weights = np.exp(scores)
            weights = weights / weights.sum(axis=1, keepdims=True)
            return weights @ V
    '''),
    hints=["`Q @ K.T` gives every query–key score at once.", "Subtract each row's maximum before `np.exp`: the softmax doesn't change, but overflow goes away.",
           "For the mask, set blocked scores to `-np.inf` with `np.where`; `exp(-inf)` is 0."],
    setup=D('''
        import numpy as np
    '''),
    hidden_setup=D('''
        def _ref(Q, K, V, mask=None):
            s = Q @ K.T / np.sqrt(Q.shape[1])
            if mask is not None:
                s = np.where(mask, s, -np.inf)
            s = s - s.max(axis=1, keepdims=True)
            w = np.exp(s); w = w / w.sum(axis=1, keepdims=True)
            return w @ V
        _r = np.random.default_rng(1)
        _Q, _K, _V = _r.normal(size=(4, 8)), _r.normal(size=(6, 8)), _r.normal(size=(6, 3))
        _M = _r.random((4, 6)) > 0.3
        _M[:, 0] = True
    '''),
    tests=[T("shape", "attention(np.ones((3, 4)), np.ones((5, 4)), np.ones((5, 2))).shape", "(3, 2)"),
           T("equal scores average V", "attention(np.zeros((1, 2)), np.ones((3, 2)), np.array([[1.], [2.], [3.]]))", "[[2.0]]"),
           T("random matrices", "bool(np.allclose(attention(_Q, _K, _V), _ref(_Q, _K, _V)))", "True", hidden=True),
           T("huge scores stay finite", "bool(np.isfinite(attention(_Q * 1000, _K * 1000, _V)).all())", "True", hidden=True),
           T("mask", "bool(np.allclose(attention(_Q, _K, _V, _M), _ref(_Q, _K, _V, _M)))", "True", hidden=True),
           R("bad shapes", "attention(np.ones((2, 3)), np.ones((2, 4)), np.ones((2, 1)))", "ValueError", hidden=True)],
))

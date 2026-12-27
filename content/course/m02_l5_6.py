"""Module 02, lessons 5-6: Constants and Multiple assignment."""
from lib import *

CON = ["Use variables, constants, `print()`, numbers, maths, `round()` and `import`.",
       "Spelling, spaces and capital letters in the output must match exactly."]
MULTI = ["Use variables, multiple assignment, `print()`, numbers, maths, `round()` and `divmod()`.",
         "Spelling, spaces and capital letters in the output must match exactly."]
UPPER = "[n for n in _assigned() if n.isupper()]"
TUPLE_ASSIGN = "sum(type(n).__name__ == 'Assign' and type(n.targets[0]).__name__ == 'Tuple' for n in __import__('ast').walk(_tree()))"
CHAINED = "sum(type(n).__name__ == 'Assign' and len(n.targets) > 1 for n in __import__('ast').walk(_tree()))"

L5 = lesson(
    title="Constants",
    minutes=40,
    objectives=[
        "Explain what a constant is and why Python marks them by convention only.",
        "Name constants in `UPPER_CASE` and define them at the top of a program.",
        "Replace \"magic numbers\" with named constants.",
        "Use the constants that come with Python, such as `math.pi`.",
        "Know that `typing.Final` marks a constant for tools, without stopping changes.",
    ],
    intro=P("""
        Some values in a program should never change while it runs: the number of minutes in an hour, a tax rate, the maximum number of players in a game. These are **constants**.

        Many languages have a special keyword that locks a value. Python doesn't. Instead, Python programmers agree on a simple signal: a name written in **ALL CAPITALS** means "this is a constant, please don't change it".

        It sounds weak, but it works remarkably well, and it's one of the easiest ways to make your code clearer.
    """),
    definition=P("""
        A **constant** is a variable whose value is meant to stay the same for the whole program.

        - Python has **no built-in way to lock a variable**. A constant is an ordinary variable with an `UPPER_CASE` name, such as `MAX_SPEED = 120`.
        - The capital letters are a **convention**: a promise between programmers. Python itself will still let you change the value.
        - A **magic number** is a number typed into code with no explanation, such as `0.2` in `price * 0.2`. Constants replace magic numbers with names.
        - Python modules provide useful constants, such as `math.pi` and `math.e`.
    """),
    why=P("""
        - **Clear meaning.** `price * VAT_RATE` explains itself; `price * 0.2` makes the reader guess.
        - **One place to change.** If the tax rate changes, you edit one line instead of hunting through the whole program.
        - **Fewer typos.** Typing `3.14159` five times invites mistakes; `math.pi` is exact every time.
        - **Signals intent.** Anyone who sees `MAX_PLAYERS` knows not to change it in the middle of the program.
    """),
    how=P("""
        To Python, `MAX_SPEED = 120` is exactly the same as `max_speed = 120`: it creates a variable. Writing `MAX_SPEED = 200` later is allowed and gives no error.

        The protection comes from people and tools:

        - Programmers see the capital letters and leave the value alone.
        - Editors and checkers such as mypy can warn you if you change a name marked with `Final` from the `typing` module: `MAX_SPEED: Final = 120`. Python itself still runs the change without complaint.

        By convention, constants are defined **near the top** of a file, after imports, so they are easy to find and change.
    """),
    syntax=dict(
        code=D('''
            import math
            from typing import Final

            MAX_PLAYERS = 4              # UPPER_CASE: a constant by convention
            VAT_RATE = 0.2
            SPEED_LIMIT: Final = 120     # marked Final for checking tools

            price = 50
            print(price * (1 + VAT_RATE))
            print(math.pi)               # a constant from the math module
        '''),
        notes=[
            "Constants: `UPPER_CASE` names with underscores between words.",
            "Define them at the top of the file, after the imports.",
            "Assign each constant exactly once.",
            "`Final` is a hint for tools; Python doesn't enforce it.",
        ],
    ),
    explanation=[
        dict(heading="A convention, not a lock", body=P("""
            Python trusts programmers. Instead of a `const` keyword, it relies on a style rule from PEP 8: constants are written in capital letters with underscores, like `MAX_OVERFLOW` or `TOTAL`.

            If you assign to a constant again, Python just does it. That's why the convention matters: the capital letters are a message to other people saying "this value is fixed".
        """)),
        dict(heading="Magic numbers", body=P("""
            Look at `print(70 * 9.81)`. What is 9.81? A physicist would guess gravity; most people wouldn't. Compare:

            ```
            GRAVITY = 9.81   # m/s² on Earth
            print(70 * GRAVITY)
            ```

            The number now has a name and an explanation. Not every number needs a constant: `0` and `1`, or the `2` in "double it", are usually clear. Name a number when a reader would have to ask "why this value?"
        """)),
        dict(heading="Where to put constants", body=P("""
            Put constants at the top of the program, after the imports and before the rest of the code. This way, someone who wants to change the tax rate or the number of levels finds it immediately, without reading the whole program.
        """)),
        dict(heading="Constants that come with Python", body=P("""
            The `math` module has precise mathematical constants:

            - `math.pi`: 3.141592653589793 (half a circle in radians)
            - `math.e`: 2.718281828459045
            - `math.tau`: 6.283185307179586 (2 × π)
            - `math.inf`: infinity, larger than any number

            They follow a different style (lower case) because they are older than PEP 8, but they are constants all the same.
        """)),
        dict(heading="typing.Final", body=P("""
            `from typing import Final` lets you write `MAX_LIVES: Final = 3`. The `: Final` part is a **type hint**. Python ignores it when running, but checking tools such as mypy and some editors report an error if you assign to `MAX_LIVES` again. It's useful in bigger projects; the capital letters remain the main signal.
        """)),
    ],
    examples=[
        example("A named constant", '''
            HOURS_PER_DAY = 24
            days = 3
            print(days * HOURS_PER_DAY)
        ''', "72", [
            "A constant: capital letters say it never changes.",
            "An ordinary variable that might change.",
            "The calculation reads clearly: days times hours per day.",
        ]),
        example("Replacing a magic number", '''
            VAT_RATE = 0.2
            price = 50
            print("VAT:", price * VAT_RATE)
            print("Total:", price * (1 + VAT_RATE))
        ''', "VAT: 10.0\nTotal: 60.0", [
            "The tax rate gets a name. Change it here and every calculation follows.",
            "The price of the item.",
            "The tax on its own.",
            "The price plus the tax. `1 + VAT_RATE` is 1.2.",
        ]),
        example("math.pi", '''
            import math
            radius = 2
            area = math.pi * radius ** 2
            print(round(area, 2))
        ''', "12.57", [
            "Loads the `math` module and its constants.",
            "The circle's radius.",
            "Area = π × r². `**` raises to a power.",
            "Rounds to 2 decimals: 12.57.",
        ]),
        example("Python doesn't lock constants", '''
            MAX_SPEED = 120
            MAX_SPEED = 200
            print(MAX_SPEED)
        ''', "200", [
            "A constant by convention.",
            "Python allows this without any error. Don't do it!",
            "The value really changed. The capital letters are a promise, not a lock.",
        ], note="This example shows what not to do: the second line breaks the convention."),
        example("Marking a constant with Final", '''
            from typing import Final
            MAX_LIVES: Final = 3
            print("Lives:", MAX_LIVES)
        ''', "Lives: 3", [
            "Imports `Final` from the `typing` module.",
            "`: Final` tells checking tools that this value must not be reassigned.",
            "Used like any other variable.",
        ]),
    ],
    applications=[
        dict(title="Games", body="Settings such as `SCREEN_WIDTH`, `MAX_LIVES` and `GRAVITY` are constants at the top of game code, easy to tune."),
        dict(title="Finance", body="Tax rates, fees and currency codes are constants, so a rate change means editing one line."),
        dict(title="Science and engineering", body="Physical constants such as the speed of light come from libraries like `scipy.constants` instead of being typed by hand."),
        dict(title="Web applications", body="Configuration values such as `MAX_UPLOAD_SIZE` or `TIMEOUT_SECONDS` are kept as named constants."),
    ],
    comparison=dict(
        title="Variables and constants",
        intro="In Python they are the same thing technically; the difference is how you treat them.",
        columns=["", "Variable", "Constant"],
        rows=[
            ["Name style", "`snake_case`: `total_price`", "`UPPER_CASE`: `VAT_RATE`"],
            ["Changes while running?", "Often", "Never (by agreement)"],
            ["Where it's defined", "Where it's first needed", "At the top of the file"],
            ["Does Python stop changes?", "No", "No (tools can warn with `Final`)"],
            ["Example", "`score = 0`", "`MAX_SCORE = 100`"],
        ],
    ),
    mistakes=[
        mistake("Changing a constant", '''
            DISCOUNT = 0.1
            DISCOUNT = 0.5
            print(100 * DISCOUNT)
        ''', '''
            DISCOUNT = 0.1
            sale_discount = 0.5
            print(100 * sale_discount)
        ''', "Python allows it, but it breaks the promise of the capital letters. If the value changes, it's a variable: give it a lower-case name."),
        mistake("Magic numbers", '''
            print(45 * 60)
        ''', '''
            SECONDS_PER_MINUTE = 60
            print(45 * SECONDS_PER_MINUTE)
        ''', "Readers have to guess what 60 means. A named constant tells them."),
        mistake("Typing pi by hand", '''
            print(3.14 * 10 ** 2)
        ''', '''
            import math
            print(math.pi * 10 ** 2)
        ''', "3.14 is only roughly π, so the answer is slightly wrong. `math.pi` is accurate to 15 digits."),
        mistake("Lower-case constants", '''
            max_players = 4
        ''', '''
            MAX_PLAYERS = 4
        ''', "It works, but nobody can tell it's meant to stay fixed. Capitals signal a constant."),
    ],
    best=[
        "Write constants in `UPPER_CASE` with underscores.",
        "Define them at the top of the file, after imports.",
        "Assign each constant once and never change it.",
        "Replace unexplained numbers with named constants; use `math.pi` instead of 3.14.",
        "Add units to the name or a comment: `SPEED_LIMIT_KMH`, `GRAVITY = 9.81  # m/s²`.",
    ],
    summary=[
        "A constant is a variable meant to keep the same value.",
        "Python has no constant keyword: `UPPER_CASE` names are a convention.",
        "Constants replace magic numbers and make changes easy.",
        "Modules provide constants such as `math.pi`, `math.e` and `math.tau`.",
        "`typing.Final` lets tools warn about reassignment; Python doesn't stop it.",
    ],
    quiz=[
        choice("How do Python programmers show that a variable is a constant?", ["They write its name in UPPER_CASE", "They use the const keyword", "They put it in quotes", "They start the name with a digit"], 0,
               "Capital letters are the convention for constants.",
               whys={1: "Python has no const keyword.", 2: "Quotes make text, not constants.", 3: "Names can't start with a digit."}, topic="What constants are"),
        output('''
            LIMIT = 10
            LIMIT = 20
            print(LIMIT)
        ''', ["20", "10", "An error"], 0, "Python doesn't lock constants, so the second assignment replaces the value.",
            whys={1: "The second assignment replaced 10.", 2: "Changing a constant is bad style but isn't an error."}, topic="A convention, not a lock"),
        output('''
            import math
            print(round(math.pi, 2))
        ''', ["3.14", "3.1416", "3"], 0, "`round(…, 2)` keeps 2 decimals of π.",
            whys={1: "That's 4 decimals; round was given 2.", 2: "round(…, 2) keeps 2 decimals."}, topic="math constants"),
        choice("What is a **magic number**?", ["A number in code with no explanation of what it means", "A number Python can't calculate", "A constant from the math module", "A very large number"], 0,
               "Magic numbers make readers guess; constants give them names.",
               whys={1: "It's about meaning, not calculation.", 2: "math.pi is named, so it's not magic.", 3: "Size doesn't matter; an unexplained 7 is magic too."}, topic="Magic numbers"),
        choice("Where should constants usually be defined?", ["At the top of the file, after imports", "At the very end of the file", "Inside print()", "Anywhere, right before each use"], 0,
               "At the top, they're easy to find and change.",
               whys={1: "Python runs top to bottom, so they'd be defined too late.", 2: "print() shows values; it doesn't define them.", 3: "Scattered constants are hard to find."}, topic="Where to put constants"),
        error('''
            TAX_RATE = 0.2
            price = 100
            print(price * TAX_RAT)
        ''', 2, "Line 3 misspells the constant as `TAX_RAT`: `NameError`.", raises="NameError", topic="Using constants"),
        blanks("Complete the code so it prints `6.28`.", '''
            import math
            print(round(math.___, 2))
        ''', ["tau", "pi", "e", "inf"], ["tau"], "`math.tau` is 2 × π, about 6.283.", expect="6.28", topic="math constants"),
        match([["MAX_SPEED", "A constant"], ["max_speed", "A variable"], ["math.pi", "A constant from a module"], ["Final", "A hint that tools check"]],
              prompt="Match each name to what it is.", topic="What constants are"),
        arrange("Arrange the lines so the program prints `60.0`.", ["VAT_RATE = 0.2", "price = 50", "print(price * (1 + VAT_RATE))"],
                "Define the constant first, then the variable, then use both.", expect="60.0", topic="Magic numbers"),
        write("Create a constant `DAYS_PER_WEEK` set to 7 and print the number of days in 4 weeks (calculated with the constant).", "28", '''
            DAYS_PER_WEEK = 7
            print(4 * DAYS_PER_WEEK)
        ''', "DAYS_PER_WEEK = 7 then print(4 * DAYS_PER_WEEK)", topic="Using constants"),
    ],
    tasks=[
        task("easy", "Hours in a week", "Create the constants `HOURS_PER_DAY = 24` and `DAYS_PER_WEEK = 7`, then print the number of hours in a week, calculated from them:\n\n```\n168\n```",
             requirements=["Two constants.", "Python calculates 168."], constraints=CON, starter="",
             solution='HOURS_PER_DAY = 24\nDAYS_PER_WEEK = 7\nprint(HOURS_PER_DAY * DAYS_PER_WEEK)', out="168",
             tests=[T("two constants", "{'HOURS_PER_DAY', 'DAYS_PER_WEEK'} <= set(_assigned())", True), T("Python calculates", "_typed(168)", False, hidden=True)],
             hints=["Constant names are in capitals.", "print(HOURS_PER_DAY * DAYS_PER_WEEK)"]),
        task("easy", "Pi to four places", "Use `math.pi` to print π rounded to 4 decimals:\n\n```\n3.1416\n```",
             requirements=["Use `math.pi`; don't type the digits."], constraints=CON, starter="",
             solution='import math\nprint(round(math.pi, 4))', out="3.1416",
             tests=[T("imports math", "_imports('math')", True, hidden=True), T("doesn't type pi", "_typed(3.1416, 3.14159, 3.14)", False, hidden=True)],
             hints=["import math", "round(math.pi, 4)"]),
        task("easy", "Game settings", "A game allows 4 players and 3 lives each. Define the constants `MAX_PLAYERS` and `START_LIVES`, then print:\n\n```\nMax players: 4\nLives: 3\n```",
             requirements=["Two constants, used in `print()`."], constraints=CON, starter="",
             solution='MAX_PLAYERS = 4\nSTART_LIVES = 3\nprint("Max players:", MAX_PLAYERS)\nprint("Lives:", START_LIVES)', out="Max players: 4\nLives: 3",
             tests=[T("two constants", "{'MAX_PLAYERS', 'START_LIVES'} <= set(_assigned())", True)], hints=["MAX_PLAYERS = 4", "print(\"Max players:\", MAX_PLAYERS)"]),
        task("easy", "Kilometres to miles", "One kilometre is 0.621371 miles. Store that in the constant `KM_TO_MILES` and convert 10 km, rounded to 2 decimals:\n\n```\n10 km = 6.21 miles\n```",
             requirements=["A constant `KM_TO_MILES`.", "Python calculates the miles."], constraints=CON, starter="",
             solution='KM_TO_MILES = 0.621371\nkm = 10\nprint(km, "km =", round(km * KM_TO_MILES, 2), "miles")', out="10 km = 6.21 miles",
             tests=[T("creates KM_TO_MILES", "'KM_TO_MILES' in _assigned()", True), T("Python calculates", "_typed(6.21)", False, hidden=True)],
             hints=["round(km * KM_TO_MILES, 2)", "print(km, \"km =\", ..., \"miles\")"]),
        task("easy", "Area of a circle", "Use `math.pi` to calculate the area of a circle with radius 5, rounded to 2 decimals:\n\n```\nArea: 78.54\n```",
             requirements=["Use `math.pi`.", "Area = π × r²."], constraints=CON, starter="import math\n",
             solution='import math\nradius = 5\nprint("Area:", round(math.pi * radius ** 2, 2))', out="Area: 78.54",
             tests=[T("Python calculates", "_typed(78.54)", False, hidden=True), T("doesn't type pi", "_typed(3.14, 3.14159)", False, hidden=True)],
             hints=["radius ** 2 squares the radius.", "round(math.pi * radius ** 2, 2)"]),
        task("intermediate", "Prices with VAT", "With `VAT_RATE = 0.2`, print the price with VAT for items costing 50 and 120:\n\n```\n50 -> 60.0\n120 -> 144.0\n```",
             requirements=["One constant `VAT_RATE`, assigned once.", "The number 0.2 appears only once in your code."], constraints=CON, starter="",
             solution='VAT_RATE = 0.2\nprint(50, "->", 50 * (1 + VAT_RATE))\nprint(120, "->", 120 * (1 + VAT_RATE))', out="50 -> 60.0\n120 -> 144.0",
             tests=[T("VAT_RATE assigned once", "_assigned().count('VAT_RATE')", 1), T("0.2 typed once", "_SOURCE.count('0.2')", 1, hidden=True), T("Python calculates", "_typed(60.0, 144.0, 60, 144)", False, hidden=True)],
             hints=["price * (1 + VAT_RATE)", "Use the constant in both lines."]),
        task("intermediate", "Famous constants", "Print `math.e` and `math.tau`, each rounded to 3 decimals:\n\n```\ne = 2.718\ntau = 6.283\n```",
             requirements=["Use `math.e` and `math.tau`."], constraints=CON, starter="import math\n",
             solution='import math\nprint("e =", round(math.e, 3))\nprint("tau =", round(math.tau, 3))', out="e = 2.718\ntau = 6.283",
             tests=[T("Python calculates", "_typed(2.718, 6.283)", False, hidden=True)], hints=["round(math.e, 3)", "math.tau is 2 × π."]),
        task("intermediate", "No more magic numbers", "This program works but is full of magic numbers. Rewrite it with the constants `SECONDS_PER_MINUTE` and `MINUTES_PER_HOUR`, keeping the output:\n\n```\nA 45-minute lesson: 2700 seconds\nA 2-hour film: 120 minutes\n```",
             requirements=["Two constants.", "60 appears only in the constants."], constraints=CON,
             starter='print("A 45-minute lesson:", 45 * 60, "seconds")\nprint("A 2-hour film:", 2 * 60, "minutes")\n',
             solution='SECONDS_PER_MINUTE = 60\nMINUTES_PER_HOUR = 60\nprint("A 45-minute lesson:", 45 * SECONDS_PER_MINUTE, "seconds")\nprint("A 2-hour film:", 2 * MINUTES_PER_HOUR, "minutes")',
             out="A 45-minute lesson: 2700 seconds\nA 2-hour film: 120 minutes",
             tests=[T("two constants", "{'SECONDS_PER_MINUTE', 'MINUTES_PER_HOUR'} <= set(_assigned())", True), T("60 only in constants", "_SOURCE.count('60')", 2, hidden=True)],
             hints=["Define both constants at the top.", "45 * SECONDS_PER_MINUTE"]),
        task("intermediate", "Temperature constants", "Convert 30 °C to Fahrenheit with the formula `F = C × 9 / 5 + 32`, using the constants `FAHRENHEIT_OFFSET = 32` and `SCALE = 9 / 5`:\n\n```\n30 C = 86.0 F\n```",
             requirements=["Two constants.", "Python calculates the result."], constraints=CON, starter="",
             solution='FAHRENHEIT_OFFSET = 32\nSCALE = 9 / 5\ncelsius = 30\nprint(celsius, "C =", celsius * SCALE + FAHRENHEIT_OFFSET, "F")', out="30 C = 86.0 F",
             tests=[T("two constants", "{'FAHRENHEIT_OFFSET', 'SCALE'} <= set(_assigned())", True), T("Python calculates", "_typed(86.0, 86)", False, hidden=True)],
             hints=["celsius * SCALE + FAHRENHEIT_OFFSET", "The constants go at the top."]),
        task("intermediate", "Change it in one place", "The tip rate 0.15 is typed three times. Replace it with one constant, `TIP_RATE`, so changing the rate means changing one line. Keep the output:\n\n```\nTip on 20: 3.0\nTip on 40: 6.0\nTip on 60: 9.0\n```",
             requirements=["`TIP_RATE` assigned once.", "0.15 appears only once."], constraints=CON,
             starter='print("Tip on 20:", round(20 * 0.15, 2))\nprint("Tip on 40:", round(40 * 0.15, 2))\nprint("Tip on 60:", round(60 * 0.15, 2))\n',
             solution='TIP_RATE = 0.15\nprint("Tip on 20:", round(20 * TIP_RATE, 2))\nprint("Tip on 40:", round(40 * TIP_RATE, 2))\nprint("Tip on 60:", round(60 * TIP_RATE, 2))',
             out="Tip on 20: 3.0\nTip on 40: 6.0\nTip on 60: 9.0",
             tests=[T("TIP_RATE assigned once", "_assigned().count('TIP_RATE')", 1), T("0.15 typed once", "_SOURCE.count('0.15')", 1, hidden=True)],
             hints=["TIP_RATE = 0.15 at the top.", "Replace each 0.15 with TIP_RATE."]),
        task("advanced", "Final lives", "Mark a constant with `Final`: import it from `typing`, write `MAX_LIVES: Final = 3`, then print:\n\n```\nLives: 3\nAfter a bonus round you still have at most 3 lives\n```",
             requirements=["Import `Final` from `typing`.", "Use `MAX_LIVES` in both lines."], constraints=CON, starter="",
             solution='from typing import Final\nMAX_LIVES: Final = 3\nprint("Lives:", MAX_LIVES)\nprint("After a bonus round you still have at most", MAX_LIVES, "lives")',
             out="Lives: 3\nAfter a bonus round you still have at most 3 lives",
             tests=[T("imports typing", "_imports('typing')", True), T("MAX_LIVES is annotated", "_has('AnnAssign')", True, hidden=True), T("uses the constant twice", "_SOURCE.count('MAX_LIVES')", 3, hidden=True)],
             hints=["from typing import Final", "MAX_LIVES: Final = 3"]),
        task("advanced", "Seconds in a year", "Using four constants (`SECONDS_PER_MINUTE`, `MINUTES_PER_HOUR`, `HOURS_PER_DAY`, `DAYS_PER_YEAR = 365`), print the seconds in a normal year and in a leap year (one extra day):\n\n```\nNormal year: 31536000 seconds\nLeap year: 31622400 seconds\n```",
             requirements=["Four constants.", "Python calculates both numbers."], constraints=CON, starter="",
             solution='SECONDS_PER_MINUTE = 60\nMINUTES_PER_HOUR = 60\nHOURS_PER_DAY = 24\nDAYS_PER_YEAR = 365\nseconds_per_day = SECONDS_PER_MINUTE * MINUTES_PER_HOUR * HOURS_PER_DAY\nprint("Normal year:", seconds_per_day * DAYS_PER_YEAR, "seconds")\nprint("Leap year:", seconds_per_day * (DAYS_PER_YEAR + 1), "seconds")',
             out="Normal year: 31536000 seconds\nLeap year: 31622400 seconds",
             tests=[T("four or more constants", "len(set(" + UPPER + ")) >= 4", True), T("Python calculates", "_typed(31536000, 31622400, 86400)", False, hidden=True)],
             hints=["Work out the seconds in a day first.", "A leap year has DAYS_PER_YEAR + 1 days."]),
        task("advanced", "Circle report", "For a circle of radius 3, print the diameter, the circumference (2 × π × r) and the area (π × r²), rounded to 2 decimals, using `math.pi`:\n\n```\nDiameter: 6\nCircumference: 18.85\nArea: 28.27\n```",
             requirements=["A `radius` variable used in every calculation.", "Use `math.pi`."], constraints=CON, starter="import math\n",
             solution='import math\nradius = 3\nprint("Diameter:", 2 * radius)\nprint("Circumference:", round(2 * math.pi * radius, 2))\nprint("Area:", round(math.pi * radius ** 2, 2))',
             out="Diameter: 6\nCircumference: 18.85\nArea: 28.27", sample_lines=2,
             tests=[T("Python calculates", "_typed(18.85, 28.27, 6)", False, hidden=True), T("doesn't type pi", "_typed(3.14, 3.14159)", False, hidden=True)],
             hints=["2 * math.pi * radius", "math.pi * radius ** 2"]),
        task("debugging", "Fix: misspelt constant", "This program stops with a `NameError`. Fix it so it prints `Speed limit: 120`.",
             requirements=["Keep the constant `SPEED_LIMIT`."], constraints=CON, starter='SPEED_LIMIT = 120\nprint("Speed limit:", SPEED_LIMT)\n',
             solution='SPEED_LIMIT = 120\nprint("Speed limit:", SPEED_LIMIT)', out="Speed limit: 120", hints=["Compare the two names.", "A letter is missing."]),
        task("debugging", "Fix: the changed constant", "Someone changed the constant `GRAVITY` halfway through, so the weight is wrong. Remove the bad line so it prints:\n\n```\nWeight on Earth: 686.7 N\n```",
             requirements=["`GRAVITY` assigned only once, to 9.81."], constraints=CON,
             starter='GRAVITY = 9.81  # m/s² on Earth\nmass = 70\nGRAVITY = 10\nprint("Weight on Earth:", round(mass * GRAVITY, 1), "N")\n',
             solution='GRAVITY = 9.81  # m/s² on Earth\nmass = 70\nprint("Weight on Earth:", round(mass * GRAVITY, 1), "N")', out="Weight on Earth: 686.7 N",
             tests=[T("GRAVITY assigned once", "_assigned().count('GRAVITY')", 1, hidden=True)], hints=["Constants are assigned once.", "Delete GRAVITY = 10."]),
        task("real-world", "Pizza delivery bill", "A pizza shop's program uses constants for its prices: a pizza costs 9.5 and delivery 2.5. Students get 10% off the pizzas (not the delivery). For 3 pizzas, print:\n\n```\nPizzas: 28.5\nStudent discount: 2.85\nDelivery: 2.5\nTotal: 28.15\n```\n\nRound money to 2 decimals.",
             requirements=["Constants `PIZZA_PRICE`, `DELIVERY_FEE` and `STUDENT_DISCOUNT`.", "Python calculates every amount."], constraints=CON, starter="",
             solution='PIZZA_PRICE = 9.5\nDELIVERY_FEE = 2.5\nSTUDENT_DISCOUNT = 0.10\npizzas = 3\npizza_cost = pizzas * PIZZA_PRICE\ndiscount = round(pizza_cost * STUDENT_DISCOUNT, 2)\ntotal = round(pizza_cost - discount + DELIVERY_FEE, 2)\nprint("Pizzas:", pizza_cost)\nprint("Student discount:", discount)\nprint("Delivery:", DELIVERY_FEE)\nprint("Total:", total)',
             out="Pizzas: 28.5\nStudent discount: 2.85\nDelivery: 2.5\nTotal: 28.15", sample_lines=2,
             tests=[T("three constants", "{'PIZZA_PRICE', 'DELIVERY_FEE', 'STUDENT_DISCOUNT'} <= set(_assigned())", True, hidden=True),
                    T("Python calculates", "_typed(28.5, 2.85, 28.15)", False, hidden=True)],
             hints=["pizza_cost = pizzas * PIZZA_PRICE", "discount = round(pizza_cost * STUDENT_DISCOUNT, 2)", "Total = pizzas - discount + delivery."]),
    ],
    challenge=challenge("Easy", "Unit converter",
        "Write a converter with three constants at the top: `CM_PER_INCH = 2.54`, `KG_PER_POUND = 0.453592` and `LITRES_PER_GALLON = 3.78541`. Convert 12 inches, 150 pounds and 5 gallons, rounding to 2 decimals:\n\n```\n12 in = 30.48 cm\n150 lb = 68.04 kg\n5 gal = 18.93 L\n```",
        requirements=["Three constants, each assigned once.", "Python calculates each result."], constraints=CON, starter="",
        solution='CM_PER_INCH = 2.54\nKG_PER_POUND = 0.453592\nLITRES_PER_GALLON = 3.78541\nprint(12, "in =", round(12 * CM_PER_INCH, 2), "cm")\nprint(150, "lb =", round(150 * KG_PER_POUND, 2), "kg")\nprint(5, "gal =", round(5 * LITRES_PER_GALLON, 2), "L")',
        out="12 in = 30.48 cm\n150 lb = 68.04 kg\n5 gal = 18.93 L", sample_lines=2,
        tests=[T("three constants", "len(set(" + UPPER + ")) >= 3", True), T("Python calculates", "_typed(30.48, 68.04, 18.93)", False, hidden=True)],
        hints=["round(12 * CM_PER_INCH, 2)", "Define all three constants before the prints."]),
)

L6 = lesson(
    title="Multiple assignment",
    minutes=40,
    objectives=[
        "Assign several variables in one line with `a, b = 1, 2`.",
        "Give several variables the same value with `a = b = 0`.",
        "Swap two variables with `a, b = b, a`.",
        "Unpack values from functions such as `divmod()` and from text.",
        "Recognise and fix unpacking `ValueError`s; use `*` to collect extra values.",
    ],
    intro=P("""
        Programs often create several related variables at once: a name and an age, the x and y of a point, hours, minutes and seconds.

        Python lets you do this in a single, tidy line. It can also give several names the same starting value, and swap two values without any helper variable, something that takes three lines in many other languages.

        These tricks are called **multiple assignment**, and you'll see them in Python code everywhere.
    """),
    definition=P("""
        **Multiple assignment** means assigning to more than one name in a single statement. There are two forms:

        - **Unpacking**: `x, y = 3, 4`. Several names on the left, the same number of values on the right. The first name gets the first value, and so on.
        - **Chained assignment**: `a = b = c = 0`. Every name gets the same value.

        A comma-separated group of values like `3, 4` is a **tuple**. You'll study tuples in Module 8; here you only need to know that Python packs the values on the right together and then unpacks them into the names on the left.
    """),
    why=P("""
        - **Shorter, clearer code.** `name, age = "Ana", 30` keeps related values together.
        - **Easy swaps.** `a, b = b, a` swaps values with no temporary variable.
        - **Working with functions.** Many functions return several values at once, like `divmod()`, which returns a quotient and a remainder.
        - **Clean resets.** `wins = losses = draws = 0` starts several counters together.
    """),
    how=P("""
        For `a, b = b, a`, Python works in two steps:

        - It evaluates **the whole right-hand side first**, building the pair of values `(b's value, a's value)`.
        - Only then does it assign them to the names on the left, from left to right.

        Because the right side is finished before anything is assigned, no value is lost. That's why the swap works.

        The number of names must match the number of values. Too few names: `ValueError: too many values to unpack`. Too many names: `ValueError: not enough values to unpack`. A starred name such as `*rest` collects any extra values into a list.
    """),
    syntax=dict(
        code=D('''
            x, y = 3, 4                  # unpacking: x = 3, y = 4
            a = b = c = 0                # chained: all three are 0
            x, y = y, x                  # swap

            q, r = divmod(17, 5)         # functions can return two values: 3, 2
            first, second = "hi"         # text unpacks letter by letter

            head, *rest = 1, 2, 3, 4     # *rest collects the extras: [2, 3, 4]
        '''),
        notes=[
            "Names on the left, values on the right, separated by commas.",
            "The counts must match unless you use one starred name.",
            "The whole right side is worked out before any name changes.",
            "Use chained assignment only for numbers, text and other values you won't change in place.",
        ],
    ),
    explanation=[
        dict(heading="Unpacking several values", body=P("""
            `name, age, city = "Ana", 30, "Porto"` creates three variables in one line. It's equivalent to three separate assignments, but keeps values that belong together on one line.

            Use it when the values are related. Ten unrelated variables on one line are harder to read than ten short lines.
        """)),
        dict(heading="Chained assignment", body=P("""
            `a = b = c = 0` gives all three names the value 0. Assigning a new value to one of them later doesn't affect the others: `a += 5` leaves `b` and `c` at 0.

            When you meet lists in Module 8, be careful: `x = y = []` makes both names refer to the **same** list, so changing it through one name shows up through the other.
        """)),
        dict(heading="Swapping", body=P("""
            In many languages, swapping needs a helper:

            ```
            temp = a
            a = b
            b = temp
            ```

            In Python: `a, b = b, a`. The same idea rotates three values: `a, b, c = b, c, a`.
        """)),
        dict(heading="Unpacking results", body=P("""
            `divmod(a, b)` returns two values at once: `a // b` and `a % b`. Unpacking catches both: `minutes, seconds = divmod(500, 60)` gives 8 and 20.

            Text unpacks too: `x, y, z = "abc"` gives `"a"`, `"b"` and `"c"`. Any collection of values can be unpacked, as long as the counts match.
        """)),
        dict(heading="Counts and the star", body=P("""
            If the counts don't match, Python stops with a `ValueError` that says whether there were too many or not enough values.

            One name may have a star to collect "everything else" into a list: `first, *middle, last = 1, 2, 3, 4, 5` gives `first = 1`, `middle = [2, 3, 4]` and `last = 5`.
        """)),
    ],
    examples=[
        example("Three variables in one line", '''
            name, age, city = "Ana", 30, "Porto"
            print(name)
            print(age, city)
        ''', "Ana\n30 Porto", [
            "First name gets the first value, and so on: name = \"Ana\", age = 30, city = \"Porto\".",
            "Shows the name.",
            "Shows the other two.",
        ]),
        example("Same starting value", '''
            wins = losses = draws = 0
            wins += 2
            print(wins, losses, draws)
        ''', "2 0 0", [
            "All three counters start at 0.",
            "Changing one doesn't touch the others.",
            "Only wins changed.",
        ]),
        example("The one-line swap", '''
            left, right = "tea", "coffee"
            left, right = right, left
            print(left, right)
        ''', "coffee tea", [
            "left is \"tea\", right is \"coffee\".",
            "Python builds (\"coffee\", \"tea\") first, then assigns: the values swap.",
            "The swapped values.",
        ]),
        example("Unpacking divmod()", '''
            minutes, seconds = divmod(500, 60)
            print(minutes, "min", seconds, "s")
        ''', "8 min 20 s", [
            "divmod(500, 60) returns (8, 20): 500 // 60 and 500 % 60. Both are unpacked.",
            "500 seconds is 8 minutes and 20 seconds.",
        ]),
        example("Collecting the rest with *", '''
            first, *middle, last = 10, 20, 30, 40, 50
            print(first, last)
            print(middle)
        ''', "10 50\n[20, 30, 40]", [
            "first gets 10, last gets 50, and the star collects everything in between.",
            "The first and last values.",
            "`middle` is a list (Module 8) of the remaining values.",
        ]),
    ],
    applications=[
        dict(title="Coordinates", body="Games and maps store positions as pairs: `x, y = 120, 45`, and move with `x, y = x + dx, y + dy`."),
        dict(title="Time and money", body="`divmod()` splits seconds into minutes and seconds, or cents into euros and cents."),
        dict(title="Reading data", body="A row from a spreadsheet is unpacked into named variables: `name, email, score = row`."),
        dict(title="Algorithms", body="Many classic algorithms, such as generating Fibonacci numbers, update two values at once: `a, b = b, a + b`."),
    ],
    comparison=dict(
        title="Three ways to assign",
        intro="Choose the form that matches what you mean.",
        columns=["Form", "Example", "Result", "Use it when"],
        rows=[
            ["Single", "`x = 5`", "One name, one value", "Most of the time"],
            ["Unpacking", "`x, y = 3, 4`", "Each name gets its own value", "Related values, swaps, function results"],
            ["Chained", "`x = y = 0`", "All names get the same value", "Starting several counters together"],
            ["Starred", "`a, *b = 1, 2, 3`", "Extras collected in a list", "You only need some of the values"],
        ],
    ),
    mistakes=[
        mistake("Counts that don't match", '''
            a, b = 1, 2, 3
        ''', '''
            a, b, c = 1, 2, 3
        ''', "Two names, three values: `ValueError: too many values to unpack (expected 2)`."),
        mistake("Swapping in two lines", '''
            a, b = 1, 2
            a = b
            b = a
            print(a, b)
        ''', '''
            a, b = 1, 2
            a, b = b, a
            print(a, b)
        ''', "After `a = b`, the old value of a is gone, so this prints `2 2`. The one-line swap evaluates both values first."),
        mistake("Confusing = with commas", '''
            x = 1, y = 2
        ''', '''
            x, y = 1, 2
        ''', "`x = 1, y = 2` is a SyntaxError. Names go together on the left and values together on the right."),
        mistake("Expecting chained names to stay linked", '''
            a = b = 5
            a = 10
            print(b)   # expecting 10
        ''', '''
            a = b = 5
            a = 10
            print(b)   # 5: a moved, b didn't
        ''', "Reassigning a moves only the name a. b still refers to 5."),
    ],
    best=[
        "Unpack only related values; keep unrelated variables on separate lines.",
        "Swap with `a, b = b, a`; no temporary variable needed.",
        "Use `divmod()` with unpacking for quotient and remainder.",
        "Use chained assignment for simple starting values like 0 or \"\".",
        "Check that the number of names matches the number of values.",
    ],
    summary=[
        "`a, b = 1, 2` assigns several names at once (unpacking).",
        "`a = b = 0` gives several names the same value (chained assignment).",
        "`a, b = b, a` swaps, because the right side is evaluated first.",
        "Functions like `divmod()` return several values you can unpack.",
        "Mismatched counts raise `ValueError`; `*name` collects extras.",
    ],
    quiz=[
        output('''
            x, y = 3, 7
            print(y, x)
        ''', ["7 3", "3 7", "(3, 7)"], 0, "x is 3 and y is 7; print shows y first.",
            whys={1: "print(y, x) shows y first.", 2: "print shows the two values separately, not as a tuple."}, topic="Unpacking"),
        output('''
            a, b = 1, 2
            a, b = b, a
            print(a, b)
        ''', ["2 1", "1 2", "2 2"], 0, "The one-line swap exchanges the values.",
            whys={1: "The second line swaps the values.", 2: "That happens with a two-line swap, not with a, b = b, a."}, topic="Swapping"),
        output('''
            a = b = c = 4
            b = 9
            print(a + b + c)
        ''', ["17", "27", "12"], 0, "a and c stay 4; b becomes 9: 4 + 9 + 4.",
            whys={1: "Reassigning b doesn't change a or c.", 2: "b was changed to 9."}, topic="Chained assignment"),
        output('''
            q, r = divmod(17, 5)
            print(q, r)
        ''', ["3 2", "2 3", "3.4"], 0, "17 // 5 is 3 and 17 % 5 is 2.",
            whys={1: "divmod returns the quotient first, then the remainder.", 2: "divmod gives whole-number division and a remainder."}, topic="Unpacking results"),
        error('''
            name = "Ana"
            x, y = 1, 2, 3
            print(name)
        ''', 1, "Two names but three values: `ValueError: too many values to unpack`.", raises="ValueError", topic="Counts"),
        choice("What does `first, *rest = 1, 2, 3` give `rest`?", ["[2, 3]", "2", "3", "An error"], 0,
               "The starred name collects all the remaining values into a list.",
               whys={1: "The star takes all extras, not just the next one.", 2: "rest collects both 2 and 3.", 3: "One starred name makes mismatched counts allowed."}, topic="Counts"),
        blanks("Complete the code so it swaps the values and prints `B A`.", '''
            x, y = "A", "B"
            x, y = ___, ___
            print(x, y)
        ''', ["y", "x", "a", "b"], ["y", "x"], "`x, y = y, x` swaps the two values.", expect="B A", topic="Swapping"),
        match([["a, b = 1, 2", "Unpacking"], ["a = b = 0", "Chained assignment"], ["a, b = b, a", "Swap"], ["a, *b = 1, 2, 3", "Starred unpacking"]],
              prompt="Match each line to its name.", topic="Unpacking"),
        arrange("Arrange the lines so the program prints `8 min 20 s`.", ["total = 500", "minutes, seconds = divmod(total, 60)", 'print(minutes, "min", seconds, "s")'],
                "Set the total, split it with divmod, then print.", expect="8 min 20 s", topic="Unpacking results"),
        write("In one line, create `width` = 4 and `height` = 6 using multiple assignment. Then print `width * height`.", "24", '''
            width, height = 4, 6
            print(width * height)
        ''', "width, height = 4, 6", topic="Unpacking"),
    ],
    tasks=[
        task("easy", "Three at once", "In **one line**, create `x = 1`, `y = 2` and `z = 3`, then print them:\n\n```\n1 2 3\n```",
             requirements=["One assignment for all three."], constraints=MULTI, starter="",
             solution='x, y, z = 1, 2, 3\nprint(x, y, z)', out="1 2 3", tests=[T("unpacks in one line", TUPLE_ASSIGN, 1)],
             hints=["x, y, z = 1, 2, 3", "print(x, y, z)"]),
        task("easy", "All zero", "Start three counters, `apples`, `pears` and `plums`, at 0 with **one chained assignment**, then print them:\n\n```\n0 0 0\n```",
             requirements=["One chained assignment."], constraints=MULTI, starter="",
             solution='apples = pears = plums = 0\nprint(apples, pears, plums)', out="0 0 0", tests=[T("chained assignment", CHAINED, 1)],
             hints=["a = b = c = 0", "Print all three."]),
        task("easy", "Swap them", "Start with `a, b = 5, 9`. Swap the values with one line (no helper variable), then print:\n\n```\n9 5\n```",
             requirements=["Swap with `a, b = b, a`.", "Print with `print(a, b)`."], constraints=MULTI, starter="a, b = 5, 9\n",
             solution='a, b = 5, 9\na, b = b, a\nprint(a, b)', out="9 5",
             tests=[T("swaps in one line", "'a, b = b, a' in _SOURCE", True), T("only two variables", "set(_assigned())", {'a', 'b'}, hidden=True)],
             hints=["a, b = b, a", "Then print(a, b)."]),
        task("easy", "Name and age", "In one line, store `\"Ana\"` in `name` and `30` in `age`. Then print:\n\n```\nAna is 30\n```",
             requirements=["One line for both variables.", "Use the variables in `print()`."], constraints=MULTI, starter="",
             solution='name, age = "Ana", 30\nprint(name, "is", age)', out="Ana is 30",
             tests=[T("unpacks in one line", TUPLE_ASSIGN, 1), T("uses the variables", "_quoted('Ana is')", False, hidden=True)],
             hints=["name, age = \"Ana\", 30", "print(name, \"is\", age)"]),
        task("easy", "Split the seconds", "Use `divmod()` and unpacking to split 500 seconds into minutes and seconds:\n\n```\n8 minutes 20 seconds\n```",
             requirements=["`minutes, seconds = divmod(...)`."], constraints=MULTI, starter="",
             solution='minutes, seconds = divmod(500, 60)\nprint(minutes, "minutes", seconds, "seconds")', out="8 minutes 20 seconds",
             tests=[T("uses divmod", "_calls('divmod')", 1), T("unpacks the result", TUPLE_ASSIGN, 1, hidden=True), T("Python calculates", "_typed(8, 20)", False, hidden=True)],
             hints=["divmod(500, 60) gives (8, 20).", "minutes, seconds = divmod(500, 60)"]),
        task("intermediate", "Letters of a word", "Unpack the text `\"Hey\"` into three variables (one letter each) and print each letter on its own line:\n\n```\nH\ne\ny\n```",
             requirements=["Unpack the text in one assignment."], constraints=MULTI, starter="",
             solution='first, second, third = "Hey"\nprint(first)\nprint(second)\nprint(third)', out="H\ne\ny",
             tests=[T("unpacks the text", TUPLE_ASSIGN, 1)], hints=["Text unpacks letter by letter.", "a, b, c = \"Hey\""]),
        task("intermediate", "Distance to a point", "With `x, y = 3, 4`, print the distance from (0, 0) to (x, y), which is `(x² + y²) ** 0.5`:\n\n```\nDistance: 5.0\n```",
             requirements=["Create `x` and `y` in one line.", "Python calculates the distance."], constraints=MULTI, starter="",
             solution='x, y = 3, 4\nprint("Distance:", (x ** 2 + y ** 2) ** 0.5)', out="Distance: 5.0",
             tests=[T("unpacks x and y", TUPLE_ASSIGN, 1), T("Python calculates", "_typed(5.0, 5, 25)", False, hidden=True)],
             hints=["x ** 2 squares x.", "** 0.5 is the square root."]),
        task("intermediate", "Rotate three", "Start with `a, b, c = \"red\", \"green\", \"blue\"`. In one line, rotate the values so each moves one place left, then print:\n\n```\ngreen blue red\n```",
             requirements=["One line rotates all three.", "Print with `print(a, b, c)`."], constraints=MULTI, starter='a, b, c = "red", "green", "blue"\n',
             solution='a, b, c = "red", "green", "blue"\na, b, c = b, c, a\nprint(a, b, c)', out="green blue red",
             tests=[T("rotates in one line", TUPLE_ASSIGN, 2), T("prints a, b, c", "'print(a, b, c)' in _SOURCE", True, hidden=True)],
             hints=["a gets b's value, b gets c's, c gets a's.", "a, b, c = b, c, a"]),
        task("intermediate", "Fibonacci steps", "Start with `a, b = 0, 1`. The line `a, b = b, a + b` moves one step along the Fibonacci sequence. Do it 5 times, printing `b` after each step:\n\n```\n1\n2\n3\n5\n8\n```",
             requirements=["Use `a, b = b, a + b` five times."], constraints=MULTI, starter="a, b = 0, 1\n",
             solution='a, b = 0, 1\na, b = b, a + b\nprint(b)\na, b = b, a + b\nprint(b)\na, b = b, a + b\nprint(b)\na, b = b, a + b\nprint(b)\na, b = b, a + b\nprint(b)',
             out="1\n2\n3\n5\n8", tests=[T("five steps", TUPLE_ASSIGN, 6), T("no typed results", "_typed(8, 5, 3)", False, hidden=True)],
             hints=["Copy the pair of lines five times.", "Both values update at the same moment."]),
        task("intermediate", "Match results", "Start `wins`, `losses` and `draws` at 0 with one chained assignment. Then the team wins 3 times, draws once and loses twice. Update the counters with `+=` and print:\n\n```\nW3 D1 L2\nPoints: 10\n```\n\nA win is 3 points, a draw 1.",
             requirements=["One chained assignment.", "Python calculates the points."], constraints=MULTI, starter="",
             solution='wins = losses = draws = 0\nwins += 3\ndraws += 1\nlosses += 2\nprint("W", wins, " D", draws, " L", losses, sep="")\nprint("Points:", wins * 3 + draws)',
             out="W3 D1 L2\nPoints: 10", tests=[T("chained assignment", CHAINED, 1), T("Python calculates", "_typed(10)", False, hidden=True)],
             hints=["print(\"W\", wins, \" D\", draws, \" L\", losses, sep=\"\")", "Points: wins * 3 + draws"]),
        task("advanced", "First, middle, last", "Unpack the values `7, 14, 21, 28, 35` into `first`, `*middle` and `last`, then print:\n\n```\nFirst: 7\nLast: 35\nMiddle: [14, 21, 28]\n```",
             requirements=["One starred assignment."], constraints=MULTI, starter="",
             solution='first, *middle, last = 7, 14, 21, 28, 35\nprint("First:", first)\nprint("Last:", last)\nprint("Middle:", middle)',
             out="First: 7\nLast: 35\nMiddle: [14, 21, 28]", tests=[T("uses a starred name", "_has('Starred')", True)],
             hints=["first, *middle, last = ...", "The starred name collects the values in between."]),
        task("advanced", "Hours, minutes, seconds", "Split 7384 seconds into hours, minutes and seconds with **two** `divmod()` calls and unpacking:\n\n```\n2 h 3 min 4 s\n```",
             requirements=["Two `divmod()` calls, each unpacked."], constraints=MULTI, starter="total = 7384\n",
             solution='total = 7384\nhours, rest = divmod(total, 3600)\nminutes, seconds = divmod(rest, 60)\nprint(hours, "h", minutes, "min", seconds, "s")', out="2 h 3 min 4 s",
             tests=[T("two divmod calls", "_calls('divmod')", 2), T("Python calculates", "_typed(2, 3, 4)", False, hidden=True), T("another time", "run_program() == '2 h 3 min 4 s'", True, hidden=True)],
             hints=["An hour is 3600 seconds.", "Split the remaining seconds with divmod(rest, 60)."]),
        task("advanced", "Move the robot", "A robot starts at `x, y = 2, 5`. Move it in one line by `dx, dy = 3, -1`, then again by `dx, dy = -4, 2`. Print its position after each move:\n\n```\n(5, 4)\n(1, 6)\n```",
             requirements=["Update `x, y` in one line each time.", "Print with `print((x, y))`."], constraints=MULTI, starter="x, y = 2, 5\n",
             solution='x, y = 2, 5\ndx, dy = 3, -1\nx, y = x + dx, y + dy\nprint((x, y))\ndx, dy = -4, 2\nx, y = x + dx, y + dy\nprint((x, y))',
             out="(5, 4)\n(1, 6)", tests=[T("multiple assignment", TUPLE_ASSIGN + " >= 5", True)],
             hints=["x, y = x + dx, y + dy", "print((x, y)) shows the pair in brackets."]),
        task("debugging", "Fix: too many values", "This program stops with `ValueError: too many values to unpack`. Add the missing variable `blue` so it prints:\n\n```\n255 165 0\n```",
             requirements=["Keep the three values."], constraints=MULTI, starter='red, green = 255, 165, 0\nprint(red, green, blue)\n',
             solution='red, green, blue = 255, 165, 0\nprint(red, green, blue)', out="255 165 0", hints=["Count the names and the values.", "red, green, blue = ..."]),
        task("debugging", "Fix: the broken swap", "This swap loses a value and prints `2 2`. Fix it so it prints:\n\n```\n2 1\n```",
             requirements=["Swap in one line."], constraints=MULTI, starter='a, b = 1, 2\na = b\nb = a\nprint(a, b)\n',
             solution='a, b = 1, 2\na, b = b, a\nprint(a, b)', out="2 1", tests=[T("one-line swap", "'a, b = b, a' in _SOURCE", True, hidden=True)],
             hints=["After a = b, the old a is gone.", "a, b = b, a"]),
        task("real-world", "Shop change", "A shop till gives change in euros and cents. The customer pays 2000 cents for a 1265-cent bill. Use `divmod()` to split the change into euros and cents, and print:\n\n```\nChange: 735 cents\n7 euros and 35 cents\n```",
             requirements=["Calculate the change.", "Split it with `divmod()` and unpacking."], constraints=MULTI, starter="",
             solution='paid, bill = 2000, 1265\nchange = paid - bill\neuros, cents = divmod(change, 100)\nprint("Change:", change, "cents")\nprint(euros, "euros and", cents, "cents")',
             out="Change: 735 cents\n7 euros and 35 cents",
             tests=[T("uses divmod", "_calls('divmod')", 1, hidden=True), T("Python calculates", "_typed(735, 7, 35)", False, hidden=True)],
             hints=["change = paid - bill", "euros, cents = divmod(change, 100)"]),
    ],
    challenge=challenge("Easy", "Time formatter",
        "Write a program that turns `total = 9999` seconds into hours, minutes and seconds using `divmod()` and multiple assignment, then prints:\n\n```\n9999 seconds\n2 h 46 min 39 s\n```\n\nThe hidden tests check your program is calculated, not typed.",
        requirements=["Use `divmod()` with unpacking.", "Python calculates every part."], constraints=MULTI, starter="total = 9999\n",
        solution='total = 9999\nhours, rest = divmod(total, 3600)\nminutes, seconds = divmod(rest, 60)\nprint(total, "seconds")\nprint(hours, "h", minutes, "min", seconds, "s")',
        out="9999 seconds\n2 h 46 min 39 s",
        tests=[T("uses divmod", "_calls('divmod') >= 1", True), T("unpacks", TUPLE_ASSIGN + " >= 1", True, hidden=True), T("Python calculates", "_typed(46, 39)", False, hidden=True)],
        hints=["hours, rest = divmod(total, 3600)", "minutes, seconds = divmod(rest, 60)"]),
)

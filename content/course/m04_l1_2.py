"""Module 04, lessons 1-2: Arithmetic operators and Assignment operators."""
from lib import *

ARI = ["Use what you know so far: variables, `print()`, `input()`, casting, and the operators `+ - * / // % **`.",
       "Spelling, spaces and capital letters in the output must match exactly."]
ASG = ["Use what you know so far plus the assignment operators `= += -= *= /= //= %= **=` and `:=`.",
       "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]

AUG = "sum(type(n).__name__ == 'AugAssign' for n in __import__('ast').walk(_tree()))"

L1 = lesson(
    title="Arithmetic operators",
    minutes=45,
    objectives=[
        "Use Python's seven arithmetic operators: `+ - * / // % **`.",
        "Predict whether a result is an `int` or a `float`.",
        "Use `//` and `%` together to split a quantity into parts.",
        "Explain how `//` and `%` behave with negative numbers.",
        "Use `**` for powers and roots.",
    ],
    intro=P("""
        Computers started as calculators, and arithmetic is still at the heart of almost every program: totals in a shop, scores in a game, distances on a map, pixels on a screen.

        You've already used `+`, `*` and `/`. This lesson puts all seven arithmetic operators side by side, including the two that beginners find most useful once they understand them: `//` (floor division) and `%` (remainder).
    """),
    definition=P("""
        An **operator** is a symbol that combines values (its **operands**) into a new value. **Arithmetic operators** do maths:

        | Operator | Name | Example | Result |
        |---|---|---|---|
        | `+` | addition | `7 + 2` | `9` |
        | `-` | subtraction | `7 - 2` | `5` |
        | `*` | multiplication | `7 * 2` | `14` |
        | `/` | division | `7 / 2` | `3.5` |
        | `//` | floor division | `7 // 2` | `3` |
        | `%` | modulus (remainder) | `7 % 2` | `1` |
        | `**` | exponent (power) | `7 ** 2` | `49` |

        `-` also works with a single operand: `-x` is the negative of `x`.
    """),
    why=P("""
        - **Every program counts something.** Prices, times, scores and sizes all need arithmetic.
        - **`//` and `%` split things.** Minutes into hours, cents into coins, items into boxes.
        - **`%` tests patterns.** Even or odd, every third row, the last digit of a number.
        - **`**` grows things.** Interest, areas, square roots and scientific values use powers.
    """),
    how=P("""
        Python works out each operator from its two operands:

        - `+ - * // % **` give an `int` when both operands are ints, and a `float` if either is a float.
        - `/` **always** gives a float.
        - `//` rounds the true quotient **down** (towards minus infinity), so `-7 // 2` is `-4`, not `-3`.
        - `%` gives what's left so that `(a // b) * b + a % b == a` is always true. Its result has the sign of the divisor: `-7 % 3` is `2`.
        - Dividing by zero with `/`, `//` or `%` raises `ZeroDivisionError`.
        - `**` with a fractional power makes roots: `9 ** 0.5` is `3.0`. A negative power gives a fraction: `2 ** -1` is `0.5`.
    """),
    syntax=dict(
        code=D('''
            a, b = 17, 5
            print(a + b, a - b, a * b)      # 22 12 85
            print(a / b)                    # 3.4    always a float
            print(a // b, a % b)            # 3 2    whole times, remainder
            print(a ** 2)                   # 289    17 squared
            print(-a)                       # -17    unary minus
            print(divmod(a, b))             # (3, 2) // and % in one go
        '''),
        notes=[
            "Put spaces around operators: `a + b`, not `a+b` (PEP 8).",
            "`/` gives a float; `//` gives a whole number (as an int or a float).",
            "`%` is the remainder, not a percentage.",
            "`**` is the power operator; `^` is something else in Python (bitwise XOR).",
        ],
    ),
    explanation=[
        dict(heading="The everyday four", body=P("""
            `+`, `-` and `*` work as in maths. `/` is true division and always returns a float, so `8 / 2` is `4.0`. When you need a whole number, use `//` or convert.

            `+` and `*` also work on text (`"ab" + "c"`, `"ab" * 3`), as you saw in Module 3, but `-` and `/` don't.
        """)),
        dict(heading="Floor division and remainder", body=P("""
            `a // b` asks "how many whole times does b fit into a?" and `a % b` asks "what's left over?".

            ```
            135 // 60   # 2 hours
            135 % 60    # 15 minutes
            ```

            These two always go together. `divmod(a, b)` returns both at once as a pair.
        """)),
        dict(heading="Using % for patterns", body=P("""
            The remainder repeats in a cycle, which makes `%` perfect for patterns:

            - `n % 2 == 0`: n is even.
            - `n % 10`: the last digit of n.
            - `n % 7`: the day of the week, counting from day 0.
            - `(hour + 5) % 24`: the time 5 hours later on a 24-hour clock.
        """)),
        dict(heading="Negative numbers", body=P("""
            `//` always rounds **down**, so with negatives it moves away from zero: `-7 // 2` is `-4` because −3.5 rounded down is −4.

            `%` then fills the gap: `-7 % 2` is `1`, since `-4 * 2 + 1 == -7`. The rule is that the remainder has the same sign as the divisor. This is different from `int(-7 / 2)`, which truncates towards zero to `-3`.
        """)),
        dict(heading="Powers and roots", body=P("""
            `x ** n` multiplies x by itself n times: `2 ** 10` is 1024. Python ints never overflow, so `2 ** 100` works exactly.

            Fractional powers give roots: `x ** 0.5` is the square root and `x ** (1/3)` the cube root (as floats, sometimes with tiny rounding errors). The built-in `pow(x, n)` does the same as `x ** n`.
        """)),
    ],
    examples=[
        example("All seven operators", '''
            a, b = 17, 5
            print(a + b, a - b, a * b)
            print(a / b, a // b, a % b, a ** 2)
        ''', "22 12 85\n3.4 3 2 289", [
            "Two ints, assigned together.",
            "Addition, subtraction, multiplication.",
            "True division (a float), floor division, remainder and power.",
        ]),
        example("Negative numbers", '''
            print(7 // 2, -7 // 2)
            print(7 % 3, -7 % 3)
        ''', "3 -4\n1 2", [
            "3.5 rounds down to 3; -3.5 rounds down to -4.",
            "-7 % 3 is 2, because -3 * 3 + 2 is -7.",
        ]),
        example("Powers and roots", '''
            print(2 ** 10)
            print(9 ** 0.5)
            print(2 ** -1)
        ''', "1024\n3.0\n0.5", [
            "2 multiplied by itself 10 times.",
            "A power of one half is a square root (a float).",
            "A negative power is one divided by the power.",
        ]),
        example("Splitting minutes", '''
            total = 135
            hours = total // 60
            minutes = total % 60
            print(hours, "h", minutes, "min")
        ''', "2 h 15 min", [
            "A number of minutes.",
            "60 fits into 135 twice.",
            "15 minutes are left over.",
            "The two parts together.",
        ]),
        example("Even and last digit", '''
            n = int(input("Number: "))
            print("Even:", n % 2 == 0)
            print("Last digit:", n % 10)
        ''', "Number: 347\nEven: False\nLast digit: 7", [
            "Read a whole number.",
            "Even numbers leave no remainder when divided by 2.",
            "The remainder after dividing by 10 is the last digit.",
        ], stdin="347\n", note="Try other numbers in the Typed input box, such as 1000 or 58."),
    ],
    applications=[
        dict(title="Time and dates", body="Clocks, timers and calendars split seconds into minutes and hours with `//` and `%`."),
        dict(title="Games", body="Grids use `%` to wrap around the edges and `//` to find a tile's row."),
        dict(title="Money", body="Shops calculate totals, tax and change; banks use `**` for compound interest."),
        dict(title="Data", body="Averages, percentages and scaling in data science are all arithmetic."),
    ],
    comparison=dict(
        title="Three kinds of division",
        intro="Each answers a different question about `a` divided by `b`.",
        columns=["Expression", "17 and 5", "-17 and 5", "Answers"],
        rows=[
            ["`a / b`", "`3.4`", "`-3.4`", "The exact quotient (a float)"],
            ["`a // b`", "`3`", "`-4`", "Whole times, rounded down"],
            ["`a % b`", "`2`", "`3`", "What's left over"],
            ["`int(a / b)`", "`3`", "`-3`", "Quotient truncated towards zero"],
        ],
    ),
    mistakes=[
        mistake("Using ^ for powers", '''
            print(2 ^ 3)   # 1
        ''', '''
            print(2 ** 3)  # 8
        ''', "`^` is bitwise XOR in Python, not a power. Use `**`."),
        mistake("Expecting / to give an int", '''
            boxes = 12 / 4
            print(boxes)   # 3.0
        ''', '''
            boxes = 12 // 4
            print(boxes)   # 3
        ''', "`/` always gives a float. Use `//` for whole-number results."),
        mistake("Thinking % means percent", '''
            discount = 20 % 50   # 20, not 10
        ''', '''
            discount = 50 * 20 / 100   # 10.0
        ''', "`%` is the remainder. For a percentage, multiply and divide by 100."),
        mistake("Dividing by zero", '''
            per_person = total / people   # people is 0
        ''', '''
            per_person = total / people   # make sure people isn't 0 first
        ''', "Any division by zero raises ZeroDivisionError. Module 6 shows how to check first with `if`."),
    ],
    best=[
        "Put a space on each side of binary operators.",
        "Use `//` and `%` together to split quantities.",
        "Use `/` when you want the exact answer, `//` for whole parts.",
        "Use `**` for powers, never `^`.",
        "Name the parts: `hours = total // 60` is clearer than a bare expression.",
    ],
    summary=[
        "Python has seven arithmetic operators: `+ - * / // % **`.",
        "`/` always gives a float; the others give a float only if an operand is one.",
        "`//` rounds down and `%` gives the remainder, with the divisor's sign.",
        "`**` makes powers; fractional powers make roots.",
        "Dividing by zero raises `ZeroDivisionError`.",
    ],
    quiz=[
        choice("Which operator gives the remainder of a division?", ["%", "//", "/", "**"], 0,
               "% is the modulus (remainder) operator.",
               whys={1: "// gives the whole number of times.", 2: "/ gives the exact quotient.", 3: "** is the power operator."}, topic="Floor division and remainder"),
        output('''
            print(-7 // 2)
        ''', ["-4", "-3", "-3.5"], 0, "-3.5 rounded down (towards minus infinity) is -4.",
            whys={1: "// rounds down, not towards zero.", 2: "// gives a whole number."}, topic="Negative numbers"),
        output('''
            print(10 % 4, 10 / 4)
        ''', ["2 2.5", "2.5 2", "2 2"], 0, "10 % 4 leaves 2; 10 / 4 is exactly 2.5.",
            whys={1: "% is the remainder, / the quotient.", 2: "/ always gives the exact float."}, topic="The everyday four"),
        output('''
            print(7.0 // 2)
        ''', ["3.0", "3", "3.5"], 0, "With a float operand, // gives a whole number as a float.",
            whys={1: "A float operand makes the result a float.", 2: "// rounds down to a whole number."}, topic="Floor division and remainder"),
        output('''
            print(5 - -2)
        ''', ["7", "3", "An error"], 0, "Subtracting negative 2 adds 2.",
            whys={1: "-2 is negative, so subtracting it adds.", 2: "Unary minus after - is allowed."}, topic="The everyday four"),
        error('''
            apples = 5
            print(apples % 0)
        ''', 1, "% divides, so a divisor of 0 raises ZeroDivisionError.", raises="ZeroDivisionError", topic="Floor division and remainder"),
        blanks("Complete the code so it prints `32`.", '''
            print(2 ___ 5)
        ''', ["**", "*", "^", "//"], ["**"], "2 to the power of 5 is 32.", expect="32", topic="Powers and roots"),
        match([["+", "Addition"], ["//", "Floor division"], ["%", "Remainder"], ["**", "Power"]],
              prompt="Match each operator to its name.", topic="The everyday four"),
        arrange("Arrange the lines so the program prints `3`.", ["seconds = 200", "minutes = seconds // 60", "print(minutes)"],
                "Store the seconds, find the whole minutes, then print.", expect="3", topic="Floor division and remainder"),
        write("Print 2 to the power of 8.", "256", '''
            print(2 ** 8)
        ''', "print(2 ** 8)", topic="Powers and roots"),
    ],
    tasks=[
        task("easy", "Four results", "With `a = 20` and `b = 8`, print their sum, difference, product and true quotient on one line:\n\n```\n28 12 160 2.5\n```",
             requirements=["Use the variables, not typed answers."], constraints=ARI, starter="a = 20\nb = 8\n",
             solution='a = 20\nb = 8\nprint(a + b, a - b, a * b, a / b)', out="28 12 160 2.5",
             tests=[T("Python calculates", "_typed(28, 160, 2.5)", False, hidden=True)], hints=["print(a + b, ...)", "/ gives 2.5."]),
        task("easy", "Sharing sweets", "47 sweets are shared equally by 6 children. Print how many each child gets and how many are left over:\n\n```\nEach child: 7\nLeft over: 5\n```",
             requirements=["Use `//` and `%`."], constraints=ARI, starter="sweets = 47\nchildren = 6\n",
             solution='sweets = 47\nchildren = 6\nprint("Each child:", sweets // children)\nprint("Left over:", sweets % children)', out="Each child: 7\nLeft over: 5",
             tests=[T("Python calculates", "_typed(7, 5)", False, hidden=True)], hints=["sweets // children", "sweets % children"]),
        task("easy", "Powers", "Print `2` to the power 10, `10` to the power 3 and `5` squared on one line:\n\n```\n1024 1000 25\n```",
             requirements=["Use `**`."], constraints=ARI, starter="",
             solution='print(2 ** 10, 10 ** 3, 5 ** 2)', out="1024 1000 25",
             tests=[T("uses **", "_SOURCE.count('**')", 3, hidden=True)], hints=["2 ** 10", "5 ** 2"]),
        task("easy", "Square roots", "Use `** 0.5` to print the square roots of 16 and 2:\n\n```\n4.0 1.4142135623730951\n```",
             requirements=["Use `** 0.5`."], constraints=ARI, starter="",
             solution='print(16 ** 0.5, 2 ** 0.5)', out="4.0 1.4142135623730951", hints=["16 ** 0.5", "The answers are floats."]),
        task("easy", "Negative division", "Print `-17 // 5` and `-17 % 5`, then check the rule by printing `(-17 // 5) * 5 + (-17 % 5)`:\n\n```\n-4 3\n-17\n```",
             requirements=["Two lines."], constraints=ARI, starter="",
             solution='print(-17 // 5, -17 % 5)\nprint((-17 // 5) * 5 + (-17 % 5))', out="-4 3\n-17", hints=["// rounds down.", "The rule always gives back the original number."]),
        task("intermediate", "Minutes to hours", "Ask for a number of minutes and print it in hours and minutes:\n\n```\nMinutes: 135\n2 h 15 min\n```",
             requirements=["Use `//` and `%`."], constraints=ARI + INP, starter="", stdin="135\n",
             solution='total = int(input("Minutes: "))\nprint(total // 60, "h", total % 60, "min")', out="Minutes: 135\n2 h 15 min",
             tests=[T("works for 59", "run_program('59\\n')", "Minutes: 59\n0 h 59 min", hidden=True), T("works for 600", "run_program('600\\n')", "Minutes: 600\n10 h 0 min", hidden=True)],
             hints=["total // 60 gives the hours.", "total % 60 gives the minutes left."]),
        task("intermediate", "Three digits", "Ask for a three-digit number, print its digits and their sum, using `//` and `%`:\n\n```\nNumber: 472\nDigits: 4 7 2\nSum: 13\n```",
             requirements=["Use maths, not string indexes."], constraints=ARI + INP, starter="", stdin="472\n",
             solution='n = int(input("Number: "))\nhundreds = n // 100\ntens = n // 10 % 10\nones = n % 10\nprint("Digits:", hundreds, tens, ones)\nprint("Sum:", hundreds + tens + ones)', out="Number: 472\nDigits: 4 7 2\nSum: 13",
             tests=[T("works for 905", "run_program('905\\n')", "Number: 905\nDigits: 9 0 5\nSum: 14", hidden=True), T("no string indexes", "_has('Subscript')", False, hidden=True)],
             hints=["n // 100 is the hundreds digit.", "n // 10 % 10 is the tens digit."]),
        task("intermediate", "Even or odd", "Ask for a whole number and print whether it's even:\n\n```\nNumber: 14\nEven: True\n```",
             requirements=["Use `%`."], constraints=ARI + INP, starter="", stdin="14\n",
             solution='n = int(input("Number: "))\nprint("Even:", n % 2 == 0)', out="Number: 14\nEven: True",
             tests=[T("works for 7", "run_program('7\\n')", "Number: 7\nEven: False", hidden=True), T("works for -4", "run_program('-4\\n')", "Number: -4\nEven: True", hidden=True)],
             hints=["n % 2 is 0 for even numbers.", "n % 2 == 0"]),
        task("intermediate", "Rectangle", "Ask for a rectangle's length and width (decimals allowed) and print its area and perimeter:\n\n```\nLength: 4.5\nWidth: 2\nArea: 9.0\nPerimeter: 13.0\n```",
             requirements=["Cast with `float()`."], constraints=ARI + INP, starter="", stdin="4.5\n2\n",
             solution='length = float(input("Length: "))\nwidth = float(input("Width: "))\nprint("Area:", length * width)\nprint("Perimeter:", 2 * (length + width))', out="Length: 4.5\nWidth: 2\nArea: 9.0\nPerimeter: 13.0", sample_lines=2,
             tests=[T("works for a 3 by 3 square", "run_program('3\\n3\\n')", "Length: 3\nWidth: 3\nArea: 9.0\nPerimeter: 12.0", hidden=True)],
             hints=["length * width", "2 * (length + width)"]),
        task("intermediate", "Average speed", "Ask for a distance in km and a time in minutes (whole numbers). Print the average speed in km/h, rounded to 1 decimal:\n\n```\nDistance (km): 42\nTime (min): 35\nSpeed: 72.0 km/h\n```",
             requirements=["Turn minutes into hours with `/ 60`."], constraints=ARI + INP, starter="", stdin="42\n35\n",
             solution='distance = int(input("Distance (km): "))\nminutes = int(input("Time (min): "))\nprint("Speed:", round(distance / (minutes / 60), 1), "km/h")', out="Distance (km): 42\nTime (min): 35\nSpeed: 72.0 km/h", sample_lines=2,
             tests=[T("works for 10 km in 45 min", "run_program('10\\n45\\n')", "Distance (km): 10\nTime (min): 45\nSpeed: 13.3 km/h", hidden=True)],
             hints=["hours = minutes / 60", "round(distance / hours, 1)"]),
        task("advanced", "Seconds to days", "Ask for a number of seconds and split it into days, hours, minutes and seconds with `//` and `%`:\n\n```\nSeconds: 100000\n1 d 3 h 46 min 40 s\n```",
             requirements=["Use `//` and `%` (or `divmod()`)."], constraints=ARI + INP, starter="", stdin="100000\n",
             solution='total = int(input("Seconds: "))\ndays = total // 86400\nhours = total % 86400 // 3600\nminutes = total % 3600 // 60\nseconds = total % 60\nprint(days, "d", hours, "h", minutes, "min", seconds, "s")', out="Seconds: 100000\n1 d 3 h 46 min 40 s",
             tests=[T("works for 59", "run_program('59\\n')", "Seconds: 59\n0 d 0 h 0 min 59 s", hidden=True), T("works for 86400", "run_program('86400\\n')", "Seconds: 86400\n1 d 0 h 0 min 0 s", hidden=True)],
             hints=["A day has 86400 seconds; an hour 3600.", "total % 86400 // 3600 gives the hours left after whole days."]),
        task("advanced", "Hypotenuse", "Ask for the two short sides of a right-angled triangle and print the long side, `(a ** 2 + b ** 2) ** 0.5`, rounded to 2 decimals:\n\n```\nSide a: 3\nSide b: 4\nHypotenuse: 5.0\n```",
             requirements=["Use `**`, not the `math` module."], constraints=ARI + INP, starter="", stdin="3\n4\n",
             solution='a = float(input("Side a: "))\nb = float(input("Side b: "))\nprint("Hypotenuse:", round((a ** 2 + b ** 2) ** 0.5, 2))', out="Side a: 3\nSide b: 4\nHypotenuse: 5.0", sample_lines=2,
             tests=[T("works for 1 and 1", "run_program('1\\n1\\n')", "Side a: 1\nSide b: 1\nHypotenuse: 1.41", hidden=True), T("works for 5 and 12", "run_program('5\\n12\\n')", "Side a: 5\nSide b: 12\nHypotenuse: 13.0", hidden=True),
                    T("no import", "_has('Import')", False, hidden=True)],
             hints=["a ** 2 + b ** 2", "Then ** 0.5 for the square root."]),
        task("advanced", "Buses needed", "A school trip needs buses. Ask for the number of people and seats per bus, and print how many buses are needed, rounding **up** without `math`: `(people + seats - 1) // seats`.\n\n```\nPeople: 45\nSeats per bus: 20\nBuses: 3\n```",
             requirements=["No `import`.", "Use `//`."], constraints=ARI + INP, starter="", stdin="45\n20\n",
             solution='people = int(input("People: "))\nseats = int(input("Seats per bus: "))\nprint("Buses:", (people + seats - 1) // seats)', out="People: 45\nSeats per bus: 20\nBuses: 3", sample_lines=2,
             tests=[T("works for exactly full buses", "run_program('40\\n20\\n')", "People: 40\nSeats per bus: 20\nBuses: 2", hidden=True), T("works for 1 person", "run_program('1\\n50\\n')", "People: 1\nSeats per bus: 50\nBuses: 1", hidden=True),
                    T("no import", "_has('Import')", False, hidden=True)],
             hints=["people // seats rounds down.", "Adding seats - 1 first makes it round up."]),
        task("debugging", "Fix: the average", "This prints `15.666666666666666` instead of the average. Fix it:\n\n```\nAverage: 7.0\n```",
             requirements=["Keep the variables."], constraints=ARI, starter='a, b, c = 6, 7, 8\nprint("Average:", a + b + c / 3)\n',
             solution='a, b, c = 6, 7, 8\nprint("Average:", (a + b + c) / 3)', out="Average: 7.0", hints=["Division happens before addition.", "Add brackets."]),
        task("debugging", "Fix: splitting the bill", "Four friends share a bill of 10, but each pays only 2. Fix it:\n\n```\nEach pays: 2.5\n```",
             requirements=["Keep the variables."], constraints=ARI, starter='total = 10\npeople = 4\nprint("Each pays:", total // people)\n',
             solution='total = 10\npeople = 4\nprint("Each pays:", total / people)', out="Each pays: 2.5", hints=["// throws away the fraction.", "Use true division."]),
        task("real-world", "Pizza party", "Each pizza has `SLICES_PER_PIZZA = 8` slices. Ask for the number of guests and slices per guest, then print the slices needed, the pizzas to order (rounded up) and the slices left over:\n\n```\nGuests: 10\nSlices each: 3\nSlices needed: 30\nPizzas: 4\nLeft over: 2\n```",
             requirements=["Use the constant.", "Round up with `//`, no `import`."], constraints=ARI + INP, starter="SLICES_PER_PIZZA = 8\n", stdin="10\n3\n",
             solution='SLICES_PER_PIZZA = 8\nguests = int(input("Guests: "))\neach = int(input("Slices each: "))\nneeded = guests * each\npizzas = (needed + SLICES_PER_PIZZA - 1) // SLICES_PER_PIZZA\nprint("Slices needed:", needed)\nprint("Pizzas:", pizzas)\nprint("Left over:", pizzas * SLICES_PER_PIZZA - needed)',
             out="Guests: 10\nSlices each: 3\nSlices needed: 30\nPizzas: 4\nLeft over: 2", sample_lines=2,
             tests=[T("works for an exact fit", "run_program('8\\n2\\n')", "Guests: 8\nSlices each: 2\nSlices needed: 16\nPizzas: 2\nLeft over: 0", hidden=True),
                    T("uses the constant", "_SOURCE.count('SLICES_PER_PIZZA') >= 3", True, hidden=True)],
             hints=["needed = guests * each", "(needed + SLICES_PER_PIZZA - 1) // SLICES_PER_PIZZA"]),
    ],
    challenge=challenge("Easy", "How long did it take?",
        "Ask for a start and end time as hours and minutes on a 24-hour clock. Print how long it took in minutes and in hours and minutes. If the end is past midnight, `% 1440` (minutes in a day) still gives the right answer:\n\n```\nStart hour: 9\nStart minute: 45\nEnd hour: 13\nEnd minute: 10\nDuration: 205 min\nThat is 3 h 25 min\n```",
        requirements=["Use `%` so overnight times work.", "Use `//` and `%` to split the result."], constraints=ARI + INP, starter="", stdin="9\n45\n13\n10\n",
        solution='start = int(input("Start hour: ")) * 60 + int(input("Start minute: "))\nend = int(input("End hour: ")) * 60 + int(input("End minute: "))\nduration = (end - start) % 1440\nprint("Duration:", duration, "min")\nprint("That is", duration // 60, "h", duration % 60, "min")',
        out="Start hour: 9\nStart minute: 45\nEnd hour: 13\nEnd minute: 10\nDuration: 205 min\nThat is 3 h 25 min", sample_lines=2,
        tests=[T("works overnight", "run_program('22\\n30\\n1\\n15\\n')", "Start hour: 22\nStart minute: 30\nEnd hour: 1\nEnd minute: 15\nDuration: 165 min\nThat is 2 h 45 min", hidden=True)],
        hints=["Turn each time into minutes since midnight: hour * 60 + minute.", "(end - start) % 1440 is never negative."]),
)

L2 = lesson(
    title="Assignment operators",
    minutes=40,
    objectives=[
        "Use `=` and the augmented assignment operators `+= -= *= /= //= %= **=`.",
        "Explain that `x += 1` means `x = x + 1`.",
        "Use augmented assignment with text.",
        "Use chained assignment `a = b = 0`.",
        "Recognise the assignment expression (walrus) operator `:=`.",
    ],
    intro=P("""
        Programs keep updating values: a score goes up, lives go down, a total grows with every item, a balance earns interest.

        Writing `score = score + 10` works, but it says `score` twice. Python has a shorter way, `score += 10`, and a whole family of **assignment operators** like it.
    """),
    definition=P("""
        An **assignment operator** stores a value in a variable.

        - `=` is plain assignment: `x = 5`.
        - **Augmented assignment** operators combine an arithmetic operator with `=`: `x += 3` means `x = x + 3`.

        | Operator | Example | Same as |
        |---|---|---|
        | `+=` | `x += 3` | `x = x + 3` |
        | `-=` | `x -= 3` | `x = x - 3` |
        | `*=` | `x *= 3` | `x = x * 3` |
        | `/=` | `x /= 3` | `x = x / 3` |
        | `//=` | `x //= 3` | `x = x // 3` |
        | `%=` | `x %= 3` | `x = x % 3` |
        | `**=` | `x **= 3` | `x = x ** 3` |

        `:=` (the "walrus") assigns **inside** an expression and gives back the value.
    """),
    why=P("""
        - **Shorter, clearer updates.** `total += price` reads as "add price to total".
        - **Fewer typos.** The variable name appears once, so you can't update the wrong one by mistake.
        - **Counting and totals.** Every loop in Module 7 uses `+=` to count or add up.
        - **Common in real code.** You'll see augmented assignment in almost every Python program.
    """),
    how=P("""
        `x += 3` reads the current value of `x`, adds 3, and stores the result back in `x`. That means `x` must already exist: `count += 1` on a new name raises `NameError`.

        The result type follows the operator: `n /= 2` always makes `n` a float, just like `/`.

        Augmented assignment is a **statement**: you can't print it or use it inside another expression. The walrus operator `:=` is the exception: `print((n := 5) * 2)` stores 5 in `n` and prints 10. It's handy in conditions and loops (Modules 6 and 7); use it sparingly.

        Chained assignment `a = b = 0` gives both names the same value. Multiple assignment `a, b = 1, 2` (Module 2) gives them different values.
    """),
    syntax=dict(
        code=D('''
            score = 0          # plain assignment
            score += 10        # 10
            score -= 3         # 7
            score *= 2         # 14
            score //= 4        # 3
            score **= 2        # 9
            score %= 5         # 4
            score /= 2         # 2.0  (now a float)

            a = b = 0          # chained: both 0
            print((n := 6) * 2, n)   # 12 6  walrus
        '''),
        notes=[
            "No space inside the operator: `+=`, not `+ =`.",
            "The variable must already have a value.",
            "`/=` always makes a float.",
            "`+=` and `*=` also work on strings.",
        ],
    ),
    explanation=[
        dict(heading="Updating a variable", body=P("""
            Read `x += 3` as "increase x by 3". Python evaluates the right side first, combines it with the current value, then stores the result:

            ```
            lives = 3
            lives -= 1     # lives is now 2
            ```
        """)),
        dict(heading="All the arithmetic shortcuts", body=P("""
            Every arithmetic operator has an augmented form. They're especially useful for repeated changes:

            ```
            price = 80
            price *= 1.2      # add 20% tax
            price -= 5        # take off a voucher
            ```

            The right-hand side is worked out completely before the update: `x *= 2 + 3` multiplies x by 5.
        """)),
        dict(heading="With text", body=P("""
            `+=` joins text and `*=` repeats it:

            ```
            message = "Hi"
            message += ", Ana"     # "Hi, Ana"
            line = "-"
            line *= 10             # "----------"
            ```

            Strings are immutable, so this creates a new string and stores it in the variable.
        """)),
        dict(heading="Chained assignment", body=P("""
            `a = b = c = 0` sets all three names to 0 in one statement. It's useful for starting several counters. Changing one later (`a += 1`) doesn't change the others, because numbers can't be changed in place.
        """)),
        dict(heading="The walrus operator :=", body=P("""
            Added in Python 3.8, `name := value` assigns and returns the value in one step, so it can sit inside a bigger expression:

            ```
            print("Double:", (n := int(input("Number: "))) * 2)
            print("Square:", n ** 2)
            ```

            The brackets around `n := ...` are usually required. It shines in `if` and `while` conditions; elsewhere, a separate line is often clearer.
        """)),
    ],
    examples=[
        example("Keeping score", '''
            score = 0
            score += 10
            score += 5
            score -= 3
            print(score)
        ''', "12", [
            "Start at zero.",
            "Add 10.",
            "Add 5: 15.",
            "Take 3 away: 12.",
            "Show the final score.",
        ]),
        example("All the shortcuts", '''
            x = 10
            x *= 3
            x //= 4
            x **= 2
            x %= 10
            print(x)
        ''', "9", [
            "Start at 10.",
            "Times 3: 30.",
            "Floor-divide by 4: 7.",
            "Squared: 49.",
            "Remainder after dividing by 10: 9.",
            "Show the result.",
        ]),
        example("/= makes a float", '''
            n = 8
            n /= 2
            print(n, type(n).__name__)
        ''', "4.0 float", [
            "An int.",
            "Division always gives a float, so n becomes 4.0.",
            "The type changed to float.",
        ]),
        example("Text grows too", '''
            msg = "Hi"
            msg += "!"
            msg *= 3
            print(msg)
        ''', "Hi!Hi!Hi!", [
            "A short string.",
            "Join an exclamation mark.",
            "Repeat the whole text three times.",
            "Show it.",
        ]),
        example("Chained and walrus", '''
            a = b = 0
            a += 1
            print(a, b)
            print((total := 3 + 4) * 2, total)
        ''', "1 0\n14 7", [
            "Both names start at 0.",
            "Only a changes.",
            "b is still 0.",
            "total gets 7 inside the expression; the expression doubles it.",
        ]),
    ],
    applications=[
        dict(title="Games", body="Scores, lives, health and positions change every frame with `+=` and `-=`."),
        dict(title="Totals", body="Shopping baskets, invoices and reports add items to a running total with `+=`."),
        dict(title="Finance", body="Balances grow with `*= 1 + rate` each period."),
        dict(title="Building text", body="Reports and HTML pages are often built piece by piece with `+=`."),
    ],
    comparison=dict(
        title="Kinds of assignment",
        intro="All of them store values in names.",
        columns=["Form", "Example", "What it does"],
        rows=[
            ["Plain", "`x = 5`", "Stores a value"],
            ["Augmented", "`x += 5`", "Updates using the old value"],
            ["Multiple", "`a, b = 1, 2`", "Different values to several names"],
            ["Chained", "`a = b = 0`", "The same value to several names"],
            ["Walrus", "`(n := 5)`", "Stores inside an expression and returns the value"],
        ],
    ),
    mistakes=[
        mistake("Writing =+ instead of +=", '''
            score = 10
            score =+ 5    # score is 5!
        ''', '''
            score = 10
            score += 5    # 15
        ''', "`=+ 5` means \"assign +5\". The operator symbol comes before `=`."),
        mistake("Updating a variable that doesn't exist", '''
            count += 1
        ''', '''
            count = 0
            count += 1
        ''', "`+=` needs a starting value: NameError otherwise."),
        mistake("Mixing text and numbers", '''
            label = "Level "
            label += 3
        ''', '''
            label = "Level "
            label += str(3)
        ''', "`+=` follows the rules of `+`: text and numbers don't mix (TypeError)."),
        mistake("Using += inside print()", '''
            print(total += 5)
        ''', '''
            total += 5
            print(total)
        ''', "Augmented assignment is a statement, not a value: SyntaxError."),
    ],
    best=[
        "Use `x += 1` instead of `x = x + 1`.",
        "Give a variable a starting value before updating it.",
        "Remember `/=` turns the variable into a float.",
        "Use chained assignment only for simple starting values.",
        "Use `:=` only where it makes code clearer.",
    ],
    summary=[
        "`=` stores a value; `x op= y` means `x = x op y`.",
        "There's an augmented form for every arithmetic operator.",
        "`+=` and `*=` work on strings too.",
        "`a = b = 0` gives several names the same value.",
        "`:=` assigns inside an expression (Python 3.8+).",
    ],
    quiz=[
        choice("What does `x += 3` do?", ["Sets x to x + 3", "Sets x to 3", "Compares x with 3", "Sets x to +3"], 0,
               "Augmented assignment updates x using its old value.",
               whys={1: "That's x = 3.", 2: "Comparing uses ==.", 3: "That's x =+ 3, a common typo."}, topic="Updating a variable"),
        output('''
            x = 5
            x -= 2
            x *= 4
            print(x)
        ''', ["12", "18", "3"], 0, "5 - 2 is 3; 3 * 4 is 12.",
            whys={1: "The subtraction happens first.", 2: "x is multiplied by 4 afterwards."}, topic="All the arithmetic shortcuts"),
        output('''
            n = 7
            n //= 2
            print(n)
        ''', ["3", "3.5", "3.0"], 0, "//= floor-divides: 7 // 2 is 3.",
            whys={1: "// gives a whole number.", 2: "Two ints give an int."}, topic="All the arithmetic shortcuts"),
        output('''
            s = "ab"
            s *= 2
            print(s)
        ''', ["abab", "ab2", "An error"], 0, "*= repeats the text.",
            whys={1: "* repeats text; it doesn't join numbers.", 2: "Text times an int is allowed."}, topic="With text"),
        output('''
            a = b = 4
            a += 1
            print(a, b)
        ''', ["5 4", "5 5", "4 4"], 0, "Only a is updated.",
            whys={1: "Changing a doesn't change b.", 2: "a was increased by 1."}, topic="Chained assignment"),
        error('''
            count += 1
            print(count)
        ''', 0, "count has no value yet, so it can't be increased.", raises="NameError", topic="Updating a variable"),
        blanks("Complete the code so it prints `50`.", '''
            total = 10
            total ___ 5
            print(total)
        ''', ["*=", "+=", "**=", "-="], ["*="], "10 times 5 is 50.", expect="50", topic="All the arithmetic shortcuts"),
        match([["+=", "Add and store"], ["-=", "Subtract and store"], ["//=", "Floor-divide and store"], ["**=", "Raise to a power and store"]],
              prompt="Match each operator to what it does.", topic="All the arithmetic shortcuts"),
        arrange("Arrange the lines so the program prints `2`.", ["lives = 3", "lives -= 1", "print(lives)"],
                "Start with 3 lives, lose one, then print.", expect="2", topic="Updating a variable"),
        write("Set `points = 100`, double it with `*=` and print it.", "200", '''
            points = 100
            points *= 2
            print(points)
        ''', "points *= 2", topic="All the arithmetic shortcuts"),
    ],
    tasks=[
        task("easy", "Score keeper", "Start `score` at 0. Add 50, add 25, then take away 10, using `+=` and `-=`. Print:\n\n```\nScore: 65\n```",
             requirements=["Three augmented assignments."], constraints=ASG, starter="score = 0\n",
             solution='score = 0\nscore += 50\nscore += 25\nscore -= 10\nprint("Score:", score)', out="Score: 65",
             tests=[T("uses augmented assignment", AUG, 3, hidden=True), T("Python calculates", "_typed(65)", False, hidden=True)], hints=["score += 50", "score -= 10"]),
        task("easy", "Halve it", "With `n = 9`, halve it with `/=` and print it and its type name:\n\n```\n4.5 float\n```",
             requirements=["Use `/=`."], constraints=ASG, starter="n = 9\n",
             solution='n = 9\nn /= 2\nprint(n, type(n).__name__)', out="4.5 float", tests=[T("uses /=", "'/=' in _SOURCE", True, hidden=True)], hints=["n /= 2", "type(n).__name__"]),
        task("easy", "Shortcut chain", "Start with `x = 2`. Use `**=` to raise it to the power 5, `//=` to floor-divide by 3, then `%=` to take the remainder after dividing by 7. Print x after each step:\n\n```\n32\n10\n3\n```",
             requirements=["Use `**=`, `//=` and `%=`."], constraints=ASG, starter="x = 2\n",
             solution='x = 2\nx **= 5\nprint(x)\nx //= 3\nprint(x)\nx %= 7\nprint(x)', out="32\n10\n3",
             tests=[T("uses the operators", "all(op in _SOURCE for op in ('**=', '//=', '%='))", True, hidden=True)], hints=["x **= 5", "x %= 7"]),
        task("easy", "Laugh track", "With `word = \"ha\"`, use `*=` to repeat it 3 times and `+=` to add `!`:\n\n```\nhahaha!\n```",
             requirements=["Use `*=` and `+=`."], constraints=ASG, starter='word = "ha"\n',
             solution='word = "ha"\nword *= 3\nword += "!"\nprint(word)', out="hahaha!", tests=[T("uses augmented assignment", AUG, 2, hidden=True)], hints=["word *= 3", "word += \"!\""]),
        task("easy", "Three counters", "Start `a`, `b` and `c` at 0 with one chained assignment. Add 1 to `a` and 2 to `b`, then print all three:\n\n```\n1 2 0\n```",
             requirements=["One chained assignment."], constraints=ASG, starter="",
             solution='a = b = c = 0\na += 1\nb += 2\nprint(a, b, c)', out="1 2 0",
             tests=[T("chained assignment", "any(len(n.targets) == 3 for n in __import__('ast').walk(_tree()) if type(n).__name__ == 'Assign')", True, hidden=True)],
             hints=["a = b = c = 0", "a += 1"]),
        task("intermediate", "Savings jar", "Ask for a starting amount and a weekly saving (whole numbers). Add the saving four times with `+=`, printing the total each week:\n\n```\nStart: 20\nWeekly: 5\nWeek 1: 25\nWeek 2: 30\nWeek 3: 35\nWeek 4: 40\n```",
             requirements=["Use `+=` four times."], constraints=ASG + INP, starter="", stdin="20\n5\n",
             solution='total = int(input("Start: "))\nweekly = int(input("Weekly: "))\ntotal += weekly\nprint("Week 1:", total)\ntotal += weekly\nprint("Week 2:", total)\ntotal += weekly\nprint("Week 3:", total)\ntotal += weekly\nprint("Week 4:", total)',
             out="Start: 20\nWeekly: 5\nWeek 1: 25\nWeek 2: 30\nWeek 3: 35\nWeek 4: 40", sample_lines=2,
             tests=[T("works for 0 and 12", "run_program('0\\n12\\n')", "Start: 0\nWeekly: 12\nWeek 1: 12\nWeek 2: 24\nWeek 3: 36\nWeek 4: 48", hidden=True), T("uses +=", AUG + " >= 4", True, hidden=True)],
             hints=["total += weekly", "Repeat it after each print."]),
        task("intermediate", "Price changes", "Ask for a price. Raise it by 10% with `*=`, print it, then take off 5 with `-=` and print again, rounding to 2 decimals for display:\n\n```\nPrice: 50\nAfter rise: 55.0\nAfter discount: 50.0\n```",
             requirements=["Use `*=` and `-=`."], constraints=ASG + INP, starter="", stdin="50\n",
             solution='price = float(input("Price: "))\nprice *= 1.1\nprint("After rise:", round(price, 2))\nprice -= 5\nprint("After discount:", round(price, 2))', out="Price: 50\nAfter rise: 55.0\nAfter discount: 50.0",
             tests=[T("works for 20", "run_program('20\\n')", "Price: 20\nAfter rise: 22.0\nAfter discount: 17.0", hidden=True), T("uses augmented assignment", AUG + " >= 2", True, hidden=True)],
             hints=["price *= 1.1", "round(price, 2) only when printing."]),
        task("intermediate", "Swap", "Ask for two words, swap them with one multiple assignment, and print them again:\n\n```\nFirst: cat\nSecond: dog\nFirst: dog\nSecond: cat\n```",
             requirements=["Swap with `a, b = b, a`."], constraints=ASG + INP, starter="", stdin="cat\ndog\n",
             solution='first = input("First: ")\nsecond = input("Second: ")\nfirst, second = second, first\nprint("First:", first)\nprint("Second:", second)', out="First: cat\nSecond: dog\nFirst: dog\nSecond: cat", sample_lines=2,
             tests=[T("works for up and down", "run_program('up\\ndown\\n')", "First: up\nSecond: down\nFirst: down\nSecond: up", hidden=True)], hints=["first, second = second, first", "No third variable needed."]),
        task("intermediate", "Chopping digits", "Ask for a four-digit number. Use `//= 10` four times, printing the number after each step:\n\n```\nNumber: 2026\n202\n20\n2\n0\n```",
             requirements=["Use `//=`."], constraints=ASG + INP, starter="", stdin="2026\n",
             solution='n = int(input("Number: "))\nn //= 10\nprint(n)\nn //= 10\nprint(n)\nn //= 10\nprint(n)\nn //= 10\nprint(n)', out="Number: 2026\n202\n20\n2\n0",
             tests=[T("works for 9999", "run_program('9999\\n')", "Number: 9999\n999\n99\n9\n0", hidden=True), T("uses //=", "_SOURCE.count('//=')", 4, hidden=True)],
             hints=["n //= 10 removes the last digit.", "Print after each step."]),
        task("intermediate", "One variable, three units", "Ask for a length in metres. Reuse one variable: `*=` 100 to get centimetres, then `/=` 2.54 to get inches (round to 2 decimals when printing):\n\n```\nMetres: 2\nCentimetres: 200.0\nInches: 78.74\n```",
             requirements=["Use `*=` and `/=` on the same variable."], constraints=ASG + INP, starter="", stdin="2\n",
             solution='length = float(input("Metres: "))\nlength *= 100\nprint("Centimetres:", length)\nlength /= 2.54\nprint("Inches:", round(length, 2))', out="Metres: 2\nCentimetres: 200.0\nInches: 78.74",
             tests=[T("works for 1", "run_program('1\\n')", "Metres: 1\nCentimetres: 100.0\nInches: 39.37", hidden=True), T("uses *= and /=", "'*=' in _SOURCE and '/=' in _SOURCE", True, hidden=True)],
             hints=["length *= 100", "length /= 2.54"]),
        task("advanced", "Bank balance", "The balance starts at `100.0`. Ask for a deposit, a withdrawal and an interest rate in percent. Apply them in that order with `+=`, `-=` and `*=`, then print the balance rounded to 2 decimals:\n\n```\nDeposit: 50\nWithdrawal: 30\nInterest (%): 2\nBalance: 122.4\n```",
             requirements=["Use `+=`, `-=` and `*=`."], constraints=ASG + INP, starter="balance = 100.0\n", stdin="50\n30\n2\n",
             solution='balance = 100.0\nbalance += float(input("Deposit: "))\nbalance -= float(input("Withdrawal: "))\nbalance *= 1 + float(input("Interest (%): ")) / 100\nprint("Balance:", round(balance, 2))', out="Deposit: 50\nWithdrawal: 30\nInterest (%): 2\nBalance: 122.4", sample_lines=2,
             tests=[T("works for 25.5, 0, 1.5", "run_program('25.5\\n0\\n1.5\\n')", "Deposit: 25.5\nWithdrawal: 0\nInterest (%): 1.5\nBalance: 127.38", hidden=True), T("uses augmented assignment", AUG + " >= 3", True, hidden=True)],
             hints=["balance *= 1 + rate / 100", "Round only when printing."]),
        task("advanced", "Walrus input", "Ask for a number inside the first `print()` using `:=`, print it doubled, then print its square on the next line using the same variable:\n\n```\nNumber: 6\nDouble: 12\nSquare: 36\n```",
             requirements=["Use `:=` inside `print()`."], constraints=ASG + INP, starter="", stdin="6\n",
             solution='print("Double:", (n := int(input("Number: "))) * 2)\nprint("Square:", n ** 2)', out="Number: 6\nDouble: 12\nSquare: 36",
             tests=[T("works for -3", "run_program('-3\\n')", "Number: -3\nDouble: -6\nSquare: 9", hidden=True), T("uses :=", "_has('NamedExpr')", True, hidden=True)],
             hints=["(n := int(input(\"Number: \")))", "Then use n ** 2."]),
        task("advanced", "Reverse three digits", "Ask for a three-digit number and reverse it with maths only: repeat `rev = rev * 10 + n % 10` and `n //= 10` three times. Leading zeros disappear in the result:\n\n```\nNumber: 123\nReversed: 321\n```",
             requirements=["Use `//=` and `%`.", "No string indexes."], constraints=ASG + INP, starter="", stdin="123\n",
             solution='n = int(input("Number: "))\nrev = 0\nrev = rev * 10 + n % 10\nn //= 10\nrev = rev * 10 + n % 10\nn //= 10\nrev = rev * 10 + n % 10\nn //= 10\nprint("Reversed:", rev)', out="Number: 123\nReversed: 321",
             tests=[T("works for 470", "run_program('470\\n')", "Number: 470\nReversed: 74", hidden=True), T("works for 905", "run_program('905\\n')", "Number: 905\nReversed: 509", hidden=True),
                    T("no string indexes", "_has('Subscript')", False, hidden=True)],
             hints=["n % 10 is the last digit.", "n //= 10 removes it."]),
        task("debugging", "Fix: =+", "This prints `Score: 5` instead of `Score: 15`. Fix it:\n\n```\nScore: 15\n```",
             requirements=["Keep both lines that set `score`."], constraints=ASG, starter='score = 10\nscore =+ 5\nprint("Score:", score)\n',
             solution='score = 10\nscore += 5\nprint("Score:", score)', out="Score: 15", hints=["Look closely at =+.", "The operator comes before ="]),
        task("debugging", "Fix: joining a number", "This crashes with `TypeError`. Fix it (keep `+=`):\n\n```\nLevel 3\n```",
             requirements=["Keep `+=`."], constraints=ASG, starter='label = "Level "\nlevel = 3\nlabel += level\nprint(label)\n',
             solution='label = "Level "\nlevel = 3\nlabel += str(level)\nprint(label)', out="Level 3", hints=["Text and numbers don't mix.", "str(level)"]),
        task("real-world", "Shopping basket", "Ask for three prices and build the total with `+=`. Then take 10% off with `*=` and add `DELIVERY = 4.99` with `+=`. Round to 2 decimals when printing:\n\n```\nItem 1: 12.5\nItem 2: 7.5\nItem 3: 20\nSubtotal: 40.0\nAfter discount: 36.0\nTo pay: 40.99\n```",
             requirements=["Start `total = 0` and use `+=`, `*=`."], constraints=ASG + INP, starter="DELIVERY = 4.99\ntotal = 0\n", stdin="12.5\n7.5\n20\n",
             solution='DELIVERY = 4.99\ntotal = 0\ntotal += float(input("Item 1: "))\ntotal += float(input("Item 2: "))\ntotal += float(input("Item 3: "))\nprint("Subtotal:", round(total, 2))\ntotal *= 0.9\nprint("After discount:", round(total, 2))\ntotal += DELIVERY\nprint("To pay:", round(total, 2))',
             out="Item 1: 12.5\nItem 2: 7.5\nItem 3: 20\nSubtotal: 40.0\nAfter discount: 36.0\nTo pay: 40.99", sample_lines=2,
             tests=[T("works for three 10s", "run_program('10\\n10\\n10\\n')", "Item 1: 10\nItem 2: 10\nItem 3: 10\nSubtotal: 30.0\nAfter discount: 27.0\nTo pay: 31.99", hidden=True), T("uses augmented assignment", AUG + " >= 5", True, hidden=True)],
             hints=["total += float(input(...))", "total *= 0.9"]),
    ],
    challenge=challenge("Intermediate", "Game health",
        "A game character starts with `health = 100` (the maximum). Ask for a hit, a healing potion and a second hit. Apply them with `-=`, `+=` and `-=`, but after healing cap the health at 100 with `health = min(health, 100)`:\n\n```\nHit: 30\nPotion: 50\nHit: 45\nHealth: 55 / 100\n```",
        requirements=["Use `-=` and `+=`.", "Cap with `min()`."], constraints=ASG + INP + ["`min(a, b)` gives the smaller value."], starter="health = 100\n", stdin="30\n50\n45\n",
        solution='health = 100\nhealth -= int(input("Hit: "))\nhealth += int(input("Potion: "))\nhealth = min(health, 100)\nhealth -= int(input("Hit: "))\nprint("Health:", health, "/ 100")',
        out="Hit: 30\nPotion: 50\nHit: 45\nHealth: 55 / 100", sample_lines=2,
        tests=[T("works for a small potion", "run_program('10\\n5\\n20\\n')", "Hit: 10\nPotion: 5\nHit: 20\nHealth: 75 / 100", hidden=True), T("uses min", "_calls('min')", 1, hidden=True)],
        hints=["health -= int(input(\"Hit: \"))", "health = min(health, 100) after the potion."]),
)

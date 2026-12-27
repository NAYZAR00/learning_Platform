"""Module 03, lessons 1-2: Integer and Float."""
from lib import *

INT = ["Use what Modules 1-2 taught plus integers: `+ - * / // % **`, `abs()`, `divmod()`, `bin()`, `hex()`, `int()` and `type()`.",
       "Spelling, spaces and capital letters in the output must match exactly."]
FLT = ["Use what Modules 1-2 taught plus floats: maths, `round()`, `float()`, `int()`, `abs()`, `math` and `type()`.",
       "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]

L1 = lesson(
    title="Integer",
    minutes=45,
    objectives=[
        "Recognise integers (`int`) and write them, including with `_` separators.",
        "Use the integer operators `+ - * // % **` and know which ones give an `int`.",
        "Explain that Python integers have no size limit.",
        "Write integers in binary, octal and hexadecimal, and convert with `bin()`, `oct()` and `hex()`.",
        "Use `abs()` and `divmod()` with integers.",
    ],
    intro=P("""
        Counting is the oldest job computers do: players in a game, items in a basket, seconds on a timer, pixels on a screen. All of these are **whole numbers**, and in Python whole numbers have their own type: `int`, short for integer.

        You've used integers since your first program. In this lesson you'll find out exactly how they behave: which operations keep a result whole, why `7 / 2` isn't an integer, and how Python can work with numbers far bigger than a calculator can show.
    """),
    definition=P("""
        An **integer** is a whole number with no fractional part: positive, negative or zero. Python's integer type is called `int`.

        - Examples: `0`, `42`, `-7`, `1_000_000`.
        - `type(42)` is `<class 'int'>`.
        - Python integers have **arbitrary precision**: they can be as large as your computer's memory allows.
        - Underscores can separate digits for readability: `1_000_000` is the same as `1000000`.
    """),
    why=P("""
        - **Counting and indexing.** Loop counters, list positions and quantities are integers.
        - **Exact results.** Integer arithmetic is always exact, with no rounding errors, which matters for money in cents, IDs and scores.
        - **Big numbers.** Cryptography and scientific code rely on Python's unlimited integers.
        - **Computer basics.** Binary and hexadecimal integers appear in colours (`0xFF8800`), file permissions and networking.
    """),
    how=P("""
        Integer operations follow these rules:

        - `+`, `-`, `*` and `**` (with a non-negative power) on two integers give an integer.
        - `//` (floor division) gives the whole-number part of a division, rounded **down**: `7 // 2` is `3`, `-7 // 2` is `-4`.
        - `%` (modulo) gives the remainder: `7 % 2` is `1`. Together, `a == (a // b) * b + a % b`.
        - `/` (true division) **always** gives a float, even when it divides exactly: `6 / 2` is `3.0`.
        - Dividing by zero with `/`, `//` or `%` raises `ZeroDivisionError`.

        Because integers can grow without limit, `2 ** 100` gives the exact 31-digit answer instead of an overflow.
    """),
    syntax=dict(
        code=D('''
            players = 4                 # an int
            population = 8_100_000_000  # underscores for readability
            temperature = -12           # negative

            print(7 // 2, 7 % 2)        # 3 1   floor division, remainder
            print(7 / 2)                # 3.5   / always gives a float
            print(2 ** 10)              # 1024  power

            print(0b1010, 0o17, 0xFF)   # 10 15 255  binary, octal, hex
            print(bin(10), hex(255))    # 0b1010 0xff
        '''),
        notes=[
            "No decimal point means an `int`; with one, it's a `float`.",
            "`//` and `%` keep integers whole; `/` turns the result into a float.",
            "`_` between digits is ignored by Python.",
            "Leading zeros aren't allowed in normal integers: `007` is a SyntaxError.",
        ],
    ),
    explanation=[
        dict(heading="Writing integers", body=P("""
            An integer is a sequence of digits, optionally with a minus sign. Python ignores single underscores between digits, so `1_000_000` is a million and easy to read.

            Leading zeros are not allowed (`007` is a SyntaxError) because in older Python they meant octal. Use `7`, or `0o7` if you really mean octal.
        """)),
        dict(heading="Floor division and remainder", body=P("""
            `//` divides and rounds **down** to the nearest whole number; `%` gives what's left over. They are a pair: 17 sweets shared by 5 children is `17 // 5 = 3` each, with `17 % 5 = 2` left over. `divmod(17, 5)` gives both at once.

            "Rounds down" means towards negative infinity, so `-17 // 5` is `-4`, not `-3`.
        """)),
        dict(heading="True division gives a float", body=P("""
            `/` always returns a float: `10 / 2` is `5.0`, not `5`. If you need a whole-number result, use `//`. This rule makes division predictable: you always know the type you'll get.
        """)),
        dict(heading="Unlimited size", body=P("""
            Many languages limit integers to 64 bits (about 9.2 × 10¹⁸) and overflow silently past that. Python grows integers as needed: `2 ** 200` and `factorial(50)` are exact.

            The only practical limit: converting enormous integers to text is restricted to 4300 digits by default, to protect programs from very slow conversions.
        """)),
        dict(heading="Other bases", body=P("""
            Computers store numbers in binary. Python lets you write integers in other bases:

            - Binary (base 2): `0b1010` is 10.
            - Octal (base 8): `0o17` is 15.
            - Hexadecimal (base 16): `0xFF` is 255.

            `bin()`, `oct()` and `hex()` go the other way, giving text such as `'0b1010'`. They're still the same integers; only the way they're written differs.
        """)),
    ],
    examples=[
        example("Whole numbers and their type", '''
            lives = 3
            debt = -250
            print(lives + debt)
            print(type(lives))
        ''', "-247\n<class 'int'>", [
            "A positive integer.",
            "A negative integer.",
            "Adding two integers gives an integer: 3 + (-250).",
            "`type()` confirms the type: int.",
        ]),
        example("Floor division and remainder", '''
            sweets = 17
            children = 5
            print("Each gets", sweets // children)
            print("Left over:", sweets % children)
        ''', "Each gets 3\nLeft over: 2", [
            "17 sweets to share.",
            "Among 5 children.",
            "`//` gives the whole number each child gets: 3.",
            "`%` gives the remainder: 2.",
        ]),
        example("Division always makes a float", '''
            print(10 / 2)
            print(10 // 2)
            print(type(10 / 2))
        ''', "5.0\n5\n<class 'float'>", [
            "True division gives 5.0, even though 10 divides exactly.",
            "Floor division keeps an int: 5.",
            "The type of the first result is float.",
        ]),
        example("Huge numbers, exact answers", '''
            big = 2 ** 100
            print(big)
            print(len(str(big)), "digits")
        ''', "1267650600228229401496703205376\n31 digits", [
            "2 to the power 100: far beyond 64 bits.",
            "Python prints every digit exactly.",
            "Turning it into text and counting characters: 31 digits.",
        ]),
        example("Binary and hexadecimal", '''
            print(0b1010)
            print(0xFF)
            print(bin(10))
            print(hex(255))
        ''', "10\n255\n0b1010\n0xff", [
            "A binary literal: 8 + 2 = 10.",
            "A hexadecimal literal: 15 × 16 + 15 = 255.",
            "`bin()` writes 10 in binary, as text.",
            "`hex()` writes 255 in hexadecimal, as text.",
        ]),
    ],
    applications=[
        dict(title="Counting and inventory", body="Shops track stock as integers, and `//` and `%` split items into full boxes and leftovers."),
        dict(title="Money in cents", body="Payment systems often store amounts as integers of cents to avoid rounding errors."),
        dict(title="Colours and graphics", body="Colours are written as hexadecimal integers like `0xFF8800`; screen positions are integer pixels."),
        dict(title="Cryptography", body="Encryption such as RSA works with integers hundreds of digits long, which Python handles natively."),
    ],
    comparison=dict(
        title="Integer operators",
        intro="What each operator gives for two integers.",
        columns=["Operator", "Example", "Result", "Result type"],
        rows=[
            ["`+` `-` `*`", "`7 * 3`", "21", "`int`"],
            ["`/`", "`7 / 2`", "3.5", "`float` (always)"],
            ["`//`", "`7 // 2`", "3", "`int`"],
            ["`%`", "`7 % 2`", "1", "`int`"],
            ["`**`", "`2 ** 5`", "32", "`int` (with a non-negative power)"],
            ["`**`", "`2 ** -1`", "0.5", "`float` (negative power)"],
        ],
    ),
    mistakes=[
        mistake("Expecting / to give an int", '''
            pages = 10 / 2
            print(pages)   # 5.0
        ''', '''
            pages = 10 // 2
            print(pages)   # 5
        ''', "`/` always gives a float. Use `//` when you want a whole number."),
        mistake("Leading zeros", '''
            code = 007
        ''', '''
            code = 7
        ''', "`007` is a SyntaxError. If you need the zeros for display, store the code as text: `\"007\"`."),
        mistake("Commas as thousands separators", '''
            salary = 45,000
            print(salary)   # (45, 0)
        ''', '''
            salary = 45_000
            print(salary)   # 45000
        ''', "A comma makes two values (a tuple). Use underscores for readability."),
        mistake("Dividing by zero", '''
            print(10 // 0)
        ''', '''
            divisor = 2
            print(10 // divisor)
        ''', "Any division by zero raises `ZeroDivisionError`. Make sure the divisor can't be 0 (Module 6 shows how to check)."),
    ],
    best=[
        "Use `//` and `%` for whole-number division; use `/` only when you want decimals.",
        "Write big numbers with underscores: `1_000_000`.",
        "Keep money as integer cents when exact totals matter.",
        "Use `divmod()` when you need both the quotient and the remainder.",
        "Remember `-7 // 2` is `-4`: floor division rounds down.",
    ],
    summary=[
        "`int` is Python's type for whole numbers, with no size limit.",
        "`+ - * // % **` on integers give integers; `/` always gives a float.",
        "`//` rounds down; `%` gives the remainder.",
        "Underscores make long integers readable.",
        "`0b`, `0o` and `0x` write integers in binary, octal and hexadecimal; `bin()`, `oct()` and `hex()` show them.",
    ],
    quiz=[
        choice("Which of these is an integer?", ["-15", "15.0", '"15"', "1.5e1"], 0,
               "Integers are whole numbers written without a decimal point.",
               whys={1: "The decimal point makes it a float.", 2: "Quotes make it text.", 3: "Scientific notation always makes a float."}, topic="Writing integers"),
        output('''
            print(17 // 5, 17 % 5)
        ''', ["3 2", "3.4 2", "2 3"], 0, "17 // 5 is 3 and the remainder 17 % 5 is 2.",
            whys={1: "// gives a whole number.", 2: "The quotient is printed first."}, topic="Floor division and remainder"),
        output('''
            print(8 / 4)
        ''', ["2.0", "2", "0.5"], 0, "/ always gives a float.",
            whys={1: "That would be 8 // 4.", 2: "8 divided by 4 is 2."}, topic="True division"),
        output('''
            print(-7 // 2)
        ''', ["-4", "-3", "-3.5"], 0, "// rounds down, towards negative infinity: -3.5 becomes -4.",
            whys={1: "Rounding down from -3.5 gives -4, not -3.", 2: "// never gives a decimal for integers."}, topic="Floor division and remainder"),
        error('''
            total = 100
            people = 0
            print(total // people)
        ''', 2, "Line 3 divides by zero: ZeroDivisionError.", raises="ZeroDivisionError", topic="Floor division and remainder"),
        blanks("Complete the code so it prints `1000000`.", '''
            n = 1___000___000
            print(n)
        ''', ["_", "_", ",", "."], ["_", "_"], "Underscores between digits are ignored.", expect="1000000", topic="Writing integers"),
        choice("What does `hex(255)` give?", ["'0xff'", "255", "'0b11111111'", "'ff'"], 0,
               "hex() returns text starting with 0x.",
               whys={1: "hex() returns text, not the number.", 2: "That's bin(255).", 3: "hex() includes the 0x prefix."}, topic="Other bases"),
        match([["//", "Floor division"], ["%", "Remainder"], ["**", "Power"], ["/", "True division (gives a float)"]],
              prompt="Match each operator to what it does.", topic="Integer operators"),
        arrange("Arrange the lines so the program prints `3 h 20 min`.", ["minutes = 200", "hours = minutes // 60", "rest = minutes % 60", 'print(hours, "h", rest, "min")'],
                "Calculate hours and leftover minutes, then print.", expect="3 h 20 min", topic="Floor division and remainder"),
        write("Print `2` to the power `20` using `**`.", "1048576", '''
            print(2 ** 20)
        ''', "print(2 ** 20)", topic="Integer operators"),
    ],
    tasks=[
        task("easy", "Share the sweets", "29 sweets are shared equally among 6 children. Print how many each child gets and how many are left:\n\n```\nEach child: 4\nLeft over: 5\n```",
             requirements=["Use `//` and `%`."], constraints=INT, starter="sweets = 29\nchildren = 6\n",
             solution='sweets = 29\nchildren = 6\nprint("Each child:", sweets // children)\nprint("Left over:", sweets % children)', out="Each child: 4\nLeft over: 5",
             tests=[T("Python calculates", "_typed(4, 5)", False, hidden=True)], hints=["sweets // children", "sweets % children"]),
        task("easy", "Is it an int?", "Print the type of `42`, of `42 / 1` and of `42 // 1`:\n\n```\n<class 'int'>\n<class 'float'>\n<class 'int'>\n```",
             requirements=["Three `type()` calls."], constraints=INT, starter="",
             solution='print(type(42))\nprint(type(42 / 1))\nprint(type(42 // 1))', out="<class 'int'>\n<class 'float'>\n<class 'int'>",
             tests=[T("three type() calls", "_calls('type')", 3, hidden=True)], hints=["print(type(42))", "/ always gives a float."]),
        task("easy", "Readable millions", "Store the world population, 8 100 000 000, in `population` using underscores, then print it and half of it with `//`:\n\n```\n8100000000\n4050000000\n```",
             requirements=["Write the number with underscores.", "Use `//`."], constraints=INT, starter="",
             solution='population = 8_100_000_000\nprint(population)\nprint(population // 2)', out="8100000000\n4050000000",
             tests=[T("uses underscores", "'_000' in _SOURCE", True), T("Python halves it", "_typed(4050000000)", False, hidden=True)], hints=["8_100_000_000", "population // 2"]),
        task("easy", "Powers of two", "Print 2 to the power 8, 16 and 32, one per line:\n\n```\n256\n65536\n4294967296\n```",
             requirements=["Use `**`."], constraints=INT, starter="",
             solution='print(2 ** 8)\nprint(2 ** 16)\nprint(2 ** 32)', out="256\n65536\n4294967296",
             tests=[T("Python calculates", "_typed(256, 65536, 4294967296)", False, hidden=True)], hints=["2 ** 8", "Python integers don't overflow."]),
        task("easy", "Distance apart", "Two lifts are on floors 3 and -2. Use `abs()` to print how many floors apart they are:\n\n```\nFloors apart: 5\n```",
             requirements=["Use `abs()`."], constraints=INT, starter="lift_a = 3\nlift_b = -2\n",
             solution='lift_a = 3\nlift_b = -2\nprint("Floors apart:", abs(lift_a - lift_b))', out="Floors apart: 5",
             tests=[T("uses abs()", "_calls('abs')", 1), T("works the other way round", "abs(-2 - 3)", 5, hidden=True)], hints=["abs() removes the minus sign.", "abs(lift_a - lift_b)"]),
        task("intermediate", "Egg boxes", "A farm collected 500 eggs. Boxes hold 12. Use `divmod()` to print the full boxes and the loose eggs:\n\n```\nFull boxes: 41\nLoose eggs: 8\n```",
             requirements=["Use `divmod()` with multiple assignment."], constraints=INT, starter="eggs = 500\n",
             solution='eggs = 500\nboxes, loose = divmod(eggs, 12)\nprint("Full boxes:", boxes)\nprint("Loose eggs:", loose)', out="Full boxes: 41\nLoose eggs: 8",
             tests=[T("uses divmod", "_calls('divmod')", 1), T("Python calculates", "_typed(41, 8)", False, hidden=True)], hints=["boxes, loose = divmod(eggs, 12)", "Print each value with its label."]),
        task("intermediate", "Last digit, other digits", "For `n = 4096`, print its last digit with `% 10` and the number without its last digit with `// 10`:\n\n```\nLast digit: 6\nThe rest: 409\n```",
             requirements=["Use `% 10` and `// 10`."], constraints=INT, starter="n = 4096\n",
             solution='n = 4096\nprint("Last digit:", n % 10)\nprint("The rest:", n // 10)', out="Last digit: 6\nThe rest: 409",
             tests=[T("Python calculates", "_typed(6, 409)", False, hidden=True)], hints=["n % 10 is the last digit.", "n // 10 drops it."]),
        task("intermediate", "Number bases", "Print the number 202 in binary, octal and hexadecimal:\n\n```\n0b11001010\n0o312\n0xca\n```",
             requirements=["Use `bin()`, `oct()` and `hex()`."], constraints=INT, starter="n = 202\n",
             solution='n = 202\nprint(bin(n))\nprint(oct(n))\nprint(hex(n))', out="0b11001010\n0o312\n0xca",
             tests=[T("uses the three functions", "_calls('bin') + _calls('oct') + _calls('hex')", 3, hidden=True)], hints=["bin(n)", "oct() and hex() work the same way."]),
        task("intermediate", "Literal colours", "Write the colour orange's red, green and blue values as hexadecimal literals `0xFF`, `0xA5` and `0x00`, and print them as ordinary integers:\n\n```\nRed: 255\nGreen: 165\nBlue: 0\n```",
             requirements=["Use hexadecimal literals."], constraints=INT, starter="",
             solution='red, green, blue = 0xFF, 0xA5, 0x00\nprint("Red:", red)\nprint("Green:", green)\nprint("Blue:", blue)', out="Red: 255\nGreen: 165\nBlue: 0",
             tests=[T("hex literals", "_SOURCE.lower().count('0x') >= 3", True)], hints=["0xFF is 255.", "Print the variables."]),
        task("intermediate", "Whole weeks", "Ask how many days are left until a holiday and print it in weeks and days:\n\n```\nDays: 45\n6 weeks and 3 days\n```",
             requirements=["Convert the input with `int()`.", "Use `//` and `%`."], constraints=INT + INP, starter="", stdin="45\n",
             solution='days = int(input("Days: "))\nprint(days // 7, "weeks and", days % 7, "days")', out="Days: 45\n6 weeks and 3 days",
             tests=[T("works for 14", "run_program('14\\n')", "Days: 14\n2 weeks and 0 days", hidden=True), T("works for 100", "run_program('100\\n')", "Days: 100\n14 weeks and 2 days", hidden=True)],
             hints=["days // 7", "days % 7"]),
        task("advanced", "Digit sum", "For any three-digit number typed in, print the sum of its digits using only `//` and `%`:\n\n```\nNumber: 472\nDigit sum: 13\n```",
             requirements=["Convert with `int()`.", "Get each digit with `//` and `%`."], constraints=INT + INP, starter="", stdin="472\n",
             solution='n = int(input("Number: "))\nhundreds = n // 100\ntens = n // 10 % 10\nones = n % 10\nprint("Digit sum:", hundreds + tens + ones)', out="Number: 472\nDigit sum: 13",
             tests=[T("works for 999", "run_program('999\\n')", "Number: 999\nDigit sum: 27", hidden=True), T("works for 105", "run_program('105\\n')", "Number: 105\nDigit sum: 6", hidden=True)],
             hints=["n // 100 is the hundreds digit.", "n // 10 % 10 is the tens digit."]),
        task("advanced", "How many digits?", "Python integers have no size limit. Print how many digits `3 ** 1000` has (turn it into text with `str()` and count with `len()`), and its last digit:\n\n```\nDigits: 478\nLast digit: 1\n```",
             requirements=["Use `str()` and `len()`.", "The last digit with `%`."], constraints=INT, starter="",
             solution='big = 3 ** 1000\nprint("Digits:", len(str(big)))\nprint("Last digit:", big % 10)', out="Digits: 478\nLast digit: 1",
             tests=[T("Python calculates", "_typed(478)", False, hidden=True)], hints=["len(str(big))", "big % 10"]),
        task("advanced", "Seconds to clock time", "Ask for a number of seconds since midnight and print the clock time as hours, minutes and seconds, using `divmod()` twice:\n\n```\nSeconds: 45296\n12 h 34 min 56 s\n```",
             requirements=["Two `divmod()` calls."], constraints=INT + INP, starter="", stdin="45296\n",
             solution='seconds = int(input("Seconds: "))\nhours, rest = divmod(seconds, 3600)\nminutes, secs = divmod(rest, 60)\nprint(hours, "h", minutes, "min", secs, "s")', out="Seconds: 45296\n12 h 34 min 56 s",
             tests=[T("works for 3661", "run_program('3661\\n')", "Seconds: 3661\n1 h 1 min 1 s", hidden=True), T("two divmod calls", "_calls('divmod')", 2, hidden=True)],
             hints=["An hour has 3600 seconds.", "divmod(rest, 60) splits the rest."]),
        task("debugging", "Fix: the float page count", "A book has 300 pages and you read 25 a day. This prints `Days: 12.0`, but it should print a whole number. Fix it:\n\n```\nDays: 12\n```",
             requirements=["Keep the calculation from the variables."], constraints=INT, starter='pages = 300\nper_day = 25\nprint("Days:", pages / per_day)\n',
             solution='pages = 300\nper_day = 25\nprint("Days:", pages // per_day)', out="Days: 12", hints=["/ always gives a float.", "Use //."]),
        task("debugging", "Fix: the comma", "This program prints `(1, 500)` instead of the price. Fix the number so it prints:\n\n```\nPrice: 1500\nWith delivery: 1520\n```",
             requirements=["Keep the readable separator, the Python way."], constraints=INT, starter='price = 1,500\nprint("Price:", price)\nprint("With delivery:", price + 20)\n',
             solution='price = 1_500\nprint("Price:", price)\nprint("With delivery:", price + 20)', out="Price: 1500\nWith delivery: 1520",
             tests=[T("uses an underscore", "'1_500' in _SOURCE", True, hidden=True)], hints=["A comma makes two values.", "Use an underscore: 1_500."]),
        task("real-world", "Parking ticket", "A car park charges 2 per started hour. Ask for the minutes parked and print the hours charged and the price. Started hours round **up**: 61 minutes is 2 hours. (Tip: `-(-minutes // 60)` rounds up using floor division.)\n\n```\nMinutes parked: 135\nHours charged: 3\nPrice: 6\n```",
             requirements=["A constant `PRICE_PER_HOUR = 2`.", "Only integer maths."], constraints=INT + INP, starter="", stdin="135\n",
             solution='PRICE_PER_HOUR = 2\nminutes = int(input("Minutes parked: "))\nhours = -(-minutes // 60)\nprint("Hours charged:", hours)\nprint("Price:", hours * PRICE_PER_HOUR)',
             out="Minutes parked: 135\nHours charged: 3\nPrice: 6",
             tests=[T("works for exactly 60", "run_program('60\\n')", "Minutes parked: 60\nHours charged: 1\nPrice: 2", hidden=True),
                    T("works for 61", "run_program('61\\n')", "Minutes parked: 61\nHours charged: 2\nPrice: 4", hidden=True),
                    T("no floats", "'/ ' in _SOURCE.replace('//', '')", False, hidden=True)],
             hints=["-(-135 // 60) is 3.", "Price = hours * PRICE_PER_HOUR"]),
    ],
    challenge=challenge("Intermediate", "Change machine",
        "Ask for an amount in cents and print the fewest coins of 50, 20, 10, 5, 2 and 1 cent, using `divmod()` (or `//` and `%`) step by step:\n\n```\nCents: 88\n50c: 1\n20c: 1\n10c: 1\n5c: 1\n2c: 1\n1c: 1\n```",
        requirements=["Integer maths only.", "Six lines of coins after the prompt."], constraints=INT + INP, starter="", stdin="88\n",
        solution='cents = int(input("Cents: "))\nfifties, cents = divmod(cents, 50)\ntwenties, cents = divmod(cents, 20)\ntens, cents = divmod(cents, 10)\nfives, cents = divmod(cents, 5)\ntwos, ones = divmod(cents, 2)\nprint("50c:", fifties)\nprint("20c:", twenties)\nprint("10c:", tens)\nprint("5c:", fives)\nprint("2c:", twos)\nprint("1c:", ones)',
        out="Cents: 88\n50c: 1\n20c: 1\n10c: 1\n5c: 1\n2c: 1\n1c: 1", sample_lines=2,
        tests=[T("works for 199", "run_program('199\\n')", "Cents: 199\n50c: 3\n20c: 2\n10c: 0\n5c: 1\n2c: 2\n1c: 0", hidden=True),
               T("works for 7", "run_program('7\\n')", "Cents: 7\n50c: 0\n20c: 0\n10c: 0\n5c: 1\n2c: 1\n1c: 0", hidden=True)],
        hints=["fifties, cents = divmod(cents, 50)", "Keep reusing the remainder for the next coin."]),
)

L2 = lesson(
    title="Float",
    minutes=45,
    objectives=[
        "Recognise floats and write them, including in scientific notation.",
        "Explain why `0.1 + 0.2` isn't exactly `0.3`, and handle it with `round()` and `math.isclose()`.",
        "Round, truncate and floor floats with `round()`, `int()`, `math.floor()` and `math.ceil()`.",
        "Know the special values `inf` and `nan`.",
        "Choose between `int` and `float` for a value.",
    ],
    intro=P("""
        Not everything comes in whole numbers. A price is 4.99, a temperature is 21.5 °C, a running time is 9.58 seconds. For these, Python has a second number type: `float`, short for **floating-point number**.

        Floats are powerful, but they hold a surprise that catches every programmer once: `0.1 + 0.2` isn't exactly `0.3`. In this lesson you'll learn why, and the simple habits that keep it from causing bugs.
    """),
    definition=P("""
        A **float** is a number with a fractional part, stored in binary floating-point. Python's type is `float`.

        - Examples: `3.14`, `-0.5`, `2.0`, `1.5e3` (scientific notation for 1500.0).
        - Any number written with a decimal point or an `e` is a float: `2.0` is a float, `2` is an int.
        - Floats are **approximations**: they keep about 15–17 significant digits.
        - Special values: `float("inf")` (infinity) and `float("nan")` ("not a number").
    """),
    why=P("""
        - **Measurements.** Heights, weights, distances and temperatures rarely come out whole.
        - **Maths and science.** Square roots, averages, percentages and trigonometry produce fractions.
        - **Data and AI.** Machine-learning models are built from millions of floats.
        - **Avoiding bugs.** Knowing that floats are approximate saves you from comparisons that mysteriously fail.
    """),
    how=P("""
        Computers store floats in binary, using 64 bits (the IEEE 754 standard). Just as 1/3 can't be written exactly in decimal (0.333…), many decimal fractions such as 0.1 can't be written exactly in binary. Python stores the closest possible value.

        Usually Python hides this by printing the shortest form that round-trips (`0.1` prints as `0.1`). But errors can show up after arithmetic: `0.1 + 0.2` gives `0.30000000000000004`.

        Mixing types: an operation between an `int` and a `float` gives a `float` (`2 + 0.5` is `2.5`), and `/` always gives a float.
    """),
    syntax=dict(
        code=D('''
            price = 4.99                  # a float
            whole = 2.0                   # still a float
            distance = 1.5e3              # scientific notation: 1500.0
            tiny = 2.5e-4                 # 0.00025

            print(0.1 + 0.2)              # 0.30000000000000004
            print(round(0.1 + 0.2, 2))    # 0.3
            print(round(3.14159, 2))      # 3.14

            import math
            print(math.isclose(0.1 + 0.2, 0.3))   # True
        '''),
        notes=[
            "A decimal point or an `e` makes a float.",
            "`round(x, n)` rounds to n decimals; `round(x)` gives an int.",
            "Compare floats with `math.isclose()`, not exact equality.",
            "`int(x)` cuts off the decimals (towards zero); it doesn't round.",
        ],
    ),
    explanation=[
        dict(heading="Writing floats", body=P("""
            Write a float with a decimal point: `3.5`, `0.25`, `.5` (allowed, but `0.5` is clearer), or `10.` (also allowed, but write `10.0`).

            Scientific notation writes very large or small numbers: `6.02e23` is 6.02 × 10²³ and `1e-9` is 0.000000001. Python prints big or tiny floats this way automatically: `print(1e20 * 1000)` shows `1e+23`.
        """)),
        dict(heading="Why 0.1 + 0.2 isn't 0.3", body=P("""
            0.1 in binary is a repeating fraction (0.0001100110011…), so the stored value is very slightly off. Adding two such values adds their tiny errors, and the result prints as `0.30000000000000004`.

            This isn't a Python bug: every language using standard floats does the same. The fixes:

            - Round when you **show** a result: `round(total, 2)`.
            - Compare with a tolerance: `math.isclose(a, b)`.
            - For money that must be exact, use integer cents or the `decimal` module.
        """)),
        dict(heading="Rounding, truncating and flooring", body=P("""
            - `round(2.675, 2)` rounds to 2 decimals. Because of binary storage it gives `2.67`, not 2.68: the stored value is slightly below 2.675.
            - `round(2.5)` gives `2` and `round(3.5)` gives `4`: Python rounds halves to the nearest **even** number ("banker's rounding"), which avoids bias over many roundings.
            - `int(3.9)` is `3` and `int(-3.9)` is `-3`: it cuts off the decimals, towards zero.
            - `math.floor(-3.2)` is `-4` (down) and `math.ceil(3.2)` is `4` (up).
        """)),
        dict(heading="Special values", body=P("""
            `float("inf")` is bigger than any number, and `-float("inf")` smaller than any. They're handy as starting values when looking for a minimum or maximum. `math.inf` is the same value.

            `float("nan")` means "not a number", the result of undefined maths such as `inf - inf`. Strangely, `nan` isn't equal to anything, not even itself; check with `math.isnan(x)`.
        """)),
        dict(heading="int or float?", body=P("""
            Use `int` for things you count (people, items, clicks) and `float` for things you measure (length, weight, time, percentages). If you divide, expect a float. When both appear in a calculation, the result is a float.
        """)),
    ],
    examples=[
        example("Floats and their type", '''
            price = 4.99
            whole = 2.0
            print(price * 2)
            print(type(whole))
        ''', "9.98\n<class 'float'>", [
            "A price with decimals.",
            "2.0 has a decimal point, so it's a float, not an int.",
            "Float arithmetic: 9.98.",
            "The type is float.",
        ]),
        example("Scientific notation", '''
            light_speed = 3e8
            atom = 1e-10
            print(light_speed)
            print(atom)
        ''', "300000000.0\n1e-10", [
            "3 × 10⁸ metres per second, written with e.",
            "10⁻¹⁰ metres, about the size of an atom.",
            "Printed in full: 300000000.0.",
            "Very small floats are printed in scientific notation: 1e-10.",
        ]),
        example("The 0.1 + 0.2 surprise", '''
            total = 0.1 + 0.2
            print(total)
            print(round(total, 2))
        ''', "0.30000000000000004\n0.3", [
            "0.1 and 0.2 can't be stored exactly in binary.",
            "The tiny error shows up after adding.",
            "Rounding for display hides it: 0.3.",
        ]),
        example("Comparing floats safely", '''
            import math
            total = 0.1 + 0.2
            print(total == 0.3)
            print(math.isclose(total, 0.3))
        ''', "False\nTrue", [
            "isclose() lives in the math module.",
            "The slightly-off sum.",
            "Exact comparison fails because of the tiny error.",
            "isclose() allows a tiny tolerance, so it says True.",
        ]),
        example("Rounding versus cutting off", '''
            import math
            x = -2.7
            print(round(x), int(x))
            print(math.floor(x), math.ceil(x))
        ''', "-3 -2\n-3 -2", [
            "floor() and ceil() come from math.",
            "A negative number shows the differences clearly.",
            "round() goes to the nearest whole number (-3); int() cuts off the decimals towards zero (-2).",
            "floor() goes down (-3); ceil() goes up (-2).",
        ]),
    ],
    applications=[
        dict(title="Science and engineering", body="Physical measurements and simulations are floats, often written in scientific notation."),
        dict(title="Data analysis", body="Averages, percentages and statistics in pandas are float columns."),
        dict(title="Machine learning", body="Model weights and predictions are floats; GPUs are built to multiply them very fast."),
        dict(title="Games and graphics", body="Positions, speeds and angles are floats so objects can move smoothly between pixels."),
    ],
    comparison=dict(
        title="int and float",
        intro="Python's two main number types side by side.",
        columns=["", "`int`", "`float`"],
        rows=[
            ["Examples", "`42`, `-7`, `0`", "`4.99`, `2.0`, `1e3`"],
            ["Exact?", "Always", "About 15-17 significant digits"],
            ["Size", "Unlimited", "Up to about 1.8 × 10³⁰⁸"],
            ["Use for", "Counting", "Measuring"],
            ["`7 / 2`", "-", "`3.5` (division always gives a float)"],
            ["Mixed: `2 + 0.5`", "-", "`2.5` (the result is a float)"],
        ],
    ),
    mistakes=[
        mistake("Comparing floats exactly", '''
            print(0.1 + 0.2 == 0.3)   # False
        ''', '''
            import math
            print(math.isclose(0.1 + 0.2, 0.3))   # True
        ''', "Tiny storage errors make exact equality unreliable. Use `math.isclose()` or compare rounded values."),
        mistake("Using int() to round", '''
            print(int(2.9))   # 2
        ''', '''
            print(round(2.9))   # 3
        ''', "`int()` cuts off the decimals; `round()` goes to the nearest whole number."),
        mistake("Showing too many decimals", '''
            print("Total:", 19.99 * 3)   # 59.97000000000001
        ''', '''
            print("Total:", round(19.99 * 3, 2))   # 59.97
        ''', "Round money and measurements when you show them."),
        mistake("A comma as the decimal mark", '''
            price = 4,99
        ''', '''
            price = 4.99
        ''', "Python always uses a point. `4,99` makes two separate integers."),
    ],
    best=[
        "Use floats for measurements; use ints for counts.",
        "Round results when you display them, not in the middle of calculations.",
        "Compare floats with `math.isclose()`.",
        "Use integer cents (or the `decimal` module) when money must be exact.",
        "Choose deliberately between `round()`, `int()`, `math.floor()` and `math.ceil()`.",
    ],
    summary=[
        "`float` holds numbers with fractional parts, written with a point or `e`.",
        "Floats are approximations: `0.1 + 0.2` is `0.30000000000000004`.",
        "Use `round()` to display and `math.isclose()` to compare.",
        "`int()` truncates towards zero; `floor()` rounds down, `ceil()` up; `round()` goes to the nearest (halves to even).",
        "`inf` and `nan` are special float values.",
    ],
    quiz=[
        choice("Which value is a float?", ["7.0", "7", '"7.0"', "0x7"], 0,
               "A decimal point makes a float.",
               whys={1: "No decimal point: an int.", 2: "Quotes make it text.", 3: "A hexadecimal integer."}, topic="Writing floats"),
        output('''
            print(2.5e3)
        ''', ["2500.0", "2.5e3", "2500"], 0, "2.5 × 10³ = 2500.0, a float.",
            whys={1: "Python prints the number in normal notation here.", 2: "Scientific notation always gives a float."}, topic="Writing floats"),
        output('''
            print(round(0.1 + 0.2, 1))
        ''', ["0.3", "0.30000000000000004", "0"], 0, "Rounding to 1 decimal hides the tiny error.",
            whys={1: "round() removes the tiny error.", 2: "round(x, 1) keeps one decimal."}, topic="Why 0.1 + 0.2 isn't 0.3"),
        output('''
            print(int(-4.8), round(-4.8))
        ''', ["-4 -5", "-5 -5", "-4 -4"], 0, "int() cuts towards zero (-4); round() goes to the nearest (-5).",
            whys={1: "int() doesn't round; it cuts off the decimals.", 2: "round(-4.8) is the nearest whole number, -5."}, topic="Rounding"),
        output('''
            print(round(2.5), round(3.5))
        ''', ["2 4", "3 4", "2 3"], 0, "Halves round to the nearest even number.",
            whys={1: "2.5 rounds to the even 2, not 3.", 2: "3.5 rounds to the even 4."}, topic="Rounding"),
        error('''
            import math
            x = 2.0
            print(math.flor(x))
        ''', 2, "The function is math.floor; math.flor doesn't exist: AttributeError.", raises="AttributeError", topic="Rounding"),
        blanks("Complete the code so it prints `True`.", '''
            import math
            print(math.___(0.1 + 0.2, 0.3))
        ''', ["isclose", "equal", "round", "isnan"], ["isclose"], "math.isclose() compares with a small tolerance.", expect="True", topic="Comparing floats"),
        match([["round(2.7)", "3"], ["int(2.7)", "2"], ["math.ceil(2.1)", "3 (always up)"], ["math.floor(-2.1)", "-3 (always down)"]],
              prompt="Match each expression to its result.", topic="Rounding"),
        arrange("Arrange the lines so the program prints `Average: 7.67`.", ["total = 7 + 8 + 8", "average = total / 3", 'print("Average:", round(average, 2))'],
                "Add up, divide, then round for display.", expect="Average: 7.67", topic="int or float"),
        write("Print the result of `10 / 4`.", "2.5", '''
            print(10 / 4)
        ''', "print(10 / 4)", topic="int or float"),
    ],
    tasks=[
        task("easy", "Price of three", "A notebook costs 2.35. Print the cost of three, rounded to 2 decimals:\n\n```\nThree notebooks: 7.05\n```",
             requirements=["Use `round()`."], constraints=FLT, starter="price = 2.35\n",
             solution='price = 2.35\nprint("Three notebooks:", round(price * 3, 2))', out="Three notebooks: 7.05",
             tests=[T("uses round", "_calls('round')", 1), T("Python calculates", "_typed(7.05)", False, hidden=True)], hints=["price * 3", "round(..., 2)"]),
        task("easy", "Scientific notation", "Write Earth's mass, 5.97 × 10²⁴ kg, in scientific notation and print it, then print a millionth of 1 (`1e-6`):\n\n```\n5.97e+24\n1e-06\n```",
             requirements=["Use `e` notation for both."], constraints=FLT, starter="",
             solution='earth = 5.97e24\nprint(earth)\nprint(1e-6)', out="5.97e+24\n1e-06", tests=[T("uses e notation", "_SOURCE.lower().count('e') >= 2", True)],
             hints=["5.97e24", "1e-6"]),
        task("easy", "See the error", "Print `0.1 + 0.2`, then the same sum rounded to 2 decimals:\n\n```\n0.30000000000000004\n0.3\n```",
             requirements=["Let Python do the sum."], constraints=FLT, starter="",
             solution='print(0.1 + 0.2)\nprint(round(0.1 + 0.2, 2))', out="0.30000000000000004\n0.3", hints=["print(0.1 + 0.2)", "round(..., 2)"]),
        task("easy", "Float or int?", "Print the types of `3 + 4`, `3 + 4.0` and `8 / 2`:\n\n```\n<class 'int'>\n<class 'float'>\n<class 'float'>\n```",
             requirements=["Three `type()` calls."], constraints=FLT, starter="",
             solution='print(type(3 + 4))\nprint(type(3 + 4.0))\nprint(type(8 / 2))', out="<class 'int'>\n<class 'float'>\n<class 'float'>",
             tests=[T("three type() calls", "_calls('type')", 3, hidden=True)], hints=["An int and a float make a float.", "/ always gives a float."]),
        task("easy", "Average temperature", "Print the average of 18.5, 21.0 and 19.6, rounded to 1 decimal:\n\n```\nAverage: 19.7\n```",
             requirements=["Python calculates the average."], constraints=FLT, starter="",
             solution='print("Average:", round((18.5 + 21.0 + 19.6) / 3, 1))', out="Average: 19.7",
             tests=[T("Python calculates", "_typed(19.7)", False, hidden=True)], hints=["Add up, then divide by 3.", "round(..., 1)"]),
        task("intermediate", "Four ways to round", "For `x = 7.5`, print `round(x)`, `int(x)`, `math.floor(x)` and `math.ceil(x)` on one line:\n\n```\n8 7 7 8\n```",
             requirements=["All four functions."], constraints=FLT, starter="import math\nx = 7.5\n",
             solution='import math\nx = 7.5\nprint(round(x), int(x), math.floor(x), math.ceil(x))', out="8 7 7 8",
             tests=[T("uses floor and ceil", "_calls('floor') + _calls('ceil')", 2, hidden=True)], hints=["7.5 rounds to the even 8.", "int() cuts off; floor() goes down; ceil() goes up."]),
        task("intermediate", "Safe comparison", "Print whether `0.1 * 3` equals `0.3` exactly, and then whether they are close with `math.isclose()`:\n\n```\nExactly equal: False\nClose enough: True\n```",
             requirements=["Use `==` and `math.isclose()`."], constraints=FLT, starter="import math\n",
             solution='import math\nprint("Exactly equal:", 0.1 * 3 == 0.3)\nprint("Close enough:", math.isclose(0.1 * 3, 0.3))', out="Exactly equal: False\nClose enough: True",
             tests=[T("uses isclose", "_calls('isclose')", 1, hidden=True)], hints=["0.1 * 3 == 0.3", "math.isclose(0.1 * 3, 0.3)"]),
        task("intermediate", "Body mass index", "Ask for weight in kg and height in m (both may have decimals). Print the BMI (weight ÷ height²) rounded to 1 decimal:\n\n```\nWeight (kg): 70\nHeight (m): 1.75\nBMI: 22.9\n```",
             requirements=["Use `float()` for both inputs."], constraints=FLT + INP, starter="", stdin="70\n1.75\n",
             solution='weight = float(input("Weight (kg): "))\nheight = float(input("Height (m): "))\nprint("BMI:", round(weight / height ** 2, 1))', out="Weight (kg): 70\nHeight (m): 1.75\nBMI: 22.9", sample_lines=2,
             tests=[T("works for 55.5 kg, 1.62 m", "run_program('55.5\\n1.62\\n')", "Weight (kg): 55.5\nHeight (m): 1.62\nBMI: 21.1", hidden=True)],
             hints=["height ** 2 squares the height.", "round(..., 1)"]),
        task("intermediate", "Infinity", "Store `float(\"inf\")` in `best` and print it, whether it's bigger than `10 ** 300`, and what `best + 1` is:\n\n```\ninf\nTrue\ninf\n```",
             requirements=["Use `float(\"inf\")`."], constraints=FLT, starter="",
             solution='best = float("inf")\nprint(best)\nprint(best > 10 ** 300)\nprint(best + 1)', out="inf\nTrue\ninf",
             tests=[T("uses float('inf')", "_quoted('inf')", True)], hints=["best = float(\"inf\")", "Infinity plus 1 is still infinity."]),
        task("intermediate", "Exam percentage", "Ask for points scored and points possible (whole numbers) and print the percentage to 1 decimal:\n\n```\nPoints scored: 47\nPoints possible: 60\nScore: 78.3%\n```",
             requirements=["Convert with `int()`.", "No space before `%`."], constraints=FLT + INP, starter="", stdin="47\n60\n",
             solution='scored = int(input("Points scored: "))\npossible = int(input("Points possible: "))\nprint("Score: ", round(scored / possible * 100, 1), "%", sep="")', out="Points scored: 47\nPoints possible: 60\nScore: 78.3%", sample_lines=2,
             tests=[T("works for 30 of 40", "run_program('30\\n40\\n')", "Points scored: 30\nPoints possible: 40\nScore: 75.0%", hidden=True)],
             hints=["scored / possible * 100", "print(\"Score: \", value, \"%\", sep=\"\")"]),
        task("advanced", "Circle from area", "Ask for the area of a circle and print its radius (`√(area ÷ π)`), rounded to 3 decimals, using `math.sqrt()` and `math.pi`:\n\n```\nArea: 50\nRadius: 3.989\n```",
             requirements=["Use `math.sqrt()` and `math.pi`."], constraints=FLT + INP, starter="import math\n", stdin="50\n",
             solution='import math\narea = float(input("Area: "))\nprint("Radius:", round(math.sqrt(area / math.pi), 3))', out="Area: 50\nRadius: 3.989",
             tests=[T("works for 3.14159", "run_program('3.14159\\n')", "Area: 3.14159\nRadius: 1.0", hidden=True), T("uses sqrt", "_calls('sqrt')", 1, hidden=True)],
             hints=["math.sqrt(area / math.pi)", "round(..., 3)"]),
        task("advanced", "Exact cents", "Prices 1.10 and 2.20 should add up to exactly 3.30. Show the float sum, then the same sum done in integer cents (110 + 220) and converted back with `/ 100`:\n\n```\nFloat sum: 3.3000000000000003\nCents sum: 3.3\n```",
             requirements=["Line 2 adds integers, then divides once."], constraints=FLT, starter="",
             solution='print("Float sum:", 1.10 + 2.20)\nprint("Cents sum:", (110 + 220) / 100)', out="Float sum: 3.3000000000000003\nCents sum: 3.3",
             hints=["Add 1.10 + 2.20 directly for line 1.", "(110 + 220) / 100"]),
        task("advanced", "Fuel economy", "Convert fuel use from litres per 100 km to miles per gallon. Ask for litres per 100 km and print the mpg rounded to 1 decimal, using constants `KM_PER_MILE = 1.609344` and `LITRES_PER_GALLON = 4.54609` (UK gallons). Formula: mpg = 100 × LITRES_PER_GALLON ÷ (KM_PER_MILE × l/100km).\n\n```\nLitres per 100 km: 6.5\nMiles per gallon: 43.5\n```",
             requirements=["Two constants.", "`float()` input."], constraints=FLT + INP, starter="", stdin="6.5\n",
             solution='KM_PER_MILE = 1.609344\nLITRES_PER_GALLON = 4.54609\nper_100 = float(input("Litres per 100 km: "))\nmpg = 100 * LITRES_PER_GALLON / (KM_PER_MILE * per_100)\nprint("Miles per gallon:", round(mpg, 1))',
             out="Litres per 100 km: 6.5\nMiles per gallon: 43.5",
             tests=[T("works for 4.7", "run_program('4.7\\n')", "Litres per 100 km: 4.7\nMiles per gallon: 60.1", hidden=True)],
             hints=["100 * LITRES_PER_GALLON / (KM_PER_MILE * per_100)", "round(mpg, 1)"]),
        task("debugging", "Fix: the comma decimal", "This prints `(2, 5) (2, 5)` instead of a price. Fix the number so it prints:\n\n```\n2.5 5.0\n```",
             requirements=["Keep the variable `price`."], constraints=FLT, starter='price = 2,5\nprint(price, price * 2)\n',
             solution='price = 2.5\nprint(price, price * 2)', out="2.5 5.0", hints=["Python uses a decimal point.", "price = 2.5"]),
        task("debugging", "Fix: truncated rounding", "This should round 4.7 to the nearest whole number, but prints 4. Fix it:\n\n```\n5\n```",
             requirements=["Keep the variable `x`."], constraints=FLT, starter='x = 4.7\nprint(int(x))\n',
             solution='x = 4.7\nprint(round(x))', out="5", tests=[T("uses round", "_calls('round')", 1, hidden=True)], hints=["int() cuts off decimals.", "Use round()."]),
        task("real-world", "Restaurant bill", "Ask for the food total and the tip percentage (both may have decimals). Print the tip, the total and the total rounded **up** to a whole number with `math.ceil()` (for paying in notes):\n\n```\nFood total: 46.8\nTip %: 12.5\nTip: 5.85\nTotal: 52.65\nPay: 53\n```",
             requirements=["`float()` inputs.", "Money to 2 decimals.", "Use `math.ceil()`."], constraints=FLT + INP, starter="import math\n", stdin="46.8\n12.5\n",
             solution='import math\nfood = float(input("Food total: "))\ntip_percent = float(input("Tip %: "))\ntip = round(food * tip_percent / 100, 2)\ntotal = round(food + tip, 2)\nprint("Tip:", tip)\nprint("Total:", total)\nprint("Pay:", math.ceil(total))',
             out="Food total: 46.8\nTip %: 12.5\nTip: 5.85\nTotal: 52.65\nPay: 53", sample_lines=2,
             tests=[T("works for 30 and 10%", "run_program('30\\n10\\n')", "Food total: 30\nTip %: 10\nTip: 3.0\nTotal: 33.0\nPay: 33", hidden=True)],
             hints=["tip = round(food * tip_percent / 100, 2)", "math.ceil(total)"]),
    ],
    challenge=challenge("Intermediate", "Compound interest",
        "Ask for a starting amount, a yearly interest rate in percent and a number of years. Print the final amount after compound interest (`amount × (1 + rate/100) ** years`) and the interest earned, both rounded to 2 decimals:\n\n```\nAmount: 1000\nRate %: 5\nYears: 10\nFinal amount: 1628.89\nInterest earned: 628.89\n```",
        requirements=["`float()` for amount and rate, `int()` for years.", "Round to 2 decimals only when printing."], constraints=FLT + INP, starter="", stdin="1000\n5\n10\n",
        solution='amount = float(input("Amount: "))\nrate = float(input("Rate %: "))\nyears = int(input("Years: "))\nfinal = amount * (1 + rate / 100) ** years\nprint("Final amount:", round(final, 2))\nprint("Interest earned:", round(final - amount, 2))',
        out="Amount: 1000\nRate %: 5\nYears: 10\nFinal amount: 1628.89\nInterest earned: 628.89", sample_lines=2,
        tests=[T("works for 2500 at 3.5% for 4 years", "run_program('2500\\n3.5\\n4\\n')", "Amount: 2500\nRate %: 3.5\nYears: 4\nFinal amount: 2868.81\nInterest earned: 368.81", hidden=True)],
        hints=["final = amount * (1 + rate / 100) ** years", "Interest = final - amount.", "Round only in print()."]),
)

"""Module 07, lessons 3-4: range() and break."""
from lib import *

RNG = ["Use what you know so far plus `range()`.",
       "Spelling, spaces and capital letters in the output must match exactly."]
BRK = ["Use what you know so far plus `break`.",
       "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]
USES_RANGE = "_calls('range') >= 1"
HAS_BREAK = "_has('Break')"
NO_WHILE = "not _has('While')"

L3 = lesson(
    title="range()",
    minutes=40,
    objectives=[
        "Generate number sequences with `range(stop)`, `range(start, stop)` and `range(start, stop, step)`.",
        "Remember that the stop value is never included.",
        "Repeat something a fixed number of times with `for i in range(n)`.",
        "Count down with a negative step.",
        "Loop over positions of a string with `range(len(text))`.",
    ],
    intro=P("""
        A `for` loop needs something to go through. When what you need is simply **numbers** (1 to 10, every fifth year, a countdown), `range()` produces them for you.

        `for i in range(5):` is the standard way to say "do this 5 times".
    """),
    definition=P("""
        `range()` creates a sequence of whole numbers:

        | Call | Numbers |
        |---|---|
        | `range(5)` | 0, 1, 2, 3, 4 |
        | `range(2, 6)` | 2, 3, 4, 5 |
        | `range(0, 10, 3)` | 0, 3, 6, 9 |
        | `range(5, 0, -1)` | 5, 4, 3, 2, 1 |

        It starts at `start` (default 0), goes up (or down) by `step` (default 1), and **stops before** `stop`.
    """),
    why=P("""
        - **Fixed repeats**: print 3 lines, roll 10 dice, ask 5 questions.
        - **Number patterns**: times tables, even numbers, countdowns.
        - **Positions**: visit every index of a string.
        - **Efficient**: a range doesn't store all its numbers; `range(1000000)` costs almost nothing.
    """),
    how=P("""
        `range()` returns a range object that a `for` loop asks for one number at a time. To see the numbers at once, convert it: `list(range(5))` is `[0, 1, 2, 3, 4]`.

        The stop value is excluded so that `range(n)` gives exactly **n** numbers, and `range(len(text))` gives exactly the valid indexes of `text`.

        The arguments must be whole numbers (`int`); `range(2.5)` raises a `TypeError`. A step of 0 raises a `ValueError`.
    """),
    syntax=dict(
        code=D('''
            for i in range(3):
                print("Hello")              # 3 times

            for n in range(1, 6):
                print(n)                    # 1 to 5

            for n in range(10, 0, -2):
                print(n)                    # 10, 8, 6, 4, 2
        '''),
        notes=[
            "`range(stop)`: 0 up to stop - 1.",
            "`range(start, stop)`: start up to stop - 1.",
            "`range(start, stop, step)`: jumps of step.",
            "A negative step counts down; stop must be smaller than start.",
        ],
    ),
    explanation=[
        dict(heading="One, two or three arguments", body=P("""
            - `range(4)`: 0, 1, 2, 3
            - `range(1, 4)`: 1, 2, 3
            - `range(1, 10, 4)`: 1, 5, 9

            To include the end value, add one: `range(1, 11)` gives 1 to 10.
        """)),
        dict(heading="Repeating n times", body=P("""
            When the number itself doesn't matter, the convention is to call the variable `_`:

            ```
            for _ in range(3):
                print("Hip hip hooray!")
            ```

            When it does matter, use it: `for i in range(1, 4): print("Question", i)`.
        """)),
        dict(heading="Counting down", body=P("""
            ```
            for n in range(5, 0, -1):
                print(n)        # 5 4 3 2 1
            ```

            Stop is still excluded, so to reach 0 use `range(5, -1, -1)`. With a negative step and start < stop, the range is empty.
        """)),
        dict(heading="Indexes with range(len())", body=P("""
            `range(len(text))` gives every position of a string, so you can use both the position and the character:

            ```
            word = "cat"
            for i in range(len(word)):
                print(i, word[i])    # 0 c, 1 a, 2 t
            ```

            If you only need the characters, `for ch in word:` is simpler.
        """)),
        dict(heading="Empty ranges", body=P("""
            If the start is already past the stop, the range is empty and the loop body never runs: `range(5, 2)` and `range(0)` contain no numbers. No error, just nothing.
        """)),
    ],
    examples=[
        example("Repeat three times", '''
            for _ in range(3):
                print("Hip hip hooray!")
        ''', "Hip hip hooray!\nHip hip hooray!\nHip hip hooray!", [
            "0, 1, 2: three iterations; the number isn't needed.",
            "Runs three times.",
        ]),
        example("Times table", '''
            n = 7
            for i in range(1, 6):
                print(n, "x", i, "=", n * i)
        ''', "7 x 1 = 7\n7 x 2 = 14\n7 x 3 = 21\n7 x 4 = 28\n7 x 5 = 35", [
            "Which table.",
            "1 to 5: stop is 6.",
            "Use i in the calculation.",
        ]),
        example("Steps of 5", '''
            for year in range(2025, 2041, 5):
                print(year)
        ''', "2025\n2030\n2035\n2040", [
            "Start 2025, stop before 2041, step 5.",
            "2040 is included because 2041 is the stop.",
        ]),
        example("Countdown", '''
            for n in range(3, 0, -1):
                print(n)
            print("Go!")
        ''', "3\n2\n1\nGo!", [
            "Count down; 0 is excluded.",
            "3, 2, 1.",
            "After the loop.",
        ]),
        example("Positions in a word", '''
            word = input("Word: ")
            for i in range(len(word)):
                print(i, word[i])
        ''', "Word: cat\n0 c\n1 a\n2 t", [
            "Read a word.",
            "Every valid index.",
            "The position and the character.",
        ], stdin="cat\n"),
    ],
    applications=[
        dict(title="Fixed repeats", body="Ask 10 quiz questions, deal 5 cards."),
        dict(title="Schedules", body="Every 5 years, every 15 minutes."),
        dict(title="Tables", body="Times tables and conversion tables."),
        dict(title="Text positions", body="Compare a character with its neighbour."),
    ],
    comparison=dict(
        title="Counting with while or range",
        intro="Printing 1 to 5.",
        columns=["", "`while`", "`for` + `range`"],
        rows=[
            ["Code", "`n = 1`, `while n <= 5:`, `n += 1`", "`for n in range(1, 6):`"],
            ["Update", "you write it", "automatic"],
            ["Risk of infinite loop", "yes", "no"],
            ["Best for", "unknown repeats", "known counts"],
        ],
    ),
    mistakes=[
        mistake("Expecting the stop to be included", '''
            for n in range(1, 10):
                print(n)     # 1 to 9
        ''', '''
            for n in range(1, 11):
                print(n)     # 1 to 10
        ''', "Stop is always excluded."),
        mistake("Counting down without a negative step", '''
            for n in range(5, 0):
                print(n)     # prints nothing
        ''', '''
            for n in range(5, 0, -1):
                print(n)
        ''', "Without a negative step the range is empty."),
        mistake("A float argument", '''
            for i in range(10 / 2):
                ...
        ''', '''
            for i in range(10 // 2):
                ...
        ''', "range() needs ints: TypeError."),
        mistake("range(len()) when you only need items", '''
            for i in range(len(names)):
                print(names[i])
        ''', '''
            for name in names:
                print(name)
        ''', "Loop over the items directly unless you need the index."),
    ],
    best=[
        "Use `for _ in range(n)` to repeat n times.",
        "Write `range(1, n + 1)` to include n.",
        "Use a negative step for countdowns.",
        "Use `range(len(x))` only when you need the position.",
        "Prefer `for` + `range` to a counting `while`.",
    ],
    summary=[
        "`range(stop)`, `range(start, stop)`, `range(start, stop, step)`.",
        "Start defaults to 0, step to 1; stop is excluded.",
        "A negative step counts down.",
        "`range(n)` gives exactly n numbers.",
        "Empty ranges simply skip the loop.",
    ],
    quiz=[
        output('''
            for i in range(3):
                print(i)
        ''', ["0\n1\n2", "1\n2\n3", "0\n1\n2\n3"], 0, "range(3) is 0, 1, 2.",
            whys={1: "Start defaults to 0.", 2: "3 is the stop, so it's excluded."}, topic="One, two or three arguments"),
        output('''
            total = 0
            for n in range(1, 5):
                total += n
            print(total)
        ''', ["10", "15", "6"], 0, "1 + 2 + 3 + 4 = 10.",
            whys={1: "5 is excluded.", 2: "4 is included."}, topic="One, two or three arguments"),
        output('''
            for n in range(10, 0, -3):
                print(n)
        ''', ["10\n7\n4\n1", "10\n7\n4", "9\n6\n3"], 0, "10, 7, 4, 1; the next would be -2.",
            whys={1: "1 is still above the stop 0.", 2: "The range starts at 10."}, topic="Counting down"),
        output('''
            for n in range(4, 2):
                print(n)
            print("end")
        ''', ["end", "4\n3\nend", "An error"], 0, "The range is empty, so the body never runs.",
            whys={1: "Counting down needs a negative step.", 2: "Empty ranges aren't errors."}, topic="Empty ranges"),
        choice("Which range gives 1, 2, 3, 4, 5?", ["range(1, 6)", "range(1, 5)", "range(5)", "range(0, 5, 1)"], 0,
               "Start at 1 and stop before 6.",
               whys={1: "That stops at 4.", 2: "That is 0 to 4.", 3: "That is 0 to 4."}, topic="One, two or three arguments"),
        error('''
            n = 7
            half = n / 2
            for i in range(half):
                print(i)
        ''', 2, "half is a float (3.5); range() needs an int.", raises="TypeError", topic="One, two or three arguments"),
        blanks("Complete the code so it prints 5, 4, 3, 2, 1.", '''
            for n in range(5, ___, ___):
                print(n)
        ''', ["0", "-1", "1", "6"], ["0", "-1"], "Stop before 0, counting down.", expect="5\n4\n3\n2\n1", topic="Counting down"),
        match([["range(4)", "0, 1, 2, 3"], ["range(2, 5)", "2, 3, 4"], ["range(0, 9, 4)", "0, 4, 8"], ["range(3, 0, -1)", "3, 2, 1"]],
              prompt="Match each range to its numbers.", topic="One, two or three arguments"),
        arrange("Arrange the lines so the program prints each position and letter of `hi`.", ['word = "hi"', "for i in range(len(word)):", "    print(i, word[i])"],
                "Set the word, loop over positions, print.", expect="0 h\n1 i", topic="Indexes with range(len())"),
        write("Use range to print the multiples of 3 from 3 to 15, one per line.", "3\n6\n9\n12\n15", '''
            for n in range(3, 16, 3):
                print(n)
        ''', "for n in range(3, 16, 3):\n    print(n)", topic="One, two or three arguments"),
    ],
    tasks=[
        task("easy", "Repeat a cheer", "Print `Go team!` 4 times using `range()`:\n\n```\nGo team!\nGo team!\nGo team!\nGo team!\n```",
             requirements=["One print inside a for loop."], constraints=RNG, starter="",
             solution='for _ in range(4):\n    print("Go team!")', out="Go team!\nGo team!\nGo team!\nGo team!", tests=[T("range", USES_RANGE, True, hidden=True), T("one print", "_calls('print')", 1, hidden=True)], hints=["range(4)", "for _ in range(4):"]),
        task("easy", "One to ten", "Print 1 to 10 using range:\n\n```\n1\n2\n3\n4\n5\n6\n7\n8\n9\n10\n```",
             requirements=["Use range."], constraints=RNG, starter="",
             solution="for n in range(1, 11):\n    print(n)", out="1\n2\n3\n4\n5\n6\n7\n8\n9\n10", tests=[T("range", USES_RANGE, True, hidden=True), T("no while", NO_WHILE, True, hidden=True)], hints=["Stop is excluded.", "range(1, 11)"]),
        task("easy", "Odd numbers", "Print the odd numbers from 1 to 9 using a step:\n\n```\n1\n3\n5\n7\n9\n```",
             requirements=["Use a step, not an if."], constraints=RNG, starter="",
             solution="for n in range(1, 10, 2):\n    print(n)", out="1\n3\n5\n7\n9", tests=[T("no if", "not _has('If')", True, hidden=True)], hints=["Step 2.", "range(1, 10, 2)"]),
        task("easy", "Countdown", "Count down from 10 to 1 using range, then print `Happy New Year!`:\n\n```\n10\n9\n8\n7\n6\n5\n4\n3\n2\n1\nHappy New Year!\n```",
             requirements=["Negative step."], constraints=RNG, starter="",
             solution='for n in range(10, 0, -1):\n    print(n)\nprint("Happy New Year!")', out="10\n9\n8\n7\n6\n5\n4\n3\n2\n1\nHappy New Year!", tests=[T("range", USES_RANGE, True, hidden=True)], hints=["range(10, 0, -1)", "The message is after the loop."]),
        task("easy", "Square numbers", "Print the squares of 1 to 5:\n\n```\n1 squared is 1\n2 squared is 4\n3 squared is 9\n4 squared is 16\n5 squared is 25\n```",
             requirements=["Use range."], constraints=RNG, starter="",
             solution='for n in range(1, 6):\n    print(n, "squared is", n * n)', out="1 squared is 1\n2 squared is 4\n3 squared is 9\n4 squared is 16\n5 squared is 25", tests=[T("range", USES_RANGE, True, hidden=True)], hints=["range(1, 6)", "n * n"]),
        task("intermediate", "Times table", "Ask for a number and print its times table from 1 to 10:\n\n```\nTable: 6\n6 x 1 = 6\n6 x 2 = 12\n6 x 3 = 18\n6 x 4 = 24\n6 x 5 = 30\n6 x 6 = 36\n6 x 7 = 42\n6 x 8 = 48\n6 x 9 = 54\n6 x 10 = 60\n```",
             requirements=["Use range."], constraints=RNG + INP, starter="", stdin="6\n",
             solution='n = int(input("Table: "))\nfor i in range(1, 11):\n    print(n, "x", i, "=", n * i)', out="Table: 6\n6 x 1 = 6\n6 x 2 = 12\n6 x 3 = 18\n6 x 4 = 24\n6 x 5 = 30\n6 x 6 = 36\n6 x 7 = 42\n6 x 8 = 48\n6 x 9 = 54\n6 x 10 = 60", sample_lines=2,
             tests=[T("last line", "run_program('9\\n').split(chr(10))[-1]", "9 x 10 = 90", hidden=True)], hints=["range(1, 11)", "n * i"]),
        task("intermediate", "Sum of a range", "Ask for a start and an end and add up every whole number between them, both included:\n\n```\nStart: 3\nEnd: 7\nSum: 25\n```",
             requirements=["No `sum()`."], constraints=RNG + INP, starter="", stdin="3\n7\n",
             solution='start = int(input("Start: "))\nend = int(input("End: "))\ntotal = 0\nfor n in range(start, end + 1):\n    total += n\nprint("Sum:", total)', out="Start: 3\nEnd: 7\nSum: 25", sample_lines=2,
             tests=[T("same", "run_program('5\\n5\\n')", "Start: 5\nEnd: 5\nSum: 5", hidden=True), T("empty", "run_program('9\\n2\\n')", "Start: 9\nEnd: 2\nSum: 0", hidden=True), T("no sum", "_calls('sum')", 0, hidden=True)],
             hints=["end + 1 includes the end.", "total = 0 first."]),
        task("intermediate", "Factorial", "Ask for n and print n! (1 × 2 × ... × n). 0! is 1:\n\n```\nn: 5\n5! = 120\n```",
             requirements=["Use range."], constraints=RNG + INP, starter="", stdin="5\n",
             solution='n = int(input("n: "))\nresult = 1\nfor i in range(1, n + 1):\n    result *= i\nprint(f"{n}! = {result}")', out="n: 5\n5! = 120",
             tests=[T("zero", "run_program('0\\n')", "n: 0\n0! = 1", hidden=True), T("ten", "run_program('10\\n')", "n: 10\n10! = 3628800", hidden=True)], hints=["Start result at 1.", "result *= i"]),
        task("intermediate", "Letter positions", "Ask for a word and print each position (starting at 1) with its letter:\n\n```\nWord: code\n1: c\n2: o\n3: d\n4: e\n```",
             requirements=["Use range(len())."], constraints=RNG + INP, starter="", stdin="code\n",
             solution='word = input("Word: ")\nfor i in range(len(word)):\n    print(f"{i + 1}: {word[i]}")', out="Word: code\n1: c\n2: o\n3: d\n4: e",
             tests=[T("short", "run_program('ab\\n')", "Word: ab\n1: a\n2: b", hidden=True)], hints=["range(len(word))", "Print i + 1."]),
        task("intermediate", "Celsius table", "Print a conversion table from 0°C to 100°C in steps of 20:\n\n```\n0C = 32.0F\n20C = 68.0F\n40C = 104.0F\n60C = 140.0F\n80C = 176.0F\n100C = 212.0F\n```",
             requirements=["Use a step of 20."], constraints=RNG, starter="",
             solution='for c in range(0, 101, 20):\n    print(f"{c}C = {c * 9 / 5 + 32}F")', out="0C = 32.0F\n20C = 68.0F\n40C = 104.0F\n60C = 140.0F\n80C = 176.0F\n100C = 212.0F", tests=[T("range", USES_RANGE, True, hidden=True)], hints=["range(0, 101, 20)", "c * 9 / 5 + 32"]),
        task("advanced", "Doubled letters", "Find letters that appear twice in a row by comparing each character with the next one:\n\n```\nWord: bookkeeper\nDoubles: o k e\n```\n\nIf there are none, print `Doubles: none`.",
             requirements=["Use range(len(word) - 1)."], constraints=RNG + INP, starter="", stdin="bookkeeper\n",
             solution='word = input("Word: ")\nfound = ""\nfor i in range(len(word) - 1):\n    if word[i] == word[i + 1]:\n        found += word[i] + " "\nif found:\n    print("Doubles:", found.strip())\nelse:\n    print("Doubles: none")', out="Word: bookkeeper\nDoubles: o k e",
             tests=[T("none", "run_program('python\\n')", "Word: python\nDoubles: none", hidden=True), T("end", "run_program('pass\\n')", "Word: pass\nDoubles: s", hidden=True)],
             hints=["Stop one early so i + 1 is valid.", "Collect in a string."]),
        task("advanced", "Fizz Buzz", "Print 1 to the number given, but `Fizz` for multiples of 3, `Buzz` for multiples of 5 and `FizzBuzz` for both:\n\n```\nUp to: 15\n1\n2\nFizz\n4\nBuzz\nFizz\n7\n8\nFizz\nBuzz\n11\nFizz\n13\n14\nFizzBuzz\n```",
             requirements=["Use range and an elif chain."], constraints=RNG + INP, starter="", stdin="15\n",
             solution='n = int(input("Up to: "))\nfor i in range(1, n + 1):\n    if i % 15 == 0:\n        print("FizzBuzz")\n    elif i % 3 == 0:\n        print("Fizz")\n    elif i % 5 == 0:\n        print("Buzz")\n    else:\n        print(i)', out="Up to: 15\n1\n2\nFizz\n4\nBuzz\nFizz\n7\n8\nFizz\nBuzz\n11\nFizz\n13\n14\nFizzBuzz", sample_lines=2,
             tests=[T("short", "run_program('5\\n')", "Up to: 5\n1\n2\nFizz\n4\nBuzz", hidden=True), T("30th", "run_program('30\\n').split(chr(10))[-1]", "FizzBuzz", hidden=True)],
             hints=["Check 15 first.", "range(1, n + 1)"]),
        task("advanced", "Compound growth table", "Show the balance at the end of each year for a number of years at 4% interest:\n\n```\nStart (£): 1000\nYears: 3\nYear 1: £1040.00\nYear 2: £1081.60\nYear 3: £1124.86\n```",
             requirements=["Use range for the years."], constraints=RNG + INP, starter="RATE = 0.04\n", stdin="1000\n3\n",
             solution='RATE = 0.04\nbalance = float(input("Start (£): "))\nyears = int(input("Years: "))\nfor year in range(1, years + 1):\n    balance *= 1 + RATE\n    print(f"Year {year}: £{balance:.2f}")', out="Start (£): 1000\nYears: 3\nYear 1: £1040.00\nYear 2: £1081.60\nYear 3: £1124.86", sample_lines=2,
             tests=[T("none", "run_program('500\\n0\\n')", "Start (£): 500\nYears: 0", hidden=True), T("one", "run_program('250\\n1\\n')", "Start (£): 250\nYears: 1\nYear 1: £260.00", hidden=True)],
             hints=["range(1, years + 1)", "balance *= 1 + RATE"]),
        task("debugging", "Fix: one missing", "This should print 1 to 5 but stops at 4. Fix the range:\n\n```\n1\n2\n3\n4\n5\n```",
             requirements=["Keep the for loop."], constraints=RNG, starter="for n in range(1, 5):\n    print(n)\n",
             solution="for n in range(1, 6):\n    print(n)", out="1\n2\n3\n4\n5", hints=["Stop is excluded.", "range(1, 6)"]),
        task("debugging", "Fix: the silent countdown", "This countdown prints nothing. Fix it:\n\n```\n5\n4\n3\n2\n1\n```",
             requirements=["Keep the for loop."], constraints=RNG, starter="for n in range(5, 0):\n    print(n)\n",
             solution="for n in range(5, 0, -1):\n    print(n)", out="5\n4\n3\n2\n1", hints=["Counting down needs a step.", "-1"]),
        task("real-world", "Loan repayments", "A loan is repaid in equal monthly amounts with no interest. Show the balance after each month:\n\n```\nLoan (£): 600\nMonths: 4\nMonthly payment: £150.00\nMonth 1: £450.00 left\nMonth 2: £300.00 left\nMonth 3: £150.00 left\nMonth 4: £0.00 left\n```",
             requirements=["Use range for the months."], constraints=RNG + INP, starter="", stdin="600\n4\n",
             solution='loan = float(input("Loan (£): "))\nmonths = int(input("Months: "))\npayment = loan / months\nprint(f"Monthly payment: £{payment:.2f}")\nfor month in range(1, months + 1):\n    loan -= payment\n    print(f"Month {month}: £{abs(loan):.2f} left")',
             out="Loan (£): 600\nMonths: 4\nMonthly payment: £150.00\nMonth 1: £450.00 left\nMonth 2: £300.00 left\nMonth 3: £150.00 left\nMonth 4: £0.00 left", sample_lines=2,
             tests=[T("two", "run_program('100\\n2\\n')", "Loan (£): 100\nMonths: 2\nMonthly payment: £50.00\nMonth 1: £50.00 left\nMonth 2: £0.00 left", hidden=True)],
             hints=["payment = loan / months", "range(1, months + 1)"]),
    ],
    challenge=challenge("Intermediate", "Triangle of stars",
        "Ask for a height and print a right-angled triangle of `*` with one loop and string repetition:\n\n```\nHeight: 4\n*\n**\n***\n****\n```",
        requirements=["One for loop with range."], constraints=RNG + INP, starter="", stdin="4\n",
        solution='h = int(input("Height: "))\nfor i in range(1, h + 1):\n    print("*" * i)', out="Height: 4\n*\n**\n***\n****",
        tests=[T("one", "run_program('1\\n')", "Height: 1\n*", hidden=True), T("range", USES_RANGE, True, hidden=True)],
        hints=["range(1, h + 1)", "\"*\" * i"]),
)

L4 = lesson(
    title="break",
    minutes=40,
    objectives=[
        "End a loop early with `break`.",
        "Use `break` to stop a search once the answer is found.",
        "Write `while True:` loops that end with `break`.",
        "Know that `break` leaves only the innermost loop.",
        "Decide when a condition is clearer than a `break`.",
    ],
    intro=P("""
        Sometimes you know partway through a loop that there's no point continuing: the item you were searching for has been found, the user typed `quit`, the money has run out.

        `break` stops the loop **immediately**, and the program carries on after it.
    """),
    definition=P("""
        **`break`** is a statement that ends the loop it is in, straight away. The rest of the body is skipped, no further iterations run, and execution continues with the first line after the loop.

        ```
        for item in items:
            if found_it:
                break
            ...
        # continues here
        ```
    """),
    why=P("""
        - **Searching**: stop at the first match instead of checking everything.
        - **Menus and games**: `while True:` with a `break` when the user quits.
        - **Input loops**: ask, check, break when it's valid, so the input is read in one place.
        - **Safety limits**: stop when a maximum is reached.
    """),
    how=P("""
        `break` is almost always inside an `if`: on its own it would end the loop on the first iteration.

        In a **`while True:`** loop the condition is always true, so a `break` is the only way out. This pattern avoids asking for input twice:

        ```
        while True:
            text = input("Command: ")
            if text == "quit":
                break
            print("You typed", text)
        ```

        `break` only leaves the **innermost** loop it's in (nested loops come in lesson 7). It's a `SyntaxError` outside a loop.
    """),
    syntax=dict(
        code=D('''
            for n in [4, 9, 15, 7]:
                if n > 10:
                    print("First over 10:", n)
                    break
            print("Search over")
        '''),
        notes=[
            "`break` sits inside an `if`.",
            "It ends the loop at once; 7 is never checked.",
            "The program continues after the loop.",
            "It is a statement on its own line.",
        ],
    ),
    explanation=[
        dict(heading="Stopping a search", body=P("""
            ```
            for n in [4, 9, 15, 7]:
                print("checking", n)
                if n > 10:
                    break
            ```

            prints checking 4, checking 9, checking 15, then stops. Without `break` it would also check 7.
        """)),
        dict(heading="while True with break", body=P("""
            `while True:` reads as "repeat forever", and the `break` decides when "forever" ends. It's ideal when the exit test belongs in the middle of the body, after reading input:

            ```
            while True:
                age = input("Age: ")
                if age.isdigit():
                    break
                print("Digits only, please")
            ```
        """)),
        dict(heading="Remembering what was found", body=P("""
            After a search, you usually need to know **whether** something was found. Set a variable before the loop and change it before breaking:

            ```
            found = None
            for word in words:
                if word.startswith("p"):
                    found = word
                    break
            ```

            Lesson 8 shows another way: the loop's `else`.
        """)),
        dict(heading="break in for and while", body=P("""
            `break` works the same in both. In a `for` loop it stops before the sequence ends; in a `while` loop it stops even though the condition is still true. Either way, the lines after `break` in the body don't run.
        """)),
        dict(heading="Condition or break?", body=P("""
            If the stop test is naturally at the **top** and simple, put it in the `while` condition. Use `break` when the test comes in the middle, or when a search should stop early. Several `break`s in one loop can make it hard to follow.
        """)),
    ],
    examples=[
        example("First match", '''
            for n in [4, 9, 15, 7]:
                print("checking", n)
                if n > 10:
                    break
            print("done")
        ''', "checking 4\nchecking 9\nchecking 15\ndone", [
            "Go through the numbers.",
            "Show progress.",
            "Is this the one?",
            "Stop now: 7 is never checked.",
            "Continues here.",
        ]),
        example("Menu loop", '''
            while True:
                command = input("Command: ").strip().lower()
                if command == "quit":
                    break
                print("You chose", command)
            print("Bye")
        ''', "Command: play\nYou chose play\nCommand: QUIT\nBye", [
            "Repeat until a break.",
            "Read in one place.",
            "The way out.",
            "",
            "Skipped on the quit round.",
            "After the loop.",
        ], stdin="play\nQUIT\n"),
        example("Valid input", '''
            while True:
                text = input("Age: ")
                if text.isdigit():
                    break
                print("Digits only, please")
            print("Age is", int(text))
        ''', "Age: ten\nDigits only, please\nAge: 10\nAge is 10", [
            "Repeat forever...",
            "Ask.",
            "Good answer?",
            "...until it is.",
            "Only for bad answers.",
            "text is valid here.",
        ], stdin="ten\n10\n"),
        example("Remember the result", '''
            words = ["apple", "kiwi", "pear", "plum"]
            found = None
            for word in words:
                if word.startswith("p"):
                    found = word
                    break
            print("First p-word:", found)
        ''', "First p-word: pear", [
            "Some words.",
            "Nothing found yet.",
            "Search.",
            "Match?",
            "Remember it...",
            "...and stop.",
            "plum is never checked.",
        ]),
        example("Running out", '''
            balance = 10
            for price in [3, 4, 5, 2]:
                if price > balance:
                    print("Can't afford", price)
                    break
                balance -= price
                print("Bought", price, "left", balance)
        ''', "Bought 3 left 7\nBought 4 left 3\nCan't afford 5", [
            "Money available.",
            "Items in order.",
            "Too expensive?",
            "Say so...",
            "...and stop shopping.",
            "Pay.",
            "Report.",
        ]),
    ],
    applications=[
        dict(title="Search", body="Find the first matching record and stop."),
        dict(title="Menus", body="Loop until the user picks Quit."),
        dict(title="Games", body="End the round when the player wins."),
        dict(title="Limits", body="Stop when the budget or time runs out."),
    ],
    comparison=dict(
        title="Two ways to end an input loop",
        intro="Both keep asking until the user types quit.",
        columns=["", "Condition", "`while True` + `break`"],
        rows=[
            ["input() calls", "two (before and inside)", "one"],
            ["Exit test", "at the top", "wherever it fits"],
            ["Risk", "forgetting to ask again", "forgetting the break"],
            ["Best for", "simple tests", "tests after reading input"],
        ],
    ),
    mistakes=[
        mistake("break without an if", '''
            for n in numbers:
                print(n)
                break        # always stops after one
        ''', '''
            for n in numbers:
                print(n)
                if n < 0:
                    break
        ''', "An unconditional break ends the first iteration."),
        mistake("while True with no break", '''
            while True:
                cmd = input("> ")
                print(cmd)
        ''', '''
            while True:
                cmd = input("> ")
                if cmd == "quit":
                    break
                print(cmd)
        ''', "Without a break, while True never ends."),
        mistake("Code after break", '''
            if n > 10:
                break
                print("found")   # never runs
        ''', '''
            if n > 10:
                print("found")
                break
        ''', "Lines after break in the same block are skipped."),
        mistake("break outside a loop", '''
            if answer == "no":
                break
        ''', '''
            while True:
                if answer == "no":
                    break
        ''', "break only works inside a loop: SyntaxError."),
    ],
    best=[
        "Put `break` inside an `if`.",
        "Use `while True:` + `break` when the test comes after reading input.",
        "Record what you found before breaking.",
        "Keep to one or two breaks per loop.",
        "Use the loop condition when the test is simple and at the top.",
    ],
    summary=[
        "`break` ends the loop immediately.",
        "The rest of the body and the remaining iterations are skipped.",
        "It works in both `for` and `while` loops.",
        "`while True:` loops end with `break`.",
        "`break` leaves only the innermost loop.",
    ],
    quiz=[
        output('''
            for n in [1, 2, 3, 4]:
                if n == 3:
                    break
                print(n)
        ''', ["1\n2", "1\n2\n3", "1\n2\n4"], 0, "The loop stops before printing 3.",
            whys={1: "break comes before the print.", 2: "break ends the loop; 4 isn't reached."}, topic="Stopping a search"),
        output('''
            n = 0
            while True:
                n += 4
                if n > 10:
                    break
            print(n)
        ''', ["12", "10", "8"], 0, "4, 8, 12; 12 is the first over 10.",
            whys={1: "10 isn't a multiple of 4.", 2: "8 isn't over 10."}, topic="while True with break"),
        output('''
            for ch in "python":
                if ch == "h":
                    break
            print(ch)
        ''', ["h", "n", "t"], 0, "The loop variable keeps the value it had at the break.",
            whys={1: "The loop stopped at h.", 2: "h comes after t."}, topic="Remembering what was found"),
        output('''
            count = 0
            for n in range(100):
                count += 1
                if n == 4:
                    break
            print(count)
        ''', ["5", "4", "100"], 0, "n = 0, 1, 2, 3, 4: five iterations.",
            whys={1: "n starts at 0.", 2: "break stops it early."}, topic="break in for and while"),
        choice("What does `break` do?", ["Ends the innermost loop immediately", "Skips to the next iteration", "Ends the whole program", "Ends every loop it is inside"], 0,
               "It leaves the loop it's directly in.",
               whys={1: "That's continue.", 2: "Only the loop ends.", 3: "Only the innermost one."}, topic="break in for and while"),
        error('''
            answer = "no"
            if answer == "no":
                break
            print("next")
        ''', 2, "break must be inside a loop.", raises="SyntaxError", topic="break in for and while"),
        blanks("Complete the loop so it doubles n until it is over 50.", '''
            n = 3
            ___ True:
                n = n * 2
                if n > 50:
                    ___
            print(n)
        ''', ["while", "break", "for", "continue"], ["while", "break"], "while True with a break.", expect="96", topic="while True with break"),
        match([["break", "Leaves the loop now"], ["while True:", "Repeats until a break"], ["found = None", "Records that nothing was found yet"], ["Lines after break", "Never run in that iteration"]],
              prompt="Match each piece to what it does.", topic="Remembering what was found"),
        arrange("Arrange the lines so the program prints `first even: 8`.", ["for n in [3, 8, 5, 10]:", "    if n % 2 == 0:", '        print("first even:", n)', "        break"],
                "Loop, test, print, then break.", expect="first even: 8", topic="Stopping a search"),
        write("Loop over `[5, 12, 3, 20]` and print only the first number greater than 10, then stop.", "12", '''
            for n in [5, 12, 3, 20]:
                if n > 10:
                    print(n)
                    break
        ''', "for n in [5, 12, 3, 20]:\n    if n > 10:\n        print(n)\n        break", topic="Stopping a search"),
    ],
    tasks=[
        task("easy", "First negative", "Print the first negative number in the list and stop:\n\n```\nFirst negative: -2\n```",
             requirements=["Use break."], constraints=BRK, starter="numbers = [4, 7, -2, 9, -5]\n",
             solution='numbers = [4, 7, -2, 9, -5]\nfor n in numbers:\n    if n < 0:\n        print("First negative:", n)\n        break', out="First negative: -2", tests=[T("break", HAS_BREAK, True, hidden=True)], hints=["if n < 0:", "break after printing."]),
        task("easy", "Stop at stop", "Print each word until the word `stop` (which isn't printed):\n\n```\nred\ngreen\n```",
             requirements=["Use break."], constraints=BRK, starter='words = ["red", "green", "stop", "blue"]\n',
             solution='words = ["red", "green", "stop", "blue"]\nfor word in words:\n    if word == "stop":\n        break\n    print(word)', out="red\ngreen", tests=[T("break", HAS_BREAK, True, hidden=True)], hints=["Check before printing.", "break when it's stop."]),
        task("easy", "First multiple of 7", "Use `range(50, 100)` and break to find the first multiple of 7 from 50:\n\n```\n56\n```",
             requirements=["Use range and break."], constraints=BRK, starter="",
             solution="for n in range(50, 100):\n    if n % 7 == 0:\n        print(n)\n        break", out="56", tests=[T("break", HAS_BREAK, True, hidden=True)], hints=["n % 7 == 0", "break after printing."]),
        task("easy", "Quit command", "Repeat what the user types in capitals until they type `quit`:\n\n```\n> hello\nHELLO\n> quit\n```",
             requirements=["Use while True and break."], constraints=BRK + INP, starter="", stdin="hello\nquit\n",
             solution='while True:\n    text = input("> ")\n    if text == "quit":\n        break\n    print(text.upper())', out="> hello\nHELLO\n> quit",
             tests=[T("at once", "run_program('quit\\n')", "> quit", hidden=True), T("break", HAS_BREAK, True, hidden=True)], hints=["while True:", "break on quit."]),
        task("easy", "Find the letter", "Find the position of the first `e` in the word with range and break (no `.find()` or `.index()`):\n\n```\nFirst e at 7\n```",
             requirements=["No `.find()` or `.index()`."], constraints=BRK, starter='word = "python expert"\n',
             solution='word = "python expert"\nfor i in range(len(word)):\n    if word[i] == "e":\n        print("First e at", i)\n        break', out="First e at 7", tests=[T("no find", "_calls('find') + _calls('index')", 0, hidden=True)], hints=["range(len(word))", "break at the first e."]),
        task("intermediate", "Valid number", "Keep asking until the user types a whole number, using while True and break, then print it doubled:\n\n```\nNumber: five\nNot a number\nNumber: 5\nDoubled: 10\n```",
             requirements=["One input() call."], constraints=BRK + INP, starter="", stdin="five\n5\n",
             solution='while True:\n    text = input("Number: ")\n    if text.isdigit():\n        break\n    print("Not a number")\nprint("Doubled:", int(text) * 2)', out="Number: five\nNot a number\nNumber: 5\nDoubled: 10",
             tests=[T("first", "run_program('21\\n')", "Number: 21\nDoubled: 42", hidden=True), T("one input", "_calls('input')", 1, hidden=True)], hints=["while True:", "break when isdigit()."]),
        task("intermediate", "Is it there?", "Ask for a name and search the guest list with break. Print `Found at position N` (from 1) or `Not on the list`:\n\n```\nName: Cy\nFound at position 3\n```",
             requirements=["No `in` test on the list and no `.index()`."], constraints=BRK + INP, starter='GUESTS = ["Ana", "Ben", "Cy", "Dee"]\n', stdin="Cy\n",
             solution='GUESTS = ["Ana", "Ben", "Cy", "Dee"]\nname = input("Name: ")\nposition = 0\nfor i in range(len(GUESTS)):\n    if GUESTS[i] == name:\n        position = i + 1\n        break\nif position:\n    print("Found at position", position)\nelse:\n    print("Not on the list")', out="Name: Cy\nFound at position 3",
             tests=[T("missing", "run_program('Eve\\n')", "Name: Eve\nNot on the list", hidden=True), T("first", "run_program('Ana\\n')", "Name: Ana\nFound at position 1", hidden=True), T("no index", "_calls('index')", 0, hidden=True)],
             hints=["position = 0 means not found.", "Record i + 1, then break."]),
        task("intermediate", "Budget shopping", "Buy items in order until one is too expensive:\n\n```\nBudget (£): 10\nBought apples, £7.00 left\nBought bread, £5.50 left\nCan't afford cheese\n```",
             requirements=["Use break."], constraints=BRK + INP, starter='ITEMS = ["apples", "bread", "cheese", "milk"]\nPRICES = [3.00, 1.50, 6.00, 1.00]\n', stdin="10\n",
             solution='ITEMS = ["apples", "bread", "cheese", "milk"]\nPRICES = [3.00, 1.50, 6.00, 1.00]\nbudget = float(input("Budget (£): "))\nfor i in range(len(ITEMS)):\n    if PRICES[i] > budget:\n        print("Can\'t afford", ITEMS[i])\n        break\n    budget -= PRICES[i]\n    print(f"Bought {ITEMS[i]}, £{budget:.2f} left")',
             out="Budget (£): 10\nBought apples, £7.00 left\nBought bread, £5.50 left\nCan't afford cheese",
             tests=[T("rich", "run_program('20\\n')", "Budget (£): 20\nBought apples, £17.00 left\nBought bread, £15.50 left\nBought cheese, £9.50 left\nBought milk, £8.50 left", hidden=True), T("poor", "run_program('2\\n')", "Budget (£): 2\nCan't afford apples", hidden=True)],
             hints=["Check before paying.", "Use the index for both lists."]),
        task("intermediate", "Three tries", "The PIN is 4321. Allow at most 3 tries with a for loop; break on success. Print `Welcome` or, after three wrong tries, `Card blocked`:\n\n```\nPIN: 1111\nPIN: 4321\nWelcome\n```",
             requirements=["Use for, range and break."], constraints=BRK + INP, starter='PIN = "4321"\n', stdin="1111\n4321\n",
             solution='PIN = "4321"\nok = False\nfor _ in range(3):\n    if input("PIN: ") == PIN:\n        ok = True\n        break\nif ok:\n    print("Welcome")\nelse:\n    print("Card blocked")', out="PIN: 1111\nPIN: 4321\nWelcome",
             tests=[T("blocked", "run_program('1\\n2\\n3\\n4321\\n')", "PIN: 1\nPIN: 2\nPIN: 3\nCard blocked", hidden=True), T("first", "run_program('4321\\n')", "PIN: 4321\nWelcome", hidden=True)],
             hints=["for _ in range(3):", "ok = True before break."]),
        task("intermediate", "Total until negative", "Add up numbers with while True until a negative number is typed (it isn't added). Then print the count and total:\n\n```\nNumber: 4\nNumber: 10\nNumber: -1\n2 numbers, total 14\n```",
             requirements=["Use while True and break."], constraints=BRK + INP, starter="", stdin="4\n10\n-1\n",
             solution='count = 0\ntotal = 0\nwhile True:\n    n = int(input("Number: "))\n    if n < 0:\n        break\n    count += 1\n    total += n\nprint(count, "numbers, total", total)', out="Number: 4\nNumber: 10\nNumber: -1\n2 numbers, total 14", sample_lines=2,
             tests=[T("none", "run_program('-5\\n')", "Number: -5\n0 numbers, total 0", hidden=True), T("zero counts", "run_program('0\\n3\\n-2\\n')", "Number: 0\nNumber: 3\nNumber: -2\n2 numbers, total 3", hidden=True)],
             hints=["break when n < 0.", "Count after the check."]),
        task("advanced", "Smallest divisor", "Find the smallest divisor of a number greater than 1 (so primes give themselves):\n\n```\nNumber: 91\nSmallest divisor: 7\n```",
             requirements=["Use range and break."], constraints=BRK + INP, starter="", stdin="91\n",
             solution='n = int(input("Number: "))\nfor d in range(2, n + 1):\n    if n % d == 0:\n        print("Smallest divisor:", d)\n        break', out="Number: 91\nSmallest divisor: 7",
             tests=[T("prime", "run_program('13\\n')", "Number: 13\nSmallest divisor: 13", hidden=True), T("even", "run_program('100\\n')", "Number: 100\nSmallest divisor: 2", hidden=True)],
             hints=["range(2, n + 1)", "The first divisor found is the smallest."]),
        task("advanced", "Running total limit", "Read numbers with while True. Stop when the user types `end` or when the total would go over 100 (that number is not added; print `Limit reached`). Then print the total:\n\n```\nNumber: 40\nNumber: 50\nNumber: 30\nLimit reached\nTotal: 90\n```",
             requirements=["Two breaks are allowed."], constraints=BRK + INP, starter="LIMIT = 100\n", stdin="40\n50\n30\n",
             solution='LIMIT = 100\ntotal = 0\nwhile True:\n    text = input("Number: ")\n    if text == "end":\n        break\n    n = int(text)\n    if total + n > LIMIT:\n        print("Limit reached")\n        break\n    total += n\nprint("Total:", total)',
             out="Number: 40\nNumber: 50\nNumber: 30\nLimit reached\nTotal: 90", sample_lines=2,
             tests=[T("end", "run_program('10\\n20\\nend\\n')", "Number: 10\nNumber: 20\nNumber: end\nTotal: 30", hidden=True), T("exact", "run_program('100\\nend\\n')", "Number: 100\nNumber: end\nTotal: 100", hidden=True)],
             hints=["Check end first.", "Test total + n before adding."]),
        task("advanced", "First repeated letter", "Find the first letter that has already appeared earlier in the word:\n\n```\nWord: programming\nFirst repeat: r\n```\n\nPrint `No repeats` if every letter is different.",
             requirements=["Build a string of seen letters; use break."], constraints=BRK + INP, starter="", stdin="programming\n",
             solution='word = input("Word: ")\nseen = ""\nrepeat = ""\nfor ch in word:\n    if ch in seen:\n        repeat = ch\n        break\n    seen += ch\nif repeat:\n    print("First repeat:", repeat)\nelse:\n    print("No repeats")', out="Word: programming\nFirst repeat: r",
             tests=[T("none", "run_program('python\\n')", "Word: python\nNo repeats", hidden=True), T("late", "run_program('abcda\\n')", "Word: abcda\nFirst repeat: a", hidden=True)],
             hints=["seen = \"\"", "if ch in seen: break"]),
        task("debugging", "Fix: stops too soon", "This should print every number until the first 0, but prints only one. Fix it:\n\n```\n5\n3\n8\n```",
             requirements=["Keep the break."], constraints=BRK, starter="for n in [5, 3, 8, 0, 4]:\n    print(n)\n    break\n",
             solution="for n in [5, 3, 8, 0, 4]:\n    if n == 0:\n        break\n    print(n)", out="5\n3\n8", tests=[T("break", HAS_BREAK, True, hidden=True)], hints=["break needs an if.", "Test before printing."]),
        task("debugging", "Fix: the endless menu", "This menu never ends when the user types `q`. Fix it:\n\n```\nChoice: a\nYou picked a\nChoice: q\nGoodbye\n```",
             requirements=["Keep while True."], constraints=BRK + INP, starter='while True:\n    choice = input("Choice: ")\n    if choice == "q":\n        print("Goodbye")\n    print("You picked", choice)\n', stdin="a\nq\n",
             solution='while True:\n    choice = input("Choice: ")\n    if choice == "q":\n        print("Goodbye")\n        break\n    print("You picked", choice)', out="Choice: a\nYou picked a\nChoice: q\nGoodbye",
             tests=[T("quit", "run_program('q\\n')", "Choice: q\nGoodbye", hidden=True)], hints=["Nothing leaves the loop.", "Add break after Goodbye."]),
        task("real-world", "Parking barrier", "A car park has 3 free spaces. Read number plates until `close` or the car park is full. Print `Welcome, PLATE (N left)` for each car, and `Car park full` when the last space is taken:\n\n```\nPlate: AB12\nWelcome, AB12 (2 left)\nPlate: CD34\nWelcome, CD34 (1 left)\nPlate: EF56\nWelcome, EF56 (0 left)\nCar park full\n```",
             requirements=["Use while True and break."], constraints=BRK + INP, starter="SPACES = 3\n", stdin="AB12\nCD34\nEF56\n",
             solution='SPACES = 3\nfree = SPACES\nwhile True:\n    plate = input("Plate: ").strip().upper()\n    if plate == "CLOSE":\n        break\n    free -= 1\n    print(f"Welcome, {plate} ({free} left)")\n    if free == 0:\n        print("Car park full")\n        break',
             out="Plate: AB12\nWelcome, AB12 (2 left)\nPlate: CD34\nWelcome, CD34 (1 left)\nPlate: EF56\nWelcome, EF56 (0 left)\nCar park full", sample_lines=2,
             tests=[T("close", "run_program('xy99\\nclose\\n')", "Plate: xy99\nWelcome, XY99 (2 left)\nPlate: close", hidden=True)],
             hints=["Upper-case the plate.", "Break when free reaches 0."]),
    ],
    challenge=challenge("Intermediate", "Number guessing",
        "The secret is 17. Keep asking for guesses with while True, saying `Too low` or `Too high`, until it's right. Then print how many guesses it took:\n\n```\nGuess: 10\nToo low\nGuess: 20\nToo high\nGuess: 17\nCorrect in 3 guesses!\n```",
        requirements=["Use while True and break."], constraints=BRK + INP, starter="SECRET = 17\n", stdin="10\n20\n17\n",
        solution='SECRET = 17\nguesses = 0\nwhile True:\n    guess = int(input("Guess: "))\n    guesses += 1\n    if guess == SECRET:\n        break\n    if guess < SECRET:\n        print("Too low")\n    else:\n        print("Too high")\nprint(f"Correct in {guesses} guesses!")',
        out="Guess: 10\nToo low\nGuess: 20\nToo high\nGuess: 17\nCorrect in 3 guesses!", sample_lines=2,
        tests=[T("first", "run_program('17\\n')", "Guess: 17\nCorrect in 1 guesses!", hidden=True), T("break", HAS_BREAK, True, hidden=True)],
        hints=["Count every guess.", "break when it's right."]),
)

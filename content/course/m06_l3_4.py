"""Module 06, lessons 3-4: if-else and if-elif-else."""
from lib import *

ELS = ["Use what you know so far plus `if` and `else`. No `elif` yet (next lesson).",
       "Spelling, spaces and capital letters in the output must match exactly."]
ELI = ["Use what you know so far plus `if`, `elif` and `else`.",
       "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]
HAS_ELSE = "any(n.orelse for n in __import__('ast').walk(_tree()) if type(n).__name__ == 'If')"
ELIFS = "sum(type(n).__name__ == 'If' and len(n.orelse) == 1 and type(n.orelse[0]).__name__ == 'If' for n in __import__('ast').walk(_tree()))"

L3 = lesson(
    title="if-else",
    minutes=40,
    objectives=[
        "Choose between two blocks with `if` and `else`.",
        "Explain why exactly one of the two blocks runs.",
        "Replace two opposite `if` statements with one `if-else`.",
        "Set a variable in both branches and use it afterwards.",
        "Validate input and report either success or a problem.",
    ],
    intro=P("""
        An `if` on its own does something **or nothing**. Often you need "this **or** that": pass or fail, in stock or sold out, correct or try again.

        `else` gives the `if` a second block that runs exactly when the condition is false.
    """),
    definition=P("""
        An **if-else** statement runs one of two blocks:

        ```
        if condition:
            block A     # when the condition is truthy
        else:
            block B     # otherwise
        ```

        Exactly one block runs, never both and never neither. `else` has no condition of its own, and it lines up with its `if`.
    """),
    why=P("""
        - **Two outcomes**: pass/fail, win/lose, valid/invalid.
        - **Clearer than two ifs**: one condition, written once, so the two branches can't both run or both be skipped by mistake.
        - **Guaranteed values**: a variable set in both branches always exists afterwards.
    """),
    how=P("""
        Python evaluates the condition once. If truthy, it runs the `if` block and jumps past the `else` block. If falsy, it skips the `if` block and runs the `else` block. Either way, execution continues after the whole statement.

        Compare with two separate ifs:

        ```
        if score >= 50:
            print("Pass")
        if score < 50:
            print("Fail")
        ```

        This works, but repeats the condition in reverse, and it's easy to get the boundary wrong (`< 50` vs `<= 50`). `else` can't get it wrong.
    """),
    syntax=dict(
        code=D('''
            score = int(input("Score: "))

            if score >= 50:
                result = "Pass"
                print("Well done!")
            else:
                result = "Fail"
                print("Try again.")

            print("Result:", result)    # result always exists
        '''),
        notes=[
            "`else:` has no condition and ends with a colon.",
            "It lines up with `if`.",
            "Both blocks can contain several lines.",
            "Exactly one block runs.",
        ],
    ),
    explanation=[
        dict(heading="Exactly one branch", body=P("""
            For any value, one of the two blocks runs. There's no case where both run and no case where neither does. That's the main difference from writing two `if` statements.
        """)),
        dict(heading="Setting values in both branches", body=P("""
            ```
            if age >= 18:
                ticket = "Adult"
            else:
                ticket = "Child"
            print(ticket)
            ```

            Because one branch always runs, `ticket` always exists. With a single `if`, you'd need a default first.
        """)),
        dict(heading="Choosing the condition", body=P("""
            Put the **positive** or more common case in the `if` when you can: `if is_valid:` reads better than `if not is_valid:`. Both are correct; readability decides.
        """)),
        dict(heading="Validation with else", body=P("""
            ```
            text = input("Age: ")
            if text.isdigit():
                age = int(text)
                print("Next year:", age + 1)
            else:
                print("Please type a whole number.")
            ```

            The risky `int()` only runs in the branch where it's safe.
        """)),
        dict(heading="Code after the statement", body=P("""
            Lines indented to the level of `if` and `else` after the whole statement run in every case. Put shared work there rather than copying it into both branches.
        """)),
    ],
    examples=[
        example("Pass or fail", '''
            score = int(input("Score: "))
            if score >= 50:
                print("Pass")
            else:
                print("Fail")
        ''', "Score: 42\nFail", [
            "Read a score.",
            "42 >= 50 is False...",
            "...so this is skipped...",
            "...and the else block...",
            "...runs instead.",
        ], stdin="42\n"),
        example("Even or odd", '''
            n = 7
            if n % 2 == 0:
                print(n, "is even")
            else:
                print(n, "is odd")
        ''', "7 is odd", [
            "An odd number.",
            "Remainder 1, so the condition is False.",
            "Skipped.",
            "Otherwise...",
            "...this runs.",
        ]),
        example("Setting a value both ways", '''
            age = 15
            if age >= 18:
                ticket = "Adult"
            else:
                ticket = "Child"
            print("Ticket:", ticket)
        ''', "Ticket: Child", [
            "An age.",
            "Under 18...",
            "...so this is skipped.",
            "",
            "ticket is set here.",
            "It exists either way.",
        ]),
        example("Safe conversion", '''
            text = input("Age: ")
            if text.isdigit():
                print("Next year:", int(text) + 1)
            else:
                print("Please type a whole number.")
        ''', "Age: twelve\nPlease type a whole number.", [
            "Read raw text.",
            "Only digits?",
            "int() is only reached when it's safe.",
            "Otherwise...",
            "...a friendly message, no crash.",
        ], stdin="twelve\n"),
        example("Shared code afterwards", '''
            stock = 0
            if stock > 0:
                print("In stock:", stock)
            else:
                print("Sold out")
            print("Thanks for visiting")
        ''', "Sold out\nThanks for visiting", [
            "Nothing left.",
            "Not above zero...",
            "",
            "",
            "...so this branch runs.",
            "After the statement: always runs.",
        ]),
    ],
    applications=[
        dict(title="Logins", body="Correct password: welcome; otherwise: try again."),
        dict(title="Shops", body="In stock: add to basket; otherwise: sold out."),
        dict(title="Games", body="Hit: score a point; otherwise: lose a life."),
        dict(title="Forms", body="Valid: save; otherwise: show an error."),
    ],
    comparison=dict(
        title="Two ifs or if-else?",
        intro="Both can print Pass or Fail.",
        columns=["", "Two `if`s", "`if-else`"],
        rows=[
            ["Condition written", "twice (once reversed)", "once"],
            ["Both could run", "yes, if the conditions overlap", "never"],
            ["Neither could run", "yes, if there's a gap", "never"],
            ["Use when", "the checks are independent", "exactly one of two outcomes"],
        ],
    ),
    mistakes=[
        mistake("A condition on else", '''
            if score >= 50:
                print("Pass")
            else score < 50:
                print("Fail")
        ''', '''
            if score >= 50:
                print("Pass")
            else:
                print("Fail")
        ''', "`else` never takes a condition: SyntaxError."),
        mistake("else not lined up", '''
            if x > 0:
                print("positive")
                else:
                print("not positive")
        ''', '''
            if x > 0:
                print("positive")
            else:
                print("not positive")
        ''', "`else` must line up with its `if`."),
        mistake("A gap between two ifs", '''
            if score > 50:
                print("Pass")
            if score < 50:
                print("Fail")       # 50 prints nothing!
        ''', '''
            if score >= 50:
                print("Pass")
            else:
                print("Fail")
        ''', "Two hand-written opposites can leave gaps; `else` can't."),
        mistake("Repeating shared code", '''
            if member:
                price = 8
                print("Price:", price)
            else:
                price = 10
                print("Price:", price)
        ''', '''
            if member:
                price = 8
            else:
                price = 10
            print("Price:", price)
        ''', "Move lines both branches share after the statement."),
    ],
    best=[
        "Use `if-else` whenever there are exactly two outcomes.",
        "Put the positive case first.",
        "Set a variable in both branches so it always exists.",
        "Move shared code after the statement.",
        "Test a value on each side of the boundary.",
    ],
    summary=[
        "`if ... else` runs exactly one of two blocks.",
        "`else` has no condition and lines up with `if`.",
        "It replaces two opposite `if` statements and avoids gaps.",
        "Variables set in both branches always exist afterwards.",
        "Code after the statement runs in every case.",
    ],
    quiz=[
        output('''
            x = 0
            if x > 0:
                print("positive")
            else:
                print("not positive")
        ''', ["not positive", "positive", "positive\nnot positive"], 0, "0 > 0 is False, so else runs.",
            whys={1: "0 isn't greater than 0.", 2: "Only one branch runs."}, topic="Exactly one branch"),
        output('''
            n = 4
            if n % 2:
                print("odd")
            else:
                print("even")
        ''', ["even", "odd", "0"], 0, "4 % 2 is 0, which is falsy.",
            whys={1: "The remainder 0 is falsy.", 2: "The value isn't printed."}, topic="Exactly one branch"),
        output('''
            age = 20
            if age >= 18:
                t = "A"
            else:
                t = "C"
            print(t + "!")
        ''', ["A!", "C!", "An error"], 0, "The if branch sets t to \"A\".",
            whys={1: "20 >= 18 is True.", 2: "t is set in one of the branches."}, topic="Setting values in both branches"),
        output('''
            s = 50
            if s > 50:
                print("high")
            if s < 50:
                print("low")
            print("done")
        ''', ["done", "high\ndone", "low\ndone"], 0, "50 is neither above nor below 50: the gap.",
            whys={1: "50 > 50 is False.", 2: "50 < 50 is False."}, topic="Exactly one branch"),
        choice("What's wrong with `else x < 0:`?", ["else can't have a condition", "It needs brackets", "It should be else if", "Nothing"], 0,
               "else always means \"otherwise\".",
               whys={1: "Brackets don't help.", 2: "Python spells that elif (next lesson).", 3: "It's a SyntaxError."}, topic="Exactly one branch"),
        error('''
            x = 3
            if x > 5:
                print("big")
            else x <= 5:
                print("small")
        ''', 3, "else can't take a condition.", raises="SyntaxError", topic="Exactly one branch"),
        blanks("Complete the code so it prints `Sold out`.", '''
            stock = 0
            if stock > 0:
                print("Available")
            ___
                print("Sold out")
        ''', ["else:", "else", "if not:", "elif:"], ["else:"], "else with a colon.", expect="Sold out", topic="Exactly one branch"),
        match([["if", "Starts the decision"], ["else", "Runs when the condition is false"], ["The colon", "Ends both header lines"], ["Code after the statement", "Runs in every case"]],
              prompt="Match each part to its role.", topic="Code after the statement"),
        arrange("Arrange the lines so the program prints `Child`.", ["age = 9", "if age >= 18:", '    print("Adult")', "else:", '    print("Child")'],
                "The condition, then each branch with its block.", expect="Child", topic="Exactly one branch"),
        write("With `n = 5`, print `odd` or `even` using if-else.", "odd", '''
            n = 5
            if n % 2 == 0:
                print("even")
            else:
                print("odd")
        ''', 'n = 5\nif n % 2 == 0:\n    print("even")\nelse:\n    print("odd")', topic="Exactly one branch"),
    ],
    tasks=[
        task("easy", "Pass or fail", "With `score = 47`, print `Pass` if it's 50 or more, otherwise `Fail`:\n\n```\nFail\n```",
             requirements=["Use if-else."], constraints=ELS, starter="score = 47\n",
             solution='score = 47\nif score >= 50:\n    print("Pass")\nelse:\n    print("Fail")', out="Fail", tests=[T("uses else", HAS_ELSE, True, hidden=True)], hints=["else:", "Line it up with if."]),
        task("easy", "Positive?", "With `n = -3`, print `positive` if it's above zero, otherwise `zero or negative`:\n\n```\nzero or negative\n```",
             requirements=["Use if-else."], constraints=ELS, starter="n = -3\n",
             solution='n = -3\nif n > 0:\n    print("positive")\nelse:\n    print("zero or negative")', out="zero or negative", tests=[T("uses else", HAS_ELSE, True, hidden=True)], hints=["n > 0", "else covers 0 too."]),
        task("easy", "Ticket type", "With `age = 16`, set `ticket` to `Adult` (18+) or `Junior` in the two branches, then print it outside:\n\n```\nTicket: Junior\n```",
             requirements=["Set the variable in both branches; one print after."], constraints=ELS, starter="age = 16\n",
             solution='age = 16\nif age >= 18:\n    ticket = "Adult"\nelse:\n    ticket = "Junior"\nprint("Ticket:", ticket)', out="Ticket: Junior", tests=[T("one print", "_calls('print')", 1, hidden=True)], hints=["ticket = ... in each branch.", "print after the statement."]),
        task("easy", "Stock check", "With `stock = 0`, print `In stock: <n>` or `Sold out`, then always `Thank you`:\n\n```\nSold out\nThank you\n```",
             requirements=["Use if-else."], constraints=ELS, starter="stock = 0\n",
             solution='stock = 0\nif stock > 0:\n    print("In stock:", stock)\nelse:\n    print("Sold out")\nprint("Thank you")', out="Sold out\nThank you", tests=[T("uses else", HAS_ELSE, True, hidden=True)], hints=["stock > 0", "Thank you goes after."]),
        task("easy", "Login", "With `PASSWORD = \"sesame\"` and `attempt = \"Sesame\"`, print `Welcome` or `Wrong password` (case matters):\n\n```\nWrong password\n```",
             requirements=["Use if-else."], constraints=ELS, starter='PASSWORD = "sesame"\nattempt = "Sesame"\n',
             solution='PASSWORD = "sesame"\nattempt = "Sesame"\nif attempt == PASSWORD:\n    print("Welcome")\nelse:\n    print("Wrong password")', out="Wrong password", tests=[T("uses else", HAS_ELSE, True, hidden=True)], hints=["attempt == PASSWORD", "Case-sensitive."]),
        task("intermediate", "Even or odd", "Ask for a whole number and print whether it's even or odd:\n\n```\nNumber: 13\n13 is odd\n```",
             requirements=["Use if-else."], constraints=ELS + INP, starter="", stdin="13\n",
             solution='n = int(input("Number: "))\nif n % 2 == 0:\n    print(n, "is even")\nelse:\n    print(n, "is odd")', out="Number: 13\n13 is odd",
             tests=[T("even", "run_program('0\\n')", "Number: 0\n0 is even", hidden=True), T("negative", "run_program('-4\\n')", "Number: -4\n-4 is even", hidden=True)], hints=["n % 2 == 0", "else: odd"]),
        task("intermediate", "Safe age", "Ask for an age as text. If it's all digits, print the age in 10 years; otherwise print an error:\n\n```\nAge: 12\nIn 10 years: 22\n```",
             requirements=["Only call `int()` in the safe branch."], constraints=ELS + INP, starter="", stdin="12\n",
             solution='text = input("Age: ")\nif text.isdigit():\n    print("In 10 years:", int(text) + 10)\nelse:\n    print("Please type a whole number")', out="Age: 12\nIn 10 years: 22",
             tests=[T("words", "run_program('ten\\n')", "Age: ten\nPlease type a whole number", hidden=True)], hints=["text.isdigit()", "int() inside the if block."]),
        task("intermediate", "Bigger number", "Ask for two numbers and print the bigger one, or the second if they're equal, with if-else (no `max`):\n\n```\nFirst: 8\nSecond: 15\nBigger: 15\n```",
             requirements=["No `max()`."], constraints=ELS + INP, starter="", stdin="8\n15\n",
             solution='a = int(input("First: "))\nb = int(input("Second: "))\nif a > b:\n    bigger = a\nelse:\n    bigger = b\nprint("Bigger:", bigger)', out="First: 8\nSecond: 15\nBigger: 15", sample_lines=2,
             tests=[T("first bigger", "run_program('20\\n3\\n')", "First: 20\nSecond: 3\nBigger: 20", hidden=True), T("no max", "_calls('max')", 0, hidden=True)], hints=["if a > b:", "else: bigger = b"]),
        task("intermediate", "Delivery cost", "Delivery is free for orders of £40 or more, otherwise £3.99. Ask for the order total and print the delivery charge and the total:\n\n```\nOrder (£): 32.5\nDelivery: £3.99\nTotal: £36.49\n```",
             requirements=["Set `delivery` in both branches."], constraints=ELS + INP, starter="", stdin="32.5\n",
             solution='order = float(input("Order (£): "))\nif order >= 40:\n    delivery = 0\nelse:\n    delivery = 3.99\nprint(f"Delivery: £{delivery:.2f}")\nprint(f"Total: £{order + delivery:.2f}")', out="Order (£): 32.5\nDelivery: £3.99\nTotal: £36.49",
             tests=[T("free", "run_program('40\\n')", "Order (£): 40\nDelivery: £0.00\nTotal: £40.00", hidden=True)], hints=["order >= 40", "Format both with :.2f"]),
        task("intermediate", "Answer check", "Ask `What is 7 x 8?`. Print `Correct!` or `Not quite, it's 56` (spaces around the answer are fine):\n\n```\nWhat is 7 x 8? 54\nNot quite, it's 56\n```",
             requirements=["Compare the stripped text."], constraints=ELS + INP, starter="", stdin="54\n",
             solution='answer = input("What is 7 x 8? ").strip()\nif answer == "56":\n    print("Correct!")\nelse:\n    print("Not quite, it\'s 56")', out="What is 7 x 8? 54\nNot quite, it's 56",
             tests=[T("correct", "run_program('56\\n')", "What is 7 x 8? 56\nCorrect!", hidden=True)], hints=[".strip()", "Compare with \"56\"."]),
        task("advanced", "Divide safely", "Ask for two numbers. If the second is 0, print a message; otherwise print the result with 2 decimals:\n\n```\nTop: 10\nBottom: 4\nResult: 2.50\n```",
             requirements=["Never divide by zero."], constraints=ELS + INP, starter="", stdin="10\n4\n",
             solution='top = float(input("Top: "))\nbottom = float(input("Bottom: "))\nif bottom == 0:\n    print("Can\'t divide by zero")\nelse:\n    print(f"Result: {top / bottom:.2f}")', out="Top: 10\nBottom: 4\nResult: 2.50", sample_lines=2,
             tests=[T("zero", "run_program('5\\n0\\n')", "Top: 5\nBottom: 0\nCan't divide by zero", hidden=True)], hints=["if bottom == 0:", "Divide only in else."]),
        task("advanced", "Leap year days", "Ask for a year and print how many days it has (366 for leap years, 365 otherwise), using the leap-year rule from lesson 1:\n\n```\nYear: 2024\n2024 has 366 days\n```",
             requirements=["One if-else."], constraints=ELS + INP, starter="", stdin="2024\n",
             solution='year = int(input("Year: "))\nif year % 4 == 0 and year % 100 != 0 or year % 400 == 0:\n    days = 366\nelse:\n    days = 365\nprint(year, "has", days, "days")', out="Year: 2024\n2024 has 366 days",
             tests=[T("1900", "run_program('1900\\n')", "Year: 1900\n1900 has 365 days", hidden=True), T("2000", "run_program('2000\\n')", "Year: 2000\n2000 has 366 days", hidden=True)], hints=["The rule from lesson 1.", "days = 366 or 365"]),
        task("advanced", "Username check", "A username is valid when it's 3 to 12 characters and letters or digits only. Ask for one and print either `Username OK` or a single line naming both rules:\n\n```\nUsername: ana_li\nUse 3-12 letters or digits\n```",
             requirements=["Name the condition `valid` first."], constraints=ELS + INP, starter="", stdin="ana_li\n",
             solution='user = input("Username: ")\nvalid = 3 <= len(user) <= 12 and user.isalnum()\nif valid:\n    print("Username OK")\nelse:\n    print("Use 3-12 letters or digits")', out="Username: ana_li\nUse 3-12 letters or digits",
             tests=[T("ok", "run_program('ana2026\\n')", "Username: ana2026\nUsername OK", hidden=True), T("short", "run_program('ab\\n')", "Username: ab\nUse 3-12 letters or digits", hidden=True)], hints=["3 <= len(user) <= 12", "user.isalnum()"]),
        task("debugging", "Fix: else with a condition", "This doesn't run. Fix it:\n\n```\nCold\n```",
             requirements=["Keep both messages."], constraints=ELS, starter='temp = 8\nif temp >= 15:\n    print("Warm")\nelse temp < 15:\n    print("Cold")\n',
             solution='temp = 8\nif temp >= 15:\n    print("Warm")\nelse:\n    print("Cold")', out="Cold", hints=["else has no condition.", "else:"]),
        task("debugging", "Fix: the gap", "This prints nothing for exactly 18. Rewrite it with if-else so every age gets a message:\n\n```\nAge: 18\nAdult\n```",
             requirements=["Use if-else."], constraints=ELS + INP, starter='age = int(input("Age: "))\nif age > 18:\n    print("Adult")\nif age < 18:\n    print("Child")\n', stdin="18\n",
             solution='age = int(input("Age: "))\nif age >= 18:\n    print("Adult")\nelse:\n    print("Child")', out="Age: 18\nAdult",
             tests=[T("17", "run_program('17\\n')", "Age: 17\nChild", hidden=True), T("uses else", HAS_ELSE, True, hidden=True)], hints=["18 falls in the gap.", "if age >= 18: ... else: ..."]),
        task("real-world", "Overtime pay", "Pay is £12 an hour for the first 40 hours and £18 for each hour over 40. Ask for a whole number of hours and print the pay:\n\n```\nHours worked: 45\nOvertime hours: 5\nPay: £570.00\n```",
             requirements=["Use constants and if-else."], constraints=ELS + INP, starter="RATE = 12\nOVERTIME_RATE = 18\nNORMAL_HOURS = 40\n", stdin="45\n",
             solution='RATE = 12\nOVERTIME_RATE = 18\nNORMAL_HOURS = 40\nhours = int(input("Hours worked: "))\nif hours > NORMAL_HOURS:\n    extra = hours - NORMAL_HOURS\n    pay = NORMAL_HOURS * RATE + extra * OVERTIME_RATE\nelse:\n    extra = 0\n    pay = hours * RATE\nprint("Overtime hours:", extra)\nprint(f"Pay: £{pay:.2f}")',
             out="Hours worked: 45\nOvertime hours: 5\nPay: £570.00",
             tests=[T("no overtime", "run_program('30\\n')", "Hours worked: 30\nOvertime hours: 0\nPay: £360.00", hidden=True)], hints=["extra = hours - NORMAL_HOURS", "Set extra and pay in both branches."]),
    ],
    challenge=challenge("Intermediate", "Coin toss guess",
        "Ask for a guess (`heads` or `tails`, any case) and the actual toss. Print whether the guess was right and a matching message. Then always print the toss in capitals:\n\n```\nYour guess: Heads\nThe toss: tails\nWrong!\nBetter luck next time.\nIt was TAILS\n```",
        requirements=["Normalise both answers."], constraints=ELS + INP, starter="", stdin="Heads\ntails\n",
        solution='guess = input("Your guess: ").strip().lower()\ntoss = input("The toss: ").strip().lower()\nif guess == toss:\n    print("Right!")\n    print("Well called.")\nelse:\n    print("Wrong!")\n    print("Better luck next time.")\nprint("It was", toss.upper())',
        out="Your guess: Heads\nThe toss: tails\nWrong!\nBetter luck next time.\nIt was TAILS", sample_lines=2,
        tests=[T("right", "run_program('TAILS\\ntails\\n')", "Your guess: TAILS\nThe toss: tails\nRight!\nWell called.\nIt was TAILS", hidden=True)],
        hints=[".strip().lower() both.", "Two lines in each branch."]),
)

L4 = lesson(
    title="if-elif-else",
    minutes=45,
    objectives=[
        "Choose between three or more outcomes with `elif`.",
        "Explain that only the first true branch runs.",
        "Order conditions so ranges don't overlap wrongly.",
        "Decide when to include a final `else`.",
        "Turn grade boundaries and price bands into `elif` chains.",
    ],
    intro=P("""
        Many decisions have more than two outcomes. A grade can be A, B, C or fail. A traffic light is red, amber or green. A parcel is small, medium, large or too big.

        `elif` (short for "else if") adds as many extra conditions as you need, and Python picks **one** branch.
    """),
    definition=P("""
        An **if-elif-else chain** checks conditions in order and runs the block of the **first** one that is true:

        ```
        if condition1:
            block 1
        elif condition2:
            block 2
        elif condition3:
            block 3
        else:
            block 4      # none were true
        ```

        You can have any number of `elif`s. The `else` is optional: without it, possibly no block runs.
    """),
    why=P("""
        - **Bands and ranges**: grades, tax bands, shipping sizes, age groups.
        - **Menus**: option 1, 2, 3, or "invalid choice".
        - **One outcome guaranteed**: unlike several `if`s, at most one branch runs.
        - **Simpler conditions**: each `elif` already knows the earlier ones were false.
    """),
    how=P("""
        Python checks each condition from the top. The first truthy one wins: its block runs and **the rest of the chain is skipped**, even if later conditions are also true. If none is true, the `else` block runs (if there is one).

        Because earlier conditions are known to be false, later ones can be simpler:

        ```
        if score >= 70:
            grade = "A"
        elif score >= 60:      # here score is already known to be < 70
            grade = "B"
        ```

        Order matters. Checking `score >= 60` **before** `score >= 70` would give every A student a B.
    """),
    syntax=dict(
        code=D('''
            score = int(input("Score: "))

            if score >= 70:
                grade = "A"
            elif score >= 60:
                grade = "B"
            elif score >= 50:
                grade = "C"
            else:
                grade = "Fail"

            print("Grade:", grade)
        '''),
        notes=[
            "`elif` takes a condition and a colon.",
            "Only the first true branch runs.",
            "Order conditions from most to least specific.",
            "`else` catches everything left over.",
        ],
    ),
    explanation=[
        dict(heading="First true branch wins", body=P("""
            ```
            n = 100
            if n > 10:
                print("big")
            elif n > 50:
                print("huge")     # never reached for 100!
            ```

            Once `n > 10` is true, the chain is done. Always ask: "could an earlier condition steal this case?"
        """)),
        dict(heading="Ordering ranges", body=P("""
            For "at least" boundaries, go from the **highest** down. For "below" boundaries, go from the **lowest** up:

            ```
            if temp < 0:
                feel = "freezing"
            elif temp < 15:
                feel = "cold"
            elif temp < 25:
                feel = "mild"
            else:
                feel = "hot"
            ```
        """)),
        dict(heading="With or without else", body=P("""
            Use `else` when every possible value needs an outcome. Leave it out when "none of these" really should do nothing. For menus, an `else` that says "Invalid choice" catches typos.
        """)),
        dict(heading="elif chain or separate ifs?", body=P("""
            | | `elif` chain | Separate `if`s |
            |---|---|---|
            | Branches run | at most one | any number |
            | Later checks | skipped after a match | always checked |
            | Use for | one category | independent extras |
        """)),
        dict(heading="Menus", body=P("""
            ```
            choice = input("1) Start 2) Help 3) Quit: ")
            if choice == "1":
                print("Starting...")
            elif choice == "2":
                print("Help page")
            elif choice == "3":
                print("Bye")
            else:
                print("Invalid choice")
            ```

            The next lessons show two alternatives: the ternary expression for two-way values and `match-case` for menus like this.
        """)),
    ],
    examples=[
        example("Grades", '''
            score = int(input("Score: "))
            if score >= 70:
                print("A")
            elif score >= 60:
                print("B")
            elif score >= 50:
                print("C")
            else:
                print("Fail")
        ''', "Score: 64\nB", [
            "Read a score.",
            "64 >= 70? No.",
            "",
            "64 >= 60? Yes: this branch wins...",
            "...and prints B.",
            "Skipped: the chain is finished.",
            "",
            "",
            "",
        ], stdin="64\n"),
        example("Temperature bands", '''
            temp = 18
            if temp < 0:
                feel = "freezing"
            elif temp < 15:
                feel = "cold"
            elif temp < 25:
                feel = "mild"
            else:
                feel = "hot"
            print(f"{temp}°C feels {feel}")
        ''', "18°C feels mild", [
            "A spring day.",
            "Below 0? No.",
            "",
            "Below 15? No.",
            "",
            "Below 25? Yes.",
            "mild wins.",
            "Not reached.",
            "",
            "feel was set in exactly one branch.",
        ]),
        example("Wrong order", '''
            n = 100
            if n > 10:
                print("big")
            elif n > 50:
                print("huge")
        ''', "big", [
            "A large number.",
            "True first...",
            "...so big prints...",
            "...and this check never happens.",
            "",
        ]),
        example("Menu", '''
            choice = input("1) Tea 2) Coffee 3) Water: ")
            if choice == "1":
                print("Tea, coming up")
            elif choice == "2":
                print("Coffee, coming up")
            elif choice == "3":
                print("Water, coming up")
            else:
                print("Invalid choice")
        ''', "1) Tea 2) Coffee 3) Water: 5\nInvalid choice", [
            "A typed option.",
            "Not 1...",
            "",
            "...not 2...",
            "",
            "...not 3...",
            "",
            "...so else catches it.",
            "",
        ], stdin="5\n"),
        example("No else needed", '''
            points = 40
            if points >= 100:
                print("Gold")
            elif points >= 50:
                print("Silver")
            print("Points:", points)
        ''', "Points: 40", [
            "Not enough for a medal.",
            "No...",
            "",
            "...and no.",
            "",
            "No else: nothing extra prints. This line always runs.",
        ]),
    ],
    applications=[
        dict(title="Grading", body="Marks turned into grades."),
        dict(title="Pricing", body="Tickets priced by age band; postage by weight band."),
        dict(title="Menus", body="Choosing an action from a typed option."),
        dict(title="Status lights", body="Green, amber or red depending on a measurement."),
    ],
    comparison=dict(
        title="Three ways to decide",
        intro="Which statement fits the number of outcomes?",
        columns=["Statement", "Outcomes", "Example"],
        rows=[
            ["`if`", "do it or don't", "warn if low battery"],
            ["`if-else`", "exactly two", "pass or fail"],
            ["`if-elif-else`", "three or more (exactly one)", "grades A, B, C, Fail"],
            ["`if-elif`", "several, or none", "medal or no medal"],
        ],
    ),
    mistakes=[
        mistake("Wrong order of ranges", '''
            if score >= 50:
                grade = "C"
            elif score >= 70:
                grade = "A"     # never reached
        ''', '''
            if score >= 70:
                grade = "A"
            elif score >= 50:
                grade = "C"
        ''', "The first true condition wins; put the strictest first."),
        mistake("Writing else if", '''
            if x > 0:
                print("positive")
            else if x < 0:
                print("negative")
        ''', '''
            if x > 0:
                print("positive")
            elif x < 0:
                print("negative")
        ''', "Python spells it `elif`: SyntaxError otherwise."),
        mistake("Separate ifs where one answer is wanted", '''
            if score >= 50:
                print("C")
            if score >= 70:
                print("A")      # 80 prints both!
        ''', '''
            if score >= 70:
                print("A")
            elif score >= 50:
                print("C")
        ''', "Separate ifs can all run; an `elif` chain runs at most one."),
        mistake("Repeating what's already known", '''
            if score >= 70:
                grade = "A"
            elif score >= 60 and score < 70:
                grade = "B"
        ''', '''
            if score >= 70:
                grade = "A"
            elif score >= 60:
                grade = "B"
        ''', "Each `elif` already knows the earlier conditions were false."),
    ],
    best=[
        "Order ranges so the first true condition is the right one.",
        "Don't repeat conditions earlier branches already ruled out.",
        "End with `else` when every value needs an outcome.",
        "Use an `else` that reports \"invalid\" for menus.",
        "Test a value in every band and on every boundary.",
    ],
    summary=[
        "`elif` adds more conditions to an `if`.",
        "Conditions are checked in order; only the first true branch runs.",
        "`else` runs when none of the conditions were true.",
        "Order matters: put the strictest conditions first.",
        "Use separate `if`s only for independent checks.",
    ],
    quiz=[
        output('''
            x = 15
            if x > 20:
                print("A")
            elif x > 10:
                print("B")
            else:
                print("C")
        ''', ["B", "A", "C"], 0, "15 > 20 is false; 15 > 10 is true.",
            whys={1: "15 isn't above 20.", 2: "An earlier branch was true."}, topic="First true branch wins"),
        output('''
            x = 50
            if x > 10:
                print("A")
            elif x > 40:
                print("B")
        ''', ["A", "B", "A\nB"], 0, "The first true branch wins; the rest are skipped.",
            whys={1: "x > 10 is checked first and is true.", 2: "Only one branch of a chain runs."}, topic="First true branch wins"),
        output('''
            t = -5
            if t < 0:
                print("ice")
            elif t < 10:
                print("cold")
            print("end")
        ''', ["ice\nend", "ice\ncold\nend", "cold\nend"], 0, "-5 < 0 wins; then the chain ends.",
            whys={1: "Only one branch runs.", 2: "The first condition is already true."}, topic="Ordering ranges"),
        output('''
            n = 5
            if n > 10:
                print("big")
            elif n > 8:
                print("medium")
            print("done")
        ''', ["done", "medium\ndone", "big\ndone"], 0, "No condition is true and there's no else.",
            whys={1: "5 > 8 is False.", 2: "5 > 10 is False."}, topic="With or without else"),
        choice("How many branches of an if-elif-else chain can run?", ["Exactly one", "At most one, even with else", "All the true ones", "Two"], 0,
               "With an else, exactly one runs.",
               whys={1: "The else guarantees one runs.", 2: "That's separate ifs.", 3: "Only one ever runs."}, topic="First true branch wins"),
        error('''
            x = 3
            if x > 5:
                print("big")
            else if x > 1:
                print("medium")
        ''', 3, "Python spells it elif.", raises="SyntaxError", topic="First true branch wins"),
        blanks("Complete the code so it prints `B`.", '''
            score = 65
            if score >= 70:
                print("A")
            ___ score >= 60:
                print("B")
            ___:
                print("C")
        ''', ["elif", "else", "if", "else if"], ["elif", "else"], "elif for the next condition, else for the rest.", expect="B", topic="First true branch wins"),
        match([["if", "The first condition"], ["elif", "Another condition, checked only if earlier ones were false"], ["else", "Runs when no condition was true"], ["Order of conditions", "Decides which branch wins"]],
              prompt="Match each part to its role.", topic="Ordering ranges"),
        arrange("Arrange the lines so the program prints `mild`.", ["temp = 20", "if temp < 10:", '    print("cold")', "elif temp < 25:", '    print("mild")', "else:", '    print("hot")'],
                "The chain from the lowest band up.", expect="mild", topic="Ordering ranges"),
        write("With `n = 0`, print `positive`, `negative` or `zero` using if-elif-else.", "zero", '''
            n = 0
            if n > 0:
                print("positive")
            elif n < 0:
                print("negative")
            else:
                print("zero")
        ''', 'n = 0\nif n > 0:\n    print("positive")\nelif n < 0:\n    print("negative")\nelse:\n    print("zero")', topic="First true branch wins"),
    ],
    tasks=[
        task("easy", "Sign of a number", "With `n = -8`, print `positive`, `negative` or `zero`:\n\n```\nnegative\n```",
             requirements=["Use if-elif-else."], constraints=ELI, starter="n = -8\n",
             solution='n = -8\nif n > 0:\n    print("positive")\nelif n < 0:\n    print("negative")\nelse:\n    print("zero")', out="negative", tests=[T("uses elif", ELIFS + " >= 1", True, hidden=True)], hints=["Three branches.", "elif n < 0:"]),
        task("easy", "Traffic light", "With `light = \"amber\"`, print `Stop`, `Get ready` or `Go` for red, amber and green, and `Broken light` for anything else:\n\n```\nGet ready\n```",
             requirements=["Use if-elif-else."], constraints=ELI, starter='light = "amber"\n',
             solution='light = "amber"\nif light == "red":\n    print("Stop")\nelif light == "amber":\n    print("Get ready")\nelif light == "green":\n    print("Go")\nelse:\n    print("Broken light")', out="Get ready", tests=[T("uses elif", ELIFS + " >= 2", True, hidden=True)], hints=["Compare with each colour.", "else for the rest."]),
        task("easy", "Grade", "With `score = 58`, print A (70+), B (60+), C (50+) or Fail:\n\n```\nGrade: C\n```",
             requirements=["Highest band first."], constraints=ELI, starter="score = 58\n",
             solution='score = 58\nif score >= 70:\n    grade = "A"\nelif score >= 60:\n    grade = "B"\nelif score >= 50:\n    grade = "C"\nelse:\n    grade = "Fail"\nprint("Grade:", grade)', out="Grade: C", hints=["Start with >= 70.", "Set grade, print once."]),
        task("easy", "Weather words", "With `temp = 26`, print `cold` below 10, `mild` below 20, `warm` below 30 and `hot` otherwise:\n\n```\nwarm\n```",
             requirements=["Lowest band first."], constraints=ELI, starter="temp = 26\n",
             solution='temp = 26\nif temp < 10:\n    print("cold")\nelif temp < 20:\n    print("mild")\nelif temp < 30:\n    print("warm")\nelse:\n    print("hot")', out="warm", hints=["temp < 10 first.", "Then < 20, < 30."]),
        task("easy", "Medal", "With `place = 4`, print `Gold`, `Silver` or `Bronze` for places 1-3. Print nothing else for other places, then always `Thanks for racing`:\n\n```\nThanks for racing\n```",
             requirements=["No else."], constraints=ELI, starter="place = 4\n",
             solution='place = 4\nif place == 1:\n    print("Gold")\nelif place == 2:\n    print("Silver")\nelif place == 3:\n    print("Bronze")\nprint("Thanks for racing")', out="Thanks for racing", tests=[T("no else", "not any(n.orelse and type(n.orelse[0]).__name__ != 'If' for n in __import__('ast').walk(_tree()) if type(n).__name__ == 'If')", True, hidden=True), T("uses elif", ELIFS + " >= 2", True, hidden=True)], hints=["Three conditions.", "No else at all."]),
        task("intermediate", "Ticket price", "Ask for an age. Children under 5 are free, under 16 pay £6, 65 and over pay £7, everyone else £10:\n\n```\nAge: 70\nPrice: £7\n```",
             requirements=["Use one chain."], constraints=ELI + INP, starter="", stdin="70\n",
             solution='age = int(input("Age: "))\nif age < 5:\n    price = 0\nelif age < 16:\n    price = 6\nelif age >= 65:\n    price = 7\nelse:\n    price = 10\nprint(f"Price: £{price}")', out="Age: 70\nPrice: £7",
             tests=[T("4", "run_program('4\\n')", "Age: 4\nPrice: £0", hidden=True), T("15", "run_program('15\\n')", "Age: 15\nPrice: £6", hidden=True), T("40", "run_program('40\\n')", "Age: 40\nPrice: £10", hidden=True), T("65", "run_program('65\\n')", "Age: 65\nPrice: £7", hidden=True)],
             hints=["age < 5 first.", "else for adults."]),
        task("intermediate", "BMI category", "Ask for weight (kg) and height (m), work out BMI = weight / height², and print it with 1 decimal and its category: under 18.5 Underweight, under 25 Healthy, under 30 Overweight, otherwise Obese:\n\n```\nWeight (kg): 70\nHeight (m): 1.75\nBMI: 22.9\nCategory: Healthy\n```",
             requirements=["Use a chain."], constraints=ELI + INP, starter="", stdin="70\n1.75\n",
             solution='weight = float(input("Weight (kg): "))\nheight = float(input("Height (m): "))\nbmi = weight / height ** 2\nif bmi < 18.5:\n    category = "Underweight"\nelif bmi < 25:\n    category = "Healthy"\nelif bmi < 30:\n    category = "Overweight"\nelse:\n    category = "Obese"\nprint(f"BMI: {bmi:.1f}")\nprint("Category:", category)',
             out="Weight (kg): 70\nHeight (m): 1.75\nBMI: 22.9\nCategory: Healthy", sample_lines=2,
             tests=[T("overweight", "run_program('85\\n1.7\\n')", "Weight (kg): 85\nHeight (m): 1.7\nBMI: 29.4\nCategory: Overweight", hidden=True), T("underweight", "run_program('50\\n1.8\\n')", "Weight (kg): 50\nHeight (m): 1.8\nBMI: 15.4\nCategory: Underweight", hidden=True)],
             hints=["height ** 2", "bmi < 18.5 first."]),
        task("intermediate", "Menu", "Show a menu prompt and react to the choice: 1 adds, 2 subtracts the numbers 12 and 5, 3 quits, anything else is invalid:\n\n```\n1) Add 2) Subtract 3) Quit: 2\n12 - 5 = 7\n```",
             requirements=["Compare text choices."], constraints=ELI + INP, starter="A = 12\nB = 5\n", stdin="2\n",
             solution='A = 12\nB = 5\nchoice = input("1) Add 2) Subtract 3) Quit: ").strip()\nif choice == "1":\n    print(f"{A} + {B} = {A + B}")\nelif choice == "2":\n    print(f"{A} - {B} = {A - B}")\nelif choice == "3":\n    print("Goodbye")\nelse:\n    print("Invalid choice")', out="1) Add 2) Subtract 3) Quit: 2\n12 - 5 = 7",
             tests=[T("add", "run_program('1\\n')", "1) Add 2) Subtract 3) Quit: 1\n12 + 5 = 17", hidden=True), T("quit", "run_program('3\\n')", "1) Add 2) Subtract 3) Quit: 3\nGoodbye", hidden=True), T("bad", "run_program('x\\n')", "1) Add 2) Subtract 3) Quit: x\nInvalid choice", hidden=True)],
             hints=["choice == \"1\"", "else: Invalid choice"]),
        task("intermediate", "Parcel size", "Ask for a weight in kg. Up to 2 kg is Small (£3.20), up to 10 kg Medium (£6.50), up to 25 kg Large (£11.00), heavier is too heavy:\n\n```\nWeight (kg): 7.5\nMedium parcel: £6.50\n```",
             requirements=["Inclusive limits (`<=`)."], constraints=ELI + INP, starter="", stdin="7.5\n",
             solution='w = float(input("Weight (kg): "))\nif w <= 2:\n    print("Small parcel: £3.20")\nelif w <= 10:\n    print("Medium parcel: £6.50")\nelif w <= 25:\n    print("Large parcel: £11.00")\nelse:\n    print("Too heavy to send")', out="Weight (kg): 7.5\nMedium parcel: £6.50",
             tests=[T("2", "run_program('2\\n')", "Weight (kg): 2\nSmall parcel: £3.20", hidden=True), T("25", "run_program('25\\n')", "Weight (kg): 25\nLarge parcel: £11.00", hidden=True), T("30", "run_program('30\\n')", "Weight (kg): 30\nToo heavy to send", hidden=True)],
             hints=["w <= 2 first.", "Up to means <=."]),
        task("intermediate", "Time of day", "Ask for an hour (0-23) and print `Good morning` (5-11), `Good afternoon` (12-17), `Good evening` (18-21) or `Good night` (other hours). Reject hours outside 0-23 first:\n\n```\nHour: 14\nGood afternoon\n```",
             requirements=["Check for an invalid hour first."], constraints=ELI + INP, starter="", stdin="14\n",
             solution='hour = int(input("Hour: "))\nif hour < 0 or hour > 23:\n    print("Not a valid hour")\nelif 5 <= hour <= 11:\n    print("Good morning")\nelif 12 <= hour <= 17:\n    print("Good afternoon")\nelif 18 <= hour <= 21:\n    print("Good evening")\nelse:\n    print("Good night")', out="Hour: 14\nGood afternoon",
             tests=[T("2", "run_program('2\\n')", "Hour: 2\nGood night", hidden=True), T("21", "run_program('21\\n')", "Hour: 21\nGood evening", hidden=True), T("24", "run_program('24\\n')", "Hour: 24\nNot a valid hour", hidden=True), T("5", "run_program('5\\n')", "Hour: 5\nGood morning", hidden=True)],
             hints=["Invalid first.", "Chained comparisons for each band."]),
        task("advanced", "Income tax", "Tax bands: the first £12,570 is tax-free; income up to £50,270 is taxed at 20% on the part above £12,570; above that, the extra is taxed at 40%. Ask for an income and print the tax:\n\n```\nIncome (£): 60000\nTax: £11,432.00\n```",
             requirements=["Use a chain; constants for the limits."], constraints=ELI + INP, starter="ALLOWANCE = 12570\nBASIC_LIMIT = 50270\n", stdin="60000\n",
             solution='ALLOWANCE = 12570\nBASIC_LIMIT = 50270\nincome = float(input("Income (£): "))\nif income <= ALLOWANCE:\n    tax = 0\nelif income <= BASIC_LIMIT:\n    tax = (income - ALLOWANCE) * 0.2\nelse:\n    tax = (BASIC_LIMIT - ALLOWANCE) * 0.2 + (income - BASIC_LIMIT) * 0.4\nprint(f"Tax: £{tax:,.2f}")', out="Income (£): 60000\nTax: £11,432.00",
             tests=[T("basic", "run_program('30000\\n')", "Income (£): 30000\nTax: £3,486.00", hidden=True), T("none", "run_program('10000\\n')", "Income (£): 10000\nTax: £0.00", hidden=True)],
             hints=["Basic band: (income - ALLOWANCE) * 0.2", "Higher: whole basic band + extra * 0.4"]),
        task("advanced", "Triangle type", "Ask for three side lengths. Print `Not a triangle` if any pair adds up to no more than the third, otherwise `Equilateral`, `Isosceles` or `Scalene`:\n\n```\nA: 5\nB: 5\nC: 8\nIsosceles\n```",
             requirements=["Check validity first."], constraints=ELI + INP, starter="", stdin="5\n5\n8\n",
             solution='a = int(input("A: "))\nb = int(input("B: "))\nc = int(input("C: "))\nif a + b <= c or a + c <= b or b + c <= a:\n    print("Not a triangle")\nelif a == b == c:\n    print("Equilateral")\nelif a == b or b == c or a == c:\n    print("Isosceles")\nelse:\n    print("Scalene")', out="A: 5\nB: 5\nC: 8\nIsosceles", sample_lines=2,
             tests=[T("equilateral", "run_program('3\\n3\\n3\\n')", "A: 3\nB: 3\nC: 3\nEquilateral", hidden=True), T("scalene", "run_program('3\\n4\\n5\\n')", "A: 3\nB: 4\nC: 5\nScalene", hidden=True), T("flat", "run_program('1\\n2\\n3\\n')", "A: 1\nB: 2\nC: 3\nNot a triangle", hidden=True)],
             hints=["Invalid first.", "Equilateral before isosceles."]),
        task("advanced", "Rock, paper, scissors", "Ask for two players' moves (any case) and print who wins: `Player 1 wins`, `Player 2 wins` or `Draw`. Reject unknown moves first:\n\n```\nPlayer 1: Rock\nPlayer 2: scissors\nPlayer 1 wins\n```",
             requirements=["Check for invalid moves with `not in`."], constraints=ELI + INP, starter='MOVES = ["rock", "paper", "scissors"]\n', stdin="Rock\nscissors\n",
             solution='MOVES = ["rock", "paper", "scissors"]\np1 = input("Player 1: ").strip().lower()\np2 = input("Player 2: ").strip().lower()\nif p1 not in MOVES or p2 not in MOVES:\n    print("Unknown move")\nelif p1 == p2:\n    print("Draw")\nelif p1 == "rock" and p2 == "scissors" or p1 == "paper" and p2 == "rock" or p1 == "scissors" and p2 == "paper":\n    print("Player 1 wins")\nelse:\n    print("Player 2 wins")',
             out="Player 1: Rock\nPlayer 2: scissors\nPlayer 1 wins", sample_lines=2,
             tests=[T("p2", "run_program('paper\\nscissors\\n')", "Player 1: paper\nPlayer 2: scissors\nPlayer 2 wins", hidden=True), T("draw", "run_program('rock\\nROCK\\n')", "Player 1: rock\nPlayer 2: ROCK\nDraw", hidden=True), T("bad", "run_program('lizard\\nrock\\n')", "Player 1: lizard\nPlayer 2: rock\nUnknown move", hidden=True)],
             hints=["Invalid, then draw.", "List the three winning pairs for player 1."]),
        task("debugging", "Fix: the order", "Everyone with 50 or more gets a C, even with 90. Fix the order:\n\n```\nScore: 90\nGrade: A\n```",
             requirements=["Keep the same bands."], constraints=ELI + INP, starter='score = int(input("Score: "))\nif score >= 50:\n    grade = "C"\nelif score >= 60:\n    grade = "B"\nelif score >= 70:\n    grade = "A"\nelse:\n    grade = "Fail"\nprint("Grade:", grade)\n', stdin="90\n",
             solution='score = int(input("Score: "))\nif score >= 70:\n    grade = "A"\nelif score >= 60:\n    grade = "B"\nelif score >= 50:\n    grade = "C"\nelse:\n    grade = "Fail"\nprint("Grade:", grade)', out="Score: 90\nGrade: A",
             tests=[T("65", "run_program('65\\n')", "Score: 65\nGrade: B", hidden=True), T("55", "run_program('55\\n')", "Score: 55\nGrade: C", hidden=True)], hints=["The first true branch wins.", "Highest band first."]),
        task("debugging", "Fix: else if", "This doesn't run. Fix it:\n\n```\nnegative\n```",
             requirements=["Keep the three outcomes."], constraints=ELI, starter='n = -2\nif n > 0:\n    print("positive")\nelse if n < 0:\n    print("negative")\nelse:\n    print("zero")\n',
             solution='n = -2\nif n > 0:\n    print("positive")\nelif n < 0:\n    print("negative")\nelse:\n    print("zero")', out="negative", hints=["Python spells it elif.", "elif n < 0:"]),
        task("real-world", "Energy rating", "An appliance's energy use (kWh per year) gets a rating: up to 100 A, up to 200 B, up to 300 C, up to 400 D, otherwise E. Ask for the use and print the rating and the yearly cost at £0.28 per kWh:\n\n```\nUse (kWh/year): 250\nRating: C\nYearly cost: £70.00\n```",
             requirements=["Use a chain."], constraints=ELI + INP, starter="PRICE = 0.28\n", stdin="250\n",
             solution='PRICE = 0.28\nuse = float(input("Use (kWh/year): "))\nif use <= 100:\n    rating = "A"\nelif use <= 200:\n    rating = "B"\nelif use <= 300:\n    rating = "C"\nelif use <= 400:\n    rating = "D"\nelse:\n    rating = "E"\nprint("Rating:", rating)\nprint(f"Yearly cost: £{use * PRICE:.2f}")', out="Use (kWh/year): 250\nRating: C\nYearly cost: £70.00",
             tests=[T("A", "run_program('100\\n')", "Use (kWh/year): 100\nRating: A\nYearly cost: £28.00", hidden=True), T("E", "run_program('500\\n')", "Use (kWh/year): 500\nRating: E\nYearly cost: £140.00", hidden=True)],
             hints=["use <= 100 first.", "use * PRICE"]),
    ],
    challenge=challenge("Intermediate", "Season finder",
        "Ask for a month number (1-12) and print its season in the northern hemisphere (12, 1, 2 Winter; 3-5 Spring; 6-8 Summer; 9-11 Autumn), or `Not a month`:\n\n```\nMonth: 12\nWinter\n```",
        requirements=["Use `in` for winter's months."], constraints=ELI + INP, starter="", stdin="12\n",
        solution='m = int(input("Month: "))\nif m in [12, 1, 2]:\n    print("Winter")\nelif 3 <= m <= 5:\n    print("Spring")\nelif 6 <= m <= 8:\n    print("Summer")\nelif 9 <= m <= 11:\n    print("Autumn")\nelse:\n    print("Not a month")',
        out="Month: 12\nWinter",
        tests=[T("spring", "run_program('4\\n')", "Month: 4\nSpring", hidden=True), T("autumn", "run_program('11\\n')", "Month: 11\nAutumn", hidden=True), T("13", "run_program('13\\n')", "Month: 13\nNot a month", hidden=True), T("1", "run_program('1\\n')", "Month: 1\nWinter", hidden=True)],
        hints=["m in [12, 1, 2]", "else: Not a month"]),
)

"""Module 07, lessons 1-2: while loops and for loops."""
from lib import *

WHL = ["Use what you know so far plus `while` loops (no `for` yet).",
       "Spelling, spaces and capital letters in the output must match exactly."]
FOR = ["Use what you know so far plus `for` loops over strings and lists (no `range()` yet).",
       "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]
HAS_WHILE = "_has('While')"
NO_FOR = "not _has('For')"
HAS_FOR = "_has('For')"
NO_RANGE = "_calls('range') == 0"

L1 = lesson(
    title="while loops",
    minutes=45,
    objectives=[
        "Repeat a block with `while` as long as a condition is true.",
        "Change a variable inside the loop so the loop ends.",
        "Recognise and avoid infinite loops.",
        "Keep asking for input until it is valid.",
        "Build counts and totals with a loop.",
    ],
    intro=P("""
        So far every line of your programs ran at most once. Real programs repeat: a game keeps asking for guesses, a cash machine keeps asking for the PIN, a timer counts down.

        A **loop** repeats a block of code. Python has two kinds. This lesson covers the `while` loop, which repeats **while a condition stays true**.
    """),
    definition=P("""
        A **while loop** checks a condition; if it's true, it runs the indented block (the **body**), then checks again, and so on. When the condition becomes false, the program carries on after the loop.

        ```
        while condition:
            body
        after the loop
        ```

        Each run of the body is called an **iteration**.
    """),
    why=P("""
        - **Unknown number of repeats**: keep going until the user gets it right or types `done`.
        - **Validation**: ask again until the input makes sense.
        - **Simulations**: keep adding interest until the savings reach a goal.
        - **Less repetition**: one loop replaces dozens of copied lines.
    """),
    how=P("""
        Python evaluates the condition **before every iteration**, including the first. If it's false at the start, the body never runs.

        Something inside the body must eventually make the condition false, usually by changing a variable. Otherwise the loop runs forever: an **infinite loop**. (In the sandbox it is stopped by the time limit; in a terminal press Ctrl+C.)

        A typical counting loop has three parts: **start** a variable, **test** it in the condition, **update** it in the body:

        ```
        count = 1            # start
        while count <= 3:    # test
            print(count)
            count += 1       # update
        ```
    """),
    syntax=dict(
        code=D('''
            count = 1
            while count <= 3:
                print("Round", count)
                count += 1
            print("Finished")
        '''),
        notes=[
            "`while`, a condition, then a colon.",
            "The body is indented.",
            "The update (`count += 1`) makes the loop end.",
            "The first un-indented line runs after the loop.",
        ],
    ),
    explanation=[
        dict(heading="Condition and body", body=P("""
            Trace the syntax example: count is 1, `1 <= 3` is true, print "Round 1", count becomes 2. Check again: true, "Round 2". Then "Round 3", count becomes 4, `4 <= 3` is false, so the loop ends and "Finished" prints.

            | count before | condition | prints |
            |---|---|---|
            | 1 | True | Round 1 |
            | 2 | True | Round 2 |
            | 3 | True | Round 3 |
            | 4 | False | (loop ends) |
        """)),
        dict(heading="Changing the loop variable", body=P("""
            The update can be anything that moves towards the end: `count += 1`, `n -= 1`, `balance = balance * 1.05`, `n = n // 10`. Make sure it moves in the **right direction**: counting down with `n += 1` never reaches 0.
        """)),
        dict(heading="Infinite loops", body=P("""
            ```
            n = 1
            while n <= 3:
                print(n)     # forgot n += 1: prints 1 forever
            ```

            Common causes: no update, an update outside the loop (wrong indentation), or a condition that can never become false, like `while n != 10:` while adding 3 each time.
        """)),
        dict(heading="Input loops", body=P("""
            A loop can keep asking until the answer is acceptable. Ask once before the loop, then ask again at the end of the body:

            ```
            answer = input("Yes or no? ")
            while answer != "yes" and answer != "no":
                print("Please type yes or no")
                answer = input("Yes or no? ")
            ```

            A **sentinel** value such as `0` or `done` can also mean "stop": `while text != "done":`.
        """)),
        dict(heading="Counting and totals", body=P("""
            Set a counter or total **before** the loop, update it **inside**, and use it **after**:

            ```
            total = 0
            n = 1
            while n <= 5:
                total += n
                n += 1
            print(total)    # 15
            ```
        """)),
    ],
    examples=[
        example("Counting up", '''
            count = 1
            while count <= 3:
                print("Round", count)
                count += 1
            print("Finished")
        ''', "Round 1\nRound 2\nRound 3\nFinished", [
            "Start at 1.",
            "Checked before every round.",
            "The body.",
            "Move towards the end.",
            "Runs once the condition is False.",
        ]),
        example("Countdown", '''
            n = 3
            while n > 0:
                print(n)
                n -= 1
            print("Go!")
        ''', "3\n2\n1\nGo!", [
            "Start high.",
            "Stop when n reaches 0.",
            "Show the number.",
            "Count down.",
            "After the loop.",
        ]),
        example("Ask until valid", '''
            answer = input("Yes or no? ")
            while answer != "yes" and answer != "no":
                print("Please type yes or no")
                answer = input("Yes or no? ")
            print("You said", answer)
        ''', "Yes or no? maybe\nPlease type yes or no\nYes or no? yes\nYou said yes", [
            "Ask once before the loop.",
            "Repeat while the answer is unacceptable.",
            "Explain the problem.",
            "Ask again: this is the update.",
            "Only reached with a valid answer.",
        ], stdin="maybe\nyes\n"),
        example("Total until a sentinel", '''
            total = 0
            text = input("Number (0 to stop): ")
            while text != "0":
                total += int(text)
                text = input("Number (0 to stop): ")
            print("Total:", total)
        ''', "Number (0 to stop): 4\nNumber (0 to stop): 6\nNumber (0 to stop): 0\nTotal: 10", [
            "The total starts at 0.",
            "First answer.",
            "0 means stop.",
            "Add the number.",
            "Next answer.",
            "Use the total after the loop.",
        ], stdin="4\n6\n0\n"),
        example("Doubling until a limit", '''
            amount = 1
            days = 0
            while amount < 100:
                amount = amount * 2
                days += 1
            print(days, "days to reach", amount)
        ''', "7 days to reach 128", [
            "Start with 1.",
            "Count the iterations.",
            "Keep going while under 100.",
            "Double it.",
            "Count a day.",
            "1, 2, 4, ... 128 after 7 doublings.",
        ]),
    ],
    applications=[
        dict(title="Games", body="Keep playing while the player has lives left."),
        dict(title="Forms", body="Ask again until the email or age is valid."),
        dict(title="Finance", body="Add interest until a savings target is reached."),
        dict(title="Menus", body="Show the menu until the user chooses Quit."),
    ],
    comparison=dict(
        title="if or while?",
        intro="Both test a condition; one does it again and again.",
        columns=["", "`if`", "`while`"],
        rows=[
            ["Runs the block", "at most once", "as long as the condition holds"],
            ["Condition checked", "once", "before every iteration"],
            ["Needs an update", "no", "yes, or it never ends"],
            ["Typical use", "a decision", "repetition"],
        ],
    ),
    mistakes=[
        mistake("No update", '''
            n = 1
            while n <= 3:
                print(n)
        ''', '''
            n = 1
            while n <= 3:
                print(n)
                n += 1
        ''', "Without changing n, the condition stays True forever."),
        mistake("Update outside the loop", '''
            n = 1
            while n <= 3:
                print(n)
            n += 1
        ''', '''
            n = 1
            while n <= 3:
                print(n)
                n += 1
        ''', "Indentation decides what is in the body."),
        mistake("Forgetting to ask again", '''
            pin = input("PIN: ")
            while pin != "1234":
                print("Wrong")
        ''', '''
            pin = input("PIN: ")
            while pin != "1234":
                print("Wrong")
                pin = input("PIN: ")
        ''', "The answer must be read again inside the loop."),
        mistake("Off by one", '''
            n = 1
            while n < 5:     # prints 1-4
                print(n)
                n += 1
        ''', '''
            n = 1
            while n <= 5:    # prints 1-5
                print(n)
                n += 1
        ''', "Check the first and last values: `<` versus `<=`."),
    ],
    best=[
        "Start, test, update: check all three are there.",
        "Trace the first and last iterations to catch off-by-one errors.",
        "Use a clear sentinel (`0`, `done`) and say it in the prompt.",
        "Set totals and counters before the loop.",
        "Prefer `for` when you know what to loop over (next lesson).",
    ],
    summary=[
        "`while condition:` repeats its body while the condition is true.",
        "The condition is checked before every iteration.",
        "The body must change something so the loop can end.",
        "Input loops ask before the loop and again at the end of the body.",
        "Totals and counters start before the loop.",
    ],
    quiz=[
        output('''
            n = 1
            while n < 4:
                print(n)
                n += 1
        ''', ["1\n2\n3", "1\n2\n3\n4", "2\n3\n4"], 0, "4 < 4 is False, so 4 isn't printed.",
            whys={1: "The loop stops before printing 4.", 2: "n starts at 1 and is printed before the update."}, topic="Condition and body"),
        output('''
            n = 10
            while n > 10:
                print(n)
            print("done")
        ''', ["done", "10\ndone", "Nothing is printed"], 0, "The condition is False at the start, so the body never runs.",
            whys={1: "10 > 10 is False.", 2: "done is outside the loop."}, topic="Condition and body"),
        output('''
            total = 0
            n = 1
            while n <= 4:
                total += n
                n += 1
            print(total)
        ''', ["10", "6", "15"], 0, "1 + 2 + 3 + 4 = 10.",
            whys={1: "4 is included because of <=.", 2: "5 isn't added."}, topic="Counting and totals"),
        output('''
            n = 20
            steps = 0
            while n > 1:
                n = n // 2
                steps += 1
            print(steps)
        ''', ["4", "5", "10"], 0, "20, 10, 5, 2, 1: four halvings.",
            whys={1: "The loop stops once n is 1.", 2: "n is halved, not reduced by 1."}, topic="Changing the loop variable"),
        choice("Which loop never ends?", ["n = 0\\nwhile n != 10:\\n    n += 3", "n = 0\\nwhile n < 10:\\n    n += 3", "n = 9\\nwhile n > 0:\\n    n -= 3", "n = 1\\nwhile n < 100:\\n    n *= 2"], 0,
               "n goes 0, 3, 6, 9, 12... and is never exactly 10.",
               whys={1: "n reaches 12, which isn't < 10.", 2: "n reaches 0.", 3: "n reaches 128."}, topic="Infinite loops"),
        error('''
            n = 3
            while n > 0
                print(n)
                n -= 1
        ''', 1, "The while line needs a colon.", raises="SyntaxError", topic="Condition and body"),
        blanks("Complete the countdown so it prints 3, 2, 1.", '''
            n = 3
            ___ n > 0:
                print(n)
                n ___ 1
        ''', ["while", "-=", "if", "+="], ["while", "-="], "Repeat while n > 0, counting down.", expect="3\n2\n1", topic="Changing the loop variable"),
        match([["while", "Repeats while a condition is True"], ["Iteration", "One run of the body"], ["Sentinel", "A value that means stop"], ["Infinite loop", "A loop whose condition never becomes False"]],
              prompt="Match each term to its meaning.", topic="Input loops"),
        arrange("Arrange the lines so the program prints 1, 2, 3 and then `end`.", ["n = 1", "while n <= 3:", "    print(n)", "    n += 1", 'print("end")'],
                "Start, test, body, update, then the line after the loop.", expect="1\n2\n3\nend", topic="Condition and body"),
        write("Use a while loop to print the numbers 5, 10, 15, 20 on separate lines.", "5\n10\n15\n20", '''
            n = 5
            while n <= 20:
                print(n)
                n += 5
        ''', "n = 5\nwhile n <= 20:\n    print(n)\n    n += 5", topic="Changing the loop variable"),
    ],
    tasks=[
        task("easy", "Count to five", "Use a while loop to print the numbers 1 to 5:\n\n```\n1\n2\n3\n4\n5\n```",
             requirements=["Use while, not five prints."], constraints=WHL, starter="",
             solution="n = 1\nwhile n <= 5:\n    print(n)\n    n += 1", out="1\n2\n3\n4\n5", tests=[T("while", HAS_WHILE, True, hidden=True), T("one print", "_calls('print')", 1, hidden=True)], hints=["Start n at 1.", "while n <= 5:"]),
        task("easy", "Liftoff", "Count down from 5 to 1 with a while loop, then print `Liftoff!`:\n\n```\n5\n4\n3\n2\n1\nLiftoff!\n```",
             requirements=["Use while."], constraints=WHL, starter="",
             solution='n = 5\nwhile n > 0:\n    print(n)\n    n -= 1\nprint("Liftoff!")', out="5\n4\n3\n2\n1\nLiftoff!", tests=[T("while", HAS_WHILE, True, hidden=True), T("no for", NO_FOR, True, hidden=True)], hints=["n -= 1", "Liftoff is after the loop."]),
        task("easy", "Even numbers", "Print the even numbers from 2 to 10 with a while loop:\n\n```\n2\n4\n6\n8\n10\n```",
             requirements=["Step by 2."], constraints=WHL, starter="",
             solution="n = 2\nwhile n <= 10:\n    print(n)\n    n += 2", out="2\n4\n6\n8\n10", tests=[T("while", HAS_WHILE, True, hidden=True)], hints=["Start at 2.", "n += 2"]),
        task("easy", "Sum to 100", "Add up the numbers 1 to 100 with a while loop:\n\n```\nSum: 5050\n```",
             requirements=["No `sum()`."], constraints=WHL, starter="",
             solution='total = 0\nn = 1\nwhile n <= 100:\n    total += n\n    n += 1\nprint("Sum:", total)', out="Sum: 5050", tests=[T("no sum", "_calls('sum')", 0, hidden=True), T("while", HAS_WHILE, True, hidden=True)], hints=["total = 0 before the loop.", "total += n inside."]),
        task("easy", "Doubling", "Start at 1 and keep doubling, printing each value while it is under 100:\n\n```\n1\n2\n4\n8\n16\n32\n64\n```",
             requirements=["Use while."], constraints=WHL, starter="",
             solution="n = 1\nwhile n < 100:\n    print(n)\n    n = n * 2", out="1\n2\n4\n8\n16\n32\n64", tests=[T("while", HAS_WHILE, True, hidden=True)], hints=["while n < 100:", "n = n * 2"]),
        task("intermediate", "Password retry", "Keep asking for the password until it is `open sesame`, then print `Access granted`:\n\n```\nPassword: abc\nPassword: open sesame\nAccess granted\n```",
             requirements=["Ask before the loop and again inside it."], constraints=WHL + INP, starter="", stdin="abc\nopen sesame\n",
             solution='pw = input("Password: ")\nwhile pw != "open sesame":\n    pw = input("Password: ")\nprint("Access granted")', out="Password: abc\nPassword: open sesame\nAccess granted",
             tests=[T("first try", "run_program('open sesame\\n')", "Password: open sesame\nAccess granted", hidden=True), T("three tries", "run_program('a\\nb\\nopen sesame\\n')", "Password: a\nPassword: b\nPassword: open sesame\nAccess granted", hidden=True)],
             hints=["while pw != \"open sesame\":", "Read it again inside."]),
        task("intermediate", "Running total", "Keep reading numbers until the user types 0, then print the total:\n\n```\nNumber (0 to stop): 5\nNumber (0 to stop): 7\nNumber (0 to stop): 0\nTotal: 12\n```",
             requirements=["0 is the sentinel."], constraints=WHL + INP, starter="", stdin="5\n7\n0\n",
             solution='total = 0\nn = int(input("Number (0 to stop): "))\nwhile n != 0:\n    total += n\n    n = int(input("Number (0 to stop): "))\nprint("Total:", total)', out="Number (0 to stop): 5\nNumber (0 to stop): 7\nNumber (0 to stop): 0\nTotal: 12", sample_lines=2,
             tests=[T("none", "run_program('0\\n')", "Number (0 to stop): 0\nTotal: 0", hidden=True), T("negatives", "run_program('10\\n-3\\n0\\n')", "Number (0 to stop): 10\nNumber (0 to stop): -3\nNumber (0 to stop): 0\nTotal: 7", hidden=True)],
             hints=["total = 0 first.", "while n != 0:"]),
        task("intermediate", "Valid age", "Keep asking for an age until it is a whole number from 0 to 120, then thank the user:\n\n```\nAge (0-120): abc\nAge (0-120): 150\nAge (0-120): 42\nThanks, 42\n```",
             requirements=["Check digits before converting."], constraints=WHL + INP, starter="", stdin="abc\n150\n42\n",
             solution='text = input("Age (0-120): ")\nwhile not text.isdigit() or int(text) > 120:\n    text = input("Age (0-120): ")\nprint("Thanks,", text)', out="Age (0-120): abc\nAge (0-120): 150\nAge (0-120): 42\nThanks, 42", sample_lines=2,
             tests=[T("first", "run_program('0\\n')", "Age (0-120): 0\nThanks, 0", hidden=True), T("negative", "run_program('-5\\n120\\n')", "Age (0-120): -5\nAge (0-120): 120\nThanks, 120", hidden=True)],
             hints=["not text.isdigit() or int(text) > 120", "or stops before int() for bad text."]),
        task("intermediate", "Digit count", "Count the digits of a whole number using `// 10` in a while loop (no `len()`):\n\n```\nNumber: 12345\nDigits: 5\n```",
             requirements=["No `len()` or `str()`."], constraints=WHL + INP, starter="", stdin="12345\n",
             solution='n = int(input("Number: "))\ndigits = 1\nwhile n >= 10:\n    n = n // 10\n    digits += 1\nprint("Digits:", digits)', out="Number: 12345\nDigits: 5",
             tests=[T("zero", "run_program('0\\n')", "Number: 0\nDigits: 1", hidden=True), T("ten", "run_program('10\\n')", "Number: 10\nDigits: 2", hidden=True), T("no len", "_calls('len') + _calls('str')", 0, hidden=True)],
             hints=["Every // 10 removes a digit.", "Start digits at 1."]),
        task("intermediate", "Savings goal", "Add 5% interest each year until the balance reaches the target. Print the years and the final balance:\n\n```\nBalance (£): 1000\nTarget (£): 1500\nYears: 9\nFinal balance: £1551.33\n```",
             requirements=["Use while."], constraints=WHL + INP, starter="RATE = 0.05\n", stdin="1000\n1500\n",
             solution='RATE = 0.05\nbalance = float(input("Balance (£): "))\ntarget = float(input("Target (£): "))\nyears = 0\nwhile balance < target:\n    balance = balance * (1 + RATE)\n    years += 1\nprint("Years:", years)\nprint(f"Final balance: £{balance:.2f}")',
             out="Balance (£): 1000\nTarget (£): 1500\nYears: 9\nFinal balance: £1551.33", sample_lines=2,
             tests=[T("already", "run_program('500\\n400\\n')", "Balance (£): 500\nTarget (£): 400\nYears: 0\nFinal balance: £500.00", hidden=True), T("one year", "run_program('100\\n105\\n')", "Balance (£): 100\nTarget (£): 105\nYears: 1\nFinal balance: £105.00", hidden=True)],
             hints=["while balance < target:", "balance = balance * (1 + RATE)"]),
        task("advanced", "Collatz steps", "Start from a positive number. If it's even, halve it; if odd, multiply by 3 and add 1. Count the steps to reach 1:\n\n```\nStart: 6\nSteps: 8\n```",
             requirements=["Use while and an if-else."], constraints=WHL + INP, starter="", stdin="6\n",
             solution='n = int(input("Start: "))\nsteps = 0\nwhile n != 1:\n    if n % 2 == 0:\n        n = n // 2\n    else:\n        n = 3 * n + 1\n    steps += 1\nprint("Steps:", steps)', out="Start: 6\nSteps: 8",
             tests=[T("one", "run_program('1\\n')", "Start: 1\nSteps: 0", hidden=True), T("27", "run_program('27\\n')", "Start: 27\nSteps: 111", hidden=True)],
             hints=["while n != 1:", "Count each change."]),
        task("advanced", "Reverse digits", "Reverse the digits of a whole number with arithmetic (`% 10` and `// 10`), not strings. Leading zeros disappear:\n\n```\nNumber: 1204\nReversed: 4021\n```",
             requirements=["No `str()` or slicing."], constraints=WHL + INP, starter="", stdin="1204\n",
             solution='n = int(input("Number: "))\nrev = 0\nwhile n > 0:\n    rev = rev * 10 + n % 10\n    n = n // 10\nprint("Reversed:", rev)', out="Number: 1204\nReversed: 4021",
             tests=[T("zeros", "run_program('1200\\n')", "Number: 1200\nReversed: 21", hidden=True), T("single", "run_program('7\\n')", "Number: 7\nReversed: 7", hidden=True), T("no str", "_calls('str')", 0, hidden=True)],
             hints=["n % 10 is the last digit.", "rev = rev * 10 + digit"]),
        task("advanced", "Score summary", "Read scores until the user types `done`. Print how many, the highest and the average (1 decimal), or `No scores` if there were none:\n\n```\nScore (or done): 70\nScore (or done): 91\nScore (or done): 70\nScore (or done): done\nScores: 3\nHighest: 91\nAverage: 77.0\n```",
             requirements=["No lists or `max()`."], constraints=WHL + INP, starter="", stdin="70\n91\n70\ndone\n",
             solution='count = 0\ntotal = 0\nhighest = 0\ntext = input("Score (or done): ")\nwhile text != "done":\n    score = int(text)\n    count += 1\n    total += score\n    if count == 1 or score > highest:\n        highest = score\n    text = input("Score (or done): ")\nif count == 0:\n    print("No scores")\nelse:\n    print("Scores:", count)\n    print("Highest:", highest)\n    print(f"Average: {total / count:.1f}")',
             out="Score (or done): 70\nScore (or done): 91\nScore (or done): 70\nScore (or done): done\nScores: 3\nHighest: 91\nAverage: 77.0", sample_lines=2,
             tests=[T("none", "run_program('done\\n')", "Score (or done): done\nNo scores", hidden=True), T("one", "run_program('55\\ndone\\n')", "Score (or done): 55\nScore (or done): done\nScores: 1\nHighest: 55\nAverage: 55.0", hidden=True), T("no max", "_calls('max')", 0, hidden=True)],
             hints=["Keep count, total and highest.", "The first score is always the highest so far."]),
        task("debugging", "Fix: the loop that never ends", "This loop never stops. Fix it so it prints 1, 2, 3:\n\n```\n1\n2\n3\n```",
             requirements=["Keep the while loop."], constraints=WHL, starter="count = 1\nwhile count <= 3:\n    print(count)\n",
             solution="count = 1\nwhile count <= 3:\n    print(count)\n    count += 1", out="1\n2\n3", tests=[T("while", HAS_WHILE, True, hidden=True)], hints=["What changes count?", "Add count += 1 inside."]),
        task("debugging", "Fix: one short", "This should add 1 to 10 but prints 45. Fix it:\n\n```\nTotal: 55\n```",
             requirements=["Keep the structure."], constraints=WHL, starter='total = 0\nn = 1\nwhile n < 10:\n    total += n\n    n += 1\nprint("Total:", total)\n',
             solution='total = 0\nn = 1\nwhile n <= 10:\n    total += n\n    n += 1\nprint("Total:", total)', out="Total: 55", hints=["Is 10 added?", "< or <=?"]),
        task("real-world", "Vending machine", "A drink costs 120p. Keep asking for coins until enough is paid. Accept only 10, 20, 50 and 100 (print `Coin rejected` otherwise), show the amount paid after each good coin, then the change:\n\n```\nInsert coin (p): 50\nPaid: 50p\nInsert coin (p): 3\nCoin rejected\nInsert coin (p): 50\nPaid: 100p\nInsert coin (p): 50\nPaid: 150p\nChange: 30p\n```",
             requirements=["Use while with an if-else inside."], constraints=WHL + INP, starter="PRICE = 120\n", stdin="50\n3\n50\n50\n",
             solution='PRICE = 120\npaid = 0\nwhile paid < PRICE:\n    coin = int(input("Insert coin (p): "))\n    if coin == 10 or coin == 20 or coin == 50 or coin == 100:\n        paid += coin\n        print(f"Paid: {paid}p")\n    else:\n        print("Coin rejected")\nprint(f"Change: {paid - PRICE}p")',
             out="Insert coin (p): 50\nPaid: 50p\nInsert coin (p): 3\nCoin rejected\nInsert coin (p): 50\nPaid: 100p\nInsert coin (p): 50\nPaid: 150p\nChange: 30p", sample_lines=2,
             tests=[T("exact", "run_program('100\\n20\\n')", "Insert coin (p): 100\nPaid: 100p\nInsert coin (p): 20\nPaid: 120p\nChange: 0p", hidden=True)],
             hints=["while paid < PRICE:", "Check the coin with or."]),
    ],
    challenge=challenge("Intermediate", "Prime check",
        "Ask for a whole number and test whether it's prime by trying divisors from 2 upwards with a while loop (while divisor * divisor <= n). 0 and 1 are not prime:\n\n```\nNumber: 91\n91 is not prime\n```",
        requirements=["Use while and a True/False variable."], constraints=WHL + INP, starter="", stdin="91\n",
        solution='n = int(input("Number: "))\nprime = n >= 2\nd = 2\nwhile d * d <= n and prime:\n    if n % d == 0:\n        prime = False\n    d += 1\nif prime:\n    print(n, "is prime")\nelse:\n    print(n, "is not prime")',
        out="Number: 91\n91 is not prime",
        tests=[T("97", "run_program('97\\n')", "Number: 97\n97 is prime", hidden=True), T("1", "run_program('1\\n')", "Number: 1\n1 is not prime", hidden=True), T("2", "run_program('2\\n')", "Number: 2\n2 is prime", hidden=True), T("while", HAS_WHILE, True, hidden=True)],
        hints=["prime = n >= 2", "Stop when d * d > n."]),
)

L2 = lesson(
    title="for loops",
    minutes=45,
    objectives=[
        "Repeat a block once for each item in a string or list with `for`.",
        "Use the loop variable inside the body.",
        "Build totals, counts and new strings in a loop.",
        "Combine `for` with `if` to filter items.",
        "Choose between `for` and `while`.",
    ],
    intro=P("""
        Often you know exactly what to repeat over: each letter of a word, each price in a basket, each name in a list. A `while` loop with an index would work, but Python has a neater tool.

        The `for` loop goes through a sequence **one item at a time** and stops by itself at the end.
    """),
    definition=P("""
        A **for loop** runs its body once for every item in a sequence (an **iterable**), putting the current item in the **loop variable**:

        ```
        for item in sequence:
            body uses item
        ```

        Strings give their characters; lists give their items, in order.
    """),
    why=P("""
        - **No counter to manage**: the loop can't run forever or skip an item.
        - **Reads like English**: `for price in prices:`.
        - **Everywhere in Python**: strings, lists, ranges, files and more all work with `for`.
    """),
    how=P("""
        Python takes the first item, assigns it to the loop variable and runs the body; then the second item, and so on. After the last item, the loop ends and the program continues.

        The loop variable is an ordinary variable. After the loop it still holds the last item. Changing it inside the body doesn't change the sequence.
    """),
    syntax=dict(
        code=D('''
            for letter in "hey":
                print(letter)

            prices = [2.50, 1.20, 3.30]
            total = 0
            for price in prices:
                total += price
            print(f"Total: £{total:.2f}")
        '''),
        notes=[
            "`for`, a variable name, `in`, the sequence, a colon.",
            "The body runs once per item.",
            "Name the variable after one item: `price` for `prices`.",
            "Totals start before the loop.",
        ],
    ),
    explanation=[
        dict(heading="Looping over a sequence", body=P("""
            ```
            for name in ["Ana", "Ben", "Cy"]:
                print("Hello,", name)
            ```

            | iteration | name | prints |
            |---|---|---|
            | 1 | "Ana" | Hello, Ana |
            | 2 | "Ben" | Hello, Ben |
            | 3 | "Cy" | Hello, Cy |
        """)),
        dict(heading="The loop variable", body=P("""
            Pick a meaningful singular name: `for word in words`, `for score in scores`, `for ch in text`. It gets a new value at the start of each iteration, so you don't update it yourself.
        """)),
        dict(heading="Accumulating results", body=P("""
            The accumulator pattern works with any type:

            ```
            total = 0              # number
            for n in numbers:
                total += n

            result = ""            # string
            for ch in word:
                result = ch + result     # builds the word backwards
            ```
        """)),
        dict(heading="Looping over strings", body=P("""
            A string is a sequence of characters, so `for ch in text:` visits every character, spaces and punctuation included. Combine it with `if` to count or filter:

            ```
            vowels = 0
            for ch in text.lower():
                if ch in "aeiou":
                    vowels += 1
            ```

            Use `.split()` first to loop over **words** instead of characters.
        """)),
        dict(heading="for or while?", body=P("""
            | Use `for` when... | Use `while` when... |
            |---|---|
            | you have a sequence to go through | you repeat until something happens |
            | the number of repeats is known | the number of repeats is unknown |
            | e.g. each letter, each item | e.g. until the password is right |
        """)),
    ],
    examples=[
        example("Each item", '''
            for name in ["Ana", "Ben", "Cy"]:
                print("Hello,", name)
        ''', "Hello, Ana\nHello, Ben\nHello, Cy", [
            "name takes each item in turn.",
            "Runs three times.",
        ]),
        example("Each character", '''
            for ch in "hey":
                print(ch.upper())
        ''', "H\nE\nY", [
            "A string gives its characters.",
            "One line per character.",
        ]),
        example("Running total", '''
            prices = [2.50, 1.20, 3.30]
            total = 0
            for price in prices:
                total += price
            print(f"Total: £{total:.2f}")
        ''', "Total: £7.00", [
            "A list of prices.",
            "Start the total.",
            "Visit each price.",
            "Add it.",
            "Print once, after the loop.",
        ]),
        example("Counting with if", '''
            text = "Programming"
            vowels = 0
            for ch in text.lower():
                if ch in "aeiou":
                    vowels += 1
            print("Vowels:", vowels)
        ''', "Vowels: 3", [
            "Some text.",
            "A counter.",
            "Lower-case so capitals count too.",
            "Is it a vowel?",
            "Count it.",
            "o, a and i.",
        ]),
        example("Words from input", '''
            sentence = input("Sentence: ")
            for word in sentence.split():
                print(word, len(word))
        ''', "Sentence: loops are fun\nloops 5\nare 3\nfun 3", [
            "Read a sentence.",
            "split() gives a list of words.",
            "Each word and its length.",
        ], stdin="loops are fun\n"),
    ],
    applications=[
        dict(title="Shopping baskets", body="Add up every price."),
        dict(title="Text tools", body="Count words, vowels or a particular letter."),
        dict(title="Reports", body="Print one line per student or product."),
        dict(title="Validation", body="Check every character of a password."),
    ],
    comparison=dict(
        title="The same loop, two ways",
        intro="Printing each letter of a word.",
        columns=["", "`while`", "`for`"],
        rows=[
            ["Code", "`i = 0`, `while i < len(w):`, `w[i]`, `i += 1`", "`for ch in w:`"],
            ["Lines", "4", "1"],
            ["Can forget the update", "Yes", "No"],
            ["Best for", "unknown repeats", "going through a sequence"],
        ],
    ),
    mistakes=[
        mistake("Resetting the total inside", '''
            for n in [10, 20, 30]:
                total = 0
                total += n
        ''', '''
            total = 0
            for n in [10, 20, 30]:
                total += n
        ''', "Anything set inside the body is set again every iteration."),
        mistake("Using the list instead of the item", '''
            for word in words:
                if len(words) > 3:
                    count += 1
        ''', '''
            for word in words:
                if len(word) > 3:
                    count += 1
        ''', "Inside the body, use the loop variable."),
        mistake("Printing inside instead of after", '''
            for n in numbers:
                total += n
                print(total)     # prints every running total
        ''', '''
            for n in numbers:
                total += n
            print(total)
        ''', "Un-indent lines that should run once, after the loop."),
        mistake("Looping over characters by accident", '''
            for word in "the cat":
                print(word)   # t, h, e, ...
        ''', '''
            for word in "the cat".split():
                print(word)
        ''', "Split a sentence to get words."),
    ],
    best=[
        "Use `for` whenever there's a sequence to go through.",
        "Name the loop variable as the singular of the sequence.",
        "Start accumulators before the loop, use them after.",
        "Use `.split()` for words, plain strings for characters.",
        "Keep the body short and focused.",
    ],
    summary=[
        "`for item in sequence:` runs the body once per item.",
        "Strings give characters; lists give items.",
        "The loop ends by itself after the last item.",
        "Accumulators (totals, counts, new strings) start before the loop.",
        "Use `while` for unknown repeats, `for` for sequences.",
    ],
    quiz=[
        output('''
            for ch in "abc":
                print(ch * 2)
        ''', ["aa\nbb\ncc", "abcabc", "a\nb\nc"], 0, "Each character is doubled on its own line.",
            whys={1: "The body runs once per character.", 2: "Each is multiplied by 2."}, topic="Looping over strings"),
        output('''
            total = 0
            for n in [3, 4, 5]:
                total += n
            print(total)
        ''', ["12", "5", "3\n7\n12"], 0, "3 + 4 + 5.",
            whys={1: "Every item is added.", 2: "print is after the loop."}, topic="Accumulating results"),
        output('''
            count = 0
            for w in "a bb ccc".split():
                if len(w) > 1:
                    count += 1
            print(count)
        ''', ["2", "3", "6"], 0, "bb and ccc are longer than 1.",
            whys={1: "a has length 1.", 2: "split() gives words, not characters."}, topic="Looping over strings"),
        output('''
            result = ""
            for ch in "abc":
                result = ch + result
            print(result)
        ''', ["cba", "abc", "c"], 0, "Each character goes in front, reversing the word.",
            whys={1: "ch is added at the front.", 2: "result keeps growing."}, topic="Accumulating results"),
        choice("Which is the best fit for a for loop?", ["Printing every name in a list", "Asking until the password is right", "Doubling until over 1000", "Reading numbers until 0"], 0,
               "A known sequence to go through.",
               whys={1: "Unknown number of tries: while.", 2: "Repeat until a condition: while.", 3: "A sentinel loop: while."}, topic="for or while?"),
        error('''
            for n in [1, 2, 3]
                print(n)
        ''', 0, "The for line needs a colon.", raises="SyntaxError", topic="Looping over a sequence"),
        blanks("Complete the loop so it prints each fruit.", '''
            fruits = ["apple", "pear"]
            ___ fruit ___ fruits:
                print(fruit)
        ''', ["for", "in", "while", "of"], ["for", "in"], "for variable in sequence.", expect="apple\npear", topic="Looping over a sequence"),
        match([['for ch in "hi":', "ch is h, then i"], ["for w in s.split():", "w is each word"], ["total = 0 before the loop", "An accumulator"], ["for n in [5, 6]:", "n is 5, then 6"]],
              prompt="Match each piece of code to what it means.", topic="The loop variable"),
        arrange("Arrange the lines so the program prints `Total: 6`.", ["total = 0", "for n in [1, 2, 3]:", "    total += n", 'print("Total:", total)'],
                "Start the total, loop, then print after.", expect="Total: 6", topic="Accumulating results"),
        write('Print each letter of `"code"` on its own line using a for loop.', "c\no\nd\ne", '''
            for letter in "code":
                print(letter)
        ''', 'for letter in "code":\n    print(letter)', topic="Looping over strings"),
    ],
    tasks=[
        task("easy", "Each letter", "With `word = \"loop\"`, print each letter on its own line with a for loop:\n\n```\nl\no\no\np\n```",
             requirements=["Use for."], constraints=FOR, starter='word = "loop"\n',
             solution='word = "loop"\nfor letter in word:\n    print(letter)', out="l\no\no\np", tests=[T("for", HAS_FOR, True, hidden=True), T("one print", "_calls('print')", 1, hidden=True)], hints=["for letter in word:", "print(letter)"]),
        task("easy", "Shopping list", "Print each item with a dash in front:\n\n```\n- milk\n- eggs\n- bread\n```",
             requirements=["Use for."], constraints=FOR, starter='items = ["milk", "eggs", "bread"]\n',
             solution='items = ["milk", "eggs", "bread"]\nfor item in items:\n    print("-", item)', out="- milk\n- eggs\n- bread", tests=[T("for", HAS_FOR, True, hidden=True)], hints=["for item in items:", "print(\"-\", item)"]),
        task("easy", "Basket total", "Add up the prices with a for loop (no `sum()`):\n\n```\nTotal: £7.00\n```",
             requirements=["No `sum()`."], constraints=FOR, starter="prices = [2.50, 1.20, 3.30]\n",
             solution='prices = [2.50, 1.20, 3.30]\ntotal = 0\nfor price in prices:\n    total += price\nprint(f"Total: £{total:.2f}")', out="Total: £7.00", tests=[T("no sum", "_calls('sum')", 0, hidden=True), T("for", HAS_FOR, True, hidden=True)], hints=["total = 0 first.", ":.2f"]),
        task("easy", "Count vowels", "Count the vowels in `text = \"Programming\"` with a for loop (no `.count()`):\n\n```\nVowels: 3\n```",
             requirements=["No `.count()`."], constraints=FOR, starter='text = "Programming"\n',
             solution='text = "Programming"\nvowels = 0\nfor ch in text.lower():\n    if ch in "aeiou":\n        vowels += 1\nprint("Vowels:", vowels)', out="Vowels: 3", tests=[T("no count", "_calls('count')", 0, hidden=True)], hints=["if ch in \"aeiou\":", "Lower the text."]),
        task("easy", "Greet everyone", "Greet each name:\n\n```\nHello, Ana!\nHello, Ben!\nHello, Cy!\n```",
             requirements=["Use for."], constraints=FOR, starter='names = ["Ana", "Ben", "Cy"]\n',
             solution='names = ["Ana", "Ben", "Cy"]\nfor name in names:\n    print(f"Hello, {name}!")', out="Hello, Ana!\nHello, Ben!\nHello, Cy!", tests=[T("for", HAS_FOR, True, hidden=True)], hints=["for name in names:", "An f-string."]),
        task("intermediate", "Longest word", "Ask for a sentence and print its longest word (the first one if there's a tie), without `max()`:\n\n```\nSentence: the elephant is big\nLongest: elephant\n```",
             requirements=["No `max()`."], constraints=FOR + INP, starter="", stdin="the elephant is big\n",
             solution='sentence = input("Sentence: ")\nlongest = ""\nfor word in sentence.split():\n    if len(word) > len(longest):\n        longest = word\nprint("Longest:", longest)', out="Sentence: the elephant is big\nLongest: elephant",
             tests=[T("tie", "run_program('cat dog ox\\n')", "Sentence: cat dog ox\nLongest: cat", hidden=True), T("no max", "_calls('max')", 0, hidden=True)], hints=["longest = \"\" to start.", "Use > so ties keep the first."]),
        task("intermediate", "Reverse a word", "Reverse a word with a for loop, without slicing:\n\n```\nWord: stressed\nReversed: desserts\n```",
             requirements=["No slicing and no `reversed()`."], constraints=FOR + INP, starter="", stdin="stressed\n",
             solution='word = input("Word: ")\nresult = ""\nfor ch in word:\n    result = ch + result\nprint("Reversed:", result)', out="Word: stressed\nReversed: desserts",
             tests=[T("other", "run_program('abc\\n')", "Word: abc\nReversed: cba", hidden=True), T("no slicing", "'[' not in _SOURCE and _calls('reversed') == 0", True, hidden=True)], hints=["result = \"\"", "result = ch + result"]),
        task("intermediate", "Count a letter", "Ask for text and a letter, and count that letter ignoring case, without `.count()`:\n\n```\nText: Banana Bread\nLetter: b\nb appears 2 times\n```",
             requirements=["No `.count()`."], constraints=FOR + INP, starter="", stdin="Banana Bread\nb\n",
             solution='text = input("Text: ")\nletter = input("Letter: ").lower()\ncount = 0\nfor ch in text.lower():\n    if ch == letter:\n        count += 1\nprint(letter, "appears", count, "times")', out="Text: Banana Bread\nLetter: b\nb appears 2 times", sample_lines=2,
             tests=[T("a", "run_program('Banana Bread\\nA\\n')", "Text: Banana Bread\nLetter: A\na appears 4 times", hidden=True), T("no count", "_calls('count')", 0, hidden=True)], hints=["Lower both.", "count += 1 when equal."]),
        task("intermediate", "Largest number", "Ask for numbers separated by spaces and print the largest, without `max()`:\n\n```\nNumbers: 4 19 7 3\nLargest: 19\n```",
             requirements=["No `max()` or `sorted()`."], constraints=FOR + INP, starter="", stdin="4 19 7 3\n",
             solution='parts = input("Numbers: ").split()\nlargest = int(parts[0])\nfor part in parts:\n    n = int(part)\n    if n > largest:\n        largest = n\nprint("Largest:", largest)', out="Numbers: 4 19 7 3\nLargest: 19",
             tests=[T("negatives", "run_program('-5 -2 -9\\n')", "Numbers: -5 -2 -9\nLargest: -2", hidden=True), T("no max", "_calls('max') + _calls('sorted')", 0, hidden=True)], hints=["Start with the first number, not 0.", "Convert each part."]),
        task("intermediate", "Capitalise words", "Capitalise the first letter of every word, without `.title()` or `.capitalize()`:\n\n```\nSentence: the quick fox\nThe Quick Fox\n```",
             requirements=["Build the result in a loop."], constraints=FOR + INP, starter="", stdin="the quick fox\n",
             solution='sentence = input("Sentence: ")\nresult = ""\nfor word in sentence.split():\n    result += word[0].upper() + word[1:] + " "\nprint(result.strip())', out="Sentence: the quick fox\nThe Quick Fox",
             tests=[T("one", "run_program('python\\n')", "Sentence: python\nPython", hidden=True), T("no title", "_calls('title') + _calls('capitalize')", 0, hidden=True)], hints=["word[0].upper() + word[1:]", "Strip the extra space at the end."]),
        task("advanced", "Password checker", "Count the upper-case letters, lower-case letters, digits and other characters in a password. It is `Strong` if it has at least 8 characters and at least one of each kind, otherwise `Weak`:\n\n```\nPassword: Pa55word!\nUpper: 1, lower: 5, digits: 2, other: 1\nStrong\n```",
             requirements=["One for loop with an elif chain."], constraints=FOR + INP, starter="", stdin="Pa55word!\n",
             solution='pw = input("Password: ")\nupper = lower = digits = other = 0\nfor ch in pw:\n    if ch.isupper():\n        upper += 1\n    elif ch.islower():\n        lower += 1\n    elif ch.isdigit():\n        digits += 1\n    else:\n        other += 1\nprint(f"Upper: {upper}, lower: {lower}, digits: {digits}, other: {other}")\nif len(pw) >= 8 and upper and lower and digits and other:\n    print("Strong")\nelse:\n    print("Weak")',
             out="Password: Pa55word!\nUpper: 1, lower: 5, digits: 2, other: 1\nStrong",
             tests=[T("weak", "run_program('password\\n')", "Password: password\nUpper: 0, lower: 8, digits: 0, other: 0\nWeak", hidden=True), T("short", "run_program('A1b!\\n')", "Password: A1b!\nUpper: 1, lower: 1, digits: 1, other: 1\nWeak", hidden=True)],
             hints=["isupper, islower, isdigit.", "Counts of 0 are falsy."]),
        task("advanced", "Run-length code", "Compress a word by writing each letter followed by how many times it repeats in a row:\n\n```\nText: aaabccdd\na3b1c2d2\n```",
             requirements=["One for loop; remember the previous letter."], constraints=FOR + INP, starter="", stdin="aaabccdd\n",
             solution='text = input("Text: ")\nresult = ""\nprev = ""\ncount = 0\nfor ch in text:\n    if ch == prev:\n        count += 1\n    else:\n        if prev:\n            result += prev + str(count)\n        prev = ch\n        count = 1\nif prev:\n    result += prev + str(count)\nprint(result)', out="Text: aaabccdd\na3b1c2d2",
             tests=[T("single", "run_program('x\\n')", "Text: x\nx1", hidden=True), T("again", "run_program('aabaa\\n')", "Text: aabaa\na2b1a2", hidden=True)],
             hints=["Track prev and count.", "Add the last group after the loop."]),
        task("advanced", "Caesar shift", "Shift every lower-case letter 3 places along the alphabet (wrapping z to c). Other characters stay the same. Use `ALPHABET.index()`:\n\n```\nMessage: hello, zoe\nkhoor, crh\n```",
             requirements=["Use a for loop over the message."], constraints=FOR + INP, starter='ALPHABET = "abcdefghijklmnopqrstuvwxyz"\n', stdin="hello, zoe\n",
             solution='ALPHABET = "abcdefghijklmnopqrstuvwxyz"\nmessage = input("Message: ")\nresult = ""\nfor ch in message:\n    if ch in ALPHABET:\n        result += ALPHABET[(ALPHABET.index(ch) + 3) % 26]\n    else:\n        result += ch\nprint(result)', out="Message: hello, zoe\nkhoor, crh",
             tests=[T("xyz", "run_program('xyz abc\\n')", "Message: xyz abc\nabc def", hidden=True), T("capitals kept", "run_program('Hi!\\n')", "Message: Hi!\nHl!", hidden=True)],
             hints=["(index + 3) % 26 wraps around.", "Keep non-letters as they are."]),
        task("debugging", "Fix: the total keeps resetting", "This prints `Total: 30` instead of 60. Fix it:\n\n```\nTotal: 60\n```",
             requirements=["Keep the loop."], constraints=FOR, starter='for n in [10, 20, 30]:\n    total = 0\n    total += n\nprint("Total:", total)\n',
             solution='total = 0\nfor n in [10, 20, 30]:\n    total += n\nprint("Total:", total)', out="Total: 60", hints=["total = 0 runs every iteration.", "Move it above the loop."]),
        task("debugging", "Fix: wrong variable", "This should count the words longer than 3 letters but prints 4. Fix it:\n\n```\nLong words: 2\n```",
             requirements=["Keep the loop."], constraints=FOR, starter='words = ["tree", "ox", "apple", "cat"]\ncount = 0\nfor word in words:\n    if len(words) > 3:\n        count += 1\nprint("Long words:", count)\n',
             solution='words = ["tree", "ox", "apple", "cat"]\ncount = 0\nfor word in words:\n    if len(word) > 3:\n        count += 1\nprint("Long words:", count)', out="Long words: 2", hints=["len(words) is the list's length.", "Use word."]),
        task("real-world", "Till receipt", "Ask for prices separated by commas. Print each item's line, then the number of items and the total:\n\n```\nPrices: 2.50, 1.20, 4\nItem 1: £2.50\nItem 2: £1.20\nItem 3: £4.00\nItems: 3\nTotal: £7.70\n```",
             requirements=["One for loop with a counter and a total."], constraints=FOR + INP, starter="", stdin="2.50, 1.20, 4\n",
             solution='text = input("Prices: ")\ncount = 0\ntotal = 0\nfor part in text.split(","):\n    price = float(part)\n    count += 1\n    total += price\n    print(f"Item {count}: £{price:.2f}")\nprint("Items:", count)\nprint(f"Total: £{total:.2f}")',
             out="Prices: 2.50, 1.20, 4\nItem 1: £2.50\nItem 2: £1.20\nItem 3: £4.00\nItems: 3\nTotal: £7.70", sample_lines=2,
             tests=[T("one", "run_program('9.99\\n')", "Prices: 9.99\nItem 1: £9.99\nItems: 1\nTotal: £9.99", hidden=True), T("for", HAS_FOR, True, hidden=True)],
             hints=["split(\",\")", "float() ignores the spaces."]),
    ],
    challenge=challenge("Intermediate", "Word statistics",
        "Ask for a sentence and print the number of words, the average word length (1 decimal) and the shortest word (the first if there's a tie), without `min()` or `max()`:\n\n```\nSentence: loops make code shorter\nWords: 4\nAverage length: 5.0\nShortest: make\n```",
        requirements=["One for loop."], constraints=FOR + INP, starter="", stdin="loops make code shorter\n",
        solution='sentence = input("Sentence: ")\ncount = 0\nletters = 0\nshortest = ""\nfor word in sentence.split():\n    count += 1\n    letters += len(word)\n    if shortest == "" or len(word) < len(shortest):\n        shortest = word\nprint("Words:", count)\nprint(f"Average length: {letters / count:.1f}")\nprint("Shortest:", shortest)',
        out="Sentence: loops make code shorter\nWords: 4\nAverage length: 5.0\nShortest: make", sample_lines=2,
        tests=[T("other", "run_program('a bb ccc\\n')", "Sentence: a bb ccc\nWords: 3\nAverage length: 2.0\nShortest: a", hidden=True), T("no min", "_calls('min') + _calls('max')", 0, hidden=True)],
        hints=["Count words and letters.", "Use < so ties keep the first."]),
)

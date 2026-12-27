"""Module 10, lessons 3-4: Logical errors and try-except."""
from lib import *
from m10_l1_2 import ERR, INP, defines

HAS_TRY = "_has('Try')"
NO_BARE = "not any(type(n).__name__ == 'ExceptHandler' and n.type is None for n in __import__('ast').walk(_tree()))"

L3 = lesson(
    title="Logical errors",
    minutes=40,
    objectives=[
        "Explain what a logical error (bug) is.",
        "Find bugs by printing values while the program runs.",
        "Trace code by hand with a table of variables.",
        "Test functions against answers you already know.",
        "Recognise the most common logical mistakes.",
    ],
    intro=P("""
        The scariest error is the one with **no message**. The program runs, finishes and prints an answer... which is wrong.

        That's a **logical error**, or bug. Python can't spot it because the code is perfectly valid; it just doesn't do what you meant. Finding bugs is a skill, and this lesson gives you the tools.
    """),
    definition=P("""
        A **logical error** is a mistake in the program's logic: it runs without crashing but gives the wrong result.

        ```
        def average(a, b):
            return a + b / 2      # bug: should be (a + b) / 2

        print(average(4, 8))      # 8.0, not 6.0
        ```

        No traceback, no warning: you only notice by checking the answer.
    """),
    why=P("""
        - **Silent**: the program looks fine, so bugs can go unnoticed for a long time.
        - **Costly**: a wrong total on a bill or a wrong grade matters more than a crash.
        - **Common**: most debugging time is spent on logical errors, not syntax.
    """),
    how=P("""
        Finding a logical error follows a cycle:

        1. **Notice**: compare the output with an answer you worked out yourself.
        2. **Narrow down**: print variables at key points, or trace by hand, to see where the values first go wrong.
        3. **Fix** the line where reality differs from your plan.
        4. **Re-test** with several inputs, including edge cases (0, empty, the boundary of an `if`).

        Known-answer tests make step 1 automatic: `print(average(4, 8) == 6)` shows `False` straight away.
    """),
    syntax=dict(
        code=D('''
            def average(a, b):
                total = a + b
                print("debug: total =", total)
                return total / 2

            print(average(4, 8) == 6)
        '''),
        notes=[
            "The function under test.",
            "Work out an intermediate value.",
            "A temporary debug print.",
            "Brackets aren't needed here: total is already summed.",
            "A known-answer test: True means correct.",
        ],
    ),
    explanation=[
        dict(heading="What a logical error is", body=P("""
            | | Syntax | Runtime | Logical |
            |---|---|---|---|
            | Runs? | no | partly | fully |
            | Message? | yes | yes | **no** |
            | How you notice | Python refuses | it crashes | the answer is wrong |
        """)),
        dict(heading="Finding bugs with print", body=P("""
            Add temporary prints to see what's really happening:

            ```
            for n in nums:
                print("n =", n, "total =", total)
                total += n
            ```

            Label each print so you know which value is which, and remove them once the bug is fixed.
        """)),
        dict(heading="Tracing by hand", body=P("""
            Make a table with a column per variable and a row per step:

            | step | i | total |
            |---|---|---|
            | start | - | 0 |
            | 1 | 1 | 1 |
            | 2 | 2 | 3 |

            Compare it with what you expected. The first row that differs shows the bug.
        """)),
        dict(heading="Testing with known answers", body=P("""
            ```
            print(is_even(4) == True)
            print(is_even(7) == False)
            print(average([2, 4]) == 3)
            print(grade(50) == "pass")     # the boundary!
            ```

            Test typical values, **edge cases** (0, empty, one item) and **boundaries** (exactly 50 when the rule is "50 or more").
        """)),
        dict(heading="Common logical errors", body=P("""
            - **Off by one**: `range(1, n)` misses n; `<` instead of `<=`.
            - **Operator precedence**: `a + b / 2` vs `(a + b) / 2`.
            - **Reset in the wrong place**: `total = 0` inside the loop.
            - **Wrong branch order**: `if mark >= 50` before `if mark >= 80`.
            - **Return too early**: `return` inside the loop.
            - **and/or mix-ups**: `if x < 0 and x > 100` is never True.
        """)),
    ],
    examples=[
        example("Precedence bug, fixed", '''
            def average(a, b):
                return (a + b) / 2

            print(average(4, 8))
            print(average(4, 8) == 6)
        ''', "6.0\nTrue", [
            "Average of two numbers.",
            "Brackets make the addition happen first.",
            "The answer.",
            "A known-answer test.",
        ]),
        example("Debug prints", '''
            nums = [3, 5, 2]
            total = 0
            for n in nums:
                total += n
                print("after", n, "total is", total)
            print("Total:", total)
        ''', "after 3 total is 3\nafter 5 total is 8\nafter 2 total is 10\nTotal: 10", [
            "Data.",
            "Start at zero, outside the loop.",
            "Each number.",
            "Add it.",
            "A debug print shows each step.",
            "The real output.",
        ]),
        example("Off by one, fixed", '''
            def count_to(n):
                return list(range(1, n + 1))

            print(count_to(5))
            print(len(count_to(5)) == 5)
        ''', "[1, 2, 3, 4, 5]\nTrue", [
            "Numbers from 1 to n.",
            "range stops before its end, so use n + 1.",
            "Check by eye.",
            "Check by test.",
        ]),
        example("Branch order", '''
            def grade(mark):
                if mark >= 80:
                    return "distinction"
                if mark >= 50:
                    return "pass"
                return "fail"

            for m in [85, 80, 50, 49]:
                print(m, grade(m))
        ''', "85 distinction\n80 distinction\n50 pass\n49 fail", [
            "Grade bands.",
            "Check the highest band first...",
            "...otherwise 85 would just be pass.",
            "The next band.",
            "Its result.",
            "The rest.",
            "Test typical values and both boundaries.",
            "Print each result.",
        ]),
        example("Known-answer tests", '''
            def is_leap(year):
                return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

            tests = {2024: True, 1900: False, 2000: True, 2023: False}
            for year, expected in tests.items():
                print(year, is_leap(year) == expected)
        ''', "2024 True\n1900 True\n2000 True\n2023 True", [
            "The rule has exceptions.",
            "Every 4 years, except centuries, except every 400.",
            "Years with known answers, including the tricky ones.",
            "Check each.",
            "True means the function agreed.",
        ]),
    ],
    applications=[
        dict(title="Money", body="Bills, discounts and tax must be exactly right."),
        dict(title="Grades", body="Boundary marks (exactly 50) are classic bug spots."),
        dict(title="Games", body="Scores, lives and collisions that are off by one."),
        dict(title="Data reports", body="Averages and percentages that quietly use the wrong count."),
    ],
    comparison=dict(
        title="Bug-hunting tools",
        intro="Ways to find a logical error.",
        columns=["Tool", "How", "Best for"],
        rows=[
            ["Debug prints", "print labelled values", "seeing values change in loops"],
            ["Hand tracing", "a table of variables", "short loops and conditions"],
            ["Known-answer tests", "`print(f(x) == expected)`", "checking fixes and boundaries"],
            ["Rubber duck", "explain the code line by line aloud", "spotting wrong assumptions"],
        ],
    ),
    mistakes=[
        mistake("Total reset inside the loop", '''
            for n in nums:
                total = 0
                total += n
        ''', '''
            total = 0
            for n in nums:
                total += n
        ''', "Start values go before the loop."),
        mistake("Returning inside the loop", '''
            def total(nums):
                t = 0
                for n in nums:
                    t += n
                    return t
        ''', '''
            def total(nums):
                t = 0
                for n in nums:
                    t += n
                return t
        ''', "The return should come after the loop finishes."),
        mistake("Impossible conditions", '''
            if age < 0 and age > 120:
                print("Invalid")
        ''', '''
            if age < 0 or age > 120:
                print("Invalid")
        ''', "A value can't be below 0 and above 120 at once."),
        mistake("Testing only the easy case", '''
            print(grade(75))
        ''', '''
            print(grade(75), grade(50), grade(49), grade(0))
        ''', "Test boundaries and edge cases, not just one typical value."),
    ],
    best=[
        "Work out the expected answer before running the code.",
        "Test boundaries and edge cases.",
        "Label debug prints, and remove them afterwards.",
        "Trace short code by hand when the output surprises you.",
        "Fix one bug at a time and re-test.",
    ],
    summary=[
        "Logical errors give wrong answers without any message.",
        "You find them by comparing output with known answers.",
        "Debug prints and hand traces show where values go wrong.",
        "Boundaries and edge cases hide most bugs.",
        "Common causes: off by one, precedence, resets, branch order.",
    ],
    quiz=[
        output('''
            def average(a, b):
                return a + b / 2

            print(average(4, 8))
        ''', ["8.0", "6.0", "6"], 0, "Division happens first: 4 + 4.0.",
            whys={1: "That's what (a + b) / 2 would give.", 2: "/ always gives a float."}, topic="Common logical errors"),
        output('''
            total = 0
            for n in [1, 2, 3]:
                total = 0
                total += n
            print(total)
        ''', ["3", "6", "0"], 0, "total is reset each time, so only the last number counts.",
            whys={1: "The reset is inside the loop.", 2: "3 is added after the reset."}, topic="Common logical errors"),
        output('''
            nums = []
            for i in range(1, 4):
                nums.append(i)
            print(nums)
        ''', ["[1, 2, 3]", "[1, 2, 3, 4]", "[0, 1, 2, 3]"], 0, "range(1, 4) stops before 4.",
            whys={1: "The stop value isn't included.", 2: "It starts at 1."}, topic="Tracing by hand"),
        output('''
            def grade(mark):
                if mark >= 50:
                    return "pass"
                if mark >= 80:
                    return "distinction"
                return "fail"

            print(grade(90))
        ''', ["pass", "distinction", "fail"], 0, "90 >= 50 is checked first, so distinction is never reached.",
            whys={1: "The branches are in the wrong order.", 2: "90 is at least 50."}, topic="Common logical errors"),
        choice("A program runs without any error message but prints the wrong total. What kind of error is it?", ["A logical error", "A syntax error", "A runtime error", "An IndentationError"], 0,
               "Wrong answers with no message are logical errors.",
               whys={1: "Then nothing would run.", 2: "Then it would crash with a traceback.", 3: "That's a syntax error."}, topic="What a logical error is"),
        choice("The rule is \"50 or more passes\". Which mark is the most important to test?", ["50", "75", "100", "20"], 0,
               "Boundaries are where < and <= mistakes show up.",
               whys={1: "A typical value rarely reveals the bug.", 2: "It's far from the boundary.", 3: "It's far from the boundary."}, topic="Testing with known answers"),
        error('''
            def total(nums):
                t = 0
                for n in nums:
                    t += n
                    return t

            print(total([1, 2, 3]))
        ''', 4, "return is inside the loop, so only the first number is added. It prints 1, not 6.", topic="Common logical errors"),
        blanks("Fix the bug so it prints `10`.", '''
            nums = [1, 2, 3, 4]
            total = ___
            for n in nums:
                total ___ n
            print(total)
        ''', ["0", "+=", "=", "1"], ["0", "+="], "Start at 0 and add each number.", expect="10", topic="Finding bugs with print"),
        match([["Debug print", "Shows values while the code runs"], ["Hand trace", "A table of variables, step by step"], ["Known-answer test", "Compares the result with the right answer"], ["Edge case", "An unusual input like 0 or empty"]],
              prompt="Match each technique to its meaning.", topic="Testing with known answers"),
        arrange("Arrange the lines so the program checks `double` and prints `True`.", ["def double(n):", "    return n * 2", "print(double(5) == 10)"],
                "Define, then compare with the known answer.", expect="True", topic="Testing with known answers"),
        write("Fix the bug: `print(10 + 20 / 2)` should print the average of 10 and 20.", "15.0", '''
            print((10 + 20) / 2)
        ''', "Brackets make the addition happen first.", topic="Common logical errors"),
    ],
    tasks=[
        task("easy", "Fix the average", "The average is wrong. Fix it:\n\n```\n6.0\n```",
             requirements=["Keep the function."], constraints=ERR, starter="def average(a, b):\n    return a + b / 2\n\nprint(average(4, 8))\n",
             solution="def average(a, b):\n    return (a + b) / 2\n\nprint(average(4, 8))", out="6.0", tests=[T("value", "average(1, 2)", 1.5, hidden=True)], hints=["Division happens before addition.", "Add brackets."]),
        task("easy", "Fix the count", "This should print 1 to 5, but stops at 4. Fix it:\n\n```\n1\n2\n3\n4\n5\n```",
             requirements=["Keep range()."], constraints=ERR, starter="for n in range(1, 5):\n    print(n)\n",
             solution="for n in range(1, 6):\n    print(n)", out="1\n2\n3\n4\n5", hints=["range stops before its end value.", "range(1, 6)"]),
        task("easy", "Fix the total", "The total is wrong. Fix it:\n\n```\n15\n```",
             requirements=["Keep the loop."], constraints=ERR, starter="total = 0\nfor n in [4, 5, 6]:\n    total = n\nprint(total)\n",
             solution="total = 0\nfor n in [4, 5, 6]:\n    total += n\nprint(total)", out="15", hints=["= replaces the value.", "Use +=."]),
        task("easy", "Fix the pass rule", "50 should pass. Fix the condition:\n\n```\n50 pass\n49 fail\n```",
             requirements=["Keep the function."], constraints=ERR, starter='def result(mark):\n    if mark > 50:\n        return "pass"\n    return "fail"\n\nprint(50, result(50))\nprint(49, result(49))\n',
             solution='def result(mark):\n    if mark >= 50:\n        return "pass"\n    return "fail"\n\nprint(50, result(50))\nprint(49, result(49))', out="50 pass\n49 fail",
             tests=[T("boundary", "[result(50), result(51), result(0)]", ["pass", "pass", "fail"], hidden=True)], hints=["Test the boundary.", ">= includes 50."]),
        task("easy", "Known-answer tests", "Write `square(n)` and test it: print whether `square(3) == 9`, `square(0) == 0` and `square(-4) == 16`:\n\n```\nTrue\nTrue\nTrue\n```",
             requirements=["Print the comparisons."], constraints=ERR, starter="",
             solution="def square(n):\n    return n * n\n\nprint(square(3) == 9)\nprint(square(0) == 0)\nprint(square(-4) == 16)", out="True\nTrue\nTrue",
             tests=[T("value", "square(11)", 121, hidden=True), T("compares", "_has('Compare')", True, hidden=True)], hints=["return n * n", "print(square(3) == 9)"]),
        task("intermediate", "Fix the branch order", "Every mark of 50 or more says `pass`, even 90. Fix it:\n\n```\n90 distinction\n65 pass\n30 fail\n```",
             requirements=["Keep three bands."], constraints=ERR, starter='def grade(mark):\n    if mark >= 50:\n        return "pass"\n    elif mark >= 80:\n        return "distinction"\n    return "fail"\n\nfor m in [90, 65, 30]:\n    print(m, grade(m))\n',
             solution='def grade(mark):\n    if mark >= 80:\n        return "distinction"\n    elif mark >= 50:\n        return "pass"\n    return "fail"\n\nfor m in [90, 65, 30]:\n    print(m, grade(m))', out="90 distinction\n65 pass\n30 fail",
             tests=[T("boundaries", "[grade(80), grade(79), grade(50), grade(49)]", ["distinction", "pass", "pass", "fail"], hidden=True)], hints=["The first matching branch wins.", "Check the highest band first."]),
        task("intermediate", "Fix the early return", "`count_evens` returns too soon. Fix it:\n\n```\n3\n0\n```",
             requirements=["Keep the loop."], constraints=ERR, starter="def count_evens(nums):\n    count = 0\n    for n in nums:\n        if n % 2 == 0:\n            count += 1\n        return count\n\nprint(count_evens([2, 3, 4, 6]))\nprint(count_evens([]))\n",
             solution="def count_evens(nums):\n    count = 0\n    for n in nums:\n        if n % 2 == 0:\n            count += 1\n    return count\n\nprint(count_evens([2, 3, 4, 6]))\nprint(count_evens([]))", out="3\n0",
             tests=[T("odd first", "count_evens([1, 2])", 1, hidden=True)], hints=["Where is the return?", "It should run after the loop."]),
        task("intermediate", "Fix the impossible check", "`valid_age` accepts everything. Fix the condition (0 to 120 is valid):\n\n```\nTrue\nFalse\nFalse\n```",
             requirements=["Keep the function."], constraints=ERR, starter="def valid_age(age):\n    if age < 0 and age > 120:\n        return False\n    return True\n\nprint(valid_age(30))\nprint(valid_age(-1))\nprint(valid_age(130))\n",
             solution="def valid_age(age):\n    if age < 0 or age > 120:\n        return False\n    return True\n\nprint(valid_age(30))\nprint(valid_age(-1))\nprint(valid_age(130))", out="True\nFalse\nFalse",
             tests=[T("edges", "[valid_age(0), valid_age(120), valid_age(121)]", [True, True, False], hidden=True)], hints=["Can a number be below 0 and above 120?", "Use or."]),
        task("intermediate", "Trace the loop", "Add a debug print inside the loop showing `i` and `total` (as below), then the final line:\n\n```\ni=1 total=1\ni=2 total=3\ni=3 total=6\nTotal: 6\n```",
             requirements=["One print inside the loop."], constraints=ERR, starter="total = 0\nfor i in range(1, 4):\n    total += i\nprint(\"Total:\", total)\n",
             solution='total = 0\nfor i in range(1, 4):\n    total += i\n    print(f"i={i} total={total}")\nprint("Total:", total)', out="i=1 total=1\ni=2 total=3\ni=3 total=6\nTotal: 6", hints=["Print after adding.", "f\"i={i} total={total}\""]),
        task("intermediate", "Fix the discount", "Orders of £50 or more get 10% off. The bill is wrong. Fix it:\n\n```\nTotal: 45.00\nTotal: 40.00\n```",
             requirements=["Keep the function."], constraints=ERR, starter='def bill(amount):\n    if amount >= 50:\n        amount = amount * 0.1\n    return amount\n\nprint(f"Total: {bill(50):.2f}")\nprint(f"Total: {bill(40):.2f}")\n',
             solution='def bill(amount):\n    if amount >= 50:\n        amount = amount * 0.9\n    return amount\n\nprint(f"Total: {bill(50):.2f}")\nprint(f"Total: {bill(40):.2f}")', out="Total: 45.00\nTotal: 40.00",
             tests=[T("value", "round(bill(100), 2)", 90.0, hidden=True)], hints=["10% off means paying 90%.", "amount * 0.9"]),
        task("advanced", "Find the two bugs", "`longest_word` has two bugs: it skips the first word and returns the shortest word. Fix both:\n\n```\nbanana\nkiwi\n```",
             requirements=["Keep the loop."], constraints=ERR, starter='def longest_word(words):\n    best = ""\n    for i in range(1, len(words)):\n        if len(words[i]) < len(best) or best == "":\n            best = words[i]\n    return best\n\nprint(longest_word(["fig", "banana", "kiwi"]))\nprint(longest_word(["kiwi", "fig"]))\n',
             solution='def longest_word(words):\n    best = ""\n    for i in range(0, len(words)):\n        if len(words[i]) > len(best):\n            best = words[i]\n    return best\n\nprint(longest_word(["fig", "banana", "kiwi"]))\nprint(longest_word(["kiwi", "fig"]))', out="banana\nkiwi",
             tests=[T("tie", "longest_word(['ab', 'cd'])", "ab", hidden=True), T("empty", "longest_word([])", "", hidden=True)], hints=["Trace it by hand with [\"kiwi\", \"fig\"].", "Start at index 0 and use >."]),
        task("advanced", "Write the tests", "Write `verify(label, got, expected)` that prints `PASS label` or `FAIL label: got X, expected Y`. Use it to test the given `is_leap` with 2024, 1900, 2000 and 2023. One test fails, which shows the bug (don't fix it):\n\n```\nPASS 2024\nFAIL 1900: got True, expected False\nPASS 2000\nPASS 2023\n```",
             requirements=["Use verify for every test."], constraints=ERR, starter="def is_leap(year):\n    return year % 4 == 0\n",
             solution='def is_leap(year):\n    return year % 4 == 0\n\ndef verify(label, got, expected):\n    if got == expected:\n        print("PASS", label)\n    else:\n        print(f"FAIL {label}: got {got}, expected {expected}")\n\nverify("2024", is_leap(2024), True)\nverify("1900", is_leap(1900), False)\nverify("2000", is_leap(2000), True)\nverify("2023", is_leap(2023), False)',
             out="PASS 2024\nFAIL 1900: got True, expected False\nPASS 2000\nPASS 2023",
             tests=[T("check", "output_of(verify, 'x', 1, 2)", "FAIL x: got 1, expected 2", hidden=True)], hints=["Compare got with expected.", "f\"FAIL {label}: got {got}, expected {expected}\""]),
        task("advanced", "Fix the change maker", "`make_change(pence)` should return coin counts using 50p, 20p, 10p, 5p, 2p and 1p, using as few coins as possible. It has two bugs. Fix them:\n\n```\n{50: 1, 20: 1, 5: 1, 2: 1, 1: 1}\n{}\n```",
             requirements=["Return a dictionary of the coins used."], constraints=ERR,
             starter="COINS = [1, 2, 5, 10, 20, 50]\n\ndef make_change(pence):\n    result = {}\n    for coin in COINS:\n        count = pence // coin\n        if count > 0:\n            result[coin] = count\n    return result\n\nprint(make_change(78))\nprint(make_change(0))\n",
             solution="COINS = [50, 20, 10, 5, 2, 1]\n\ndef make_change(pence):\n    result = {}\n    for coin in COINS:\n        count = pence // coin\n        if count > 0:\n            result[coin] = count\n            pence -= count * coin\n    return result\n\nprint(make_change(78))\nprint(make_change(0))",
             out="{50: 1, 20: 1, 5: 1, 2: 1, 1: 1}\n{}", tests=[T("value", "make_change(40)", {20: 2}, hidden=True), T("big", "make_change(188)", {50: 3, 20: 1, 10: 1, 5: 1, 2: 1, 1: 1}, hidden=True)],
             hints=["Start with the biggest coin.", "Take away what you've given."]),
        task("debugging", "Fix: average of a list", "The average is too big. Fix it:\n\n```\n5.0\n```",
             requirements=["Keep the loop."], constraints=ERR, starter="def average(nums):\n    total = 0\n    for n in nums:\n        total += n\n    return total / (len(nums) - 1)\n\nprint(average([3, 5, 7]))\n",
             solution="def average(nums):\n    total = 0\n    for n in nums:\n        total += n\n    return total / len(nums)\n\nprint(average([3, 5, 7]))", out="5.0", tests=[T("value", "average([2, 4])", 3.0, hidden=True)], hints=["Divide by how many numbers there are.", "len(nums)"]),
        task("debugging", "Fix: counting vowels", "The count is wrong for capitals. Fix it:\n\n```\n4\n```",
             requirements=["Keep the function."], constraints=ERR, starter='def vowels(text):\n    count = 0\n    for ch in text:\n        if ch in "aeiou":\n            count += 1\n    return count\n\nprint(vowels("ApplE pIe"))\n',
             solution='def vowels(text):\n    count = 0\n    for ch in text.lower():\n        if ch in "aeiou":\n            count += 1\n    return count\n\nprint(vowels("ApplE pIe"))', out="4", tests=[T("caps", "vowels('AEIOU')", 5, hidden=True)], hints=["\"A\" isn't in \"aeiou\".", "Lower-case the text first."]),
        task("real-world", "Fix the bill splitter", "Each person should pay the bill plus tip, split equally, rounded to 2 decimals. Fix the three bugs:\n\n```\nBill: 60\nTip percent: 10\nPeople: 3\nEach pays: £22.00\n```",
             requirements=["Keep the function."], constraints=ERR + INP, stdin="60\n10\n3\n",
             starter='def share(bill, tip_percent, people):\n    total = bill + tip_percent / 100\n    return total / people + 1\n\nbill = float(input("Bill: "))\ntip = float(input("Tip percent: "))\npeople = int(input("People: "))\nprint(f"Each pays: £{share(bill, people, tip):.2f}")\n',
             solution='def share(bill, tip_percent, people):\n    total = bill * (1 + tip_percent / 100)\n    return total / people\n\nbill = float(input("Bill: "))\ntip = float(input("Tip percent: "))\npeople = int(input("People: "))\nprint(f"Each pays: £{share(bill, tip, people):.2f}")',
             out="Bill: 60\nTip percent: 10\nPeople: 3\nEach pays: £22.00", sample_lines=3,
             tests=[T("value", "share(100, 0, 4)", 25.0, hidden=True), T("other", "run_program('40\\n25\\n2\\n').split(chr(10))[-1]", "Each pays: £25.00", hidden=True)],
             hints=["Work out one example by hand and compare.", "Check the tip formula, the + 1 and the argument order."]),
    ],
    challenge=challenge("Intermediate", "Fix the FizzBuzz",
        "For 1 to n, print `FizzBuzz` for multiples of 15, `Fizz` for multiples of 3, `Buzz` for multiples of 5, otherwise the number. This version has two bugs. Fix them:\n\n```\n1\n2\nFizz\n4\nBuzz\nFizz\n7\n8\nFizz\nBuzz\n11\nFizz\n13\n14\nFizzBuzz\n```",
        requirements=["Keep the function."], constraints=ERR,
        starter='def fizzbuzz(n):\n    for i in range(1, n):\n        if i % 3 == 0:\n            print("Fizz")\n        elif i % 5 == 0:\n            print("Buzz")\n        elif i % 15 == 0:\n            print("FizzBuzz")\n        else:\n            print(i)\n\nfizzbuzz(15)\n',
        solution='def fizzbuzz(n):\n    for i in range(1, n + 1):\n        if i % 15 == 0:\n            print("FizzBuzz")\n        elif i % 3 == 0:\n            print("Fizz")\n        elif i % 5 == 0:\n            print("Buzz")\n        else:\n            print(i)\n\nfizzbuzz(15)',
        out="1\n2\nFizz\n4\nBuzz\nFizz\n7\n8\nFizz\nBuzz\n11\nFizz\n13\n14\nFizzBuzz",
        tests=[T("small", "output_of(fizzbuzz, 3)", "1\n2\nFizz", hidden=True)],
        hints=["Is 15 printed at all?", "Check the most specific rule first."]),
)

L4 = lesson(
    title="try-except",
    minutes=45,
    objectives=[
        "Handle an exception with `try` and `except`.",
        "Catch a specific exception type instead of every error.",
        "Use the exception object with `as e`.",
        "Keep the `try` block small.",
        "Retry input in a loop until it's valid.",
    ],
    intro=P("""
        Checking every value before using it ("look before you leap") works, but some checks are awkward. Is `"-3.5"` a valid number? Writing that check by hand is fiddly.

        Python's other approach is "**try it, and handle it if it fails**". That's what `try` and `except` do: your program keeps running instead of crashing.
    """),
    definition=P("""
        A **try-except** statement runs risky code in a `try` block. If an exception happens there, Python jumps to the matching `except` block instead of crashing:

        ```
        try:
            age = int(input("Age: "))
            print("Next year:", age + 1)
        except ValueError:
            print("That's not a number")
        ```

        If no exception happens, the `except` block is skipped.
    """),
    why=P("""
        - **No crashes**: bad input or missing data gets a friendly message.
        - **Simpler code**: `float(text)` already knows what a valid number is.
        - **Recovery**: ask again, use a default, or skip the bad item and carry on.
    """),
    how=P("""
        1. Python runs the `try` block line by line.
        2. If a line raises an exception, the **rest of the try block is skipped**.
        3. Python looks for an `except` whose type matches the exception (or a parent type).
        4. If one matches, its block runs and the program continues after the whole statement.
        5. If none matches, the exception carries on as normal and crashes the program.

        `except ValueError as e:` also gives you the exception object; `str(e)` is its message.

        Avoid a bare `except:` with no type: it also hides bugs like typos (`NameError`).
    """),
    syntax=dict(
        code=D('''
            text = "12x"
            try:
                number = int(text)
                print("Got", number)
            except ValueError as e:
                print("Problem:", e)
            print("Carrying on")
        '''),
        notes=[
            "Text that isn't a number.",
            "Start the risky part.",
            "This raises ValueError...",
            "...so this line is skipped.",
            "The matching handler, with the exception as e.",
            "str(e) is the message.",
            "The program continues.",
        ],
    ),
    explanation=[
        dict(heading="The try statement", body=P("""
            ```
            try:
                risky code
            except SomeError:
                what to do instead
            ```

            Both blocks are indented. A `try` must have at least one `except` (or a `finally`, lesson 7).
        """)),
        dict(heading="Catching a specific exception", body=P("""
            Name the exception you expect:

            ```
            try:
                result = a / b
            except ZeroDivisionError:
                result = None
            ```

            Any **other** exception (say a `NameError` from a typo) still crashes, which is what you want: it's a bug to fix, not a situation to handle.
        """)),
        dict(heading="The exception object", body=P("""
            ```
            try:
                int("abc")
            except ValueError as e:
                print(type(e).__name__)   # ValueError
                print(e)                  # invalid literal for int() with base 10: 'abc'
            ```

            Useful for logs and messages, though users usually need a friendlier explanation.
        """)),
        dict(heading="Where to put try", body=P("""
            Keep the `try` block **small**: only the line that can fail.

            ```
            text = input("Price: ")
            try:
                price = float(text)
            except ValueError:
                price = 0
            print(price * 2)
            ```

            A huge try block catches errors from lines you didn't mean to protect.
        """)),
        dict(heading="Retrying with a loop", body=P("""
            ```
            while True:
                try:
                    age = int(input("Age: "))
                    break
                except ValueError:
                    print("Please type a whole number")
            ```

            `break` only runs if `int()` succeeded. Otherwise the loop asks again.
        """)),
    ],
    examples=[
        example("Catching bad input", '''
            text = input("Number: ")
            try:
                n = float(text)
                print("Double:", n * 2)
            except ValueError:
                print("That isn't a number")
        ''', "Number: 2.5x\nThat isn't a number", [
            "Read some text.",
            "Try the conversion...",
            "...which fails for 2.5x.",
            "Skipped.",
            "ValueError is caught...",
            "...and handled.",
        ], stdin="2.5x\n"),
        example("Dividing safely", '''
            def ratio(a, b):
                try:
                    return a / b
                except ZeroDivisionError:
                    return None

            print(ratio(6, 4))
            print(ratio(6, 0))
        ''', "1.5\nNone", [
            "A function.",
            "Try to divide.",
            "Fine unless b is 0.",
            "Only this exception is handled.",
            "A default instead of a crash.",
            "Normal case.",
            "Handled case.",
        ]),
        example("Reading the message", '''
            try:
                number = int("twelve")
            except ValueError as e:
                print("Error type:", type(e).__name__)
                print("Message:", e)
        ''', "Error type: ValueError\nMessage: invalid literal for int() with base 10: 'twelve'", [
            "Start.",
            "int() can't read words.",
            "Keep the exception as e.",
            "Its type's name.",
            "Its message.",
        ]),
        example("Retry until valid", '''
            while True:
                try:
                    age = int(input("Age: "))
                    break
                except ValueError:
                    print("Please type a whole number")
            print("Thanks, you are", age)
        ''', "Age: old\nPlease type a whole number\nAge: 14\nThanks, you are 14", [
            "Keep asking.",
            "Try...",
            "...converting.",
            "Only reached when it worked.",
            "Otherwise...",
            "...explain and loop again.",
            "After the loop, age is valid.",
        ], stdin="old\n14\n"),
        example("Skipping bad items", '''
            raw = ["4", "x", "10", "2.5", "7"]
            total = 0
            for item in raw:
                try:
                    total += int(item)
                except ValueError:
                    print("Skipped", item)
            print("Total:", total)
        ''', "Skipped x\nSkipped 2.5\nTotal: 21", [
            "Mixed data.",
            "Running total.",
            "Each item.",
            "Try...",
            "...adding it as a whole number.",
            "Bad ones...",
            "...are reported and skipped.",
            "4 + 10 + 7.",
        ]),
    ],
    applications=[
        dict(title="Forms and input", body="Ask again when someone types letters for an age."),
        dict(title="Data cleaning", body="Skip rows that don't convert."),
        dict(title="Calculators", body="Handle division by zero gracefully."),
        dict(title="Lookups", body="Catch KeyError to show \"not found\"."),
    ],
    comparison=dict(
        title="Check first or try first?",
        intro="Two ways to avoid a crash.",
        columns=["", "Look before you leap", "try-except"],
        rows=[
            ["Code", "`if text.isdigit(): n = int(text)`", "`try: n = int(text) except ValueError: ...`"],
            ["Handles \"-3\" and \"2.5\"", "needs extra checks", "yes, float() decides"],
            ["Best when", "the check is simple", "the operation knows best"],
            ["Python style", "fine", "very common (\"easier to ask forgiveness\")"],
        ],
    ),
    mistakes=[
        mistake("A bare except", '''
            try:
                total = prise * 2
            except:
                print("Bad price")      # hides the typo!
        ''', '''
            try:
                total = float(price) * 2
            except ValueError:
                print("Bad price")
        ''', "Catch the specific exception you expect."),
        mistake("A huge try block", '''
            try:
                # 30 lines of code
                ...
            except ValueError:
                ...
        ''', '''
            try:
                n = int(text)
            except ValueError:
                n = 0
        ''', "Protect only the line that can fail."),
        mistake("Using a variable the try didn't set", '''
            try:
                n = int(text)
            except ValueError:
                print("Bad")
            print(n * 2)        # NameError if it failed
        ''', '''
            try:
                n = int(text)
            except ValueError:
                n = 0
            print(n * 2)
        ''', "Make sure the variable has a value either way."),
        mistake("Catching the wrong type", '''
            try:
                print(10 / 0)
            except ValueError:
                print("Oops")       # doesn't match: still crashes
        ''', '''
            try:
                print(10 / 0)
            except ZeroDivisionError:
                print("Oops")
        ''', "The except type must match the exception raised."),
    ],
    best=[
        "Catch specific exceptions, never a bare except.",
        "Keep the try block to the lines that can fail.",
        "Give every variable a value on both paths.",
        "Show the user a helpful message.",
        "Use a loop to retry input.",
    ],
    summary=[
        "try runs risky code; except handles a matching exception.",
        "After an exception, the rest of the try block is skipped.",
        "Unmatched exceptions still crash the program.",
        "`except Type as e` gives you the exception object.",
        "Small try blocks and specific types keep bugs visible.",
    ],
    quiz=[
        output('''
            try:
                print("A")
                x = int("no")
                print("B")
            except ValueError:
                print("C")
            print("D")
        ''', ["A\nC\nD", "A\nB\nC\nD", "A\nD"], 0, "The error skips B; the handler prints C; then D.",
            whys={1: "B comes after the failing line.", 2: "The handler runs and prints C."}, topic="The try statement"),
        output('''
            try:
                x = 10 / 2
            except ZeroDivisionError:
                x = 0
            print(x)
        ''', ["5.0", "0", "5"], 0, "No exception, so except is skipped.",
            whys={1: "The handler doesn't run.", 2: "/ gives a float."}, topic="The try statement"),
        output('''
            try:
                int("4.5")
            except ValueError as e:
                print(type(e).__name__)
        ''', ["ValueError", "4.5", "TypeError"], 0, "int() can't read a decimal string.",
            whys={1: "The name of the type is printed.", 2: "The type is right; the value is bad."}, topic="The exception object"),
        output('''
            total = 0
            for t in ["1", "a", "2"]:
                try:
                    total += int(t)
                except ValueError:
                    total += 10
            print(total)
        ''', ["13", "3", "12"], 0, "1 + 10 + 2.",
            whys={1: "\"a\" adds 10 in the handler.", 2: "1 + 10 + 2 is 13."}, topic="Retrying with a loop"),
        choice("Why avoid a bare `except:`?", ["It hides bugs like typos", "It's a syntax error", "It's slower", "It only catches ValueError"], 0,
               "It catches everything, including mistakes you need to see.",
               whys={1: "It's valid, just risky.", 2: "Speed isn't the issue.", 3: "It catches everything."}, topic="Catching a specific exception"),
        error('''
            try:
                result = 10 / 0
            except ValueError:
                result = 0
            print(result)
        ''', 1, "ZeroDivisionError doesn't match except ValueError, so it isn't caught.", raises="ZeroDivisionError", topic="Catching a specific exception"),
        blanks("Complete the code so it prints `Not a number`.", '''
            ___:
                n = int("seven")
            except ___:
                print("Not a number")
        ''', ["try", "ValueError", "except", "TypeError"], ["try", "ValueError"], "try the conversion; catch ValueError.", expect="Not a number", topic="The try statement"),
        match([["try:", "Runs the risky code"], ["except ValueError:", "Handles one kind of error"], ["as e", "Names the exception object"], ["str(e)", "The error message"]],
              prompt="Match each piece to its job.", topic="The exception object"),
        arrange("Arrange the lines so the program prints `Can't divide`.", ["try:", "    print(5 / 0)", "except ZeroDivisionError:", '    print("Can\'t divide")'],
                "try, the risky line, the matching except, its message.", expect="Can't divide", topic="Where to put try"),
        write('Use try-except to convert `"3.5x"` with `float()`, printing `0.0` if it fails.', "0.0", '''
            try:
                value = float("3.5x")
            except ValueError:
                value = 0.0
            print(value)
        ''', "Catch ValueError and give value a default.", topic="Where to put try"),
    ],
    tasks=[
        task("easy", "Catch bad input", "Read a number and print double it. If it isn't a whole number, print `Not a whole number` instead of crashing:\n\n```\nNumber: abc\nNot a whole number\n```",
             requirements=["Use try-except ValueError."], constraints=ERR + INP, starter="", stdin="abc\n",
             solution='try:\n    n = int(input("Number: "))\n    print(n * 2)\nexcept ValueError:\n    print("Not a whole number")', out="Number: abc\nNot a whole number",
             tests=[T("good", "run_program('21\\n')", "Number: 21\n42", hidden=True), T("try", HAS_TRY, True, hidden=True), T("specific", NO_BARE, True, hidden=True)], hints=["Put int(input(...)) in the try.", "except ValueError:"]),
        task("easy", "Catch division by zero", "Divide 100 by the number typed. If it's 0, print `Cannot divide by zero`:\n\n```\nDivide by: 0\nCannot divide by zero\n```",
             requirements=["Use try-except ZeroDivisionError."], constraints=ERR + INP, starter="", stdin="0\n",
             solution='d = int(input("Divide by: "))\ntry:\n    print(100 / d)\nexcept ZeroDivisionError:\n    print("Cannot divide by zero")', out="Divide by: 0\nCannot divide by zero",
             tests=[T("good", "run_program('8\\n')", "Divide by: 8\n12.5", hidden=True), T("try", HAS_TRY, True, hidden=True)], hints=["The division is the risky line.", "except ZeroDivisionError:"]),
        task("easy", "Print the message", "Try `int(\"forty\")`. Catch the error as `e` and print `Error: ` followed by the message:\n\n```\nError: invalid literal for int() with base 10: 'forty'\n```",
             requirements=["Use as e."], constraints=ERR, starter="",
             solution='try:\n    int("forty")\nexcept ValueError as e:\n    print("Error:", e)', out="Error: invalid literal for int() with base 10: 'forty'", hints=["except ValueError as e:", "print(\"Error:\", e)"]),
        task("easy", "Missing key", "Look up a name in AGES with `AGES[name]`. Catch the `KeyError` and print `Unknown name`:\n\n```\nName: Ben\nUnknown name\n```",
             requirements=["Use try-except KeyError, not get()."], constraints=ERR + INP, starter='AGES = {"Ana": 14, "Cy": 13}\n', stdin="Ben\n",
             solution='AGES = {"Ana": 14, "Cy": 13}\nname = input("Name: ")\ntry:\n    print(AGES[name])\nexcept KeyError:\n    print("Unknown name")', out="Name: Ben\nUnknown name",
             tests=[T("found", "run_program('Cy\\n')", "Name: Cy\n13", hidden=True), T("no get", "_calls('get')", 0, hidden=True)], hints=["AGES[name] raises KeyError for a missing key.", "except KeyError:"]),
        task("easy", "Safe conversion function", "Write `to_number(text)` that returns `float(text)`, or `None` if it can't be converted:\n\n```\n3.5\n-2.0\nNone\n```",
             requirements=["Use try-except."], constraints=ERR, starter="",
             solution='def to_number(text):\n    try:\n        return float(text)\n    except ValueError:\n        return None\n\nprint(to_number("3.5"))\nprint(to_number("-2"))\nprint(to_number("two"))', out="3.5\n-2.0\nNone",
             tests=[T("values", "[to_number(' 7 '), to_number(''), to_number('1e3')]", [7.0, None, 1000.0], hidden=True), T("try", HAS_TRY, True, hidden=True)], hints=["return float(text) inside try.", "return None in the except."]),
        task("intermediate", "Ask until valid", "Keep asking for an age until a whole number is typed, then print it:\n\n```\nAge: old\nPlease type a whole number\nAge: 1.5\nPlease type a whole number\nAge: 14\nAge saved: 14\n```",
             requirements=["Use a loop with try-except."], constraints=ERR + INP, starter="", stdin="old\n1.5\n14\n",
             solution='while True:\n    try:\n        age = int(input("Age: "))\n        break\n    except ValueError:\n        print("Please type a whole number")\nprint("Age saved:", age)',
             out="Age: old\nPlease type a whole number\nAge: 1.5\nPlease type a whole number\nAge: 14\nAge saved: 14", sample_lines=2,
             tests=[T("first time", "run_program('9\\n')", "Age: 9\nAge saved: 9", hidden=True), T("try", HAS_TRY, True, hidden=True)], hints=["while True: with try inside.", "break after a successful int()."]),
        task("intermediate", "Total the good values", "Add up the values that convert with `float()`, printing `Skipped: X` for the others:\n\n```\nSkipped: n/a\nSkipped:\nTotal: 17.5\n```\n\n(The second skipped value is an empty string.)",
             requirements=["Use try-except inside the loop."], constraints=ERR, starter='VALUES = ["4.5", "n/a", "10", "", "3"]\n',
             solution='VALUES = ["4.5", "n/a", "10", "", "3"]\ntotal = 0\nfor v in VALUES:\n    try:\n        total += float(v)\n    except ValueError:\n        print("Skipped:", v)\nprint("Total:", total)', out="Skipped: n/a\nSkipped:\nTotal: 17.5",
             tests=[T("try", HAS_TRY, True, hidden=True)], hints=["try: total += float(v)", "except ValueError: print the value."]),
        task("intermediate", "Safe division function", "Write `divide(a, b)` returning `a / b` rounded to 2 places, or the text `undefined` when b is 0:\n\n```\n3.33\nundefined\n```",
             requirements=["Use try-except ZeroDivisionError."], constraints=ERR, starter="",
             solution='def divide(a, b):\n    try:\n        return round(a / b, 2)\n    except ZeroDivisionError:\n        return "undefined"\n\nprint(divide(10, 3))\nprint(divide(1, 0))', out="3.33\nundefined",
             tests=[T("values", "[divide(1, 4), divide(0, 0)]", [0.25, "undefined"], hidden=True), T("try", HAS_TRY, True, hidden=True)], hints=["try: return round(a / b, 2)", "except ZeroDivisionError:"]),
        task("intermediate", "Safe list item", "Write `nth(items, n)` returning the item at position n (counting from 1), or `Not found` when n is too big or small. Catch `IndexError`; position 0 or less is also `Not found`:\n\n```\napple\ncherry\nNot found\nNot found\n```",
             requirements=["Catch IndexError."], constraints=ERR, starter='FRUIT = ["apple", "banana", "cherry"]\n',
             solution='FRUIT = ["apple", "banana", "cherry"]\n\ndef nth(items, n):\n    if n < 1:\n        return "Not found"\n    try:\n        return items[n - 1]\n    except IndexError:\n        return "Not found"\n\nprint(nth(FRUIT, 1))\nprint(nth(FRUIT, 3))\nprint(nth(FRUIT, 4))\nprint(nth(FRUIT, 0))',
             out="apple\ncherry\nNot found\nNot found", tests=[T("empty", "nth([], 1)", "Not found", hidden=True), T("try", HAS_TRY, True, hidden=True)], hints=["Position n is index n - 1.", "Negative indexes are valid in Python, so check n < 1 yourself."]),
        task("intermediate", "Which error?", "Write `error_name(func)` that calls func with no arguments and returns the name of the exception it raises, or `no error`. Catch `Exception as e` and use `type(e).__name__`. Test it:\n\n```\nZeroDivisionError\nValueError\nno error\n```",
             requirements=["Catch Exception as e."], constraints=ERR, starter='def a():\n    return 1 / 0\n\ndef b():\n    return int("x")\n\ndef c():\n    return 42\n',
             solution='def a():\n    return 1 / 0\n\ndef b():\n    return int("x")\n\ndef c():\n    return 42\n\ndef error_name(func):\n    try:\n        func()\n    except Exception as e:\n        return type(e).__name__\n    return "no error"\n\nprint(error_name(a))\nprint(error_name(b))\nprint(error_name(c))',
             out="ZeroDivisionError\nValueError\nno error", tests=[T("key", "error_name(lambda: {}['k'])", "KeyError", hidden=True)], hints=["Call func() inside try.", "type(e).__name__"]),
        task("advanced", "Robust calculator", "Read `a op b` until `done`. Use try-except to report `Bad numbers` (ValueError from float), `Cannot divide by zero` and `Unknown operator`. Lines without three parts print `Type: number op number`:\n\n```\nSum: 7 * 6\n42.0\nSum: 1 / 0\nCannot divide by zero\nSum: x + 1\nBad numbers\nSum: 2 ^ 3\nUnknown operator\nSum: 5\nType: number op number\nSum: done\n```",
             requirements=["Use try-except for the conversions and division."], constraints=ERR + INP, starter="", stdin="7 * 6\n1 / 0\nx + 1\n2 ^ 3\n5\ndone\n",
             solution='def calculate(a, op, b):\n    if op == "+":\n        return a + b\n    if op == "-":\n        return a - b\n    if op == "*":\n        return a * b\n    if op == "/":\n        return a / b\n    return None\n\nwhile True:\n    line = input("Sum: ")\n    if line == "done":\n        break\n    parts = line.split()\n    if len(parts) != 3:\n        print("Type: number op number")\n        continue\n    try:\n        a = float(parts[0])\n        b = float(parts[2])\n    except ValueError:\n        print("Bad numbers")\n        continue\n    try:\n        result = calculate(a, parts[1], b)\n    except ZeroDivisionError:\n        print("Cannot divide by zero")\n        continue\n    if result is None:\n        print("Unknown operator")\n    else:\n        print(result)',
             out="Sum: 7 * 6\n42.0\nSum: 1 / 0\nCannot divide by zero\nSum: x + 1\nBad numbers\nSum: 2 ^ 3\nUnknown operator\nSum: 5\nType: number op number\nSum: done", sample_lines=2,
             tests=[T("decimals", "run_program('-1.5 - 2.5\\ndone\\n').split(chr(10))[1]", "-4.0", hidden=True), T("try", HAS_TRY, True, hidden=True)], hints=["Two small try blocks: one for float(), one for the division.", "continue after each message."]),
        task("advanced", "Parse a score sheet", "Write `parse_scores(lines)` that takes `name,score` strings and returns a dictionary of valid scores plus a list of error messages. Use try-except for both the unpacking (`ValueError: not enough values`) and the int conversion:\n\n```\n{'Ana': 82, 'Cy': 67}\n['Ben: score is not a number', 'missing comma: Dee 90']\n```",
             requirements=["Use try-except, no isdigit()."], constraints=ERR, starter='LINES = ["Ana,82", "Ben,eighty", "Cy,67", "Dee 90"]\n',
             solution='LINES = ["Ana,82", "Ben,eighty", "Cy,67", "Dee 90"]\n\ndef parse_scores(lines):\n    scores = {}\n    errors = []\n    for line in lines:\n        try:\n            name, score = line.split(",")\n        except ValueError:\n            errors.append(f"missing comma: {line}")\n            continue\n        try:\n            scores[name] = int(score)\n        except ValueError:\n            errors.append(f"{name}: score is not a number")\n    return scores, errors\n\nscores, errors = parse_scores(LINES)\nprint(scores)\nprint(errors)',
             out="{'Ana': 82, 'Cy': 67}\n['Ben: score is not a number', 'missing comma: Dee 90']",
             tests=[T("two commas", "parse_scores(['a,1,2'])", ({}, ["missing comma: a,1,2"]), hidden=True), T("no isdigit", "_calls('isdigit')", 0, hidden=True)], hints=["name, score = line.split(\",\") raises ValueError for the wrong number of parts.", "A second try for int(score)."]),
        task("advanced", "Ask for a number in range", "Write `ask_number(prompt, low, high)` that repeats until the answer converts with `int()` and is in range, printing `Not a number` or `Must be LOW to HIGH`. Read a month and a day:\n\n```\nMonth: thirteen\nNot a number\nMonth: 13\nMust be 1 to 12\nMonth: 2\nDay: 14\nDate: 14/2\n```",
             requirements=["Use try-except inside the function."], constraints=ERR + INP, starter="", stdin="thirteen\n13\n2\n14\n",
             solution='def ask_number(prompt, low, high):\n    while True:\n        try:\n            n = int(input(prompt))\n        except ValueError:\n            print("Not a number")\n            continue\n        if low <= n <= high:\n            return n\n        print(f"Must be {low} to {high}")\n\nmonth = ask_number("Month: ", 1, 12)\nday = ask_number("Day: ", 1, 31)\nprint(f"Date: {day}/{month}")',
             out="Month: thirteen\nNot a number\nMonth: 13\nMust be 1 to 12\nMonth: 2\nDay: 14\nDate: 14/2", sample_lines=2,
             tests=[T("negative", "run_program('-1\\n12\\n0\\n31\\n').split(chr(10))[-1]", "Date: 31/12", hidden=True), T("try", HAS_TRY, True, hidden=True)], hints=["try only the int(input(...)).", "Check the range after converting."]),
        task("debugging", "Fix: wrong exception type", "Typing a word still crashes. Fix the except line:\n\n```\nPrice: free\nPrices are numbers\n```",
             requirements=["Keep try-except."], constraints=ERR + INP, starter='try:\n    price = float(input("Price: "))\n    print(price * 1.2)\nexcept ZeroDivisionError:\n    print("Prices are numbers")\n', stdin="free\n",
             solution='try:\n    price = float(input("Price: "))\n    print(price * 1.2)\nexcept ValueError:\n    print("Prices are numbers")', out="Price: free\nPrices are numbers",
             tests=[T("good", "run_program('10\\n')", "Price: 10\n12.0", hidden=True)], hints=["What does float(\"free\") raise?", "except ValueError:"]),
        task("debugging", "Fix: variable not set", "After bad input, the last line raises NameError. Give `n` a default of 0 in the except block:\n\n```\nCount: lots\nNot a number, using 0\nYou typed 0\n```",
             requirements=["Keep the try-except."], constraints=ERR + INP, starter='try:\n    n = int(input("Count: "))\nexcept ValueError:\n    print("Not a number, using 0")\nprint("You typed", n)\n', stdin="lots\n",
             solution='try:\n    n = int(input("Count: "))\nexcept ValueError:\n    print("Not a number, using 0")\n    n = 0\nprint("You typed", n)', out="Count: lots\nNot a number, using 0\nYou typed 0",
             tests=[T("good", "run_program('5\\n')", "Count: 5\nYou typed 5", hidden=True)], hints=["n is never set when int() fails.", "Set n = 0 in the except block."]),
        task("real-world", "Unit converter", "Read lines like `5 km` until `done` and convert using FACTORS (to metres). Print `5.0 km = 5000.0 m`. Use try-except for a bad number (`Bad number: X`), an unknown unit (`Unknown unit: U`, via KeyError) and the wrong number of parts (`Type: number unit`):\n\n```\nConvert: 5 km\n5.0 km = 5000.0 m\nConvert: 12 ft\n12.0 ft = 3.6576 m\nConvert: two km\nBad number: two\nConvert: 3 furlong\nUnknown unit: furlong\nConvert: 7\nType: number unit\nConvert: done\n```",
             requirements=["Use try-except for all three problems."], constraints=ERR + INP, starter='FACTORS = {"m": 1, "km": 1000, "cm": 0.01, "ft": 0.3048, "mi": 1609.344}\n', stdin="5 km\n12 ft\ntwo km\n3 furlong\n7\ndone\n",
             solution='FACTORS = {"m": 1, "km": 1000, "cm": 0.01, "ft": 0.3048, "mi": 1609.344}\n\nwhile True:\n    line = input("Convert: ")\n    if line == "done":\n        break\n    try:\n        amount, unit = line.split()\n    except ValueError:\n        print("Type: number unit")\n        continue\n    try:\n        value = float(amount)\n    except ValueError:\n        print("Bad number:", amount)\n        continue\n    try:\n        metres = value * FACTORS[unit]\n    except KeyError:\n        print("Unknown unit:", unit)\n        continue\n    print(f"{value} {unit} = {round(metres, 4)} m")',
             out="Convert: 5 km\n5.0 km = 5000.0 m\nConvert: 12 ft\n12.0 ft = 3.6576 m\nConvert: two km\nBad number: two\nConvert: 3 furlong\nUnknown unit: furlong\nConvert: 7\nType: number unit\nConvert: done", sample_lines=2,
             tests=[T("cm", "run_program('250 cm\\ndone\\n').split(chr(10))[1]", "250.0 cm = 2.5 m", hidden=True), T("try", HAS_TRY, True, hidden=True)], hints=["amount, unit = line.split() raises ValueError if there aren't two parts.", "FACTORS[unit] raises KeyError for an unknown unit."]),
    ],
    challenge=challenge("Intermediate", "Average of valid marks",
        "Read marks until `done`. Each must convert with `int()` and be 0 to 100; otherwise print `Ignored: X`. Then print the count and the average (1 decimal), or `No valid marks`:\n\n```\nMark: 70\nMark: abc\nIgnored: abc\nMark: 120\nIgnored: 120\nMark: 85\nMark: done\nValid marks: 2\nAverage: 77.5\n```",
        requirements=["Use try-except for the conversion."], constraints=ERR + INP, starter="", stdin="70\nabc\n120\n85\ndone\n",
        solution='marks = []\nwhile True:\n    text = input("Mark: ")\n    if text == "done":\n        break\n    try:\n        mark = int(text)\n    except ValueError:\n        print("Ignored:", text)\n        continue\n    if 0 <= mark <= 100:\n        marks.append(mark)\n    else:\n        print("Ignored:", text)\nif marks:\n    print("Valid marks:", len(marks))\n    print(f"Average: {sum(marks) / len(marks):.1f}")\nelse:\n    print("No valid marks")',
        out="Mark: 70\nMark: abc\nIgnored: abc\nMark: 120\nIgnored: 120\nMark: 85\nMark: done\nValid marks: 2\nAverage: 77.5", sample_lines=2,
        tests=[T("none", "run_program('x\\ndone\\n')", "Mark: x\nIgnored: x\nMark: done\nNo valid marks", hidden=True), T("try", HAS_TRY, True, hidden=True)],
        hints=["try int(text); continue on ValueError.", "Check the range after converting."]),
)

"""Module 07, lessons 7-8: Nested loops and Loop else."""
from lib import *

NST = ["Use what you know so far, including loops inside loops.",
       "Spelling, spaces and capital letters in the output must match exactly."]
ELS = ["Use what you know so far plus `else` on loops.",
       "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]
NESTED_LOOP = "any(type(n).__name__ in ('For', 'While') and any(type(m).__name__ in ('For', 'While') for b in n.body for m in __import__('ast').walk(b)) for n in __import__('ast').walk(_tree()))"
LOOP_ELSE = "any(type(n).__name__ in ('For', 'While') and n.orelse for n in __import__('ast').walk(_tree()))"
HAS_BREAK = "_has('Break')"

L7 = lesson(
    title="Nested loops",
    minutes=45,
    objectives=[
        "Put a loop inside another loop.",
        "Trace how many times the inner body runs.",
        "Print grids, tables and patterns.",
        "Compare every item with every other item.",
        "Know that `break` only leaves the inner loop.",
    ],
    intro=P("""
        A times table has rows **and** columns. A seating plan has rows **and** seats. Comparing every pair of players needs each player **and** each opponent.

        These are two-dimensional jobs, and they need a loop inside a loop: a **nested loop**.
    """),
    definition=P("""
        A **nested loop** is a loop in the body of another loop. For every iteration of the **outer** loop, the **inner** loop runs completely:

        ```
        for row in range(3):
            for col in range(4):
                body          # runs 3 × 4 = 12 times
        ```
    """),
    why=P("""
        - **Grids and tables**: rows × columns.
        - **Patterns**: triangles and boxes of characters.
        - **Pairs**: compare or combine every item with every other.
        - **Repeated sessions**: several rounds, each with several turns.
    """),
    how=P("""
        Python starts the outer loop's first iteration and reaches the inner loop, which runs through all of its iterations. Then the outer loop moves to its second iteration and the inner loop starts again **from the beginning**.

        The inner body runs (outer count) × (inner count) times, so nested loops get slow quickly: 1000 × 1000 is a million iterations.

        `print(..., end="")` keeps output on one line inside the inner loop; a plain `print()` after it ends the row.
    """),
    syntax=dict(
        code=D('''
            for row in range(1, 4):
                for col in range(1, 4):
                    print(row * col, end=" ")
                print()
        '''),
        notes=[
            "The outer loop picks the row.",
            "The inner loop runs fully for each row.",
            "`end=\" \"` keeps a row on one line.",
            "`print()` after the inner loop starts a new line.",
        ],
    ),
    explanation=[
        dict(heading="Tracing nested loops", body=P("""
            ```
            for a in "xy":
                for b in "12":
                    print(a + b)
            ```

            | a | b | prints |
            |---|---|---|
            | x | 1 | x1 |
            | x | 2 | x2 |
            | y | 1 | y1 |
            | y | 2 | y2 |

            The inner variable changes fastest, like the seconds on a clock.
        """)),
        dict(heading="Rows and columns", body=P("""
            Use the outer loop for rows and the inner loop for the items in a row. Print the items with `end=""` or `end=" "`, then `print()` once the row is complete:

            ```
            for row in range(2):
                for col in range(5):
                    print("#", end="")
                print()
            ```
        """)),
        dict(heading="Inner ranges that depend on the outer", body=P("""
            The inner loop can use the outer variable. This makes triangles:

            ```
            for row in range(1, 4):
                for col in range(row):
                    print("*", end="")
                print()
            ```

            Row 1 has one star, row 2 two, row 3 three. Starting the inner loop at `i + 1` visits every **pair** once: `for i in range(n): for j in range(i + 1, n):`.
        """)),
        dict(heading="break in nested loops", body=P("""
            `break` leaves only the loop it is directly in. In the inner loop, it ends that row; the outer loop continues with the next row. To stop everything, set a variable and check it in the outer loop too:

            ```
            found = False
            for row in grid_rows:
                for item in row:
                    if item == target:
                        found = True
                        break
                if found:
                    break
            ```
        """)),
        dict(heading="Keeping nesting readable", body=P("""
            - Give both loop variables meaningful names (`row`/`col`, `player`/`opponent`), not `i`/`j` everywhere.
            - Reset per-row values (like a row total) **inside** the outer loop, before the inner loop.
            - More than two or three levels is a sign to rethink the design (functions in Module 9 help).
        """)),
    ],
    examples=[
        example("Every combination", '''
            for size in ["S", "L"]:
                for colour in ["red", "blue"]:
                    print(size, colour)
        ''', "S red\nS blue\nL red\nL blue", [
            "Outer: each size.",
            "Inner: every colour for that size.",
            "2 × 2 = 4 lines.",
        ]),
        example("Multiplication grid", '''
            for row in range(1, 4):
                for col in range(1, 4):
                    print(row * col, end=" ")
                print()
        ''', "1 2 3 \n2 4 6 \n3 6 9 ", [
            "Rows 1 to 3.",
            "Columns 1 to 3.",
            "One row on one line.",
            "End the row.",
        ]),
        example("Triangle", '''
            for row in range(1, 5):
                for _ in range(row):
                    print("*", end="")
                print()
        ''', "*\n**\n***\n****", [
            "Four rows.",
            "The inner loop runs row times.",
            "Stars on one line.",
            "New line after each row.",
        ]),
        example("Row totals", '''
            for name in ["Ana", "Ben"]:
                total = 0
                for score in input(f"{name}'s scores: ").split():
                    total += int(score)
                print(name, "total:", total)
        ''', "Ana's scores: 3 4\nAna total: 7\nBen's scores: 5 5 1\nBen total: 11", [
            "Each player.",
            "Reset for each player.",
            "Each of their scores.",
            "Add it.",
            "After the inner loop.",
        ], stdin="3 4\n5 5 1\n"),
        example("Each pair once", '''
            players = ["Ana", "Ben", "Cy"]
            for i in range(len(players)):
                for j in range(i + 1, len(players)):
                    print(players[i], "v", players[j])
        ''', "Ana v Ben\nAna v Cy\nBen v Cy", [
            "Three players.",
            "Each player...",
            "...against everyone after them.",
            "3 matches, no repeats.",
        ]),
    ],
    applications=[
        dict(title="Tables", body="Times tables, timetables, price grids."),
        dict(title="Games", body="Boards of rows and columns."),
        dict(title="Fixtures", body="Every team plays every other team."),
        dict(title="Reports", body="For each class, for each student."),
    ],
    comparison=dict(
        title="How often does the body run?",
        intro="Outer loop of n iterations, inner of m.",
        columns=["Inner loop", "Body runs", "Example"],
        rows=[
            ["`range(m)`", "n × m", "a 3 × 4 grid: 12"],
            ["`range(row)` for row 1..n", "1 + 2 + ... + n", "a triangle of 4 rows: 10"],
            ["`range(i + 1, n)`", "pairs: n × (n - 1) / 2", "4 players: 6 matches"],
        ],
    ),
    mistakes=[
        mistake("Resetting in the wrong place", '''
            total = 0
            for name in names:
                for score in scores:
                    total += score
                print(name, total)   # keeps growing
        ''', '''
            for name in names:
                total = 0
                for score in scores:
                    total += score
                print(name, total)
        ''', "A per-row value must be reset inside the outer loop."),
        mistake("print() inside the inner loop", '''
            for row in range(2):
                for col in range(3):
                    print("#", end="")
                    print()
        ''', '''
            for row in range(2):
                for col in range(3):
                    print("#", end="")
                print()
        ''', "The newline belongs after the inner loop, at the outer level."),
        mistake("Using the same variable name", '''
            for i in range(3):
                for i in range(2):
                    print(i)
        ''', '''
            for row in range(3):
                for col in range(2):
                    print(row, col)
        ''', "The inner loop overwrites the outer variable."),
        mistake("Expecting break to stop both loops", '''
            for row in rows:
                for x in row:
                    if x == target:
                        break     # only ends this row
        ''', '''
            found = False
            for row in rows:
                for x in row:
                    if x == target:
                        found = True
                        break
                if found:
                    break
        ''', "break leaves only the innermost loop."),
    ],
    best=[
        "Name loop variables after what they are.",
        "Reset per-row values inside the outer loop.",
        "Use `end=` in the inner loop and `print()` after it.",
        "Use a flag to stop both loops.",
        "Keep nesting to two levels where possible.",
    ],
    summary=[
        "A nested loop is a loop inside another loop.",
        "The inner loop runs completely for each outer iteration.",
        "The body runs outer × inner times.",
        "Inner ranges can depend on the outer variable.",
        "`break` leaves only the innermost loop.",
    ],
    quiz=[
        output('''
            for a in "ab":
                for b in "12":
                    print(a + b)
        ''', ["a1\na2\nb1\nb2", "a1\nb1\na2\nb2", "ab\n12"], 0, "The inner loop runs fully for each outer letter.",
            whys={1: "The inner variable changes fastest.", 2: "Each combination is printed."}, topic="Tracing nested loops"),
        output('''
            count = 0
            for i in range(3):
                for j in range(4):
                    count += 1
            print(count)
        ''', ["12", "7", "4"], 0, "3 × 4.",
            whys={1: "Counts multiply, they don't add.", 2: "The outer loop runs 3 times."}, topic="Tracing nested loops"),
        output('''
            for row in range(1, 4):
                print("#" * row)
        ''', ["#\n##\n###", "###\n##\n#", "#\n#\n#"], 0, "Not nested at all: string repetition does the inner work.",
            whys={1: "row goes up from 1.", 2: "Each row has row characters."}, topic="Inner ranges that depend on the outer"),
        output('''
            for i in range(3):
                for j in range(3):
                    if j == 1:
                        break
                    print(i, j)
        ''', ["0 0\n1 0\n2 0", "0 0", "0 0\n0 1\n0 2"], 0, "break ends each inner loop at j = 1; the outer loop continues.",
            whys={1: "break only leaves the inner loop.", 2: "The loop breaks at j = 1."}, topic="break in nested loops"),
        choice("How many times does the inner body run in `for i in range(5): for j in range(i + 1, 5):`?", ["10", "25", "20", "5"], 0,
               "4 + 3 + 2 + 1 + 0: every pair once.",
               whys={1: "That would be range(5) inside range(5).", 2: "That counts each pair twice.", 3: "That's the outer loop only."}, topic="Inner ranges that depend on the outer"),
        error('''
            for row in range(2):
            for col in range(2):
                print(row, col)
        ''', 1, "The inner loop must be indented inside the outer loop.", raises="IndentationError", topic="Rows and columns"),
        blanks("Complete the code so it prints a 2 × 3 box of `#`.", '''
            for row in range(2):
                for col in range(3):
                    print("#", end=___)
                ___
        ''', ['""', "print()", '"\\n"', "break"], ['""', "print()"], "No newline inside the row; one after it.", expect="###\n###", topic="Rows and columns"),
        match([["Outer loop", "Runs once per row"], ["Inner loop", "Runs fully for each row"], ["print(x, end=\"\")", "Stays on the same line"], ["range(i + 1, n)", "Visits each pair once"]],
              prompt="Match each piece to its role.", topic="Keeping nesting readable"),
        arrange("Arrange the lines so the program prints `1 1`, `1 2`, `2 1`, `2 2`.", ["for a in range(1, 3):", "    for b in range(1, 3):", "        print(a, b)"],
                "Outer loop, inner loop, body.", expect="1 1\n1 2\n2 1\n2 2", topic="Tracing nested loops"),
        write("Use nested loops to print a 3-row triangle of numbers: `1`, then `12`, then `123`.", "1\n12\n123", '''
            for row in range(1, 4):
                for n in range(1, row + 1):
                    print(n, end="")
                print()
        ''', 'for row in range(1, 4):\n    for n in range(1, row + 1):\n        print(n, end="")\n    print()', topic="Inner ranges that depend on the outer"),
    ],
    tasks=[
        task("easy", "All combinations", "Print every combination of drink and size:\n\n```\ntea small\ntea large\ncoffee small\ncoffee large\n```",
             requirements=["Nested for loops."], constraints=NST, starter='DRINKS = ["tea", "coffee"]\nSIZES = ["small", "large"]\n',
             solution='DRINKS = ["tea", "coffee"]\nSIZES = ["small", "large"]\nfor drink in DRINKS:\n    for size in SIZES:\n        print(drink, size)', out="tea small\ntea large\ncoffee small\ncoffee large", tests=[T("nested", NESTED_LOOP, True, hidden=True)], hints=["Outer: drinks.", "Inner: sizes."]),
        task("easy", "Box of stars", "Print a box 3 rows high and 5 stars wide using nested loops (no string repetition):\n\n```\n*****\n*****\n*****\n```",
             requirements=["Nested loops; no `*` on strings."], constraints=NST, starter="",
             solution='for row in range(3):\n    for col in range(5):\n        print("*", end="")\n    print()', out="*****\n*****\n*****", tests=[T("nested", NESTED_LOOP, True, hidden=True), T("no repetition", "'\"*\" *' not in _SOURCE", True, hidden=True)], hints=["end=\"\"", "print() after the inner loop."]),
        task("easy", "Coordinates", "Print every grid coordinate for x 0-2 and y 0-1, x changing slowest:\n\n```\n(0, 0)\n(0, 1)\n(1, 0)\n(1, 1)\n(2, 0)\n(2, 1)\n```",
             requirements=["Nested loops."], constraints=NST, starter="",
             solution='for x in range(3):\n    for y in range(2):\n        print(f"({x}, {y})")', out="(0, 0)\n(0, 1)\n(1, 0)\n(1, 1)\n(2, 0)\n(2, 1)", tests=[T("nested", NESTED_LOOP, True, hidden=True)], hints=["Outer: x.", "Inner: y."]),
        task("easy", "Star triangle", "Print a 4-row triangle with nested loops:\n\n```\n*\n**\n***\n****\n```",
             requirements=["The inner range depends on the row."], constraints=NST, starter="",
             solution='for row in range(1, 5):\n    for _ in range(row):\n        print("*", end="")\n    print()', out="*\n**\n***\n****", tests=[T("nested", NESTED_LOOP, True, hidden=True)], hints=["range(row)", "end=\"\""]),
        task("easy", "Count the pairs", "Count how many times the inner body runs for an outer `range(4)` and inner `range(6)`:\n\n```\nRuns: 24\n```",
             requirements=["Count with nested loops, don't multiply."], constraints=NST, starter="",
             solution='runs = 0\nfor i in range(4):\n    for j in range(6):\n        runs += 1\nprint("Runs:", runs)', out="Runs: 24", tests=[T("nested", NESTED_LOOP, True, hidden=True)], hints=["runs += 1 in the inner body.", "Print after both loops."]),
        task("intermediate", "Times table grid", "Ask for a size and print the multiplication grid, each number right-aligned in 4 characters:\n\n```\nSize: 4\n   1   2   3   4\n   2   4   6   8\n   3   6   9  12\n   4   8  12  16\n```",
             requirements=["Nested loops; use `:4` formatting."], constraints=NST + INP, starter="", stdin="4\n",
             solution='n = int(input("Size: "))\nfor row in range(1, n + 1):\n    for col in range(1, n + 1):\n        print(f"{row * col:4}", end="")\n    print()', out="Size: 4\n   1   2   3   4\n   2   4   6   8\n   3   6   9  12\n   4   8  12  16",
             tests=[T("two", "run_program('2\\n')", "Size: 2\n   1   2\n   2   4", hidden=True), T("nested", NESTED_LOOP, True, hidden=True)], hints=["f\"{row * col:4}\"", "end=\"\""]),
        task("intermediate", "Player totals", "For each of the three players, read their scores and print their total:\n\n```\nAna's scores: 3 4 5\nAna: 12\nBen's scores: 10\nBen: 10\nCy's scores: 1 1\nCy: 2\n```",
             requirements=["Reset the total for each player."], constraints=NST + INP, starter='PLAYERS = ["Ana", "Ben", "Cy"]\n', stdin="3 4 5\n10\n1 1\n",
             solution='PLAYERS = ["Ana", "Ben", "Cy"]\nfor player in PLAYERS:\n    total = 0\n    for score in input(f"{player}\'s scores: ").split():\n        total += int(score)\n    print(f"{player}: {total}")', out="Ana's scores: 3 4 5\nAna: 12\nBen's scores: 10\nBen: 10\nCy's scores: 1 1\nCy: 2", sample_lines=2,
             tests=[T("other", "run_program('1\\n2\\n3\\n')", "Ana's scores: 1\nAna: 1\nBen's scores: 2\nBen: 2\nCy's scores: 3\nCy: 3", hidden=True), T("nested", NESTED_LOOP, True, hidden=True)], hints=["total = 0 inside the outer loop.", "Print after the inner loop."]),
        task("intermediate", "Fixtures", "Print every match once for the teams given (each team against every team after it), then the number of matches:\n\n```\nTeams: Reds Blues Greens\nReds v Blues\nReds v Greens\nBlues v Greens\nMatches: 3\n```",
             requirements=["Use range(i + 1, ...)."], constraints=NST + INP, starter="", stdin="Reds Blues Greens\n",
             solution='teams = input("Teams: ").split()\nmatches = 0\nfor i in range(len(teams)):\n    for j in range(i + 1, len(teams)):\n        print(teams[i], "v", teams[j])\n        matches += 1\nprint("Matches:", matches)', out="Teams: Reds Blues Greens\nReds v Blues\nReds v Greens\nBlues v Greens\nMatches: 3",
             tests=[T("four", "run_program('A B C D\\n').split(chr(10))[-1]", "Matches: 6", hidden=True), T("one", "run_program('Solo\\n')", "Teams: Solo\nMatches: 0", hidden=True)], hints=["j starts at i + 1.", "Count each match."]),
        task("intermediate", "Number pyramid", "Ask for a height and print rows of increasing numbers:\n\n```\nHeight: 4\n1\n1 2\n1 2 3\n1 2 3 4\n```",
             requirements=["Nested loops; no trailing spaces."], constraints=NST + INP, starter="", stdin="4\n",
             solution='h = int(input("Height: "))\nfor row in range(1, h + 1):\n    line = ""\n    for n in range(1, row + 1):\n        line += str(n) + " "\n    print(line.strip())', out="Height: 4\n1\n1 2\n1 2 3\n1 2 3 4",
             tests=[T("one", "run_program('1\\n')", "Height: 1\n1", hidden=True), T("no trailing", "run_program('3\\n').split(chr(10))[-1]", "1 2 3", hidden=True)], hints=["Build each row in a string.", "strip() the end."]),
        task("intermediate", "Hollow square", "Ask for a size and print a hollow square: `#` on the edges, spaces inside:\n\n```\nSize: 4\n####\n#  #\n#  #\n####\n```",
             requirements=["Nested loops with an if."], constraints=NST + INP, starter="", stdin="4\n",
             solution='n = int(input("Size: "))\nfor row in range(n):\n    for col in range(n):\n        if row == 0 or row == n - 1 or col == 0 or col == n - 1:\n            print("#", end="")\n        else:\n            print(" ", end="")\n    print()', out="Size: 4\n####\n#  #\n#  #\n####",
             tests=[T("two", "run_program('2\\n')", "Size: 2\n##\n##", hidden=True), T("five middle", "run_program('5\\n').split(chr(10))[3]", "#   #", hidden=True)], hints=["Edge: first/last row or column.", "Spaces otherwise."]),
        task("advanced", "Pair that sums", "Ask for numbers and a target. Find the first pair (in order) that adds up to the target, stopping both loops with a flag:\n\n```\nNumbers: 3 8 5 2 7\nTarget: 10\n3 + 7 = 10\n```\n\nPrint `No pair` if there is none.",
             requirements=["Nested loops, break and a flag."], constraints=NST + INP, starter="", stdin="3 8 5 2 7\n10\n",
             solution='numbers = input("Numbers: ").split()\ntarget = int(input("Target: "))\nfound = False\nfor i in range(len(numbers)):\n    for j in range(i + 1, len(numbers)):\n        a = int(numbers[i])\n        b = int(numbers[j])\n        if a + b == target:\n            print(a, "+", b, "=", target)\n            found = True\n            break\n    if found:\n        break\nif not found:\n    print("No pair")',
             out="Numbers: 3 8 5 2 7\nTarget: 10\n3 + 7 = 10", sample_lines=2,
             tests=[T("none", "run_program('1 2 3\\n100\\n')", "Numbers: 1 2 3\nTarget: 100\nNo pair", hidden=True), T("first only", "run_program('5 5 5\\n10\\n')", "Numbers: 5 5 5\nTarget: 10\n5 + 5 = 10", hidden=True), T("break", HAS_BREAK, True, hidden=True)],
             hints=["j from i + 1.", "Check the flag in the outer loop."]),
        task("advanced", "Diamond", "Ask for a size and print a diamond of stars (size rows growing, then shrinking):\n\n```\nSize: 3\n  *\n ***\n*****\n ***\n  *\n```",
             requirements=["Use loops; string repetition is allowed."], constraints=NST + INP, starter="", stdin="3\n",
             solution='n = int(input("Size: "))\nfor row in range(1, n + 1):\n    print(" " * (n - row) + "*" * (2 * row - 1))\nfor row in range(n - 1, 0, -1):\n    print(" " * (n - row) + "*" * (2 * row - 1))', out="Size: 3\n  *\n ***\n*****\n ***\n  *",
             tests=[T("one", "run_program('1\\n')", "Size: 1\n*", hidden=True), T("two", "run_program('2\\n')", "Size: 2\n *\n***\n *", hidden=True)], hints=["Row r: n - r spaces, 2r - 1 stars.", "Count back down for the bottom."]),
        task("advanced", "Seat finder", "A cinema has rows A-C with 4 seats each. Taken seats are listed. Print the plan (`X` taken, `O` free), then the first free seat:\n\n```\n  1234\nA XXOX\nB OOOO\nC XOOO\nFirst free: A3\n```",
             requirements=["Nested loops over ROWS and range(1, 5)."], constraints=NST, starter='ROWS = "ABC"\nTAKEN = ["A1", "A2", "A4", "C1"]\n',
             solution='ROWS = "ABC"\nTAKEN = ["A1", "A2", "A4", "C1"]\nprint("  1234")\nfirst = ""\nfor row in ROWS:\n    line = row + " "\n    for seat in range(1, 5):\n        code = row + str(seat)\n        if code in TAKEN:\n            line += "X"\n        else:\n            line += "O"\n            if first == "":\n                first = code\n    print(line)\nprint("First free:", first)',
             out="  1234\nA XXOX\nB OOOO\nC XOOO\nFirst free: A3", tests=[T("nested", NESTED_LOOP, True, hidden=True)], hints=["code = row + str(seat)", "Remember the first free code."]),
        task("debugging", "Fix: the growing total", "Each student's total should be separate, but they keep adding up. Fix it:\n\n```\nAna: 15\nBen: 9\n```",
             requirements=["Keep the nested loops."], constraints=NST, starter='MARKS = [[7, 8], [4, 5]]\nNAMES = ["Ana", "Ben"]\ntotal = 0\nfor i in range(2):\n    for mark in MARKS[i]:\n        total += mark\n    print(f"{NAMES[i]}: {total}")\n',
             solution='MARKS = [[7, 8], [4, 5]]\nNAMES = ["Ana", "Ben"]\nfor i in range(2):\n    total = 0\n    for mark in MARKS[i]:\n        total += mark\n    print(f"{NAMES[i]}: {total}")', out="Ana: 15\nBen: 9", hints=["Where is total reset?", "Inside the outer loop."]),
        task("debugging", "Fix: one star per line", "This should print a 2 × 4 box but puts every star on its own line. Fix it:\n\n```\n****\n****\n```",
             requirements=["Keep the nested loops."], constraints=NST, starter='for row in range(2):\n    for col in range(4):\n        print("*", end="")\n        print()\n',
             solution='for row in range(2):\n    for col in range(4):\n        print("*", end="")\n    print()', out="****\n****", hints=["The newline is inside the inner loop.", "Dedent print()."]),
        task("real-world", "Weekly timetable", "Print a timetable: for each day, list the periods with the subject, then a blank line between days (not after the last):\n\n```\nMon\n  P1 Maths\n  P2 English\n\nTue\n  P1 Science\n  P2 Art\n```",
             requirements=["Nested loops with range(len())."], constraints=NST, starter='DAYS = ["Mon", "Tue"]\nSUBJECTS = [["Maths", "English"], ["Science", "Art"]]\n',
             solution='DAYS = ["Mon", "Tue"]\nSUBJECTS = [["Maths", "English"], ["Science", "Art"]]\nfor d in range(len(DAYS)):\n    if d > 0:\n        print()\n    print(DAYS[d])\n    for p in range(len(SUBJECTS[d])):\n        print(f"  P{p + 1} {SUBJECTS[d][p]}")', out="Mon\n  P1 Maths\n  P2 English\n\nTue\n  P1 Science\n  P2 Art",
             tests=[T("nested", NESTED_LOOP, True, hidden=True)], hints=["Print a blank line before every day except the first.", "Periods are p + 1."]),
    ],
    challenge=challenge("Intermediate", "Chessboard",
        "Ask for a size and print a checkerboard of `#` and `.`, starting with `#` in the top-left:\n\n```\nSize: 4\n#.#.\n.#.#\n#.#.\n.#.#\n```",
        requirements=["Nested loops; use (row + col) % 2."], constraints=NST + INP, starter="", stdin="4\n",
        solution='n = int(input("Size: "))\nfor row in range(n):\n    for col in range(n):\n        if (row + col) % 2 == 0:\n            print("#", end="")\n        else:\n            print(".", end="")\n    print()', out="Size: 4\n#.#.\n.#.#\n#.#.\n.#.#",
        tests=[T("three", "run_program('3\\n')", "Size: 3\n#.#\n.#.\n#.#", hidden=True), T("nested", NESTED_LOOP, True, hidden=True)],
        hints=["(row + col) % 2 == 0 is #.", "print() after each row."]),
)

L8 = lesson(
    title="Loop else",
    minutes=35,
    objectives=[
        "Add an `else` block to a `for` or `while` loop.",
        "Know that the loop's `else` runs only when the loop wasn't ended by `break`.",
        "Write searches that report \"not found\" without a flag variable.",
        "Use `while ... else` for limited attempts.",
        "Decide when a flag is clearer than a loop `else`.",
    ],
    intro=P("""
        In lesson 4 a search needed a variable like `found = False` to know, after the loop, whether anything was found.

        Python has a built-in alternative: loops can have an `else` block that runs only if the loop finished **without** a `break`. It's unusual (most languages don't have it), but perfect for searches.
    """),
    definition=P("""
        A **loop else** is an `else:` block written after a `for` or `while` loop, at the same indentation:

        ```
        for item in items:
            if item matches:
                print("Found")
                break
        else:
            print("Not found")    # only if no break happened
        ```

        Read the `else` as **"no break"**.
    """),
    why=P("""
        - **Searches**: "not found" handling without a flag.
        - **Limited attempts**: "out of tries" after a `while` loop that never succeeded.
        - **Validation**: "all items passed" when no item caused a break.
    """),
    how=P("""
        - If the loop ends **normally** (the `for` runs out of items or the `while` condition becomes false), the `else` block runs.
        - If the loop ends with **`break`**, the `else` is skipped.
        - If the loop runs **zero times**, it still ended normally, so the `else` runs.

        `continue` doesn't affect it: only `break` skips the `else`.
    """),
    syntax=dict(
        code=D('''
            for n in [3, 7, 11]:
                if n % 2 == 0:
                    print("First even:", n)
                    break
            else:
                print("No even numbers")
        '''),
        notes=[
            "`else` lines up with `for`, not with `if`.",
            "It runs because the loop never hit `break`.",
            "With an even number in the list, it would be skipped.",
            "It works the same after a `while` loop.",
        ],
    ),
    explanation=[
        dict(heading="else means no break", body=P("""
            | How the loop ended | else runs? |
            |---|---|
            | ran out of items / condition False | yes |
            | `break` | no |
            | never started (empty sequence) | yes |
        """)),
        dict(heading="Searching without a flag", body=P("""
            ```
            # with a flag                    # with loop else
            found = False                    for name in guests:
            for name in guests:                  if name == wanted:
                if name == wanted:                   print("Found")
                    found = True                     break
                    break                    else:
            if not found:                        print("Not found")
                print("Not found")
            ```

            The `else` version needs no extra variable.
        """)),
        dict(heading="while ... else", body=P("""
            ```
            tries = 3
            while tries > 0:
                if input("PIN: ") == "1234":
                    print("Welcome")
                    break
                tries -= 1
            else:
                print("Card blocked")
            ```

            The `else` runs when the tries run out, but not after a successful break.
        """)),
        dict(heading="Lining it up correctly", body=P("""
            The loop's `else` must be at the same indentation as `for`/`while`. Indented one level further, it becomes the `else` of the `if` inside the loop, with a completely different meaning:

            ```
            for n in numbers:
                if n == target:
                    break
                else:              # if-else: runs for every non-matching n!
                    print("no")
            ```
        """)),
        dict(heading="Flag or loop else?", body=P("""
            Use a loop `else` for short searches where "not found" is handled right after the loop. Use a flag when you need the result later in the program, or when readers might not know this feature. A comment like `# no break` helps.
        """)),
    ],
    examples=[
        example("Not found", '''
            for n in [3, 7, 11]:
                if n % 2 == 0:
                    print("First even:", n)
                    break
            else:
                print("No even numbers")
        ''', "No even numbers", [
            "Search the numbers.",
            "Even?",
            "",
            "Stop if found.",
            "The loop's else: no break happened...",
            "...so this runs.",
        ]),
        example("Found", '''
            for n in [3, 8, 11]:
                if n % 2 == 0:
                    print("First even:", n)
                    break
            else:
                print("No even numbers")
        ''', "First even: 8", [
            "This time there is an even number.",
            "8 matches.",
            "",
            "break...",
            "...so the else is skipped.",
            "",
        ]),
        example("Limited attempts", '''
            tries = 3
            while tries > 0:
                if input("PIN: ") == "1234":
                    print("Welcome")
                    break
                tries -= 1
            else:
                print("Card blocked")
        ''', "PIN: 1111\nPIN: 0000\nPIN: 9999\nCard blocked", [
            "Three attempts.",
            "Repeat while some are left.",
            "Right PIN?",
            "",
            "Success ends the loop with break.",
            "One fewer try.",
            "Runs when tries reach 0 without a break.",
            "",
        ], stdin="1111\n0000\n9999\n"),
        example("All checks passed", '''
            password = "secret99"
            for ch in password:
                if ch == " ":
                    print("No spaces allowed")
                    break
            else:
                print("Password accepted")
        ''', "Password accepted", [
            "A password.",
            "Check each character.",
            "A space?",
            "",
            "Reject.",
            "No break: every character passed.",
            "",
        ]),
        example("Empty sequence", '''
            for item in []:
                print("item", item)
                break
            else:
                print("Loop finished normally")
        ''', "Loop finished normally", [
            "Nothing to loop over.",
            "Never runs.",
            "Never reached.",
            "The loop still ended without a break...",
            "...so the else runs.",
        ]),
    ],
    applications=[
        dict(title="Search", body="Print \"not found\" when no item matched."),
        dict(title="Login", body="Block the account after the last failed attempt."),
        dict(title="Validation", body="Accept data when no item failed the check."),
        dict(title="Prime testing", body="A number is prime if no divisor caused a break."),
    ],
    comparison=dict(
        title="if-else versus loop else",
        intro="Same keyword, different meanings.",
        columns=["", "`if ... else`", "`for/while ... else`"],
        rows=[
            ["else runs when", "the condition is False", "the loop ended without break"],
            ["Lines up with", "`if`", "`for` / `while`"],
            ["Runs", "instead of the if block", "after the loop has finished"],
        ],
    ),
    mistakes=[
        mistake("Indenting the else under the if", '''
            for n in [1, 3]:
                if n == 2:
                    break
                else:
                    print("not found")   # prints twice
        ''', '''
            for n in [1, 3]:
                if n == 2:
                    break
            else:
                print("not found")
        ''', "The loop's else lines up with the for."),
        mistake("Loop else without a break", '''
            for n in numbers:
                print(n)
            else:
                print("done")
        ''', '''
            for n in numbers:
                print(n)
            print("done")
        ''', "Without any break, the else always runs; just write the line after the loop."),
        mistake("Thinking else runs when the loop never starts... doesn't", '''
            for x in []:
                break
            else:
                print("never?")    # it does print!
        ''', '''
            for x in []:
                break
            else:
                print("runs: no break happened")
        ''', "An empty loop ends normally, so the else runs."),
        mistake("Expecting continue to skip the else", '''
            for n in [1, 2]:
                continue
            else:
                print("runs anyway")
        ''', '''
            for n in [1, 2]:
                if n == 2:
                    break
            else:
                print("skipped")
        ''', "Only break skips a loop's else."),
    ],
    best=[
        "Read loop else as \"no break\".",
        "Use it for searches and limited attempts.",
        "Line it up with `for`/`while`.",
        "Add a `# no break` comment for readers.",
        "Use a flag when the result is needed later.",
    ],
    summary=[
        "Loops can have an `else` block.",
        "It runs when the loop ends without `break`.",
        "It also runs when the loop body never ran.",
        "It's ideal for \"not found\" and \"out of tries\".",
        "It lines up with the loop, not with an inner `if`.",
    ],
    quiz=[
        output('''
            for n in [1, 2, 3]:
                if n == 5:
                    break
            else:
                print("no 5")
        ''', ["no 5", "Nothing is printed", "no 5\nno 5\nno 5"], 0, "No break happened, so the else runs once.",
            whys={1: "The else runs because there was no break.", 2: "The loop's else runs once, after the loop."}, topic="else means no break"),
        output('''
            for n in [1, 5, 3]:
                if n == 5:
                    print("found")
                    break
            else:
                print("no 5")
        ''', ["found", "found\nno 5", "no 5"], 0, "break skips the loop's else.",
            whys={1: "The else is skipped after break.", 2: "5 is in the list."}, topic="Searching without a flag"),
        output('''
            n = 3
            while n > 0:
                n -= 1
            else:
                print("ended at", n)
        ''', ["ended at 0", "ended at 1", "Nothing is printed"], 0, "The condition became False, so the else runs.",
            whys={1: "The loop runs until n is 0.", 2: "No break, so the else runs."}, topic="while ... else"),
        output('''
            for ch in "":
                print(ch)
            else:
                print("empty")
        ''', ["empty", "Nothing is printed", "An error"], 0, "The loop runs zero times and ends normally.",
            whys={1: "The else still runs.", 2: "Looping over an empty string is fine."}, topic="else means no break"),
        choice("When does a loop's `else` block run?", ["When the loop ends without break", "When the loop condition is False at the start only", "When break is used", "After every iteration"], 0,
               "Think of it as \"no break\".",
               whys={1: "It runs whenever the loop ends normally.", 2: "break skips it.", 3: "It runs once, after the loop."}, topic="else means no break"),
        error('''
            for n in [1, 2]:
                print(n)
              else:
                print("done")
        ''', 2, "The else isn't lined up with the for.", raises="IndentationError", topic="Lining it up correctly"),
        blanks("Complete the search so it prints `not found` when 9 isn't in the list.", '''
            for n in [4, 6, 8]:
                if n == 9:
                    print("found")
                    ___
            ___:
                print("not found")
        ''', ["break", "else", "continue", "elif"], ["break", "else"], "break when found; the loop's else otherwise.", expect="not found", topic="Searching without a flag"),
        match([["Loop runs out of items", "else runs after the last item"], ["Loop ends with break", "else is skipped"], ["Empty sequence", "else runs straight away"], ["continue used", "else is not affected"]],
              prompt="Match each situation to what happens to the loop's else.", topic="else means no break"),
        arrange("Arrange the lines so the program prints `prime`.", ["n = 7", "for d in range(2, n):", "    if n % d == 0:", '        print("not prime")', "        break", "else:", '    print("prime")'],
                "Loop, test, break, then the loop's else.", expect="prime", topic="Searching without a flag"),
        write('Search `["red", "green"]` for `"blue"`: print `found` and break if it\'s there, otherwise use the loop\'s else to print `missing`.', "missing", '''
            for colour in ["red", "green"]:
                if colour == "blue":
                    print("found")
                    break
            else:
                print("missing")
        ''', 'for colour in ["red", "green"]:\n    if colour == "blue":\n        print("found")\n        break\nelse:\n    print("missing")', topic="Searching without a flag"),
    ],
    tasks=[
        task("easy", "Find a vowel", "Search the word for the first vowel. Print it, or `No vowels` with a loop else:\n\n```\nFirst vowel: y\n```\n\nFor this task, count `y` as a vowel.",
             requirements=["Use break and a loop else."], constraints=ELS, starter='word = "rhythm"\n',
             solution='word = "rhythm"\nfor ch in word:\n    if ch in "aeiouy":\n        print("First vowel:", ch)\n        break\nelse:\n    print("No vowels")', out="First vowel: y", tests=[T("loop else", LOOP_ELSE, True, hidden=True)], hints=["if ch in \"aeiouy\":", "else lines up with for."]),
        task("easy", "Not on the list", "Search for `Eve` in the guests. Print `Eve is coming` or, with a loop else, `Eve is not on the list`:\n\n```\nEve is not on the list\n```",
             requirements=["No `in` test on the list; use a loop."], constraints=ELS, starter='GUESTS = ["Ana", "Ben", "Cy"]\n',
             solution='GUESTS = ["Ana", "Ben", "Cy"]\nfor guest in GUESTS:\n    if guest == "Eve":\n        print("Eve is coming")\n        break\nelse:\n    print("Eve is not on the list")', out="Eve is not on the list", tests=[T("loop else", LOOP_ELSE, True, hidden=True)], hints=["break when found.", "The loop's else for not found."]),
        task("easy", "No negatives", "Check that every number is non-negative. Print `Negative found: N` at the first negative, or `All non-negative` with a loop else:\n\n```\nAll non-negative\n```",
             requirements=["Use a loop else."], constraints=ELS, starter="numbers = [4, 0, 9, 12]\n",
             solution='numbers = [4, 0, 9, 12]\nfor n in numbers:\n    if n < 0:\n        print("Negative found:", n)\n        break\nelse:\n    print("All non-negative")', out="All non-negative", tests=[T("loop else", LOOP_ELSE, True, hidden=True)], hints=["break at a negative.", "else: all passed."]),
        task("easy", "Countdown complete", "Count down from 3 with a while loop, then use the loop's else to print `Liftoff!`:\n\n```\n3\n2\n1\nLiftoff!\n```",
             requirements=["while with else."], constraints=ELS, starter="",
             solution='n = 3\nwhile n > 0:\n    print(n)\n    n -= 1\nelse:\n    print("Liftoff!")', out="3\n2\n1\nLiftoff!", tests=[T("loop else", LOOP_ELSE, True, hidden=True)], hints=["while n > 0:", "else lines up with while."]),
        task("easy", "Find a multiple", "Look for a multiple of 11 between 100 and 110 (inclusive). Print it or `None found`:\n\n```\nFound 110\n```",
             requirements=["Use range, break and a loop else."], constraints=ELS, starter="",
             solution='for n in range(100, 111):\n    if n % 11 == 0:\n        print("Found", n)\n        break\nelse:\n    print("None found")', out="Found 110", tests=[T("loop else", LOOP_ELSE, True, hidden=True)], hints=["range(100, 111)", "n % 11 == 0"]),
        task("intermediate", "Prime test", "Test whether a number is prime using a for loop over possible divisors, break and a loop else:\n\n```\nNumber: 29\n29 is prime\n```\n\nNumbers below 2 are not prime; for others, print `N is not prime (divisible by D)` at the first divisor.",
             requirements=["Use a loop else."], constraints=ELS + INP, starter="", stdin="29\n",
             solution='n = int(input("Number: "))\nif n < 2:\n    print(n, "is not prime")\nelse:\n    for d in range(2, n):\n        if n % d == 0:\n            print(f"{n} is not prime (divisible by {d})")\n            break\n    else:\n        print(n, "is prime")', out="Number: 29\n29 is prime",
             tests=[T("composite", "run_program('21\\n')", "Number: 21\n21 is not prime (divisible by 3)", hidden=True), T("two", "run_program('2\\n')", "Number: 2\n2 is prime", hidden=True), T("one", "run_program('1\\n')", "Number: 1\n1 is not prime", hidden=True), T("loop else", LOOP_ELSE, True, hidden=True)],
             hints=["range(2, n)", "The loop's else means no divisor."]),
        task("intermediate", "Three tries", "The password is `swordfish`. Allow 3 tries with a while loop; print `Access granted` on success, or `Locked out` from the loop's else:\n\n```\nPassword: fish\nPassword: swordfish\nAccess granted\n```",
             requirements=["while with break and else."], constraints=ELS + INP, starter='PASSWORD = "swordfish"\n', stdin="fish\nswordfish\n",
             solution='PASSWORD = "swordfish"\ntries = 3\nwhile tries > 0:\n    if input("Password: ") == PASSWORD:\n        print("Access granted")\n        break\n    tries -= 1\nelse:\n    print("Locked out")', out="Password: fish\nPassword: swordfish\nAccess granted",
             tests=[T("locked", "run_program('a\\nb\\nc\\nswordfish\\n')", "Password: a\nPassword: b\nPassword: c\nLocked out", hidden=True), T("loop else", LOOP_ELSE, True, hidden=True)], hints=["tries -= 1 after a wrong try.", "The else runs when tries reach 0."]),
        task("intermediate", "Username check", "A username is valid if every character is a letter, digit or underscore. Print the first bad character, or `Valid username` from a loop else:\n\n```\nUsername: sam_99!\nBad character: !\n```",
             requirements=["Use a loop else."], constraints=ELS + INP, starter="", stdin="sam_99!\n",
             solution='name = input("Username: ")\nfor ch in name:\n    if not (ch.isalnum() or ch == "_"):\n        print("Bad character:", ch)\n        break\nelse:\n    print("Valid username")', out="Username: sam_99!\nBad character: !",
             tests=[T("valid", "run_program('sam_99\\n')", "Username: sam_99\nValid username", hidden=True), T("space", "run_program('a b\\n')", "Username: a b\nBad character:  ", hidden=True), T("loop else", LOOP_ELSE, True, hidden=True)],
             hints=["isalnum() or underscore.", "else: valid."]),
        task("intermediate", "Stock lookup", "Ask for a product and search the lists. Print its stock or `Unknown product` from a loop else:\n\n```\nProduct: pens\npens: 40 in stock\n```",
             requirements=["Use range(len()), break and a loop else."], constraints=ELS + INP, starter='PRODUCTS = ["pads", "pens", "ink"]\nSTOCK = [12, 40, 0]\n', stdin="pens\n",
             solution='PRODUCTS = ["pads", "pens", "ink"]\nSTOCK = [12, 40, 0]\nwanted = input("Product: ").strip().lower()\nfor i in range(len(PRODUCTS)):\n    if PRODUCTS[i] == wanted:\n        print(f"{wanted}: {STOCK[i]} in stock")\n        break\nelse:\n    print("Unknown product")', out="Product: pens\npens: 40 in stock",
             tests=[T("unknown", "run_program('glue\\n')", "Product: glue\nUnknown product", hidden=True), T("caps", "run_program('INK\\n')", "Product: INK\nink: 0 in stock", hidden=True)], hints=["Lower the input.", "The loop's else for unknown."]),
        task("intermediate", "Ascending order", "Check whether the numbers typed are in ascending order. Print the first place it fails, or `In order`:\n\n```\nNumbers: 2 5 9 7 12\nOut of order at 7\n```",
             requirements=["Compare neighbours; use a loop else."], constraints=ELS + INP, starter="", stdin="2 5 9 7 12\n",
             solution='nums = input("Numbers: ").split()\nfor i in range(1, len(nums)):\n    if int(nums[i]) < int(nums[i - 1]):\n        print("Out of order at", nums[i])\n        break\nelse:\n    print("In order")', out="Numbers: 2 5 9 7 12\nOut of order at 7",
             tests=[T("ok", "run_program('1 2 2 3\\n')", "Numbers: 1 2 2 3\nIn order", hidden=True), T("single", "run_program('5\\n')", "Numbers: 5\nIn order", hidden=True), T("loop else", LOOP_ELSE, True, hidden=True)], hints=["Start at index 1.", "Compare with i - 1."]),
        task("advanced", "Primes up to N", "Print all primes up to N using nested loops: the inner loop tries divisors and its else adds the number to the result:\n\n```\nUp to: 30\n2 3 5 7 11 13 17 19 23 29\n```",
             requirements=["Inner for with break and else."], constraints=ELS + INP, starter="", stdin="30\n",
             solution='limit = int(input("Up to: "))\nprimes = ""\nfor n in range(2, limit + 1):\n    for d in range(2, n):\n        if n % d == 0:\n            break\n    else:\n        primes += str(n) + " "\nprint(primes.strip())', out="Up to: 30\n2 3 5 7 11 13 17 19 23 29",
             tests=[T("ten", "run_program('10\\n')", "Up to: 10\n2 3 5 7", hidden=True), T("loop else", LOOP_ELSE, True, hidden=True)], hints=["For 2, range(2, 2) is empty: the else runs.", "Collect in a string."]),
        task("advanced", "Grid search", "Find the first cell equal to the target in a grid of rows. Print its row and column (from 1), or `Not in grid`. Use a loop else on the inner loop and break out of both:\n\n```\nTarget: 8\nFound at row 2, column 3\n```",
             requirements=["Nested loops with loop else."], constraints=ELS + INP, starter='GRID = [[1, 2, 3], [4, 5, 8], [7, 8, 9]]\n', stdin="8\n",
             solution='GRID = [[1, 2, 3], [4, 5, 8], [7, 8, 9]]\ntarget = int(input("Target: "))\nfor r in range(len(GRID)):\n    for c in range(len(GRID[r])):\n        if GRID[r][c] == target:\n            print(f"Found at row {r + 1}, column {c + 1}")\n            break\n    else:\n        continue\n    break\nelse:\n    print("Not in grid")',
             out="Target: 8\nFound at row 2, column 3",
             tests=[T("missing", "run_program('10\\n')", "Target: 10\nNot in grid", hidden=True), T("first", "run_program('1\\n')", "Target: 1\nFound at row 1, column 1", hidden=True), T("loop else", LOOP_ELSE, True, hidden=True)],
             hints=["Inner else: continue (nothing found in this row).", "A break after it leaves the outer loop."]),
        task("advanced", "Guess with a limit", "The secret is 42. Allow at most 5 guesses with a for loop, saying `Higher` or `Lower`. On success print `Got it in N`; if all guesses are used, the loop's else prints `Out of guesses! It was 42`:\n\n```\nGuess 1: 50\nLower\nGuess 2: 40\nHigher\nGuess 3: 42\nGot it in 3\n```",
             requirements=["for with break and else."], constraints=ELS + INP, starter="SECRET = 42\n", stdin="50\n40\n42\n",
             solution='SECRET = 42\nfor attempt in range(1, 6):\n    guess = int(input(f"Guess {attempt}: "))\n    if guess == SECRET:\n        print("Got it in", attempt)\n        break\n    if guess < SECRET:\n        print("Higher")\n    else:\n        print("Lower")\nelse:\n    print("Out of guesses! It was", SECRET)',
             out="Guess 1: 50\nLower\nGuess 2: 40\nHigher\nGuess 3: 42\nGot it in 3", sample_lines=2,
             tests=[T("out", "run_program('1\\n2\\n3\\n4\\n5\\n')", "Guess 1: 1\nHigher\nGuess 2: 2\nHigher\nGuess 3: 3\nHigher\nGuess 4: 4\nHigher\nGuess 5: 5\nHigher\nOut of guesses! It was 42", hidden=True), T("loop else", LOOP_ELSE, True, hidden=True)],
             hints=["range(1, 6) numbers the guesses.", "The loop's else for running out."]),
        task("debugging", "Fix: the else in the wrong place", "This prints `not found` for every number that isn't 7. Fix it so it prints `not found` once, only if 7 is missing:\n\n```\nnot found\n```",
             requirements=["Keep the loop else idea."], constraints=ELS, starter='for n in [1, 2, 3]:\n    if n == 7:\n        print("found")\n        break\n    else:\n        print("not found")\n',
             solution='for n in [1, 2, 3]:\n    if n == 7:\n        print("found")\n        break\nelse:\n    print("not found")', out="not found", tests=[T("loop else", LOOP_ELSE, True, hidden=True)], hints=["That else belongs to the if.", "Dedent it to line up with for."]),
        task("debugging", "Fix: success also says failure", "After a correct PIN this prints both `Welcome` and `Blocked`. Fix it:\n\n```\nPIN: 1234\nWelcome\n```",
             requirements=["Keep the while loop and its else."], constraints=ELS + INP, starter='tries = 3\nwhile tries > 0:\n    if input("PIN: ") == "1234":\n        print("Welcome")\n        tries = 0\n    tries -= 1\nelse:\n    print("Blocked")\n', stdin="1234\n",
             solution='tries = 3\nwhile tries > 0:\n    if input("PIN: ") == "1234":\n        print("Welcome")\n        break\n    tries -= 1\nelse:\n    print("Blocked")', out="PIN: 1234\nWelcome",
             tests=[T("blocked", "run_program('1\\n2\\n3\\n')", "PIN: 1\nPIN: 2\nPIN: 3\nBlocked", hidden=True), T("break", HAS_BREAK, True, hidden=True)], hints=["Ending by the condition runs the else.", "Use break instead."]),
        task("real-world", "Booking a slot", "Find the first free appointment slot from the time asked for onwards. Slots are hours 9-16; booked hours are listed. Print `Booked for H:00` or, from a loop else, `Fully booked from H:00`:\n\n```\nFrom hour: 11\nBooked for 13:00\n```",
             requirements=["Use range, break and a loop else."], constraints=ELS + INP, starter="BOOKED = [9, 11, 12, 15, 16]\n", stdin="11\n",
             solution='BOOKED = [9, 11, 12, 15, 16]\nstart = int(input("From hour: "))\nfor hour in range(start, 17):\n    if hour not in BOOKED:\n        print(f"Booked for {hour}:00")\n        break\nelse:\n    print(f"Fully booked from {start}:00")', out="From hour: 11\nBooked for 13:00",
             tests=[T("full", "run_program('15\\n')", "From hour: 15\nFully booked from 15:00", hidden=True), T("free", "run_program('10\\n')", "From hour: 10\nBooked for 10:00", hidden=True), T("loop else", LOOP_ELSE, True, hidden=True)],
             hints=["range(start, 17)", "hour not in BOOKED"]),
    ],
    challenge=challenge("Intermediate", "Perfect numbers",
        "A perfect number equals the sum of its divisors below itself (6 = 1 + 2 + 3). Search from a start number up to start + 1000 for the first perfect number, or print `None found` from a loop else:\n\n```\nStart: 10\nFirst perfect number: 28\n```",
        requirements=["Nested loops; the outer loop has an else."], constraints=ELS + INP, starter="", stdin="10\n",
        solution='start = int(input("Start: "))\nfor n in range(max(start, 2), start + 1001):\n    total = 0\n    for d in range(1, n):\n        if n % d == 0:\n            total += d\n    if total == n:\n        print("First perfect number:", n)\n        break\nelse:\n    print("None found")',
        out="Start: 10\nFirst perfect number: 28",
        tests=[T("none", "run_program('30\\n')", "Start: 30\nFirst perfect number: 496", hidden=True), T("big", "run_program('500\\n')", "Start: 500\nNone found", hidden=True), T("loop else", LOOP_ELSE, True, hidden=True)],
        hints=["Sum the divisors with an inner loop.", "Break the outer loop when found."]),
)

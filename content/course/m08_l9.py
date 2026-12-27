"""Module 08, lesson 9: List comprehensions."""
from lib import *

LC = ["Use what you know so far plus comprehensions.",
      "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]
HAS_LC = "_has('ListComp')"
NO_APPEND = "_has('ListComp') and _calls('append') == 0"

L9 = lesson(
    title="List comprehensions",
    minutes=45,
    objectives=[
        "Build a list in one line with `[expression for item in iterable]`.",
        "Filter items with an `if` clause.",
        "Choose between two values with `x if condition else y` inside a comprehension.",
        "Write set and dictionary comprehensions.",
        "Know when a normal loop is clearer.",
    ],
    intro=P("""
        You've written this pattern many times:

        ```
        squares = []
        for n in range(1, 6):
            squares.append(n * n)
        ```

        Python has a shorter, very common way to say "make a list of this value for each item": a **list comprehension**.

        ```
        squares = [n * n for n in range(1, 6)]
        ```
    """),
    definition=P("""
        A **list comprehension** builds a new list from an iterable in a single expression:

        ```
        [expression for item in iterable]
        [expression for item in iterable if condition]
        ```

        It runs the loop, keeps the items where the condition is true (if there is one), and collects the value of the expression for each.
    """),
    why=P("""
        - **Short**: one readable line instead of three or four.
        - **Clear intent**: anyone reading `[... for ...]` knows a list is being built.
        - **Common**: you'll see comprehensions in almost every Python program.
        - **Flexible**: the same idea builds sets and dictionaries.
    """),
    how=P("""
        Read a comprehension from the `for`:

        `[name.upper() for name in names if len(name) > 3]`

        1. `for name in names`: take each name;
        2. `if len(name) > 3`: keep only long ones;
        3. `name.upper()`: put this into the new list.

        The original data isn't changed; a new list is returned. The loop variable only exists inside the brackets.

        To **choose** a value rather than filter, put a conditional expression at the front: `["even" if n % 2 == 0 else "odd" for n in nums]`.
    """),
    syntax=dict(
        code=D('''
            nums = [3, 8, 1, 6]
            doubled = [n * 2 for n in nums]           # [6, 16, 2, 12]
            big = [n for n in nums if n > 4]          # [8, 6]
            labels = ["hi" if n > 4 else "lo" for n in nums]
            unique = {n % 3 for n in nums}            # a set
            squares = {n: n * n for n in nums}        # a dict
        '''),
        notes=[
            "Expression first, then the for.",
            "A trailing if filters.",
            "if-else at the front chooses.",
            "Braces make set and dict comprehensions.",
        ],
    ),
    explanation=[
        dict(heading="The basic form", body=P("""
            ```
            words = ["sun", "moon", "star"]
            lengths = [len(w) for w in words]      # [3, 4, 4]
            upper = [w.upper() for w in words]     # ['SUN', 'MOON', 'STAR']
            nums = [int(p) for p in "4 7 2".split()]   # [4, 7, 2]
            ```

            That last one replaces the "read numbers into a list" loop you've written many times.
        """)),
        dict(heading="Filtering with if", body=P("""
            ```
            scores = [45, 82, 67, 91, 38]
            passed = [s for s in scores if s >= 50]          # [82, 67, 91]
            count = len([s for s in scores if s >= 90])      # 1
            ```

            The `if` goes **after** the `for` and decides which items are kept.
        """)),
        dict(heading="Choosing with if-else", body=P("""
            ```
            results = ["pass" if s >= 50 else "fail" for s in scores]
            ```

            Here `if-else` goes **before** the `for`. Every item is kept; the expression picks a value for each. (`[x for x in y if c else d]` is a SyntaxError.)
        """)),
        dict(heading="Set and dictionary comprehensions", body=P("""
            ```
            first_letters = {w[0] for w in words}          # set
            lengths = {w: len(w) for w in words}           # dict
            prices = {"tea": 1.5, "cake": 2.75}
            pence = {k: round(v * 100) for k, v in prices.items()}
            ```

            Braces with `key: value` make a dict; braces with one expression make a set.
        """)),
        dict(heading="When to use a loop instead", body=P("""
            Comprehensions are for **building a collection**. Use a normal loop when you:

            - print things or need other side effects;
            - need several statements per item;
            - would have to nest more than two `for`s.

            A nested comprehension like `[[0] * 3 for _ in range(2)]` builds a grid safely (each row is new), but keep them short.
        """)),
    ],
    examples=[
        example("Squares", '''
            squares = [n * n for n in range(1, 6)]
            print(squares)
            print(sum(squares))
        ''', "[1, 4, 9, 16, 25]\n55", [
            "n * n for each n from 1 to 5.",
            "The new list.",
            "Use it like any list.",
        ]),
        example("Reading numbers", '''
            nums = [int(p) for p in input("Numbers: ").split()]
            evens = [n for n in nums if n % 2 == 0]
            print("Evens:", evens)
        ''', "Numbers: 3 8 5 2 10\nEvens: [8, 2, 10]", [
            "Convert each part in one line.",
            "Keep the even ones.",
            "The result.",
        ], stdin="3 8 5 2 10\n"),
        example("Pass or fail", '''
            scores = [45, 82, 67, 38]
            results = ["pass" if s >= 50 else "fail" for s in scores]
            print(results)
            print(results.count("pass"), "passed")
        ''', "['fail', 'pass', 'pass', 'fail']\n2 passed", [
            "Four scores.",
            "Choose a label for each.",
            "One label per score.",
            "Count them.",
        ]),
        example("Dictionary comprehension", '''
            words = ["apple", "fig", "banana"]
            lengths = {w: len(w) for w in words}
            print(lengths)
            long = {w for w, n in lengths.items() if n > 3}
            print(sorted(long))
        ''', "{'apple': 5, 'fig': 3, 'banana': 6}\n['apple', 'banana']", [
            "Three words.",
            "Word to length.",
            "The dictionary.",
            "A set of the long ones.",
            "Sorted for a stable display.",
        ]),
        example("A safe grid", '''
            grid = [[0] * 3 for _ in range(2)]
            grid[0][0] = 1
            print(grid)
            flat = [n for row in grid for n in row]
            print(flat)
        ''', "[[1, 0, 0], [0, 0, 0]]\n[1, 0, 0, 0, 0, 0]", [
            "A new row each time round.",
            "Only one row changes.",
            "Both rows shown.",
            "Two fors: rows, then items (read left to right).",
            "Flattened.",
        ]),
    ],
    applications=[
        dict(title="Cleaning data", body="`[s.strip().lower() for s in raw]`."),
        dict(title="Converting", body="`[float(x) for x in text.split(',')]`."),
        dict(title="Filtering", body="Only the active users, only the files ending in .py."),
        dict(title="Look-up tables", body="`{name: score for name, score in pairs}`."),
    ],
    comparison=dict(
        title="Loop versus comprehension",
        intro="The same list built two ways.",
        columns=["", "Loop", "Comprehension"],
        rows=[
            ["Code", "a for loop with if and append", "`[n * 2 for n in nums if n > 0]`"],
            ["Length", "4 lines", "1 line"],
            ["Can print or break", "yes", "no"],
            ["Builds", "anything", "one collection"],
        ],
    ),
    mistakes=[
        mistake("if-else in the wrong place", '''
            labels = [n for n in nums if n > 0 else 0]
        ''', '''
            labels = [n if n > 0 else 0 for n in nums]
        ''', "A filter if goes after; a choosing if-else goes before."),
        mistake("Comprehension for printing", '''
            [print(n) for n in nums]
        ''', '''
            for n in nums:
                print(n)
        ''', "This builds a useless list of None. Use a loop for side effects."),
        mistake("Forgetting the brackets", '''
            squares = n * n for n in range(5)
        ''', '''
            squares = [n * n for n in range(5)]
        ''', "Without brackets it's a SyntaxError."),
        mistake("Making it unreadable", '''
            r = [x * y for x in a if x for y in b if y > x if y % 2]
        ''', '''
            r = []
            for x in a:
                for y in b:
                    if x and y > x and y % 2:
                        r.append(x * y)
        ''', "If you can't read it in one go, use loops."),
    ],
    best=[
        "Use comprehensions to build lists, sets and dicts.",
        "Keep them to one line and one or two clauses.",
        "Filter with a trailing `if`; choose with `x if c else y` at the front.",
        "Use a loop for printing and other side effects.",
        "Build grids with `[[0] * c for _ in range(r)]`.",
    ],
    summary=[
        "`[expr for x in items]` builds a new list.",
        "`[expr for x in items if cond]` filters.",
        "`[a if cond else b for x in items]` chooses.",
        "`{x for ...}` builds a set; `{k: v for ...}` a dict.",
        "Prefer a plain loop when logic gets complicated.",
    ],
    quiz=[
        output('''
            print([n * 3 for n in range(4)])
        ''', ["[0, 3, 6, 9]", "[3, 6, 9, 12]", "[0, 1, 2, 3]"], 0, "range(4) is 0 to 3, each times 3.",
            whys={1: "range starts at 0.", 2: "Each value is multiplied by 3."}, topic="The basic form"),
        output('''
            nums = [5, 12, 7, 20]
            print([n for n in nums if n > 6])
        ''', ["[12, 7, 20]", "[12, 20]", "[5]"], 0, "Keeps every number over 6.",
            whys={1: "7 is also over 6.", 2: "The filter keeps big ones."}, topic="Filtering with if"),
        output('''
            print(["big" if n > 5 else "small" for n in [3, 9]])
        ''', ["['small', 'big']", "['big']", "['big', 'small']"], 0, "One label per item, in order.",
            whys={1: "if-else keeps every item.", 2: "3 comes first and is small."}, topic="Choosing with if-else"),
        output('''
            words = ["ab", "cde"]
            print({w: len(w) for w in words})
        ''', ["{'ab': 2, 'cde': 3}", "[2, 3]", "{2, 3}"], 0, "key: value makes a dictionary.",
            whys={1: "Braces make a dict, not a list.", 2: "There's a colon, so it's a dict."}, topic="Set and dictionary comprehensions"),
        choice("Which builds a list of the even numbers in `nums`?", ["[n for n in nums if n % 2 == 0]", "[n if n % 2 == 0 for n in nums]", "[for n in nums if n % 2 == 0]", "(n for n in nums if n % 2 == 0)"], 0,
               "The filter if goes after the for.",
               whys={1: "if without else can't go before the for.", 2: "The expression is missing.", 3: "Round brackets make a generator, not a list."}, topic="Filtering with if"),
        error('''
            nums = [1, -2, 3]
            print(nums)
            pos = [n for n in nums if n > 0 else 0]
        ''', 2, "if-else must go before the for.", raises="SyntaxError", topic="Choosing with if-else"),
        blanks("Complete the code so it prints `[2, 4, 6]`.", '''
            nums = [1, 2, 3]
            print([n * 2 ___ n ___ nums])
        ''', ["for", "in", "if", "else"], ["for", "in"], "expression for item in iterable.", expect="[2, 4, 6]", topic="The basic form"),
        match([["[x for x in s]", "A list"], ["{x for x in s}", "A set"], ["{x: 0 for x in s}", "A dictionary"], ["[x for x in s if x]", "A filtered list"]],
              prompt="Match each comprehension to what it builds.", topic="Set and dictionary comprehensions"),
        arrange("Arrange the lines so the program prints `[1, 9]`.", ["nums = [1, 2, 3]", "odds = [n * n for n in nums if n % 2 == 1]", "print(odds)"],
                "Data, comprehension, print.", expect="[1, 9]", topic="Filtering with if"),
        write('Use a comprehension to make a list of the lengths of the words in `["hi", "there", "you"]` and print it.', "[2, 5, 3]", '''
            words = ["hi", "there", "you"]
            print([len(w) for w in words])
        ''', 'words = ["hi", "there", "you"]\nprint([len(w) for w in words])', topic="The basic form"),
    ],
    tasks=[
        task("easy", "Cubes", "Use a comprehension to make the cubes of 1 to 5:\n\n```\n[1, 8, 27, 64, 125]\n```",
             requirements=["One comprehension; no append."], constraints=LC, starter="",
             solution="print([n ** 3 for n in range(1, 6)])", out="[1, 8, 27, 64, 125]", tests=[T("comprehension", NO_APPEND, True, hidden=True)], hints=["range(1, 6)", "n ** 3"]),
        task("easy", "Upper case", "Make a new list of the names in capitals:\n\n```\n['ANA', 'BEN', 'CY']\n```",
             requirements=["Use a comprehension."], constraints=LC, starter='NAMES = ["ana", "ben", "cy"]\n',
             solution='NAMES = ["ana", "ben", "cy"]\nprint([n.upper() for n in NAMES])', out="['ANA', 'BEN', 'CY']", tests=[T("comprehension", NO_APPEND, True, hidden=True)], hints=["n.upper()", "[... for n in NAMES]"]),
        task("easy", "Only positives", "Keep only the positive numbers:\n\n```\n[4, 7, 1]\n```",
             requirements=["Use a filtering comprehension."], constraints=LC, starter="NUMS = [4, -2, 7, 0, -5, 1]\n",
             solution="NUMS = [4, -2, 7, 0, -5, 1]\nprint([n for n in NUMS if n > 0])", out="[4, 7, 1]", tests=[T("comprehension", NO_APPEND, True, hidden=True)], hints=["if n > 0", "After the for."]),
        task("easy", "Read numbers", "Read numbers on one line into a list of ints with one comprehension, then print the list and its total:\n\n```\nNumbers: 4 9 2\n[4, 9, 2]\nTotal: 15\n```",
             requirements=["One comprehension."], constraints=LC + INP, starter="", stdin="4 9 2\n",
             solution='nums = [int(p) for p in input("Numbers: ").split()]\nprint(nums)\nprint("Total:", sum(nums))', out="Numbers: 4 9 2\n[4, 9, 2]\nTotal: 15",
             tests=[T("one", "run_program('10\\n')", "Numbers: 10\n[10]\nTotal: 10", hidden=True), T("comprehension", NO_APPEND, True, hidden=True)], hints=["[int(p) for p in ...split()]", "sum(nums)"]),
        task("easy", "Word lengths", "Make a dictionary of each word and its length with a dict comprehension:\n\n```\n{'red': 3, 'green': 5, 'blue': 4}\n```",
             requirements=["Use a dict comprehension."], constraints=LC, starter='WORDS = ["red", "green", "blue"]\n',
             solution='WORDS = ["red", "green", "blue"]\nprint({w: len(w) for w in WORDS})', out="{'red': 3, 'green': 5, 'blue': 4}", tests=[T("dictcomp", "_has('DictComp')", True, hidden=True)], hints=["Braces with key: value make a dict.", "{w: len(w) for w in WORDS}"]),
        task("intermediate", "Pass or fail", "Read marks and print the label list and how many passed (50+):\n\n```\nMarks: 45 82 50 38\n['fail', 'pass', 'pass', 'fail']\nPassed: 2\n```",
             requirements=["Use if-else in a comprehension."], constraints=LC + INP, starter="", stdin="45 82 50 38\n",
             solution='marks = [int(p) for p in input("Marks: ").split()]\nlabels = ["pass" if m >= 50 else "fail" for m in marks]\nprint(labels)\nprint("Passed:", labels.count("pass"))', out="Marks: 45 82 50 38\n['fail', 'pass', 'pass', 'fail']\nPassed: 2",
             tests=[T("all pass", "run_program('90 60\\n')", "Marks: 90 60\n['pass', 'pass']\nPassed: 2", hidden=True), T("comprehension", NO_APPEND, True, hidden=True)], hints=["\"pass\" if m >= 50 else \"fail\"", "Before the for."]),
        task("intermediate", "Clean the list", "Remove empty entries, strip spaces and lower-case the rest:\n\n```\n['apple', 'kiwi', 'pear']\n```",
             requirements=["One comprehension with if."], constraints=LC, starter='RAW = ["  Apple", "", "KIWI ", "   ", " pear"]\n',
             solution='RAW = ["  Apple", "", "KIWI ", "   ", " pear"]\nprint([s.strip().lower() for s in RAW if s.strip()])', out="['apple', 'kiwi', 'pear']", tests=[T("comprehension", NO_APPEND, True, hidden=True)], hints=["if s.strip() drops blanks.", "s.strip().lower()"]),
        task("intermediate", "Long words", "Ask for a sentence and a minimum length, then print the words at least that long, in capitals:\n\n```\nSentence: the quick brown fox jumps\nMinimum: 5\n['QUICK', 'BROWN', 'JUMPS']\n```",
             requirements=["One comprehension."], constraints=LC + INP, starter="", stdin="the quick brown fox jumps\n5\n",
             solution='words = input("Sentence: ").split()\nmin_len = int(input("Minimum: "))\nprint([w.upper() for w in words if len(w) >= min_len])', out="Sentence: the quick brown fox jumps\nMinimum: 5\n['QUICK', 'BROWN', 'JUMPS']", sample_lines=2,
             tests=[T("none", "run_program('a b\\n3\\n')", "Sentence: a b\nMinimum: 3\n[]", hidden=True)], hints=["if len(w) >= min_len", "w.upper()"]),
        task("intermediate", "Price in pence", "Convert the price dictionary to whole pence with a dict comprehension:\n\n```\n{'tea': 150, 'coffee': 220, 'cake': 275}\n```",
             requirements=["Use items() and round()."], constraints=LC, starter='PRICES = {"tea": 1.5, "coffee": 2.2, "cake": 2.75}\n',
             solution='PRICES = {"tea": 1.5, "coffee": 2.2, "cake": 2.75}\nprint({k: round(v * 100) for k, v in PRICES.items()})', out="{'tea': 150, 'coffee': 220, 'cake': 275}", tests=[T("dictcomp", "_has('DictComp')", True, hidden=True)], hints=["for k, v in PRICES.items()", "round(v * 100)"]),
        task("intermediate", "Unique initials", "Print the different first letters of the names, sorted, using a set comprehension:\n\n```\n['A', 'B', 'C']\n```",
             requirements=["Use a set comprehension."], constraints=LC, starter='NAMES = ["Ana", "Ben", "Amy", "Cy", "Bea"]\n',
             solution='NAMES = ["Ana", "Ben", "Amy", "Cy", "Bea"]\nprint(sorted({n[0] for n in NAMES}))', out="['A', 'B', 'C']", tests=[T("setcomp", "_has('SetComp')", True, hidden=True)], hints=["{n[0] for n in NAMES}", "sorted(...)"]),
        task("advanced", "Multiplication grid", "Ask for a size and build the times-table grid with a nested comprehension, then print each row:\n\n```\nSize: 3\n[1, 2, 3]\n[2, 4, 6]\n[3, 6, 9]\n```",
             requirements=["One nested comprehension builds the grid."], constraints=LC + INP, starter="", stdin="3\n",
             solution='n = int(input("Size: "))\ngrid = [[r * c for c in range(1, n + 1)] for r in range(1, n + 1)]\nfor row in grid:\n    print(row)', out="Size: 3\n[1, 2, 3]\n[2, 4, 6]\n[3, 6, 9]",
             tests=[T("one", "run_program('1\\n')", "Size: 1\n[1]", hidden=True), T("comprehension", NO_APPEND, True, hidden=True)], hints=["The inner comprehension makes one row.", "[[r * c for c in ...] for r in ...]"]),
        task("advanced", "Flatten and filter", "Flatten the nested list and keep only the even numbers, with one comprehension:\n\n```\n[2, 4, 6, 8]\n```",
             requirements=["Two fors in one comprehension."], constraints=LC, starter="NESTED = [[1, 2, 3], [4, 5], [6, 7, 8]]\n",
             solution="NESTED = [[1, 2, 3], [4, 5], [6, 7, 8]]\nprint([n for row in NESTED for n in row if n % 2 == 0])", out="[2, 4, 6, 8]", tests=[T("comprehension", NO_APPEND, True, hidden=True)], hints=["for row in NESTED for n in row", "Then if n % 2 == 0."]),
        task("advanced", "Students above average", "From the dictionary of marks, build (with comprehensions) the dictionary of averages, then the sorted list of students above the class's average of averages:\n\n```\n{'Ana': 78.5, 'Ben': 81.0, 'Cy': 60.0}\nAverage: 73.2\nAbove: ['Ana', 'Ben']\n```",
             requirements=["Use a dict comprehension and a list comprehension."], constraints=LC, starter='MARKS = {"Ana": [72, 85], "Ben": [72, 90], "Cy": [60]}\n',
             solution='MARKS = {"Ana": [72, 85], "Ben": [72, 90], "Cy": [60]}\naverages = {name: sum(m) / len(m) for name, m in MARKS.items()}\nprint(averages)\noverall = sum(averages.values()) / len(averages)\nprint(f"Average: {overall:.1f}")\nprint("Above:", sorted([n for n, a in averages.items() if a > overall]))', out="{'Ana': 78.5, 'Ben': 81.0, 'Cy': 60.0}\nAverage: 73.2\nAbove: ['Ana', 'Ben']", tests=[T("both", "_has('DictComp') and _has('ListComp')", True, hidden=True)], hints=["{name: sum(m) / len(m) for ...}", "[n for n, a in averages.items() if a > overall]"]),
        task("debugging", "Fix: misplaced else", "This is a SyntaxError. Fix it so negatives become 0:\n\n```\n[3, 0, 5, 0]\n```",
             requirements=["Keep one comprehension."], constraints=LC, starter="nums = [3, -1, 5, -8]\nprint([n for n in nums if n > 0 else 0])\n",
             solution="nums = [3, -1, 5, -8]\nprint([n if n > 0 else 0 for n in nums])", out="[3, 0, 5, 0]", hints=["if-else that chooses goes before the for.", "[n if n > 0 else 0 for n in nums]"]),
        task("debugging", "Fix: shared rows again", "Changing one cell changes both rows. Fix the grid with a comprehension:\n\n```\n[[1, 0], [0, 0]]\n```",
             requirements=["Use a comprehension for the rows."], constraints=LC, starter="grid = [[0] * 2] * 2\ngrid[0][0] = 1\nprint(grid)\n",
             solution="grid = [[0] * 2 for _ in range(2)]\ngrid[0][0] = 1\nprint(grid)", out="[[1, 0], [0, 0]]", tests=[T("comprehension", HAS_LC, True, hidden=True)], hints=["* shares one row.", "[[0] * 2 for _ in range(2)]"]),
        task("real-world", "Order summary", "An order is a list of (item, quantity) tuples. Using comprehensions, print the line totals, the items costing over £5 in total, and the grand total:\n\n```\nLines: [3.0, 8.25, 4.4]\nBig lines: ['cake']\nTotal: £15.65\n```",
             requirements=["Use comprehensions for each list."], constraints=LC, starter='PRICES = {"tea": 1.5, "cake": 2.75, "coffee": 2.2}\nORDER = [("tea", 2), ("cake", 3), ("coffee", 2)]\n',
             solution='PRICES = {"tea": 1.5, "cake": 2.75, "coffee": 2.2}\nORDER = [("tea", 2), ("cake", 3), ("coffee", 2)]\nlines = [round(PRICES[item] * qty, 2) for item, qty in ORDER]\nprint("Lines:", lines)\nprint("Big lines:", [item for item, qty in ORDER if PRICES[item] * qty > 5])\nprint(f"Total: £{sum(lines):.2f}")', out="Lines: [3.0, 8.25, 4.4]\nBig lines: ['cake']\nTotal: £15.65", tests=[T("comprehension", NO_APPEND, True, hidden=True)], hints=["for item, qty in ORDER", "PRICES[item] * qty"]),
    ],
    challenge=challenge("Intermediate", "Word index",
        "Ask for a sentence and build a dictionary mapping each different word (lower case) to the list of positions where it appears, using comprehensions:\n\n```\nSentence: the cat and the hat\n{'the': [0, 3], 'cat': [1], 'and': [2], 'hat': [4]}\n```",
        requirements=["A dict comprehension whose values are list comprehensions."], constraints=LC + INP, starter="", stdin="the cat and the hat\n",
        solution='words = input("Sentence: ").lower().split()\nindex = {w: [i for i, x in enumerate(words) if x == w] for w in words}\nprint(index)',
        out="Sentence: the cat and the hat\n{'the': [0, 3], 'cat': [1], 'and': [2], 'hat': [4]}",
        tests=[T("one", "run_program('Go go\\n')", "Sentence: Go go\n{'go': [0, 1]}", hidden=True), T("comprehensions", "_has('DictComp') and _has('ListComp')", True, hidden=True)],
        hints=["enumerate(words) gives positions.", "{w: [...] for w in words}"]),
)

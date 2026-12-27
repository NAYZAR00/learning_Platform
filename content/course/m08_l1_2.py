"""Module 08, lessons 1-2: Lists and Tuples."""
from lib import *

LST = ["Use what you know so far plus lists.",
       "Spelling, spaces and capital letters in the output must match exactly."]
TUP = ["Use what you know so far plus tuples.",
       "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]
HAS_LIST = "_has('List')"
HAS_TUPLE = "_has('Tuple')"

L1 = lesson(
    title="Lists",
    minutes=45,
    objectives=[
        "Create lists with square brackets and `list()`.",
        "Read and change items by position.",
        "Add items with `append()` and join lists with `+`.",
        "Use `len()`, `sum()`, `min()`, `max()`, `sorted()` and `in` on lists.",
        "Build a list in a loop from user input.",
    ],
    intro=P("""
        So far each variable held one value. A class register holds thirty names; a shopping basket holds many prices; a game keeps a list of high scores. Making thirty variables would be hopeless.

        A **list** stores many values, in order, under one name. It's the most used data structure in Python.
    """),
    definition=P("""
        A **list** is an ordered, changeable collection of items, written in square brackets and separated by commas:

        ```
        scores = [72, 85, 64]
        names = ["Ana", "Ben"]
        mixed = [1, "two", 3.0, True]
        empty = []
        ```

        Each item has a position called its **index**, starting at 0. A list can hold items of any type, even other lists.
    """),
    why=P("""
        - **Many values, one name**: loop over them instead of naming each one.
        - **Order matters**: positions are kept, so "first", "last" and "third" make sense.
        - **Grows and shrinks**: add items as the user types them.
        - **Built-in help**: `len`, `sum`, `max`, `sorted` work straight away.
    """),
    how=P("""
        `scores[0]` is the first item and `scores[-1]` the last. Assigning to a position changes that item: `scores[1] = 90`. Lists are **mutable**: you change the list itself, not a copy.

        `scores.append(70)` adds an item to the end. `a + b` makes a **new** list with the items of both. `len(scores)` gives the number of items, and `x in scores` tests membership.

        Reading an index that doesn't exist raises an `IndexError`.
    """),
    syntax=dict(
        code=D('''
            scores = [72, 85, 64]
            print(scores[0], scores[-1])    # 72 64
            scores[1] = 90                  # change an item
            scores.append(58)               # add to the end
            print(scores)                   # [72, 90, 64, 58]
            print(len(scores), max(scores)) # 4 90
        '''),
        notes=[
            "Square brackets create the list.",
            "Indexes start at 0; -1 is the last item.",
            "`append()` changes the list in place.",
            "Built-in functions work on whole lists.",
        ],
    ),
    explanation=[
        dict(heading="Creating lists", body=P("""
            ```
            primes = [2, 3, 5, 7]
            words = "the quick fox".split()     # ['the', 'quick', 'fox']
            letters = list("abc")               # ['a', 'b', 'c']
            numbers = list(range(1, 4))         # [1, 2, 3]
            ```

            `print()` shows a list with its brackets and the quotes around strings.
        """)),
        dict(heading="Lists are mutable", body=P("""
            Strings can't be changed; lists can:

            ```
            colours = ["red", "green", "blue"]
            colours[0] = "orange"
            print(colours)     # ['orange', 'green', 'blue']
            ```

            Two names can refer to the **same** list: after `b = a`, changing `b` also changes `a`. Use `b = a.copy()` or `list(a)` for a separate copy.
        """)),
        dict(heading="Adding items", body=P("""
            The usual way to build a list is to start empty and `append` in a loop:

            ```
            names = []
            for _ in range(3):
                names.append(input("Name: "))
            ```

            `a + b` joins two lists into a new one; `a * 3` repeats a list. Lesson 7 covers more methods (`insert`, `remove`, `pop`, `sort`...).
        """)),
        dict(heading="Built-in functions on lists", body=P("""
            | Function | Result for `[4, 9, 2]` |
            |---|---|
            | `len(x)` | 3 |
            | `sum(x)` | 15 |
            | `min(x)` / `max(x)` | 2 / 9 |
            | `sorted(x)` | `[2, 4, 9]` (a new list) |
            | `9 in x` | True |

            `sum` needs numbers; `min`, `max` and `sorted` need items that can be compared.
        """)),
        dict(heading="Looping over a list", body=P("""
            ```
            for score in scores:            # the items
                print(score)

            for i in range(len(scores)):    # the positions
                print(i, scores[i])
            ```

            Loop over the items unless you need the position, for example to change items: `scores[i] = scores[i] + 5`.
        """)),
    ],
    examples=[
        example("Reading items", '''
            planets = ["Mercury", "Venus", "Earth", "Mars"]
            print(planets[0])
            print(planets[-1])
            print(len(planets), "planets")
        ''', "Mercury\nMars\n4 planets", [
            "A list of four strings.",
            "Index 0 is the first.",
            "-1 is the last.",
            "len counts the items.",
        ]),
        example("Changing and adding", '''
            basket = ["milk", "eggs"]
            basket[1] = "bread"
            basket.append("jam")
            print(basket)
        ''', "['milk', 'bread', 'jam']", [
            "Two items.",
            "Replace the second.",
            "Add one to the end.",
            "print shows brackets and quotes.",
        ]),
        example("Statistics", '''
            temps = [14, 19, 11, 17]
            print("Highest:", max(temps))
            print("Lowest:", min(temps))
            print("Average:", sum(temps) / len(temps))
            print("Sorted:", sorted(temps))
        ''', "Highest: 19\nLowest: 11\nAverage: 15.25\nSorted: [11, 14, 17, 19]", [
            "Four readings.",
            "The biggest.",
            "The smallest.",
            "Total over count.",
            "A new, sorted list; temps is unchanged.",
        ]),
        example("Building from input", '''
            names = []
            for _ in range(3):
                names.append(input("Name: "))
            print(names)
            print("Ben" in names)
        ''', "Name: Ana\nName: Ben\nName: Cy\n['Ana', 'Ben', 'Cy']\nTrue", [
            "Start empty.",
            "Three times...",
            "...add what was typed.",
            "The finished list.",
            "Membership test.",
        ], stdin="Ana\nBen\nCy\n"),
        example("Same list, two names", '''
            a = [1, 2, 3]
            b = a
            b.append(4)
            c = a.copy()
            c.append(5)
            print(a, c)
        ''', "[1, 2, 3, 4] [1, 2, 3, 4, 5]", [
            "One list.",
            "b refers to the same list.",
            "So a changes too.",
            "A real copy.",
            "Only c changes.",
            "a has 4 but not 5.",
        ]),
    ],
    applications=[
        dict(title="Shopping baskets", body="A list of items or prices."),
        dict(title="Scores", body="High scores, test marks, sensor readings."),
        dict(title="To-do lists", body="Add, tick off and reorder tasks."),
        dict(title="Text", body="`.split()` turns a sentence into a list of words."),
    ],
    comparison=dict(
        title="Strings and lists",
        intro="Both are ordered sequences.",
        columns=["", "String", "List"],
        rows=[
            ["Holds", "characters", "any values"],
            ["Written", "`\"abc\"`", "`[1, 2, 3]`"],
            ["Change an item", "no (immutable)", "yes: `x[0] = 5`"],
            ["Indexing, len, in, for", "yes", "yes"],
        ],
    ),
    mistakes=[
        mistake("Index past the end", '''
            items = ["a", "b", "c"]
            print(items[3])
        ''', '''
            items = ["a", "b", "c"]
            print(items[2])      # or items[-1]
        ''', "The last index is len - 1: IndexError."),
        mistake("Assigning append's result", '''
            names = names.append("Cy")   # names is now None
        ''', '''
            names.append("Cy")
        ''', "append changes the list and returns None."),
        mistake("Copying by assignment", '''
            backup = scores
            scores.append(0)    # backup changes too
        ''', '''
            backup = scores.copy()
            scores.append(0)
        ''', "= gives a second name, not a copy."),
        mistake("sum of strings", '''
            total = sum(["1", "2"])
        ''', '''
            total = sum([1, 2])
        ''', "sum needs numbers: TypeError. Convert with int() first."),
    ],
    best=[
        "Use plural names for lists (`scores`) and singular for items (`score`).",
        "Start with `[]` and `append` in a loop.",
        "Use `-1` for the last item.",
        "Use `.copy()` when you need an independent copy.",
        "Loop over items unless you need positions.",
    ],
    summary=[
        "A list is an ordered, mutable collection: `[a, b, c]`.",
        "Indexes start at 0; negative indexes count from the end.",
        "`append()` adds to the end; `+` joins lists.",
        "`len`, `sum`, `min`, `max`, `sorted` and `in` work on lists.",
        "Assignment shares a list; `.copy()` duplicates it.",
    ],
    quiz=[
        output('''
            x = [10, 20, 30]
            print(x[1] + x[-1])
        ''', ["50", "30", "40"], 0, "20 + 30.",
            whys={1: "x[1] is 20, not 0.", 2: "x[-1] is 30."}, topic="Creating lists"),
        output('''
            x = ["a", "b"]
            x.append("c")
            x[0] = "z"
            print(x)
        ''', ["['z', 'b', 'c']", "['a', 'b', 'c']", "['z', 'c']"], 0, "Change index 0, add c at the end.",
            whys={1: "x[0] was replaced.", 2: "Nothing was removed."}, topic="Lists are mutable"),
        output('''
            a = [1, 2]
            b = a
            b.append(3)
            print(len(a))
        ''', ["3", "2", "An error"], 0, "a and b are the same list.",
            whys={1: "b = a doesn't copy.", 2: "This is valid."}, topic="Lists are mutable"),
        output('''
            n = [5, 1, 4]
            print(sorted(n), n)
        ''', ["[1, 4, 5] [5, 1, 4]", "[1, 4, 5] [1, 4, 5]", "[5, 4, 1] [5, 1, 4]"], 0, "sorted returns a new list.",
            whys={1: "n itself isn't changed.", 2: "sorted is ascending."}, topic="Built-in functions on lists"),
        choice("Which creates the list `['a', 'b', 'c']`?", ['list("abc")', 'list(a, b, c)', '["abc"]', '"a b c"'], 0,
               "list() of a string gives its characters.",
               whys={1: "list takes one iterable, and a, b, c are undefined.", 2: "That's a list with one string.", 3: "That's a string."}, topic="Creating lists"),
        error('''
            pets = ["cat", "dog"]
            print(pets[0])
            print(pets[2])
        ''', 2, "Index 2 doesn't exist in a 2-item list.", raises="IndexError", topic="Creating lists"),
        blanks("Complete the code so it builds `[1, 4, 9]`.", '''
            squares = ___
            for n in range(1, 4):
                squares.___(n * n)
            print(squares)
        ''', ["[]", "append", "()", "add"], ["[]", "append"], "Start empty and append.", expect="[1, 4, 9]", topic="Adding items"),
        match([["len([4, 9, 2])", "3"], ["sum([4, 9, 2])", "15"], ["max([4, 9, 2])", "9"], ["sorted([4, 9, 2])", "[2, 4, 9]"]],
              prompt="Match each call to its result.", topic="Built-in functions on lists"),
        arrange("Arrange the lines so the program prints `Total: 6`.", ["prices = [1, 2, 3]", "total = 0", "for p in prices:", "    total += p", 'print("Total:", total)'],
                "Make the list, add each item, print.", expect="Total: 6", topic="Looping over a list"),
        write("Create the list `[3, 1, 2]`, append `5`, then print the list and its length.", "[3, 1, 2, 5] 4", '''
            nums = [3, 1, 2]
            nums.append(5)
            print(nums, len(nums))
        ''', "nums = [3, 1, 2]\nnums.append(5)\nprint(nums, len(nums))", topic="Adding items"),
    ],
    tasks=[
        task("easy", "First and last", "Print the first and last colour:\n\n```\nFirst: red\nLast: violet\n```",
             requirements=["Use indexes."], constraints=LST, starter='colours = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]\n',
             solution='colours = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]\nprint("First:", colours[0])\nprint("Last:", colours[-1])', out="First: red\nLast: violet", tests=[T("no strings typed", "not _quoted('violet') or _SOURCE.count('violet') == 1", True, hidden=True)], hints=["colours[0]", "colours[-1]"]),
        task("easy", "Make a list", "Create a list of the numbers 2, 4, 6, 8 and print it with its length:\n\n```\n[2, 4, 6, 8]\nItems: 4\n```",
             requirements=["Use a list literal."], constraints=LST, starter="",
             solution='evens = [2, 4, 6, 8]\nprint(evens)\nprint("Items:", len(evens))', out="[2, 4, 6, 8]\nItems: 4", tests=[T("list", HAS_LIST, True, hidden=True)], hints=["[2, 4, 6, 8]", "len()"]),
        task("easy", "Change an item", "The second score was entered wrongly. Change it to 88 and print the list:\n\n```\n[70, 88, 91]\n```",
             requirements=["Assign by index."], constraints=LST, starter="scores = [70, 8, 91]\n",
             solution="scores = [70, 8, 91]\nscores[1] = 88\nprint(scores)", out="[70, 88, 91]", hints=["The second item is index 1.", "scores[1] = 88"]),
        task("easy", "Add to the basket", "Append `apples` and `pears` to the basket and print it:\n\n```\n['bread', 'apples', 'pears']\n```",
             requirements=["Use append twice."], constraints=LST, starter='basket = ["bread"]\n',
             solution='basket = ["bread"]\nbasket.append("apples")\nbasket.append("pears")\nprint(basket)', out="['bread', 'apples', 'pears']", tests=[T("append", "_calls('append')", 2, hidden=True)], hints=["basket.append(...)", "Twice."]),
        task("easy", "Quick statistics", "Print the total, highest and lowest temperature using built-in functions:\n\n```\nTotal: 73\nHighest: 22\nLowest: 9\n```",
             requirements=["No loops."], constraints=LST, starter="temps = [15, 22, 9, 13, 14]\n",
             solution='temps = [15, 22, 9, 13, 14]\nprint("Total:", sum(temps))\nprint("Highest:", max(temps))\nprint("Lowest:", min(temps))', out="Total: 73\nHighest: 22\nLowest: 9", tests=[T("no loops", "not _has('For') and not _has('While')", True, hidden=True)], hints=["sum, max, min.", "Each takes the whole list."]),
        task("intermediate", "Collect names", "Ask how many names, read them into a list, then print the list and the names sorted:\n\n```\nHow many: 3\nName: Cy\nName: Ana\nName: Ben\n['Cy', 'Ana', 'Ben']\nSorted: ['Ana', 'Ben', 'Cy']\n```",
             requirements=["Build the list with append."], constraints=LST + INP, starter="", stdin="3\nCy\nAna\nBen\n",
             solution='n = int(input("How many: "))\nnames = []\nfor _ in range(n):\n    names.append(input("Name: "))\nprint(names)\nprint("Sorted:", sorted(names))', out="How many: 3\nName: Cy\nName: Ana\nName: Ben\n['Cy', 'Ana', 'Ben']\nSorted: ['Ana', 'Ben', 'Cy']", sample_lines=2,
             tests=[T("none", "run_program('0\\n')", "How many: 0\n[]\nSorted: []", hidden=True), T("append", "_calls('append') >= 1", True, hidden=True)], hints=["names = []", "sorted(names)"]),
        task("intermediate", "Average mark", "Read marks separated by spaces into a list of ints, then print the count, average (1 decimal) and how many are 50 or more:\n\n```\nMarks: 45 72 50 38 90\nCount: 5\nAverage: 59.0\nPassed: 3\n```",
             requirements=["Convert each part into a list of ints first."], constraints=LST + INP, starter="", stdin="45 72 50 38 90\n",
             solution='marks = []\nfor part in input("Marks: ").split():\n    marks.append(int(part))\npassed = 0\nfor m in marks:\n    if m >= 50:\n        passed += 1\nprint("Count:", len(marks))\nprint(f"Average: {sum(marks) / len(marks):.1f}")\nprint("Passed:", passed)', out="Marks: 45 72 50 38 90\nCount: 5\nAverage: 59.0\nPassed: 3",
             tests=[T("one", "run_program('100\\n')", "Marks: 100\nCount: 1\nAverage: 100.0\nPassed: 1", hidden=True)], hints=["append(int(part))", "sum / len"]),
        task("intermediate", "Is it on the list?", "Ask for a word and say whether it's on the banned list (ignore case), using `in`:\n\n```\nWord: Spam\nSpam is banned\n```",
             requirements=["Use in."], constraints=LST + INP, starter='BANNED = ["spam", "scam", "junk"]\n', stdin="Spam\n",
             solution='BANNED = ["spam", "scam", "junk"]\nword = input("Word: ")\nif word.lower() in BANNED:\n    print(word, "is banned")\nelse:\n    print(word, "is fine")', out="Word: Spam\nSpam is banned",
             tests=[T("fine", "run_program('ham\\n')", "Word: ham\nham is fine", hidden=True)], hints=["word.lower() in BANNED", "if-else."]),
        task("intermediate", "Add 5 to each", "Add 5 bonus points to every score by changing the list in place, then print it:\n\n```\n[65, 77, 95]\n```",
             requirements=["Use range(len()) and assign by index; don't make a new list."], constraints=LST, starter="scores = [60, 72, 90]\n",
             solution="scores = [60, 72, 90]\nfor i in range(len(scores)):\n    scores[i] = scores[i] + 5\nprint(scores)", out="[65, 77, 95]", tests=[T("in place", "_calls('append') == 0", True, hidden=True)], hints=["for i in range(len(scores)):", "scores[i] = scores[i] + 5"]),
        task("intermediate", "Join two lists", "Join the two teams into one list with `+`, then print the combined list and its size:\n\n```\n['Ana', 'Ben', 'Cy', 'Dee', 'Eli']\nPlayers: 5\n```",
             requirements=["Use +."], constraints=LST, starter='team_a = ["Ana", "Ben"]\nteam_b = ["Cy", "Dee", "Eli"]\n',
             solution='team_a = ["Ana", "Ben"]\nteam_b = ["Cy", "Dee", "Eli"]\nplayers = team_a + team_b\nprint(players)\nprint("Players:", len(players))', out="['Ana', 'Ben', 'Cy', 'Dee', 'Eli']\nPlayers: 5", hints=["team_a + team_b", "len()"]),
        task("advanced", "Above average", "Read numbers into a list and print only those above the average, in a new list:\n\n```\nNumbers: 4 10 6 2 8\nAverage: 6.0\nAbove: [10, 8]\n```",
             requirements=["Two loops: one to read, one to filter."], constraints=LST + INP, starter="", stdin="4 10 6 2 8\n",
             solution='nums = []\nfor part in input("Numbers: ").split():\n    nums.append(int(part))\navg = sum(nums) / len(nums)\nabove = []\nfor n in nums:\n    if n > avg:\n        above.append(n)\nprint("Average:", avg)\nprint("Above:", above)', out="Numbers: 4 10 6 2 8\nAverage: 6.0\nAbove: [10, 8]",
             tests=[T("equal", "run_program('5 5\\n')", "Numbers: 5 5\nAverage: 5.0\nAbove: []", hidden=True)], hints=["Compute the average first.", "Append the bigger ones."]),
        task("advanced", "Running totals", "Read daily sales and print the list of running totals (each item is the sum so far):\n\n```\nSales: 3 5 2 6\n[3, 8, 10, 16]\n```",
             requirements=["Build a new list."], constraints=LST + INP, starter="", stdin="3 5 2 6\n",
             solution='totals = []\nrunning = 0\nfor part in input("Sales: ").split():\n    running += int(part)\n    totals.append(running)\nprint(totals)', out="Sales: 3 5 2 6\n[3, 8, 10, 16]",
             tests=[T("one", "run_program('7\\n')", "Sales: 7\n[7]", hidden=True)], hints=["Keep running.", "Append it each time."]),
        task("advanced", "Reverse without help", "Build a reversed copy of the list using a loop (no `reversed()`, `.reverse()` or slicing):\n\n```\nOriginal: [1, 2, 3, 4]\nReversed: [4, 3, 2, 1]\n```",
             requirements=["The original must be unchanged."], constraints=LST, starter="nums = [1, 2, 3, 4]\n",
             solution='nums = [1, 2, 3, 4]\nrev = []\nfor i in range(len(nums) - 1, -1, -1):\n    rev.append(nums[i])\nprint("Original:", nums)\nprint("Reversed:", rev)', out="Original: [1, 2, 3, 4]\nReversed: [4, 3, 2, 1]",
             tests=[T("no helpers", "_calls('reversed') + _calls('reverse') == 0 and '::' not in _SOURCE", True, hidden=True)], hints=["range(len(nums) - 1, -1, -1)", "Append nums[i]."]),
        task("debugging", "Fix: off the end", "This crashes with an IndexError. Fix it so it prints the last item:\n\n```\nLast: kiwi\n```",
             requirements=["Keep using an index."], constraints=LST, starter='fruit = ["apple", "pear", "kiwi"]\nprint("Last:", fruit[len(fruit)])\n',
             solution='fruit = ["apple", "pear", "kiwi"]\nprint("Last:", fruit[len(fruit) - 1])', out="Last: kiwi", hints=["The last index is len - 1.", "Or use -1."]),
        task("debugging", "Fix: the lost list", "After appending, the list becomes None. Fix it:\n\n```\n['a', 'b', 'c']\n```",
             requirements=["Keep append."], constraints=LST, starter='letters = ["a", "b"]\nletters = letters.append("c")\nprint(letters)\n',
             solution='letters = ["a", "b"]\nletters.append("c")\nprint(letters)', out="['a', 'b', 'c']", hints=["append returns None.", "Don't assign its result."]),
        task("real-world", "Expense log", "Read expenses (amounts) until `done`. Print how many, the total, the biggest and the list sorted from largest to smallest:\n\n```\nAmount: 12.5\nAmount: 3\nAmount: 40\nAmount: done\nExpenses: 3\nTotal: £55.50\nBiggest: £40.00\nLargest first: [40.0, 12.5, 3.0]\n```",
             requirements=["Use a list, while True and break; `sorted(x, reverse=True)`."], constraints=LST + INP, starter="", stdin="12.5\n3\n40\ndone\n",
             solution='amounts = []\nwhile True:\n    text = input("Amount: ")\n    if text == "done":\n        break\n    amounts.append(float(text))\nprint("Expenses:", len(amounts))\nif amounts:\n    print(f"Total: £{sum(amounts):.2f}")\n    print(f"Biggest: £{max(amounts):.2f}")\n    print("Largest first:", sorted(amounts, reverse=True))',
             out="Amount: 12.5\nAmount: 3\nAmount: 40\nAmount: done\nExpenses: 3\nTotal: £55.50\nBiggest: £40.00\nLargest first: [40.0, 12.5, 3.0]", sample_lines=2,
             tests=[T("none", "run_program('done\\n')", "Amount: done\nExpenses: 0", hidden=True)], hints=["break on done.", "sorted(amounts, reverse=True)"]),
    ],
    challenge=challenge("Intermediate", "Second highest",
        "Read scores and print the second highest distinct score (no sorting functions). If there isn't one, print `No second score`:\n\n```\nScores: 7 9 4 9 8\nSecond highest: 8\n```",
        requirements=["No sorted() or .sort()."], constraints=LST + INP, starter="", stdin="7 9 4 9 8\n",
        solution='scores = []\nfor part in input("Scores: ").split():\n    scores.append(int(part))\nbest = max(scores)\nsecond = None\nfor s in scores:\n    if s < best and (second is None or s > second):\n        second = s\nif second is None:\n    print("No second score")\nelse:\n    print("Second highest:", second)',
        out="Scores: 7 9 4 9 8\nSecond highest: 8",
        tests=[T("same", "run_program('5 5 5\\n')", "Scores: 5 5 5\nNo second score", hidden=True), T("no sort", "_calls('sorted') + _calls('sort')", 0, hidden=True)],
        hints=["Find the maximum first.", "Then the biggest below it."]),
)

L2 = lesson(
    title="Tuples",
    minutes=35,
    objectives=[
        "Create tuples with round brackets or just commas.",
        "Explain why tuples can't be changed.",
        "Unpack a tuple into several variables.",
        "Use tuples for fixed records like coordinates.",
        "Choose between a tuple and a list.",
    ],
    intro=P("""
        Some groups of values belong together and should never change: a date (day, month, year), a point (x, y), an RGB colour (red, green, blue).

        Python's **tuple** is like a list that's locked once created.
    """),
    definition=P("""
        A **tuple** is an ordered, **immutable** collection, written with commas, usually in round brackets:

        ```
        point = (3, 4)
        date = (25, 12, 2026)
        single = (7,)        # one item needs a trailing comma
        empty = ()
        ```

        Indexing, `len`, `in` and `for` work just as with lists, but items can't be changed, added or removed.
    """),
    why=P("""
        - **Safety**: values that must not change, can't.
        - **Records**: a fixed group like (name, age) is clearer as a tuple.
        - **Unpacking**: `x, y = point` names each part in one line.
        - **Later uses**: tuples can be dictionary keys and set items (lists can't).
    """),
    how=P("""
        It's the **comma** that makes a tuple; the brackets just group it. So `t = 1, 2` is a tuple, and `(7)` is just the number 7, while `(7,)` is a one-item tuple.

        Trying `point[0] = 5` raises `TypeError: 'tuple' object does not support item assignment`. To "change" a tuple you build a new one.

        **Unpacking** assigns each item to a variable: `day, month, year = date`. The number of variables must match the number of items, or Python raises a `ValueError`. Swapping uses the same idea: `a, b = b, a`.
    """),
    syntax=dict(
        code=D('''
            point = (3, 4)
            x, y = point             # unpacking
            print(x, y)              # 3 4
            print(point[0], len(point))
            single = (7,)
            print(type(single))      # <class 'tuple'>
        '''),
        notes=[
            "Round brackets and commas.",
            "Unpacking names each item.",
            "Indexing and len work as with lists.",
            "One item needs a trailing comma.",
        ],
    ),
    explanation=[
        dict(heading="Creating tuples", body=P("""
            ```
            rgb = (255, 128, 0)
            pair = 1, 2              # brackets optional
            from_list = tuple([1, 2, 3])
            letters = tuple("hi")    # ('h', 'i')
            ```

            `print()` shows tuples in round brackets: `(255, 128, 0)`.
        """)),
        dict(heading="Immutability", body=P("""
            ```
            rgb = (255, 128, 0)
            rgb[0] = 0           # TypeError
            rgb = (0, 128, 0)    # fine: a new tuple for the same name
            ```

            The variable can point to a new tuple; the tuple itself never changes.
        """)),
        dict(heading="Unpacking", body=P("""
            ```
            name, age = ("Ana", 14)
            a, b = b, a          # swap
            first, *rest = (1, 2, 3, 4)   # first = 1, rest = [2, 3, 4]
            ```

            Unpacking also works in loops: `for name, age in people:` when each item is a pair.
        """)),
        dict(heading="Tuples as records", body=P("""
            A list of tuples is a simple table:

            ```
            people = [("Ana", 14), ("Ben", 15)]
            for name, age in people:
                print(name, "is", age)
            ```

            Each tuple is one row; its positions are the columns.
        """)),
        dict(heading="Tuple or list?", body=P("""
            | | Tuple | List |
            |---|---|---|
            | Brackets | `( )` | `[ ]` |
            | Change items | no | yes |
            | Typical content | a fixed record of different things | many things of the same kind |
            | Example | `(x, y)`, `(name, age)` | all the scores, all the names |
        """)),
    ],
    examples=[
        example("A point", '''
            point = (3, 4)
            x, y = point
            print("x =", x, "y =", y)
            print("Distance:", (x ** 2 + y ** 2) ** 0.5)
        ''', "x = 3 y = 4\nDistance: 5.0", [
            "A tuple of two numbers.",
            "Unpack into two names.",
            "Use them.",
            "From the origin.",
        ]),
        example("One-item tuples", '''
            a = (7)
            b = (7,)
            print(type(a), type(b))
            print(len(b))
        ''', "<class 'int'> <class 'tuple'>\n1", [
            "Just 7 in brackets.",
            "The comma makes a tuple.",
            "Different types.",
            "One item.",
        ]),
        example("Swap", '''
            a = "left"
            b = "right"
            a, b = b, a
            print(a, b)
        ''', "right left", [
            "One value...",
            "...and another.",
            "Pack into a tuple, unpack swapped.",
            "Swapped.",
        ]),
        example("A table of records", '''
            people = [("Ana", 14), ("Ben", 15), ("Cy", 13)]
            for name, age in people:
                print(f"{name} is {age}")
            print("Second person:", people[1][0])
        ''', "Ana is 14\nBen is 15\nCy is 13\nSecond person: Ben", [
            "A list of (name, age) tuples.",
            "Unpack each tuple in the loop.",
            "Use both parts.",
            "people[1] is Ben's tuple; [0] is the name.",
        ]),
        example("Dates", '''
            date = (18, 12, 2026)
            day, month, year = date
            print(f"{day:02}/{month:02}/{year}")
            print(2026 in date)
        ''', "18/12/2026\nTrue", [
            "A fixed record.",
            "Three names at once.",
            "Format the parts.",
            "in works on tuples.",
        ]),
    ],
    applications=[
        dict(title="Coordinates", body="(x, y) or (latitude, longitude)."),
        dict(title="Colours", body="(red, green, blue) values."),
        dict(title="Records", body="(name, age, class) rows in a list."),
        dict(title="Constants", body="DAYS = (\"Mon\", \"Tue\", ...) that must not change."),
    ],
    comparison=dict(
        title="Tuples versus lists",
        intro="The same data stored two ways.",
        columns=["Operation", "`t = (1, 2, 3)`", "`l = [1, 2, 3]`"],
        rows=[
            ["`x[0]`", "1", "1"],
            ["`x[0] = 9`", "TypeError", "`[9, 2, 3]`"],
            ["`x.append(4)`", "AttributeError", "`[1, 2, 3, 4]`"],
            ["`len(x)`, `in`, `for`", "work", "work"],
        ],
    ),
    mistakes=[
        mistake("Forgetting the comma", '''
            colours = ("red")       # a string!
        ''', '''
            colours = ("red",)
        ''', "One-item tuples need a trailing comma."),
        mistake("Trying to change an item", '''
            point = (3, 4)
            point[0] = 5
        ''', '''
            point = (3, 4)
            point = (5, point[1])
        ''', "Tuples are immutable: TypeError. Build a new one."),
        mistake("Wrong number of names", '''
            day, month = (18, 12, 2026)
        ''', '''
            day, month, year = (18, 12, 2026)
        ''', "Unpacking needs one name per item: ValueError."),
        mistake("Using a tuple for a growing collection", '''
            scores = ()
            scores.append(5)
        ''', '''
            scores = []
            scores.append(5)
        ''', "Tuples have no append; use a list."),
    ],
    best=[
        "Use tuples for fixed records, lists for growing collections.",
        "Unpack tuples into clearly named variables.",
        "Remember the trailing comma for one item.",
        "Swap with `a, b = b, a`.",
        "Use a list of tuples as a simple table.",
    ],
    summary=[
        "A tuple is an ordered, immutable collection: `(a, b)`.",
        "The comma makes the tuple; `(7,)` has one item.",
        "Indexing, len, in and for work as with lists.",
        "Unpacking: `x, y = point`.",
        "Changing an item raises TypeError.",
    ],
    quiz=[
        output('''
            t = (4, 5, 6)
            print(t[1], len(t))
        ''', ["5 3", "4 3", "5 2"], 0, "Index 1 is 5; three items.",
            whys={1: "Indexes start at 0.", 2: "There are three items."}, topic="Creating tuples"),
        output('''
            a, b, c = (1, 2, 3)
            print(c, a)
        ''', ["3 1", "1 3", "(1, 2, 3)"], 0, "c is 3 and a is 1.",
            whys={1: "The order in print is c then a.", 2: "Each name holds one item."}, topic="Unpacking"),
        output('''
            x = (5)
            y = (5,)
            print(x * 2, y * 2)
        ''', ["10 (5, 5)", "(5, 5) (5, 5)", "10 10"], 0, "x is an int; y is a tuple, so * repeats it.",
            whys={1: "(5) is just 5.", 2: "Repeating a tuple doubles its items."}, topic="Creating tuples"),
        output('''
            people = [("Ana", 3), ("Ben", 5)]
            for name, n in people:
                print(name * n)
        ''', ["AnaAnaAna\nBenBenBenBenBen", "Ana 3\nBen 5", "An error"], 0, "Each tuple is unpacked, then the name repeated.",
            whys={1: "name * n repeats the string.", 2: "Unpacking pairs in a loop is valid."}, topic="Tuples as records"),
        choice("Which line raises an error?", ["t[0] = 1", "t = (1, 2)", "x, y = t", "print(len(t))"], 0,
               "Tuples can't be changed.",
               whys={1: "Creating is fine.", 2: "Unpacking two items is fine.", 3: "len works."}, topic="Immutability"),
        error('''
            date = (18, 12, 2026)
            day, month = date
            print(day)
        ''', 1, "Two names can't unpack three items.", raises="ValueError", topic="Unpacking"),
        blanks("Complete the code so it swaps and prints `2 1`.", '''
            a = 1
            b = 2
            a, b = ___, ___
            print(a, b)
        ''', ["b", "a", "1", "2"], ["b", "a"], "Pack b, a and unpack into a, b.", expect="2 1", topic="Unpacking"),
        match([["(1, 2)", "A tuple of two items"], ["(1,)", "A tuple of one item"], ["(1)", "Just the number 1"], ["[1, 2]", "A list"]],
              prompt="Match each expression to what it is.", topic="Creating tuples"),
        arrange("Arrange the lines so the program prints `3 4`.", ["point = (3, 4)", "x, y = point", "print(x, y)"],
                "Make, unpack, print.", expect="3 4", topic="Unpacking"),
        write("Create the tuple `(\"Ana\", 14)`, unpack it into `name` and `age`, and print `Ana 14`.", "Ana 14", '''
            person = ("Ana", 14)
            name, age = person
            print(name, age)
        ''', 'person = ("Ana", 14)\nname, age = person\nprint(name, age)', topic="Unpacking"),
    ],
    tasks=[
        task("easy", "Make a tuple", "Create a tuple of the three primary colours and print it and its length:\n\n```\n('red', 'yellow', 'blue')\n3\n```",
             requirements=["Use a tuple."], constraints=TUP, starter="",
             solution='primary = ("red", "yellow", "blue")\nprint(primary)\nprint(len(primary))', out="('red', 'yellow', 'blue')\n3", tests=[T("tuple", HAS_TUPLE, True, hidden=True)], hints=["Round brackets.", "len()"]),
        task("easy", "Unpack a point", "Unpack `point` into `x` and `y` and print them:\n\n```\nx: 7\ny: -2\n```",
             requirements=["Use unpacking."], constraints=TUP, starter="point = (7, -2)\n",
             solution='point = (7, -2)\nx, y = point\nprint("x:", x)\nprint("y:", y)', out="x: 7\ny: -2", tests=[T("unpack", "'x, y' in _SOURCE", True, hidden=True)], hints=["x, y = point", "One name per item."]),
        task("easy", "One-item tuple", "Create a one-item tuple holding `\"solo\"` and print it and its type:\n\n```\n('solo',)\n<class 'tuple'>\n```",
             requirements=["Remember the comma."], constraints=TUP, starter="",
             solution='t = ("solo",)\nprint(t)\nprint(type(t))', out="('solo',)\n<class 'tuple'>", hints=["(\"solo\",)", "type(t)"]),
        task("easy", "Swap", "Swap `left` and `right` in one line and print them:\n\n```\nleft: R\nright: L\n```",
             requirements=["No temporary variable."], constraints=TUP, starter='left = "L"\nright = "R"\n',
             solution='left = "L"\nright = "R"\nleft, right = right, left\nprint("left:", left)\nprint("right:", right)', out="left: R\nright: L", tests=[T("no temp", "set(_assigned()) == {'left', 'right'}", True, hidden=True)], hints=["a, b = b, a", "The right side is packed first."]),
        task("easy", "Date parts", "Print the date as day/month/year with two-digit day and month:\n\n```\n05/03/2027\n```",
             requirements=["Unpack the tuple."], constraints=TUP, starter="date = (5, 3, 2027)\n",
             solution='date = (5, 3, 2027)\nday, month, year = date\nprint(f"{day:02}/{month:02}/{year}")', out="05/03/2027", hints=["day, month, year = date", ":02"]),
        task("intermediate", "Distance between points", "Ask for two points as `x y` and print the distance between them (2 decimals):\n\n```\nPoint A: 1 2\nPoint B: 4 6\nDistance: 5.00\n```",
             requirements=["Store each point as a tuple, then unpack."], constraints=TUP + INP, starter="", stdin="1 2\n4 6\n",
             solution='ax, ay = input("Point A: ").split()\nbx, by = input("Point B: ").split()\na = (float(ax), float(ay))\nb = (float(bx), float(by))\nx1, y1 = a\nx2, y2 = b\nd = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5\nprint(f"Distance: {d:.2f}")', out="Point A: 1 2\nPoint B: 4 6\nDistance: 5.00", sample_lines=2,
             tests=[T("same", "run_program('0 0\\n0 0\\n')", "Point A: 0 0\nPoint B: 0 0\nDistance: 0.00", hidden=True), T("tuple", HAS_TUPLE, True, hidden=True)], hints=["x, y = text.split()", "Pythagoras."]),
        task("intermediate", "Records table", "Print each person's name and age from the list of tuples, then the average age:\n\n```\nAna: 14\nBen: 15\nCy: 13\nAverage age: 14.0\n```",
             requirements=["Unpack in the for loop."], constraints=TUP, starter='PEOPLE = [("Ana", 14), ("Ben", 15), ("Cy", 13)]\n',
             solution='PEOPLE = [("Ana", 14), ("Ben", 15), ("Cy", 13)]\ntotal = 0\nfor name, age in PEOPLE:\n    print(f"{name}: {age}")\n    total += age\nprint("Average age:", total / len(PEOPLE))', out="Ana: 14\nBen: 15\nCy: 13\nAverage age: 14.0", tests=[T("unpack in loop", "'for name, age' in _SOURCE", True, hidden=True)], hints=["for name, age in PEOPLE:", "Add the ages."]),
        task("intermediate", "RGB to hex", "Convert the RGB tuple to a hex colour code, upper-case, two digits each, using `:02X`:\n\n```\n#FF8000\n```",
             requirements=["Unpack the tuple."], constraints=TUP, starter="colour = (255, 128, 0)\n",
             solution='colour = (255, 128, 0)\nr, g, b = colour\nprint(f"#{r:02X}{g:02X}{b:02X}")', out="#FF8000", hints=["r, g, b = colour", "f\"{r:02X}\""]),
        task("intermediate", "Change a tuple", "Tuples can't change, so build a new tuple with the year updated to 2028 and print both:\n\n```\nOld: ('Concert', 2027)\nNew: ('Concert', 2028)\n```",
             requirements=["Build a new tuple; don't convert to a list."], constraints=TUP, starter='event = ("Concert", 2027)\n',
             solution='event = ("Concert", 2027)\nnew_event = (event[0], 2028)\nprint("Old:", event)\nprint("New:", new_event)', out="Old: ('Concert', 2027)\nNew: ('Concert', 2028)", tests=[T("no list", "_calls('list') == 0", True, hidden=True)], hints=["Keep event[0].", "(event[0], 2028)"]),
        task("intermediate", "Min and max together", "Read numbers and store the lowest and highest in one tuple called `bounds`, then print it and unpack it:\n\n```\nNumbers: 8 3 12 5\nBounds: (3, 12)\nRange: 9\n```",
             requirements=["Create the tuple bounds."], constraints=TUP + INP, starter="", stdin="8 3 12 5\n",
             solution='nums = []\nfor part in input("Numbers: ").split():\n    nums.append(int(part))\nbounds = (min(nums), max(nums))\nlow, high = bounds\nprint("Bounds:", bounds)\nprint("Range:", high - low)', out="Numbers: 8 3 12 5\nBounds: (3, 12)\nRange: 9",
             tests=[T("one", "run_program('4\\n')", "Numbers: 4\nBounds: (4, 4)\nRange: 0", hidden=True)], hints=["bounds = (min(nums), max(nums))", "low, high = bounds"]),
        task("advanced", "Top scorer", "From the list of (name, score) tuples, find the top scorer with a loop (first one wins ties):\n\n```\nTop scorer: Ben with 92\n```",
             requirements=["No max() with key."], constraints=TUP, starter='RESULTS = [("Ana", 85), ("Ben", 92), ("Cy", 78), ("Dee", 92)]\n',
             solution='RESULTS = [("Ana", 85), ("Ben", 92), ("Cy", 78), ("Dee", 92)]\nbest_name, best_score = RESULTS[0]\nfor name, score in RESULTS:\n    if score > best_score:\n        best_name, best_score = name, score\nprint("Top scorer:", best_name, "with", best_score)', out="Top scorer: Ben with 92", tests=[T("no max", "_calls('max')", 0, hidden=True)], hints=["Start with the first tuple.", "> keeps the first on ties."]),
        task("advanced", "Read records", "Read `name,age` lines until `done` into a list of tuples, then print the list and the youngest person:\n\n```\nPerson: Ana,14\nPerson: Ben,12\nPerson: done\n[('Ana', 14), ('Ben', 12)]\nYoungest: Ben\n```",
             requirements=["Store (name, int age) tuples."], constraints=TUP + INP, starter="", stdin="Ana,14\nBen,12\ndone\n",
             solution='people = []\nwhile True:\n    line = input("Person: ")\n    if line == "done":\n        break\n    name, age = line.split(",")\n    people.append((name, int(age)))\nprint(people)\nyoung_name, young_age = people[0]\nfor name, age in people:\n    if age < young_age:\n        young_name, young_age = name, age\nprint("Youngest:", young_name)',
             out="Person: Ana,14\nPerson: Ben,12\nPerson: done\n[('Ana', 14), ('Ben', 12)]\nYoungest: Ben", sample_lines=2,
             tests=[T("one", "run_program('Cy,9\\ndone\\n')", "Person: Cy,9\nPerson: done\n[('Cy', 9)]\nYoungest: Cy", hidden=True)], hints=["name, age = line.split(\",\")", "append((name, int(age)))"]),
        task("advanced", "Head and tail", "Use star unpacking to split the tuple into its first item, middle items and last item:\n\n```\nFirst: 1\nMiddle: [2, 3, 4]\nLast: 5\n```",
             requirements=["One unpacking line with *."], constraints=TUP, starter="t = (1, 2, 3, 4, 5)\n",
             solution='t = (1, 2, 3, 4, 5)\nfirst, *middle, last = t\nprint("First:", first)\nprint("Middle:", middle)\nprint("Last:", last)', out="First: 1\nMiddle: [2, 3, 4]\nLast: 5", tests=[T("star", "'*' in _SOURCE", True, hidden=True)], hints=["*name collects the rest into a list.", "first, *middle, last = t"]),
        task("debugging", "Fix: not a tuple", "`type(sizes)` should be tuple but prints str. Fix it:\n\n```\n<class 'tuple'>\n```",
             requirements=["Keep one item."], constraints=TUP, starter='sizes = ("large")\nprint(type(sizes))\n',
             solution='sizes = ("large",)\nprint(type(sizes))', out="<class 'tuple'>", hints=["Brackets alone don't make a tuple.", "Add a trailing comma."]),
        task("debugging", "Fix: changing a tuple", "This raises a TypeError. Fix it by building a new tuple with x moved to 10:\n\n```\n(10, 4)\n```",
             requirements=["Keep position a tuple."], constraints=TUP, starter="position = (3, 4)\nposition[0] = 10\nprint(position)\n",
             solution="position = (3, 4)\nposition = (10, position[1])\nprint(position)", out="(10, 4)", hints=["Tuples can't change.", "Assign a new tuple."]),
        task("real-world", "Delivery route", "A route is a list of (stop, minutes) tuples. Print each stop with its arrival time from the start (in minutes), then the total time:\n\n```\nDepot at 0 min\nBakery at 12 min\nSchool at 20 min\nOffice at 35 min\nTotal: 35 min\n```",
             requirements=["Unpack in the loop."], constraints=TUP, starter='ROUTE = [("Depot", 0), ("Bakery", 12), ("School", 8), ("Office", 15)]\n',
             solution='ROUTE = [("Depot", 0), ("Bakery", 12), ("School", 8), ("Office", 15)]\ntime = 0\nfor stop, minutes in ROUTE:\n    time += minutes\n    print(f"{stop} at {time} min")\nprint(f"Total: {time} min")', out="Depot at 0 min\nBakery at 12 min\nSchool at 20 min\nOffice at 35 min\nTotal: 35 min",
             tests=[T("unpack", "'for stop, minutes' in _SOURCE", True, hidden=True)], hints=["Keep a running time.", "for stop, minutes in ROUTE:"]),
    ],
    challenge=challenge("Intermediate", "Closest to the origin",
        "Read points as `x,y` separated by spaces into a list of tuples and print the one closest to (0, 0) (first wins ties):\n\n```\nPoints: 3,4 1,1 -2,0\nClosest: (1, 1)\n```",
        requirements=["Use tuples and unpacking."], constraints=TUP + INP, starter="", stdin="3,4 1,1 -2,0\n",
        solution='points = []\nfor part in input("Points: ").split():\n    x, y = part.split(",")\n    points.append((int(x), int(y)))\nbest = points[0]\nfor p in points:\n    x, y = p\n    bx, by = best\n    if x * x + y * y < bx * bx + by * by:\n        best = p\nprint("Closest:", best)',
        out="Points: 3,4 1,1 -2,0\nClosest: (1, 1)",
        tests=[T("tie", "run_program('1,0 0,1\\n')", "Points: 1,0 0,1\nClosest: (1, 0)", hidden=True)],
        hints=["Compare x*x + y*y.", "Keep the best tuple."]),
)

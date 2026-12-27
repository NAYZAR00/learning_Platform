"""Module 08, lessons 5-6: Indexing and Slicing."""
from lib import *

IDX = ["Use what you know so far plus indexing.",
       "Spelling, spaces and capital letters in the output must match exactly."]
SLC = ["Use what you know so far plus slicing.",
       "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]
HAS_SLICE = "_has('Slice')"
NO_SLICE = "not _has('Slice')"

L5 = lesson(
    title="Indexing",
    minutes=35,
    objectives=[
        "Read items of lists, tuples and strings by positive index.",
        "Use negative indexes to count from the end.",
        "Change list items and dictionary values through an index or key.",
        "Find positions with `index()` and avoid `IndexError`.",
        "Use `enumerate()` to loop with positions.",
    ],
    intro=P("""
        You've already used `x[0]` and `x[-1]`. Indexing is how every sequence in Python, strings, lists and tuples, gives you one item, and how dictionaries give you one value.

        This lesson pulls the rules together, so positions never trip you up.
    """),
    definition=P("""
        An **index** is the position of an item in a sequence, counted from **0**. Negative indexes count from the end, so `-1` is the last item:

        ```
        index:     0    1    2    3
        word  =   "P"  "y"  "t"  "h"
        negative: -4   -3   -2   -1
        ```

        `seq[i]` reads one item. For dictionaries, the "index" is the key: `d["name"]`.
    """),
    why=P("""
        - **Direct access**: get the third item without looping.
        - **Changing data**: `scores[2] = 90` fixes one entry.
        - **Working with pairs**: compare `x[i]` with `x[i + 1]`.
        - **Text**: the first letter, the last digit, the middle character.
    """),
    how=P("""
        For a sequence of length `n`, valid indexes are `0` to `n - 1` and `-n` to `-1`. Anything else raises `IndexError`.

        Strings and tuples are read-only: `word[0] = "J"` is a `TypeError`. Lists can be changed by index.

        `seq.index(x)` returns the position of the first `x` (a `ValueError` if missing). `enumerate(seq)` gives `(index, item)` pairs in a loop.
    """),
    syntax=dict(
        code=D('''
            word = "Python"
            print(word[0], word[-1])      # P n
            nums = [10, 20, 30]
            nums[-1] = 99                 # lists can change
            print(nums.index(20))         # 1
            for i, n in enumerate(nums):
                print(i, n)
        '''),
        notes=[
            "Square brackets with a whole number.",
            "-1 is the last item.",
            "`index()` finds a position.",
            "`enumerate()` gives positions and items together.",
        ],
    ),
    explanation=[
        dict(heading="Positive indexes", body=P("""
            The first item is at 0, so the item at index `i` is the `(i + 1)`th item. The last positive index is `len(seq) - 1`.

            ```
            days = ["Mon", "Tue", "Wed"]
            print(days[2])                # Wed
            print(days[len(days) - 1])    # Wed
            ```
        """)),
        dict(heading="Negative indexes", body=P("""
            `seq[-1]` is the last item, `seq[-2]` the one before. `seq[-k]` is the same as `seq[len(seq) - k]`.

            Negative indexes are the clean way to get "the last few" items.
        """)),
        dict(heading="Changing by index", body=P("""
            ```
            scores = [70, 80, 90]
            scores[0] = 75            # lists: fine
            word = "cat"
            word = "b" + word[1:]     # strings: build a new one (slicing, next lesson)
            ```

            Dictionaries use keys the same way: `ages["Ana"] = 15`.
        """)),
        dict(heading="Finding positions", body=P("""
            ```
            names = ["Ana", "Ben", "Cy", "Ben"]
            print(names.index("Ben"))     # 1, the first one
            print("Zed" in names)         # check first to avoid ValueError
            ```

            Strings have `find()`, which returns -1 instead of failing: `"hello".find("z")` is `-1`.
        """)),
        dict(heading="enumerate()", body=P("""
            ```
            for i, name in enumerate(names):
                print(i, name)
            for n, name in enumerate(names, start=1):
                print(f"{n}. {name}")
            ```

            It replaces `for i in range(len(names)):` when you need both.
        """)),
    ],
    examples=[
        example("Both ends", '''
            word = "keyboard"
            print(word[0], word[-1])
            print(word[2], word[-3])
            print(len(word) - 1, "is the last index")
        ''', "k d\ny a\n7 is the last index", [
            "Eight letters.",
            "First and last.",
            "Third and third from the end.",
            "Indexes run 0 to 7.",
        ]),
        example("Fix one score", '''
            scores = [72, 0, 91]
            scores[1] = 85
            scores[-1] += 2
            print(scores)
        ''', "[72, 85, 93]", [
            "A mistake at index 1.",
            "Replace it.",
            "Change the last one.",
            "The updated list.",
        ]),
        example("Numbered list", '''
            tasks = ["wash up", "homework", "walk dog"]
            for n, task in enumerate(tasks, start=1):
                print(f"{n}. {task}")
        ''', "1. wash up\n2. homework\n3. walk dog", [
            "Three tasks.",
            "Count from 1.",
            "Number and item.",
        ]),
        example("Where is it?", '''
            names = ["Ana", "Ben", "Cy"]
            who = input("Name: ")
            if who in names:
                print(who, "is at index", names.index(who))
            else:
                print(who, "is not here")
        ''', "Name: Cy\nCy is at index 2", [
            "A list to search.",
            "What to find.",
            "Check first...",
            "...then index() is safe.",
            "",
            "Missing names handled.",
        ], stdin="Cy\n"),
        example("Neighbours", '''
            temps = [12, 15, 11, 18]
            for i in range(len(temps) - 1):
                change = temps[i + 1] - temps[i]
                print(f"Day {i + 1} to {i + 2}: {change:+}")
        ''', "Day 1 to 2: +3\nDay 2 to 3: -4\nDay 3 to 4: +7", [
            "Four readings.",
            "Stop one early so i + 1 exists.",
            "Next minus this.",
            ":+ shows the sign.",
        ]),
    ],
    applications=[
        dict(title="Initials", body="`first[0] + last[0]`."),
        dict(title="Latest reading", body="`readings[-1]` from a sensor log."),
        dict(title="Board games", body="`board[row][col]` (lesson 8)."),
        dict(title="Changes over time", body="Compare item i with item i + 1."),
    ],
    comparison=dict(
        title="Indexing different types",
        intro="Same brackets, different rules.",
        columns=["Type", "Read `x[0]`", "Change `x[0] = ...`", "Index is"],
        rows=[
            ["str", "yes", "no", "position"],
            ["list", "yes", "yes", "position"],
            ["tuple", "yes", "no", "position"],
            ["dict", "only if 0 is a key", "yes", "key"],
            ["set", "no", "no", "not supported"],
        ],
    ),
    mistakes=[
        mistake("Off by one", '''
            items = [1, 2, 3]
            print(items[len(items)])
        ''', '''
            items = [1, 2, 3]
            print(items[len(items) - 1])
        ''', "The last index is len - 1."),
        mistake("Changing a string", '''
            word = "cat"
            word[0] = "b"
        ''', '''
            word = "cat"
            word = "b" + word[1:]
        ''', "Strings are immutable: TypeError."),
        mistake("index() of a missing item", '''
            pos = names.index("Zed")     # ValueError
        ''', '''
            if "Zed" in names:
                pos = names.index("Zed")
        ''', "Check with in first."),
        mistake("Looking past the end in pairs", '''
            for i in range(len(x)):
                print(x[i + 1] - x[i])
        ''', '''
            for i in range(len(x) - 1):
                print(x[i + 1] - x[i])
        ''', "On the last item, i + 1 doesn't exist."),
    ],
    best=[
        "Use `-1` rather than `len(x) - 1`.",
        "Check with `in` before `index()`.",
        "Use `enumerate()` when you need positions.",
        "Stop one early when comparing neighbours.",
        "Remember strings and tuples can't be changed by index.",
    ],
    summary=[
        "Indexes start at 0; negative indexes count from the end.",
        "Valid indexes: 0 to len - 1, or -len to -1.",
        "Lists change by index; strings and tuples don't.",
        "`index()` finds the first position; `find()` on strings returns -1 if missing.",
        "`enumerate()` loops with positions.",
    ],
    quiz=[
        output('''
            word = "planet"
            print(word[1] + word[-2])
        ''', ["le", "pt", "ae"], 0, "Index 1 is l; -2 is e.",
            whys={1: "Index 1 is the second letter.", 2: "-2 is the second from the end."}, topic="Negative indexes"),
        output('''
            x = [5, 6, 7, 8]
            print(x[len(x) - 2])
        ''', ["7", "6", "8"], 0, "len is 4, so index 2.",
            whys={1: "Index 2 is the third item.", 2: "That would be index 3."}, topic="Positive indexes"),
        output('''
            nums = [1, 2, 3]
            nums[-1] = nums[0] * 10
            print(nums)
        ''', ["[1, 2, 10]", "[10, 2, 3]", "[1, 2, 3, 10]"], 0, "The last item becomes 10.",
            whys={1: "-1 is the last, not the first.", 2: "Assignment replaces; it doesn't add."}, topic="Changing by index"),
        output('''
            for i, ch in enumerate("ab", start=1):
                print(i, ch)
        ''', ["1 a\n2 b", "0 a\n1 b", "a 1\nb 2"], 0, "Counting starts at 1.",
            whys={1: "start=1 shifts the numbers.", 2: "The index comes first."}, topic="enumerate()"),
        choice("What does `[\"a\", \"b\", \"a\"].index(\"a\")` return?", ["0", "2", "[0, 2]", "1"], 0,
               "index returns the first position.",
               whys={1: "That's the last one.", 2: "It returns one number.", 3: "b is at 1."}, topic="Finding positions"),
        error('''
            word = "cat"
            print(word[0])
            word[0] = "b"
        ''', 2, "Strings can't be changed by index.", raises="TypeError", topic="Changing by index"),
        blanks("Complete the code so it prints the first and last item.", '''
            pets = ["cat", "dog", "fish"]
            print(pets[___], pets[___])
        ''', ["0", "-1", "1", "3"], ["0", "-1"], "First is 0, last is -1.", expect="cat fish", topic="Negative indexes"),
        match([['"hello"[0]', "h"], ['"hello"[-1]', "o"], ['"hello"[1]', "e"], ['"hello".find("z")', "-1"]],
              prompt="Match each expression to its value.", topic="Finding positions"),
        arrange("Arrange the lines so the program prints `0 x` then `1 y`.", ['letters = ["x", "y"]', "for i, ch in enumerate(letters):", "    print(i, ch)"],
                "List, loop with enumerate, print.", expect="0 x\n1 y", topic="enumerate()"),
        write('Print the second and the second-last letters of `"python"` joined together.', "yo", '''
            word = "python"
            print(word[1] + word[-2])
        ''', 'word = "python"\nprint(word[1] + word[-2])', topic="Negative indexes"),
    ],
    tasks=[
        task("easy", "Initials", "Ask for a first and last name and print the initials:\n\n```\nFirst name: ada\nLast name: lovelace\nInitials: A.L.\n```",
             requirements=["Use [0]."], constraints=IDX + INP, starter="", stdin="ada\nlovelace\n",
             solution='first = input("First name: ")\nlast = input("Last name: ")\nprint(f"Initials: {first[0].upper()}.{last[0].upper()}.")', out="First name: ada\nLast name: lovelace\nInitials: A.L.", sample_lines=2,
             tests=[T("other", "run_program('Grace\\nHopper\\n')", "First name: Grace\nLast name: Hopper\nInitials: G.H.", hidden=True)], hints=["first[0]", ".upper()"]),
        task("easy", "Last two", "Print the last and second-last items using negative indexes:\n\n```\nLast: Fri\nBefore that: Thu\n```",
             requirements=["Use negative indexes."], constraints=IDX, starter='DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]\n',
             solution='DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]\nprint("Last:", DAYS[-1])\nprint("Before that:", DAYS[-2])', out="Last: Fri\nBefore that: Thu", tests=[T("negative", "'[-1]' in _SOURCE and '[-2]' in _SOURCE", True, hidden=True)], hints=["DAYS[-1]", "DAYS[-2]"]),
        task("easy", "Middle letter", "Ask for a word with an odd number of letters and print its middle letter:\n\n```\nWord: kayak\nMiddle: y\n```",
             requirements=["Use len() // 2."], constraints=IDX + INP, starter="", stdin="kayak\n",
             solution='word = input("Word: ")\nprint("Middle:", word[len(word) // 2])', out="Word: kayak\nMiddle: y",
             tests=[T("one", "run_program('a\\n')", "Word: a\nMiddle: a", hidden=True)], hints=["len(word) // 2", "word[...]"]),
        task("easy", "Swap ends", "Swap the first and last items of the list in place and print it:\n\n```\n[5, 2, 3, 4, 1]\n```",
             requirements=["Use indexes 0 and -1."], constraints=IDX, starter="nums = [1, 2, 3, 4, 5]\n",
             solution="nums = [1, 2, 3, 4, 5]\nnums[0], nums[-1] = nums[-1], nums[0]\nprint(nums)", out="[5, 2, 3, 4, 1]", hints=["a, b = b, a works with indexes.", "nums[0], nums[-1] = nums[-1], nums[0]"]),
        task("easy", "Numbered menu", "Print the menu numbered from 1 with `enumerate`:\n\n```\n1. Soup\n2. Pasta\n3. Salad\n```",
             requirements=["Use enumerate(..., start=1)."], constraints=IDX, starter='MENU = ["Soup", "Pasta", "Salad"]\n',
             solution='MENU = ["Soup", "Pasta", "Salad"]\nfor n, dish in enumerate(MENU, start=1):\n    print(f"{n}. {dish}")', out="1. Soup\n2. Pasta\n3. Salad", tests=[T("enumerate", "_calls('enumerate') >= 1", True, hidden=True)], hints=["enumerate(MENU, start=1)", "f\"{n}. {dish}\""]),
        task("intermediate", "Pick by number", "Show the menu numbered from 1, ask for a number, and print the chosen dish. Numbers out of range print `No such dish`:\n\n```\n1. Soup\n2. Pasta\n3. Salad\nChoice: 2\nYou chose Pasta\n```",
             requirements=["Convert the number to an index."], constraints=IDX + INP, starter='MENU = ["Soup", "Pasta", "Salad"]\n', stdin="2\n",
             solution='MENU = ["Soup", "Pasta", "Salad"]\nfor n, dish in enumerate(MENU, start=1):\n    print(f"{n}. {dish}")\nchoice = int(input("Choice: "))\nif 1 <= choice <= len(MENU):\n    print("You chose", MENU[choice - 1])\nelse:\n    print("No such dish")', out="1. Soup\n2. Pasta\n3. Salad\nChoice: 2\nYou chose Pasta", sample_lines=3,
             tests=[T("zero", "run_program('0\\n').split(chr(10))[-1]", "No such dish", hidden=True), T("four", "run_program('4\\n').split(chr(10))[-1]", "No such dish", hidden=True), T("last", "run_program('3\\n').split(chr(10))[-1]", "You chose Salad", hidden=True)], hints=["Index is choice - 1.", "Check 1 <= choice <= len(MENU)."]),
        task("intermediate", "Find the position", "Ask for a colour and print its position counted from 1, or `Not found`:\n\n```\nColour: green\ngreen is number 4\n```",
             requirements=["Use in and index()."], constraints=IDX + INP, starter='RAINBOW = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]\n', stdin="green\n",
             solution='RAINBOW = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]\ncolour = input("Colour: ").lower()\nif colour in RAINBOW:\n    print(colour, "is number", RAINBOW.index(colour) + 1)\nelse:\n    print("Not found")', out="Colour: green\ngreen is number 4",
             tests=[T("missing", "run_program('pink\\n')", "Colour: pink\nNot found", hidden=True)], hints=["RAINBOW.index(colour)", "Add 1."]),
        task("intermediate", "Daily changes", "Print the change between each pair of neighbouring readings, then the biggest rise:\n\n```\n+3\n-4\n+7\nBiggest rise: 7\n```",
             requirements=["Loop with range(len(x) - 1)."], constraints=IDX, starter="READINGS = [12, 15, 11, 18]\n",
             solution='READINGS = [12, 15, 11, 18]\nbiggest = None\nfor i in range(len(READINGS) - 1):\n    change = READINGS[i + 1] - READINGS[i]\n    print(f"{change:+}")\n    if biggest is None or change > biggest:\n        biggest = change\nprint("Biggest rise:", biggest)', out="+3\n-4\n+7\nBiggest rise: 7", hints=["READINGS[i + 1] - READINGS[i]", ":+ shows the sign."]),
        task("intermediate", "Palindrome check", "Check whether a word reads the same backwards by comparing `word[i]` with `word[-1 - i]` (no slicing or reversed):\n\n```\nWord: Level\nLevel is a palindrome\n```",
             requirements=["Ignore case; use indexes only."], constraints=IDX + INP, starter="", stdin="Level\n",
             solution='word = input("Word: ")\nw = word.lower()\nsame = True\nfor i in range(len(w) // 2):\n    if w[i] != w[-1 - i]:\n        same = False\n        break\nif same:\n    print(word, "is a palindrome")\nelse:\n    print(word, "is not a palindrome")', out="Word: Level\nLevel is a palindrome",
             tests=[T("not", "run_program('python\\n')", "Word: python\npython is not a palindrome", hidden=True), T("no slicing", NO_SLICE + " and _calls('reversed') == 0", True, hidden=True)], hints=["Compare w[i] and w[-1 - i].", "Only half the word needs checking."]),
        task("intermediate", "Every other", "Print the items at even indexes (0, 2, 4...) on one line, using `enumerate` and `%` (no slicing):\n\n```\na c e g\n```",
             requirements=["No slicing."], constraints=IDX, starter='LETTERS = ["a", "b", "c", "d", "e", "f", "g"]\n',
             solution='LETTERS = ["a", "b", "c", "d", "e", "f", "g"]\npicked = []\nfor i, ch in enumerate(LETTERS):\n    if i % 2 == 0:\n        picked.append(ch)\nprint(" ".join(picked))', out="a c e g", tests=[T("no slicing", NO_SLICE, True, hidden=True)], hints=["i % 2 == 0", "\" \".join(picked)"]),
        task("advanced", "All positions", "Ask for a letter and print every index where it appears in the word, or `None`:\n\n```\nWord: banana\nLetter: a\nPositions: [1, 3, 5]\n```",
             requirements=["Use enumerate."], constraints=IDX + INP, starter="", stdin="banana\na\n",
             solution='word = input("Word: ")\nletter = input("Letter: ")\npositions = []\nfor i, ch in enumerate(word):\n    if ch == letter:\n        positions.append(i)\nif positions:\n    print("Positions:", positions)\nelse:\n    print("None")', out="Word: banana\nLetter: a\nPositions: [1, 3, 5]", sample_lines=2,
             tests=[T("none", "run_program('kiwi\\nz\\n')", "Word: kiwi\nLetter: z\nNone", hidden=True)], hints=["enumerate(word)", "Collect i when ch matches."]),
        task("advanced", "Rotate by one", "Move every item one place to the right in place (the last becomes first), using indexes and a loop going backwards (no slicing, insert or pop):\n\n```\n[5, 1, 2, 3, 4]\n```",
             requirements=["Save the last item first."], constraints=IDX, starter="nums = [1, 2, 3, 4, 5]\n",
             solution="nums = [1, 2, 3, 4, 5]\nlast = nums[-1]\nfor i in range(len(nums) - 1, 0, -1):\n    nums[i] = nums[i - 1]\nnums[0] = last\nprint(nums)", out="[5, 1, 2, 3, 4]", tests=[T("rules", NO_SLICE + " and _calls('insert') + _calls('pop') == 0", True, hidden=True)], hints=["last = nums[-1]", "Copy from the end backwards."]),
        task("advanced", "Check digit", "A code's last digit is a check digit: the sum of the other digits modulo 10. Say whether the code is valid:\n\n```\nCode: 12345\nCheck digit should be 0\nInvalid\n```",
             requirements=["Use [-1] and indexes for the others."], constraints=IDX + INP, starter="", stdin="12345\n",
             solution='code = input("Code: ")\ntotal = 0\nfor i in range(len(code) - 1):\n    total += int(code[i])\nexpected = total % 10\nprint("Check digit should be", expected)\nif int(code[-1]) == expected:\n    print("Valid")\nelse:\n    print("Invalid")', out="Code: 12345\nCheck digit should be 0\nInvalid",
             tests=[T("valid", "run_program('12340\\n')", "Code: 12340\nCheck digit should be 0\nValid", hidden=True), T("valid2", "run_program('5552\\n')", "Code: 5552\nCheck digit should be 5\nInvalid", hidden=True)], hints=["Sum all but the last.", "code[-1] is the check digit."]),
        task("debugging", "Fix: past the end", "This comparison of neighbours crashes. Fix it:\n\n```\n1\n2\n3\n```",
             requirements=["Keep the indexes."], constraints=IDX, starter="nums = [1, 2, 4, 7]\nfor i in range(len(nums)):\n    print(nums[i + 1] - nums[i])\n",
             solution="nums = [1, 2, 4, 7]\nfor i in range(len(nums) - 1):\n    print(nums[i + 1] - nums[i])", out="1\n2\n3", hints=["On the last i, i + 1 is too big.", "range(len(nums) - 1)"]),
        task("debugging", "Fix: changing a string", "This raises a TypeError. Build a new string instead so it prints `Bat`:\n\n```\nBat\n```",
             requirements=["Keep word[1] and word[2]."], constraints=IDX, starter='word = "Cat"\nword[0] = "B"\nprint(word)\n',
             solution='word = "Cat"\nword = "B" + word[1] + word[2]\nprint(word)', out="Bat", hints=["Strings can't change.", "\"B\" + word[1] + word[2]"]),
        task("real-world", "Seat booking", "Seats are a list of `\"free\"`/`\"taken\"`. Read seat numbers (from 1) until `done`: book free seats, refuse taken ones with `Seat N is taken`, and refuse bad numbers with `No seat N`. Finally print the seats:\n\n```\nSeat: 2\nBooked seat 2\nSeat: 2\nSeat 2 is taken\nSeat: 9\nNo seat 9\nSeat: done\n['free', 'taken', 'taken', 'free']\n```",
             requirements=["Convert seat numbers to indexes."], constraints=IDX + INP, starter='seats = ["free", "free", "taken", "free"]\n', stdin="2\n2\n9\ndone\n",
             solution='seats = ["free", "free", "taken", "free"]\nwhile True:\n    text = input("Seat: ")\n    if text == "done":\n        break\n    n = int(text)\n    if not 1 <= n <= len(seats):\n        print("No seat", n)\n    elif seats[n - 1] == "taken":\n        print(f"Seat {n} is taken")\n    else:\n        seats[n - 1] = "taken"\n        print("Booked seat", n)\nprint(seats)',
             out="Seat: 2\nBooked seat 2\nSeat: 2\nSeat 2 is taken\nSeat: 9\nNo seat 9\nSeat: done\n['free', 'taken', 'taken', 'free']", sample_lines=2,
             tests=[T("zero", "run_program('0\\ndone\\n')", "Seat: 0\nNo seat 0\nSeat: done\n['free', 'free', 'taken', 'free']", hidden=True)], hints=["Index is n - 1.", "Check the range before indexing."]),
    ],
    challenge=challenge("Intermediate", "Longest run",
        "Find the longest run of the same item in a row by comparing each item with the one before:\n\n```\nItems: a a b b b a c c\nLongest run: b x 3\n```",
        requirements=["Use indexes; first run wins ties."], constraints=IDX + INP, starter="", stdin="a a b b b a c c\n",
        solution='items = input("Items: ").split()\nbest_item, best_len = items[0], 1\nrun = 1\nfor i in range(1, len(items)):\n    if items[i] == items[i - 1]:\n        run += 1\n    else:\n        run = 1\n    if run > best_len:\n        best_item, best_len = items[i], run\nprint(f"Longest run: {best_item} x {best_len}")',
        out="Items: a a b b b a c c\nLongest run: b x 3",
        tests=[T("single", "run_program('z\\n')", "Items: z\nLongest run: z x 1", hidden=True), T("tie", "run_program('x x y y\\n')", "Items: x x y y\nLongest run: x x 2", hidden=True)],
        hints=["Compare items[i] with items[i - 1].", "Reset run to 1 when it changes."]),
)

L6 = lesson(
    title="Slicing",
    minutes=40,
    objectives=[
        "Take part of a sequence with `[start:stop]`.",
        "Leave out start or stop to go to the ends.",
        "Use a step, including `[::-1]` to reverse.",
        "Copy a list with `[:]`.",
        "Replace part of a list with slice assignment.",
    ],
    intro=P("""
        Indexing gives you one item. Often you want a **piece**: the first three names, the last four digits of a card, every other letter, the word backwards.

        **Slicing** gives you a whole section of a list, tuple or string in one go.
    """),
    definition=P("""
        A **slice** `seq[start:stop:step]` returns a new sequence of the items from `start` **up to but not including** `stop`, taking every `step`th item:

        ```
        letters = "abcdefg"
        letters[1:4]     # 'bcd'
        letters[:3]      # 'abc'
        letters[4:]      # 'efg'
        letters[::2]     # 'aceg'
        letters[::-1]    # 'gfedcba'
        ```

        Leaving out `start` means "from the beginning"; leaving out `stop` means "to the end"; the step defaults to 1.
    """),
    why=P("""
        - **Pieces of text**: area codes, file extensions, the first name.
        - **Top N**: `sorted(scores)[-3:]` gives the top three.
        - **Reversing**: `[::-1]` in five characters.
        - **Safe**: slices never raise IndexError; out-of-range bounds are clipped.
    """),
    how=P("""
        Think of indexes as pointing **between** items:

        ```
         | a | b | c | d | e |
         0   1   2   3   4   5
        -5  -4  -3  -2  -1
        ```

        `[1:4]` takes everything between marks 1 and 4. The length of `[a:b]` is `b - a` (when both are in range).

        A negative step walks backwards, so the start should be to the right of the stop: `x[4:1:-1]`.

        Slicing a list returns a **new list** (a shallow copy), so `x[:]` copies. Assigning to a slice of a list replaces that section: `x[1:3] = [9, 9, 9]`.
    """),
    syntax=dict(
        code=D('''
            nums = [10, 20, 30, 40, 50]
            print(nums[1:3])       # [20, 30]
            print(nums[:2])        # [10, 20]
            print(nums[-2:])       # [40, 50]
            print(nums[::-1])      # [50, 40, 30, 20, 10]
            copy = nums[:]         # a new list
        '''),
        notes=[
            "Start is included, stop is not.",
            "Leave out an end to go all the way.",
            "Negative values count from the end.",
            "A step of -1 reverses.",
        ],
    ),
    explanation=[
        dict(heading="Start and stop", body=P("""
            `seq[start:stop]` includes `start` and stops **before** `stop`. So `seq[0:3]` has 3 items, at 0, 1 and 2.

            A handy result: `seq[:n] + seq[n:]` is always the whole sequence.
        """)),
        dict(heading="Leaving out the ends", body=P("""
            - `seq[:3]` the first three
            - `seq[3:]` everything after the first three
            - `seq[-3:]` the last three
            - `seq[:-1]` everything except the last
            - `seq[:]` everything (a copy)
        """)),
        dict(heading="Steps", body=P("""
            ```
            nums = list(range(10))
            nums[::2]       # [0, 2, 4, 6, 8]
            nums[1::2]      # [1, 3, 5, 7, 9]
            nums[::-1]      # reversed
            nums[::-2]      # [9, 7, 5, 3, 1]
            ```

            A step of 0 is a `ValueError`.
        """)),
        dict(heading="Slices are safe and new", body=P("""
            Out-of-range bounds are clipped: `"abc"[1:100]` is `"bc"` and `"abc"[5:]` is `""`. No error.

            A slice is a new object. Changing `part = nums[:2]` doesn't change `nums`.
        """)),
        dict(heading="Slice assignment", body=P("""
            Only lists support it:

            ```
            nums = [1, 2, 3, 4, 5]
            nums[1:3] = [20, 30]      # [1, 20, 30, 4, 5]
            nums[:2] = []             # removes the first two
            ```

            The new section can be a different length; the list grows or shrinks.
        """)),
    ],
    examples=[
        example("Pieces of a string", '''
            phone = "07700900123"
            print(phone[:5])
            print(phone[5:])
            print("****" + phone[-4:])
        ''', "07700\n900123\n****0123", [
            "A phone number.",
            "First five characters.",
            "The rest.",
            "Hide all but the last four.",
        ]),
        example("Top three", '''
            scores = [55, 92, 71, 88, 64, 97]
            ranked = sorted(scores)
            print("Top 3:", ranked[-3:][::-1])
            print("Bottom 2:", ranked[:2])
        ''', "Top 3: [97, 92, 88]\nBottom 2: [55, 64]", [
            "Unsorted scores.",
            "Smallest to largest.",
            "Last three, reversed so the best is first.",
            "First two.",
        ]),
        example("Steps", '''
            word = "abcdefgh"
            print(word[::2])
            print(word[1::2])
            print(word[::-1])
        ''', "aceg\nbdfh\nhgfedcba", [
            "Eight letters.",
            "Even positions.",
            "Odd positions.",
            "Reversed.",
        ]),
        example("Palindrome", '''
            word = input("Word: ").lower()
            if word == word[::-1]:
                print("Palindrome")
            else:
                print("Not a palindrome")
        ''', "Word: Racecar\nPalindrome", [
            "Lower case so R matches r.",
            "Compare with its reverse.",
            "",
            "",
            "",
        ], stdin="Racecar\n"),
        example("Replace a section", '''
            plan = ["Mon", "Tue", "Wed", "Thu", "Fri"]
            plan[1:3] = ["Holiday"]
            print(plan)
            copy = plan[:]
            copy[0] = "Sun"
            print(plan[0], copy[0])
        ''', "['Mon', 'Holiday', 'Thu', 'Fri']\nMon Sun", [
            "Five days.",
            "Two items replaced by one.",
            "The list shrank.",
            "A real copy.",
            "Changing the copy...",
            "...leaves the original alone.",
        ]),
    ],
    applications=[
        dict(title="Masking", body="Show only the last four digits of a card."),
        dict(title="File names", body="Text before and after the dot."),
        dict(title="Leaderboards", body="Top N from a sorted list."),
        dict(title="Paging", body="Items 10 to 19 for page two: `items[10:20]`."),
    ],
    comparison=dict(
        title="Indexing versus slicing",
        intro="With `x = [10, 20, 30]`.",
        columns=["", "Indexing `x[1]`", "Slicing `x[1:2]`"],
        rows=[
            ["Result", "20", "[20]"],
            ["Type", "an item", "a list"],
            ["Out of range", "IndexError", "empty list, no error"],
            ["Assign to", "replaces one item", "replaces a section"],
        ],
    ),
    mistakes=[
        mistake("Expecting stop to be included", '''
            print("python"[0:2])    # 'py', not 'pyt'
        ''', '''
            print("python"[0:3])    # 'pyt'
        ''', "Stop is excluded."),
        mistake("Negative step with the wrong bounds", '''
            print("abcde"[1:4:-1])   # ''
        ''', '''
            print("abcde"[3:0:-1])   # 'dcb'
        ''', "Going backwards, start must be to the right."),
        mistake("A slice where you wanted an item", '''
            last = nums[-1:]     # [50], a list
        ''', '''
            last = nums[-1]      # 50
        ''', "A slice is always a sequence."),
        mistake("Slice assignment on a string", '''
            word = "cat"
            word[0:1] = "b"
        ''', '''
            word = "cat"
            word = "b" + word[1:]
        ''', "Strings are immutable: TypeError."),
    ],
    best=[
        "Read `[a:b]` as 'from a up to b'.",
        "Use `[-n:]` for the last n and `[:n]` for the first n.",
        "Use `[::-1]` to reverse.",
        "Use `[:]` or `.copy()` for a copy.",
        "Prefer clear slices over loops that copy items.",
    ],
    summary=[
        "`seq[start:stop:step]` gives a new sequence.",
        "Start is included, stop is excluded.",
        "Leave out ends to go to the beginning or end.",
        "`[::-1]` reverses; slices never raise IndexError.",
        "Lists allow slice assignment.",
    ],
    quiz=[
        output('''
            print("keyboard"[2:5])
        ''', ["ybo", "eyb", "yboa"], 0, "Indexes 2, 3, 4.",
            whys={1: "Index 2 is y.", 2: "Stop 5 is excluded."}, topic="Start and stop"),
        output('''
            x = [1, 2, 3, 4, 5]
            print(x[-2:], x[:-2])
        ''', ["[4, 5] [1, 2, 3]", "[4, 5] [1, 2]", "[5] [1, 2, 3]"], 0, "The last two, and all but the last two.",
            whys={1: "[:-2] keeps three items.", 2: "[-2:] has two items."}, topic="Leaving out the ends"),
        output('''
            print("abcdef"[::2], "abcdef"[::-2])
        ''', ["ace fdb", "ace eca", "bdf fdb"], 0, "Every second from the start, and from the end.",
            whys={1: "Backwards starts at f.", 2: "Forwards starts at a."}, topic="Steps"),
        output('''
            x = [1, 2, 3]
            y = x[:]
            y.append(4)
            print(len(x), len("abc"[5:]))
        ''', ["3 0", "4 0", "An error"], 0, "y is a copy; an out-of-range slice is empty.",
            whys={1: "x[:] makes a new list.", 2: "Slices don't raise IndexError."}, topic="Slices are safe and new"),
        choice("Which gives the last three items of `x`?", ["x[-3:]", "x[:-3]", "x[-3]", "x[3:]"], 0,
               "From the third-last to the end.",
               whys={1: "That's everything except the last three.", 2: "That's one item.", 3: "That's from index 3 on."}, topic="Leaving out the ends"),
        error('''
            word = "cat"
            print(word[1:])
            word[0:1] = "b"
        ''', 2, "Strings don't support slice assignment.", raises="TypeError", topic="Slice assignment"),
        blanks("Complete the code so it prints the word reversed.", '''
            word = "stressed"
            print(word[___:___:___])
        ''', ["", "", "-1", "1", "0"], ["", "", "-1"], "Both ends left out, step -1.", expect="desserts", topic="Steps"),
        match([['"python"[:2]', "py"], ['"python"[-2:]', "on"], ['"python"[2:4]', "th"], ['"python"[::3]', "ph"]],
              prompt="Match each slice to its result.", topic="Start and stop"),
        arrange("Arrange the lines so the program prints `[1, 9, 9, 4]`.", ["nums = [1, 2, 3, 4]", "nums[1:3] = [9, 9]", "print(nums)"],
                "Make, replace a section, print.", expect="[1, 9, 9, 4]", topic="Slice assignment"),
        write("Print the first three and the last two letters of `\"computer\"` on one line, separated by a space.", "com er", '''
            word = "computer"
            print(word[:3], word[-2:])
        ''', 'word = "computer"\nprint(word[:3], word[-2:])', topic="Leaving out the ends"),
    ],
    tasks=[
        task("easy", "First three", "Print the first three and the rest of the list:\n\n```\nPodium: ['Ana', 'Ben', 'Cy']\nOthers: ['Dee', 'Eli']\n```",
             requirements=["Use slices."], constraints=SLC, starter='FINISH = ["Ana", "Ben", "Cy", "Dee", "Eli"]\n',
             solution='FINISH = ["Ana", "Ben", "Cy", "Dee", "Eli"]\nprint("Podium:", FINISH[:3])\nprint("Others:", FINISH[3:])', out="Podium: ['Ana', 'Ben', 'Cy']\nOthers: ['Dee', 'Eli']", tests=[T("slice", HAS_SLICE, True, hidden=True)], hints=["FINISH[:3]", "FINISH[3:]"]),
        task("easy", "Reverse a word", "Ask for a word and print it backwards:\n\n```\nWord: drawer\nreward\n```",
             requirements=["Use [::-1]."], constraints=SLC + INP, starter="", stdin="drawer\n",
             solution='word = input("Word: ")\nprint(word[::-1])', out="Word: drawer\nreward",
             tests=[T("other", "run_program('ab\\n')", "Word: ab\nba", hidden=True)], hints=["A step of -1.", "word[::-1]"]),
        task("easy", "Mask a card", "Ask for a card number and show only its last four digits after `**** `:\n\n```\nCard: 4000123412341234\n**** 1234\n```",
             requirements=["Use [-4:]."], constraints=SLC + INP, starter="", stdin="4000123412341234\n",
             solution='card = input("Card: ")\nprint("****", card[-4:])', out="Card: 4000123412341234\n**** 1234",
             tests=[T("other", "run_program('98765\\n')", "Card: 98765\n**** 8765", hidden=True)], hints=["Negative start counts from the end.", "card[-4:]"]),
        task("easy", "Every other letter", "Print the letters at even positions, then at odd positions:\n\n```\nEven: pto\nOdd: yhn\n```",
             requirements=["Use steps."], constraints=SLC, starter='WORD = "python"\n',
             solution='WORD = "python"\nprint("Even:", WORD[::2])\nprint("Odd:", WORD[1::2])', out="Even: pto\nOdd: yhn", hints=["WORD[::2]", "WORD[1::2]"]),
        task("easy", "All but the ends", "Print the list without its first and last items:\n\n```\n[2, 3, 4]\n```",
             requirements=["One slice."], constraints=SLC, starter="nums = [1, 2, 3, 4, 5]\n",
             solution="nums = [1, 2, 3, 4, 5]\nprint(nums[1:-1])", out="[2, 3, 4]", tests=[T("slice", HAS_SLICE, True, hidden=True)], hints=["Start at 1.", "Stop at -1."]),
        task("intermediate", "File name parts", "Ask for a file name and print the name and the extension (the text after the last dot). Use `rfind` and slicing:\n\n```\nFile: report.final.pdf\nName: report.final\nExtension: pdf\n```\n\nIf there is no dot, print `No extension`.",
             requirements=["Slice around the dot."], constraints=SLC + INP, starter="", stdin="report.final.pdf\n",
             solution='name = input("File: ")\ndot = name.rfind(".")\nif dot == -1:\n    print("No extension")\nelse:\n    print("Name:", name[:dot])\n    print("Extension:", name[dot + 1:])', out="File: report.final.pdf\nName: report.final\nExtension: pdf",
             tests=[T("none", "run_program('README\\n')", "File: README\nNo extension", hidden=True)], hints=["dot = name.rfind(\".\")", "name[:dot] and name[dot + 1:]"]),
        task("intermediate", "Top three scores", "Read scores and print the top three, best first, and the lowest:\n\n```\nScores: 55 92 71 88 64 97\nTop 3: [97, 92, 88]\nLowest: 55\n```",
             requirements=["Use sorted and slices."], constraints=SLC + INP, starter="", stdin="55 92 71 88 64 97\n",
             solution='scores = []\nfor part in input("Scores: ").split():\n    scores.append(int(part))\nranked = sorted(scores, reverse=True)\nprint("Top 3:", ranked[:3])\nprint("Lowest:", ranked[-1])', out="Scores: 55 92 71 88 64 97\nTop 3: [97, 92, 88]\nLowest: 55",
             tests=[T("two", "run_program('4 9\\n')", "Scores: 4 9\nTop 3: [9, 4]\nLowest: 4", hidden=True)], hints=["sorted(..., reverse=True)", "[:3]"]),
        task("intermediate", "Palindrome sentence", "Ignoring spaces and case, check whether a sentence is a palindrome using `[::-1]`:\n\n```\nSentence: Never odd or even\nPalindrome\n```",
             requirements=["Remove spaces first."], constraints=SLC + INP, starter="", stdin="Never odd or even\n",
             solution='text = input("Sentence: ").lower().replace(" ", "")\nif text == text[::-1]:\n    print("Palindrome")\nelse:\n    print("Not a palindrome")', out="Sentence: Never odd or even\nPalindrome",
             tests=[T("not", "run_program('hello there\\n')", "Sentence: hello there\nNot a palindrome", hidden=True)], hints=["replace(\" \", \"\")", "text == text[::-1]"]),
        task("intermediate", "Pages", "Show the items page by page, 3 per page, using slices in a loop with `range(0, len, 3)`:\n\n```\nPage 1: ['a', 'b', 'c']\nPage 2: ['d', 'e', 'f']\nPage 3: ['g']\n```",
             requirements=["Slice each page."], constraints=SLC, starter='ITEMS = ["a", "b", "c", "d", "e", "f", "g"]\nPER_PAGE = 3\n',
             solution='ITEMS = ["a", "b", "c", "d", "e", "f", "g"]\nPER_PAGE = 3\nfor start in range(0, len(ITEMS), PER_PAGE):\n    print(f"Page {start // PER_PAGE + 1}: {ITEMS[start:start + PER_PAGE]}")', out="Page 1: ['a', 'b', 'c']\nPage 2: ['d', 'e', 'f']\nPage 3: ['g']", tests=[T("slice", HAS_SLICE, True, hidden=True)], hints=["range(0, len(ITEMS), PER_PAGE)", "ITEMS[start:start + PER_PAGE]"]),
        task("intermediate", "Replace the middle", "Replace items 2 to 4 (indexes 1 to 3) with the single item `0` using slice assignment:\n\n```\n[1, 0, 5]\n```",
             requirements=["One slice assignment."], constraints=SLC, starter="nums = [1, 2, 3, 4, 5]\n",
             solution="nums = [1, 2, 3, 4, 5]\nnums[1:4] = [0]\nprint(nums)", out="[1, 0, 5]", tests=[T("slice", HAS_SLICE, True, hidden=True)], hints=["nums[1:4] = [...]", "The list can shrink."]),
        task("advanced", "Rotate", "Ask for a number of places and rotate the list left by that many using slices (wrap with `%`):\n\n```\nPlaces: 2\n[3, 4, 5, 1, 2]\n```",
             requirements=["Use slices and %."], constraints=SLC + INP, starter="NUMS = [1, 2, 3, 4, 5]\n", stdin="2\n",
             solution='NUMS = [1, 2, 3, 4, 5]\nk = int(input("Places: ")) % len(NUMS)\nprint(NUMS[k:] + NUMS[:k])', out="Places: 2\n[3, 4, 5, 1, 2]",
             tests=[T("wrap", "run_program('7\\n')", "Places: 7\n[3, 4, 5, 1, 2]", hidden=True), T("zero", "run_program('0\\n')", "Places: 0\n[1, 2, 3, 4, 5]", hidden=True)], hints=["k = places % len(NUMS)", "NUMS[k:] + NUMS[:k]"]),
        task("advanced", "Chunk a code", "Ask for a code and print it in groups of 4 characters separated by dashes:\n\n```\nCode: ABCD1234EFGH56\nABCD-1234-EFGH-56\n```",
             requirements=["Slice in steps of 4."], constraints=SLC + INP, starter="", stdin="ABCD1234EFGH56\n",
             solution='code = input("Code: ")\nparts = []\nfor i in range(0, len(code), 4):\n    parts.append(code[i:i + 4])\nprint("-".join(parts))', out="Code: ABCD1234EFGH56\nABCD-1234-EFGH-56",
             tests=[T("short", "run_program('XY\\n')", "Code: XY\nXY", hidden=True), T("exact", "run_program('12345678\\n')", "Code: 12345678\n1234-5678", hidden=True)], hints=["range(0, len(code), 4)", "\"-\".join(parts)"]),
        task("advanced", "Moving average", "Print the average of each window of 3 neighbouring readings (1 decimal), using slices:\n\n```\nReadings: 4 8 6 10 2\n6.0\n8.0\n6.0\n```",
             requirements=["Use sum() of a slice."], constraints=SLC + INP, starter="", stdin="4 8 6 10 2\n",
             solution='nums = []\nfor part in input("Readings: ").split():\n    nums.append(int(part))\nfor i in range(len(nums) - 2):\n    window = nums[i:i + 3]\n    print(f"{sum(window) / 3:.1f}")', out="Readings: 4 8 6 10 2\n6.0\n8.0\n6.0",
             tests=[T("exact", "run_program('1 2 3\\n')", "Readings: 1 2 3\n2.0", hidden=True), T("too few", "run_program('1 2\\n')", "Readings: 1 2", hidden=True)], hints=["nums[i:i + 3]", "range(len(nums) - 2)"]),
        task("debugging", "Fix: one short", "This should print the first three letters but prints two. Fix it:\n\n```\npyt\n```",
             requirements=["Keep the slice."], constraints=SLC, starter='word = "python"\nprint(word[0:2])\n',
             solution='word = "python"\nprint(word[0:3])', out="pyt", hints=["Stop is excluded.", "word[0:3]"]),
        task("debugging", "Fix: backwards bounds", "This should print `dcb` but prints nothing. Fix the bounds:\n\n```\ndcb\n```",
             requirements=["Keep the step of -1."], constraints=SLC, starter='letters = "abcde"\nprint(letters[1:4:-1])\n',
             solution='letters = "abcde"\nprint(letters[3:0:-1])', out="dcb", hints=["Going backwards, start on the right.", "letters[3:0:-1]"]),
        task("real-world", "Date formats", "Ask for a date as `YYYY-MM-DD` and print it in three formats using slices:\n\n```\nDate: 2026-12-18\nUK: 18/12/2026\nUS: 12/18/2026\nShort: 18/12/26\n```",
             requirements=["Slice the parts; no split."], constraints=SLC + INP, starter="", stdin="2026-12-18\n",
             solution='date = input("Date: ")\nyear, month, day = date[:4], date[5:7], date[8:]\nprint(f"UK: {day}/{month}/{year}")\nprint(f"US: {month}/{day}/{year}")\nprint(f"Short: {day}/{month}/{year[2:]}")', out="Date: 2026-12-18\nUK: 18/12/2026\nUS: 12/18/2026\nShort: 18/12/26",
             tests=[T("other", "run_program('1999-01-05\\n')", "Date: 1999-01-05\nUK: 05/01/1999\nUS: 01/05/1999\nShort: 05/01/99", hidden=True), T("no split", "_calls('split')", 0, hidden=True)], hints=["date[:4], date[5:7], date[8:]", "year[2:]"]),
    ],
    challenge=challenge("Intermediate", "Caesar shift alphabet",
        "Ask for a shift and print the alphabet rotated by it using slices, then encode a word with it (letters only, lower case):\n\n```\nShift: 3\ndefghijklmnopqrstuvwxyzabc\nWord: cab\nfde\n```",
        requirements=["Build the shifted alphabet with slices; look up each letter with index()."], constraints=SLC + INP, starter='ALPHABET = "abcdefghijklmnopqrstuvwxyz"\n', stdin="3\ncab\n",
        solution='ALPHABET = "abcdefghijklmnopqrstuvwxyz"\nk = int(input("Shift: ")) % 26\nshifted = ALPHABET[k:] + ALPHABET[:k]\nprint(shifted)\nword = input("Word: ").lower()\nout = ""\nfor ch in word:\n    out += shifted[ALPHABET.index(ch)]\nprint(out)',
        out="Shift: 3\ndefghijklmnopqrstuvwxyzabc\nWord: cab\nfde", sample_lines=2,
        tests=[T("wrap", "run_program('27\\nxyz\\n').split(chr(10))[-1]", "yza", hidden=True)],
        hints=["ALPHABET[k:] + ALPHABET[:k]", "shifted[ALPHABET.index(ch)]"]),
)

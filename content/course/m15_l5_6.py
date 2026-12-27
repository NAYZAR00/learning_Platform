"""Module 15, lessons 5-6: Binary search and Sorting algorithms."""
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD

L5 = lesson(
    title="Binary search",
    minutes=45,
    objectives=[
        "Explain why binary search needs sorted data.",
        "Trace how binary search halves the range at each step.",
        "Write an iterative binary search.",
        "Use the bisect module to search and insert in sorted lists.",
        "Avoid off-by-one mistakes with the low and high bounds.",
    ],
    intro=P("""
        Think of a number between 1 and 1000. If each guess tells you "higher" or "lower", you can always find it in 10 guesses: guess the middle, throw away the half it can't be in, repeat.

        That's **binary search**. On sorted data it finds anything in O(log n) steps: 20 steps for a million items, 30 for a billion. It's one of the most useful algorithms there is, and one of the easiest to get slightly wrong.
    """),
    definition=P("""
        **Binary search** finds a target in a **sorted** list by repeatedly checking the middle item and discarding the half that can't contain the target:

        ```
        def binary_search(items, target):
            low, high = 0, len(items) - 1
            while low <= high:
                mid = (low + high) // 2
                if items[mid] == target:
                    return mid
                if items[mid] < target:
                    low = mid + 1        # target is in the right half
                else:
                    high = mid - 1       # target is in the left half
            return -1
        ```
    """),
    why=P("""
        - **Very fast**: O(log n) instead of linear search's O(n).
        - **Scales**: doubling the data adds just one step.
        - **Everywhere**: dictionaries in databases, `git bisect`, finding a value in a sorted file.
    """),
    how=P("""
        1. Make sure the list is sorted.
        2. Set `low = 0` and `high = len(items) - 1`.
        3. While `low <= high`, look at `mid = (low + high) // 2`.
        4. If it's the target, return mid; if it's too small, move `low` past it; if too big, move `high` below it.
        5. If the range becomes empty, the target isn't there: return -1.
    """),
    syntax=dict(
        code=D('''
            def binary_search(items, target):
                low, high = 0, len(items) - 1
                while low <= high:
                    mid = (low + high) // 2
                    if items[mid] == target:
                        return mid
                    if items[mid] < target:
                        low = mid + 1
                    else:
                        high = mid - 1
                return -1

            print(binary_search([3, 8, 15, 23, 42], 23))
        '''),
        notes=[
            "items must be sorted.",
            "The range still to search.",
            "While the range isn't empty...",
            "...look at the middle.",
            "Found it?",
            "Return its position.",
            "Too small?",
            "Search the right half.",
            "Too big:",
            "search the left half.",
            "The range is empty: not found.",
            "3",
        ],
    ),
    explanation=[
        dict(heading="Sorted data", body=P("""
            Binary search only works if the list is **sorted**, because it decides which half to throw away by comparing with the middle. On unsorted data it gives wrong answers without any error.

            Sorting costs O(n log n), so binary search pays off when you search the same data **many** times. For a single search on unsorted data, linear search is simpler.
        """)),
        dict(heading="How binary search works", body=P("""
            Searching `[3, 8, 15, 23, 42, 57, 61]` for 57:

            | low | high | mid | items[mid] | action |
            |---|---|---|---|---|
            | 0 | 6 | 3 | 23 | too small: low = 4 |
            | 4 | 6 | 5 | 57 | found: return 5 |

            Each step halves the range, so n items need about log₂ n steps.
        """)),
        dict(heading="Writing binary search", body=P("""
            Three rules keep it correct:

            - the loop runs `while low <= high` (a range of one item still needs checking);
            - after checking `mid`, exclude it: `low = mid + 1` or `high = mid - 1`;
            - `mid = (low + high) // 2` uses whole-number division.

            It can also be written recursively, passing the new low and high to the next call.
        """)),
        dict(heading="The bisect module", body=P("""
            Python's `bisect` module does binary search on sorted lists:

            ```
            import bisect
            scores = [10, 20, 30, 40]
            bisect.bisect_left(scores, 30)    # 2: where 30 is (or would go)
            bisect.bisect_right(scores, 30)   # 3: just after any 30s
            bisect.insort(scores, 25)         # inserts keeping it sorted
            ```

            `bisect_left` returns a position even when the item is missing, so check `items[i] == target` too.
        """)),
        dict(heading="Off-by-one mistakes", body=P("""
            Small slips cause infinite loops or missed items:

            | Mistake | Effect |
            |---|---|
            | `while low < high` | misses a one-item range |
            | `low = mid` | can loop forever |
            | `high = len(items)` with `<=` | reads past the end |

            Test with an empty list, one item, the first item, the last item and a missing item.
        """)),
    ],
    examples=[
        example("Binary search", '''
            def binary_search(items, target):
                low, high = 0, len(items) - 1
                while low <= high:
                    mid = (low + high) // 2
                    if items[mid] == target:
                        return mid
                    if items[mid] < target:
                        low = mid + 1
                    else:
                        high = mid - 1
                return -1

            data = [3, 8, 15, 23, 42, 57, 61]
            print(binary_search(data, 57), binary_search(data, 3), binary_search(data, 20))
        ''', "5 0 -1", [
            "The search.",
            "The whole list at first.",
            "Until the range is empty.",
            "The middle.",
            "Found?",
            "Where.",
            "Too small:",
            "go right.",
            "Too big:",
            "go left.",
            "Not there.",
            "Sorted data.",
            "Found, first item, missing.",
        ]),
        example("Tracing the steps", '''
            def trace(items, target):
                low, high = 0, len(items) - 1
                while low <= high:
                    mid = (low + high) // 2
                    print(f"low={low} high={high} mid={mid} value={items[mid]}")
                    if items[mid] == target:
                        return mid
                    if items[mid] < target:
                        low = mid + 1
                    else:
                        high = mid - 1
                return -1

            print(trace([2, 5, 9, 14, 20, 31, 47, 60], 47))
        ''', "low=0 high=7 mid=3 value=14\nlow=4 high=7 mid=5 value=31\nlow=6 high=7 mid=6 value=47\n6", [
            "Print each step.",
            "Start with everything.",
            "Loop.",
            "The middle.",
            "Show the state.",
            "Found?",
            "Return it.",
            "Too small:",
            "go right.",
            "Too big:",
            "go left.",
            "Missing.",
            "Three steps for eight items.",
        ]),
        example("Counting steps", '''
            def steps(items, target):
                low, high, count = 0, len(items) - 1, 0
                while low <= high:
                    count += 1
                    mid = (low + high) // 2
                    if items[mid] == target:
                        break
                    if items[mid] < target:
                        low = mid + 1
                    else:
                        high = mid - 1
                return count

            for n in [10, 1000, 1_000_000]:
                print(n, steps(list(range(n)), -1))
        ''', "10 3\n1000 9\n1000000 19", [
            "Count the loop.",
            "Start.",
            "Loop.",
            "One more step.",
            "The middle.",
            "Found?",
            "Stop.",
            "Too small:",
            "go right.",
            "Too big:",
            "go left.",
            "How many steps.",
            "Three sizes.",
            "Searching for a missing value: about log₂ n steps.",
        ]),
        example("The bisect module", '''
            import bisect

            scores = [10, 20, 30, 30, 40]
            print(bisect.bisect_left(scores, 30), bisect.bisect_right(scores, 30))
            print(bisect.bisect_left(scores, 25))
            bisect.insort(scores, 25)
            print(scores)
        ''', "2 4\n2\n[10, 20, 25, 30, 30, 40]", [
            "Import it.",
            "A sorted list.",
            "Before and after the 30s.",
            "Where 25 would go.",
            "Insert keeping the order.",
            "Still sorted.",
        ]),
        example("Grades by boundaries", '''
            import bisect

            BOUNDARIES = [40, 50, 60, 70]
            GRADES = ["F", "D", "C", "B", "A"]

            def grade(score):
                return GRADES[bisect.bisect_right(BOUNDARIES, score)]

            print([grade(s) for s in [35, 40, 59, 70, 95]])
        ''', "['F', 'D', 'C', 'A', 'A']", [
            "Import it.",
            "Sorted cut-off marks.",
            "One more grade than boundaries.",
            "Look up a score...",
            "...by how many boundaries it reaches.",
            "Exactly on a boundary counts as reaching it.",
        ]),
    ],
    applications=[
        dict(title="Looking things up", body="Find a word in a sorted dictionary file."),
        dict(title="Finding a bug", body="git bisect halves the history to find the commit that broke things."),
        dict(title="Bands and grades", body="Tax bands, grade boundaries and price tiers with bisect."),
        dict(title="Guessing games", body="Find a number in a range with the fewest guesses."),
    ],
    comparison=dict(
        title="Linear search versus binary search",
        intro="Which to use.",
        columns=["", "Linear search", "Binary search"],
        rows=[
            ["Needs sorted data", "no", "yes"],
            ["Worst case", "O(n)", "O(log n)"],
            ["1 000 000 items", "1 000 000 checks", "20 checks"],
            ["Best for", "one search, small or unsorted data", "many searches on sorted data"],
        ],
    ),
    mistakes=[
        mistake("Using binary search on unsorted data", '''
            binary_search([42, 3, 23, 8], 8)    # -1: wrong!
        ''', '''
            binary_search(sorted([42, 3, 23, 8]), 8)
        ''', "Sort first, or use linear search."),
        mistake("A loop condition that misses one item", '''
            while low < high:       # misses a range of one
        ''', '''
            while low <= high:
        ''', "When low == high there's still one item to check."),
        mistake("Not moving past mid", '''
            low = mid               # can loop forever
        ''', '''
            low = mid + 1
        ''', "mid has been checked, so exclude it."),
        mistake("Trusting bisect_left's position", '''
            i = bisect.bisect_left(items, x)
            print("found at", i)    # even if x isn't there
        ''', '''
            i = bisect.bisect_left(items, x)
            if i < len(items) and items[i] == x:
                print("found at", i)
        ''', "bisect gives where it would go; check the item."),
    ],
    best=[
        "Only binary search sorted data.",
        "Use while low <= high and move past mid.",
        "Test empty, one-item, first, last and missing cases.",
        "Use the bisect module in real programs.",
        "Sort once, then search many times.",
    ],
    summary=[
        "Binary search needs sorted data.",
        "Each step checks the middle and discards half.",
        "It takes O(log n) steps.",
        "bisect_left, bisect_right and insort do it for you.",
        "Off-by-one slips cause missed items or endless loops.",
    ],
    quiz=[
        output('''
            def bs(items, t):
                low, high = 0, len(items) - 1
                while low <= high:
                    mid = (low + high) // 2
                    if items[mid] == t:
                        return mid
                    if items[mid] < t:
                        low = mid + 1
                    else:
                        high = mid - 1
                return -1
            print(bs([1, 4, 9, 16, 25], 16), bs([1, 4, 9, 16, 25], 5))
        ''', ["3 -1", "4 -1", "3 2"], 0, "16 is at position 3; 5 isn't in the list.",
            whys={1: "Positions start at 0.", 2: "5 is missing, so it returns -1."}, topic="Writing binary search"),
        output('''
            import bisect
            print(bisect.bisect_left([10, 20, 30], 25), bisect.bisect_left([10, 20, 30], 20))
        ''', ["2 1", "1 1", "3 2"], 0, "25 would go at position 2; 20 is at position 1.",
            whys={1: "25 goes after 20.", 2: "bisect_left gives the position before equal items."}, topic="The bisect module"),
        output('''
            low, high = 0, 15
            steps = 0
            while low <= high:
                mid = (low + high) // 2
                steps += 1
                low = mid + 1
            print(steps)
        ''', ["5", "16", "4"], 0, "Always going right halves the range each time: 16 → 8 → 4 → 2 → 1.",
            whys={1: "It halves, not one at a time.", 2: "The last single item also needs a step."}, topic="How binary search works"),
        output('''
            import bisect
            items = [2, 4, 6]
            bisect.insort(items, 5)
            print(items)
        ''', ["[2, 4, 5, 6]", "[2, 4, 6, 5]", "[5, 2, 4, 6]"], 0, "insort puts the item where it keeps the list sorted.",
            whys={1: "It doesn't append.", 2: "It finds the right place."}, topic="The bisect module"),
        choice("Why does binary search need sorted data?", ["It decides which half to discard by comparing with the middle", "It looks at every item", "Sorted lists are smaller", "Python refuses unsorted lists"], 0,
               "On unsorted data the discarded half might hold the target.", whys={1: "That's linear search.", 2: "Same size.", 3: "It just gives wrong answers."}, topic="Sorted data"),
        choice("What goes wrong with `while low < high:`?", ["A range of one item is never checked", "It reads past the end of the list", "It never stops", "Nothing"], 0,
               "When low == high one item is left to check.", whys={1: "It stops too early, not too late.", 2: "It stops.", 3: "It can miss the target."}, topic="Off-by-one mistakes"),
        error('''
            items = [3, 8, 15]
            low, high = 0, len(items)
            while low <= high:
                mid = (low + high) // 2
                if items[mid] < 20:
                    low = mid + 1
                else:
                    high = mid - 1
        ''', 4, "high starts at len(items), so mid can reach 3, past the end.", raises="IndexError", topic="Off-by-one mistakes"),
        blanks("Complete the binary search so it prints `2`.", '''
            items = [5, 10, 15, 20]
            low, high = 0, len(items) - 1
            while low ___ high:
                mid = (low + high) // 2
                if items[mid] == 15:
                    break
                if items[mid] < 15:
                    low = mid ___ 1
                else:
                    high = mid - 1
            print(mid)
        ''', ["<=", "+", "<", "-"], ["<=", "+"], "Loop while the range isn't empty; move past mid.", expect="2", topic="Writing binary search"),
        match([["low = mid + 1", "The target is in the right half"], ["high = mid - 1", "The target is in the left half"], ["low > high", "The target isn't there"], ["mid = (low + high) // 2", "The middle position"]],
              prompt="Match each line to its meaning.", topic="How binary search works"),
        arrange("Arrange the lines so the program prints the grade for 65 using bisect: `B`.", ["import bisect", "BOUNDARIES = [40, 50, 60, 70]", 'GRADES = ["F", "E", "C", "B", "A"]', "position = bisect.bisect_right(BOUNDARIES, 65)", "print(GRADES[position])"],
                "Import, data, look up, print.", expect="B", topic="The bisect module"),
        write("Write `contains(items, x)` using `bisect.bisect_left` that returns True if x is in the sorted list. Print `contains([2, 4, 8], 4), contains([2, 4, 8], 5)`: `True False`.", "True False", '''
            import bisect

            def contains(items, x):
                i = bisect.bisect_left(items, x)
                return i < len(items) and items[i] == x

            print(contains([2, 4, 8], 4), contains([2, 4, 8], 5))
        ''', "Check the item at the position bisect gives.", topic="The bisect module"),
    ],
    tasks=[
        task("easy", "Write binary search", "Write `binary_search(items, target)` returning the position or -1:\n\n```\n4\n0\n-1\n```",
             requirements=["Use low, high and mid."], constraints=MOD, starter="DATA = [2, 7, 11, 19, 24, 31, 40]\n",
             solution="DATA = [2, 7, 11, 19, 24, 31, 40]\n\n\ndef binary_search(items, target):\n    low, high = 0, len(items) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if items[mid] == target:\n            return mid\n        if items[mid] < target:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return -1\n\n\nprint(binary_search(DATA, 24))\nprint(binary_search(DATA, 2))\nprint(binary_search(DATA, 20))", out="4\n0\n-1",
             tests=[T("edges", "[binary_search([], 1), binary_search([5], 5), binary_search(DATA, 40), binary_search(DATA, 41)]", [-1, 0, 6, -1], hidden=True), T("no index", "_calls('index') == 0", True, hidden=True)], hints=["while low <= high:", "Move low to mid + 1 or high to mid - 1."]),
        task("easy", "Guess the number", "The computer's number is SECRET (between 1 and 100). Write a loop that always guesses the middle of the remaining range, printing each guess and the hint, until it's right:\n\n```\n50: lower\n25: higher\n37: lower\n31: higher\n34: lower\n32: higher\n33: correct in 7 guesses\n```",
             requirements=["Use low and high."], constraints=MOD, starter="SECRET = 33\n",
             solution='SECRET = 33\nlow, high = 1, 100\nguesses = 0\nwhile True:\n    guess = (low + high) // 2\n    guesses += 1\n    if guess == SECRET:\n        print(f"{guess}: correct in {guesses} guesses")\n        break\n    if guess < SECRET:\n        print(f"{guess}: higher")\n        low = guess + 1\n    else:\n        print(f"{guess}: lower")\n        high = guess - 1',
             out="50: lower\n25: higher\n37: lower\n31: higher\n34: lower\n32: higher\n33: correct in 7 guesses", tests=[T("loop", "_has('While')", True, hidden=True)], hints=["guess = (low + high) // 2", "higher means the secret is above the guess."]),
        task("easy", "Use bisect", "Use `bisect.bisect_left` to find where each value is or would go in SORTED, and whether it's there:\n\n```\n30: position 2, found\n35: position 3, not found\n5: position 0, not found\n```",
             requirements=["Check the item at the position."], constraints=MOD, starter="import bisect\n\nSORTED = [10, 20, 30, 40]\n",
             solution='import bisect\n\nSORTED = [10, 20, 30, 40]\nfor x in [30, 35, 5]:\n    i = bisect.bisect_left(SORTED, x)\n    found = i < len(SORTED) and SORTED[i] == x\n    print(f"{x}: position {i}, {\'found\' if found else \'not found\'}")', out="30: position 2, found\n35: position 3, not found\n5: position 0, not found",
             tests=[T("bisect", "_calls('bisect_left') >= 1", True, hidden=True)], hints=["bisect.bisect_left(SORTED, x)", "Check i < len(SORTED) first."]),
        task("easy", "Keep it sorted", "Use `bisect.insort` to add each new score to SCORES, printing the list after each:\n\n```\n[12, 35, 47, 80]\n[12, 35, 47, 62, 80]\n[5, 12, 35, 47, 62, 80]\n```",
             requirements=["Don't call sort()."], constraints=MOD, starter="import bisect\n\nSCORES = [12, 47, 80]\nNEW = [35, 62, 5]\n",
             solution="import bisect\n\nSCORES = [12, 47, 80]\nNEW = [35, 62, 5]\nfor s in NEW:\n    bisect.insort(SCORES, s)\n    print(SCORES)", out="[12, 35, 47, 80]\n[12, 35, 47, 62, 80]\n[5, 12, 35, 47, 62, 80]",
             tests=[T("no sort", "'.sort(' not in _SOURCE and _calls('sorted') == 0", True, hidden=True)], hints=["bisect.insort(SCORES, s)", "It keeps the list sorted."]),
        task("easy", "Count the steps", "Write `search_steps(n)` that binary searches `list(range(n))` for a missing value (-1) and returns the number of loop steps. Print it for 16, 1024 and 1000000:\n\n```\n16: 4\n1024: 10\n1000000: 19\n```",
             requirements=["Count each loop pass."], constraints=MOD, starter="",
             solution='def search_steps(n):\n    items = list(range(n))\n    low, high, steps = 0, n - 1, 0\n    while low <= high:\n        steps += 1\n        mid = (low + high) // 2\n        if items[mid] < -1:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return steps\n\n\nfor n in [16, 1024, 1000000]:\n    print(f"{n}: {search_steps(n)}")', out="16: 4\n1024: 10\n1000000: 19",
             tests=[T("small", "[search_steps(1), search_steps(2)]", [1, 1], hidden=True)], hints=["-1 is smaller than everything, so it always goes left.", "Count each pass of the loop."]),
        task("intermediate", "Recursive binary search", "Write `bsearch(items, target, low, high)` recursively: return -1 if low > high, otherwise check mid and call itself on one half. Give low and high defaults so it can be called with two arguments:\n\n```\n3\n-1\n```",
             requirements=["No loops."], constraints=MOD, starter="",
             solution="def bsearch(items, target, low=0, high=None):\n    if high is None:\n        high = len(items) - 1\n    if low > high:\n        return -1\n    mid = (low + high) // 2\n    if items[mid] == target:\n        return mid\n    if items[mid] < target:\n        return bsearch(items, target, mid + 1, high)\n    return bsearch(items, target, low, mid - 1)\n\n\nprint(bsearch([1, 3, 5, 7, 9], 7))\nprint(bsearch([1, 3, 5, 7, 9], 4))",
             out="3\n-1", tests=[T("cases", "[bsearch([], 1), bsearch([2], 2), bsearch(list(range(100)), 99)]", [-1, 0, 99], hidden=True), T("no loops", "not _has('While') and not _has('For')", True, hidden=True)], hints=["Use high=None as the default, then set it to len(items) - 1.", "Return the result of the recursive call."]),
        task("intermediate", "First occurrence", "With duplicates, plain binary search can return any of them. Write `first_index(items, target)` that keeps searching left after a match to find the **first** one:\n\n```\n2\n0\n-1\n```",
             requirements=["Still O(log n): no linear scan."], constraints=MOD, starter="ROLLS = [1, 3, 5, 5, 5, 8]\n",
             solution="ROLLS = [1, 3, 5, 5, 5, 8]\n\n\ndef first_index(items, target):\n    low, high = 0, len(items) - 1\n    result = -1\n    while low <= high:\n        mid = (low + high) // 2\n        if items[mid] == target:\n            result = mid\n            high = mid - 1\n        elif items[mid] < target:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return result\n\n\nprint(first_index(ROLLS, 5))\nprint(first_index([2, 2, 2], 2))\nprint(first_index(ROLLS, 4))",
             out="2\n0\n-1", tests=[T("last", "first_index([1, 2, 3, 3], 3)", 2, hidden=True)], hints=["On a match, remember mid and set high = mid - 1.", "Return the last remembered position."]),
        task("intermediate", "Grade boundaries", "Use `bisect.bisect_right` to turn scores into grades with BOUNDARIES and GRADES, then count each grade:\n\n```\n['B', 'U', 'A', 'B', 'C', 'A']\n{'A': 2, 'B': 2, 'C': 1, 'U': 1}\n```",
             requirements=["No if/elif chain for the grades."], constraints=MOD, starter="import bisect\n\nBOUNDARIES = [40, 60, 75]\nGRADES = ['U', 'C', 'B', 'A']\nSCORES = [62, 12, 75, 70, 40, 99]\n",
             solution="import bisect\n\nBOUNDARIES = [40, 60, 75]\nGRADES = ['U', 'C', 'B', 'A']\nSCORES = [62, 12, 75, 70, 40, 99]\n\n\ndef grade(score):\n    return GRADES[bisect.bisect_right(BOUNDARIES, score)]\n\n\ngrades = [grade(s) for s in SCORES]\nprint(grades)\ncounts = {}\nfor g in sorted(grades):\n    counts[g] = counts.get(g, 0) + 1\nprint(counts)",
             out="['B', 'U', 'A', 'B', 'C', 'A']\n{'A': 2, 'B': 2, 'C': 1, 'U': 1}", tests=[T("grade", "[grade(39), grade(40), grade(74.9), grade(100)]", ["U", "C", "B", "A"], hidden=True)], hints=["bisect_right counts the boundaries the score reaches.", "Sort the grades before counting so the keys are in order."]),
        task("intermediate", "Square root by halving", "Write `int_sqrt(n)` that uses binary search over 0..n to find the largest whole number whose square is at most n:\n\n```\n4\n10\n31622\n```",
             requirements=["Don't use ** 0.5 or math."], constraints=MOD, starter="",
             solution="def int_sqrt(n):\n    low, high = 0, n\n    answer = 0\n    while low <= high:\n        mid = (low + high) // 2\n        if mid * mid <= n:\n            answer = mid\n            low = mid + 1\n        else:\n            high = mid - 1\n    return answer\n\n\nprint(int_sqrt(20))\nprint(int_sqrt(100))\nprint(int_sqrt(1_000_000_000))",
             out="4\n10\n31622", tests=[T("small", "[int_sqrt(0), int_sqrt(1), int_sqrt(3), int_sqrt(4)]", [0, 1, 1, 2], hidden=True), T("no power", "'** 0.5' not in _SOURCE and 'math' not in _SOURCE", True, hidden=True)], hints=["If mid * mid <= n, mid could be the answer: remember it and look higher.", "Otherwise look lower."]),
        task("intermediate", "Range count", "Write `count_between(items, low, high)` that counts how many values in a sorted list are between low and high (inclusive) with two bisect calls (O(log n)):\n\n```\n4\n0\n7\n```",
             requirements=["Use bisect_left and bisect_right."], constraints=MOD, starter="import bisect\n\nTIMES = [3, 7, 7, 10, 12, 15, 21]\n",
             solution="import bisect\n\nTIMES = [3, 7, 7, 10, 12, 15, 21]\n\n\ndef count_between(items, low, high):\n    return bisect.bisect_right(items, high) - bisect.bisect_left(items, low)\n\n\nprint(count_between(TIMES, 7, 12))\nprint(count_between(TIMES, 16, 20))\nprint(count_between(TIMES, 0, 100))",
             out="4\n0\n7", tests=[T("edges", "[count_between(TIMES, 21, 21), count_between([], 1, 2)]", [1, 0], hidden=True)], hints=["bisect_right(items, high) counts values ≤ high.", "Subtract the values < low."]),
        task("advanced", "Search a rotated list", "A sorted list has been rotated, like `[40, 50, 60, 10, 20, 30]`. Write `rotated_search(items, target)` in O(log n): at each step one half is sorted, so check whether the target lies in that half:\n\n```\n4\n0\n-1\n```",
             requirements=["No linear scan."], constraints=MOD, starter="DATA = [40, 50, 60, 10, 20, 30]\n",
             solution="DATA = [40, 50, 60, 10, 20, 30]\n\n\ndef rotated_search(items, target):\n    low, high = 0, len(items) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if items[mid] == target:\n            return mid\n        if items[low] <= items[mid]:\n            if items[low] <= target < items[mid]:\n                high = mid - 1\n            else:\n                low = mid + 1\n        else:\n            if items[mid] < target <= items[high]:\n                low = mid + 1\n            else:\n                high = mid - 1\n    return -1\n\n\nprint(rotated_search(DATA, 20))\nprint(rotated_search(DATA, 40))\nprint(rotated_search(DATA, 35))",
             out="4\n0\n-1", tests=[T("all", "[rotated_search(DATA, x) for x in DATA]", [0, 1, 2, 3, 4, 5], hidden=True), T("plain", "rotated_search([1, 2, 3, 4, 5], 5)", 4, hidden=True)], hints=["If items[low] <= items[mid], the left half is sorted.", "Check whether the target lies inside the sorted half."]),
        task("advanced", "Find the first bad version", "Versions 1 to n are good up to some point, then all bad. `is_bad(v)` is slow, so find the first bad version with as few calls as possible (binary search). Count the calls:\n\n```\nFirst bad version: 1337 (11 checks)\n```",
             requirements=["Count calls to is_bad."], constraints=MOD, starter="FIRST_BAD = 1337\nN = 2000\nCALLS = [0]\n\n\ndef is_bad(version):\n    CALLS[0] += 1\n    return version >= FIRST_BAD\n",
             solution='FIRST_BAD = 1337\nN = 2000\nCALLS = [0]\n\n\ndef is_bad(version):\n    CALLS[0] += 1\n    return version >= FIRST_BAD\n\n\ndef first_bad(n):\n    low, high = 1, n\n    while low < high:\n        mid = (low + high) // 2\n        if is_bad(mid):\n            high = mid\n        else:\n            low = mid + 1\n    return low\n\n\nprint(f"First bad version: {first_bad(N)} ({CALLS[0]} checks)")',
             out="First bad version: 1337 (11 checks)", tests=[T("ends", "[first_bad(1), first_bad(1337)]", [1, 1337], hidden=True)], hints=["Here low < high with high = mid works, because mid might be the answer.", "Stop when low == high."]),
        task("advanced", "Price lookup table", "Build a sorted list of (product, price) once, then answer lookups by name with binary search on the names (no dictionary). Print each result and how many comparisons each search took:\n\n```\njam: £2.25 (1 comparisons)\nzebra: not found (3 comparisons)\napple: £0.40 (2 comparisons)\n```",
             requirements=["Sort by name first; count one comparison per middle item checked."], constraints=MOD, starter='PRODUCTS = [("tea", 1.5), ("apple", 0.4), ("jam", 2.25), ("bread", 1.1), ("milk", 0.95)]\n',
             solution='PRODUCTS = [("tea", 1.5), ("apple", 0.4), ("jam", 2.25), ("bread", 1.1), ("milk", 0.95)]\nTABLE = sorted(PRODUCTS)\n\n\ndef lookup(table, name):\n    low, high, comparisons = 0, len(table) - 1, 0\n    while low <= high:\n        mid = (low + high) // 2\n        comparisons += 1\n        if table[mid][0] == name:\n            return table[mid][1], comparisons\n        if table[mid][0] < name:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return None, comparisons\n\n\nfor name in ["jam", "zebra", "apple"]:\n    price, comparisons = lookup(TABLE, name)\n    result = f"£{price:.2f}" if price is not None else "not found"\n    print(f"{name}: {result} ({comparisons} comparisons)")',
             out="jam: £2.25 (1 comparisons)\nzebra: not found (3 comparisons)\napple: £0.40 (2 comparisons)", tests=[T("milk", "list(lookup(TABLE, 'milk'))", [0.95, 2], hidden=True)], hints=["sorted() on pairs sorts by the name first.", "Compare table[mid][0] with the name."]),
        task("debugging", "Fix: misses the last item", "This search loops `while low < high`, so it stops while one item is still unchecked and misses 10. Fix it:\n\n```\n4\n-1\n```",
             requirements=["Keep the structure."], constraints=MOD, starter="def search(items, target):\n    low, high = 0, len(items) - 1\n    while low < high:\n        mid = (low + high) // 2\n        if items[mid] == target:\n            return mid\n        if items[mid] < target:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return -1\n\n\nprint(search([2, 4, 6, 8, 10], 10))\nprint(search([2, 4, 6, 8, 10], 5))\n",
             solution="def search(items, target):\n    low, high = 0, len(items) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if items[mid] == target:\n            return mid\n        if items[mid] < target:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return -1\n\n\nprint(search([2, 4, 6, 8, 10], 10))\nprint(search([2, 4, 6, 8, 10], 5))", out="4\n-1",
             tests=[T("one item", "search([7], 7)", 0, hidden=True)], hints=["When low == high there's still one item to check.", "while low <= high:"]),
        task("debugging", "Fix: unsorted data", "Binary search gives the wrong answer because the list isn't sorted. Sort a copy first and search that (keeping NAMES unchanged):\n\n```\nBo found\nZed not found\n```",
             requirements=["Don't change NAMES."], constraints=MOD, starter='NAMES = ["Eve", "Bo", "Cy", "Ana", "Dee"]\n\n\ndef search(items, target):\n    low, high = 0, len(items) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if items[mid] == target:\n            return mid\n        if items[mid] < target:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return -1\n\n\nfor name in ["Bo", "Zed"]:\n    print(name, "found" if search(NAMES, name) != -1 else "not found")\n',
             solution='NAMES = ["Eve", "Bo", "Cy", "Ana", "Dee"]\n\n\ndef search(items, target):\n    low, high = 0, len(items) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if items[mid] == target:\n            return mid\n        if items[mid] < target:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return -1\n\n\nordered = sorted(NAMES)\nfor name in ["Bo", "Zed"]:\n    print(name, "found" if search(ordered, name) != -1 else "not found")', out="Bo found\nZed not found",
             tests=[T("unchanged", "NAMES", ["Eve", "Bo", "Cy", "Ana", "Dee"], hidden=True), T("bo", "search(sorted(NAMES), 'Cy') != -1", True, hidden=True)], hints=["Binary search needs sorted data.", "ordered = sorted(NAMES)"]),
        task("real-world", "Dictionary lookup", "WORDS is a long sorted word list. Read words until `done` and check each one with binary search, printing `WORD: found in N steps` or `WORD: not a word (N steps)`. Lower-case the input first:\n\n```\nWord: Python\npython: found in 4 steps\nWord: pyhton\npyhton: not a word (4 steps)\nWord: done\n```",
             requirements=["Write the search yourself."], constraints=MOD + INP, stdin="Python\npyhton\ndone\n", starter='WORDS = ["apple", "banana", "cherry", "dragon", "eagle", "falcon", "garden", "harbour", "island", "jungle", "kettle", "lemon", "mango", "nectar", "orange", "python", "quartz", "river", "sunset", "tiger"]\n',
             solution='WORDS = ["apple", "banana", "cherry", "dragon", "eagle", "falcon", "garden", "harbour", "island", "jungle", "kettle", "lemon", "mango", "nectar", "orange", "python", "quartz", "river", "sunset", "tiger"]\n\n\ndef search(items, target):\n    low, high, steps = 0, len(items) - 1, 0\n    while low <= high:\n        steps += 1\n        mid = (low + high) // 2\n        if items[mid] == target:\n            return True, steps\n        if items[mid] < target:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return False, steps\n\n\nwhile True:\n    word = input("Word: ").strip().lower()\n    if word == "done":\n        break\n    found, steps = search(WORDS, word)\n    print(f"{word}: found in {steps} steps" if found else f"{word}: not a word ({steps} steps)")',
             out="Word: Python\npython: found in 4 steps\nWord: pyhton\npyhton: not a word (4 steps)\nWord: done", sample_lines=2,
             tests=[T("jungle", "run_program('jungle\\ndone\\n').split(chr(10))[1]", "jungle: found in 1 steps", hidden=True), T("sorted", "WORDS == sorted(WORDS)", True, hidden=True)], hints=["Count each pass of the loop.", "Return both whether it was found and the steps."]),
    ],
    challenge=challenge("Intermediate", "Insert position",
        "Write `insert_position(items, target)` with your own binary search (no bisect) that returns where target is, or where it would go to keep the list sorted:\n\n```\n2\n4\n0\n```",
        requirements=["Return low when the loop ends."], constraints=MOD, starter="",
        solution="def insert_position(items, target):\n    low, high = 0, len(items) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if items[mid] == target:\n            return mid\n        if items[mid] < target:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return low\n\n\nprint(insert_position([1, 3, 5, 6], 5))\nprint(insert_position([1, 3, 5, 6], 7))\nprint(insert_position([1, 3, 5, 6], 0))",
        out="2\n4\n0", tests=[T("cases", "[insert_position([], 3), insert_position([1, 3, 5, 6], 2)]", [0, 1], hidden=True), T("no bisect", "'bisect' not in _SOURCE", True, hidden=True)],
        hints=["When the loop ends, low is where the target would go.", "It's what bisect_left gives."]),
)


L6 = lesson(
    title="Sorting algorithms",
    minutes=55,
    objectives=[
        "Explain why sorting is so useful.",
        "Write and trace bubble sort.",
        "Write and trace insertion sort.",
        "Write merge sort and explain why it is O(n log n).",
        "Use sorted() with keys and explain what a stable sort is.",
    ],
    intro=P("""
        Sorted data is easier to search, easier to read and easier to compare. Leaderboards, file listings, prices "low to high": sorting is everywhere, and it's the classic way to learn how algorithms differ.

        In this lesson you'll write three sorting algorithms by hand: the simple but slow **bubble** and **insertion** sorts, and the fast **merge sort**. Then you'll see why, in real programs, you almost always use Python's own `sorted()`.
    """),
    definition=P("""
        A **sorting algorithm** puts items in order. They differ in speed, memory and stability:

        | Algorithm | Idea | Time (worst) |
        |---|---|---|
        | Bubble sort | swap neighbours that are the wrong way round | O(n²) |
        | Insertion sort | insert each item into the sorted part | O(n²) |
        | Merge sort | split in half, sort each, merge | O(n log n) |
        | `sorted()` (Timsort) | merge sort plus insertion sort, tuned | O(n log n) |
    """),
    why=P("""
        - **Faster searching**: sorted data allows binary search.
        - **Easy reports**: rankings, duplicates and groups fall out of sorted data.
        - **Algorithm thinking**: sorting shows clearly how O(n²) and O(n log n) differ.
    """),
    how=P("""
        1. **Bubble sort**: pass through the list swapping out-of-order neighbours; repeat until a pass makes no swaps.
        2. **Insertion sort**: take each item and slide it left until it's in place.
        3. **Merge sort**: split the list in half, sort each half (recursively), then merge the two sorted halves.
        4. In real code, use `sorted(items, key=..., reverse=...)` or `items.sort()`.
    """),
    syntax=dict(
        code=D('''
            def insertion_sort(items):
                for i in range(1, len(items)):
                    current = items[i]
                    j = i - 1
                    while j >= 0 and items[j] > current:
                        items[j + 1] = items[j]
                        j -= 1
                    items[j + 1] = current

            nums = [5, 2, 9, 1]
            insertion_sort(nums)
            print(nums)
        '''),
        notes=[
            "Sorts the list in place.",
            "Everything left of i is already sorted.",
            "The item to insert.",
            "Start comparing to its left.",
            "While the left item is bigger...",
            "...shift it right...",
            "...and keep looking left.",
            "Drop the item into the gap.",
            "Some numbers.",
            "Sort them.",
            "[1, 2, 5, 9]",
        ],
    ),
    explanation=[
        dict(heading="Why sorting matters", body=P("""
            Once data is sorted:

            - binary search finds things in O(log n);
            - duplicates sit next to each other;
            - the smallest and largest are at the ends;
            - "top 10" is just a slice.

            Comparison sorts can't beat O(n log n) in general, so that's the speed to aim for.
        """)),
        dict(heading="Bubble sort", body=P("""
            Compare each pair of neighbours and swap them if they're in the wrong order. After one pass the largest item has "bubbled" to the end:

            ```
            def bubble_sort(items):
                n = len(items)
                for end in range(n - 1, 0, -1):
                    swapped = False
                    for i in range(end):
                        if items[i] > items[i + 1]:
                            items[i], items[i + 1] = items[i + 1], items[i]
                            swapped = True
                    if not swapped:
                        break
            ```

            O(n²) in the worst case; O(n) if the list is already sorted (thanks to `swapped`).
        """)),
        dict(heading="Insertion sort", body=P("""
            Like sorting playing cards in your hand: take the next card and slide it left past bigger cards.

            ```
            [5 | 2, 9, 1]  →  [2, 5 | 9, 1]  →  [2, 5, 9 | 1]  →  [1, 2, 5, 9]
            ```

            O(n²) in the worst case, but very fast on **nearly sorted** or small lists, which is why Python's sort uses it for small pieces.
        """)),
        dict(heading="Merge sort", body=P("""
            **Divide and conquer**: split, sort each half, merge.

            ```
            def merge_sort(items):
                if len(items) <= 1:
                    return items
                mid = len(items) // 2
                left = merge_sort(items[:mid])
                right = merge_sort(items[mid:])
                return merge(left, right)
            ```

            Splitting takes log n levels, and each level merges n items in total: O(n log n). It needs O(n) extra space for the merged lists.
        """)),
        dict(heading="sorted(), stability and keys", body=P("""
            Python's `sorted()` and `list.sort()` use **Timsort**: O(n log n), and very fast on real data.

            ```
            sorted(words, key=len)                       # by length
            sorted(people, key=lambda p: p["age"], reverse=True)
            sorted(pairs, key=lambda p: (p[1], p[0]))    # by score, then name
            ```

            It's **stable**: items that compare equal keep their original order, so you can sort by one key, then another.
        """)),
    ],
    examples=[
        example("Bubble sort", '''
            def bubble_sort(items):
                n = len(items)
                for end in range(n - 1, 0, -1):
                    swapped = False
                    for i in range(end):
                        if items[i] > items[i + 1]:
                            items[i], items[i + 1] = items[i + 1], items[i]
                            swapped = True
                    if not swapped:
                        break

            nums = [5, 1, 4, 2, 8]
            bubble_sort(nums)
            print(nums)
        ''', "[1, 2, 4, 5, 8]", [
            "Sorts in place.",
            "How many items.",
            "Each pass stops one earlier.",
            "Track whether anything moved.",
            "Compare each neighbour pair.",
            "Wrong order?",
            "Swap them.",
            "Note the swap.",
            "No swaps: already sorted.",
            "Stop early.",
            "Some numbers.",
            "Sort.",
            "Sorted.",
        ]),
        example("Watching insertion sort", '''
            def insertion_sort(items):
                for i in range(1, len(items)):
                    current = items[i]
                    j = i - 1
                    while j >= 0 and items[j] > current:
                        items[j + 1] = items[j]
                        j -= 1
                    items[j + 1] = current
                    print(items)

            insertion_sort([5, 2, 9, 1])
        ''', "[2, 5, 9, 1]\n[2, 5, 9, 1]\n[1, 2, 5, 9]", [
            "Sorts in place, showing each step.",
            "Each item after the first.",
            "The item to place.",
            "Look to its left.",
            "Bigger items...",
            "...move right.",
            "Keep going left.",
            "Place the item.",
            "Show the list.",
            "Watch it grow sorted from the left.",
        ]),
        example("Merge sort", '''
            def merge(left, right):
                result = []
                i = j = 0
                while i < len(left) and j < len(right):
                    if left[i] <= right[j]:
                        result.append(left[i])
                        i += 1
                    else:
                        result.append(right[j])
                        j += 1
                return result + left[i:] + right[j:]

            def merge_sort(items):
                if len(items) <= 1:
                    return items
                mid = len(items) // 2
                return merge(merge_sort(items[:mid]), merge_sort(items[mid:]))

            print(merge_sort([38, 27, 43, 3, 9, 82, 10]))
        ''', "[3, 9, 10, 27, 38, 43, 82]", [
            "Combine two sorted lists.",
            "The merged result.",
            "A position in each list.",
            "While both have items left...",
            "...take the smaller front item.",
            "From the left list.",
            "Move on.",
            "Otherwise...",
            "...from the right list.",
            "Move on.",
            "Add whatever is left over.",
            "Sort by dividing.",
            "One item or none is already sorted.",
            "Return it.",
            "Split in half.",
            "Sort both halves, then merge them.",
            "Sorted.",
        ]),
        example("Counting comparisons", '''
            def bubble_comparisons(items):
                items = items[:]
                count = 0
                for end in range(len(items) - 1, 0, -1):
                    for i in range(end):
                        count += 1
                        if items[i] > items[i + 1]:
                            items[i], items[i + 1] = items[i + 1], items[i]
                return count

            for n in [10, 20, 40]:
                print(n, bubble_comparisons(list(range(n, 0, -1))))
        ''', "10 45\n20 190\n40 780", [
            "Count bubble sort's comparisons.",
            "Work on a copy.",
            "Start at zero.",
            "Each pass.",
            "Each pair.",
            "One comparison.",
            "Wrong order?",
            "Swap.",
            "The total.",
            "Three reversed lists.",
            "Doubling n roughly quadruples the work: O(n²).",
        ]),
        example("sorted() with keys", '''
            players = [("Ana", 72), ("Bo", 91), ("Cy", 72), ("Dee", 85)]
            print(sorted(players, key=lambda p: p[1], reverse=True))
            print(sorted(players, key=lambda p: (-p[1], p[0]))[:2])
            print(sorted(["kiwi", "fig", "banana", "date"], key=len))
        ''', "[('Bo', 91), ('Dee', 85), ('Ana', 72), ('Cy', 72)]\n[('Bo', 91), ('Dee', 85)]\n['fig', 'kiwi', 'date', 'banana']", [
            "Names and scores.",
            "By score, highest first; Ana stays before Cy (stable).",
            "By score down, then name: the top two.",
            "By length; kiwi stays before date (stable).",
        ]),
    ],
    applications=[
        dict(title="Leaderboards", body="Sort scores highest first, ties by name."),
        dict(title="Search preparation", body="Sort once so binary search can be used."),
        dict(title="Finding duplicates", body="After sorting, equal items are next to each other."),
        dict(title="Reports", body="Sort sales by date, then by amount, using a stable sort."),
    ],
    comparison=dict(
        title="Sorting algorithms compared",
        intro="Speed, memory and stability.",
        columns=["Algorithm", "Best", "Worst", "Extra space", "Stable"],
        rows=[
            ["Bubble sort", "O(n)", "O(n²)", "O(1)", "yes"],
            ["Insertion sort", "O(n)", "O(n²)", "O(1)", "yes"],
            ["Merge sort", "O(n log n)", "O(n log n)", "O(n)", "yes"],
            ["sorted() / sort()", "O(n)", "O(n log n)", "O(n)", "yes"],
        ],
    ),
    mistakes=[
        mistake("Writing your own sort in real code", '''
            bubble_sort(customers)          # slow and easy to get wrong
        ''', '''
            customers.sort(key=lambda c: c.name)
        ''', "Hand-written sorts are for learning; use sorted() in practice."),
        mistake("Forgetting merge's leftovers", '''
            return result                   # loses the rest of one list
        ''', '''
            return result + left[i:] + right[j:]
        ''', "When one list runs out, add the rest of the other."),
        mistake("No base case in merge sort", '''
            def merge_sort(items):
                mid = len(items) // 2       # recurses forever
        ''', '''
            def merge_sort(items):
                if len(items) <= 1:
                    return items
        ''', "A list of one item is already sorted."),
        mistake("Sorting twice instead of using a tuple key", '''
            sorted(sorted(p, key=name), key=score)   # works, but confusing
        ''', '''
            sorted(p, key=lambda x: (x.score, x.name))
        ''', "A tuple key sorts by several things at once."),
    ],
    best=[
        "Use sorted() or list.sort() in real programs.",
        "Use key= instead of writing comparisons.",
        "Use a tuple key for several sort orders.",
        "Know insertion sort is good for small or nearly sorted data.",
        "Remember merge sort is O(n log n) but uses extra memory.",
    ],
    summary=[
        "Sorted data is easier to search and analyse.",
        "Bubble sort swaps neighbours: O(n²).",
        "Insertion sort slides each item into place: O(n²), fast on nearly sorted data.",
        "Merge sort splits and merges: O(n log n).",
        "sorted() is fast and stable; use key= to choose the order.",
    ],
    quiz=[
        output('''
            items = [3, 1, 2]
            for i in range(len(items) - 1):
                if items[i] > items[i + 1]:
                    items[i], items[i + 1] = items[i + 1], items[i]
            print(items)
        ''', ["[1, 2, 3]", "[1, 3, 2]", "[3, 1, 2]"], 0, "One bubble pass: swap 3 and 1, then 3 and 2.",
            whys={1: "3 keeps moving right.", 2: "The pass swaps items."}, topic="Bubble sort"),
        output('''
            def merge(a, b):
                result = []
                i = j = 0
                while i < len(a) and j < len(b):
                    if a[i] <= b[j]:
                        result.append(a[i])
                        i += 1
                    else:
                        result.append(b[j])
                        j += 1
                return result + a[i:] + b[j:]
            print(merge([1, 4, 9], [2, 3, 10, 12]))
        ''', ["[1, 2, 3, 4, 9, 10, 12]", "[1, 4, 9, 2, 3, 10, 12]", "[1, 2, 3, 4, 9]"], 0, "Merging takes the smaller front item each time, then adds the leftovers.",
            whys={1: "Merge interleaves in order.", 2: "The leftovers 10 and 12 are added."}, topic="Merge sort"),
        output('''
            words = ["bb", "a", "cc", "d"]
            print(sorted(words, key=len))
        ''', ["['a', 'd', 'bb', 'cc']", "['a', 'bb', 'cc', 'd']", "['d', 'a', 'cc', 'bb']"], 0, "By length; equal lengths keep their original order (stable).",
            whys={1: "That's alphabetical order.", 2: "a came before d originally."}, topic="sorted(), stability and keys"),
        output('''
            items = [4, 3, 8]
            current = items[1]
            j = 0
            while j >= 0 and items[j] > current:
                items[j + 1] = items[j]
                j -= 1
            items[j + 1] = current
            print(items)
        ''', ["[3, 4, 8]", "[4, 3, 8]", "[4, 4, 8]"], 0, "One insertion step: 3 slides left past 4.",
            whys={1: "3 is moved before 4.", 2: "3 is dropped into the gap afterwards."}, topic="Insertion sort"),
        choice("What is merge sort's time complexity?", ["O(n log n)", "O(n²)", "O(n)", "O(log n)"], 0,
               "log n levels of splitting, n work per level.", whys={1: "That's bubble or insertion sort.", 2: "Sorting needs more than one pass.", 3: "It must look at every item."}, topic="Merge sort"),
        choice("What does it mean that Python's sort is stable?", ["Equal items keep their original order", "It never crashes", "It always takes the same time", "It sorts in place"], 0,
               "Stability lets you sort by several keys in turn.", whys={1: "That's not what stable means.", 2: "Speed depends on the data.", 3: "sorted() makes a copy."}, topic="sorted(), stability and keys"),
        error('''
            def merge_sort(items):
                mid = len(items) // 2
                return merge_sort(items[:mid]) + merge_sort(items[mid:])
            merge_sort([3, 1])
        ''', 2, "There's no base case, so it keeps calling itself on empty lists.", raises="RecursionError", topic="Merge sort"),
        blanks("Complete bubble sort's inner step so it prints `[1, 2, 5]`.", '''
            items = [5, 2, 1]
            for end in range(len(items) - 1, 0, -1):
                for i in range(end):
                    if items[i] ___ items[i + 1]:
                        items[i], items[i + 1] = items[i + 1], items[___]
            print(items)
        ''', [">", "i", "<", "end"], [">", "i"], "Swap when the left one is bigger.", expect="[1, 2, 5]", topic="Bubble sort"),
        match([["Bubble sort", "Swaps neighbours, O(n²)"], ["Insertion sort", "Slides each item into a sorted part"], ["Merge sort", "Splits, sorts halves, merges: O(n log n)"], ["sorted()", "Timsort: fast and stable"]],
              prompt="Match each algorithm to its description.", topic="Why sorting matters"),
        arrange("Arrange the lines so the program prints players by score, highest first: `['Bo', 'Ana', 'Cy']`.", ['players = [("Ana", 70), ("Bo", 90), ("Cy", 50)]', "ordered = sorted(players, key=lambda p: p[1], reverse=True)", "print([name for name, score in ordered])"],
                "Data, sort with a key, print the names.", expect="['Bo', 'Ana', 'Cy']", topic="sorted(), stability and keys"),
        write("Sort `[(\"Bo\", 3), (\"Ana\", 5), (\"Cy\", 3)]` by score (lowest first), then name, and print it: `[('Bo', 3), ('Cy', 3), ('Ana', 5)]`.", "[('Bo', 3), ('Cy', 3), ('Ana', 5)]", '''
            pairs = [("Bo", 3), ("Ana", 5), ("Cy", 3)]
            print(sorted(pairs, key=lambda p: (p[1], p[0])))
        ''', "key=lambda p: (p[1], p[0])", topic="sorted(), stability and keys"),
    ],
    tasks=[
        task("easy", "Bubble sort", "Write `bubble_sort(items)` that sorts the list in place by swapping neighbours:\n\n```\n[1, 2, 4, 5, 8]\n['ant', 'bee', 'cat']\n```",
             requirements=["Don't use sort() or sorted()."], constraints=MOD, starter="",
             solution="def bubble_sort(items):\n    for end in range(len(items) - 1, 0, -1):\n        for i in range(end):\n            if items[i] > items[i + 1]:\n                items[i], items[i + 1] = items[i + 1], items[i]\n\n\nnums = [5, 1, 4, 2, 8]\nwords = ['cat', 'ant', 'bee']\nbubble_sort(nums)\nbubble_sort(words)\nprint(nums)\nprint(words)", out="[1, 2, 4, 5, 8]\n['ant', 'bee', 'cat']",
             tests=[T("cases", "[(lambda x: (bubble_sort(x), x)[1])([]), (lambda x: (bubble_sort(x), x)[1])([3, 3, 1])]", [[], [1, 3, 3]], hidden=True), T("no builtins", "_calls('sorted') == 0 and '.sort(' not in _SOURCE", True, hidden=True)], hints=["Compare items[i] and items[i + 1].", "Swap with a, b = b, a."]),
        task("easy", "Insertion sort", "Write `insertion_sort(items)` that sorts the list in place by sliding each item left into position:\n\n```\n[1, 2, 5, 9]\n[2, 3, 7, 11, 13]\n```",
             requirements=["Don't use sort() or sorted()."], constraints=MOD, starter="",
             solution="def insertion_sort(items):\n    for i in range(1, len(items)):\n        current = items[i]\n        j = i - 1\n        while j >= 0 and items[j] > current:\n            items[j + 1] = items[j]\n            j -= 1\n        items[j + 1] = current\n\n\na = [5, 2, 9, 1]\nb = [13, 7, 2, 11, 3]\ninsertion_sort(a)\ninsertion_sort(b)\nprint(a)\nprint(b)", out="[1, 2, 5, 9]\n[2, 3, 7, 11, 13]",
             tests=[T("cases", "[(lambda x: (insertion_sort(x), x)[1])([2, 1]), (lambda x: (insertion_sort(x), x)[1])(list('dcba'))]", [[1, 2], ["a", "b", "c", "d"]], hidden=True), T("no builtins", "_calls('sorted') == 0 and '.sort(' not in _SOURCE", True, hidden=True)], hints=["Save items[i], then shift bigger items right.", "Drop it in at j + 1."]),
        task("easy", "Merge two sorted lists", "Write `merge(left, right)` that merges two sorted lists into one sorted list in O(n):\n\n```\n[1, 2, 3, 5, 8, 13]\n[4, 5, 6]\n```",
             requirements=["Don't sort the result."], constraints=MOD, starter="",
             solution="def merge(left, right):\n    result = []\n    i = j = 0\n    while i < len(left) and j < len(right):\n        if left[i] <= right[j]:\n            result.append(left[i])\n            i += 1\n        else:\n            result.append(right[j])\n            j += 1\n    return result + left[i:] + right[j:]\n\n\nprint(merge([1, 3, 8], [2, 5, 13]))\nprint(merge([], [4, 5, 6]))", out="[1, 2, 3, 5, 8, 13]\n[4, 5, 6]",
             tests=[T("cases", "[merge([5], []), merge([1, 1], [1])]", [[5], [1, 1, 1]], hidden=True), T("no sort", "_calls('sorted') == 0", True, hidden=True)], hints=["Take the smaller front item each time.", "Add the leftovers at the end."]),
        task("easy", "Sort with keys", "Use sorted() to print the cities by population (largest first), then alphabetically by name:\n\n```\n['London', 'Leeds', 'York']\n['Leeds', 'London', 'York']\n```",
             requirements=["Use key= and reverse=."], constraints=MOD, starter='CITIES = [("York", 200), ("London", 8900), ("Leeds", 790)]\n',
             solution='CITIES = [("York", 200), ("London", 8900), ("Leeds", 790)]\nprint([name for name, people in sorted(CITIES, key=lambda c: c[1], reverse=True)])\nprint([name for name, people in sorted(CITIES)])', out="['London', 'Leeds', 'York']\n['Leeds', 'London', 'York']",
             tests=[T("sorted", "_calls('sorted') >= 2", True, hidden=True)], hints=["key=lambda c: c[1]", "Tuples sort by their first item by default."]),
        task("easy", "Stop early", "Add a `swapped` flag to bubble sort so it stops when a pass makes no swaps, and count the passes. An already-sorted list needs just one pass:\n\n```\n[1, 2, 3, 4, 5] in 1 passes\n[1, 2, 3, 4, 5] in 4 passes\n```",
             requirements=["Return the number of passes."], constraints=MOD, starter="",
             solution='def bubble_sort(items):\n    passes = 0\n    for end in range(len(items) - 1, 0, -1):\n        passes += 1\n        swapped = False\n        for i in range(end):\n            if items[i] > items[i + 1]:\n                items[i], items[i + 1] = items[i + 1], items[i]\n                swapped = True\n        if not swapped:\n            break\n    return passes\n\n\nfor data in [[1, 2, 3, 4, 5], [5, 4, 3, 2, 1]]:\n    passes = bubble_sort(data)\n    print(f"{data} in {passes} passes")',
             out="[1, 2, 3, 4, 5] in 1 passes\n[1, 2, 3, 4, 5] in 4 passes", tests=[T("passes", "bubble_sort([2, 1, 3])", 2, hidden=True)], hints=["Set swapped = False at the start of each pass.", "break if nothing was swapped."]),
        task("intermediate", "Merge sort", "Write `merge_sort(items)` that returns a new sorted list by splitting, sorting each half recursively and merging:\n\n```\n[3, 9, 10, 27, 38, 43, 82]\n[]\n['a', 'b', 'c']\n```",
             requirements=["Don't use sort() or sorted()."], constraints=MOD, starter="",
             solution="def merge(left, right):\n    result = []\n    i = j = 0\n    while i < len(left) and j < len(right):\n        if left[i] <= right[j]:\n            result.append(left[i])\n            i += 1\n        else:\n            result.append(right[j])\n            j += 1\n    return result + left[i:] + right[j:]\n\n\ndef merge_sort(items):\n    if len(items) <= 1:\n        return items\n    mid = len(items) // 2\n    return merge(merge_sort(items[:mid]), merge_sort(items[mid:]))\n\n\nprint(merge_sort([38, 27, 43, 3, 9, 82, 10]))\nprint(merge_sort([]))\nprint(merge_sort(['c', 'a', 'b']))",
             out="[3, 9, 10, 27, 38, 43, 82]\n[]\n['a', 'b', 'c']", tests=[T("big", "merge_sort(list(range(50, 0, -1))) == list(range(1, 51))", True, hidden=True), T("no builtins", "_calls('sorted') == 0 and '.sort(' not in _SOURCE", True, hidden=True)], hints=["Base case: a list of 0 or 1 items.", "merge(merge_sort(left half), merge_sort(right half))"]),
        task("intermediate", "Count the work", "Write `insertion_shifts(items)` that sorts a copy with insertion sort and returns how many times an item was shifted right. Compare a sorted, a nearly sorted and a reversed list of 10:\n\n```\nsorted: 0\nnearly sorted: 1\nreversed: 45\n```",
             requirements=["Work on a copy."], constraints=MOD, starter="",
             solution='def insertion_shifts(items):\n    items = items[:]\n    shifts = 0\n    for i in range(1, len(items)):\n        current = items[i]\n        j = i - 1\n        while j >= 0 and items[j] > current:\n            items[j + 1] = items[j]\n            j -= 1\n            shifts += 1\n        items[j + 1] = current\n    return shifts\n\n\nnearly = list(range(10))\nnearly[4], nearly[5] = nearly[5], nearly[4]\nfor name, data in [("sorted", list(range(10))), ("nearly sorted", nearly), ("reversed", list(range(10, 0, -1)))]:\n    print(f"{name}: {insertion_shifts(data)}")',
             out="sorted: 0\nnearly sorted: 1\nreversed: 45", tests=[T("shifts", "insertion_shifts([3, 1, 2])", 2, hidden=True)], hints=["Add 1 each time an item moves right.", "Reversed data is the worst case: n(n-1)/2."]),
        task("intermediate", "Sort by several keys", "Sort the runners by time (fastest first) and, for equal times, by name. Print the results table:\n\n```\n1. Bo 21:05\n2. Cy 21:40\n3. Dee 21:40\n4. Ana 22:10\n```",
             requirements=["One sorted call with a tuple key."], constraints=MOD, starter='RUNNERS = [("Dee", "21:40"), ("Ana", "22:10"), ("Cy", "21:40"), ("Bo", "21:05")]\n',
             solution='RUNNERS = [("Dee", "21:40"), ("Ana", "22:10"), ("Cy", "21:40"), ("Bo", "21:05")]\nfor place, (name, time) in enumerate(sorted(RUNNERS, key=lambda r: (r[1], r[0])), start=1):\n    print(f"{place}. {name} {time}")', out="1. Bo 21:05\n2. Cy 21:40\n3. Dee 21:40\n4. Ana 22:10",
             tests=[T("one sort", "_calls('sorted') == 1", True, hidden=True)], hints=["Times like 21:05 sort correctly as text.", "key=lambda r: (r[1], r[0])"]),
        task("intermediate", "Selection sort", "**Selection sort** finds the smallest item in the unsorted part and swaps it to the front, n times. Write `selection_sort(items)` in place and count the swaps that really move something:\n\n```\n[11, 12, 22, 25, 64] with 3 swaps\n```",
             requirements=["Find the smallest position with a loop."], constraints=MOD, starter="",
             solution='def selection_sort(items):\n    swaps = 0\n    for i in range(len(items)):\n        smallest = i\n        for j in range(i + 1, len(items)):\n            if items[j] < items[smallest]:\n                smallest = j\n        if smallest != i:\n            items[i], items[smallest] = items[smallest], items[i]\n            swaps += 1\n    return swaps\n\n\nnums = [64, 25, 12, 22, 11]\nswaps = selection_sort(nums)\nprint(f"{nums} with {swaps} swaps")',
             out="[11, 12, 22, 25, 64] with 3 swaps", tests=[T("sorted", "(lambda x: (selection_sort(x), x))([1, 2, 3])", [0, [1, 2, 3]], hidden=True)], hints=["smallest starts at i.", "Only swap if smallest != i."]),
        task("intermediate", "Stable sort in two steps", "Python's sort is stable. Sort the books by author, then (with a second, stable sort) by year, so books from the same year stay in author order:\n\n```\n1997 Pullman\n1997 Rowling\n2003 Haddon\n2003 Pullman\n```",
             requirements=["Two sort() calls: author first, then year."], constraints=MOD, starter='BOOKS = [("Rowling", 1997), ("Pullman", 2003), ("Haddon", 2003), ("Pullman", 1997)]\n',
             solution='BOOKS = [("Rowling", 1997), ("Pullman", 2003), ("Haddon", 2003), ("Pullman", 1997)]\nBOOKS.sort(key=lambda b: b[0])\nBOOKS.sort(key=lambda b: b[1])\nfor author, year in BOOKS:\n    print(year, author)', out="1997 Pullman\n1997 Rowling\n2003 Haddon\n2003 Pullman",
             tests=[T("two sorts", "_SOURCE.count('.sort(') == 2", True, hidden=True)], hints=["Sort by the less important key first.", "The second sort keeps ties in the first sort's order."]),
        task("advanced", "Counting sort", "For small whole numbers you can beat O(n log n): **counting sort** counts how many of each value there are (O(n + k)). Write `counting_sort(items, max_value)` that returns a new sorted list using a list of counts:\n\n```\n[0, 1, 1, 2, 3, 3, 3, 5]\n[]\n```",
             requirements=["No comparisons between items."], constraints=MOD, starter="",
             solution="def counting_sort(items, max_value):\n    counts = [0] * (max_value + 1)\n    for x in items:\n        counts[x] += 1\n    result = []\n    for value, count in enumerate(counts):\n        result.extend([value] * count)\n    return result\n\n\nprint(counting_sort([3, 1, 0, 3, 5, 2, 1, 3], 5))\nprint(counting_sort([], 9))",
             out="[0, 1, 1, 2, 3, 3, 3, 5]\n[]", tests=[T("dice", "counting_sort([6, 1, 6, 2], 6)", [1, 2, 6, 6], hidden=True), T("no sort", "_calls('sorted') == 0 and '.sort(' not in _SOURCE", True, hidden=True)], hints=["counts[x] += 1 for every item.", "Then add each value count times."]),
        task("advanced", "Compare the algorithms", "Count the comparisons each algorithm makes on the same reversed list of n items, for n = 8, 16 and 32. Merge sort's grow like n log n, the others like n²:\n\n```\n8: bubble 28, insertion 28, merge 12\n16: bubble 120, insertion 120, merge 32\n32: bubble 496, insertion 496, merge 80\n```",
             requirements=["Each function counts comparisons on a copy and returns the count."], constraints=MOD, starter="",
             solution='def bubble(items):\n    items = items[:]\n    count = 0\n    for end in range(len(items) - 1, 0, -1):\n        for i in range(end):\n            count += 1\n            if items[i] > items[i + 1]:\n                items[i], items[i + 1] = items[i + 1], items[i]\n    return count\n\n\ndef insertion(items):\n    items = items[:]\n    count = 0\n    for i in range(1, len(items)):\n        current = items[i]\n        j = i - 1\n        while j >= 0:\n            count += 1\n            if items[j] <= current:\n                break\n            items[j + 1] = items[j]\n            j -= 1\n        items[j + 1] = current\n    return count\n\n\ndef merge_count(items):\n    if len(items) <= 1:\n        return items, 0\n    mid = len(items) // 2\n    left, a = merge_count(items[:mid])\n    right, b = merge_count(items[mid:])\n    result, count = [], a + b\n    i = j = 0\n    while i < len(left) and j < len(right):\n        count += 1\n        if left[i] <= right[j]:\n            result.append(left[i])\n            i += 1\n        else:\n            result.append(right[j])\n            j += 1\n    return result + left[i:] + right[j:], count\n\n\nfor n in [8, 16, 32]:\n    data = list(range(n, 0, -1))\n    print(f"{n}: bubble {bubble(data)}, insertion {insertion(data)}, merge {merge_count(data)[1]}")',
             out="8: bubble 28, insertion 28, merge 12\n16: bubble 120, insertion 120, merge 32\n32: bubble 496, insertion 496, merge 80", tests=[T("sorted result", "merge_count([3, 1, 2])[0]", [1, 2, 3], hidden=True)], hints=["Count every comparison of two items.", "merge_count returns (sorted list, comparisons)."]),
        task("advanced", "Top k without sorting everything", "To get the 3 highest scores you don't have to sort all of them. Write `top_k(items, k)` that keeps a small sorted list of the best k seen so far (using bisect.insort and dropping the smallest), so it's O(n log k):\n\n```\n[98, 91, 87]\n[5]\n```",
             requirements=["Don't sort the whole list."], constraints=MOD, starter="import bisect\n",
             solution="import bisect\n\n\ndef top_k(items, k):\n    best = []\n    for x in items:\n        bisect.insort(best, x)\n        if len(best) > k:\n            best.pop(0)\n    return best[::-1]\n\n\nprint(top_k([45, 91, 12, 87, 98, 30, 66], 3))\nprint(top_k([5], 3))",
             out="[98, 91, 87]\n[5]", tests=[T("ties", "top_k([1, 3, 3, 2], 2)", [3, 3], hidden=True), T("no sort", "_calls('sorted') == 0 and '.sort(' not in _SOURCE", True, hidden=True)], hints=["Insert each item into best.", "If best has more than k items, drop best[0] (the smallest)."]),
        task("debugging", "Fix: merge loses items", "The merge forgets the items left over when one list runs out. Fix it:\n\n```\n[1, 2, 3, 4, 7, 9]\n```",
             requirements=["Keep merge's loop."], constraints=MOD, starter="def merge(left, right):\n    result = []\n    i = j = 0\n    while i < len(left) and j < len(right):\n        if left[i] <= right[j]:\n            result.append(left[i])\n            i += 1\n        else:\n            result.append(right[j])\n            j += 1\n    return result\n\n\nprint(merge([1, 4, 7, 9], [2, 3]))\n",
             solution="def merge(left, right):\n    result = []\n    i = j = 0\n    while i < len(left) and j < len(right):\n        if left[i] <= right[j]:\n            result.append(left[i])\n            i += 1\n        else:\n            result.append(right[j])\n            j += 1\n    return result + left[i:] + right[j:]\n\n\nprint(merge([1, 4, 7, 9], [2, 3]))", out="[1, 2, 3, 4, 7, 9]", hints=["After the loop, one list may still have items.", "Add left[i:] and right[j:]."]),
        task("debugging", "Fix: insertion sort's gap", "This insertion sort never places the item in the gap, so values get duplicated. Fix it:\n\n```\n[1, 3, 4, 8]\n```",
             requirements=["Keep the while loop."], constraints=MOD, starter="def insertion_sort(items):\n    for i in range(1, len(items)):\n        current = items[i]\n        j = i - 1\n        while j >= 0 and items[j] > current:\n            items[j + 1] = items[j]\n            j -= 1\n\n\nnums = [4, 3, 8, 1]\ninsertion_sort(nums)\nprint(nums)\n",
             solution="def insertion_sort(items):\n    for i in range(1, len(items)):\n        current = items[i]\n        j = i - 1\n        while j >= 0 and items[j] > current:\n            items[j + 1] = items[j]\n            j -= 1\n        items[j + 1] = current\n\n\nnums = [4, 3, 8, 1]\ninsertion_sort(nums)\nprint(nums)", out="[1, 3, 4, 8]", hints=["After shifting, the gap is at j + 1.", "items[j + 1] = current after the while loop."]),
        task("real-world", "Leaderboard", "Read `name score` lines until `done` (bad lines print `Skipped: LINE`). Print the leaderboard sorted by score (highest first), ties by name, with places, and say who's top:\n\n```\nEntry: Ana 120\nEntry: Bo 95\nEntry: Cy x\nSkipped: Cy x\nEntry: Dee 120\nEntry: done\n1. Ana 120\n2. Dee 120\n3. Bo 95\nTop: Ana\n```",
             requirements=["One sorted() call with a tuple key."], constraints=MOD + INP, stdin="Ana 120\nBo 95\nCy x\nDee 120\ndone\n", starter="",
             solution='entries = []\nwhile True:\n    line = input("Entry: ").strip()\n    if line == "done":\n        break\n    parts = line.split()\n    if len(parts) != 2 or not parts[1].isdigit():\n        print("Skipped:", line)\n        continue\n    entries.append((parts[0], int(parts[1])))\nboard = sorted(entries, key=lambda e: (-e[1], e[0]))\nfor place, (name, score) in enumerate(board, start=1):\n    print(f"{place}. {name} {score}")\nif board:\n    print("Top:", board[0][0])',
             out="Entry: Ana 120\nEntry: Bo 95\nEntry: Cy x\nSkipped: Cy x\nEntry: Dee 120\nEntry: done\n1. Ana 120\n2. Dee 120\n3. Bo 95\nTop: Ana", sample_lines=2,
             tests=[T("other", "run_program('Zed 1\\nAl 2\\ndone\\n').split(chr(10))[-3:]", ["1. Al 2", "2. Zed 1", "Top: Al"], hidden=True)], hints=["key=lambda e: (-e[1], e[0])", "enumerate(board, start=1) gives the places."]),
    ],
    challenge=challenge("Intermediate", "Sort a list of dictionaries",
        "Sort the products by category (A to Z), then by price (lowest first), and print them:\n\n```\ndrinks: tea £1.50\ndrinks: juice £2.10\nfood: soup £3.20\nfood: cake £3.50\n```",
        requirements=["One sorted() call."], constraints=MOD, starter='PRODUCTS = [{"name": "cake", "cat": "food", "price": 3.5}, {"name": "juice", "cat": "drinks", "price": 2.1}, {"name": "soup", "cat": "food", "price": 3.2}, {"name": "tea", "cat": "drinks", "price": 1.5}]\n',
        solution='PRODUCTS = [{"name": "cake", "cat": "food", "price": 3.5}, {"name": "juice", "cat": "drinks", "price": 2.1}, {"name": "soup", "cat": "food", "price": 3.2}, {"name": "tea", "cat": "drinks", "price": 1.5}]\nfor p in sorted(PRODUCTS, key=lambda p: (p["cat"], p["price"])):\n    print(f"{p[\'cat\']}: {p[\'name\']} £{p[\'price\']:.2f}")',
        out="drinks: tea £1.50\ndrinks: juice £2.10\nfood: soup £3.20\nfood: cake £3.50", tests=[T("one sort", "_calls('sorted') == 1", True, hidden=True)],
        hints=["key=lambda p: (p[\"cat\"], p[\"price\"])", "Format the price with :.2f."]),
)

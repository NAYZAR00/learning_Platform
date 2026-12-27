"""Module 15, lessons 3-4: Space complexity and Linear search."""
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD

L3 = lesson(
    title="Space complexity",
    minutes=40,
    objectives=[
        "Explain what space complexity measures.",
        "Recognise algorithms that use O(1) extra space.",
        "Recognise algorithms that use O(n) extra space.",
        "Choose between changing data in place and making a copy.",
        "Trade extra memory for faster running time.",
    ],
    intro=P("""
        Time isn't the only cost of a program. Every list, dictionary and copy you make takes memory, and memory runs out: on a phone, on a cheap server, or when the data is a billion rows.

        **Space complexity** uses Big O to describe how much extra memory an algorithm needs as its input grows. Often you can trade one cost for the other: use more memory to go faster, or a little more time to save memory.
    """),
    definition=P("""
        **Space complexity** is the Big O of the **extra** memory an algorithm uses, beyond the input itself:

        ```
        def total(items):          # O(1) extra space: one number
            result = 0
            for x in items:
                result += x
            return result

        def doubled(items):        # O(n) extra space: a new list of n items
            return [x * 2 for x in items]
        ```
    """),
    why=P("""
        - **Big data**: an O(n) copy of a huge file may not fit in memory.
        - **Small devices**: phones and microcontrollers have little memory.
        - **Speed trade-offs**: a dictionary costs memory but can make lookups O(1).
    """),
    how=P("""
        1. Ignore the input itself; count what the algorithm **creates**.
        2. A fixed number of variables is O(1).
        3. A new list, set or dict that grows with n is O(n).
        4. A grid of n by n is O(n²).
        5. Remember that slices and `sorted()` make copies; `list.sort()` and `reverse()` don't.
    """),
    syntax=dict(
        code=D('''
            def reverse_copy(items):
                return items[::-1]

            def reverse_in_place(items):
                left, right = 0, len(items) - 1
                while left < right:
                    items[left], items[right] = items[right], items[left]
                    left += 1
                    right -= 1

            nums = [1, 2, 3, 4]
            print(reverse_copy(nums), nums)
            reverse_in_place(nums)
            print(nums)
        '''),
        notes=[
            "A copy...",
            "...uses O(n) extra space.",
            "In place...",
            "...uses two index variables: O(1) extra space.",
            "Until they meet...",
            "...swap the ends...",
            "...and move inwards.",
            "...",
            "Some data.",
            "[4, 3, 2, 1] [1, 2, 3, 4]: the original is unchanged.",
            "Change the list itself.",
            "[4, 3, 2, 1]",
        ],
    ),
    explanation=[
        dict(heading="What space complexity measures", body=P("""
            Space complexity counts the memory an algorithm **adds**, as a function of n:

            - a few counters and totals: O(1)
            - a result list, a set of seen items, a copy: O(n)
            - a table of every pair: O(n²)

            The input itself usually isn't counted, because you had to store it anyway.
        """)),
        dict(heading="O(1) extra space", body=P("""
            An algorithm uses constant extra space if it only keeps a fixed number of variables, however big the input:

            ```
            def biggest(items):
                best = items[0]          # one variable
                for x in items:
                    if x > best:
                        best = x
                return best
            ```

            Looping over a **generator** is also O(1) space: values are made one at a time.
        """)),
        dict(heading="O(n) extra space", body=P("""
            Anything that stores something for each item is O(n):

            ```
            squares = [x * x for x in items]   # n new numbers
            seen = set()                       # up to n items
            copy = items[:]                    # n references
            ```

            Recursion uses space too: each waiting call is stored, so n nested calls use O(n) space.
        """)),
        dict(heading="In place versus copies", body=P("""
            | Makes a copy (O(n)) | Changes in place (O(1)) |
            |---|---|
            | `sorted(items)` | `items.sort()` |
            | `items[::-1]` | `items.reverse()` |
            | `[x for x in items if x > 0]` | swapping with two indexes |

            In-place changes save memory, but the original is lost. Copies are safer when other code still needs the original.
        """)),
        dict(heading="Trading space for time", body=P("""
            Often extra memory buys speed:

            ```
            # O(n²) time, O(1) space
            any(items[i] == items[j] for i in range(len(items)) for j in range(i + 1, len(items)))

            # O(n) time, O(n) space
            len(set(items)) < len(items)
            ```

            **Caching** (remembering results you've already worked out) is the same trade: memory for time.
        """)),
    ],
    examples=[
        example("Constant extra space", '''
            def average(items):
                total = 0
                count = 0
                for x in items:
                    total += x
                    count += 1
                return total / count

            print(average([4, 8, 6]), average(range(1, 1001)))
        ''', "6.0 500.5", [
            "Only two extra variables...",
            "...a total...",
            "...and a count.",
            "However long the input...",
            "...the extra memory...",
            "...stays the same: O(1).",
            "The result.",
            "Works on a range without building a list.",
        ]),
        example("Linear extra space", '''
            def running_totals(items):
                result = []
                total = 0
                for x in items:
                    total += x
                    result.append(total)
                return result

            print(running_totals([3, 1, 4, 1, 5]))
        ''', "[3, 4, 8, 9, 14]", [
            "A new list...",
            "...that grows with the input: O(n).",
            "One number.",
            "For each item...",
            "...add it...",
            "...and store the running total.",
            "n stored values.",
            "Five totals.",
        ]),
        example("Copy or change in place", '''
            scores = [42, 17, 88, 5]
            ordered = sorted(scores)
            print(scores, ordered)
            scores.sort()
            print(scores)
            scores.reverse()
            print(scores)
        ''', "[42, 17, 88, 5] [5, 17, 42, 88]\n[5, 17, 42, 88]\n[88, 42, 17, 5]", [
            "Some scores.",
            "sorted() makes a new list: O(n) space.",
            "The original is unchanged.",
            "sort() changes the list itself.",
            "No copy.",
            "reverse() is in place too.",
            "Reversed.",
        ]),
        example("Generators save space", '''
            import sys

            as_list = [x * x for x in range(10000)]
            as_gen = (x * x for x in range(10000))
            print(sum(as_list) == sum(as_gen))
            print(sys.getsizeof(as_list) > 50000, sys.getsizeof(as_gen) < 500)
        ''', "True\nTrue True", [
            "For measuring objects.",
            "A list stores all 10 000 squares.",
            "A generator stores none of them.",
            "Same total.",
            "The list is big; the generator stays tiny.",
        ]),
        example("Memory for speed", '''
            def has_dup_slow(items):
                for i in range(len(items)):
                    for j in range(i + 1, len(items)):
                        if items[i] == items[j]:
                            return True
                return False

            def has_dup_fast(items):
                return len(set(items)) < len(items)

            data = [5, 3, 9, 3]
            print(has_dup_slow(data), has_dup_fast(data))
        ''', "True True", [
            "O(n²) time, O(1) space.",
            "Every i...",
            "...against every later j.",
            "A match?",
            "Found one.",
            "None found.",
            "O(n) time, O(n) space...",
            "...a set of up to n items.",
            "Some data.",
            "Same answer, different trade-offs.",
        ]),
    ],
    applications=[
        dict(title="Large files", body="Read a file line by line (O(1)) instead of all at once (O(n))."),
        dict(title="Sorting", body="list.sort() when the original order isn't needed."),
        dict(title="Caching", body="Store answers to slow calculations to reuse them."),
        dict(title="Streaming data", body="Generators process sensor readings or logs without storing them all."),
    ],
    comparison=dict(
        title="Common operations and the extra space they use",
        intro="What each one creates.",
        columns=["Operation", "Extra space"],
        rows=[
            ["A total or counter", "O(1)"],
            ["items.sort(), items.reverse()", "O(1)"],
            ["sorted(items), items[:], items[::-1]", "O(n)"],
            ["set(items), a dict of counts", "O(n)"],
            ["A generator expression", "O(1)"],
            ["A table of all pairs", "O(n²)"],
        ],
    ),
    mistakes=[
        mistake("Reading a whole huge file into memory", '''
            lines = open("log.txt").readlines()   # O(n) space
            for line in lines: ...
        ''', '''
            with open("log.txt") as f:
                for line in f: ...                # O(1) space
        ''', "Loop over the file directly to read one line at a time."),
        mistake("Copying when you didn't need to", '''
            for x in items[:]:      # a full copy just to loop
                print(x)
        ''', '''
            for x in items:
                print(x)
        ''', "Only copy when you change the list while looping."),
        mistake("Expecting sort() to return the list", '''
            ordered = items.sort()   # None
        ''', '''
            items.sort()             # in place
            ordered = sorted(items)  # or a copy
        ''', "In-place methods return None."),
        mistake("Forgetting the original is gone", '''
            def top3(items):
                items.sort(reverse=True)   # changes the caller's list!
                return items[:3]
        ''', '''
            def top3(items):
                return sorted(items, reverse=True)[:3]
        ''', "Don't change data in place that the caller still needs."),
    ],
    best=[
        "Count only the memory the algorithm creates.",
        "Use generators and file iteration for big data.",
        "Sort and reverse in place when the original isn't needed.",
        "Use extra memory on purpose, when it buys real speed.",
        "Don't change a caller's data in place without saying so.",
    ],
    summary=[
        "Space complexity is the Big O of extra memory.",
        "A fixed number of variables is O(1).",
        "New lists, sets and dicts that grow with n are O(n).",
        "sort() and reverse() are in place; sorted() and slices copy.",
        "More memory can buy less time, and the other way round.",
    ],
    quiz=[
        output('''
            items = [3, 1, 2]
            result = items.sort()
            print(result, items)
        ''', ["None [1, 2, 3]", "[1, 2, 3] [1, 2, 3]", "None [3, 1, 2]"], 0, "sort() works in place and returns None.",
            whys={1: "sort() returns None.", 2: "The list itself was sorted."}, topic="In place versus copies"),
        output('''
            a = [1, 2, 3]
            b = a[::-1]
            b.append(0)
            print(a, b)
        ''', ["[1, 2, 3] [3, 2, 1, 0]", "[3, 2, 1, 0] [3, 2, 1, 0]", "[1, 2, 3, 0] [3, 2, 1]"], 0, "The slice made a separate copy.",
            whys={1: "a isn't changed by the slice.", 2: "append changes b only."}, topic="In place versus copies"),
        output('''
            gen = (x * 2 for x in range(5))
            print(sum(gen), sum(gen))
        ''', ["20 0", "20 20", "10 10"], 0, "A generator stores nothing and is used up after one pass.",
            whys={1: "The generator is empty the second time.", 2: "0+2+4+6+8 is 20."}, topic="O(1) extra space"),
        output('''
            def pairs(n):
                return [(i, j) for i in range(n) for j in range(n)]
            print(len(pairs(3)), len(pairs(10)))
        ''', ["9 100", "6 20", "3 10"], 0, "Storing every pair needs n² entries: O(n²) space.",
            whys={1: "Pairs multiply, they don't add.", 2: "There are n × n pairs."}, topic="What space complexity measures"),
        choice("What extra space does `[x * 2 for x in items]` use?", ["O(n)", "O(1)", "O(n²)", "O(log n)"], 0,
               "It builds a new list with one value per item.", whys={1: "It stores n new values.", 2: "One value per item, not per pair.", 3: "It doesn't halve anything."}, topic="O(n) extra space"),
        choice("Which trade does `len(set(items)) < len(items)` make compared with checking every pair?", ["More memory for less time", "Less memory for more time", "Less memory and less time", "No difference"], 0,
               "The set uses O(n) space but the check is O(n) time instead of O(n²).", whys={1: "It uses more memory.", 2: "The set costs memory.", 3: "Both time and space change."}, topic="Trading space for time"),
        error('''
            items = [4, 2, 9]
            ordered = items.sort()
            print(ordered[0])
        ''', 2, "sort() returns None, so ordered is None.", raises="TypeError", topic="In place versus copies"),
        blanks("Complete the code so the list is reversed in place, without a copy.", '''
            nums = [1, 2, 3]
            nums.___()
            print(nums, ___(nums) is nums)
        ''', ["reverse", "list", "reversed", "sorted"], ["reverse", "list"], "reverse() changes the list; list(...) makes a new one.", expect="[3, 2, 1] False", topic="In place versus copies"),
        match([["total = 0 in a loop", "O(1) extra space"], ["seen = set() of the items", "O(n) extra space"], ["a grid of every pair", "O(n²) extra space"], ["items.sort()", "In place"]],
              prompt="Match each piece of code to the extra space it uses.", topic="What space complexity measures"),
        arrange("Arrange the lines so the program finds the largest number with O(1) extra space and prints `9`.", ["nums = [4, 9, 2]", "best = nums[0]", "for x in nums:", "    if x > best:", "        best = x", "print(best)"],
                "One variable, one loop.", expect="9", topic="O(1) extra space"),
        write("Print the sum of the squares of 1 to 100 using a generator expression (O(1) extra space): `338350`.", "338350", '''
            print(sum(x * x for x in range(1, 101)))
        ''', "sum(x * x for x in range(1, 101))", topic="O(1) extra space"),
    ],
    tasks=[
        task("easy", "Constant-space count", "Write `count_even(items)` that counts the even numbers with a single counter (no new list) and print it:\n\n```\n3\n```",
             requirements=["Don't build a list."], constraints=MOD, starter="NUMS = [4, 7, 10, 3, 8]\n",
             solution="NUMS = [4, 7, 10, 3, 8]\n\n\ndef count_even(items):\n    count = 0\n    for x in items:\n        if x % 2 == 0:\n            count += 1\n    return count\n\n\nprint(count_even(NUMS))", out="3",
             tests=[T("range", "count_even(range(10))", 5, hidden=True), T("no list", "not _has('ListComp')", True, hidden=True)], hints=["count = 0", "Add 1 for each even number."]),
        task("easy", "In place or copy", "Print a sorted copy of SCORES while keeping the original, then sort SCORES in place:\n\n```\nCopy: [5, 17, 42, 88]\nOriginal: [42, 17, 88, 5]\nAfter sort(): [5, 17, 42, 88]\n```",
             requirements=["Use sorted() then sort()."], constraints=MOD, starter="SCORES = [42, 17, 88, 5]\n",
             solution='SCORES = [42, 17, 88, 5]\nprint("Copy:", sorted(SCORES))\nprint("Original:", SCORES)\nSCORES.sort()\nprint("After sort():", SCORES)', out="Copy: [5, 17, 42, 88]\nOriginal: [42, 17, 88, 5]\nAfter sort(): [5, 17, 42, 88]",
             tests=[T("both", "_calls('sorted') >= 1 and '.sort()' in _SOURCE", True, hidden=True)], hints=["sorted(SCORES) leaves SCORES alone.", "SCORES.sort() changes it."]),
        task("easy", "Running totals", "Write `running_totals(items)` returning a new list of running totals (O(n) extra space):\n\n```\n[2, 5, 9, 14]\n```",
             requirements=["Keep a total variable."], constraints=MOD, starter="",
             solution="def running_totals(items):\n    result = []\n    total = 0\n    for x in items:\n        total += x\n        result.append(total)\n    return result\n\n\nprint(running_totals([2, 3, 4, 5]))", out="[2, 5, 9, 14]",
             tests=[T("empty", "[running_totals([]), running_totals([7])]", [[], [7]], hidden=True)], hints=["Add each item to total.", "Append the total each time."]),
        task("easy", "Generator total", "Print the sum of the cubes of 1 to 1000 using a generator expression instead of a list:\n\n```\n250500250000\n```",
             requirements=["No square brackets."], constraints=MOD, starter="",
             solution="print(sum(x ** 3 for x in range(1, 1001)))", out="250500250000",
             tests=[T("generator", "_has('GeneratorExp') and not _has('ListComp')", True, hidden=True)], hints=["sum(... for x in range(1, 1001))", "x ** 3"]),
        task("easy", "Reverse in place", "Write `reverse_in_place(items)` that swaps from both ends towards the middle (O(1) extra space) and returns nothing:\n\n```\n[5, 4, 3, 2, 1]\n['c', 'b', 'a']\n```",
             requirements=["Don't use slicing or reverse()."], constraints=MOD, starter="",
             solution="def reverse_in_place(items):\n    left, right = 0, len(items) - 1\n    while left < right:\n        items[left], items[right] = items[right], items[left]\n        left += 1\n        right -= 1\n\n\nnums = [1, 2, 3, 4, 5]\nletters = ['a', 'b', 'c']\nreverse_in_place(nums)\nreverse_in_place(letters)\nprint(nums)\nprint(letters)", out="[5, 4, 3, 2, 1]\n['c', 'b', 'a']",
             tests=[T("in place", "(lambda x: (reverse_in_place(x), x))([1, 2])", [None, [2, 1]], hidden=True), T("no slice", "'[::-1]' not in _SOURCE and '.reverse(' not in _SOURCE", True, hidden=True)], hints=["Two indexes: left and right.", "Swap, then move them inwards."]),
        task("intermediate", "Remove in place", "Write `remove_negatives(items)` that removes negative numbers from the list **in place** (O(1) extra space) by copying the kept numbers forward and then deleting the leftover tail:\n\n```\n[3, 7, 2, 9]\n```",
             requirements=["Don't make a new list."], constraints=MOD, starter="",
             solution="def remove_negatives(items):\n    keep = 0\n    for x in items:\n        if x >= 0:\n            items[keep] = x\n            keep += 1\n    del items[keep:]\n\n\nnums = [3, -1, 7, -5, 2, 9, -8]\nremove_negatives(nums)\nprint(nums)", out="[3, 7, 2, 9]",
             tests=[T("same list", "(lambda x: (remove_negatives(x), x))([-1, -2])", [None, []], hidden=True)], hints=["keep is where the next kept number goes.", "del items[keep:] removes the tail."]),
        task("intermediate", "Count without a list", "Read numbers from a generator `readings()` that yields 1000 sensor values, and work out the average and the number above 50 without storing them (O(1) space):\n\n```\nAverage: 49.5\nAbove 50: 490\n```",
             requirements=["One pass with counters."], constraints=MOD, starter="def readings():\n    for i in range(1000):\n        yield i % 100\n",
             solution='def readings():\n    for i in range(1000):\n        yield i % 100\n\n\ntotal = count = above = 0\nfor r in readings():\n    total += r\n    count += 1\n    if r > 50:\n        above += 1\nprint("Average:", total / count)\nprint("Above 50:", above)', out="Average: 49.5\nAbove 50: 490",
             tests=[T("no list", "_calls('list') == 0 and not _has('ListComp')", True, hidden=True)], hints=["Keep a total, a count and an above counter.", "Don't call list(readings())."]),
        task("intermediate", "Space labels", "Fill in SPACE with the extra space each function uses, then print them:\n\n```\nlargest: O(1)\nsquares: O(n)\nall_pairs: O(n²)\nstream_total: O(1)\n```",
             requirements=["Keep the order."], constraints=MOD, starter='def largest(items):\n    best = items[0]\n    for x in items:\n        best = max(best, x)\n    return best\n\n\ndef squares(items):\n    return [x * x for x in items]\n\n\ndef all_pairs(items):\n    return [(a, b) for a in items for b in items]\n\n\ndef stream_total(items):\n    return sum(x for x in items)\n\n\nFUNCS = [largest, squares, all_pairs, stream_total]\nSPACE = {}\n',
             solution='def largest(items):\n    best = items[0]\n    for x in items:\n        best = max(best, x)\n    return best\n\n\ndef squares(items):\n    return [x * x for x in items]\n\n\ndef all_pairs(items):\n    return [(a, b) for a in items for b in items]\n\n\ndef stream_total(items):\n    return sum(x for x in items)\n\n\nFUNCS = [largest, squares, all_pairs, stream_total]\nSPACE = {"largest": "O(1)", "squares": "O(n)", "all_pairs": "O(n²)", "stream_total": "O(1)"}\nfor f in FUNCS:\n    print(f"{f.__name__}: {SPACE[f.__name__]}")',
             out="largest: O(1)\nsquares: O(n)\nall_pairs: O(n²)\nstream_total: O(1)", tests=[T("answers", "[SPACE[f.__name__] for f in FUNCS]", ["O(1)", "O(n)", "O(n²)", "O(1)"], hidden=True)], hints=["A generator expression stores nothing.", "All pairs means n × n tuples."]),
        task("intermediate", "Keep the caller's list", "`top3` sorts the caller's list in place by mistake. Rewrite it with sorted() so the original is unchanged:\n\n```\n[99, 87, 75]\n[75, 99, 12, 87, 40]\n```",
             requirements=["Return the three biggest, largest first."], constraints=MOD, starter="def top3(items):\n    items.sort(reverse=True)\n    return items[:3]\n\n\nSCORES = [75, 99, 12, 87, 40]\nprint(top3(SCORES))\nprint(SCORES)\n",
             solution="def top3(items):\n    return sorted(items, reverse=True)[:3]\n\n\nSCORES = [75, 99, 12, 87, 40]\nprint(top3(SCORES))\nprint(SCORES)", out="[99, 87, 75]\n[75, 99, 12, 87, 40]",
             tests=[T("unchanged", "(lambda x: (top3(x), x))([1, 3, 2])", [[3, 2, 1], [1, 3, 2]], hidden=True)], hints=["sorted() returns a new list.", "Slice off the first three."]),
        task("intermediate", "Cache the answers", "`slow_square` is expensive. Write `cached_square(n)` that stores answers in the dictionary CACHE and only calls slow_square for new numbers. Print the answers and how many slow calls happened:\n\n```\n[16, 9, 16, 4, 9]\nSlow calls: 3\n```",
             requirements=["Memory traded for time."], constraints=MOD, starter="CALLS = [0]\nCACHE = {}\n\n\ndef slow_square(n):\n    CALLS[0] += 1\n    return n * n\n",
             solution='CALLS = [0]\nCACHE = {}\n\n\ndef slow_square(n):\n    CALLS[0] += 1\n    return n * n\n\n\ndef cached_square(n):\n    if n not in CACHE:\n        CACHE[n] = slow_square(n)\n    return CACHE[n]\n\n\nprint([cached_square(n) for n in [4, 3, 4, 2, 3]])\nprint("Slow calls:", CALLS[0])', out="[16, 9, 16, 4, 9]\nSlow calls: 3",
             tests=[T("cache", "(cached_square(10), cached_square(10), CACHE[10], CALLS[0])[2:]", [100, 4], hidden=True)], hints=["Check CACHE before calling slow_square.", "Store the answer under n."]),
        task("advanced", "Two ways to find duplicates", "Write `dups_fast(items)` (O(n) time, O(n) space, using sets) and `dups_small(items)` (O(n log n) time, O(1) extra space: sort the list **in place** and compare neighbours). Both return a sorted list of the values that appear more than once:\n\n```\n[3, 9]\n[3, 9]\n```",
             requirements=["dups_small may change its argument; pass it a copy."], constraints=MOD, starter="DATA = [9, 3, 7, 3, 1, 9, 9]\n",
             solution="DATA = [9, 3, 7, 3, 1, 9, 9]\n\n\ndef dups_fast(items):\n    seen = set()\n    dups = set()\n    for x in items:\n        if x in seen:\n            dups.add(x)\n        seen.add(x)\n    return sorted(dups)\n\n\ndef dups_small(items):\n    items.sort()\n    result = []\n    for i in range(1, len(items)):\n        if items[i] == items[i - 1] and (not result or result[-1] != items[i]):\n            result.append(items[i])\n    return result\n\n\nprint(dups_fast(DATA))\nprint(dups_small(DATA[:]))",
             out="[3, 9]\n[3, 9]", tests=[T("cases", "[dups_fast([1, 2]), dups_small([2, 2, 2, 1, 1]), dups_fast(list('abca'))]", [[], [1, 2], ["a"]], hidden=True)], hints=["After sorting, equal values sit next to each other.", "Only add a value once."]),
        task("advanced", "Streaming maximum gap", "Write `largest_jump(readings)` that finds the largest rise between two consecutive readings using O(1) extra space (it must work with a generator). Test it on a generator of temperatures:\n\n```\nLargest rise: 6 (from 12 to 18)\n```",
             requirements=["Don't convert readings to a list."], constraints=MOD, starter="def temperatures():\n    yield from [10, 12, 18, 17, 20, 15, 19]\n",
             solution='def temperatures():\n    yield from [10, 12, 18, 17, 20, 15, 19]\n\n\ndef largest_jump(readings):\n    previous = None\n    best = None\n    for r in readings:\n        if previous is not None and (best is None or r - previous > best[0]):\n            best = (r - previous, previous, r)\n        previous = r\n    return best\n\n\nrise, start, end = largest_jump(temperatures())\nprint(f"Largest rise: {rise} (from {start} to {end})")',
             out="Largest rise: 6 (from 12 to 18)", tests=[T("generator", "list(largest_jump(x for x in [5, 1, 4]))", [3, 1, 4], hidden=True), T("short", "largest_jump(iter([7]))", None, hidden=True)], hints=["Remember only the previous reading and the best so far.", "Keep the first biggest rise."]),
        task("advanced", "Grid or dictionary", "A board of 1000 × 1000 squares has only a few pieces. Storing a full grid uses O(n²) space; store only the pieces in a dictionary keyed by `(row, col)`. Write `place`, `piece_at` (`.` for empty) and print:\n\n```\nK at (0, 4)\n. at (500, 500)\nq at (999, 3)\nPieces stored: 3\n```",
             requirements=["Use a dictionary, not a list of lists."], constraints=MOD, starter="BOARD = {}\n",
             solution='BOARD = {}\n\n\ndef place(piece, row, col):\n    BOARD[(row, col)] = piece\n\n\ndef piece_at(row, col):\n    return BOARD.get((row, col), ".")\n\n\nplace("K", 0, 4)\nplace("q", 999, 3)\nplace("p", 6, 6)\nfor pos in [(0, 4), (500, 500), (999, 3)]:\n    print(f"{piece_at(*pos)} at {pos}")\nprint("Pieces stored:", len(BOARD))',
             out="K at (0, 4)\n. at (500, 500)\nq at (999, 3)\nPieces stored: 3", tests=[T("dict", "(place('x', 1, 1), piece_at(1, 1), piece_at(2, 2), isinstance(BOARD, dict))[1:]", ["x", ".", True], hidden=True)], hints=["Tuples can be dictionary keys.", "BOARD.get(key, \".\")"]),
        task("debugging", "Fix: sort returns None", "The program prints None because it stores the result of sort(). Fix it:\n\n```\nFastest: 9.8\n```",
             requirements=["Keep TIMES unchanged."], constraints=MOD, starter='TIMES = [12.1, 9.8, 11.4]\nordered = TIMES.sort()\nprint("Fastest:", ordered[0])\n',
             solution='TIMES = [12.1, 9.8, 11.4]\nordered = sorted(TIMES)\nprint("Fastest:", ordered[0])', out="Fastest: 9.8",
             tests=[T("unchanged", "TIMES", [12.1, 9.8, 11.4], hidden=True)], hints=["sort() returns None.", "sorted(TIMES) gives a new list."]),
        task("debugging", "Fix: storing everything", "The program builds a list of a million numbers just to add them up. Use a generator expression instead (same output, O(1) space):\n\n```\n333332833333500000\n```",
             requirements=["No list."], constraints=MOD, starter="squares = [x * x for x in range(1_000_000)]\nprint(sum(squares))\n",
             solution="print(sum(x * x for x in range(1_000_000)))", out="333332833333500000",
             tests=[T("generator", "not _has('ListComp')", True, hidden=True)], hints=["Use round brackets inside sum().", "sum(x * x for x in ...)"]),
        task("real-world", "Log summary without loading", "Write the log lines to `server.log` (already done), then read it **line by line** (never the whole file) and count the lines of each level, plus the longest message. Ask which level to show the count for (repeat until `done`):\n\n```\nLevel: ERROR\nERROR: 2\nLevel: debug\nDEBUG: 0\nLevel: done\nLongest message: disk almost full on /var\n```",
             requirements=["Loop over the open file; don't call read() or readlines()."], constraints=MOD + INP, stdin="ERROR\ndebug\ndone\n",
             starter='LOG = "INFO start\\nERROR disk almost full on /var\\nINFO user login\\nWARN slow reply\\nERROR timeout\\n"\nwith open("server.log", "w", encoding="utf-8") as f:\n    f.write(LOG)\n',
             solution='LOG = "INFO start\\nERROR disk almost full on /var\\nINFO user login\\nWARN slow reply\\nERROR timeout\\n"\nwith open("server.log", "w", encoding="utf-8") as f:\n    f.write(LOG)\n\ncounts = {}\nlongest = ""\nwith open("server.log", encoding="utf-8") as f:\n    for line in f:\n        level, message = line.rstrip("\\n").split(" ", 1)\n        counts[level] = counts.get(level, 0) + 1\n        if len(message) > len(longest):\n            longest = message\nwhile True:\n    level = input("Level: ").strip().upper()\n    if level == "DONE":\n        break\n    print(f"{level}: {counts.get(level, 0)}")\nprint("Longest message:", longest)',
             out="Level: ERROR\nERROR: 2\nLevel: debug\nDEBUG: 0\nLevel: done\nLongest message: disk almost full on /var", sample_lines=2,
             tests=[T("info", "run_program('info\\ndone\\n').split(chr(10))[1]", "INFO: 2", hidden=True), T("line by line", "'.read(' not in _SOURCE and 'readlines' not in _SOURCE", True, hidden=True)], hints=["for line in f: reads one line at a time.", "split(\" \", 1) separates the level from the message."]),
    ],
    challenge=challenge("Intermediate", "Second largest in one pass",
        "Write `second_largest(items)` that finds the second-largest distinct value with O(1) extra space (no sorting, no sets), returning None if there isn't one:\n\n```\n8\nNone\n5\n```",
        requirements=["Keep two variables."], constraints=MOD, starter="",
        solution="def second_largest(items):\n    first = second = None\n    for x in items:\n        if first is None or x > first:\n            if first is not None:\n                second = first\n            first = x\n        elif x != first and (second is None or x > second):\n            second = x\n    return second\n\n\nprint(second_largest([3, 9, 8, 1]))\nprint(second_largest([4, 4]))\nprint(second_largest([5, 7, 7, 2]))",
        out="8\nNone\n5", tests=[T("cases", "[second_largest([]), second_largest([1, 2]), second_largest([2, 1, 2])]", [None, 1, 1], hidden=True), T("no sort", "_calls('sorted') == 0 and _calls('set') == 0", True, hidden=True)],
        hints=["Track the largest and the second largest.", "Skip values equal to the largest."]),
)


L4 = lesson(
    title="Linear search",
    minutes=40,
    objectives=[
        "Explain how linear search works.",
        "Write a linear search that returns a position or -1.",
        "Find every match, not just the first.",
        "Search for items that meet a condition.",
        "Work out the cost of linear search in the best and worst cases.",
    ],
    intro=P("""
        How do you find a name in an unsorted pile of papers? You look at them one by one until you find it, or run out. That's **linear search**, the simplest search algorithm there is.

        Python's `in`, `list.index` and `list.count` all do linear search for you. Writing it yourself shows what they cost, and lets you search in ways the built-ins can't: by a condition, from the end, or counting your steps.
    """),
    definition=P("""
        **Linear search** checks each item in turn, from the start, until it finds the target or reaches the end:

        ```
        def linear_search(items, target):
            for i in range(len(items)):
                if items[i] == target:
                    return i        # found: its position
            return -1               # not found
        ```

        It works on **any** list, sorted or not, and takes O(n) time in the worst case.
    """),
    why=P("""
        - **Works on anything**: no need to sort first.
        - **Simple and reliable**: easy to write and check.
        - **Flexible**: search by any condition, not just equality.
    """),
    how=P("""
        1. Loop over the items with their positions (`enumerate`).
        2. Compare each item with the target (or test the condition).
        3. Return the position as soon as you find a match.
        4. After the loop, return -1 (or None) to say "not found".
        5. To find every match, collect positions instead of returning early.
    """),
    syntax=dict(
        code=D('''
            def linear_search(items, target):
                for i, item in enumerate(items):
                    if item == target:
                        return i
                return -1

            names = ["Cy", "Ana", "Bo"]
            print(linear_search(names, "Bo"), linear_search(names, "Zed"))
        '''),
        notes=[
            "Takes the list and what to look for.",
            "Each position and item.",
            "Is this the one?",
            "Stop at once: its position.",
            "Checked everything: not found.",
            "An unsorted list.",
            "2 -1",
        ],
    ),
    explanation=[
        dict(heading="How linear search works", body=P("""
            Searching `[7, 3, 9, 4]` for 9:

            | Step | Item checked | Match? |
            |---|---|---|
            | 1 | 7 | no |
            | 2 | 3 | no |
            | 3 | 9 | yes: return 2 |

            The order of the list doesn't matter; linear search just goes through it.
        """)),
        dict(heading="Writing linear search", body=P("""
            ```
            def linear_search(items, target):
                for i, item in enumerate(items):
                    if item == target:
                        return i
                return -1
            ```

            The `return -1` must come **after** the loop, not in an `else` inside it, or the search would give up after the first item. Python's own `items.index(x)` raises ValueError instead of returning -1.
        """)),
        dict(heading="Searching for all matches", body=P("""
            To find every position, don't stop early:

            ```
            def find_all(items, target):
                return [i for i, item in enumerate(items) if item == target]

            find_all(["a", "b", "a"], "a")     # [0, 2]
            ```

            This always checks every item: O(n) in every case.
        """)),
        dict(heading="Searching with a condition", body=P("""
            Pass a function to test each item:

            ```
            def find_first(items, test):
                for item in items:
                    if test(item):
                        return item
                return None

            find_first([12, 7, 30], lambda n: n > 20)     # 30
            ```

            Python's `next((x for x in items if test(x)), None)` does the same thing in one line.
        """)),
        dict(heading="Cost of linear search", body=P("""
            | Case | Checks | Big O |
            |---|---|---|
            | Best: target first | 1 | O(1) |
            | Average | about n/2 | O(n) |
            | Worst: last or missing | n | O(n) |

            Space is O(1). For many searches on the same data, it's faster to sort once and use binary search, or to build a set or dictionary.
        """)),
    ],
    examples=[
        example("A basic linear search", '''
            def linear_search(items, target):
                for i, item in enumerate(items):
                    if item == target:
                        return i
                return -1

            data = [7, 3, 9, 4]
            print(linear_search(data, 9))
            print(linear_search(data, 5))
        ''', "2\n-1", [
            "The search.",
            "Every position and item.",
            "Found?",
            "Return where.",
            "After the loop: not found.",
            "Unsorted data.",
            "Found at position 2.",
            "Missing.",
        ]),
        example("Counting the checks", '''
            def search_with_checks(items, target):
                checks = 0
                for i, item in enumerate(items):
                    checks += 1
                    if item == target:
                        return i, checks
                return -1, checks

            data = list(range(10, 110, 10))
            for target in [10, 60, 100, 55]:
                print(target, search_with_checks(data, target))
        ''', "10 (0, 1)\n60 (5, 6)\n100 (9, 10)\n55 (-1, 10)", [
            "Return the position and the number of checks.",
            "Count from zero.",
            "Look at each item.",
            "One more check.",
            "Found?",
            "Where, and how many checks.",
            "Every item checked.",
            "10, 20, ... 100.",
            "First, middle, last and missing.",
            "1 check in the best case, 10 in the worst.",
        ]),
        example("Every match", '''
            def find_all(items, target):
                positions = []
                for i, item in enumerate(items):
                    if item == target:
                        positions.append(i)
                return positions

            rolls = [3, 6, 2, 6, 6, 1]
            print(find_all(rolls, 6), find_all(rolls, 4))
        ''', "[1, 3, 4] []", [
            "Collect every position.",
            "An empty list.",
            "Check every item.",
            "A match?",
            "Remember it, but keep going.",
            "All of them.",
            "Some dice rolls.",
            "Three sixes; no fours.",
        ]),
        example("Search by a condition", '''
            def find_first(items, test):
                for item in items:
                    if test(item):
                        return item
                return None

            books = [("Holes", 1998), ("Emma", 1815), ("Wonder", 2012)]
            print(find_first(books, lambda b: b[1] > 2000))
            print(find_first(books, lambda b: b[0].startswith("Z")))
        ''', "('Wonder', 2012)\nNone", [
            "Search with any test.",
            "Each item.",
            "Does it pass?",
            "Return it.",
            "Nothing passed.",
            "Titles and years.",
            "The first book after 2000.",
            "No title starts with Z.",
        ]),
        example("Built-in linear searches", '''
            names = ["Cy", "Ana", "Bo", "Ana"]
            print("Bo" in names, names.index("Ana"), names.count("Ana"))
            try:
                names.index("Zed")
            except ValueError:
                print("Zed not found")
        ''', "True 1 2\nZed not found", [
            "A list.",
            "in, index and count all search linearly.",
            "index raises an error...",
            "...when the item is missing.",
            "Catch it.",
            "Report it.",
        ]),
    ],
    applications=[
        dict(title="Small or unsorted lists", body="Finding a contact in a short list."),
        dict(title="One-off searches", body="Searching a file once isn't worth sorting it first."),
        dict(title="Condition searches", body="The first order over £100, the first free seat."),
        dict(title="Built-ins", body="in, index, count, min and max all scan linearly."),
    ],
    comparison=dict(
        title="Ways to search a list",
        intro="Built-in tools and what they give back.",
        columns=["Tool", "Gives", "When missing"],
        rows=[
            ["x in items", "True or False", "False"],
            ["items.index(x)", "the first position", "ValueError"],
            ["items.count(x)", "how many", "0"],
            ["your linear_search", "the position", "-1"],
            ["next((x for x in items if test(x)), None)", "the first match", "None"],
        ],
    ),
    mistakes=[
        mistake("Returning -1 inside the loop", '''
            for i, item in enumerate(items):
                if item == target:
                    return i
                else:
                    return -1      # gives up after one item
        ''', '''
            for i, item in enumerate(items):
                if item == target:
                    return i
            return -1
        ''', "Only say \"not found\" after checking every item."),
        mistake("Using index() without handling a miss", '''
            pos = names.index("Zed")     # ValueError
        ''', '''
            pos = names.index("Zed") if "Zed" in names else -1
        ''', "index raises ValueError for missing items."),
        mistake("Checking for -1 with a truth test", '''
            if linear_search(items, x):  # position 0 counts as False!
        ''', '''
            if linear_search(items, x) != -1:
        ''', "Position 0 is a real result; compare with -1."),
        mistake("Searching the same list again and again", '''
            for order in orders:
                if order.id in all_ids_list: ...   # O(n) each time
        ''', '''
            all_ids = set(all_ids_list)
            for order in orders:
                if order.id in all_ids: ...         # O(1)
        ''', "For many lookups, build a set or dictionary once."),
    ],
    best=[
        "Return as soon as you find the target.",
        "Return -1 or None only after the loop.",
        "Use enumerate to get positions.",
        "Compare results with -1, not with a truth test.",
        "Switch to a set, dict or binary search for many searches.",
    ],
    summary=[
        "Linear search checks each item in turn.",
        "It returns the position, or -1 when the target is missing.",
        "To find every match, collect positions instead of stopping.",
        "A test function lets you search by any condition.",
        "It takes O(n) time in the worst case and O(1) space.",
    ],
    quiz=[
        output('''
            def search(items, target):
                for i, x in enumerate(items):
                    if x == target:
                        return i
                return -1
            print(search([5, 8, 5], 5), search([5, 8, 5], 2))
        ''', ["0 -1", "2 -1", "0 None"], 0, "It returns the first match, or -1 after checking everything.",
            whys={1: "It stops at the first 5.", 2: "The function returns -1, not None."}, topic="Writing linear search"),
        output('''
            items = ["a", "b", "a", "c", "a"]
            print([i for i, x in enumerate(items) if x == "a"])
        ''', ["[0, 2, 4]", "[0]", "3"], 0, "Collecting positions finds every match.",
            whys={1: "It doesn't stop at the first one.", 2: "It gives positions, not a count."}, topic="Searching for all matches"),
        output('''
            nums = [4, 15, 8, 23]
            print(next((n for n in nums if n > 10), None), next((n for n in nums if n > 99), None))
        ''', ["15 None", "23 None", "15 99"], 0, "next takes the first item that passes, or the default.",
            whys={1: "15 comes before 23.", 2: "Nothing is over 99, so the default None is used."}, topic="Searching with a condition"),
        output('''
            checks = 0
            for x in [9, 4, 7, 1]:
                checks += 1
                if x == 7:
                    break
            print(checks)
        ''', ["3", "4", "2"], 0, "7 is the third item checked.",
            whys={1: "The loop stops at 7.", 2: "9 and 4 are checked first, then 7."}, topic="How linear search works"),
        choice("What is the worst-case time of linear search on n items?", ["O(n)", "O(1)", "O(log n)", "O(n²)"], 0,
               "The target may be last or missing.", whys={1: "That's the best case.", 2: "That needs sorted data.", 3: "Each item is checked once."}, topic="Cost of linear search"),
        choice("Why can linear search work on unsorted data?", ["It checks every item in turn", "It sorts the data first", "It only looks at the middle", "It uses a hash table"], 0,
               "Order doesn't matter when you look at everything.", whys={1: "It doesn't sort.", 2: "That's binary search.", 3: "That's a set or dict."}, topic="How linear search works"),
        error('''
            names = ["Ana", "Bo"]
            print(names.index("Bo"))
            print(names.index("Cy"))
        ''', 2, "index raises ValueError when the item isn't in the list.", raises="ValueError", topic="Writing linear search"),
        blanks("Complete the search so it prints `1 -1`.", '''
            def search(items, target):
                for i, x in ___(items):
                    if x == target:
                        return i
                ___ -1
            print(search(["x", "y"], "y"), search(["x", "y"], "z"))
        ''', ["enumerate", "return", "range", "break"], ["enumerate", "return"], "enumerate gives positions; return -1 after the loop.", expect="1 -1", topic="Writing linear search"),
        match([["Target is first", "Best case: 1 check"], ["Target is missing", "Worst case: n checks"], ["Typical search", "About n/2 checks"], ["Extra memory used", "O(1)"]],
              prompt="Match each situation to its cost.", topic="Cost of linear search"),
        arrange("Arrange the lines so the program finds the position of 30 and prints `2`.", ["def search(items, target):", "    for i, x in enumerate(items):", "        if x == target:", "            return i", "    return -1", "print(search([10, 20, 30], 30))"],
                "The -1 comes after the loop.", expect="2", topic="Writing linear search"),
        write("Write `count_matches(items, target)` using a loop (not count()) and print `count_matches([1, 2, 1, 1], 1)`: `3`.", "3", '''
            def count_matches(items, target):
                total = 0
                for x in items:
                    if x == target:
                        total += 1
                return total

            print(count_matches([1, 2, 1, 1], 1))
        ''', "Add 1 for each match; don't stop early.", topic="Searching for all matches"),
    ],
    tasks=[
        task("easy", "Write linear search", "Write `linear_search(items, target)` returning the position of the first match or -1:\n\n```\n3\n-1\n0\n```",
             requirements=["Don't use index() or in."], constraints=MOD, starter="DATA = [12, 45, 7, 23, 56]\n",
             solution="DATA = [12, 45, 7, 23, 56]\n\n\ndef linear_search(items, target):\n    for i, item in enumerate(items):\n        if item == target:\n            return i\n    return -1\n\n\nprint(linear_search(DATA, 23))\nprint(linear_search(DATA, 99))\nprint(linear_search(DATA, 12))", out="3\n-1\n0",
             tests=[T("cases", "[linear_search([], 1), linear_search(['a', 'b', 'a'], 'a')]", [-1, 0], hidden=True), T("no index", "_calls('index') == 0", True, hidden=True)], hints=["for i, item in enumerate(items):", "return -1 after the loop."]),
        task("easy", "Search names", "Use your linear search to find each name in GUESTS, printing its position or `not invited`:\n\n```\nBo: seat 2\nZed: not invited\nAna: seat 1\n```",
             requirements=["Seats count from 1."], constraints=MOD, starter='GUESTS = ["Ana", "Bo", "Cy"]\nLOOKUPS = ["Bo", "Zed", "Ana"]\n',
             solution='GUESTS = ["Ana", "Bo", "Cy"]\nLOOKUPS = ["Bo", "Zed", "Ana"]\n\n\ndef linear_search(items, target):\n    for i, item in enumerate(items):\n        if item == target:\n            return i\n    return -1\n\n\nfor name in LOOKUPS:\n    pos = linear_search(GUESTS, name)\n    print(f"{name}: seat {pos + 1}" if pos != -1 else f"{name}: not invited")', out="Bo: seat 2\nZed: not invited\nAna: seat 1",
             tests=[T("search", "linear_search(GUESTS, 'Cy')", 2, hidden=True)], hints=["Compare the result with -1.", "Add 1 for the seat number."]),
        task("easy", "Count the checks", "Write `checks_needed(items, target)` returning how many items were checked. Print the best and worst cases for a list of 8:\n\n```\nBest: 1\nWorst: 8\n```",
             requirements=["Stop when found."], constraints=MOD, starter="DATA = [3, 1, 4, 1, 5, 9, 2, 6]\n",
             solution='DATA = [3, 1, 4, 1, 5, 9, 2, 6]\n\n\ndef checks_needed(items, target):\n    checks = 0\n    for item in items:\n        checks += 1\n        if item == target:\n            break\n    return checks\n\n\nprint("Best:", checks_needed(DATA, 3))\nprint("Worst:", checks_needed(DATA, 7))', out="Best: 1\nWorst: 8",
             tests=[T("middle", "checks_needed(DATA, 5)", 5, hidden=True)], hints=["Count before comparing.", "break when found."]),
        task("easy", "Find every match", "Write `find_all(items, target)` returning every position of target. Print the positions of `x`:\n\n```\n[1, 4, 5]\n```",
             requirements=["Use a loop with enumerate."], constraints=MOD, starter='GRID = ["o", "x", "o", "o", "x", "x"]\n',
             solution='GRID = ["o", "x", "o", "o", "x", "x"]\n\n\ndef find_all(items, target):\n    positions = []\n    for i, item in enumerate(items):\n        if item == target:\n            positions.append(i)\n    return positions\n\n\nprint(find_all(GRID, "x"))', out="[1, 4, 5]",
             tests=[T("none", "find_all([1, 2], 3)", [], hidden=True)], hints=["Don't return early.", "Append each matching position."]),
        task("easy", "Search from the end", "Write `last_position(items, target)` that finds the **last** match by searching backwards from the end, or -1:\n\n```\n4\n-1\n```",
             requirements=["Loop from the last index down to 0."], constraints=MOD, starter="ROLLS = [6, 2, 6, 3, 6, 1]\n",
             solution="ROLLS = [6, 2, 6, 3, 6, 1]\n\n\ndef last_position(items, target):\n    for i in range(len(items) - 1, -1, -1):\n        if items[i] == target:\n            return i\n    return -1\n\n\nprint(last_position(ROLLS, 6))\nprint(last_position(ROLLS, 5))", out="4\n-1",
             tests=[T("first", "last_position(['a', 'b'], 'a')", 0, hidden=True)], hints=["range(len(items) - 1, -1, -1)", "Return the first match found going backwards."]),
        task("intermediate", "Search by condition", "Write `find_first(items, test)` returning the first item that passes the test, or None. Find the first order over £50 and the first order from Cy:\n\n```\n('Bo', 72.5)\n('Cy', 18.0)\nNone\n```",
             requirements=["test is a function."], constraints=MOD, starter='ORDERS = [("Ana", 12.0), ("Bo", 72.5), ("Cy", 18.0), ("Ana", 90.0)]\n',
             solution='ORDERS = [("Ana", 12.0), ("Bo", 72.5), ("Cy", 18.0), ("Ana", 90.0)]\n\n\ndef find_first(items, test):\n    for item in items:\n        if test(item):\n            return item\n    return None\n\n\nprint(find_first(ORDERS, lambda o: o[1] > 50))\nprint(find_first(ORDERS, lambda o: o[0] == "Cy"))\nprint(find_first(ORDERS, lambda o: o[1] > 100))',
             out="('Bo', 72.5)\n('Cy', 18.0)\nNone", tests=[T("test", "find_first([1, 2, 3], lambda n: n % 2 == 0)", 2, hidden=True)], hints=["Call test(item).", "Return None after the loop."]),
        task("intermediate", "Search records", "Write `find_student(students, name)` that searches a list of dictionaries case-insensitively by name and returns the dictionary or None. Print the results:\n\n```\n{'name': 'Bo', 'score': 81}\nNo student called zed\n```",
             requirements=["Compare lower-cased names."], constraints=MOD, starter='STUDENTS = [{"name": "Ana", "score": 72}, {"name": "Bo", "score": 81}]\n',
             solution='STUDENTS = [{"name": "Ana", "score": 72}, {"name": "Bo", "score": 81}]\n\n\ndef find_student(students, name):\n    for s in students:\n        if s["name"].lower() == name.lower():\n            return s\n    return None\n\n\nfor name in ["BO", "zed"]:\n    found = find_student(STUDENTS, name)\n    print(found if found else f"No student called {name}")',
             out="{'name': 'Bo', 'score': 81}\nNo student called zed", tests=[T("ana", "find_student(STUDENTS, 'ana')['score']", 72, hidden=True)], hints=["s[\"name\"].lower() == name.lower()", "Return the whole dictionary."]),
        task("intermediate", "Average checks", "Work out how many checks linear search needs **on average** for successful searches in a list of n items, by searching for every item. Print it for n = 10 and 100, next to (n + 1) / 2:\n\n```\n10: 5.5 (formula 5.5)\n100: 50.5 (formula 50.5)\n```",
             requirements=["Count real checks."], constraints=MOD, starter="",
             solution='def checks_needed(items, target):\n    checks = 0\n    for item in items:\n        checks += 1\n        if item == target:\n            break\n    return checks\n\n\nfor n in [10, 100]:\n    items = list(range(n))\n    average = sum(checks_needed(items, t) for t in items) / n\n    print(f"{n}: {average} (formula {(n + 1) / 2})")',
             out="10: 5.5 (formula 5.5)\n100: 50.5 (formula 50.5)", tests=[T("checks", "checks_needed([4, 5], 5)", 2, hidden=True)], hints=["Search for each item and add up the checks.", "Divide by n."]),
        task("intermediate", "Closest value", "Write `closest(items, target)` that searches the whole list for the value nearest to target (the first one on ties). Print some results:\n\n```\n18\n4\n25\n```",
             requirements=["One pass, keeping the best so far."], constraints=MOD, starter="NUMS = [4, 18, 25, 11]\n",
             solution="NUMS = [4, 18, 25, 11]\n\n\ndef closest(items, target):\n    best = items[0]\n    for x in items:\n        if abs(x - target) < abs(best - target):\n            best = x\n    return best\n\n\nprint(closest(NUMS, 16))\nprint(closest(NUMS, 0))\nprint(closest(NUMS, 99))", out="18\n4\n25",
             tests=[T("tie", "closest([10, 20], 15)", 10, hidden=True)], hints=["abs(x - target) is the distance.", "Use < so the first one wins ties."]),
        task("intermediate", "Search a grid", "Write `find_in_grid(grid, target)` that searches a list of rows and returns `(row, col)` of the first match, or None:\n\n```\n(1, 2)\nNone\n```",
             requirements=["Two nested loops."], constraints=MOD, starter='GRID = [["#", ".", "."], [".", ".", "@"], [".", "#", "."]]\n',
             solution='GRID = [["#", ".", "."], [".", ".", "@"], [".", "#", "."]]\n\n\ndef find_in_grid(grid, target):\n    for r, row in enumerate(grid):\n        for c, cell in enumerate(row):\n            if cell == target:\n                return r, c\n    return None\n\n\nprint(find_in_grid(GRID, "@"))\nprint(find_in_grid(GRID, "$"))', out="(1, 2)\nNone",
             tests=[T("first", "list(find_in_grid(GRID, '#'))", [0, 0], hidden=True)], hints=["enumerate the rows, then the cells.", "Return (r, c) as soon as you find it."]),
        task("advanced", "Sentinel search", "A **sentinel** search puts the target at the end of the list first, so the loop needs no end check. Write `sentinel_search(items, target)` that appends target, loops with `while items[i] != target`, removes the sentinel again and returns the position or -1. The list must be unchanged afterwards:\n\n```\n2\n-1\n[5, 8, 13, 21]\n```",
             requirements=["Remove the sentinel before returning."], constraints=MOD, starter="DATA = [5, 8, 13, 21]\n",
             solution="DATA = [5, 8, 13, 21]\n\n\ndef sentinel_search(items, target):\n    n = len(items)\n    items.append(target)\n    i = 0\n    while items[i] != target:\n        i += 1\n    items.pop()\n    return i if i < n else -1\n\n\nprint(sentinel_search(DATA, 13))\nprint(sentinel_search(DATA, 99))\nprint(DATA)", out="2\n-1\n[5, 8, 13, 21]",
             tests=[T("empty", "(lambda x: (sentinel_search(x, 1), x))([])", [-1, []], hidden=True)], hints=["The loop always stops: at worst on the sentinel.", "If it stopped at position n, the target wasn't really there."]),
        task("advanced", "Search a text file", "Write the lines to `notes.txt` (done), then write `search_file(filename, word)` that returns a list of `(line_number, line)` for lines containing the word (any case), reading the file line by line. Print the matches:\n\n```\n2: Buy milk and bread\n4: Milk the goat (joke)\n1 match for 'goat'\n```",
             requirements=["Line numbers start at 1."], constraints=MOD, starter='with open("notes.txt", "w", encoding="utf-8") as f:\n    f.write("Call Ana\\nBuy milk and bread\\nFix bike\\nMilk the goat (joke)\\n")\n',
             solution='with open("notes.txt", "w", encoding="utf-8") as f:\n    f.write("Call Ana\\nBuy milk and bread\\nFix bike\\nMilk the goat (joke)\\n")\n\n\ndef search_file(filename, word):\n    matches = []\n    with open(filename, encoding="utf-8") as f:\n        for number, line in enumerate(f, start=1):\n            if word.lower() in line.lower():\n                matches.append((number, line.rstrip("\\n")))\n    return matches\n\n\nfor number, line in search_file("notes.txt", "MILK"):\n    print(f"{number}: {line}")\ngoat = search_file("notes.txt", "goat")\nprint(f"{len(goat)} match for \'goat\'")',
             out="2: Buy milk and bread\n4: Milk the goat (joke)\n1 match for 'goat'", tests=[T("none", "search_file('notes.txt', 'zebra')", [], hidden=True), T("call", "[list(m) for m in search_file('notes.txt', 'ana')]", [[1, "Call Ana"]], hidden=True)], hints=["enumerate(f, start=1)", "Compare lower-cased text."]),
        task("advanced", "Move to front", "Searching often for the same items? A **move-to-front** list moves each found item to position 0, so popular items are found faster next time. Write `mtf_search(items, target)` returning the number of checks and moving the target to the front. Run the searches and print the checks and the final list:\n\n```\n[4, 1, 1, 5, 4]\n['cat', 'fox', 'emu', 'ant', 'dog']\n```",
             requirements=["Missing items cost len(items) checks and change nothing."], constraints=MOD, starter='ANIMALS = ["ant", "cat", "dog", "emu", "fox"]\nSEARCHES = ["emu", "emu", "emu", "fox", "cat"]\n',
             solution='ANIMALS = ["ant", "cat", "dog", "emu", "fox"]\nSEARCHES = ["emu", "emu", "emu", "fox", "cat"]\n\n\ndef mtf_search(items, target):\n    for i, item in enumerate(items):\n        if item == target:\n            items.insert(0, items.pop(i))\n            return i + 1\n    return len(items)\n\n\nprint([mtf_search(ANIMALS, s) for s in SEARCHES])\nprint(ANIMALS)',
             out="[4, 1, 1, 5, 4]\n['cat', 'fox', 'emu', 'ant', 'dog']", tests=[T("missing", "(lambda x: (mtf_search(x, 'q'), x))(['a', 'b'])", [2, ["a", "b"]], hidden=True)], hints=["items.insert(0, items.pop(i)) moves item i to the front.", "Checks are position + 1."]),
        task("debugging", "Fix: gives up too early", "The search returns -1 after checking only the first item. Fix it:\n\n```\n2\n-1\n```",
             requirements=["Keep the function."], constraints=MOD, starter="def search(items, target):\n    for i, item in enumerate(items):\n        if item == target:\n            return i\n        else:\n            return -1\n\n\nprint(search([4, 5, 6], 6))\nprint(search([4, 5, 6], 7))\n",
             solution="def search(items, target):\n    for i, item in enumerate(items):\n        if item == target:\n            return i\n    return -1\n\n\nprint(search([4, 5, 6], 6))\nprint(search([4, 5, 6], 7))", out="2\n-1", hints=["The else returns on the very first item.", "Move return -1 after the loop."]),
        task("debugging", "Fix: position 0 counts as missing", "The program says `Ana` isn't on the list, because position 0 is treated as False. Fix the check:\n\n```\nAna is at 0\nBo is at 1\nZed is missing\n```",
             requirements=["Compare with -1."], constraints=MOD, starter='NAMES = ["Ana", "Bo"]\n\n\ndef search(items, target):\n    for i, item in enumerate(items):\n        if item == target:\n            return i\n    return -1\n\n\nfor name in ["Ana", "Bo", "Zed"]:\n    pos = search(NAMES, name)\n    if pos and pos != -1:\n        print(f"{name} is at {pos}")\n    else:\n        print(f"{name} is missing")\n',
             solution='NAMES = ["Ana", "Bo"]\n\n\ndef search(items, target):\n    for i, item in enumerate(items):\n        if item == target:\n            return i\n    return -1\n\n\nfor name in ["Ana", "Bo", "Zed"]:\n    pos = search(NAMES, name)\n    if pos != -1:\n        print(f"{name} is at {pos}")\n    else:\n        print(f"{name} is missing")', out="Ana is at 0\nBo is at 1\nZed is missing", hints=["0 is falsy.", "if pos != -1:"]),
        task("real-world", "Lost property office", "Items are stored as `(description, place)`. Read search words until `done` and print every item whose description contains the word (any case), with its place, or `Nothing matching WORD`:\n\n```\nSearch: umbrella\nblack umbrella (Platform 2)\nred umbrella (Ticket office)\nSearch: Phone\nphone with blue case (Cafe)\nSearch: hat\nNothing matching hat\nSearch: done\n```",
             requirements=["Write a find_all_matching(items, word) function."], constraints=MOD + INP, stdin="umbrella\nPhone\nhat\ndone\n",
             starter='LOST = [("black umbrella", "Platform 2"), ("phone with blue case", "Cafe"), ("red umbrella", "Ticket office"), ("glove", "Platform 1")]\n',
             solution='LOST = [("black umbrella", "Platform 2"), ("phone with blue case", "Cafe"), ("red umbrella", "Ticket office"), ("glove", "Platform 1")]\n\n\ndef find_all_matching(items, word):\n    return [item for item in items if word.lower() in item[0].lower()]\n\n\nwhile True:\n    word = input("Search: ").strip()\n    if word == "done":\n        break\n    matches = find_all_matching(LOST, word)\n    if not matches:\n        print(f"Nothing matching {word}")\n    for description, place in matches:\n        print(f"{description} ({place})")',
             out="Search: umbrella\nblack umbrella (Platform 2)\nred umbrella (Ticket office)\nSearch: Phone\nphone with blue case (Cafe)\nSearch: hat\nNothing matching hat\nSearch: done", sample_lines=2,
             tests=[T("glove", "run_program('GLOVE\\ndone\\n').split(chr(10))[1]", "glove (Platform 1)", hidden=True), T("function", "find_all_matching(LOST, 'blue')", [["phone with blue case", "Cafe"]], hidden=True)], hints=["word.lower() in description.lower()", "Print every match, in list order."]),
    ],
    challenge=challenge("Intermediate", "Minimum and its position",
        "Write `min_position(items)` that does a linear search for the smallest value and returns `(value, position)` of its first appearance, or None for an empty list (no min() or index()):\n\n```\n(2, 3)\nNone\n```",
        requirements=["One pass."], constraints=MOD, starter="",
        solution="def min_position(items):\n    if not items:\n        return None\n    best = 0\n    for i in range(1, len(items)):\n        if items[i] < items[best]:\n            best = i\n    return items[best], best\n\n\nprint(min_position([9, 5, 7, 2, 8, 2]))\nprint(min_position([]))",
        out="(2, 3)\nNone", tests=[T("one", "list(min_position([4]))", [4, 0], hidden=True), T("no builtins", "_calls('min') == 0 and _calls('index') == 0", True, hidden=True)],
        hints=["Keep the position of the best so far.", "Use < so the first one wins."]),
)

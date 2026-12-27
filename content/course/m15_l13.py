"""Module 15, lesson 13: Recursion (algorithms: divide and conquer, memoization, backtracking)."""
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD

L13 = lesson(
    title="Recursion",
    minutes=55,
    objectives=[
        "Recall the base case and recursive case, and how the call stack works.",
        "Solve problems by divide and conquer.",
        "Process nested data of any depth with recursion.",
        "Speed up repeated subproblems with memoization.",
        "Search through choices with backtracking.",
    ],
    intro=P("""
        You met recursion in Module 09: a function that calls itself on a smaller problem. This module has already used it for merge sort, binary search, trees and depth-first search.

        Now you'll use recursion as an **algorithm design tool**. Three big ideas come from it: **divide and conquer** (split the problem, solve the parts, combine), **memoization** (never solve the same subproblem twice) and **backtracking** (try a choice, and undo it if it leads nowhere).
    """),
    definition=P("""
        A **recursive algorithm** solves a problem by solving smaller instances of the same problem:

        - the **base case** is small enough to answer directly;
        - the **recursive case** reduces the problem and combines the answers.

        ```
        def power(x, n):
            if n == 0:
                return 1                  # base case
            half = power(x, n // 2)       # a problem half the size
            return half * half * (x if n % 2 else 1)
        ```

        This divide-and-conquer `power` takes O(log n) multiplications instead of n.
    """),
    why=P("""
        - **Natural fit**: trees, nested data and "all combinations" problems are recursive by nature.
        - **Fast algorithms**: merge sort, binary search and fast power all divide and conquer.
        - **Big speed-ups**: memoization can turn exponential time into linear time.
    """),
    how=P("""
        1. Find the base case(s) and make sure every call moves towards one.
        2. **Divide and conquer**: split the input, recurse on each part, combine the results.
        3. **Memoize**: if the same arguments come up again, store answers in a dict or use `functools.lru_cache`.
        4. **Backtrack**: make a choice, recurse, then undo the choice before trying the next.
        5. Watch the depth: Python stops at about 1000 nested calls (RecursionError).
    """),
    syntax=dict(
        code=D('''
            from functools import lru_cache

            @lru_cache(maxsize=None)
            def fib(n):
                if n < 2:
                    return n
                return fib(n - 1) + fib(n - 2)

            print(fib(80))
        '''),
        notes=[
            "A ready-made memoizer.",
            "Remember every result by its argument.",
            "Fibonacci numbers.",
            "Base cases: fib(0) = 0, fib(1) = 1.",
            "...",
            "Each new n is computed once.",
            "23416728348467685: instant, not millions of years.",
        ],
    ),
    explanation=[
        dict(heading="Recursion recap", body=P("""
            Every recursive function needs:

            ```
            def countdown(n):
                if n == 0:               # base case: stop
                    print("Go!")
                    return
                print(n)
                countdown(n - 1)         # recursive case: smaller problem
            ```

            Each call waits on the **call stack** until the call it made returns. Recursion depth is the number of calls waiting at once; Python's limit is about 1000, so use loops for very long chains.
        """)),
        dict(heading="Divide and conquer", body=P("""
            1. **Divide** the problem into smaller parts (often halves).
            2. **Conquer** each part recursively.
            3. **Combine** the answers.

            | Algorithm | Divide | Combine | Time |
            |---|---|---|---|
            | Merge sort | two halves | merge | O(n log n) |
            | Binary search | keep one half | nothing | O(log n) |
            | Fast power | n // 2 | square | O(log n) |
            | Max of a list | two halves | max of the two | O(n) |
        """)),
        dict(heading="Recursion on nested data", body=P("""
            Data nested to any depth, like lists inside lists, folders or JSON, is easiest with recursion:

            ```
            def flatten(items):
                result = []
                for item in items:
                    if isinstance(item, list):
                        result.extend(flatten(item))   # go deeper
                    else:
                        result.append(item)
                return result
            ```

            The base case is "not a list"; the recursive case handles each nested list the same way as the whole.
        """)),
        dict(heading="Memoization", body=P("""
            Plain recursive Fibonacci recomputes the same values again and again: `fib(30)` makes over a million calls. **Memoization** stores each answer the first time:

            ```
            memo = {}
            def fib(n):
                if n in memo:
                    return memo[n]
                result = n if n < 2 else fib(n - 1) + fib(n - 2)
                memo[n] = result
                return result
            ```

            Now each n is computed once: O(n) instead of about O(2ⁿ). `@functools.lru_cache(maxsize=None)` does this for you (arguments must be hashable).
        """)),
        dict(heading="Backtracking", body=P("""
            Backtracking builds a solution one choice at a time and **undoes** a choice when it can't lead to a solution:

            ```
            def subsets(items, chosen=[], start=0):
                print(chosen)
                for i in range(start, len(items)):
                    chosen.append(items[i])           # choose
                    subsets(items, chosen, i + 1)     # explore
                    chosen.pop()                      # un-choose
            ```

            Puzzles (sudoku, mazes), permutations, combinations and "make this total" problems all use choose → explore → un-choose. Checking early whether a partial solution can still work (**pruning**) saves a lot of time.
        """)),
    ],
    examples=[
        example("The call stack", '''
            def depth(n, level=0):
                print("  " * level + f"call depth({n})")
                if n == 0:
                    result = 0
                else:
                    result = 1 + depth(n - 1, level + 1)
                print("  " * level + f"return {result}")
                return result

            depth(2)
        ''', "call depth(2)\n  call depth(1)\n    call depth(0)\n    return 0\n  return 1\nreturn 2", [
            "Show each call, indented by depth.",
            "Entering a call.",
            "Base case...",
            "...answers directly.",
            "Otherwise...",
            "...waits for a smaller call.",
            "Leaving the call.",
            "Its answer.",
            "Calls go in, returns come back out in reverse order.",
        ]),
        example("Divide and conquer", '''
            def power(x, n):
                if n == 0:
                    return 1
                half = power(x, n // 2)
                if n % 2 == 0:
                    return half * half
                return half * half * x

            def biggest(items):
                if len(items) == 1:
                    return items[0]
                mid = len(items) // 2
                return max(biggest(items[:mid]), biggest(items[mid:]))

            print(power(2, 10), power(3, 5), biggest([4, 19, 7, 23, 2]))
        ''', "1024 243 23", [
            "x to the power n.",
            "Base case...",
            "...anything to the 0 is 1.",
            "Solve a problem half the size once...",
            "...even n:",
            "...square it.",
            "Odd n: one more x.",
            "Largest item.",
            "One item...",
            "...is the largest.",
            "Split in half...",
            "...and take the bigger answer.",
            "2¹⁰, 3⁵ and the maximum.",
        ]),
        example("Flattening nested lists", '''
            def flatten(items):
                result = []
                for item in items:
                    if isinstance(item, list):
                        result.extend(flatten(item))
                    else:
                        result.append(item)
                return result

            def depth(items):
                if not isinstance(items, list):
                    return 0
                return 1 + max([depth(i) for i in items], default=0)

            data = [1, [2, [3, [4]], 5], [[6]]]
            print(flatten(data), depth(data))
        ''', "[1, 2, 3, 4, 5, 6] 4", [
            "Flatten any depth.",
            "The result.",
            "Each item...",
            "...a list?",
            "Flatten it the same way.",
            "Otherwise...",
            "...keep it.",
            "Done.",
            "How deep is it?",
            "Not a list...",
            "...has no depth.",
            "One level plus the deepest item.",
            "Nested data.",
            "Everything in order; four levels deep.",
        ]),
        example("Memoization", '''
            from functools import lru_cache

            calls = 0

            def slow_fib(n):
                global calls
                calls += 1
                return n if n < 2 else slow_fib(n - 1) + slow_fib(n - 2)

            @lru_cache(maxsize=None)
            def fast_fib(n):
                return n if n < 2 else fast_fib(n - 1) + fast_fib(n - 2)

            print(slow_fib(25), calls)
            print(fast_fib(25), fast_fib.cache_info().misses)
        ''', "75025 242785\n75025 26", [
            "The memoizer.",
            "Count the calls.",
            "Plain recursion.",
            "Use the counter.",
            "One more call.",
            "Recomputes the same values again and again.",
            "Memoized...",
            "...same code...",
            "...each n computed once.",
            "Nearly a quarter of a million calls.",
            "Only 26 real computations.",
        ]),
        example("Backtracking", '''
            def subsets_with_total(items, target):
                found = []

                def explore(start, chosen, total):
                    if total == target:
                        found.append(chosen[:])
                    for i in range(start, len(items)):
                        if total + items[i] <= target:
                            chosen.append(items[i])
                            explore(i + 1, chosen, total + items[i])
                            chosen.pop()

                explore(0, [], 0)
                return found

            print(subsets_with_total([2, 3, 5, 7], 10))
        ''', "[[2, 3, 5], [3, 7]]", [
            "Find every subset adding up to target.",
            "Solutions.",
            "Explore choices...",
            "Hit the target?",
            "Save a copy.",
            "Try each remaining item...",
            "...only if it doesn't overshoot (pruning).",
            "Choose it.",
            "Explore further.",
            "Un-choose it before the next try.",
            "Start with nothing chosen.",
            "All the answers.",
            "Two ways to make 10.",
        ]),
    ],
    applications=[
        dict(title="Sorting and searching", body="Merge sort, quicksort and binary search divide and conquer."),
        dict(title="Data processing", body="Walking JSON, XML and folder trees of any depth."),
        dict(title="Dynamic programming", body="Memoized recursion for routes, prices and change-making."),
        dict(title="Puzzles and planning", body="Sudoku, timetables and mazes with backtracking."),
    ],
    comparison=dict(
        title="Three recursive techniques",
        intro="What each one is for.",
        columns=["Technique", "Idea", "Example"],
        rows=[
            ["Divide and conquer", "split, solve parts, combine", "merge sort, fast power"],
            ["Memoization", "store answers to repeated subproblems", "Fibonacci, counting paths"],
            ["Backtracking", "choose, explore, un-choose", "subsets, permutations, mazes"],
            ["Plain loop", "repeat a step", "summing a list (no recursion needed)"],
        ],
    ),
    mistakes=[
        mistake("A recursive case that doesn't shrink", '''
            def total(n):
                return n + total(n)       # never reaches the base case
        ''', '''
            def total(n):
                return 0 if n == 0 else n + total(n - 1)
        ''', "Every call must move towards a base case."),
        mistake("Recomputing the same subproblems", '''
            def fib(n):
                return n if n < 2 else fib(n - 1) + fib(n - 2)   # O(2ⁿ)
        ''', '''
            @lru_cache(maxsize=None)
            def fib(n):
                return n if n < 2 else fib(n - 1) + fib(n - 2)   # O(n)
        ''', "Memoize when the same arguments repeat."),
        mistake("Forgetting to un-choose", '''
            chosen.append(x)
            explore(...)
            # missing chosen.pop()
        ''', '''
            chosen.append(x)
            explore(...)
            chosen.pop()
        ''', "Backtracking must restore the state."),
        mistake("Saving the shared list instead of a copy", '''
            found.append(chosen)        # later pops empty it!
        ''', '''
            found.append(chosen[:])
        ''', "Store a copy of the current choices."),
    ],
    best=[
        "Write the base case first.",
        "Make sure every recursive call works on a smaller problem.",
        "Memoize with lru_cache when subproblems repeat.",
        "In backtracking, undo each choice and save copies of solutions.",
        "Use a loop instead when recursion would go thousands of levels deep.",
    ],
    summary=[
        "Recursion needs a base case and a recursive case that shrinks the problem.",
        "Divide and conquer splits, solves and combines.",
        "Recursion handles nested data of any depth.",
        "Memoization stores answers so repeated subproblems are free.",
        "Backtracking tries choices and undoes the ones that fail.",
    ],
    quiz=[
        output('''
            def f(n):
                if n == 0:
                    return 0
                return n + f(n - 1)
            print(f(4))
        ''', ["10", "4", "0"], 0, "4 + 3 + 2 + 1 + 0.",
            whys={1: "It adds every number down to 0.", 2: "0 is only the base case's answer."}, topic="Recursion recap"),
        output('''
            def power(x, n):
                if n == 0:
                    return 1
                half = power(x, n // 2)
                return half * half * (x if n % 2 else 1)
            print(power(2, 5), power(5, 0))
        ''', ["32 1", "10 0", "25 1"], 0, "2⁵ = 32 and anything to the 0 is 1.",
            whys={1: "It's a power, not a product.", 2: "2⁵ is 32."}, topic="Divide and conquer"),
        output('''
            def flat(x):
                if not isinstance(x, list):
                    return [x]
                out = []
                for i in x:
                    out += flat(i)
                return out
            print(flat([1, [2, [3]], 4]))
        ''', ["[1, 2, 3, 4]", "[1, [2, [3]], 4]", "[1, 4]"], 0, "Each nested list is flattened the same way.",
            whys={1: "The nested lists are opened up.", 2: "Nested items are kept, not dropped."}, topic="Recursion on nested data"),
        output('''
            memo = {}
            def steps(n):
                if n <= 1:
                    return 1
                if n not in memo:
                    memo[n] = steps(n - 1) + steps(n - 2)
                return memo[n]
            print(steps(5), sorted(memo))
        ''', ["8 [2, 3, 4, 5]", "5 [5]", "8 []"], 0, "Each n from 2 to 5 is computed once and stored.",
            whys={1: "steps(5) = 8, and the smaller answers are stored too.", 2: "Answers are saved in memo."}, topic="Memoization"),
        choice("What does memoization trade?", ["Memory for time", "Time for memory", "Accuracy for speed", "Nothing"], 0,
               "It stores answers (memory) to avoid recomputing them (time).", whys={1: "It uses more memory to save time.", 2: "The answers are exact.", 3: "The cache costs memory."}, topic="Memoization"),
        choice("What are the three steps of backtracking?", ["Choose, explore, un-choose", "Divide, conquer, combine", "Hash, bucket, compare", "Push, pop, peek"], 0,
               "Make a choice, recurse, then undo it.", whys={1: "That's divide and conquer.", 2: "That's a hash table.", 3: "That's a stack."}, topic="Backtracking"),
        error('''
            def count(n):
                return 1 + count(n - 1)
            count(5)
        ''', 1, "There's no base case, so the calls never stop.", raises="RecursionError", topic="Recursion recap"),
        blanks("Complete the backtracking so it prints `[[1, 2], [1, 3], [2, 3]]`.", '''
            result = []
            def pick(start, chosen):
                if len(chosen) == 2:
                    result.append(chosen[:])
                    return
                for i in range(start, 4):
                    chosen.append(i)
                    pick(i ___ 1, chosen)
                    chosen.___()
            pick(1, [])
            print(result)
        ''', ["+", "pop", "-", "clear"], ["+", "pop"], "Move on to later numbers; undo each choice.", expect="[[1, 2], [1, 3], [2, 3]]", topic="Backtracking"),
        match([["Merge sort", "Divide and conquer"], ["lru_cache on fib", "Memoization"], ["Finding all subsets", "Backtracking"], ["Flattening nested lists", "Recursion on nested data"]],
              prompt="Match each example to its technique.", topic="Divide and conquer"),
        arrange("Arrange the lines so the program finds the maximum by divide and conquer and prints `9`.", ["def biggest(items):", "    if len(items) == 1:", "        return items[0]", "    mid = len(items) // 2", "    return max(biggest(items[:mid]), biggest(items[mid:]))", "print(biggest([3, 9, 4, 1]))"],
                "Base case, split, combine.", expect="9", topic="Divide and conquer"),
        write("Use `functools.lru_cache` on a recursive `fib(n)` and print `fib(60)`: `1548008755920`.", "1548008755920", '''
            from functools import lru_cache

            @lru_cache(maxsize=None)
            def fib(n):
                return n if n < 2 else fib(n - 1) + fib(n - 2)

            print(fib(60))
        ''', "Decorate fib with @lru_cache(maxsize=None).", topic="Memoization"),
    ],
    tasks=[
        task("easy", "Sum of digits", "Write a recursive `digit_sum(n)` (no loops, no str()):\n\n```\n15\n0\n9\n```",
             requirements=["Use n % 10 and n // 10."], constraints=MOD, starter="",
             solution="def digit_sum(n):\n    if n < 10:\n        return n\n    return n % 10 + digit_sum(n // 10)\n\n\nprint(digit_sum(12345))\nprint(digit_sum(0))\nprint(digit_sum(9))",
             out="15\n0\n9", tests=[T("big", "digit_sum(99999)", 45, hidden=True), T("no loops", "not _has('For') and not _has('While') and _calls('str') == 0", True, hidden=True)], hints=["A single digit is its own sum.", "Last digit + digit_sum of the rest."]),
        task("easy", "Count down and up", "Write a recursive `bounce(n)` that prints n down to 1 and then back up to n, with `*` in the middle:\n\n```\n3\n2\n1\n*\n1\n2\n3\n```",
             requirements=["Print before and after the recursive call."], constraints=MOD, starter="",
             solution='def bounce(n):\n    if n == 0:\n        print("*")\n        return\n    print(n)\n    bounce(n - 1)\n    print(n)\n\n\nbounce(3)',
             out="3\n2\n1\n*\n1\n2\n3", tests=[T("one", "output_of(lambda: bounce(1))", "1\n*\n1", hidden=True)], hints=["Code after the recursive call runs on the way back.", "The base case prints *."]),
        task("easy", "Fast power", "Write `power(x, n)` by divide and conquer (halve n each time) and count the multiplications in a list COUNT:\n\n```\n1024 (5 calls)\n1 (1 calls)\n59049 (5 calls)\n```",
             requirements=["Count calls with COUNT[0] += 1."], constraints=MOD, starter="COUNT = [0]\n",
             solution='COUNT = [0]\n\n\ndef power(x, n):\n    COUNT[0] += 1\n    if n == 0:\n        return 1\n    half = power(x, n // 2)\n    if n % 2 == 0:\n        return half * half\n    return half * half * x\n\n\nfor x, n in [(2, 10), (7, 0), (3, 10)]:\n    COUNT[0] = 0\n    result = power(x, n)\n    print(f"{result} ({COUNT[0]} calls)")',
             out="1024 (5 calls)\n1 (1 calls)\n59049 (5 calls)", tests=[T("odd", "power(2, 7)", 128, hidden=True)], hints=["Compute power(x, n // 2) once.", "Square it, and multiply by x if n is odd."]),
        task("easy", "Flatten", "Write a recursive `flatten(items)` that flattens lists nested to any depth:\n\n```\n[1, 2, 3, 4, 5, 6]\n[]\n```",
             requirements=["Use isinstance(item, list)."], constraints=MOD, starter="",
             solution="def flatten(items):\n    result = []\n    for item in items:\n        if isinstance(item, list):\n            result.extend(flatten(item))\n        else:\n            result.append(item)\n    return result\n\n\nprint(flatten([1, [2, [3, [4]]], [5], 6]))\nprint(flatten([[], [[]]]))",
             out="[1, 2, 3, 4, 5, 6]\n[]", tests=[T("words", "flatten(['a', ['b', ['c']]])", ["a", "b", "c"], hidden=True)], hints=["Lists are flattened recursively.", "Other items are appended."]),
        task("easy", "Memoized Fibonacci", "Write `fib(n)` with your own memo dictionary (no lru_cache) and print fib(50) and how many values are stored:\n\n```\n12586269025\n49 stored\n```",
             requirements=["Store answers for n >= 2 in MEMO."], constraints=MOD, starter="MEMO = {}\n",
             solution='MEMO = {}\n\n\ndef fib(n):\n    if n < 2:\n        return n\n    if n not in MEMO:\n        MEMO[n] = fib(n - 1) + fib(n - 2)\n    return MEMO[n]\n\n\nprint(fib(50))\nprint(len(MEMO), "stored")',
             out="12586269025\n49 stored", tests=[T("small", "[fib(0), fib(1), fib(10)]", [0, 1, 55], hidden=True), T("own memo", "'lru_cache' not in _SOURCE", True, hidden=True)], hints=["Check MEMO before computing.", "Base cases aren't stored."]),
        task("intermediate", "Count paths in a grid", "How many ways are there to walk from the top-left to the bottom-right of a grid moving only right or down? `paths(r, c)` = `paths(r - 1, c) + paths(r, c - 1)`, with 1 way along the edges. Use lru_cache:\n\n```\n6\n184756\n```",
             requirements=["Memoize."], constraints=MOD, starter="from functools import lru_cache\n",
             solution="from functools import lru_cache\n\n\n@lru_cache(maxsize=None)\ndef paths(rows, cols):\n    if rows == 1 or cols == 1:\n        return 1\n    return paths(rows - 1, cols) + paths(rows, cols - 1)\n\n\nprint(paths(3, 3))\nprint(paths(11, 11))",
             out="6\n184756", tests=[T("more", "[paths(1, 5), paths(2, 2), paths(3, 7)]", [1, 2, 28], hidden=True), T("cached", "'lru_cache' in _SOURCE", True, hidden=True)], hints=["A single row or column has one path.", "@lru_cache(maxsize=None) above the function."]),
        task("intermediate", "Nested totals", "An order is a nested structure of dicts and lists where every number is a price. Write `total(data)` that adds up every number at any depth:\n\n```\n47.5\n```",
             requirements=["Handle dicts, lists and numbers."], constraints=MOD, starter='ORDER = {"food": [12.5, {"drinks": [3, 4]}], "delivery": 3, "extras": {"gift": [10, {"card": 15}]}}\n',
             solution='ORDER = {"food": [12.5, {"drinks": [3, 4]}], "delivery": 3, "extras": {"gift": [10, {"card": 15}]}}\n\n\ndef total(data):\n    if isinstance(data, dict):\n        return sum(total(v) for v in data.values())\n    if isinstance(data, list):\n        return sum(total(v) for v in data)\n    return data\n\n\nprint(total(ORDER))',
             out="47.5", tests=[T("empty", "[total({}), total([]), total(7)]", [0, 0, 7], hidden=True)], hints=["Dicts: sum over values; lists: sum over items.", "A number is its own total."]),
        task("intermediate", "All permutations", "Write `permutations(items)` with backtracking (no itertools) returning every ordering:\n\n```\n['abc', 'acb', 'bac', 'bca', 'cab', 'cba']\n6\n```",
             requirements=["Choose, explore, un-choose."], constraints=MOD, starter="",
             solution="def permutations(items):\n    result = []\n    used = [False] * len(items)\n    chosen = []\n\n    def explore():\n        if len(chosen) == len(items):\n            result.append(chosen[:])\n            return\n        for i in range(len(items)):\n            if not used[i]:\n                used[i] = True\n                chosen.append(items[i])\n                explore()\n                chosen.pop()\n                used[i] = False\n\n    explore()\n    return result\n\n\nperms = permutations(list('abc'))\nprint([''.join(p) for p in perms])\nprint(len(perms))",
             out="['abc', 'acb', 'bac', 'bca', 'cab', 'cba']\n6", tests=[T("small", "[permutations([]), permutations([1])]", [[[]], [[1]]], hidden=True), T("no itertools", "'itertools' not in _SOURCE", True, hidden=True)], hints=["Mark items as used while they're chosen.", "Save a copy when every item is chosen."]),
        task("intermediate", "Making change", "Count the ways to make an amount from the coins (order doesn't matter) with memoized recursion: `ways(amount, i)` = ways using coin i at least once + ways skipping coin i:\n\n```\n4\n451\n```",
             requirements=["Use lru_cache."], constraints=MOD, starter="from functools import lru_cache\n\nCOINS = (1, 2, 5, 10, 20, 50)\n",
             solution="from functools import lru_cache\n\nCOINS = (1, 2, 5, 10, 20, 50)\n\n\n@lru_cache(maxsize=None)\ndef ways(amount, i=0):\n    if amount == 0:\n        return 1\n    if amount < 0 or i == len(COINS):\n        return 0\n    return ways(amount - COINS[i], i) + ways(amount, i + 1)\n\n\nprint(ways(5))\nprint(ways(50))",
             out="4\n451", tests=[T("small", "[ways(0), ways(1), ways(3)]", [1, 1, 2], hidden=True)], hints=["Exactly 0 left means one way.", "Either use COINS[i] again, or move on to the next coin."]),
        task("intermediate", "Merge sort, recursively", "Write a recursive `merge_sort(items)` that also counts how deep the recursion went, returning `(sorted_list, depth)`:\n\n```\n[1, 2, 3, 5, 8, 9, 13, 21]\ndepth 4\n```",
             requirements=["Depth of a 0- or 1-item list is 1."], constraints=MOD, starter="",
             solution='def merge(a, b):\n    out = []\n    i = j = 0\n    while i < len(a) and j < len(b):\n        if a[i] <= b[j]:\n            out.append(a[i])\n            i += 1\n        else:\n            out.append(b[j])\n            j += 1\n    return out + a[i:] + b[j:]\n\n\ndef merge_sort(items):\n    if len(items) <= 1:\n        return items, 1\n    mid = len(items) // 2\n    left, d1 = merge_sort(items[:mid])\n    right, d2 = merge_sort(items[mid:])\n    return merge(left, right), 1 + max(d1, d2)\n\n\nresult, depth = merge_sort([8, 3, 13, 1, 21, 5, 9, 2])\nprint(result)\nprint("depth", depth)',
             out="[1, 2, 3, 5, 8, 9, 13, 21]\ndepth 4", tests=[T("sizes", "[merge_sort([])[1], merge_sort([2, 1])[1], merge_sort(list(range(16)))[1]]", [1, 2, 5], hidden=True)], hints=["Depth is 1 + the deeper half.", "Return a tuple from every call."]),
        task("advanced", "N queens", "Place n queens on an n × n board so no two share a row, column or diagonal. Use backtracking, one queen per row, and count the solutions. Print the first solution for n = 4 as a board:\n\n```\n.Q..\n...Q\nQ...\n..Q.\nSolutions for 4: 2\nSolutions for 6: 4\n```",
             requirements=["Prune with sets of used columns and diagonals."], constraints=MOD, starter="",
             solution='def solve(n):\n    solutions = []\n    cols, diag1, diag2 = set(), set(), set()\n    placed = []\n\n    def place(row):\n        if row == n:\n            solutions.append(placed[:])\n            return\n        for c in range(n):\n            if c in cols or row - c in diag1 or row + c in diag2:\n                continue\n            cols.add(c)\n            diag1.add(row - c)\n            diag2.add(row + c)\n            placed.append(c)\n            place(row + 1)\n            placed.pop()\n            cols.remove(c)\n            diag1.remove(row - c)\n            diag2.remove(row + c)\n\n    place(0)\n    return solutions\n\n\nfirst = solve(4)[0]\nfor c in first:\n    print("." * c + "Q" + "." * (4 - c - 1))\nprint("Solutions for 4:", len(solve(4)))\nprint("Solutions for 6:", len(solve(6)))',
             out=".Q..\n...Q\nQ...\n..Q.\nSolutions for 4: 2\nSolutions for 6: 4", tests=[T("eight", "len(solve(8))", 92, hidden=True), T("tiny", "[len(solve(1)), len(solve(3))]", [1, 0], hidden=True)], hints=["row - c is the same along one diagonal, row + c along the other.", "Remove everything you added after the recursive call."]),
        task("advanced", "Solve a maze", "Find a path through the maze from S to E with backtracking: mark a square as part of the path, try the four directions (down, right, up, left), and unmark it if none works. Print the maze with the path drawn as `*`:\n\n```\nS*##\n#*#.\n#**#\n##*E\n```",
             requirements=["Return True when E is reached."], constraints=MOD, starter='MAZE = ["S.##", "#.#.", "#..#", "##.E"]\n',
             solution='MAZE = ["S.##", "#.#.", "#..#", "##.E"]\ngrid = [list(row) for row in MAZE]\n\n\ndef solve(r, c):\n    if not (0 <= r < len(grid) and 0 <= c < len(grid[0])):\n        return False\n    if grid[r][c] == "E":\n        return True\n    if grid[r][c] not in (".", "S"):\n        return False\n    if grid[r][c] == ".":\n        grid[r][c] = "*"\n    else:\n        grid[r][c] = "s"\n    for dr, dc in [(1, 0), (0, 1), (-1, 0), (0, -1)]:\n        if solve(r + dr, c + dc):\n            return True\n    grid[r][c] = "." if grid[r][c] == "*" else "S"\n    return False\n\n\nsolve(0, 0)\ngrid[0][0] = "S"\nfor row in grid:\n    print("".join(row))',
             out="S*##\n#*#.\n#**#\n##*E", tests=[T("blocked", "(grid.__setitem__(slice(None), [list('S#'), list('#E')]), solve(0, 0))[1]", False, hidden=True)], hints=["Mark the square before exploring, unmark it when backing out.", "Walls and squares already on the path are dead ends."]),
        task("advanced", "Word break", "Can TEXT be split into words from WORDS? Write `split_words(text)` with memoized recursion returning one split as a list (the first found, trying shorter words first) or None:\n\n```\n['apple', 'pen', 'apple']\n['cat', 'sand', 'dog']\nNone\n```",
             requirements=["Memoize on the starting position."], constraints=MOD, starter='from functools import lru_cache\n\nWORDS = {"apple", "pen", "cat", "cats", "and", "sand", "dog"}\n',
             solution='from functools import lru_cache\n\nWORDS = {"apple", "pen", "cat", "cats", "and", "sand", "dog"}\n\n\ndef split_words(text):\n    @lru_cache(maxsize=None)\n    def from_pos(i):\n        if i == len(text):\n            return ()\n        for j in range(i + 1, len(text) + 1):\n            if text[i:j] in WORDS:\n                rest = from_pos(j)\n                if rest is not None:\n                    return (text[i:j],) + rest\n        return None\n\n    result = from_pos(0)\n    return list(result) if result is not None else None\n\n\nprint(split_words("applepenapple"))\nprint(split_words("catsanddog"))\nprint(split_words("catsandog"))',
             out="['apple', 'pen', 'apple']\n['cat', 'sand', 'dog']\nNone", tests=[T("empty", "split_words('')", [], hidden=True), T("long", "split_words('pen' * 300) is not None", True, hidden=True)], hints=["from_pos(i) answers: can text[i:] be split?", "Return tuples so they can be cached."]),
        task("debugging", "Fix: no base case", "This function never stops. Add the missing base case so it counts the items in a nested list:\n\n```\n5\n```",
             requirements=["Keep it recursive."], constraints=MOD, starter="def count(items):\n    return sum(count(i) for i in items)\n\n\nprint(count([1, [2, 3], [[4]], 5]))\n",
             solution="def count(items):\n    if not isinstance(items, list):\n        return 1\n    return sum(count(i) for i in items)\n\n\nprint(count([1, [2, 3], [[4]], 5]))", out="5", hints=["A number isn't a list, and counts as 1.", "Check isinstance before looping."]),
        task("debugging", "Fix: shared list in the results", "Every saved subset ends up empty because the shared `chosen` list is saved instead of a copy. Fix it:\n\n```\n[[], ['a'], ['a', 'b'], ['b']]\n```",
             requirements=["Keep the backtracking."], constraints=MOD, starter="result = []\n\n\ndef subsets(items, start, chosen):\n    result.append(chosen)\n    for i in range(start, len(items)):\n        chosen.append(items[i])\n        subsets(items, i + 1, chosen)\n        chosen.pop()\n\n\nsubsets(['a', 'b'], 0, [])\nprint(result)\n",
             solution="result = []\n\n\ndef subsets(items, start, chosen):\n    result.append(chosen[:])\n    for i in range(start, len(items)):\n        chosen.append(items[i])\n        subsets(items, i + 1, chosen)\n        chosen.pop()\n\n\nsubsets(['a', 'b'], 0, [])\nprint(result)", out="[[], ['a'], ['a', 'b'], ['b']]", hints=["All the saved entries are the same list object.", "Save chosen[:] instead."]),
        task("real-world", "Budget shopping", "With a budget, find the combination of items with the **highest total value** that fits (each item at most once), using backtracking with pruning. Read budgets until `done`:\n\n```\nBudget: 10\nheadphones + book: £10, value 13\nBudget: 3\nbook: £3, value 4\nBudget: 1\nNothing fits\nBudget: done\n```",
             requirements=["Write best_choice(budget) returning (cost, value, names)."], constraints=MOD + INP, stdin="10\n3\n1\ndone\n",
             starter='# (name, price, value)\nITEMS = [("headphones", 7, 9), ("book", 3, 4), ("game", 8, 10), ("snack", 2, 1)]\n',
             solution='# (name, price, value)\nITEMS = [("headphones", 7, 9), ("book", 3, 4), ("game", 8, 10), ("snack", 2, 1)]\n\n\ndef best_choice(budget):\n    best = (0, 0, [])\n    chosen = []\n\n    def explore(i, cost, value):\n        nonlocal best\n        if value > best[1]:\n            best = (cost, value, chosen[:])\n        for j in range(i, len(ITEMS)):\n            name, price, worth = ITEMS[j]\n            if cost + price <= budget:\n                chosen.append(name)\n                explore(j + 1, cost + price, value + worth)\n                chosen.pop()\n\n    explore(0, 0, 0)\n    return best\n\n\nwhile True:\n    text = input("Budget: ").strip()\n    if text == "done":\n        break\n    cost, value, names = best_choice(int(text))\n    if names:\n        print(f"{\' + \'.join(names)}: £{cost}, value {value}")\n    else:\n        print("Nothing fits")',
             out="Budget: 10\nheadphones + book: £10, value 13\nBudget: 3\nbook: £3, value 4\nBudget: 1\nNothing fits\nBudget: done", sample_lines=2,
             tests=[T("all", "best_choice(20)[1:]", [24, ["headphones", "book", "game", "snack"]], hidden=True)], hints=["Only explore an item if it still fits (pruning).", "Keep the best (cost, value, names) seen so far."]),
    ],
    challenge=challenge("Intermediate", "Climbing stairs",
        "You can climb 1, 2 or 3 steps at a time. Write a memoized `climb(n)` that counts the ways to climb n steps:\n\n```\n4\n274\n53798080\n```",
        requirements=["Use lru_cache or a memo dict."], constraints=MOD, starter="",
        solution="from functools import lru_cache\n\n\n@lru_cache(maxsize=None)\ndef climb(n):\n    if n < 0:\n        return 0\n    if n == 0:\n        return 1\n    return climb(n - 1) + climb(n - 2) + climb(n - 3)\n\n\nprint(climb(3))\nprint(climb(10))\nprint(climb(30))",
        out="4\n274\n53798080", tests=[T("small", "[climb(0), climb(1), climb(2)]", [1, 1, 2], hidden=True)],
        hints=["The last move was 1, 2 or 3 steps.", "0 steps: one way (do nothing)."]),
)

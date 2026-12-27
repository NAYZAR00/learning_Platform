"""Module 15, lessons 1-2: Big O notation and Time complexity."""
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD

L1 = lesson(
    title="Big O notation",
    minutes=40,
    objectives=[
        "Explain what Big O notation measures and why it matters.",
        "Count the basic steps an algorithm takes as its input grows.",
        "Simplify step counts by dropping constants and smaller terms.",
        "Recognise the common growth rates O(1), O(log n), O(n), O(n log n) and O(n²).",
        "Tell apart the best, worst and average cases of an algorithm.",
    ],
    intro=P("""
        Two programs can give the same answer, yet one finishes in a blink and the other takes all night once the data gets big. Timing them on your laptop doesn't settle it: another computer, or more data, gives different numbers.

        **Big O notation** describes how the work an algorithm does **grows** as its input grows. It lets you compare algorithms before you run them and predict what happens with a million items instead of ten.
    """),
    definition=P("""
        **Big O notation** gives an upper bound on how an algorithm's number of steps grows with the input size `n`, ignoring constant factors:

        ```
        def total(items):          # n = len(items)
            result = 0             # 1 step
            for x in items:        # the loop runs n times
                result += x        # 1 step each time
            return result          # about n + 2 steps: O(n)
        ```

        We say `total` is **O(n)**, "order n": double the list, roughly double the work.
    """),
    why=P("""
        - **Predict**: know how a program behaves on big data before it's slow.
        - **Compare**: choose between algorithms without running both.
        - **Talk about it**: Big O is the shared language of programmers, interviews and documentation.
    """),
    how=P("""
        1. Decide what `n` is: usually the length of the input.
        2. Count the basic steps (comparisons, assignments, arithmetic) as a formula in n.
        3. Keep only the fastest-growing term.
        4. Drop constant multipliers: 3n + 5 becomes O(n).
        5. Say which case you mean: usually the worst case.
    """),
    syntax=dict(
        code=D('''
            def count_steps(n):
                steps = 0
                for i in range(n):
                    steps += 1
                for i in range(n):
                    for j in range(n):
                        steps += 1
                return steps

            print(count_steps(10), count_steps(20))
        '''),
        notes=[
            "A function that counts its own work.",
            "Start at zero.",
            "A loop of n steps: O(n).",
            "One step each time.",
            "Nested loops: n × n steps.",
            "The inner loop.",
            "One step each time.",
            "n + n² steps in total.",
            "110 420: doubling n roughly quadruples the work, so it's O(n²).",
        ],
    ),
    explanation=[
        dict(heading="What Big O measures", body=P("""
            Big O doesn't measure seconds. It measures **growth**: how the number of steps changes as `n` gets larger.

            | n | O(n) steps | O(n²) steps |
            |---|---|---|
            | 10 | 10 | 100 |
            | 1 000 | 1 000 | 1 000 000 |
            | 1 000 000 | 1 000 000 | 1 000 000 000 000 |

            For small n almost anything is fast; Big O tells you what happens when n is large.
        """)),
        dict(heading="Counting steps", body=P("""
            Count the operations that happen each time, and how many times:

            ```
            def has_negative(nums):
                for x in nums:         # up to n times
                    if x < 0:          # 1 comparison each
                        return True
                return False
            ```

            At most n comparisons: O(n). A fixed number of steps that doesn't depend on n is O(1).
        """)),
        dict(heading="Dropping constants", body=P("""
            Only the **shape** of the growth matters:

            - `3n + 7` → O(n): the 3 and the 7 don't change the shape.
            - `n² + 100n` → O(n²): for big n, n² dwarfs 100n.
            - `5` → O(1): constant.
            - Two loops one after the other, n + n = 2n → O(n).
        """)),
        dict(heading="Common growth rates", body=P("""
            From fastest to slowest:

            | Big O | Name | Example |
            |---|---|---|
            | O(1) | constant | `items[0]`, `d[key]` |
            | O(log n) | logarithmic | binary search |
            | O(n) | linear | a loop over a list |
            | O(n log n) | linearithmic | good sorting (`sorted`) |
            | O(n²) | quadratic | comparing every pair |
            | O(2ⁿ) | exponential | trying every subset |
        """)),
        dict(heading="Best, worst and average cases", body=P("""
            The same algorithm can take different numbers of steps for different inputs of the same size:

            ```
            def find(items, target):
                for i, x in enumerate(items):
                    if x == target:
                        return i
                return -1
            ```

            - **Best case**: target is first, 1 step: O(1).
            - **Worst case**: target is last or missing, n steps: O(n).
            - **Average case**: about n/2 steps: still O(n).

            Big O usually means the **worst case**, because that's the guarantee.
        """)),
    ],
    examples=[
        example("Counting the steps of a loop", '''
            def total(items):
                steps = 0
                result = 0
                for x in items:
                    result += x
                    steps += 1
                return result, steps

            print(total([4, 8, 15]))
            print(total(list(range(100))))
        ''', "(27, 3)\n(4950, 100)", [
            "Add up a list and count the loop steps.",
            "The step counter.",
            "The running total.",
            "One pass over the list.",
            "The real work.",
            "Count it.",
            "Return both.",
            "3 items, 3 steps.",
            "100 items, 100 steps: O(n).",
        ]),
        example("Growth of different formulas", '''
            for n in [10, 100, 1000]:
                linear = 3 * n + 7
                quadratic = n * n + 100 * n
                print(n, linear, quadratic)
        ''', "10 37 1100\n100 307 20000\n1000 3007 1100000", [
            "Try bigger and bigger n.",
            "3n + 7 grows like n.",
            "n² + 100n grows like n².",
            "For large n the n² term takes over.",
        ]),
        example("Nested loops", '''
            def pairs(items):
                count = 0
                for a in items:
                    for b in items:
                        count += 1
                return count

            for n in [5, 10, 20]:
                print(n, pairs(list(range(n))))
        ''', "5 25\n10 100\n20 400", [
            "Look at every pair.",
            "Count the steps.",
            "Outer loop: n times.",
            "Inner loop: n times for each.",
            "One step per pair.",
            "n × n in total.",
            "Try three sizes.",
            "Doubling n quadruples the work: O(n²).",
        ]),
        example("Constant time", '''
            def first_and_last(items):
                return items[0], items[-1]

            small = [1, 2, 3]
            big = list(range(1_000_000))
            print(first_and_last(small), first_and_last(big))
        ''', "(1, 3) (0, 999999)", [
            "Two index lookups...",
            "...the same work for any length: O(1).",
            "A short list.",
            "A long list.",
            "Both take the same tiny number of steps.",
        ]),
        example("Best and worst cases", '''
            def find(items, target):
                checks = 0
                for x in items:
                    checks += 1
                    if x == target:
                        return checks
                return checks

            data = list(range(1, 11))
            print("best:", find(data, 1))
            print("worst:", find(data, 99))
        ''', "best: 1\nworst: 10", [
            "Count how many items are checked.",
            "Start at zero.",
            "Look at each item.",
            "One more check.",
            "Found it?",
            "Stop early.",
            "Not found: every item was checked.",
            "Ten numbers.",
            "The first item: 1 check.",
            "Missing: n checks, the worst case.",
        ]),
    ],
    applications=[
        dict(title="Choosing an algorithm", body="Pick the O(n log n) sort over an O(n²) one for big data."),
        dict(title="Spotting slow code", body="A loop inside a loop over big data is a warning sign."),
        dict(title="Reading documentation", body="Libraries list the Big O of their operations."),
        dict(title="Interviews", body="Explaining the cost of your solution is a standard question."),
    ],
    comparison=dict(
        title="Steps for each growth rate",
        intro="Roughly how many steps each takes.",
        columns=["Big O", "n = 10", "n = 1 000", "n = 1 000 000"],
        rows=[
            ["O(1)", "1", "1", "1"],
            ["O(log n)", "3", "10", "20"],
            ["O(n)", "10", "1 000", "1 000 000"],
            ["O(n log n)", "33", "10 000", "20 000 000"],
            ["O(n²)", "100", "1 000 000", "1 000 000 000 000"],
        ],
    ),
    mistakes=[
        mistake("Timing once and calling it Big O", '''
            # "It took 0.01 seconds, so it's fast"
        ''', '''
            # Count how the steps grow as n doubles
        ''', "Big O is about growth, not one measurement."),
        mistake("Keeping constants", '''
            # O(2n + 5)
        ''', '''
            # O(n)
        ''', "Drop constant factors and smaller terms."),
        mistake("Adding nested loops instead of multiplying", '''
            # for a in items: for b in items: ...   -> O(2n)
        ''', '''
            # for a in items: for b in items: ...   -> O(n²)
        ''', "Nested loops multiply; loops one after another add."),
        mistake("Only thinking about the best case", '''
            # find() is O(1): the target might be first
        ''', '''
            # find() is O(n) in the worst case
        ''', "Big O usually describes the worst case."),
    ],
    best=[
        "Decide what n is before counting.",
        "Keep only the fastest-growing term.",
        "Watch for loops inside loops.",
        "Describe the worst case unless told otherwise.",
        "Prefer clear code until Big O shows a real problem.",
    ],
    summary=[
        "Big O describes how the number of steps grows with the input size.",
        "Count steps as a formula in n.",
        "Drop constants and smaller terms: 3n + 7 is O(n).",
        "Common rates: O(1), O(log n), O(n), O(n log n), O(n²).",
        "Big O usually means the worst case.",
    ],
    quiz=[
        output('''
            steps = 0
            for i in range(4):
                for j in range(4):
                    steps += 1
            print(steps)
        ''', ["16", "8", "4"], 0, "Nested loops multiply: 4 × 4.",
            whys={1: "Nested loops multiply, they don't add.", 2: "The inner loop runs for every outer step."}, topic="Counting steps"),
        output('''
            steps = 0
            for i in range(5):
                steps += 1
            for j in range(5):
                steps += 1
            print(steps)
        ''', ["10", "25", "5"], 0, "Two loops one after the other add: 5 + 5.",
            whys={1: "They aren't nested.", 2: "There are two loops."}, topic="Counting steps"),
        output('''
            def checks(items, target):
                n = 0
                for x in items:
                    n += 1
                    if x == target:
                        break
                return n
            print(checks([7, 3, 9], 7), checks([7, 3, 9], 5))
        ''', ["1 3", "3 3", "1 1"], 0, "Found first: 1 check; missing: every item.",
            whys={1: "The search stops when it finds 7.", 2: "5 isn't there, so all 3 are checked."}, topic="Best, worst and average cases"),
        output('''
            n = 100
            print(3 * n + 7, n * n)
        ''', ["307 10000", "300 100", "307 200"], 0, "For n = 100, n² is already far bigger than 3n + 7.",
            whys={1: "Work out 3 × 100 + 7.", 2: "n × n is 10 000."}, topic="Dropping constants"),
        choice("What is 4n² + 3n + 10 in Big O?", ["O(n²)", "O(4n²)", "O(n² + n)", "O(n)"], 0,
               "Keep the fastest-growing term and drop its constant.", whys={1: "Drop the constant 4.", 2: "Drop the smaller term.", 3: "n² grows faster."}, topic="Dropping constants"),
        write("Count the steps of two nested loops that each run 6 times, and print the count: `36`.", "36", '''
            steps = 0
            for i in range(6):
                for j in range(6):
                    steps += 1
            print(steps)
        ''', "Nested loops multiply: 6 × 6.", topic="Counting steps"),
        choice("What does Big O measure?", ["How the work grows as the input grows", "The exact running time in seconds", "How much code there is", "The speed of the computer"], 0,
               "It's about growth, independent of the machine.", whys={1: "Seconds depend on the computer.", 2: "Length of code doesn't matter.", 3: "It ignores the machine."}, topic="What Big O measures"),
        error('''
            def first(items):
                return items[0]
            print(first([3, 4]))
            print(first([]))
        ''', 1, "An O(1) lookup still fails on an empty list: there is no items[0].", raises="IndexError", topic="Best, worst and average cases"),
        blanks("Complete the comments with the right Big O.", '''
            def a(items):
                return items[-1]          # ___
            def b(items):
                return sum(items)         # ___
            print(a([1, 2]), b([1, 2]))
        ''', ["O(1)", "O(n)", "O(n²)", "O(log n)"], ["O(1)", "O(n)"], "An index is constant; sum looks at every item.", expect="2 3", topic="Common growth rates"),
        match([["items[3]", "O(1)"], ["for x in items: ...", "O(n)"], ["for a in items: for b in items: ...", "O(n²)"], ["Halving the range each step", "O(log n)"]],
              prompt="Match each piece of code to its growth rate.", topic="Common growth rates"),
        arrange("Arrange the lines so the program prints how many steps a nested loop takes for n = 3: `9`.", ["n = 3", "steps = 0", "for i in range(n):", "    for j in range(n):", "        steps += 1", "print(steps)"],
                "Set up, nest the loops, then print.", expect="9", topic="Counting steps"),
    ],
    tasks=[
        task("easy", "Count loop steps", "Write `loop_steps(n)` that runs a loop n times, counting each step, and returns the count. Print it for 5 and 50:\n\n```\n5\n50\n```",
             requirements=["Use a loop and a counter."], constraints=MOD, starter="",
             solution="def loop_steps(n):\n    steps = 0\n    for _ in range(n):\n        steps += 1\n    return steps\n\n\nprint(loop_steps(5))\nprint(loop_steps(50))", out="5\n50",
             tests=[T("zero", "[loop_steps(0), loop_steps(7)]", [0, 7], hidden=True)], hints=["steps = 0 before the loop.", "Add 1 inside the loop."]),
        task("easy", "Nested steps", "Write `pair_steps(n)` that counts the steps of a loop inside a loop, both of n. Print a table:\n\n```\n2 4\n4 16\n8 64\n```",
             requirements=["Use nested loops."], constraints=MOD, starter="",
             solution="def pair_steps(n):\n    steps = 0\n    for _ in range(n):\n        for _ in range(n):\n            steps += 1\n    return steps\n\n\nfor n in [2, 4, 8]:\n    print(n, pair_steps(n))", out="2 4\n4 16\n8 64",
             tests=[T("pairs", "pair_steps(5)", 25, hidden=True)], hints=["One loop inside the other.", "Each inner step adds 1."]),
        task("easy", "Simplify the formula", "Fill in the dictionary SIMPLE with the Big O of each step formula, then print them:\n\n```\n3n + 2 -> O(n)\nn² + n -> O(n²)\n500 -> O(1)\n2n + 3n -> O(n)\n```",
             requirements=["Keep the formulas in the order given."], constraints=MOD, starter='FORMULAS = ["3n + 2", "n² + n", "500", "2n + 3n"]\nSIMPLE = {}\n',
             solution='FORMULAS = ["3n + 2", "n² + n", "500", "2n + 3n"]\nSIMPLE = {"3n + 2": "O(n)", "n² + n": "O(n²)", "500": "O(1)", "2n + 3n": "O(n)"}\nfor f in FORMULAS:\n    print(f, "->", SIMPLE[f])', out="3n + 2 -> O(n)\nn² + n -> O(n²)\n500 -> O(1)\n2n + 3n -> O(n)",
             tests=[T("answers", "[SIMPLE[f] for f in FORMULAS]", ["O(n)", "O(n²)", "O(1)", "O(n)"], hidden=True)], hints=["Keep only the biggest term.", "A plain number is O(1)."]),
        task("easy", "Checks for a search", "Write `checks(items, target)` that searches items one by one and returns how many items it looked at (all of them if the target is missing). Print the best and worst cases:\n\n```\nBest: 1\nWorst: 6\n```",
             requirements=["Stop as soon as the target is found."], constraints=MOD, starter="DATA = [4, 8, 15, 16, 23, 42]\n",
             solution='DATA = [4, 8, 15, 16, 23, 42]\n\n\ndef checks(items, target):\n    count = 0\n    for x in items:\n        count += 1\n        if x == target:\n            break\n    return count\n\n\nprint("Best:", checks(DATA, 4))\nprint("Worst:", checks(DATA, 99))', out="Best: 1\nWorst: 6",
             tests=[T("middle", "checks([1, 2, 3, 4], 3)", 3, hidden=True)], hints=["Count before comparing.", "break when found."]),
        task("easy", "Growth table", "Print n, n², and how many times bigger n² is when n doubles, for n = 10, 20, 40:\n\n```\n10 100\n20 400 x4\n40 1600 x4\n```",
             requirements=["Work out the ratio from the previous row."], constraints=MOD, starter="",
             solution='previous = None\nfor n in [10, 20, 40]:\n    square = n * n\n    if previous is None:\n        print(n, square)\n    else:\n        print(n, square, f"x{square // previous}")\n    previous = square', out="10 100\n20 400 x4\n40 1600 x4",
             tests=[T("loop", "_has('For')", True, hidden=True)], hints=["Remember the previous square.", "square // previous"]),
        task("intermediate", "Which grows faster?", "Write `crossover(f, g)` that returns the smallest n from 2 to 1000 where f(n) > g(n), or None. Use it to find where n² overtakes 50n and where 2ⁿ overtakes n³:\n\n```\n51\n10\n```",
             requirements=["f and g are functions."], constraints=MOD, starter="",
             solution="def crossover(f, g):\n    for n in range(2, 1001):\n        if f(n) > g(n):\n            return n\n    return None\n\n\nprint(crossover(lambda n: n * n, lambda n: 50 * n))\nprint(crossover(lambda n: 2 ** n, lambda n: n ** 3))", out="51\n10",
             tests=[T("never", "crossover(lambda n: n, lambda n: n + 1)", None, hidden=True)], hints=["Loop over n from 1 to 1000.", "Return the first n where f(n) > g(n)."]),
        task("intermediate", "Count comparisons", "Write `has_duplicate(items)` that compares every pair (i < j) and returns `(answer, comparisons)`, stopping at the first duplicate. Print the results:\n\n```\n(False, 10)\n(True, 1)\n(True, 10)\n```",
             requirements=["Count each comparison."], constraints=MOD, starter="",
             solution="def has_duplicate(items):\n    comparisons = 0\n    for i in range(len(items)):\n        for j in range(i + 1, len(items)):\n            comparisons += 1\n            if items[i] == items[j]:\n                return True, comparisons\n    return False, comparisons\n\n\nprint(has_duplicate([1, 2, 3, 4, 5]))\nprint(has_duplicate([7, 7, 1, 2, 3]))\nprint(has_duplicate([1, 2, 3, 4, 4]))", out="(False, 10)\n(True, 1)\n(True, 10)",
             tests=[T("count", "list(has_duplicate(list(range(10))))", [False, 45], hidden=True)], hints=["j starts at i + 1.", "n items give n(n-1)/2 pairs."]),
        task("intermediate", "Average case", "Write `average_checks(items)` that works out the average number of checks a linear search needs over every item in the list (searching for each one in turn). Print it for lists of 4 and 10 items:\n\n```\n2.5\n5.5\n```",
             requirements=["Reuse a checks(items, target) function."], constraints=MOD, starter="",
             solution="def checks(items, target):\n    count = 0\n    for x in items:\n        count += 1\n        if x == target:\n            break\n    return count\n\n\ndef average_checks(items):\n    return sum(checks(items, t) for t in items) / len(items)\n\n\nprint(average_checks(list(range(4))))\nprint(average_checks(list(range(10))))", out="2.5\n5.5",
             tests=[T("one", "average_checks(['a'])", 1.0, hidden=True)], hints=["Search for each item and add the checks.", "Divide by the number of items: about n/2."]),
        task("intermediate", "Label the growth", "Write `growth(counts)` that takes the step counts for n = 10, 20, 40 and returns `O(1)`, `O(n)` or `O(n²)` by looking at how the count changes when n doubles (×1, about ×2, about ×4). Print it for three functions:\n\n```\nO(1)\nO(n)\nO(n²)\n```",
             requirements=["Use the ratio of the last two counts."], constraints=MOD, starter="def steps_a(n):\n    return 3\n\n\ndef steps_b(n):\n    return 2 * n + 1\n\n\ndef steps_c(n):\n    return n * n + n\n",
             solution='def steps_a(n):\n    return 3\n\n\ndef steps_b(n):\n    return 2 * n + 1\n\n\ndef steps_c(n):\n    return n * n + n\n\n\ndef growth(counts):\n    ratio = counts[-1] / counts[-2]\n    if ratio < 1.5:\n        return "O(1)"\n    if ratio < 3:\n        return "O(n)"\n    return "O(n²)"\n\n\nfor f in [steps_a, steps_b, steps_c]:\n    print(growth([f(n) for n in [10, 20, 40]]))', out="O(1)\nO(n)\nO(n²)",
             tests=[T("labels", "[growth([5, 5, 5]), growth([10, 21, 41]), growth([100, 410, 1640])]", ["O(1)", "O(n)", "O(n²)"], hidden=True)], hints=["ratio = counts[-1] / counts[-2]", "About 1, 2 or 4."]),
        task("intermediate", "Two loops in a row", "Write `steps(n)` for code with a loop of n, then another loop of n, then a nested loop of n by n, returning the total. Print the total and the Big O for n = 10:\n\n```\n120 steps: O(n²)\n```",
             requirements=["Count with real loops."], constraints=MOD, starter="",
             solution='def steps(n):\n    total = 0\n    for _ in range(n):\n        total += 1\n    for _ in range(n):\n        total += 1\n    for _ in range(n):\n        for _ in range(n):\n            total += 1\n    return total\n\n\nprint(f"{steps(10)} steps: O(n²)")', out="120 steps: O(n²)",
             tests=[T("steps", "[steps(1), steps(3)]", [3, 15], hidden=True)], hints=["n + n + n².", "The n² term decides the Big O."]),
        task("advanced", "Step-counting decorator", "Write a decorator `count_calls` that counts how many times a function is called (in `wrapper.calls`). Use it on a recursive `fib(n)` and print how the number of calls grows:\n\n```\nfib(5) = 5 in 15 calls\nfib(10) = 55 in 177 calls\nfib(15) = 610 in 1973 calls\n```",
             requirements=["Reset the count before each run."], constraints=MOD, starter="import functools\n",
             solution='import functools\n\n\ndef count_calls(func):\n    @functools.wraps(func)\n    def wrapper(*args):\n        wrapper.calls += 1\n        return func(*args)\n    wrapper.calls = 0\n    return wrapper\n\n\n@count_calls\ndef fib(n):\n    if n < 2:\n        return n\n    return fib(n - 1) + fib(n - 2)\n\n\nfor n in [5, 10, 15]:\n    fib.calls = 0\n    value = fib(n)\n    print(f"fib({n}) = {value} in {fib.calls} calls")',
             out="fib(5) = 5 in 15 calls\nfib(10) = 55 in 177 calls\nfib(15) = 610 in 1973 calls", tests=[T("calls", "(setattr(fib, 'calls', 0), fib(3), fib.calls)[1:]", [2, 5], hidden=True)], hints=["The recursive calls go through the wrapper too.", "Set fib.calls = 0 before each run."]),
        task("advanced", "Compare two solutions", "Both functions find whether two numbers in a list add up to a target. Add step counters (count one step per comparison or lookup) and print the steps for a list of 100 numbers with no answer:\n\n```\npairs: (False, 4950)\nseen set: (False, 100)\n```",
             requirements=["Each function returns (answer, steps)."], constraints=MOD, starter="NUMS = list(range(0, 200, 2))\nTARGET = 1\n",
             solution='NUMS = list(range(0, 200, 2))\nTARGET = 1\n\n\ndef pairs(nums, target):\n    steps = 0\n    for i in range(len(nums)):\n        for j in range(i + 1, len(nums)):\n            steps += 1\n            if nums[i] + nums[j] == target:\n                return True, steps\n    return False, steps\n\n\ndef seen_set(nums, target):\n    steps = 0\n    seen = set()\n    for x in nums:\n        steps += 1\n        if target - x in seen:\n            return True, steps\n        seen.add(x)\n    return False, steps\n\n\nprint("pairs:", pairs(NUMS, TARGET))\nprint("seen set:", seen_set(NUMS, TARGET))',
             out="pairs: (False, 4950)\nseen set: (False, 100)", tests=[T("found", "[list(pairs([1, 2, 3], 5)), list(seen_set([1, 2, 3], 5))]", [[True, 3], [True, 3]], hidden=True)], hints=["The pairs version is O(n²); the set version is O(n).", "Set lookups are O(1) on average."]),
        task("advanced", "Growth report", "Write `report(func, sizes)` that calls `func(n)` (which returns a step count) for each size and prints `n: steps` with the ratio to the previous count to one place. Report a function whose steps are n·(number of times n can be halved):\n\n```\n8: 24\n16: 64 (x2.7)\n32: 160 (x2.5)\n64: 384 (x2.4)\n```",
             requirements=["halvings(n) counts how many times n can be halved before reaching 1."], constraints=MOD, starter="",
             solution='def halvings(n):\n    count = 0\n    while n > 1:\n        n //= 2\n        count += 1\n    return count\n\n\ndef n_log_n(n):\n    return n * halvings(n)\n\n\ndef report(func, sizes):\n    previous = None\n    for n in sizes:\n        steps = func(n)\n        if previous:\n            print(f"{n}: {steps} (x{steps / previous:.1f})")\n        else:\n            print(f"{n}: {steps}")\n        previous = steps\n\n\nreport(n_log_n, [8, 16, 32, 64])',
             out="8: 24\n16: 64 (x2.7)\n32: 160 (x2.5)\n64: 384 (x2.4)", tests=[T("halvings", "[halvings(1), halvings(2), halvings(1024)]", [0, 1, 10], hidden=True)], hints=["halvings(8) is 3: 8 → 4 → 2 → 1.", "O(n log n) grows a little faster than ×2 per doubling."]),
        task("debugging", "Fix: wrong count", "The step counter should count nested loop steps, but it's reset inside the outer loop. Fix it:\n\n```\n9\n```",
             requirements=["Keep the nested loops."], constraints=MOD, starter="def steps(n):\n    for i in range(n):\n        count = 0\n        for j in range(n):\n            count += 1\n    return count\n\n\nprint(steps(3))\n",
             solution="def steps(n):\n    count = 0\n    for i in range(n):\n        for j in range(n):\n            count += 1\n    return count\n\n\nprint(steps(3))", out="9", hints=["count is set back to 0 each time round the outer loop.", "Move count = 0 before the loops."]),
        task("debugging", "Fix: search doesn't stop", "The search should stop at the first match (the best case is 1 check), but it always checks everything. Fix it:\n\n```\n1\n4\n```",
             requirements=["Keep the counter."], constraints=MOD, starter="def checks(items, target):\n    count = 0\n    for x in items:\n        count += 1\n        if x == target:\n            found = True\n    return count\n\n\nprint(checks([5, 6, 7, 8], 5))\nprint(checks([5, 6, 7, 8], 9))\n",
             solution="def checks(items, target):\n    count = 0\n    for x in items:\n        count += 1\n        if x == target:\n            break\n    return count\n\n\nprint(checks([5, 6, 7, 8], 5))\nprint(checks([5, 6, 7, 8], 9))", out="1\n4", hints=["Nothing ends the loop when the target is found.", "Use break."]),
        task("real-world", "How long would it take?", "A computer does 1 000 000 steps per second. Read a size n (`done` to stop; anything that isn't a whole number prints `Please type a whole number`) and print how long O(n), O(n log n) and O(n²) algorithms would take, using `math.log2` and seconds to 3 places:\n\n```\nn: 1000\nO(n): 0.001 s\nO(n log n): 0.010 s\nO(n²): 1.000 s\nn: lots\nPlease type a whole number\nn: done\n```",
             requirements=["Keep the speed in a constant."], constraints=MOD + INP, stdin="1000\nlots\ndone\n", starter="import math\n\nSTEPS_PER_SECOND = 1_000_000\n",
             solution='import math\n\nSTEPS_PER_SECOND = 1_000_000\nwhile True:\n    text = input("n: ")\n    if text == "done":\n        break\n    if not text.isdigit():\n        print("Please type a whole number")\n        continue\n    n = int(text)\n    for name, steps in [("O(n)", n), ("O(n log n)", n * math.log2(n)), ("O(n²)", n * n)]:\n        print(f"{name}: {steps / STEPS_PER_SECOND:.3f} s")',
             out="n: 1000\nO(n): 0.001 s\nO(n log n): 0.010 s\nO(n²): 1.000 s\nn: lots\nPlease type a whole number\nn: done", sample_lines=2,
             tests=[T("bigger", "run_program('100000\\ndone\\n').split(chr(10))[1:4]", ["O(n): 0.100 s", "O(n log n): 1.661 s", "O(n²): 10000.000 s"], hidden=True)], hints=["math.log2(n) gives log n.", "Divide the steps by STEPS_PER_SECOND."]),
    ],
    challenge=challenge("Intermediate", "Triangle steps",
        "Write `triangle_steps(n)` for nested loops where the inner loop runs `i` times on the i-th pass (i from 1 to n). Print the steps and compare with n²/2:\n\n```\n10: 55 steps (n²/2 = 50)\n100: 5050 steps (n²/2 = 5000)\n```",
        requirements=["Still O(n²): about half of n²."], constraints=MOD, starter="",
        solution='def triangle_steps(n):\n    steps = 0\n    for i in range(1, n + 1):\n        for _ in range(i):\n            steps += 1\n    return steps\n\n\nfor n in [10, 100]:\n    print(f"{n}: {triangle_steps(n)} steps (n²/2 = {n * n // 2})")',
        out="10: 55 steps (n²/2 = 50)\n100: 5050 steps (n²/2 = 5000)", tests=[T("small", "[triangle_steps(1), triangle_steps(4)]", [1, 10], hidden=True)],
        hints=["The inner loop is range(i).", "1 + 2 + ... + n = n(n+1)/2."]),
)


L2 = lesson(
    title="Time complexity",
    minutes=45,
    objectives=[
        "Identify constant-time operations.",
        "Work out the time complexity of single loops.",
        "Work out the time complexity of nested loops.",
        "Recognise O(log n) algorithms that halve their work.",
        "Know the cost of common operations on lists, dicts and sets.",
    ],
    intro=P("""
        In the last lesson you learned the language of Big O. Now you'll use it: look at real code and say how its running time grows.

        The trick is to spot the patterns: a single loop, a loop inside a loop, a loop that halves, and the hidden loops inside built-in operations like `in` on a list or `list.insert(0, x)`.
    """),
    definition=P("""
        **Time complexity** is the Big O of how many steps an algorithm takes as its input grows. You find it by looking at the code's structure:

        ```
        x = items[0]              # O(1)
        for a in items: ...       # O(n)
        for a in items:
            for b in items: ...   # O(n²)
        while n > 1: n //= 2      # O(log n)
        ```
    """),
    why=P("""
        - **Fast programs**: avoid accidental O(n²) code on big data.
        - **Good choices**: pick the data structure whose operations are fast for your job.
        - **Confidence**: know a program will scale before users find out it doesn't.
    """),
    how=P("""
        1. Find the loops and what they loop over.
        2. A loop over n items is O(n); nested loops multiply.
        3. A loop that halves (or doubles) its range is O(log n).
        4. Remember hidden costs: `x in list`, `list.index`, slicing and `insert(0, x)` are O(n).
        5. Add the parts one after another, then keep the biggest.
    """),
    syntax=dict(
        code=D('''
            def contains_twice(items, target):
                count = 0
                for x in items:
                    if x == target:
                        count += 1
                return count >= 2

            names = {"Ana", "Bo"}
            print(contains_twice([1, 2, 1], 1), "Bo" in names)
        '''),
        notes=[
            "A function to analyse.",
            "O(1).",
            "Runs n times: O(n).",
            "O(1) each time.",
            "O(1) each time.",
            "O(1). Total: O(n).",
            "A set.",
            "True True: the in check on a set is O(1) on average.",
        ],
    ),
    explanation=[
        dict(heading="O(1) operations", body=P("""
            These take the same time however big the data is:

            - arithmetic and comparisons: `a + b`, `x < y`
            - indexing a list: `items[5]`, `items[-1]`
            - `len(items)`, `items.append(x)`, `items.pop()`
            - dictionary and set lookups: `d[key]`, `key in d`, `x in s` (on average)
        """)),
        dict(heading="O(n) loops", body=P("""
            A loop that visits each item once is O(n), as long as the body is O(1):

            ```
            best = items[0]
            for x in items:          # n times
                if x > best:         # O(1)
                    best = x
            ```

            So are many built-ins that look at every item: `sum`, `max`, `min`, `x in list`, `list.count`, `list.index`, `list(...)` and slicing.
        """)),
        dict(heading="Nested loops and O(n²)", body=P("""
            A loop over n inside a loop over n is O(n²):

            ```
            for a in items:
                for b in items:
                    if a + b == 10: ...
            ```

            Watch for **hidden** nesting: `if x in other_list:` inside a loop is a loop inside a loop. Two different sizes give O(n × m).
        """)),
        dict(heading="O(log n): halving", body=P("""
            If each step cuts the remaining work in half, the number of steps is the number of halvings:

            ```
            steps = 0
            while n > 1:
                n //= 2
                steps += 1
            ```

            For n = 1 000 000 that's only 20 steps. Binary search (lesson 5) works this way. Loops over n that halve inside give O(n log n), like good sorting.
        """)),
        dict(heading="Built-in operation costs", body=P("""
            | Operation | list | dict / set |
            |---|---|---|
            | `x in ...` | O(n) | O(1) |
            | add at the end / `d[k] = v` | O(1) | O(1) |
            | `insert(0, x)` / `pop(0)` | O(n) | — |
            | `items[i]` / `d[k]` | O(1) | O(1) |
            | `sorted(...)` | O(n log n) | O(n log n) |

            Choosing a set instead of a list for membership checks can turn O(n²) code into O(n).
        """)),
    ],
    examples=[
        example("Constant time", '''
            items = list(range(1000))
            prices = {"tea": 1.5, "cake": 2.75}
            print(items[500], len(items), items[-1])
            print(prices["cake"], "tea" in prices)
        ''', "500 1000 999\n2.75 True", [
            "A list of 1000 numbers.",
            "A dictionary.",
            "Indexing and len are O(1).",
            "Dictionary lookups are O(1) on average.",
        ]),
        example("A linear scan", '''
            def biggest(items):
                steps = 0
                best = items[0]
                for x in items:
                    steps += 1
                    if x > best:
                        best = x
                return best, steps

            print(biggest([3, 9, 2, 7]))
        ''', "(9, 4)", [
            "Find the biggest by hand.",
            "Count the loop.",
            "Start with the first item.",
            "One pass: O(n).",
            "Count a step.",
            "A bigger one?",
            "Remember it.",
            "Return both.",
            "4 items, 4 steps.",
        ]),
        example("Hidden nesting", '''
            def common_list(a, b):
                return [x for x in a if x in b]

            def common_set(a, b):
                b_set = set(b)
                return [x for x in a if x in b_set]

            a = [1, 2, 3, 4]
            b = [3, 4, 5]
            print(common_list(a, b), common_set(a, b))
        ''', "[3, 4] [3, 4]", [
            "x in b loops over b each time...",
            "...so this is O(n × m).",
            "The same idea with a set.",
            "O(m) to build the set.",
            "Each in is O(1): O(n + m) total.",
            "Some data.",
            "...",
            "Same answer, much faster for big lists.",
        ]),
        example("Halving", '''
            def halvings(n):
                steps = 0
                while n > 1:
                    n //= 2
                    steps += 1
                return steps

            for n in [8, 1000, 1_000_000]:
                print(n, halvings(n))
        ''', "8 3\n1000 9\n1000000 19", [
            "Count the halvings.",
            "Start at zero.",
            "Until only one is left...",
            "...cut it in half...",
            "...and count.",
            "O(log n) steps.",
            "Three very different sizes.",
            "A million needs under 20 steps.",
        ]),
        example("Costly list operations", '''
            def build_front(n):
                items = []
                moves = 0
                for i in range(n):
                    moves += len(items)
                    items.insert(0, i)
                return moves

            def build_back(n):
                items = []
                for i in range(n):
                    items.append(i)
                return 0

            print(build_front(100), build_back(100))
        ''', "4950 0", [
            "Insert each new item at the front.",
            "An empty list.",
            "Count how many items get shifted.",
            "n inserts...",
            "...each shifts every existing item: O(n).",
            "Insert at the front.",
            "O(n²) in total.",
            "Append each item at the end.",
            "An empty list.",
            "n appends...",
            "...each O(1): nothing moves.",
            "O(n) in total.",
            "4950 shifts versus none.",
        ]),
    ],
    applications=[
        dict(title="Membership checks", body="Use a set of seen IDs instead of a list in big loops."),
        dict(title="Queues", body="Use collections.deque instead of list.pop(0)."),
        dict(title="Search", body="Sort once, then binary search many times: O(log n) each."),
        dict(title="Reports", body="Group with a dictionary in one pass instead of nested loops."),
    ],
    comparison=dict(
        title="Patterns and their complexity",
        intro="Spot the pattern, name the cost.",
        columns=["Pattern", "Time complexity"],
        rows=[
            ["One step, an index, a dict lookup", "O(1)"],
            ["Halve the range each step", "O(log n)"],
            ["One loop over the items", "O(n)"],
            ["A loop that halves inside a loop", "O(n log n)"],
            ["A loop inside a loop", "O(n²)"],
            ["x in list inside a loop", "O(n²)"],
        ],
    ),
    mistakes=[
        mistake("Forgetting that in on a list is a loop", '''
            for x in big_list:
                if x in other_list:      # O(n²)
                    ...
        ''', '''
            other = set(other_list)
            for x in big_list:
                if x in other:           # O(n)
                    ...
        ''', "Turn the list into a set for fast lookups."),
        mistake("Using pop(0) for a queue", '''
            while queue:
                item = queue.pop(0)      # O(n) each time
        ''', '''
            from collections import deque
            queue = deque(queue)
            while queue:
                item = queue.popleft()   # O(1)
        ''', "deque removes from the front in O(1)."),
        mistake("Sorting inside a loop", '''
            for x in items:
                smallest = sorted(items)[0]   # O(n² log n)
        ''', '''
            smallest = min(items)
            for x in items:
                ...
        ''', "Do expensive work once, outside the loop."),
        mistake("Calling a halving loop O(n)", '''
            while n > 1: n //= 2       # "O(n)"
        ''', '''
            while n > 1: n //= 2       # O(log n)
        ''', "Halving takes log n steps, not n."),
    ],
    best=[
        "Use sets and dicts for membership and lookups.",
        "Move work that doesn't change out of loops.",
        "Append to the end of lists; use deque for queues.",
        "Sort once instead of searching many times.",
        "Look for hidden loops inside built-in operations.",
    ],
    summary=[
        "Indexing, len, append and dict/set lookups are O(1).",
        "One loop over the data is O(n).",
        "Nested loops multiply: O(n²).",
        "Halving the work each step is O(log n).",
        "x in list, insert(0, x) and slicing are O(n).",
    ],
    quiz=[
        output('''
            n = 64
            steps = 0
            while n > 1:
                n //= 2
                steps += 1
            print(steps)
        ''', ["6", "32", "64"], 0, "64 → 32 → 16 → 8 → 4 → 2 → 1 is six halvings.",
            whys={1: "It halves each time, not once.", 2: "It doesn't visit every number."}, topic="O(log n): halving"),
        output('''
            steps = 0
            for i in range(3):
                for j in range(5):
                    steps += 1
            print(steps)
        ''', ["15", "8", "9"], 0, "Nested loops of 3 and 5 give 3 × 5 steps: O(n × m).",
            whys={1: "Nested loops multiply.", 2: "The inner loop runs 5 times."}, topic="Nested loops and O(n²)"),
        output('''
            items = [4, 8, 15]
            seen = set(items)
            print(15 in items, 15 in seen)
        ''', ["True True", "True False", "False True"], 0, "Both find 15; the set check is O(1), the list check O(n).",
            whys={1: "15 is in the set too.", 2: "15 is in the list."}, topic="Built-in operation costs"),
        output('''
            def count_big(items):
                total = 0
                for x in items:
                    if x > 10:
                        total += 1
                return total
            print(count_big([5, 12, 30, 7]))
        ''', ["2", "4", "1"], 0, "One pass over the list: O(n). Two numbers are over 10.",
            whys={1: "Only 12 and 30 count.", 2: "30 counts too."}, topic="O(n) loops"),
        choice("Which operation is O(n) on a list?", ["x in items", "items[0]", "items.append(x)", "len(items)"], 0,
               "in has to look through the list.", whys={1: "Indexing is O(1).", 2: "Appending is O(1).", 3: "len is stored."}, topic="Built-in operation costs"),
        choice("Which of these is O(1)?", ["prices[\"tea\"] on a dictionary", "max(items)", "sorted(items)", "items.index(5)"], 0,
               "Dictionary lookups are O(1) on average.", whys={1: "max looks at every item.", 2: "Sorting is O(n log n).", 3: "index searches the list."}, topic="O(1) operations"),
        error('''
            items = [1, 2, 3]
            position = items.index(9)
            print(position)
        ''', 1, "index searches the whole list (O(n)) and raises ValueError when the item isn't there.", raises="ValueError", topic="Built-in operation costs"),
        blanks("Complete the comments with the complexity.", '''
            items = [5, 3, 8]
            print(max(items))           # ___
            print(items[1])             # ___
        ''', ["O(n)", "O(1)", "O(n²)", "O(log n)"], ["O(n)", "O(1)"], "max scans every item; indexing is direct.", expect="8\n3", topic="O(1) operations"),
        match([["for x in a: if x in b_list", "O(n × m)"], ["for x in a: if x in b_set", "O(n)"], ["while n > 1: n //= 2", "O(log n)"], ["sorted(items)", "O(n log n)"]],
              prompt="Match each piece of code to its time complexity.", topic="Nested loops and O(n²)"),
        arrange("Arrange the lines so the program counts the halvings of 16 and prints `4`.", ["n = 16", "steps = 0", "while n > 1:", "    n //= 2", "    steps += 1", "print(steps)"],
                "Set up, halve in a loop, print.", expect="4", topic="O(log n): halving"),
        write("Rewrite the check so it's O(1): print whether `\"kiwi\"` is in `FRUIT = [\"apple\", \"kiwi\", \"plum\"]` using a set: `True`.", "True", '''
            FRUIT = ["apple", "kiwi", "plum"]
            fruit_set = set(FRUIT)
            print("kiwi" in fruit_set)
        ''', "set(FRUIT) then use in.", topic="Built-in operation costs"),
    ],
    tasks=[
        task("easy", "Label each operation", "Fill in COST with the time complexity of each operation on a list of n items, then print them:\n\n```\nitems[0]: O(1)\nitems.append(x): O(1)\nx in items: O(n)\nsum(items): O(n)\nsorted(items): O(n log n)\n```",
             requirements=["Keep the order of OPS."], constraints=MOD, starter='OPS = ["items[0]", "items.append(x)", "x in items", "sum(items)", "sorted(items)"]\nCOST = {}\n',
             solution='OPS = ["items[0]", "items.append(x)", "x in items", "sum(items)", "sorted(items)"]\nCOST = {"items[0]": "O(1)", "items.append(x)": "O(1)", "x in items": "O(n)", "sum(items)": "O(n)", "sorted(items)": "O(n log n)"}\nfor op in OPS:\n    print(f"{op}: {COST[op]}")', out="items[0]: O(1)\nitems.append(x): O(1)\nx in items: O(n)\nsum(items): O(n)\nsorted(items): O(n log n)",
             tests=[T("answers", "[COST[o] for o in OPS]", ["O(1)", "O(1)", "O(n)", "O(n)", "O(n log n)"], hidden=True)], hints=["in and sum look at every item.", "Sorting is O(n log n)."]),
        task("easy", "Halvings", "Write `halvings(n)` that counts how many times n can be halved (with //) before it reaches 1. Print it for 2, 1024 and 1000000:\n\n```\n1\n10\n19\n```",
             requirements=["Use a while loop."], constraints=MOD, starter="",
             solution="def halvings(n):\n    steps = 0\n    while n > 1:\n        n //= 2\n        steps += 1\n    return steps\n\n\nfor n in [2, 1024, 1000000]:\n    print(halvings(n))", out="1\n10\n19",
             tests=[T("one", "[halvings(1), halvings(3)]", [0, 1], hidden=True)], hints=["while n > 1:", "n //= 2 and count."]),
        task("easy", "Use a set", "Make BANNED a set so each check is O(1), then print which usernames are banned:\n\n```\nzed: banned\nana: ok\ntroll99: banned\n```",
             requirements=["Turn the list into a set once."], constraints=MOD, starter='BANNED = ["zed", "troll99", "spam_bot"]\nUSERS = ["zed", "ana", "troll99"]\n',
             solution='BANNED = set(["zed", "troll99", "spam_bot"])\nUSERS = ["zed", "ana", "troll99"]\nfor user in USERS:\n    print(f"{user}: {\'banned\' if user in BANNED else \'ok\'}")', out="zed: banned\nana: ok\ntroll99: banned",
             tests=[T("set", "isinstance(BANNED, set)", True, hidden=True)], hints=["set([...]) or {...}", "in on a set is O(1)."]),
        task("easy", "One pass for both", "Find the smallest and largest numbers with a single loop (no min or max) and count the loop steps:\n\n```\nSmallest 2, largest 41 in 6 steps\n```",
             requirements=["One loop only."], constraints=MOD, starter="NUMS = [17, 2, 41, 8, 23, 5]\n",
             solution='NUMS = [17, 2, 41, 8, 23, 5]\nsmallest = largest = NUMS[0]\nsteps = 0\nfor x in NUMS:\n    steps += 1\n    if x < smallest:\n        smallest = x\n    if x > largest:\n        largest = x\nprint(f"Smallest {smallest}, largest {largest} in {steps} steps")', out="Smallest 2, largest 41 in 6 steps",
             tests=[T("no min/max", "_calls('min') == 0 and _calls('max') == 0", True, hidden=True)], hints=["Start both at NUMS[0].", "Update them in the same loop."]),
        task("easy", "Count the inner steps", "Write `steps(n, m)` that counts the steps of a loop over n containing a loop over m. Print a few results:\n\n```\n3 x 4 = 12\n10 x 2 = 20\n```",
             requirements=["Use nested loops."], constraints=MOD, starter="",
             solution='def steps(n, m):\n    count = 0\n    for _ in range(n):\n        for _ in range(m):\n            count += 1\n    return count\n\n\nfor n, m in [(3, 4), (10, 2)]:\n    print(f"{n} x {m} = {steps(n, m)}")', out="3 x 4 = 12\n10 x 2 = 20",
             tests=[T("steps", "steps(0, 5)", 0, hidden=True)], hints=["The outer loop is range(n), the inner range(m).", "O(n × m)."]),
        task("intermediate", "Remove duplicates fast", "Write `unique(items)` that keeps the first copy of each item in order, using a set of seen items so it's O(n). Print the result:\n\n```\n[3, 1, 4, 5, 9, 2, 6]\n```",
             requirements=["Don't use x in result (a list)."], constraints=MOD, starter="NUMS = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]\n",
             solution="NUMS = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]\n\n\ndef unique(items):\n    seen = set()\n    result = []\n    for x in items:\n        if x not in seen:\n            seen.add(x)\n            result.append(x)\n    return result\n\n\nprint(unique(NUMS))", out="[3, 1, 4, 5, 9, 2, 6]",
             tests=[T("strings", "unique(list('banana'))", ["b", "a", "n"], hidden=True)], hints=["seen = set()", "Check seen, not result."]),
        task("intermediate", "Count with a dictionary", "Count how often each word appears in one pass with a dictionary (O(n)), then print them in alphabetical order:\n\n```\nbig: 2\ncat: 3\nthe: 1\n```",
             requirements=["Don't call count() inside the loop (that would be O(n²))."], constraints=MOD, starter='WORDS = ["cat", "big", "cat", "the", "big", "cat"]\n',
             solution='WORDS = ["cat", "big", "cat", "the", "big", "cat"]\ncounts = {}\nfor w in WORDS:\n    counts[w] = counts.get(w, 0) + 1\nfor w in sorted(counts):\n    print(f"{w}: {counts[w]}")', out="big: 2\ncat: 3\nthe: 1",
             tests=[T("no count", "'.count(' not in _SOURCE", True, hidden=True)], hints=["counts.get(w, 0) + 1", "sorted(counts) gives the keys in order."]),
        task("intermediate", "Front or back", "Write `front_shifts(n)` that counts how many items move when you insert n items one at a time at the front of a list (each insert moves every existing item), and `back_shifts(n)` for appending (no moves). Print both for 10 and 1000:\n\n```\n10: front 45, back 0\n1000: front 499500, back 0\n```",
             requirements=["Really build the lists."], constraints=MOD, starter="",
             solution='def front_shifts(n):\n    items = []\n    moves = 0\n    for i in range(n):\n        moves += len(items)\n        items.insert(0, i)\n    return moves\n\n\ndef back_shifts(n):\n    items = []\n    for i in range(n):\n        items.append(i)\n    return 0\n\n\nfor n in [10, 1000]:\n    print(f"{n}: front {front_shifts(n)}, back {back_shifts(n)}")', out="10: front 45, back 0\n1000: front 499500, back 0",
             tests=[T("small", "[front_shifts(1), front_shifts(3)]", [0, 3], hidden=True)], hints=["Before each insert(0, x), len(items) items move.", "That totals n(n-1)/2: O(n²)."]),
        task("intermediate", "Pairs to a target", "Write `pair_count(nums, target)` that counts the pairs (i < j) adding up to target in O(n), using a dictionary of how many times each number has been seen so far:\n\n```\n3\n6\n```",
             requirements=["One loop."], constraints=MOD, starter="",
             solution="def pair_count(nums, target):\n    seen = {}\n    pairs = 0\n    for x in nums:\n        pairs += seen.get(target - x, 0)\n        seen[x] = seen.get(x, 0) + 1\n    return pairs\n\n\nprint(pair_count([1, 5, 3, 3, 4, 2], 6))\nprint(pair_count([2, 2, 2, 2], 4))", out="3\n6",
             tests=[T("none", "pair_count([1, 2], 10)", 0, hidden=True), T("one loop", "_has('For') and _SOURCE.count('for ') == 1", True, hidden=True)], hints=["For each x, the partners are the earlier numbers equal to target - x.", "Update seen after counting."]),
        task("intermediate", "Analyse the functions", "Fill in ANSWERS with the time complexity of each function in FUNCS, then print them:\n\n```\nfirst: O(1)\ntotal: O(n)\nall_pairs: O(n²)\ndigits: O(log n)\n```",
             requirements=["Read each function's loops."], constraints=MOD, starter='def first(items):\n    return items[0]\n\n\ndef total(items):\n    return sum(items)\n\n\ndef all_pairs(items):\n    return [(a, b) for a in items for b in items]\n\n\ndef digits(n):\n    count = 1\n    while n >= 10:\n        n //= 10\n        count += 1\n    return count\n\n\nFUNCS = [first, total, all_pairs, digits]\nANSWERS = {}\n',
             solution='def first(items):\n    return items[0]\n\n\ndef total(items):\n    return sum(items)\n\n\ndef all_pairs(items):\n    return [(a, b) for a in items for b in items]\n\n\ndef digits(n):\n    count = 1\n    while n >= 10:\n        n //= 10\n        count += 1\n    return count\n\n\nFUNCS = [first, total, all_pairs, digits]\nANSWERS = {"first": "O(1)", "total": "O(n)", "all_pairs": "O(n²)", "digits": "O(log n)"}\nfor f in FUNCS:\n    print(f"{f.__name__}: {ANSWERS[f.__name__]}")',
             out="first: O(1)\ntotal: O(n)\nall_pairs: O(n²)\ndigits: O(log n)", tests=[T("answers", "[ANSWERS[f.__name__] for f in FUNCS]", ["O(1)", "O(n)", "O(n²)", "O(log n)"], hidden=True)], hints=["digits divides by 10 each step.", "Two for clauses in one comprehension are nested."]),
        task("advanced", "Faster common items", "Both functions return the numbers in A that are also in B. Add a step counter to each (one step per comparison or lookup) and print the results and steps:\n\n```\nlist version: 100 found, 50000 steps\nset version: 100 found, 300 steps\n```",
             requirements=["Count a list scan as one step per item looked at."], constraints=MOD, starter="A = list(range(0, 600, 2))\nB = list(range(0, 600, 3))\n",
             solution='A = list(range(0, 600, 2))\nB = list(range(0, 600, 3))\n\n\ndef common_list(a, b):\n    steps = 0\n    found = []\n    for x in a:\n        for y in b:\n            steps += 1\n            if x == y:\n                found.append(x)\n                break\n    return found, steps\n\n\ndef common_set(a, b):\n    steps = 0\n    b_set = set(b)\n    found = []\n    for x in a:\n        steps += 1\n        if x in b_set:\n            found.append(x)\n    return found, steps\n\n\nfor name, func in [("list", common_list), ("set", common_set)]:\n    found, steps = func(A, B)\n    print(f"{name} version: {len(found)} found, {steps} steps")',
             out="list version: 100 found, 50000 steps\nset version: 100 found, 300 steps", tests=[T("same", "common_list([1, 2, 3], [3, 1])[0] == common_set([1, 2, 3], [3, 1])[0] == [1, 3]", True, hidden=True)], hints=["The list version scans B for every x, stopping when found.", "The set version does one lookup per x."]),
        task("advanced", "Index once", "STUDENTS is a list of (id, name) pairs and LOOKUPS a list of ids. Write `find_names(students, lookups)` that builds a dictionary once and then answers each lookup in O(1) (`?` for unknown ids), so the whole thing is O(n + m):\n\n```\n['Bo', 'Ana', '?', 'Dee']\n```",
             requirements=["Build the dictionary with one loop or a comprehension."], constraints=MOD, starter='STUDENTS = [(101, "Ana"), (102, "Bo"), (103, "Cy"), (104, "Dee")]\nLOOKUPS = [102, 101, 999, 104]\n',
             solution='STUDENTS = [(101, "Ana"), (102, "Bo"), (103, "Cy"), (104, "Dee")]\nLOOKUPS = [102, 101, 999, 104]\n\n\ndef find_names(students, lookups):\n    by_id = {sid: name for sid, name in students}\n    return [by_id.get(sid, "?") for sid in lookups]\n\n\nprint(find_names(STUDENTS, LOOKUPS))', out="['Bo', 'Ana', '?', 'Dee']",
             tests=[T("empty", "find_names([], [1])", ["?"], hidden=True)], hints=["by_id = {sid: name for sid, name in students}", "dict.get(key, \"?\")"]),
        task("advanced", "Sliding window", "Find the largest sum of any 3 numbers in a row. The simple way adds each window again (O(n × k)); write `best_window(nums, k)` in O(n) by keeping a running sum (add the new number, take away the one that left):\n\n```\n24\n15\n```",
             requirements=["Don't call sum inside the loop."], constraints=MOD, starter="",
             solution="def best_window(nums, k):\n    window = sum(nums[:k])\n    best = window\n    for i in range(k, len(nums)):\n        window += nums[i] - nums[i - k]\n        best = max(best, window)\n    return best\n\n\nprint(best_window([2, 9, 4, 11, 1, 3, 8, 7], 3))\nprint(best_window([5, 5, 5, 5], 3))", out="24\n15",
             tests=[T("window", "[best_window([1, 2, 3], 1), best_window([1, -2, 3, 4], 2)]", [3, 7], hidden=True), T("no sum in loop", "_SOURCE.count('sum(') == 1", True, hidden=True)], hints=["Start with the sum of the first k numbers.", "Each step: add nums[i], subtract nums[i - k]."]),
        task("debugging", "Fix: O(n²) duplicates", "This duplicate check uses a list, so `x in seen` makes it O(n²). Change seen to a set (and use add):\n\n```\nTrue\nFalse\n```",
             requirements=["Keep the loop."], constraints=MOD, starter="def has_duplicate(items):\n    seen = []\n    for x in items:\n        if x in seen:\n            return True\n        seen.append(x)\n    return False\n\n\nprint(has_duplicate([4, 1, 4]))\nprint(has_duplicate([1, 2, 3]))\n",
             solution="def has_duplicate(items):\n    seen = set()\n    for x in items:\n        if x in seen:\n            return True\n        seen.add(x)\n    return False\n\n\nprint(has_duplicate([4, 1, 4]))\nprint(has_duplicate([1, 2, 3]))", out="True\nFalse",
             tests=[T("set", "'set()' in _SOURCE", True, hidden=True)], hints=["seen = set()", "Sets use add, not append."]),
        task("debugging", "Fix: work inside the loop", "`max(SCORES)` is worked out again for every student, making the code O(n²). Move it out of the loop:\n\n```\nAna: 72%\nBo: 100%\nCy: 56%\n```",
             requirements=["Call max once."], constraints=MOD, starter='SCORES = {"Ana": 36, "Bo": 50, "Cy": 28}\nfor name, score in SCORES.items():\n    print(f"{name}: {round(score / max(SCORES.values()) * 100)}%")\n',
             solution='SCORES = {"Ana": 36, "Bo": 50, "Cy": 28}\nbest = max(SCORES.values())\nfor name, score in SCORES.items():\n    print(f"{name}: {round(score / best * 100)}%")', out="Ana: 72%\nBo: 100%\nCy: 56%",
             tests=[T("once", "_calls('max') == 1 and not any(isinstance(n, __import__('ast').Call) and getattr(n.func, 'id', '') == 'max' for f in _tree().body if isinstance(f, __import__('ast').For) for n in __import__('ast').walk(f))", True, hidden=True)], hints=["The best score doesn't change.", "best = max(...) before the loop."]),
        task("real-world", "Fast stock lookup", "Build a dictionary from STOCK once, then answer product lookups until `done`: print `NAME: N in stock`, `NAME: out of stock` for 0, or `No product called NAME`. Count the lookups and print how many found a product:\n\n```\nProduct: pen\npen: 40 in stock\nProduct: glue\nglue: out of stock\nProduct: ruler\nNo product called ruler\nProduct: done\n2 of 3 lookups found a product\n```",
             requirements=["Each lookup must be O(1)."], constraints=MOD + INP, stdin="pen\nglue\nruler\ndone\n", starter='STOCK = [("pen", 40), ("pad", 12), ("glue", 0), ("ink", 5)]\n',
             solution='STOCK = [("pen", 40), ("pad", 12), ("glue", 0), ("ink", 5)]\nby_name = dict(STOCK)\nlookups = found = 0\nwhile True:\n    name = input("Product: ").strip().lower()\n    if name == "done":\n        break\n    lookups += 1\n    if name not in by_name:\n        print(f"No product called {name}")\n        continue\n    found += 1\n    qty = by_name[name]\n    print(f"{name}: {qty} in stock" if qty else f"{name}: out of stock")\nprint(f"{found} of {lookups} lookups found a product")',
             out="Product: pen\npen: 40 in stock\nProduct: glue\nglue: out of stock\nProduct: ruler\nNo product called ruler\nProduct: done\n2 of 3 lookups found a product", sample_lines=2,
             tests=[T("other", "run_program('INK\\ndone\\n').split(chr(10))[1:]", ["ink: 5 in stock", "Product: done", "1 of 1 lookups found a product"], hidden=True)], hints=["dict(STOCK) turns the pairs into a dictionary.", "Lower-case the name before looking it up."]),
    ],
    challenge=challenge("Intermediate", "Digits counter",
        "Write `digit_steps(n)` that counts how many times you can divide n by 10 (with //) before it is under 10, and print the result for numbers of different sizes. The steps grow with the number of digits: O(log n):\n\n```\n7: 0\n45: 1\n9999: 3\n1000000: 6\n```",
        requirements=["Use a while loop."], constraints=MOD, starter="",
        solution='def digit_steps(n):\n    steps = 0\n    while n >= 10:\n        n //= 10\n        steps += 1\n    return steps\n\n\nfor n in [7, 45, 9999, 1000000]:\n    print(f"{n}: {digit_steps(n)}")',
        out="7: 0\n45: 1\n9999: 3\n1000000: 6", tests=[T("ten", "[digit_steps(10), digit_steps(99)]", [1, 1], hidden=True)],
        hints=["while n >= 10:", "n //= 10"]),
)

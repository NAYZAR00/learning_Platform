"""Module 14, lesson 9: Functional programming."""
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD

L9 = lesson(
    title="Functional programming",
    minutes=45,
    objectives=[
        "Write pure functions and explain why they are easy to test.",
        "Write small anonymous functions with `lambda`.",
        "Transform and select data with `map` and `filter`.",
        "Combine a list into one value with `functools.reduce`.",
        "Write and use functions that take other functions as arguments.",
    ],
    intro=P("""
        So far you've mostly told Python *how* to do things step by step: make an empty list, loop, check, append. **Functional programming** is a style where you describe *what* you want by combining small functions: "the prices, with VAT added, that are under £10".

        Python isn't a purely functional language, but it borrows the best ideas: pure functions, `lambda`, `map`, `filter`, `reduce` and passing functions around. You've already met some of them in `sorted(key=...)`, generators and decorators.
    """),
    definition=P("""
        **Functional programming** builds programs from functions that take inputs and return outputs without changing anything else, and treats functions as values that can be passed around:

        ```
        prices = [4.0, 12.5, 8.0]
        with_vat = list(map(lambda p: round(p * 1.2, 2), prices))
        cheap = list(filter(lambda p: p < 10, with_vat))
        print(cheap)     # [4.8, 9.6]
        ```
    """),
    why=P("""
        - **Predictable**: a pure function always gives the same answer for the same input.
        - **Easy to test**: no hidden state to set up.
        - **Short and clear**: data pipelines read as a series of steps.
    """),
    how=P("""
        1. Write functions that return a result instead of changing outside variables.
        2. Use `lambda args: expression` for small one-off functions.
        3. `map(func, items)` applies func to each item; `filter(func, items)` keeps items where func is true.
        4. `functools.reduce(func, items, start)` combines items into one value.
        5. Pass functions as arguments (`key=`, callbacks) to make code reusable.
    """),
    syntax=dict(
        code=D('''
            from functools import reduce

            numbers = [1, 2, 3, 4, 5, 6]
            evens = filter(lambda n: n % 2 == 0, numbers)
            squares = map(lambda n: n * n, evens)
            total = reduce(lambda a, b: a + b, squares, 0)
            print(total)
        '''),
        notes=[
            "reduce lives in functools.",
            "Some data.",
            "Keep the even numbers.",
            "Square each one.",
            "Add them all up, starting from 0.",
            "4 + 16 + 36 = 56",
        ],
    ),
    explanation=[
        dict(heading="Pure functions", body=P("""
            A **pure function**:

            - returns a value that depends only on its arguments, and
            - changes nothing outside itself (no printing, no changing globals or arguments).

            ```
            def add_vat(price):            # pure
                return round(price * 1.2, 2)

            total = 0
            def add_to_total(price):       # not pure: changes a global
                global total
                total += price
            ```

            Programs still need printing and files; keep those at the edges and the calculations pure.
        """)),
        dict(heading="lambda", body=P("""
            `lambda` makes a small function without a name. It holds **one expression**, which is returned:

            ```
            double = lambda n: n * 2           # same as def double(n): return n * 2
            sorted(words, key=lambda w: len(w))
            ```

            Use lambdas for short functions passed to other functions. Use `def` for anything with a name or more than one line.
        """)),
        dict(heading="map and filter", body=P("""
            ```
            list(map(str.upper, ["a", "b"]))             # ['A', 'B']
            list(map(lambda x, y: x * y, [1, 2], [3, 4]))  # [3, 8]
            list(filter(str.isdigit, ["1", "a", "22"]))  # ['1', '22']
            ```

            Both return lazy iterators (like generators), so wrap them in `list()` to see the results. A list comprehension does the same job, often more readably: `[x * 2 for x in xs if x > 0]`.
        """)),
        dict(heading="functools.reduce", body=P("""
            `reduce` combines the items two at a time:

            ```
            from functools import reduce
            reduce(lambda a, b: a * b, [1, 2, 3, 4])     # ((1*2)*3)*4 = 24
            reduce(lambda acc, w: acc + len(w), ["hi", "you"], 0)   # 5
            ```

            The third argument is the starting value, which is also the answer for an empty list. For common cases prefer `sum`, `max`, `min`, `any` and `all`.
        """)),
        dict(heading="Functions that take functions", body=P("""
            A **higher-order function** takes a function as an argument or returns one:

            ```
            def apply_twice(func, value):
                return func(func(value))

            apply_twice(lambda x: x + 3, 1)        # 7
            ```

            `sorted`, `max(key=...)`, `map`, `filter` and decorators are all higher-order functions. They let one function do many jobs.
        """)),
    ],
    examples=[
        example("Pure versus impure", '''
            def add_vat(price):
                return round(price * 1.2, 2)

            basket = [10.0, 2.5]

            def add_vat_in_place(prices):
                for i in range(len(prices)):
                    prices[i] = round(prices[i] * 1.2, 2)

            new = [add_vat(p) for p in basket]
            print(basket, new)
            add_vat_in_place(basket)
            print(basket)
        ''', "[10.0, 2.5] [12.0, 3.0]\n[12.0, 3.0]", [
            "A pure function...",
            "...only returns a value.",
            "Some data.",
            "An impure function...",
            "...that changes its argument...",
            "...in place.",
            "Use the pure one.",
            "basket is untouched.",
            "Use the impure one.",
            "basket itself has changed.",
        ]),
        example("lambda", '''
            square = lambda n: n * n
            words = ["kiwi", "fig", "banana"]
            print(square(7))
            print(sorted(words, key=lambda w: len(w)))
            print(max(words, key=lambda w: w[-1]))
        ''', "49\n['fig', 'kiwi', 'banana']\nkiwi", [
            "A lambda stored in a name.",
            "Some words.",
            "Call it like any function.",
            "Sort by length.",
            "The word whose last letter is biggest.",
        ]),
        example("map and filter", '''
            prices = [4.0, 12.5, 8.0, 15.0]
            with_vat = list(map(lambda p: round(p * 1.2, 2), prices))
            cheap = list(filter(lambda p: p < 10, with_vat))
            print(with_vat)
            print(cheap)
            print(list(map(str.upper, ["tea", "jam"])))
        ''', "[4.8, 15.0, 9.6, 18.0]\n[4.8, 9.6]\n['TEA', 'JAM']", [
            "Some prices.",
            "Add VAT to each.",
            "Keep the cheap ones.",
            "All prices with VAT.",
            "Only those under £10.",
            "Any function works, including methods.",
        ]),
        example("reduce", '''
            from functools import reduce

            numbers = [3, 5, 2]
            print(reduce(lambda a, b: a * b, numbers))
            print(reduce(lambda a, b: a if a > b else b, numbers))
            words = ["to", "be", "or"]
            print(reduce(lambda acc, w: acc + w.upper(), words, ""))
            print(reduce(lambda a, b: a + b, [], 0))
        ''', "30\n5\nTOBEOR\n0", [
            "Import it.",
            "Some numbers.",
            "Multiply them all: 3 * 5 * 2.",
            "Keep the bigger each time: the maximum.",
            "Some words.",
            "Build a string, starting from \"\".",
            "An empty list gives the start value.",
        ]),
        example("Passing functions around", '''
            def apply_all(funcs, value):
                return [f(value) for f in funcs]

            def compose(f, g):
                return lambda x: f(g(x))

            print(apply_all([abs, str, lambda n: n * 10], -4))
            shout = compose(lambda s: s + "!", str.upper)
            print(shout("hello"))
        ''', "[4, '-4', -40]\nHELLO!", [
            "Takes a list of functions...",
            "...and calls each one.",
            "Takes two functions...",
            "...and returns a new one: f after g.",
            "Three different functions on one value.",
            "Upper-case first, then add !.",
            "Use the new function.",
        ]),
    ],
    applications=[
        dict(title="Data pipelines", body="Clean, transform and filter records step by step."),
        dict(title="Sorting and ranking", body="key=lambda ... to sort by any rule."),
        dict(title="Event handlers", body="Pass a function to run when a button is clicked."),
        dict(title="Testing", body="Pure functions are the easiest code to test."),
    ],
    comparison=dict(
        title="Loops, comprehensions and map/filter",
        intro="Three ways to get the squares of the even numbers.",
        columns=["Style", "Code"],
        rows=[
            ["Loop", "out = []; for n in nums: if n % 2 == 0: out.append(n * n)"],
            ["Comprehension", "[n * n for n in nums if n % 2 == 0]"],
            ["map and filter", "list(map(lambda n: n * n, filter(lambda n: n % 2 == 0, nums)))"],
        ],
    ),
    mistakes=[
        mistake("Forgetting that map returns an iterator", '''
            print(map(str.upper, ["a"]))     # <map object at 0x...>
        ''', '''
            print(list(map(str.upper, ["a"])))
        ''', "Wrap map and filter in list() to see the values."),
        mistake("Calling the function instead of passing it", '''
            list(map(str.upper(), words))    # TypeError
        ''', '''
            list(map(str.upper, words))
        ''', "Pass the function itself, without brackets."),
        mistake("A lambda with statements", '''
            f = lambda x: print(x); return x   # SyntaxError
        ''', '''
            def f(x):
                print(x)
                return x
        ''', "A lambda holds one expression; use def for more."),
        mistake("reduce on an empty list with no start", '''
            reduce(lambda a, b: a + b, [])     # TypeError
        ''', '''
            reduce(lambda a, b: a + b, [], 0)
        ''', "Give a start value so empty lists work."),
    ],
    best=[
        "Keep calculations in pure functions; do input and output separately.",
        "Use lambda only for short, simple functions.",
        "Prefer comprehensions when they read more clearly than map and filter.",
        "Use sum, max, min, any and all before reaching for reduce.",
        "Pass functions as arguments to avoid copying similar code.",
    ],
    summary=[
        "Pure functions return results and change nothing else.",
        "lambda makes a small one-expression function.",
        "map transforms each item; filter keeps the matching ones.",
        "reduce combines items into one value.",
        "Higher-order functions take or return functions.",
    ],
    quiz=[
        output('''
            nums = [1, 2, 3, 4]
            print(list(map(lambda n: n * 10, nums)))
        ''', ["[10, 20, 30, 40]", "[1, 2, 3, 4]", "<map object>"], 0, "map applies the lambda to each item; list() collects them.",
            whys={1: "Each item is multiplied.", 2: "list() turns it into a list."}, topic="map and filter"),
        output('''
            words = ["apple", "fig", "kiwi", "plum"]
            print(list(filter(lambda w: len(w) == 4, words)))
        ''', ["['kiwi', 'plum']", "['apple']", "[False, False, True, True]"], 0, "filter keeps the items where the function returns True.",
            whys={1: "apple has 5 letters.", 2: "filter keeps items, not True/False values."}, topic="map and filter"),
        output('''
            from functools import reduce
            print(reduce(lambda a, b: a * 10 + b, [1, 2, 3]))
        ''', ["123", "6", "60"], 0, "(1 * 10 + 2) * 10 + 3 = 123.",
            whys={1: "It doesn't simply add.", 2: "Work it through two at a time."}, topic="functools.reduce"),
        output('''
            def twice(f, x):
                return f(f(x))
            print(twice(lambda s: s + "!", "hi"))
        ''', ["hi!!", "hi!", "hihi"], 0, "The lambda runs twice.",
            whys={1: "f is applied two times.", 2: "It adds !, it doesn't repeat."}, topic="Functions that take functions"),
        choice("Which function is pure?", ["def area(w, h): return w * h", "def log(x): print(x)", "def add(item): items.append(item)", "def roll(): return random.randint(1, 6)"], 0,
               "It only uses its arguments and changes nothing.", whys={1: "Printing is a side effect.", 2: "It changes an outside list.", 3: "Different results for the same input."}, topic="Pure functions"),
        choice("What can a lambda contain?", ["One expression, which is returned", "Several statements", "A return statement", "A loop with a body"], 0,
               "Use def for anything bigger.", whys={1: "Only one expression.", 2: "The value is returned automatically.", 3: "Loops are statements."}, topic="lambda"),
        error('''
            from functools import reduce
            values = []
            print(reduce(lambda a, b: a + b, values))
        ''', 2, "reduce of an empty list needs a start value.", raises="TypeError", topic="functools.reduce"),
        blanks("Complete the code so it prints `[4, 16]`.", '''
            nums = [1, 2, 3, 4]
            evens = ___(lambda n: n % 2 == 0, nums)
            print(list(___(lambda n: n * n, evens)))
        ''', ["filter", "map", "reduce", "sorted"], ["filter", "map"], "Keep the evens, then square them.", expect="[4, 16]", topic="map and filter"),
        match([["map", "Applies a function to every item"], ["filter", "Keeps items where a function is true"], ["reduce", "Combines items into one value"], ["lambda", "Makes a small unnamed function"]],
              prompt="Match each tool to what it does.", topic="lambda"),
        arrange("Arrange the lines so the program prints `24`.", ["from functools import reduce", "def multiply(a, b):", "    return a * b", "print(reduce(multiply, [1, 2, 3, 4]))"],
                "Import, define the function, then pass it to reduce.", expect="24", topic="functools.reduce"),
        write("Use `sorted` with a lambda key to print the words sorted by their last letter: `['banana', 'kiwi', 'plum']` from `[\"plum\", \"kiwi\", \"banana\"]`.", "['banana', 'kiwi', 'plum']", '''
            words = ["plum", "kiwi", "banana"]
            print(sorted(words, key=lambda w: w[-1]))
        ''', "key=lambda w: w[-1]", topic="lambda"),
    ],
    tasks=[
        task("easy", "Make it pure", "`add_bonus` changes the global list. Rewrite it as a pure function `with_bonus(scores, bonus)` that returns a new list:\n\n```\n[5, 8, 3] [7, 10, 5]\n```",
             requirements=["Don't change the original list."], constraints=MOD, starter='SCORES = [5, 8, 3]\n\n\ndef add_bonus(bonus):\n    for i in range(len(SCORES)):\n        SCORES[i] += bonus\n',
             solution='SCORES = [5, 8, 3]\n\n\ndef with_bonus(scores, bonus):\n    return [s + bonus for s in scores]\n\n\nprint(SCORES, with_bonus(SCORES, 2))', out="[5, 8, 3] [7, 10, 5]",
             tests=[T("pure", "(lambda xs: (with_bonus(xs, 1), xs))([1, 2])", [[2, 3], [1, 2]], hidden=True)], hints=["Return a new list.", "[s + bonus for s in scores]"]),
        task("easy", "Lambda basics", "Store lambdas in `square` and `is_even`, then use them:\n\n```\n49\nTrue False\n```",
             requirements=["Use lambda."], constraints=MOD, starter="",
             solution="square = lambda n: n * n\nis_even = lambda n: n % 2 == 0\nprint(square(7))\nprint(is_even(4), is_even(7))", out="49\nTrue False",
             tests=[T("lambdas", "[square(3), is_even(10), square.__name__]", [9, True, "<lambda>"], hidden=True)], hints=["lambda n: n * n", "lambda n: n % 2 == 0"]),
        task("easy", "Map the prices", "Use `map` with a lambda to add 20% VAT to each price, rounded to 2 places:\n\n```\n[1.8, 3.3, 12.0]\n```",
             requirements=["Use map and list()."], constraints=MOD, starter="PRICES = [1.5, 2.75, 10.0]\n",
             solution="PRICES = [1.5, 2.75, 10.0]\nprint(list(map(lambda p: round(p * 1.2, 2), PRICES)))", out="[1.8, 3.3, 12.0]",
             tests=[T("map", "_calls('map') >= 1", True, hidden=True)], hints=["map(lambda p: ..., PRICES)", "Wrap it in list()."]),
        task("easy", "Filter the words", "Use `filter` to keep the words that start with a capital letter:\n\n```\n['Ana', 'Leeds', 'Monday']\n```",
             requirements=["Use filter."], constraints=MOD, starter='WORDS = ["Ana", "went", "to", "Leeds", "on", "Monday"]\n',
             solution='WORDS = ["Ana", "went", "to", "Leeds", "on", "Monday"]\nprint(list(filter(lambda w: w[0].isupper(), WORDS)))', out="['Ana', 'Leeds', 'Monday']",
             tests=[T("filter", "_calls('filter') >= 1", True, hidden=True)], hints=["lambda w: w[0].isupper()", "list(filter(...))"]),
        task("easy", "Sort with a key", "Sort the players by score, highest first, using `sorted` with a lambda key:\n\n```\nBo 92\nAna 81\nCy 77\n```",
             requirements=["Use key=lambda."], constraints=MOD, starter='PLAYERS = [("Ana", 81), ("Bo", 92), ("Cy", 77)]\n',
             solution='PLAYERS = [("Ana", 81), ("Bo", 92), ("Cy", 77)]\nfor name, score in sorted(PLAYERS, key=lambda p: p[1], reverse=True):\n    print(name, score)', out="Bo 92\nAna 81\nCy 77",
             tests=[T("lambda", "'lambda' in _SOURCE", True, hidden=True)], hints=["key=lambda p: p[1]", "reverse=True for highest first."]),
        task("intermediate", "Reduce to a product", "Use `functools.reduce` to multiply all the numbers, and to find the longest word (keeping the first on ties):\n\n```\n120\nbanana\n```",
             requirements=["Two reduce calls."], constraints=MOD, starter='from functools import reduce\n\nNUMBERS = [1, 2, 3, 4, 5]\nWORDS = ["kiwi", "banana", "cherry", "fig"]\n',
             solution='from functools import reduce\n\nNUMBERS = [1, 2, 3, 4, 5]\nWORDS = ["kiwi", "banana", "cherry", "fig"]\nprint(reduce(lambda a, b: a * b, NUMBERS))\nprint(reduce(lambda a, b: b if len(b) > len(a) else a, WORDS))', out="120\nbanana",
             tests=[T("reduce", "_calls('reduce') >= 2", True, hidden=True)], hints=["lambda a, b: a * b", "Keep a unless b is strictly longer."]),
        task("intermediate", "Pipeline", "Use filter, map and sum to find the total of the squares of the odd numbers:\n\n```\nOdd numbers: [1, 3, 5, 7]\nSquares: [1, 9, 25, 49]\nTotal: 84\n```",
             requirements=["Use filter and map."], constraints=MOD, starter="NUMBERS = [1, 2, 3, 4, 5, 6, 7]\n",
             solution='NUMBERS = [1, 2, 3, 4, 5, 6, 7]\nodds = list(filter(lambda n: n % 2 == 1, NUMBERS))\nsquares = list(map(lambda n: n * n, odds))\nprint("Odd numbers:", odds)\nprint("Squares:", squares)\nprint("Total:", sum(squares))', out="Odd numbers: [1, 3, 5, 7]\nSquares: [1, 9, 25, 49]\nTotal: 84",
             tests=[T("tools", "_calls('filter') >= 1 and _calls('map') >= 1", True, hidden=True)], hints=["Filter first, then map.", "sum() adds the squares."]),
        task("intermediate", "Map two lists", "Use `map` with two lists to work out each line's cost (price × quantity), then the total:\n\n```\n[3.0, 2.75, 6.4]\nTotal: 12.15\n```",
             requirements=["One map call with two iterables."], constraints=MOD, starter="PRICES = [1.5, 2.75, 3.2]\nQTYS = [2, 1, 2]\n",
             solution='PRICES = [1.5, 2.75, 3.2]\nQTYS = [2, 1, 2]\ncosts = list(map(lambda p, q: round(p * q, 2), PRICES, QTYS))\nprint(costs)\nprint("Total:", round(sum(costs), 2))', out="[3.0, 2.75, 6.4]\nTotal: 12.15",
             tests=[T("map", "_calls('map') == 1", True, hidden=True)], hints=["map(lambda p, q: ..., PRICES, QTYS)", "Round the total too."]),
        task("intermediate", "Apply a rule", "Write `apply_to_all(func, items)` that returns a new list with func applied to each item (use a comprehension, not map). Use it three ways:\n\n```\n['ANA', 'BO']\n[3, 2]\n['Ana!', 'Bo!']\n```",
             requirements=["Pass str.upper, len and a lambda."], constraints=MOD, starter='NAMES = ["Ana", "Bo"]\n',
             solution='NAMES = ["Ana", "Bo"]\n\n\ndef apply_to_all(func, items):\n    return [func(x) for x in items]\n\n\nprint(apply_to_all(str.upper, NAMES))\nprint(apply_to_all(len, NAMES))\nprint(apply_to_all(lambda n: n + "!", NAMES))', out="['ANA', 'BO']\n[3, 2]\n['Ana!', 'Bo!']",
             tests=[T("apply", "apply_to_all(abs, [-2, 3])", [2, 3], hidden=True), T("no map", "_calls('map') == 0", True, hidden=True)], hints=["[func(x) for x in items]", "Pass functions without brackets."]),
        task("intermediate", "Compose", "Write `compose(*funcs)` that returns a function applying the functions from right to left. Build `clean` from strip, lower and a lambda that replaces spaces with `-`:\n\n```\nhello-world\nmy-first-post\n```",
             requirements=["Use reduce or a loop inside compose."], constraints=MOD, starter="",
             solution='from functools import reduce\n\n\ndef compose(*funcs):\n    return lambda x: reduce(lambda acc, f: f(acc), reversed(funcs), x)\n\n\nclean = compose(lambda s: s.replace(" ", "-"), str.lower, str.strip)\nprint(clean("  Hello World "))\nprint(clean("My First Post"))', out="hello-world\nmy-first-post",
             tests=[T("order", "compose(lambda x: x + 1, lambda x: x * 2)(5)", 11, hidden=True), T("none", "compose()(7)", 7, hidden=True)], hints=["The last function is applied first.", "reduce over reversed(funcs), starting from x."]),
        task("advanced", "Group by", "Write `group_by(key_func, items)` returning a dictionary from each key to the list of items with that key. Group words by first letter and numbers by odd/even:\n\n```\n{'a': ['apple', 'avocado'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}\n{'odd': [1, 3, 5], 'even': [2, 4]}\n```",
             requirements=["key_func is any function."], constraints=MOD, starter='FRUIT = ["apple", "banana", "avocado", "cherry", "blueberry"]\n',
             solution='FRUIT = ["apple", "banana", "avocado", "cherry", "blueberry"]\n\n\ndef group_by(key_func, items):\n    groups = {}\n    for item in items:\n        groups.setdefault(key_func(item), []).append(item)\n    return groups\n\n\nprint(group_by(lambda w: w[0], FRUIT))\nprint(group_by(lambda n: "even" if n % 2 == 0 else "odd", [1, 2, 3, 4, 5]))',
             out="{'a': ['apple', 'avocado'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}\n{'odd': [1, 3, 5], 'even': [2, 4]}", tests=[T("len", "sorted(group_by(len, ['a', 'bb', 'c']).items())", [[1, ["a", "c"]], [2, ["bb"]]], hidden=True)], hints=["groups.setdefault(key, []).append(item)", "Call key_func on each item."]),
        task("advanced", "Data pipeline", "Each sale is `(item, price, qty)`. Using only pure functions with map, filter and reduce, find the total revenue of sales worth at least £5, and the names of those items in alphabetical order:\n\n```\nBig sales: ['cake', 'soup']\nRevenue: £20.60\n```",
             requirements=["Write a pure function line_total(sale)."], constraints=MOD, starter='from functools import reduce\n\nSALES = [("tea", 1.5, 2), ("cake", 2.75, 4), ("jam", 2.25, 1), ("soup", 3.2, 3)]\n',
             solution='from functools import reduce\n\nSALES = [("tea", 1.5, 2), ("cake", 2.75, 4), ("jam", 2.25, 1), ("soup", 3.2, 3)]\n\n\ndef line_total(sale):\n    _, price, qty = sale\n    return price * qty\n\n\nbig = list(filter(lambda s: line_total(s) >= 5, SALES))\nnames = sorted(map(lambda s: s[0], big))\nrevenue = reduce(lambda acc, s: acc + line_total(s), big, 0)\nprint("Big sales:", names)\nprint(f"Revenue: £{revenue:.2f}")',
             out="Big sales: ['cake', 'soup']\nRevenue: £20.60", tests=[T("line_total", "line_total(('x', 2.5, 4))", 10.0, hidden=True), T("tools", "_calls('reduce') >= 1 and _calls('filter') >= 1", True, hidden=True)], hints=["filter with line_total(s) >= 5.", "reduce with a start of 0."]),
        task("advanced", "Rule engine", "A discount rule is a pair `(test, change)` of functions. Write `apply_rules(price, rules)` that applies the change of every rule whose test passes, in order, and returns the price rounded to 2 places:\n\n```\n40.0 -> 32.0\n8.0 -> 8.0\n120.0 -> 86.0\n```",
             requirements=["Rules are lambdas stored in a list."], constraints=MOD, starter='PRICES = [40.0, 8.0, 120.0]\nRULES = [\n    (lambda p: p >= 20, lambda p: p * 0.8),\n    (lambda p: p >= 50, lambda p: p - 10),\n]\n',
             solution='PRICES = [40.0, 8.0, 120.0]\nRULES = [\n    (lambda p: p >= 20, lambda p: p * 0.8),\n    (lambda p: p >= 50, lambda p: p - 10),\n]\n\n\ndef apply_rules(price, rules):\n    for test, change in rules:\n        if test(price):\n            price = change(price)\n    return round(price, 2)\n\n\nfor p in PRICES:\n    print(p, "->", apply_rules(p, RULES))',
             out="40.0 -> 32.0\n8.0 -> 8.0\n120.0 -> 86.0", tests=[T("rules", "apply_rules(10, [(lambda p: True, lambda p: p + 1), (lambda p: p > 10, lambda p: p * 2)])", 22, hidden=True)], hints=["Loop over the (test, change) pairs.", "Each change uses the price after the earlier ones."]),
        task("debugging", "Fix: map object", "The program prints a map object instead of the names, and calls `str.title()` instead of passing it. Fix both:\n\n```\n['Ana', 'Bo', 'Cy']\n```",
             requirements=["Keep map."], constraints=MOD, starter='NAMES = ["ana", "bo", "cy"]\nprint(map(str.title(), NAMES))\n',
             solution='NAMES = ["ana", "bo", "cy"]\nprint(list(map(str.title, NAMES)))', out="['Ana', 'Bo', 'Cy']", hints=["Pass str.title without brackets.", "Wrap map in list()."]),
        task("debugging", "Fix: empty reduce", "`reduce` crashes when a basket is empty. Give it a start value:\n\n```\n7.45\n0\n```",
             requirements=["Keep reduce."], constraints=MOD, starter='from functools import reduce\n\n\ndef total(prices):\n    return reduce(lambda a, b: a + b, prices)\n\n\nprint(round(total([1.5, 2.75, 3.2]), 2))\nprint(total([]))\n',
             solution='from functools import reduce\n\n\ndef total(prices):\n    return reduce(lambda a, b: a + b, prices, 0)\n\n\nprint(round(total([1.5, 2.75, 3.2]), 2))\nprint(total([]))', out="7.45\n0", hints=["reduce of an empty list needs a third argument.", "Start from 0."]),
        task("real-world", "Grade filter", "Read `name score` lines until `done` (bad lines print `Skipped: LINE`). Then, using map, filter and sorted with lambdas, print the students who passed (score ≥ 50) from highest to lowest, and the class average to 1 place:\n\n```\nStudent: Ana 72\nStudent: Bo 45\nStudent: Cy x\nSkipped: Cy x\nStudent: Dee 88\nStudent: done\nPassed: Dee 88, Ana 72\nAverage: 68.3\n```",
             requirements=["Use filter and sorted with lambda keys."], constraints=MOD + INP, stdin="Ana 72\nBo 45\nCy x\nDee 88\ndone\n", starter="",
             solution='students = []\nwhile True:\n    line = input("Student: ").strip()\n    if line == "done":\n        break\n    parts = line.split()\n    if len(parts) != 2 or not parts[1].isdigit():\n        print("Skipped:", line)\n        continue\n    students.append((parts[0], int(parts[1])))\npassed = sorted(filter(lambda s: s[1] >= 50, students), key=lambda s: s[1], reverse=True)\nprint("Passed:", ", ".join(map(lambda s: f"{s[0]} {s[1]}", passed)))\nprint("Average:", round(sum(map(lambda s: s[1], students)) / len(students), 1))',
             out="Student: Ana 72\nStudent: Bo 45\nStudent: Cy x\nSkipped: Cy x\nStudent: Dee 88\nStudent: done\nPassed: Dee 88, Ana 72\nAverage: 68.3", sample_lines=2,
             tests=[T("other", "run_program('A 50\\nB 49\\ndone\\n').split(chr(10))[-2:]", ["Passed: A 50", "Average: 49.5"], hidden=True), T("tools", "_calls('filter') >= 1 and 'lambda' in _SOURCE", True, hidden=True)], hints=["Store (name, score) pairs.", "filter, then sorted with key=lambda s: s[1]."]),
    ],
    challenge=challenge("Intermediate", "Word stats",
        "Using map, filter and reduce, find the number of words longer than 3 letters and the total number of letters in them:\n\n```\nLong words: 5\nLetters: 23\n```",
        requirements=["Use filter, map and reduce."], constraints=MOD, starter='from functools import reduce\n\nTEXT = "the quick brown fox jumps over the lazy dog"\n',
        solution='from functools import reduce\n\nTEXT = "the quick brown fox jumps over the lazy dog"\nlong_words = list(filter(lambda w: len(w) > 3, TEXT.split()))\nletters = reduce(lambda a, b: a + b, map(len, long_words), 0)\nprint("Long words:", len(long_words))\nprint("Letters:", letters)',
        out="Long words: 5\nLetters: 23", tests=[T("tools", "_calls('reduce') >= 1 and _calls('filter') >= 1 and _calls('map') >= 1", True, hidden=True)],
        hints=["filter on len(w) > 3.", "reduce over map(len, long_words)."]),
)

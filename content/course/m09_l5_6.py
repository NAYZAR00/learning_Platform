"""Module 09, lessons 5-6: Return values and Default parameters."""
from lib import *
from m09_l1_2 import FN, INP, defines

NO_PRINT_IN = "not any(type(f).__name__ == 'FunctionDef' and f.name == '{0}' and any(type(c).__name__ == 'Call' and getattr(c.func, 'id', '') == 'print' for c in __import__('ast').walk(f)) for f in __import__('ast').walk(_tree()))"


def no_print_in(name):
    """Hidden test: the function doesn't print (it returns)."""
    return NO_PRINT_IN.format(name)


L5 = lesson(
    title="Return values",
    minutes=45,
    objectives=[
        "Send a value back from a function with `return`.",
        "Use a returned value in variables, expressions and other calls.",
        "Explain the difference between printing and returning.",
        "Return early from inside an `if` or a loop.",
        "Return several values as a tuple.",
    ],
    intro=P("""
        `len("hello")` doesn't print 5: it **gives back** 5, so you can store it, add to it or compare it. So far your functions could only print.

        `return` lets your functions produce answers, which makes them far more useful: a function that returns can be used anywhere a value can.
    """),
    definition=P("""
        A **return value** is the result a function sends back to the caller. The `return` statement ends the function and hands over the value:

        ```
        def square(n):
            return n * n

        result = square(4)     # 16
        print(square(3) + 1)   # 10
        ```

        A function without `return`, or with a bare `return`, gives back `None`.
    """),
    why=P("""
        - **Reusable results**: the caller decides whether to print, store or calculate with them.
        - **Composable**: `area(width(a), height(b))`; results feed straight into other calls.
        - **Testable**: you can check `square(4) == 16` without reading printed text.
    """),
    how=P("""
        When Python reaches `return expression`:

        1. it evaluates the expression;
        2. it **immediately leaves** the function, skipping any lines after it;
        3. the call is replaced by that value.

        You can have several `return` statements, for example one in each branch of an `if`. Only the first one reached runs.

        `return a, b` returns a **tuple**, which the caller can unpack: `low, high = bounds(nums)`.
    """),
    syntax=dict(
        code=D('''
            def average(numbers):
                if not numbers:
                    return 0
                return sum(numbers) / len(numbers)

            avg = average([4, 8, 6])
            print(f"Average: {avg:.1f}")
        '''),
        notes=[
            "The function works out a value.",
            "An early return for empty lists.",
            "The normal result.",
            "The caller decides how to show it.",
        ],
    ),
    explanation=[
        dict(heading="The return statement", body=P("""
            ```
            def add(a, b):
                return a + b

            total = add(2, 3)    # 5
            ```

            `return` is followed by any expression. The function stops there.
        """)),
        dict(heading="Printing versus returning", body=P("""
            | | `print(x)` | `return x` |
            |---|---|---|
            | Shows on screen | yes | no |
            | Caller gets the value | no (gets None) | yes |
            | Function keeps going | yes | no, it ends |

            Rule of thumb: functions that **work something out** should return; let the main program print.
        """)),
        dict(heading="Using returned values", body=P("""
            ```
            n = square(5)                 # store it
            print(square(2) + square(3))  # calculate with it
            if is_even(n):                # test it
                ...
            biggest = max(square(2), 7)   # pass it on
            ```
        """)),
        dict(heading="Early returns", body=P("""
            ```
            def find_index(items, target):
                for i, item in enumerate(items):
                    if item == target:
                        return i       # stop as soon as it's found
                return -1              # only reached if not found
            ```

            Code after a `return` in the same block never runs.
        """)),
        dict(heading="Returning several values", body=P("""
            ```
            def min_max(nums):
                return min(nums), max(nums)

            low, high = min_max([4, 9, 1])   # 1, 9
            ```

            The comma makes a tuple; unpacking gives each part a name.
        """)),
    ],
    examples=[
        example("Returning a value", '''
            def square(n):
                return n * n

            x = square(6)
            print(x)
            print(square(2) + square(3))
        ''', "36\n13", [
            "One parameter.",
            "Send back the result.",
            "Store it.",
            "Print it.",
            "Use results in a sum.",
        ]),
        example("Print or return?", '''
            def shows(n):
                print(n * 2)

            def gives(n):
                return n * 2

            a = shows(5)
            b = gives(5)
            print(a, b)
        ''', "10\nNone 10", [
            "This one prints.",
            "Shown on screen.",
            "This one returns.",
            "Handed back.",
            "Prints 10, a is None.",
            "b is 10; nothing printed.",
            "Compare.",
        ]),
        example("Returning booleans", '''
            def is_even(n):
                return n % 2 == 0

            for n in [3, 8]:
                if is_even(n):
                    print(n, "is even")
                else:
                    print(n, "is odd")
        ''', "3 is odd\n8 is even", [
            "A yes/no question.",
            "The comparison is True or False.",
            "Two numbers.",
            "Use the result in an if.",
            "",
            "",
            "",
        ]),
        example("Early return", '''
            def first_negative(nums):
                for n in nums:
                    if n < 0:
                        return n
                return None

            print(first_negative([4, -2, -7]))
            print(first_negative([1, 2]))
        ''', "-2\nNone", [
            "Search a list.",
            "Each number.",
            "Found one?",
            "Stop here and give it back.",
            "Only if none was found.",
            "The first negative.",
            "No negatives.",
        ]),
        example("Several values", '''
            def stats(nums):
                return min(nums), max(nums), sum(nums) / len(nums)

            low, high, avg = stats([4, 10, 7])
            print(low, high, avg)
        ''', "4 10 7.0", [
            "Three results...",
            "...returned as a tuple.",
            "Unpacked into three names.",
            "Use them.",
        ]),
    ],
    applications=[
        dict(title="Calculations", body="`vat(price)`, `bmi(weight, height)`."),
        dict(title="Checks", body="`is_valid_email(text)` returning True or False."),
        dict(title="Searches", body="`find_student(name)` returning the record or None."),
        dict(title="Conversions", body="`to_celsius(f)` used in tables, charts and tests."),
    ],
    comparison=dict(
        title="Printing versus returning",
        intro="Two versions of doubling.",
        columns=["", "`def d(n): print(n * 2)`", "`def d(n): return n * 2`"],
        rows=[
            ["`d(4)`", "shows 8", "shows nothing (unless in a shell)"],
            ["`x = d(4)`", "shows 8, x is None", "x is 8"],
            ["`d(4) + 1`", "TypeError (None + 1)", "9"],
            ["Easy to test", "no", "yes"],
        ],
    ),
    mistakes=[
        mistake("Printing instead of returning", '''
            def area(w, h):
                print(w * h)
            total = area(2, 3) + 1     # TypeError
        ''', '''
            def area(w, h):
                return w * h
            total = area(2, 3) + 1
        ''', "A printing function returns None."),
        mistake("Code after return", '''
            def greet(name):
                return "Hi " + name
                print("done")      # never runs
        ''', '''
            def greet(name):
                print("done")
                return "Hi " + name
        ''', "return ends the function."),
        mistake("Returning too early in a loop", '''
            def has_even(nums):
                for n in nums:
                    if n % 2 == 0:
                        return True
                    else:
                        return False    # stops after the first number
        ''', '''
            def has_even(nums):
                for n in nums:
                    if n % 2 == 0:
                        return True
                return False
        ''', "Only return False after checking everything."),
        mistake("Ignoring the returned value", '''
            name = "ana"
            name.upper()       # result thrown away
        ''', '''
            name = "ana"
            name = name.upper()
        ''', "Store or use the value a function returns."),
    ],
    best=[
        "Return results; print them in the main program.",
        "Return the same kind of value from every branch.",
        "Use early returns to keep code flat.",
        "Return a tuple for a few related results.",
        "Name functions after what they return: `average`, `is_valid`.",
    ],
    summary=[
        "`return value` ends the function and gives back the value.",
        "Without return, a function gives back None.",
        "Returned values can be stored, combined, tested and passed on.",
        "The first return reached wins; code after it doesn't run.",
        "`return a, b` returns a tuple.",
    ],
    quiz=[
        output('''
            def triple(n):
                return n * 3

            print(triple(2) + triple(1))
        ''', ["9", "6 3", "None"], 0, "6 + 3.",
            whys={1: "The results are added.", 2: "triple returns a value."}, topic="Using returned values"),
        output('''
            def f():
                return 1
                return 2

            print(f())
        ''', ["1", "2", "1\n2"], 0, "The first return ends the function.",
            whys={1: "return 2 is never reached.", 2: "A function returns once."}, topic="Early returns"),
        output('''
            def show(n):
                print(n)

            x = show(4)
            print(x)
        ''', ["4\nNone", "4\n4", "None"], 0, "show prints and returns None.",
            whys={1: "There's no return, so x is None.", 2: "show still prints 4."}, topic="Printing versus returning"),
        output('''
            def ends(word):
                return word[0], word[-1]

            a, b = ends("python")
            print(b + a)
        ''', ["np", "pn", "('p', 'n')"], 0, "a is p, b is n.",
            whys={1: "b comes first in b + a.", 2: "The tuple was unpacked."}, topic="Returning several values"),
        choice("What does a function return if it has no return statement?", ["None", "0", "An empty string", "An error"], 0,
               "Every function returns something; by default None.",
               whys={1: "None, not 0.", 2: "None, not \"\".", 3: "It's not an error."}, topic="The return statement"),
        error('''
            def area(w, h):
                print(w * h)

            total = area(2, 3) + 1
        ''', 3, "area returns None, and None + 1 is a TypeError.", raises="TypeError", topic="Printing versus returning"),
        blanks("Complete the function so it prints `25`.", '''
            def square(n):
                ___ n * n

            print(___(5))
        ''', ["return", "square", "print", "n"], ["return", "square"], "Return the value, then print the call.", expect="25", topic="The return statement"),
        match([["return x", "Ends the function, gives back x"], ["return", "Ends the function, gives back None"], ["return a, b", "Gives back a tuple"], ["print(x)", "Shows x, gives back nothing"]],
              prompt="Match each statement to its effect.", topic="Returning several values"),
        arrange("Arrange the lines so the program prints `8`.", ["def add(a, b):", "    return a + b", "total = add(3, 5)", "print(total)"],
                "Define, call and store, then print.", expect="8", topic="Using returned values"),
        write("Define `half(n)` that returns n / 2, then print `half(9)`.", "4.5", '''
            def half(n):
                return n / 2

            print(half(9))
        ''', "def half(n):\n    return n / 2\n\nprint(half(9))", topic="The return statement"),
    ],
    tasks=[
        task("easy", "Return a square", "Define `square(n)` that **returns** n * n. Print `square(7)`:\n\n```\n49\n```",
             requirements=["Return, don't print, inside the function."], constraints=FN, starter="",
             solution="def square(n):\n    return n * n\n\nprint(square(7))", out="49",
             tests=[T("value", "square(12)", 144, hidden=True), T("returns", no_print_in("square"), True, hidden=True)], hints=["return n * n", "print(square(7))"]),
        task("easy", "Add two numbers", "Define `add(a, b)` that returns the sum. Print `add(3, 4) * 2`:\n\n```\n14\n```",
             requirements=["Use the returned value in an expression."], constraints=FN, starter="",
             solution="def add(a, b):\n    return a + b\n\nprint(add(3, 4) * 2)", out="14",
             tests=[T("value", "add(-1, 1)", 0, hidden=True), T("returns", no_print_in("add"), True, hidden=True)], hints=["return a + b", "add(3, 4) * 2"]),
        task("easy", "Is it even?", "Define `is_even(n)` that returns True or False. Print the result for 10 and 7:\n\n```\nTrue\nFalse\n```",
             requirements=["Return a boolean."], constraints=FN, starter="",
             solution="def is_even(n):\n    return n % 2 == 0\n\nprint(is_even(10))\nprint(is_even(7))", out="True\nFalse",
             tests=[T("zero", "is_even(0)", True, hidden=True), T("negative", "is_even(-3)", False, hidden=True)], hints=["n % 2 == 0 is already True or False.", "return it."]),
        task("easy", "Full name", "Define `full_name(first, last)` that returns `First Last` with capitals. Print it for `\"ada\", \"lovelace\"`:\n\n```\nAda Lovelace\n```",
             requirements=["Return a string."], constraints=FN, starter="",
             solution='def full_name(first, last):\n    return first.title() + " " + last.title()\n\nprint(full_name("ada", "lovelace"))', out="Ada Lovelace",
             tests=[T("value", "full_name('GRACE', 'hopper')", "Grace Hopper", hidden=True)], hints=[".title()", "Join with a space."]),
        task("easy", "Store the result", "Call `vat(price)` and store the result, then print `Price with VAT: £X` (2 decimals):\n\n```\nPrice with VAT: £30.00\n```",
             requirements=["Store the returned value in a variable."], constraints=FN, starter="def vat(price):\n    return price * 1.2\n",
             solution='def vat(price):\n    return price * 1.2\n\ntotal = vat(25)\nprint(f"Price with VAT: £{total:.2f}")', out="Price with VAT: £30.00", hints=["total = vat(25)", ":.2f"]),
        task("intermediate", "Average", "Define `average(nums)` that returns the mean, or 0 for an empty list. Read numbers and print the average (1 decimal):\n\n```\nNumbers: 4 9 5\nAverage: 6.0\n```",
             requirements=["Early return for an empty list."], constraints=FN + INP, starter="", stdin="4 9 5\n",
             solution='def average(nums):\n    if not nums:\n        return 0\n    return sum(nums) / len(nums)\n\nnums = [int(p) for p in input("Numbers: ").split()]\nprint(f"Average: {average(nums):.1f}")', out="Numbers: 4 9 5\nAverage: 6.0",
             tests=[T("empty", "average([])", 0, hidden=True), T("value", "average([1, 2])", 1.5, hidden=True)], hints=["if not nums: return 0", "sum / len"]),
        task("intermediate", "Grade letter", "Define `grade(mark)` that returns `A` (70+), `B` (60+), `C` (50+) or `F`. Print the grade for each mark:\n\n```\n82 A\n65 B\n50 C\n12 F\n```",
             requirements=["A return in each branch."], constraints=FN, starter="MARKS = [82, 65, 50, 12]\n",
             solution='MARKS = [82, 65, 50, 12]\n\ndef grade(mark):\n    if mark >= 70:\n        return "A"\n    if mark >= 60:\n        return "B"\n    if mark >= 50:\n        return "C"\n    return "F"\n\nfor m in MARKS:\n    print(m, grade(m))', out="82 A\n65 B\n50 C\n12 F",
             tests=[T("boundaries", "[grade(70), grade(69), grade(60), grade(49)]", ["A", "B", "B", "F"], hidden=True), T("returns", no_print_in("grade"), True, hidden=True)], hints=["Return as soon as a band matches.", "The last line returns \"F\"."]),
        task("intermediate", "Find the position", "Define `find(items, target)` that returns the index of target or -1, using a loop and an early return (no `.index()`):\n\n```\n2\n-1\n```",
             requirements=["No .index()."], constraints=FN, starter='COLOURS = ["red", "blue", "green"]\n',
             solution='COLOURS = ["red", "blue", "green"]\n\ndef find(items, target):\n    for i, item in enumerate(items):\n        if item == target:\n            return i\n    return -1\n\nprint(find(COLOURS, "green"))\nprint(find(COLOURS, "pink"))', out="2\n-1",
             tests=[T("first", "find(['a', 'b', 'a'], 'a')", 0, hidden=True), T("empty", "find([], 'x')", -1, hidden=True), T("no index", "_calls('index')", 0, hidden=True)], hints=["return i when found.", "return -1 after the loop."]),
        task("intermediate", "Min and max", "Define `bounds(nums)` that returns the smallest and largest as a tuple. Unpack and print them:\n\n```\nLowest: 2\nHighest: 9\n```",
             requirements=["Return two values."], constraints=FN, starter="NUMS = [5, 2, 9, 4]\n",
             solution='NUMS = [5, 2, 9, 4]\n\ndef bounds(nums):\n    return min(nums), max(nums)\n\nlow, high = bounds(NUMS)\nprint("Lowest:", low)\nprint("Highest:", high)', out="Lowest: 2\nHighest: 9",
             tests=[T("value", "bounds([7])", (7, 7), hidden=True)], hints=["return min(nums), max(nums)", "low, high = bounds(NUMS)"]),
        task("intermediate", "Chained calls", "Define `c_to_f(c)` and `f_to_c(f)` (both returning floats). Print `f_to_c(c_to_f(25))` and `c_to_f(100)`:\n\n```\n25.0\n212.0\n```",
             requirements=["Pass one call's result into the other."], constraints=FN, starter="",
             solution="def c_to_f(c):\n    return c * 9 / 5 + 32\n\ndef f_to_c(f):\n    return (f - 32) * 5 / 9\n\nprint(f_to_c(c_to_f(25)))\nprint(c_to_f(100))", out="25.0\n212.0",
             tests=[T("freezing", "c_to_f(0)", 32.0, hidden=True), T("back", "f_to_c(212)", 100.0, hidden=True)], hints=["F = C * 9 / 5 + 32", "C = (F - 32) * 5 / 9"]),
        task("advanced", "Is it prime?", "Define `is_prime(n)` that returns True if n is prime (n below 2 is not). Print the primes up to 30 on one line:\n\n```\n2 3 5 7 11 13 17 19 23 29\n```",
             requirements=["Return early when a divisor is found."], constraints=FN, starter="",
             solution='def is_prime(n):\n    if n < 2:\n        return False\n    for d in range(2, int(n ** 0.5) + 1):\n        if n % d == 0:\n            return False\n    return True\n\nprint(" ".join([str(n) for n in range(31) if is_prime(n)]))', out="2 3 5 7 11 13 17 19 23 29",
             tests=[T("small", "[is_prime(0), is_prime(1), is_prime(2), is_prime(9)]", [False, False, True, False], hidden=True), T("big", "is_prime(97)", True, hidden=True)], hints=["return False on the first divisor.", "Checking up to the square root is enough."]),
        task("advanced", "Word stats", "Define `word_stats(text)` that returns three values: the number of words, the longest word and the average word length. Read a sentence and print them:\n\n```\nSentence: the quick brown fox\nWords: 4\nLongest: quick\nAverage length: 4.0\n```",
             requirements=["One function returning a tuple."], constraints=FN + INP, starter="", stdin="the quick brown fox\n",
             solution='def word_stats(text):\n    words = text.split()\n    longest = words[0]\n    for w in words:\n        if len(w) > len(longest):\n            longest = w\n    avg = sum([len(w) for w in words]) / len(words)\n    return len(words), longest, avg\n\ncount, longest, avg = word_stats(input("Sentence: "))\nprint("Words:", count)\nprint("Longest:", longest)\nprint(f"Average length: {avg:.1f}")',
             out="Sentence: the quick brown fox\nWords: 4\nLongest: quick\nAverage length: 4.0",
             tests=[T("value", "word_stats('a bb ccc')", (3, "ccc", 2.0), hidden=True)], hints=["Return count, longest, average.", "Unpack into three names."]),
        task("advanced", "Validate a password", "Define `check_password(pw)` that returns a message: `Too short` (under 8), `Needs a digit`, `Needs a capital`, or `Strong` — checked in that order. Read passwords until `done` and print each result:\n\n```\nPassword: abc\nToo short\nPassword: abcdefgh\nNeeds a digit\nPassword: abcdefg1\nNeeds a capital\nPassword: Abcdefg1\nStrong\nPassword: done\n```",
             requirements=["The function returns; the loop prints."], constraints=FN + INP, starter="", stdin="abc\nabcdefgh\nabcdefg1\nAbcdefg1\ndone\n",
             solution='def check_password(pw):\n    if len(pw) < 8:\n        return "Too short"\n    if not any([ch.isdigit() for ch in pw]):\n        return "Needs a digit"\n    if not any([ch.isupper() for ch in pw]):\n        return "Needs a capital"\n    return "Strong"\n\nwhile True:\n    pw = input("Password: ")\n    if pw == "done":\n        break\n    print(check_password(pw))',
             out="Password: abc\nToo short\nPassword: abcdefgh\nNeeds a digit\nPassword: abcdefg1\nNeeds a capital\nPassword: Abcdefg1\nStrong\nPassword: done", sample_lines=2,
             tests=[T("values", "[check_password('A1'), check_password('ABCDEFGH1')]", ["Too short", "Strong"], hidden=True), T("returns", no_print_in("check_password"), True, hidden=True)], hints=["any([...]) is True if one item is True.", "Return at the first failed rule."]),
        task("debugging", "Fix: printing, not returning", "This raises a TypeError. Make `double` return its result:\n\n```\n11\n```",
             requirements=["Keep the final print."], constraints=FN, starter="def double(n):\n    print(n * 2)\n\nprint(double(5) + 1)\n",
             solution="def double(n):\n    return n * 2\n\nprint(double(5) + 1)", out="11", tests=[T("value", "double(4)", 8, hidden=True)], hints=["A printing function returns None.", "return n * 2"]),
        task("debugging", "Fix: returns too soon", "`has_negative([3, -1])` should be True but is False. Fix it:\n\n```\nTrue\nFalse\n```",
             requirements=["Keep the loop."], constraints=FN, starter="def has_negative(nums):\n    for n in nums:\n        if n < 0:\n            return True\n        else:\n            return False\n\nprint(has_negative([3, -1]))\nprint(has_negative([1, 2]))\n",
             solution="def has_negative(nums):\n    for n in nums:\n        if n < 0:\n            return True\n    return False\n\nprint(has_negative([3, -1]))\nprint(has_negative([1, 2]))", out="True\nFalse",
             tests=[T("empty", "has_negative([])", False, hidden=True), T("last", "has_negative([1, 2, -3])", True, hidden=True)], hints=["The else returns after one number.", "return False after the loop."]),
        task("real-world", "Shipping calculator", "Define `shipping(weight)` returning the cost: £3.50 up to 1 kg, £5.00 up to 5 kg, else £5.00 plus £1.20 per kg over 5. Define `order_total(subtotal, weight)` returning subtotal plus shipping, with free shipping when the subtotal is £50 or more. Read both values and print:\n\n```\nSubtotal: 42.50\nWeight: 6.5\nShipping: £6.80\nTotal: £49.30\n```",
             requirements=["Two returning functions; order_total calls shipping."], constraints=FN + INP, starter="", stdin="42.50\n6.5\n",
             solution='def shipping(weight):\n    if weight <= 1:\n        return 3.50\n    if weight <= 5:\n        return 5.00\n    return 5.00 + (weight - 5) * 1.20\n\ndef order_total(subtotal, weight):\n    if subtotal >= 50:\n        return subtotal\n    return subtotal + shipping(weight)\n\nsubtotal = float(input("Subtotal: "))\nweight = float(input("Weight: "))\ntotal = order_total(subtotal, weight)\nprint(f"Shipping: £{total - subtotal:.2f}")\nprint(f"Total: £{total:.2f}")',
             out="Subtotal: 42.50\nWeight: 6.5\nShipping: £6.80\nTotal: £49.30", sample_lines=2,
             tests=[T("bands", "[shipping(0.5), shipping(1), shipping(5)]", [3.5, 3.5, 5.0], hidden=True), T("free", "order_total(50, 10)", 50, hidden=True), T("not free", "order_total(10, 2)", 15.0, hidden=True)], hints=["One return per band.", "order_total calls shipping only when needed."]),
    ],
    challenge=challenge("Intermediate", "Digit sum",
        "Define `digit_sum(n)` that returns the sum of n's digits, and `digital_root(n)` that keeps applying `digit_sum` until one digit is left. Read a number and print both:\n\n```\nNumber: 9875\nDigit sum: 29\nDigital root: 2\n```",
        requirements=["digital_root calls digit_sum."], constraints=FN + INP, starter="", stdin="9875\n",
        solution='def digit_sum(n):\n    return sum([int(d) for d in str(n)])\n\ndef digital_root(n):\n    while n >= 10:\n        n = digit_sum(n)\n    return n\n\nn = int(input("Number: "))\nprint("Digit sum:", digit_sum(n))\nprint("Digital root:", digital_root(n))',
        out="Number: 9875\nDigit sum: 29\nDigital root: 2",
        tests=[T("small", "[digit_sum(0), digital_root(7)]", [0, 7], hidden=True), T("root", "digital_root(99999)", 9, hidden=True)],
        hints=["str(n) gives the digits.", "Loop while n has two or more digits."]),
)

L6 = lesson(
    title="Default parameters",
    minutes=35,
    objectives=[
        "Give a parameter a default value with `=` in the header.",
        "Call a function with or without the optional arguments.",
        "Put default parameters after required ones.",
        "Avoid using a list or dictionary as a default.",
        "Use `None` as a default for optional containers.",
    ],
    intro=P("""
        `print()` normally ends with a new line, but you can say `print("hi", end="")`. `round(3.14159)` gives 3, but `round(3.14159, 2)` gives 3.14. Those optional extras are **default parameters**.

        Your functions can have them too: sensible behaviour by default, with the option to change it.
    """),
    definition=P("""
        A **default parameter** has a value in the header that's used when the caller doesn't pass one:

        ```
        def greet(name, greeting="Hello"):
            print(f"{greeting}, {name}!")

        greet("Ana")              # Hello, Ana!
        greet("Ben", "Welcome")   # Welcome, Ben!
        ```

        Parameters without defaults are **required**; ones with defaults are **optional**.
    """),
    why=P("""
        - **Simple common case**: most calls stay short.
        - **Flexibility**: change the behaviour only when needed.
        - **Safe upgrades**: add a new option to an existing function without breaking old calls.
    """),
    how=P("""
        Defaults are written `name=value` in the header. Required parameters must come **first**: `def f(a, b=2)` is fine, `def f(a=1, b)` is a `SyntaxError`.

        The default value is created **once**, when the `def` runs, not on every call. For numbers, strings and `None` that doesn't matter, but a default list is **shared** between calls, so changes pile up. Use `None` and create the list inside:

        ```
        def add_item(item, basket=None):
            if basket is None:
                basket = []
        ```
    """),
    syntax=dict(
        code=D('''
            def power(base, exp=2):
                return base ** exp

            print(power(5))       # 25: exp defaults to 2
            print(power(2, 10))   # 1024
        '''),
        notes=[
            "exp has a default of 2.",
            "Use it like any parameter.",
            "Left out: the default is used.",
            "Given: the default is replaced.",
        ],
    ),
    explanation=[
        dict(heading="Writing defaults", body=P("""
            ```
            def line(char="-", length=20):
                return char * length
            ```

            Any or all parameters can have defaults, as long as required ones come first.
        """)),
        dict(heading="Calling with and without", body=P("""
            ```
            line()            # 20 dashes
            line("=")         # 20 =
            line("*", 5)      # 5 *
            ```

            Positional arguments fill parameters from the left; any not filled use their defaults. To set only `length`, use a keyword: `line(length=5)` (next lesson).
        """)),
        dict(heading="Order of parameters", body=P("""
            ```
            def ok(name, greeting="Hi"):     # fine
            def bad(greeting="Hi", name):    # SyntaxError
            ```

            Otherwise Python couldn't tell which argument fills which parameter.
        """)),
        dict(heading="The mutable default trap", body=P("""
            ```
            def add(item, items=[]):
                items.append(item)
                return items

            print(add(1))   # [1]
            print(add(2))   # [1, 2]  the same list!
            ```

            The default list was made once and keeps growing.
        """)),
        dict(heading="None as a default", body=P("""
            ```
            def add(item, items=None):
                if items is None:
                    items = []
                items.append(item)
                return items
            ```

            Now each call without a list gets a fresh one. `None` is also a good default for "not given" in general.
        """)),
    ],
    examples=[
        example("A default greeting", '''
            def greet(name, greeting="Hello"):
                return f"{greeting}, {name}!"

            print(greet("Ana"))
            print(greet("Ben", "Good morning"))
        ''', "Hello, Ana!\nGood morning, Ben!", [
            "greeting is optional.",
            "Build the message.",
            "Default used.",
            "Default replaced.",
        ]),
        example("Several defaults", '''
            def line(char="-", length=10):
                return char * length

            print(line())
            print(line("="))
            print(line("*", 4))
        ''', "----------\n==========\n****", [
            "Both optional.",
            "Repeat.",
            "Both defaults.",
            "Only char given.",
            "Both given.",
        ]),
        example("Rounding with a default", '''
            def money(amount, symbol="£"):
                return f"{symbol}{amount:.2f}"

            print(money(3.5))
            print(money(9, "$"))
        ''', "£3.50\n$9.00", [
            "Pounds unless told otherwise.",
            "Two decimals.",
            "Default symbol.",
            "Dollars.",
        ]),
        example("The shared list trap", '''
            def collect(x, bag=[]):
                bag.append(x)
                return bag

            print(collect(1))
            print(collect(2))
        ''', "[1]\n[1, 2]", [
            "A default list (made once).",
            "Changes that list.",
            "Return it.",
            "First call.",
            "The same list again!",
        ]),
        example("None as a default", '''
            def collect(x, bag=None):
                if bag is None:
                    bag = []
                bag.append(x)
                return bag

            print(collect(1))
            print(collect(2))
        ''', "[1]\n[2]", [
            "None means 'not given'.",
            "Check for it...",
            "...and make a new list.",
            "Add the item.",
            "Return it.",
            "A fresh list.",
            "Another fresh list.",
        ]),
    ],
    applications=[
        dict(title="Formatting", body="`money(amount, symbol=\"£\")`."),
        dict(title="Settings", body="`connect(host, port=8080)`."),
        dict(title="Games", body="`new_game(difficulty=\"normal\")`."),
        dict(title="Reports", body="`top(scores, n=3)`."),
    ],
    comparison=dict(
        title="Required versus default parameters",
        intro="In `def f(a, b=5):`.",
        columns=["", "a", "b"],
        rows=[
            ["Kind", "required", "optional"],
            ["`f(1)`", "1", "5"],
            ["`f(1, 2)`", "1", "2"],
            ["`f()`", "TypeError: missing a", "-"],
        ],
    ),
    mistakes=[
        mistake("Default before required", '''
            def greet(greeting="Hi", name):
                print(greeting, name)
        ''', '''
            def greet(name, greeting="Hi"):
                print(greeting, name)
        ''', "Required parameters come first: SyntaxError."),
        mistake("A list as a default", '''
            def add(item, items=[]):
                items.append(item)
                return items
        ''', '''
            def add(item, items=None):
                if items is None:
                    items = []
                items.append(item)
                return items
        ''', "The default list is shared by every call."),
        mistake("Spaces around = in the header", '''
            def money(amount, symbol = "£"):
        ''', '''
            def money(amount, symbol="£"):
        ''', "It works, but style guides use no spaces for defaults."),
        mistake("Expecting the default to change", '''
            rate = 0.2
            def vat(price, r=rate):
                return price * r
            rate = 0.25      # vat still uses 0.2
        ''', '''
            def vat(price, r=0.2):
                return price * r
            vat(100, 0.25)
        ''', "The default is fixed when def runs."),
    ],
    best=[
        "Give defaults for the common case.",
        "Put required parameters first.",
        "Use None, not [] or {}, for optional containers.",
        "Write defaults without spaces: `size=10`.",
        "Mention defaults in the docstring.",
    ],
    summary=[
        "`def f(a, b=2):` gives b a default.",
        "Arguments left out use their defaults.",
        "Required parameters must come before defaults.",
        "Defaults are created once, when def runs.",
        "Use None for optional lists and dictionaries.",
    ],
    quiz=[
        output('''
            def power(b, e=2):
                return b ** e

            print(power(3), power(2, 3))
        ''', ["9 8", "6 8", "9 6"], 0, "3² and 2³.",
            whys={1: "** is power, not multiply.", 2: "2 ** 3 is 8."}, topic="Calling with and without"),
        output('''
            def tag(text, left="[", right="]"):
                return left + text + right

            print(tag("a"), tag("b", "<"))
        ''', ["[a] <b]", "[a] <b>", "a <b"], 0, "Only left is replaced in the second call.",
            whys={1: "right keeps its default ].", 2: "Defaults are used when left out."}, topic="Writing defaults"),
        output('''
            def add(x, items=[]):
                items.append(x)
                return len(items)

            add(1)
            print(add(2))
        ''', ["2", "1", "An error"], 0, "The default list is shared, so it has two items.",
            whys={1: "The same list is reused.", 2: "This runs, it's just surprising."}, topic="The mutable default trap"),
        output('''
            def add(x, items=None):
                if items is None:
                    items = []
                items.append(x)
                return len(items)

            add(1)
            print(add(2))
        ''', ["1", "2", "None"], 0, "Each call gets a new list.",
            whys={1: "None makes a fresh list every time.", 2: "len returns a number."}, topic="None as a default"),
        choice("Which header is valid?", ["def f(a, b=1):", "def f(a=1, b):", "def f(a=1, b, c=2):", "def f(=1):"], 0,
               "Required parameters must come first.",
               whys={1: "b is required but after a default.", 2: "b is required after a default.", 3: "A parameter needs a name."}, topic="Order of parameters"),
        error('''
            def money(amount, symbol="£"):
                return symbol + str(amount)

            print(money())
        ''', 3, "amount is required but not given.", raises="TypeError", topic="Calling with and without"),
        blanks("Complete the header so `line()` returns 5 dashes.", '''
            def line(char=___, length=___):
                return char * length

            print(line())
        ''', ['"-"', "5", '"="', "10"], ['"-"', "5"], "Defaults of \"-\" and 5.", expect="-----", topic="Writing defaults"),
        match([["def f(a, b=2)", "b is optional"], ["f(1)", "b uses its default"], ["items=None", "Safe default for a list"], ["items=[]", "Shared between calls"]],
              prompt="Match each piece to what it means.", topic="None as a default"),
        arrange("Arrange the lines so the program prints `Hi, Ana`.", ['def greet(name, word="Hi"):', '    return f"{word}, {name}"', 'print(greet("Ana"))'],
                "Define with a default, then call without it.", expect="Hi, Ana", topic="Writing defaults"),
        write("Define `repeat(text, times=2)` that returns text repeated times, then print `repeat(\"ab\")` and `repeat(\"x\", 3)`.", "abab\nxxx", '''
            def repeat(text, times=2):
                return text * times

            print(repeat("ab"))
            print(repeat("x", 3))
        ''', 'def repeat(text, times=2):\n    return text * times\n\nprint(repeat("ab"))\nprint(repeat("x", 3))', topic="Calling with and without"),
    ],
    tasks=[
        task("easy", "Default greeting", "Define `greet(name, greeting=\"Hello\")` that returns `GREETING, NAME!`. Print it with and without a greeting:\n\n```\nHello, Ana!\nHowdy, Ben!\n```",
             requirements=["One default parameter."], constraints=FN, starter="",
             solution='def greet(name, greeting="Hello"):\n    return f"{greeting}, {name}!"\n\nprint(greet("Ana"))\nprint(greet("Ben", "Howdy"))', out="Hello, Ana!\nHowdy, Ben!",
             tests=[T("default", "greet('Cy')", "Hello, Cy!", hidden=True), T("given", "greet('Cy', 'Hi')", "Hi, Cy!", hidden=True)], hints=["greeting=\"Hello\" in the header.", "Return an f-string."]),
        task("easy", "Power", "Define `power(base, exp=2)` that returns base to the exp. Print `power(9)` and `power(2, 5)`:\n\n```\n81\n32\n```",
             requirements=["exp defaults to 2."], constraints=FN, starter="",
             solution="def power(base, exp=2):\n    return base ** exp\n\nprint(power(9))\nprint(power(2, 5))", out="81\n32",
             tests=[T("default", "power(4)", 16, hidden=True), T("zero", "power(7, 0)", 1, hidden=True)], hints=["exp=2", "base ** exp"]),
        task("easy", "Money format", "Define `money(amount, symbol=\"£\")` that returns the amount with the symbol and 2 decimals:\n\n```\n£4.50\n€12.00\n```",
             requirements=["Return a string."], constraints=FN, starter="",
             solution='def money(amount, symbol="£"):\n    return f"{symbol}{amount:.2f}"\n\nprint(money(4.5))\nprint(money(12, "€"))', out="£4.50\n€12.00",
             tests=[T("default", "money(0.1)", "£0.10", hidden=True)], hints=["symbol=\"£\"", "f\"{symbol}{amount:.2f}\""]),
        task("easy", "Line", "Define `line(char=\"-\", length=10)` that returns the line. Print `line()`, `line(\"=\")` and `line(\"*\", 3)`:\n\n```\n----------\n==========\n***\n```",
             requirements=["Two defaults."], constraints=FN, starter="",
             solution='def line(char="-", length=10):\n    return char * length\n\nprint(line())\nprint(line("="))\nprint(line("*", 3))', out="----------\n==========\n***",
             tests=[T("values", "[line(), line('#', 2)]", ["----------", "##"], hidden=True)], hints=["Both parameters have defaults.", "char * length"]),
        task("easy", "Round it", "Define `tidy(x, places=1)` that returns x rounded to places. Print `tidy(3.14159)` and `tidy(3.14159, 3)`:\n\n```\n3.1\n3.142\n```",
             requirements=["Use round()."], constraints=FN, starter="",
             solution="def tidy(x, places=1):\n    return round(x, places)\n\nprint(tidy(3.14159))\nprint(tidy(3.14159, 3))", out="3.1\n3.142",
             tests=[T("default", "tidy(2.25)", 2.2, hidden=True)], hints=["round(x, places)", "places=1"]),
        task("intermediate", "Top scores", "Define `top(scores, n=3)` that returns the n highest scores, highest first. Print `top(SCORES)` and `top(SCORES, 1)`:\n\n```\n[97, 88, 75]\n[97]\n```",
             requirements=["Don't change the original list."], constraints=FN, starter="SCORES = [62, 97, 75, 88, 41]\n",
             solution="SCORES = [62, 97, 75, 88, 41]\n\ndef top(scores, n=3):\n    return sorted(scores, reverse=True)[:n]\n\nprint(top(SCORES))\nprint(top(SCORES, 1))", out="[97, 88, 75]\n[97]",
             tests=[T("short", "top([5, 2])", [5, 2], hidden=True), T("unchanged", "(lambda s: (top(s), s)[1])([3, 1, 2])", [3, 1, 2], hidden=True)], hints=["sorted(..., reverse=True)", "[:n]"]),
        task("intermediate", "Countdown string", "Define `countdown(start=5, word=\"Go!\")` that returns the numbers from start to 1 and the word, separated by spaces:\n\n```\n5 4 3 2 1 Go!\n3 2 1 Lift off!\n```",
             requirements=["Return a string."], constraints=FN, starter="",
             solution='def countdown(start=5, word="Go!"):\n    parts = [str(n) for n in range(start, 0, -1)]\n    parts.append(word)\n    return " ".join(parts)\n\nprint(countdown())\nprint(countdown(3, "Lift off!"))', out="5 4 3 2 1 Go!\n3 2 1 Lift off!",
             tests=[T("zero", "countdown(0)", "Go!", hidden=True), T("one", "countdown(1, 'x')", "1 x", hidden=True)], hints=["Build a list of strings.", "\" \".join(parts)"]),
        task("intermediate", "Safe collector", "Define `add_score(score, scores=None)` that adds the score to the list (a new list if none is given) and returns it:\n\n```\n[5]\n[7]\n[1, 2, 9]\n```",
             requirements=["No list as a default."], constraints=FN, starter="",
             solution="def add_score(score, scores=None):\n    if scores is None:\n        scores = []\n    scores.append(score)\n    return scores\n\nprint(add_score(5))\nprint(add_score(7))\nprint(add_score(9, [1, 2]))", out="[5]\n[7]\n[1, 2, 9]",
             tests=[T("fresh", "(add_score(1), add_score(2))[1]", [2], hidden=True), T("None default", "'scores=None' in _SOURCE.replace(' ', '')", True, hidden=True)], hints=["scores=None", "if scores is None: scores = []"]),
        task("intermediate", "Price with tax", "Define `with_tax(price, rate=0.2)` returning price plus tax. Read a price and print it with the standard rate and with 5%:\n\n```\nPrice: 40\nStandard: £48.00\nReduced: £42.00\n```",
             requirements=["rate defaults to 0.2."], constraints=FN + INP, starter="", stdin="40\n",
             solution='def with_tax(price, rate=0.2):\n    return price * (1 + rate)\n\nprice = float(input("Price: "))\nprint(f"Standard: £{with_tax(price):.2f}")\nprint(f"Reduced: £{with_tax(price, 0.05):.2f}")', out="Price: 40\nStandard: £48.00\nReduced: £42.00",
             tests=[T("default", "with_tax(10)", 12.0, hidden=True), T("zero", "with_tax(10, 0)", 10, hidden=True)], hints=["price * (1 + rate)", "Call it twice."]),
        task("intermediate", "Wrap text", "Define `wrap(text, left=\"[\", right=None)` that returns the text between left and right; when right is None it matches left (`(`→`)`, `[`→`]`, `<`→`>`, otherwise the same character):\n\n```\n[hi]\n(hi)\n*hi*\n<hi|\n```",
             requirements=["Use None as the default for right."], constraints=FN, starter="",
             solution='def wrap(text, left="[", right=None):\n    if right is None:\n        pairs = {"(": ")", "[": "]", "<": ">"}\n        right = pairs.get(left, left)\n    return left + text + right\n\nprint(wrap("hi"))\nprint(wrap("hi", "("))\nprint(wrap("hi", "*"))\nprint(wrap("hi", "<", "|"))', out="[hi]\n(hi)\n*hi*\n<hi|",
             tests=[T("angle", "wrap('x', '<')", "<x>", hidden=True)], hints=["A dictionary of pairs.", "pairs.get(left, left)"]),
        task("advanced", "Progress bar", "Define `bar(done, total, width=10, fill=\"#\")` returning a bar like `[####------] 40%`:\n\n```\n[####------] 40%\n[##########] 100%\n[==      ] 25%\n```",
             requirements=["Filled cells = round(done / total * width)."], constraints=FN, starter="",
             solution='def bar(done, total, width=10, fill="#"):\n    cells = round(done / total * width)\n    percent = round(done / total * 100)\n    empty = "-" if fill == "#" else " "\n    return f"[{fill * cells}{empty * (width - cells)}] {percent}%"\n\nprint(bar(4, 10))\nprint(bar(10, 10))\nprint(bar(1, 4, 8, "="))',
             out="[####------] 40%\n[##########] 100%\n[==      ] 25%",
             tests=[T("zero", "bar(0, 5)", "[----------] 0%", hidden=True)], hints=["cells = round(done / total * width)", "The empty part is - for # and a space otherwise."]),
        task("advanced", "Repeat until valid", "Define `ask_number(prompt=\"Number: \", low=1, high=10)` that keeps asking until the answer is a whole number in range (printing `Between LOW and HIGH please` otherwise) and returns it. Use it twice:\n\n```\nNumber: 0\nBetween 1 and 10 please\nNumber: 4\nAge: 30\nYou chose 4, age 30\n```\n\n(The second call uses `\"Age: \", 1, 120`.)",
             requirements=["Return the valid number."], constraints=FN + INP, starter="", stdin="0\n4\n30\n",
             solution='def ask_number(prompt="Number: ", low=1, high=10):\n    while True:\n        text = input(prompt)\n        if text.isdigit() and low <= int(text) <= high:\n            return int(text)\n        print(f"Between {low} and {high} please")\n\nn = ask_number()\nage = ask_number("Age: ", 1, 120)\nprint(f"You chose {n}, age {age}")',
             out="Number: 0\nBetween 1 and 10 please\nNumber: 4\nAge: 30\nYou chose 4, age 30", sample_lines=3,
             tests=[T("text", "run_program('x\\n10\\n120\\n').split(chr(10))[-1]", "You chose 10, age 120", hidden=True)], hints=["while True with a return inside.", "isdigit() before int()."]),
        task("advanced", "Table formatter", "Define `table(rows, sep=\" | \", header=True)` returning a string: each row's items joined by sep, one row per line, with a dash line under the first row when header is True:\n\n```\nName | Age\n----------\nAna | 14\nBen | 15\n\nName,Age\nAna,14\nBen,15\n```",
             requirements=["The dash line is as long as the first row."], constraints=FN, starter='ROWS = [["Name", "Age"], ["Ana", "14"], ["Ben", "15"]]\n',
             solution='ROWS = [["Name", "Age"], ["Ana", "14"], ["Ben", "15"]]\n\ndef table(rows, sep=" | ", header=True):\n    lines = [sep.join(row) for row in rows]\n    if header:\n        lines.insert(1, "-" * len(lines[0]))\n    return "\\n".join(lines)\n\nprint(table(ROWS))\nprint()\nprint(table(ROWS, ",", False))',
             out="Name | Age\n----------\nAna | 14\nBen | 15\n\nName,Age\nAna,14\nBen,15",
             tests=[T("one row", "table([['a', 'b']])", "a | b\n-----", hidden=True)], hints=["Join each row with sep.", "insert the dash line at index 1."]),
        task("debugging", "Fix: default first", "This is a SyntaxError. Fix the header without changing the calls:\n\n```\nHi, Ana\nHey, Ben\n```",
             requirements=["Keep the calls."], constraints=FN, starter='def greet(word="Hi", name):\n    return f"{word}, {name}"\n\nprint(greet("Ana"))\nprint(greet("Ben", "Hey"))\n',
             solution='def greet(name, word="Hi"):\n    return f"{word}, {name}"\n\nprint(greet("Ana"))\nprint(greet("Ben", "Hey"))', out="Hi, Ana\nHey, Ben", hints=["Required parameters come first.", "def greet(name, word=\"Hi\"):"]),
        task("debugging", "Fix: the growing list", "Each call should start a new list. Fix the default:\n\n```\n['a']\n['b']\n```",
             requirements=["Keep the parameter optional."], constraints=FN, starter="def start_list(item, items=[]):\n    items.append(item)\n    return items\n\nprint(start_list(\"a\"))\nprint(start_list(\"b\"))\n",
             solution='def start_list(item, items=None):\n    if items is None:\n        items = []\n    items.append(item)\n    return items\n\nprint(start_list("a"))\nprint(start_list("b"))', out="['a']\n['b']",
             tests=[T("given", "start_list('z', ['y'])", ["y", "z"], hidden=True)], hints=["The default list is shared.", "Use None and make a list inside."]),
        task("real-world", "Pizza order", "Define `pizza_price(size=\"medium\", toppings=0, delivery=False)` returning the price: small £7, medium £9, large £11; £1.25 per topping; £2.50 delivery. Read the order and print the price:\n\n```\nSize (small/medium/large, blank for medium): large\nToppings: 3\nDelivery (y/n): y\nTotal: £17.25\n```",
             requirements=["Call the function with only the values you have."], constraints=FN + INP, starter="", stdin="large\n3\ny\n",
             solution='def pizza_price(size="medium", toppings=0, delivery=False):\n    prices = {"small": 7, "medium": 9, "large": 11}\n    total = prices[size] + toppings * 1.25\n    if delivery:\n        total += 2.50\n    return total\n\nsize = input("Size (small/medium/large, blank for medium): ").strip()\ntoppings = int(input("Toppings: "))\ndelivery = input("Delivery (y/n): ") == "y"\nif size:\n    total = pizza_price(size, toppings, delivery)\nelse:\n    total = pizza_price(toppings=toppings, delivery=delivery)\nprint(f"Total: £{total:.2f}")',
             out="Size (small/medium/large, blank for medium): large\nToppings: 3\nDelivery (y/n): y\nTotal: £17.25", sample_lines=3,
             tests=[T("defaults", "pizza_price()", 9, hidden=True), T("blank", "run_program('\\n0\\nn\\n').split(chr(10))[-1]", "Total: £9.00", hidden=True)], hints=["A dictionary of sizes.", "When size is blank, use \"medium\"."]),
    ],
    challenge=challenge("Intermediate", "Number formatter",
        "Define `fmt(n, places=2, sep=\",\", prefix=\"\")` that returns n with thousands separators, the given decimal places and an optional prefix. Use the format spec `,.{places}f` then replace the comma with sep:\n\n```\n1,234,567.89\n£1 234 567.9\n42\n```",
        requirements=["Three defaults."], constraints=FN, starter="",
        solution='def fmt(n, places=2, sep=",", prefix=""):\n    text = f"{n:,.{places}f}"\n    return prefix + text.replace(",", sep)\n\nprint(fmt(1234567.891))\nprint(fmt(1234567.891, 1, " ", "£"))\nprint(fmt(42, 0))',
        out="1,234,567.89\n£1 234 567.9\n42",
        tests=[T("small", "fmt(5)", "5.00", hidden=True)],
        hints=["f\"{n:,.{places}f}\"", "replace(\",\", sep)"]),
)

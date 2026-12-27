"""Module 09 assessments: the exam pool, the practical programming test and the module project.

Each exam attempt draws EXAM_SIZE questions from EXAM, spread across the
lessons; `lesson` says which lesson a question tests (for weak-topic reports)."""
from lib import *

EXAM_SIZE = 20

def q(lesson, question):
    question["lesson"] = lesson
    return question

EXAM = [
    # ---- Lesson 1: Function definition
    q(1, choice("Which line correctly starts a function definition?", ["def greet():", "function greet():", "def greet:", "greet() def:"], 0,
        "def, the name, brackets and a colon.",
        whys={1: "Python uses def.", 2: "The brackets are required.", 3: "def comes first."}, topic="The def statement")),
    q(1, output('''
        def hello():
            print("Hi")

        print("Start")
    ''', ["Start", "Hi\nStart", "Start\nHi"], 0, "Defining a function doesn't run it.",
        whys={1: "hello is never called.", 2: "hello is never called."}, topic="Defining is not running")),
    q(1, error('''
        def show():
        print("inside")

        show()
    ''', 1, "The body must be indented under def.", raises="IndentationError", topic="The function body")),
    q(1, match([["def", "Starts a definition"], ["The indented block", "The function body"], ['"""Say hello."""', "A docstring"], ["print_report", "A good snake_case name"]],
        prompt="Match each piece to what it is.", topic="Docstrings")),
    # ---- Lesson 2: Function calls
    q(2, output('''
        def a():
            print("A")

        def b():
            print("B")
            a()

        b()
        a()
    ''', ["B\nA\nA", "A\nB\nA", "B\nA"], 0, "b prints B then calls a; then a runs again.",
        whys={1: "b is called first.", 2: "a is called twice."}, topic="Functions calling functions")),
    q(2, output('''
        def star():
            print("*", end="")

        for _ in range(3):
            star()
        print()
    ''', ["***", "*\n*\n*", "*"], 0, "Three calls on one line.",
        whys={1: "end=\"\" keeps them on one line.", 2: "The loop calls star three times."}, topic="Calling from loops")),
    q(2, choice("What happens when Python reaches a function call?", ["It jumps into the function, runs its body, then comes back", "It skips the function", "It runs the rest of the file first", "It defines the function again"], 0,
        "A call jumps in and returns to where it was.",
        whys={1: "The call runs the body.", 2: "The call runs immediately.", 3: "Calling doesn't redefine."}, topic="Flow of control")),
    q(2, error('''
        def greet():
            print("Hi")

        greet
        gret()
    ''', 4, "gret is misspelled, so the name isn't defined.", raises="NameError", topic="Tracebacks through functions")),
    # ---- Lesson 3: Parameters
    q(3, output('''
        def box(text, char):
            print(char + text + char)

        box("hi", "*")
    ''', ["*hi*", "hi*hi", "*hi"], 0, "char goes on both sides.",
        whys={1: "char + text + char.", 2: "char is added twice."}, topic="Several parameters")),
    q(3, output('''
        def change(n):
            n = n * 10
            print(n)

        x = 3
        change(x)
        print(x)
    ''', ["30\n3", "30\n30", "3\n3"], 0, "n is local; x is unchanged.",
        whys={1: "Changing n doesn't change x.", 2: "change prints its own n."}, topic="Parameters are local variables")),
    q(3, choice("Why give a function parameters?", ["So one function works with different values", "To make it run faster", "So it can't be called", "To avoid indentation"], 0,
        "Parameters make a function reusable.",
        whys={1: "Speed isn't the point.", 2: "It can still be called.", 3: "Indentation is still needed."}, topic="Making functions reusable")),
    q(3, blanks("Complete the function so it prints `=====`.", '''
        def line(char, ___):
            print(char * length)

        line("=", ___)
    ''', ["length", "5", "char", "10"], ["length", "5"], "The second parameter is length; pass 5.", expect="=====", topic="One parameter")),
    # ---- Lesson 4: Arguments
    q(4, output('''
        def minus(a, b):
            print(a - b)

        minus(2, 9)
    ''', ["-7", "7", "11"], 0, "a is 2 and b is 9.",
        whys={1: "Order matters: 2 - 9.", 2: "It subtracts."}, topic="Positional order")),
    q(4, output('''
        def add(items):
            items.append("x")

        letters = ["a"]
        add(letters)
        print(letters)
    ''', ["['a', 'x']", "['a']", "None"], 0, "The function changes the list passed in.",
        whys={1: "append changes the same list.", 2: "letters is still a list."}, topic="Passing lists")),
    q(4, error('''
        def area(w, h):
            print(w * h)

        area(2, 3, 4)
    ''', 3, "Three arguments for two parameters.", raises="TypeError", topic="Argument errors")),
    q(4, output('''
        def show(n):
            print(n)

        show(len("abc") * 2)
    ''', ["6", "abcabc", "3"], 0, "The expression is worked out first: 3 * 2.",
        whys={1: "len gives a number.", 2: "It's doubled."}, topic="Expressions as arguments")),
    # ---- Lesson 5: Return values
    q(5, output('''
        def double(n):
            return n * 2

        print(double(3) + double(4))
    ''', ["14", "6 8", "None"], 0, "6 + 8.",
        whys={1: "The results are added.", 2: "double returns values."}, topic="Using returned values")),
    q(5, output('''
        def check(n):
            if n > 0:
                return "positive"
            return "not positive"
            print("done")

        print(check(-2))
    ''', ["not positive", "not positive\ndone", "positive"], 0, "return ends the function; done never prints.",
        whys={1: "Code after return doesn't run.", 2: "-2 isn't positive."}, topic="Early returns")),
    q(5, output('''
        def ends(nums):
            return nums[0], nums[-1]

        first, last = ends([4, 7, 9])
        print(last - first)
    ''', ["5", "-5", "(4, 9)"], 0, "9 - 4.",
        whys={1: "last - first.", 2: "The tuple was unpacked."}, topic="Returning several values")),
    # ---- Lesson 6: Default parameters
    q(6, output('''
        def greet(name, word="Hi"):
            return f"{word} {name}"

        print(greet("Ana"), greet("Ben", "Yo"))
    ''', ["Hi Ana Yo Ben", "Ana Hi Ben Yo", "Hi Ana Hi Ben"], 0, "The default is used only when word is left out.",
        whys={1: "word comes first in the f-string.", 2: "The second call gives Yo."}, topic="Calling with and without")),
    q(6, choice("Which header is a SyntaxError?", ["def f(a=1, b):", "def f(a, b=1):", "def f(a=1, b=2):", "def f(a, b):"], 0,
        "Required parameters can't follow defaults.",
        whys={1: "Required then default is fine.", 2: "All defaults is fine.", 3: "All required is fine."}, topic="Order of parameters")),
    q(6, output('''
        def add(x, items=[]):
            items.append(x)
            return items

        add(1)
        print(add(2))
    ''', ["[1, 2]", "[2]", "[1]"], 0, "The default list is made once and shared.",
        whys={1: "That's what None as a default would give.", 2: "The second call appends 2."}, topic="The mutable default trap")),
    # ---- Lesson 7: Keyword arguments
    q(7, output('''
        def show(a, b, c=0):
            print(a, b, c)

        show(1, c=5, b=2)
    ''', ["1 2 5", "1 5 2", "An error"], 0, "Keywords match by name.",
        whys={1: "c=5 goes to c.", 2: "Keywords can be in any order."}, topic="Mixing positional and keyword")),
    q(7, error('''
        def order(drink, size="medium"):
            return size + " " + drink

        print(order("tea", colour="red"))
    ''', 3, "order has no parameter called colour.", raises="TypeError", topic="Keyword errors")),
    q(7, output('''
        print("a", "b", sep="")
        print("c", "d", sep="-", end="!")
        print()
    ''', ["ab\nc-d!", "a b\nc-d!", "ab\nc d!"], 0, "sep joins; end replaces the newline.",
        whys={1: "sep=\"\" removes the space.", 2: "sep=\"-\"."}, topic="Keywords in built-ins")),
    # ---- Lesson 8: *args
    q(8, output('''
        def total(*nums):
            return sum(nums)

        print(total(), total(1, 2, 3))
    ''', ["0 6", "None 6", "An error"], 0, "No arguments gives an empty tuple, which sums to 0.",
        whys={1: "sum(()) is 0.", 2: "*nums can be empty."}, topic="Collecting arguments")),
    q(8, output('''
        def f(first, *rest):
            print(first, len(rest))

        f("a", "b", "c")
    ''', ["a 2", "a 3", "('a', 'b', 'c') 0"], 0, "first takes a; rest has two items.",
        whys={1: "first isn't counted in rest.", 2: "first is filled first."}, topic="Regular parameters with *args")),
    q(8, output('''
        nums = [3, 8, 1]
        print(*nums, sep="+")
    ''', ["3+8+1", "[3, 8, 1]", "12"], 0, "* spreads the list into three arguments.",
        whys={1: "*nums unpacks the list.", 2: "print doesn't add."}, topic="Unpacking at the call")),
    # ---- Lesson 9: **kwargs
    q(9, output('''
        def f(**info):
            return list(info)

        print(f(a=1, b=2))
    ''', ["['a', 'b']", "[1, 2]", "{'a': 1, 'b': 2}"], 0, "list() of a dictionary gives its keys.",
        whys={1: "The keys are a and b.", 2: "list() was applied."}, topic="Collecting keyword arguments")),
    q(9, output('''
        def greet(name, word):
            return word + ", " + name

        options = {"word": "Hello", "name": "Cy"}
        print(greet(**options))
    ''', ["Hello, Cy", "Cy, Hello", "An error"], 0, "** spreads the dictionary into keyword arguments.",
        whys={1: "The keys match by name.", 2: "The keys match the parameters."}, topic="Unpacking a dictionary")),
    q(9, choice("Which header order is valid?", ["def f(a, *args, b=1, **kwargs):", "def f(**kwargs, a):", "def f(*args, **kwargs, a):", "def f(a, **kwargs, *args):"], 0,
        "Regular, *args, keyword-only, then **kwargs last.",
        whys={1: "**kwargs must be last.", 2: "**kwargs must be last.", 3: "*args comes before **kwargs."}, topic="Combining parameter kinds")),
    # ---- Lesson 10: Lambda functions
    q(10, output('''
        f = lambda x, y=2: x ** y
        print(f(3), f(2, 3))
    ''', ["9 8", "6 6", "9 6"], 0, "3 squared and 2 cubed.",
        whys={1: "** is power.", 2: "2 ** 3 is 8."}, topic="Lambda syntax")),
    q(10, output('''
        pets = [("cat", 4), ("dog", 9), ("fish", 1)]
        print(max(pets, key=lambda p: p[1])[0])
    ''', ["dog", "fish", "9"], 0, "The pair with the biggest number is (dog, 9).",
        whys={1: "fish has the smallest.", 2: "[0] takes the name."}, topic="Lambdas as sort keys")),
    q(10, output('''
        nums = [1, 2, 3, 4]
        print(list(map(lambda n: n * n, filter(lambda n: n % 2 == 0, nums))))
    ''', ["[4, 16]", "[1, 4, 9, 16]", "[2, 4]"], 0, "Keep the evens, then square them.",
        whys={1: "filter removes the odds first.", 2: "map squares them."}, topic="map and filter")),
    # ---- Lesson 11: Variable scope
    q(11, output('''
        x = "outer"

        def f():
            x = "inner"
            return x

        print(f(), x)
    ''', ["inner outer", "inner inner", "outer outer"], 0, "f's x is a separate local.",
        whys={1: "The global isn't changed.", 2: "f returns its own x."}, topic="Shadowing")),
    q(11, error('''
        count = 0

        def add():
            count += 1

        add()
    ''', 3, "Assigning makes count local, so it's read before it has a value.", raises="UnboundLocalError", topic="The global keyword")),
    q(11, output('''
        def f():
            secret = 42

        f()
        print("secret" in globals())
    ''', ["False", "True", "42"], 0, "secret was local to f.",
        whys={1: "Locals vanish when the call ends.", 2: "The expression is a boolean."}, topic="Local variables")),
    # ---- Lesson 12: Recursion
    q(12, output('''
        def f(n):
            if n == 0:
                return 1
            return 2 * f(n - 1)

        print(f(4))
    ''', ["16", "8", "24"], 0, "2 × 2 × 2 × 2 × 1.",
        whys={1: "There are four doublings.", 2: "It doubles, not multiplies by n."}, topic="Tracing calls")),
    q(12, choice("What does every recursive function need so it stops?", ["A base case", "A for loop", "A global variable", "A lambda"], 0,
        "The base case answers directly without another call.",
        whys={1: "Recursion doesn't need loops.", 2: "Globals don't stop recursion.", 3: "Lambdas are unrelated."}, topic="Base case")),
    q(12, error('''
        def up(n):
            if n == 0:
                return 0
            return n + up(n + 1)

        print(up(3))
    ''', 3, "n grows, so it never reaches the base case.", raises="RecursionError", topic="Infinite recursion")),
]

TESTRULES = ["Use only what Modules 1 to 9 taught: everything up to data structures, plus functions, parameters, arguments, return values, defaults, keyword arguments, *args, **kwargs, lambdas, scope and recursion.",
             "Spelling, spaces and capital letters in the output must match exactly.",
             "The prompts must match exactly, including the space after the colon."]

TEST = [
    task("advanced", "Class results", "Write `average(*marks)` (0 when there are no marks) and `grade(avg, pass_mark=50)` returning `distinction` (80+), `pass` (pass_mark+) or `fail`. Read lines like `ana 70 90` until `done`; skip lines with no marks or a mark that isn't a whole number (print `Skipped: LINE`). Then print each student, highest average first and alphabetically on a tie (sort with a lambda), and how many passed (a distinction counts as a pass):\n\n```\nStudent: ana 70 90\nStudent: ben 45\nStudent: cy x\nSkipped: cy x\nStudent: dee 80 80\nStudent: done\nAna 80.0 distinction\nDee 80.0 distinction\nBen 45.0 fail\nPassed: 2 of 3\n```\n\nIf nobody was entered, print `No students`.",
         requirements=["Use *marks, a default parameter and a lambda key."], constraints=TESTRULES, starter="", stdin="ana 70 90\nben 45\ncy x\ndee 80 80\ndone\n",
         solution='def average(*marks):\n    if not marks:\n        return 0\n    return sum(marks) / len(marks)\n\ndef grade(avg, pass_mark=50):\n    if avg >= 80:\n        return "distinction"\n    if avg >= pass_mark:\n        return "pass"\n    return "fail"\n\nstudents = []\nwhile True:\n    line = input("Student: ")\n    if line == "done":\n        break\n    parts = line.split()\n    if len(parts) < 2 or not all([p.isdigit() for p in parts[1:]]):\n        print("Skipped:", line)\n        continue\n    marks = [int(p) for p in parts[1:]]\n    students.append((parts[0].title(), average(*marks)))\nif not students:\n    print("No students")\nelse:\n    passed = 0\n    for name, avg in sorted(students, key=lambda s: (-s[1], s[0])):\n        result = grade(avg)\n        print(f"{name} {avg:.1f} {result}")\n        if result != "fail":\n            passed += 1\n    print(f"Passed: {passed} of {len(students)}")',
         out="Student: ana 70 90\nStudent: ben 45\nStudent: cy x\nSkipped: cy x\nStudent: dee 80 80\nStudent: done\nAna 80.0 distinction\nDee 80.0 distinction\nBen 45.0 fail\nPassed: 2 of 3", sample_lines=2,
         tests=[T("empty", "run_program('done\\n')", "Student: done\nNo students", hidden=True),
                T("no marks", "run_program('bo\\ndone\\n')", "Student: bo\nSkipped: bo\nStudent: done\nNo students", hidden=True),
                T("functions", "[average(), average(3, 4), grade(50), grade(49), grade(45, pass_mark=40), grade(80)]", [0, 3.5, "pass", "fail", "pass", "distinction"], hidden=True),
                T("tools", "_has('Lambda') and any(type(n).__name__ == 'FunctionDef' and n.args.vararg for n in __import__('ast').walk(_tree()))", True, hidden=True)],
         hints=["average(*marks) spreads the list into the call.", "key=lambda s: (-s[1], s[0])"]),
    task("advanced", "Nested totals", "Write three recursive functions for lists that can contain lists at any depth: `deep_sum(items)`, `deep_count(items)` (how many numbers) and `depth(items)` (a flat list has depth 1, so does an empty one). Print them for DATA:\n\n```\nSum: 33\nCount: 6\nDepth: 4\n```",
         requirements=["All three functions call themselves."], constraints=TESTRULES, starter="DATA = [3, [4, 5], [[6], [], [7, [8]]]]\n",
         solution='DATA = [3, [4, 5], [[6], [], [7, [8]]]]\n\ndef deep_sum(items):\n    total = 0\n    for item in items:\n        if isinstance(item, list):\n            total += deep_sum(item)\n        else:\n            total += item\n    return total\n\ndef deep_count(items):\n    count = 0\n    for item in items:\n        if isinstance(item, list):\n            count += deep_count(item)\n        else:\n            count += 1\n    return count\n\ndef depth(items):\n    inner = [depth(item) for item in items if isinstance(item, list)]\n    return 1 + max(inner, default=0)\n\nprint("Sum:", deep_sum(DATA))\nprint("Count:", deep_count(DATA))\nprint("Depth:", depth(DATA))',
         out="Sum: 33\nCount: 6\nDepth: 4",
         tests=[T("empty", "[deep_sum([]), deep_count([]), depth([])]", [0, 0, 1], hidden=True),
                T("flat", "[deep_sum([1, 2]), deep_count([1, 2]), depth([1, 2])]", [3, 2, 1], hidden=True),
                T("deep", "[deep_sum([[[[5]]]]), deep_count([[], [[]]]), depth([[], [[[]]]])]", [5, 0, 4], hidden=True),
                T("recursive", " and ".join(["any(type(f).__name__ == 'FunctionDef' and f.name == '%s' and any(type(c).__name__ == 'Call' and getattr(c.func, 'id', '') == '%s' for c in __import__('ast').walk(f)) for f in __import__('ast').walk(_tree()))" % (n, n) for n in ("deep_sum", "deep_count", "depth")]), True, hidden=True)],
         hints=["isinstance(item, list) tells a list from a number.", "depth is 1 plus the deepest inner list (0 if there are none)."]),
    task("advanced", "Repair the receipt", "This program should print two separate receipts, most expensive line first. It has three bugs: Ben's receipt includes Ana's items, `subtotal` doesn't give its result back, and the lines are cheapest first. Fix it so it prints:\n\n```\nReceipt for Ana\n  pen     £3.60\n  pad     £2.50\n  Total   £5.49\nReceipt for Ben\n  ink     £4.00\n  Total   £4.00\n```",
         requirements=["Fix every bug; keep the functions and their parameters."], constraints=TESTRULES,
         starter='def add_line(item, price, qty=1, lines=[]):\n    lines.append((item, price * qty))\n    return lines\n\ndef subtotal(lines):\n    total = 0\n    for item, cost in lines:\n        total += cost\n    print(total)\n\ndef receipt(name, lines, discount=0):\n    print(f"Receipt for {name}")\n    for item, cost in sorted(lines, key=lambda line: line[1]):\n        print(f"  {item:<8}£{cost:.2f}")\n    total = subtotal(lines) * (1 - discount)\n    print(f"  Total   £{total:.2f}")\n\nana = add_line("pen", 1.20, 3)\nana = add_line("pad", 2.50, lines=ana)\nben = add_line("ink", 4.00)\nreceipt("Ana", ana, discount=0.1)\nreceipt("Ben", ben)\n',
         solution='def add_line(item, price, qty=1, lines=None):\n    if lines is None:\n        lines = []\n    lines.append((item, price * qty))\n    return lines\n\ndef subtotal(lines):\n    total = 0\n    for item, cost in lines:\n        total += cost\n    return total\n\ndef receipt(name, lines, discount=0):\n    print(f"Receipt for {name}")\n    for item, cost in sorted(lines, key=lambda line: line[1], reverse=True):\n        print(f"  {item:<8}£{cost:.2f}")\n    total = subtotal(lines) * (1 - discount)\n    print(f"  Total   £{total:.2f}")\n\nana = add_line("pen", 1.20, 3)\nana = add_line("pad", 2.50, lines=ana)\nben = add_line("ink", 4.00)\nreceipt("Ana", ana, discount=0.1)\nreceipt("Ben", ben)',
         out="Receipt for Ana\n  pen     £3.60\n  pad     £2.50\n  Total   £5.49\nReceipt for Ben\n  ink     £4.00\n  Total   £4.00",
         tests=[T("fresh lists", "(add_line('a', 1), add_line('b', 2))[1]", [("b", 2)], hidden=True),
                T("subtotal returns", "subtotal([('x', 2), ('y', 3)])", 5, hidden=True),
                T("order", "output_of(receipt, 'Cy', [('a', 1), ('b', 5)])", "Receipt for Cy\n  b       £5.00\n  a       £1.00\n  Total   £6.00", hidden=True)],
         hints=["A default list is shared between calls: use None.", "subtotal must return; sorted needs reverse=True."]),
]

PROJECT = project(
    "Simple quiz application",
    "Build a quiz game made entirely of small functions. The player picks a topic (or all), answers each question, and sees their score, grade and, for a full quiz, a breakdown by topic. It brings Module 9 together: functions with parameters and return values, defaults, keyword arguments, `*args`, `**kwargs`, a lambda sort key, a recursive helper and no global variables changed inside functions.",
    objectives=[
        "Split a program into small functions that each do one job.",
        "Pass data in with parameters and get results back with return.",
        "Use defaults, keyword arguments, *args and **kwargs where they fit.",
        "Sort with a lambda key and total points with recursion.",
    ],
    requirements=[
        "Starts with a docstring and has at least three comments; every function has a docstring.",
        "Constants `WIDTH = 34`, `PASS_PERCENT = 60`, `TOPICS = (\"functions\", \"loops\", \"data\")` and `QUESTIONS`, a list of six dictionaries with `topic`, `question`, `answer` and `points` (exactly as in the starter).",
        "`banner(text, width=WIDTH, fill=\"=\")` returns three lines: a border, the text centred with `fill`, a border.",
        "`normalise(text)` returns the text lower-cased with spaces squashed; `check_answer(given, correct)` returns True when the normalised answers match.",
        "`total_points(items)` adds up the points **recursively** (0 for an empty list).",
        "`choose(questions, *topics)` returns the questions in the given topics, or all of them when no topic is given.",
        "`ask(number, item)` prints `QN. QUESTION (P point/points)`, reads `Answer: `, prints `Correct!` or `Wrong, the answer is ANSWER`, and returns the points earned.",
        "`play(questions, *topics)` asks the chosen questions in order and returns the score, the total points and a list of `(topic, earned, possible)` results.",
        "`percent(score, total)` returns a rounded whole number; `grade(pct, pass_mark=PASS_PERCENT)` returns `A` (90+), `B` (75+), `C` (pass_mark+) or `Try again`.",
        "`report(score, total, results, **options)` prints `--- TITLE ---`, `Score: S/T (P%)` and `Grade: G`; when `show_topics` is True it also prints `By topic:` and each topic as `  TOPIC E/P (P%)`, highest percentage first and alphabetically on a tie (sorted with a lambda key). It returns the percentage.",
        "`main()` prints the ` PYTHON QUIZ ` banner and `Topics: all, functions, loops, data (quit to stop)`, then reads `Topic: ` (normalised) until `quit`: `all` plays everything with the topic breakdown, a topic plays just that topic, anything else prints `Unknown topic`. The title is `Results: CHOICE`.",
        "On quit, prints `Best score: P%` (or `No quizzes played`) and the ` GOODBYE ` banner. The best score is kept in a variable inside `main()`; no function uses `global`.",
    ],
    features=[
        "Topic menu with a full quiz option.",
        "Case- and space-insensitive answers.",
        "Points per question, percentage and grade.",
        "Topic breakdown for the full quiz and a best score across rounds.",
    ],
    steps=[
        "Create `quiz.py` with the docstring, the constants and the question bank.",
        "Write `banner`, `normalise` and `check_answer`, and test them on their own.",
        "Write the recursive `total_points` and `choose(questions, *topics)`.",
        "Write `ask` and `play`, returning the score, total and results.",
        "Write `percent`, `grade` with its default pass mark, and `report` with `**options` and the lambda sort.",
        "Write `main()`: the menu loop, the calls with keyword arguments and the best score, then call `main()` at the end.",
        "Test a full quiz, a single topic, an unknown topic, quitting straight away and a tie in the topic breakdown.",
    ],
    expected=D('''
        ==================================
        ========== PYTHON QUIZ ===========
        ==================================
        Topics: all, functions, loops, data (quit to stop)
        Topic: all
        Q1. Which keyword defines a function? (1 point)
        Answer: def
        Correct!
        Q2. What does a function with no return give back? (2 points)
        Answer: none
        Correct!
        Q3. Which loop repeats while a condition is true? (1 point)
        Answer: while
        Correct!
        Q4. Which keyword leaves a loop early? (1 point)
        Answer: continue
        Wrong, the answer is break
        Q5. What does len([4, 5, 6]) return? (1 point)
        Answer: 3
        Correct!
        Q6. Which list method adds an item to the end? (2 points)
        Answer: Append
        Correct!
        --- Results: all ---
        Score: 7/8 (88%)
        Grade: B
        By topic:
          data 3/3 (100%)
          functions 3/3 (100%)
          loops 1/2 (50%)
        Topic: history
        Unknown topic
        Topic: loops
        Q1. Which loop repeats while a condition is true? (1 point)
        Answer: while
        Correct!
        Q2. Which keyword leaves a loop early? (1 point)
        Answer: break
        Correct!
        --- Results: loops ---
        Score: 2/2 (100%)
        Grade: A
        Topic: quit
        Best score: 100%
        ==================================
        ============ GOODBYE =============
        ==================================
    ''').rstrip("\n"),
    testing=[
        "Run with the sample answers and compare every line with the expected output.",
        "Type `quit` straight away: `No quizzes played`.",
        "Type a topic in capitals with extra spaces (`  DATA`): it still works.",
        "Answer everything wrong: `Score: 0/3 (0%)` and `Try again`.",
        "Check the topic breakdown when two topics have the same percentage: alphabetical order.",
        "Submit: sample tests check the first lines and the line count; hidden tests run other sessions, call your functions and check the structure.",
    ],
    assessment=[
        "Correct output for the sample session (35%).",
        "Correct output for other sessions and correct function results (30%).",
        "Functions, defaults, keyword arguments, *args, **kwargs, lambda and recursion used as required (20%).",
        "Docstrings, comments, constants and no global variables (15%).",
        "Pass mark: all tests pass.",
    ],
    constraints=["Use only what Modules 1 to 9 taught.", "Don't use the global keyword."],
    stdin="all\ndef\nnone\nwhile\ncontinue\n3\nAppend\nhistory\nloops\nwhile\nbreak\nquit\n",
    starter=r'''"""quiz.py: a simple quiz application built from functions."""

# Constants: layout, pass mark and the question bank
WIDTH = 34
PASS_PERCENT = 60
TOPICS = ("functions", "loops", "data")
QUESTIONS = [
    {"topic": "functions", "question": "Which keyword defines a function?", "answer": "def", "points": 1},
    {"topic": "functions", "question": "What does a function with no return give back?", "answer": "None", "points": 2},
    {"topic": "loops", "question": "Which loop repeats while a condition is true?", "answer": "while", "points": 1},
    {"topic": "loops", "question": "Which keyword leaves a loop early?", "answer": "break", "points": 1},
    {"topic": "data", "question": "What does len([4, 5, 6]) return?", "answer": "3", "points": 1},
    {"topic": "data", "question": "Which list method adds an item to the end?", "answer": "append", "points": 2},
]

# Your functions here
''',
    solution=r'''"""quiz.py: a simple quiz application built from functions."""

# Constants: layout, pass mark and the question bank
WIDTH = 34
PASS_PERCENT = 60
TOPICS = ("functions", "loops", "data")
QUESTIONS = [
    {"topic": "functions", "question": "Which keyword defines a function?", "answer": "def", "points": 1},
    {"topic": "functions", "question": "What does a function with no return give back?", "answer": "None", "points": 2},
    {"topic": "loops", "question": "Which loop repeats while a condition is true?", "answer": "while", "points": 1},
    {"topic": "loops", "question": "Which keyword leaves a loop early?", "answer": "break", "points": 1},
    {"topic": "data", "question": "What does len([4, 5, 6]) return?", "answer": "3", "points": 1},
    {"topic": "data", "question": "Which list method adds an item to the end?", "answer": "append", "points": 2},
]


def banner(text, width=WIDTH, fill="="):
    """Return the text centred in a three-line banner."""
    edge = fill * width
    return f"{edge}\n{text.center(width, fill)}\n{edge}"


def normalise(text):
    """Lower-case the text and squash its spaces."""
    return " ".join(text.lower().split())


def check_answer(given, correct):
    """Return True when the answers match, ignoring case and spaces."""
    return normalise(given) == normalise(correct)


def total_points(items):
    """Add up the points of a list of questions recursively."""
    if not items:
        return 0
    return items[0]["points"] + total_points(items[1:])


def choose(questions, *topics):
    """Return the questions in the given topics, or all of them."""
    if not topics:
        return list(questions)
    return [item for item in questions if item["topic"] in topics]


def ask(number, item):
    """Ask one question and return the points earned."""
    unit = "point" if item["points"] == 1 else "points"
    print(f"Q{number}. {item['question']} ({item['points']} {unit})")
    given = input("Answer: ")
    if check_answer(given, item["answer"]):
        print("Correct!")
        return item["points"]
    print(f"Wrong, the answer is {item['answer']}")
    return 0


def play(questions, *topics):
    """Run one quiz and return the score, the total and the results."""
    chosen = choose(questions, *topics)
    score = 0
    results = []
    for number, item in enumerate(chosen, start=1):
        earned = ask(number, item)
        score += earned
        results.append((item["topic"], earned, item["points"]))
    return score, total_points(chosen), results


def percent(score, total):
    """Return the score as a whole-number percentage."""
    return round(score / total * 100)


def grade(pct, pass_mark=PASS_PERCENT):
    """Return the grade for a percentage."""
    if pct >= 90:
        return "A"
    if pct >= 75:
        return "B"
    if pct >= pass_mark:
        return "C"
    return "Try again"


def report(score, total, results, **options):
    """Print the score and grade; options: title, show_topics."""
    pct = percent(score, total)
    print(f"--- {options.get('title', 'Results')} ---")
    print(f"Score: {score}/{total} ({pct}%)")
    print("Grade:", grade(pct))
    if options.get("show_topics", False):
        # Total up each topic, then list the strongest first
        by_topic = {}
        for topic, earned, possible in results:
            totals = by_topic.setdefault(topic, [0, 0])
            totals[0] += earned
            totals[1] += possible
        print("By topic:")
        ranked = sorted(by_topic.items(), key=lambda pair: (-percent(*pair[1]), pair[0]))
        for topic, (earned, possible) in ranked:
            print(f"  {topic} {earned}/{possible} ({percent(earned, possible)}%)")
    return pct


def main():
    """Show the menu and run quizzes until the player quits."""
    print(banner(" PYTHON QUIZ "))
    print("Topics: all, " + ", ".join(TOPICS) + " (quit to stop)")
    best = None
    while True:
        choice = normalise(input("Topic: "))
        if choice == "quit":
            break
        if choice == "all":
            score, total, results = play(QUESTIONS)
        elif choice in TOPICS:
            score, total, results = play(QUESTIONS, choice)
        else:
            print("Unknown topic")
            continue
        pct = report(score, total, results, title=f"Results: {choice}", show_topics=choice == "all")
        # Keep the best percentage across rounds
        if best is None or pct > best:
            best = pct
    if best is None:
        print("No quizzes played")
    else:
        print(f"Best score: {best}%")
    print(banner(" GOODBYE "))


main()''',
    tests=[T("no quizzes", "run_program('quit\\n').split(chr(10))[4:]",
             ["Topic: quit", "No quizzes played", "==================================", "============ GOODBYE =============", "=================================="], hidden=True),
           T("one topic", "run_program('  DATA\\nlen\\nappend\\nquit\\n').split(chr(10))[4:]",
             ["Topic:   DATA", "Q1. What does len([4, 5, 6]) return? (1 point)", "Answer: len", "Wrong, the answer is 3", "Q2. Which list method adds an item to the end? (2 points)", "Answer: append", "Correct!", "--- Results: data ---", "Score: 2/3 (67%)", "Grade: C", "Topic: quit", "Best score: 67%", "==================================", "============ GOODBYE =============", "=================================="], hidden=True),
           T("all wrong", "run_program('functions\\nx\\ny\\nquit\\n').split(chr(10))[11:14]",
             ["--- Results: functions ---", "Score: 0/3 (0%)", "Grade: Try again"], hidden=True),
           T("breakdown", "run_program('all\\nx\\nnone\\nx\\nx\\n3\\nx\\nquit\\n').split(chr(10))[23:31]",
             ["--- Results: all ---", "Score: 3/8 (38%)", "Grade: Try again", "By topic:", "  functions 2/3 (67%)", "  data 1/3 (33%)", "  loops 0/2 (0%)", "Topic: quit"], hidden=True),
           T("helpers", "[banner('x', 5, '-'), normalise('  Hello   World '), check_answer(' DEF ', 'def'), total_points([]), total_points(QUESTIONS), len(choose(QUESTIONS)), len(choose(QUESTIONS, 'loops', 'data')), percent(1, 3), grade(60), grade(59), grade(50, pass_mark=50)]",
             ["-----\n--x--\n-----", "hello world", True, 0, 8, 6, 4, 33, "C", "Try again", "C"], hidden=True),
           T("starts with a docstring", "isinstance(_tree().body[0], __import__('ast').Expr) and isinstance(_tree().body[0].value.value, str)", True, hidden=True),
           T("three comments", "_comments() >= 3", True, hidden=True),
           T("no global", "not _has('Global')", True, hidden=True),
           T("function features", "_has('Lambda') and any(type(n).__name__ == 'FunctionDef' and n.args.vararg for n in __import__('ast').walk(_tree())) and any(type(n).__name__ == 'FunctionDef' and n.args.kwarg for n in __import__('ast').walk(_tree()))", True, hidden=True),
           T("recursive total", "any(type(f).__name__ == 'FunctionDef' and f.name == 'total_points' and any(type(c).__name__ == 'Call' and getattr(c.func, 'id', '') == 'total_points' for c in __import__('ast').walk(f)) for f in __import__('ast').walk(_tree()))", True, hidden=True)],
    hints=["Write and test one function at a time, starting with banner and check_answer.", "play returns three values: score, total_points(chosen) and the results list.", "key=lambda pair: (-percent(*pair[1]), pair[0])"],
)

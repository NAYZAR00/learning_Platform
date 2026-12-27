"""Module 04 assessments: the exam pool, the practical programming test and the module project.

Each exam attempt draws EXAM_SIZE questions from EXAM, spread across the
lessons; `lesson` says which lesson a question tests (for weak-topic reports)."""
from lib import *

EXAM_SIZE = 20

def q(lesson, question):
    question["lesson"] = lesson
    return question

EXAM = [
    # ---- Lesson 1: Arithmetic operators
    q(1, output('''
        print(7 % 3, 7 // 3)
    ''', ["1 2", "2 1", "1 2.33"], 0, "7 // 3 is 2 whole times, leaving 1.",
        whys={1: "% (the remainder) comes first here.", 2: "// gives a whole number."}, topic="Floor division and remainder")),
    q(1, output('''
        print(2 ** -2)
    ''', ["0.25", "-4", "4"], 0, "A negative power is one over the power: 1 / 4.",
        whys={1: "The minus is on the exponent, not the result.", 2: "2 ** 2 would be 4; the power is -2."}, topic="Powers and roots")),
    q(1, output('''
        print(-9 // 4)
    ''', ["-3", "-2", "-2.25"], 0, "-2.25 rounded down is -3.",
        whys={1: "// rounds down, towards minus infinity.", 2: "// gives a whole number."}, topic="Negative numbers")),
    q(1, choice("Which operator always gives a float?", ["/", "//", "%", "**"], 0,
        "True division always returns a float.",
        whys={1: "// of two ints is an int.", 2: "% of two ints is an int.", 3: "** of two positive ints is an int."}, topic="The everyday four")),
    q(1, error('''
        boxes = 10
        print(boxes // 0)
    ''', 1, "Floor division by zero raises ZeroDivisionError.", raises="ZeroDivisionError", topic="Floor division and remainder")),
    q(1, blanks("Complete the code so it prints `1`.", '''
        print(10 ___ 3)
    ''', ["%", "//", "/", "**"], ["%"], "10 divided by 3 leaves a remainder of 1.", expect="1", topic="Floor division and remainder")),
    # ---- Lesson 2: Assignment operators
    q(2, output('''
        x = 3
        x **= 2
        x -= 1
        print(x)
    ''', ["8", "5", "4"], 0, "3 squared is 9, minus 1 is 8.",
        whys={1: "**= squares, it doesn't double.", 2: "The power comes first: 9 - 1."}, topic="All the arithmetic shortcuts")),
    q(2, output('''
        s = "a"
        s += "b"
        s *= 2
        print(s)
    ''', ["abab", "ab2", "aabb"], 0, "\"ab\" repeated twice.",
        whys={1: "*= repeats the text.", 2: "The whole string \"ab\" is repeated."}, topic="With text")),
    q(2, output('''
        n = 10
        n /= 4
        print(n)
    ''', ["2.5", "2", "2.0"], 0, "/= is true division, giving 2.5.",
        whys={1: "/= doesn't floor.", 2: "10 / 4 is 2.5 exactly."}, topic="All the arithmetic shortcuts")),
    q(2, error('''
        x = 1
        y += x
    ''', 1, "y has no value yet, so it can't be increased.", raises="NameError", topic="Updating a variable")),
    q(2, choice("What is `x` after `x = 7` and `x //= 2`?", ["3", "3.5", "14", "1"], 0,
        "7 // 2 is 3.",
        whys={1: "//= floors the result.", 2: "That's x *= 2.", 3: "That's x %= 2."}, topic="All the arithmetic shortcuts")),
    q(2, blanks("Complete the code so it prints `5`.", '''
        count = 1
        count ___ 4
        print(count)
    ''', ["+=", "*=", "-=", "**="], ["+="], "1 + 4 is 5.", expect="5", topic="Updating a variable")),
    # ---- Lesson 3: Comparison operators
    q(3, output('''
        print(10 >= 10, 10 > 10)
    ''', ["True False", "True True", "False False"], 0, ">= includes equal values; > doesn't.",
        whys={1: "10 isn't greater than itself.", 2: "10 >= 10 is True."}, topic="Ordering numbers")),
    q(3, output('''
        print("B" < "a")
    ''', ["True", "False", "An error"], 0, "Capital letters have smaller codes than lower-case ones.",
        whys={1: "ord(\"B\") is 66, ord(\"a\") is 97.", 2: "Strings can be ordered."}, topic="Comparing text")),
    q(3, output('''
        x = 15
        print(10 < x <= 15)
    ''', ["True", "False", "An error"], 0, "Both parts of the chain are true.",
        whys={1: "<= includes 15.", 2: "Chained comparisons are allowed."}, topic="Chained comparisons")),
    q(3, choice("What's the safe way to compare two floats?", ["math.isclose(a, b)", "a == b", "a is b", "str(a) == str(b)"], 0,
        "isclose() allows for tiny rounding errors.",
        whys={1: "Rounding errors can make == fail.", 2: "is compares objects.", 3: "The text forms have the same rounding problem."}, topic="Floats and different types")),
    q(3, error('''
        age = "3"
        print(age > 2)
    ''', 1, "A str can't be ordered against an int.", raises="TypeError", topic="Floats and different types")),
    q(3, blanks("Complete the code so it prints `True`.", '''
        print(7 ___ 7.0)
    ''', ["==", "!=", "<", ">"], ["=="], "7 and 7.0 have the same value.", expect="True", topic="Equal and not equal")),
    # ---- Lesson 4: Logical operators
    q(4, output('''
        print(False or 0 or "end")
    ''', ["end", "False", "0"], 0, "or returns the first truthy value, or the last one.",
        whys={1: "or keeps going past falsy values.", 2: "0 is falsy, so or moves on."}, topic="and and or return values")),
    q(4, output('''
        print(not True and False)
    ''', ["False", "True", "An error"], 0, "(not True) and False is False and False.",
        whys={1: "not binds tighter than and.", 2: "This is valid code."}, topic="Priority and brackets")),
    q(4, output('''
        x = 0
        print(x == 0 or 10 / x > 1)
    ''', ["True", "An error", "False"], 0, "The left side is True, so or stops before dividing.",
        whys={1: "Short-circuiting skips the division.", 2: "x == 0 is True."}, topic="Short-circuit evaluation")),
    q(4, choice("What does `a and b` return when `a` is falsy?", ["a", "b", "True", "False"], 0,
        "and stops at the first falsy value and returns it.",
        whys={1: "b is never evaluated.", 2: "and returns an operand.", 3: "It returns a itself, which might be 0 or \"\"."}, topic="and and or return values")),
    q(4, error('''
        a = True
        print(a && False)
    ''', 1, "Python uses the word and, not &&.", raises="SyntaxError", topic="and, or, not")),
    q(4, arrange("Arrange the lines so the program prints `True`.", ["raining = True", "umbrella = False", "print(raining and not umbrella)"],
        "Set both values, then combine them.", expect="True", topic="and, or, not")),
    # ---- Lesson 5: Identity operators
    q(5, output('''
        a = [1]
        b = a
        c = [1]
        print(a is b, a is c)
    ''', ["True False", "True True", "False False"], 0, "b shares a's list; c is a separate list.",
        whys={1: "c is a different object.", 2: "b = a shares the list."}, topic="Names and objects")),
    q(5, output('''
        a = [5]
        b = list(a)
        b += [6]
        print(a)
    ''', ["[5]", "[5, 6]", "[6]"], 0, "list(a) made a copy, so a is unchanged.",
        whys={1: "b is a separate copy.", 2: "a still holds 5."}, topic="Making copies")),
    q(5, choice("Which is the recommended test for `None`?", ["x is None", "x == None", "x = None", "None in x"], 0,
        "There's only one None, so test identity.",
        whys={1: "Works, but isn't recommended.", 2: "= assigns.", 3: "in searches a container."}, topic="When to use is")),
    q(5, output('''
        print(type(True) is bool)
    ''', ["True", "False", "bool"], 0, "The exact type of True is bool.",
        whys={1: "type(True) is bool.", 2: "is returns a boolean."}, topic="When to use is")),
    q(5, blanks("Complete the code so it prints `True`.", '''
        a = [1]
        b = a
        print(a ___ b)
    ''', ["is", "is not", "!=", "in"], ["is"], "a and b refer to the same list.", expect="True", topic="Names and objects")),
    q(5, arrange("Arrange the lines so the program prints `True False`.", ["a = [1, 2]", "b = list(a)", "print(a == b, a is b)"],
        "Make the list, copy it, then compare.", expect="True False", topic="Making copies")),
    # ---- Lesson 6: Membership operators
    q(6, output('''
        print("ell" in "hello")
    ''', ["True", "False", "An error"], 0, "\"ell\" is a substring of \"hello\".",
        whys={1: "in finds substrings anywhere.", 2: "Searching text for text is fine."}, topic="Searching text")),
    q(6, output('''
        print("x" in ["xy", "z"])
    ''', ["False", "True", "An error"], 0, "No item in the list equals \"x\".",
        whys={1: "List membership compares whole items.", 2: "Searching a list is fine."}, topic="Searching a list")),
    q(6, error('''
        n = 123
        print(1 in n)
    ''', 1, "An int isn't a container.", raises="TypeError", topic="What can be searched")),
    q(6, blanks("Complete the code so it prints `True`.", '''
        print("q" ___ "python")
    ''', ["not in", "in", "is", "=="], ["not in"], "There's no q in python.", expect="True", topic="in and not in")),
    q(6, choice("How do you check for \"py\" in `text`, ignoring case?", ['"py" in text.lower()', '"py" in text', '"PY" in text', 'text in "py"'], 0,
        "Lower-case the text first, then search.",
        whys={1: "in is case-sensitive.", 2: "That only finds capitals.", 3: "That searches the other way round."}, topic="Ignoring case and spaces")),
    # ---- Lesson 7: Operator precedence
    q(7, output('''
        print(2 + 2 * 2 ** 2)
    ''', ["10", "32", "18"], 0, "2 ** 2 is 4, 2 * 4 is 8, 2 + 8 is 10.",
        whys={1: "Left to right isn't Python's order.", 2: "** runs first, then *, then +."}, topic="Arithmetic order")),
    q(7, output('''
        print(-2 ** 4)
    ''', ["-16", "16", "-8"], 0, "** before the minus: -(2 ** 4).",
        whys={1: "The minus is applied after the power.", 2: "** is a power, not multiplication."}, topic="The power operator")),
    q(7, output('''
        print(1 + 2 == 3 and not 4 < 2)
    ''', ["True", "False", "An error"], 0, "1 + 2 == 3 is True, and not (4 < 2) is True.",
        whys={1: "Arithmetic, then comparisons, then logic.", 2: "This is valid code."}, topic="Comparisons and logic")),
    q(7, choice("Which operator is evaluated right to left?", ["**", "*", "-", "//"], 0,
        "2 ** 3 ** 2 is 2 ** (3 ** 2).",
        whys={1: "* goes left to right.", 2: "- goes left to right.", 3: "// goes left to right."}, topic="The power operator")),
    q(7, arrange("Arrange the lines so the program prints `16`.", ["a, b = 6, 2", "result = (a + b) * 2", "print(result)"],
        "Set the values, bracket the sum, then print.", expect="16", topic="Brackets for meaning and for readers")),
]

TESTRULES = ["Use only what Modules 1 to 4 taught: variables, input and casting, strings, booleans, `None`, simple lists, and every operator from this module.",
             "The prompts must match exactly, including the space after the colon.",
             "Your program is tested with other typed answers too."]

TEST = [
    task("advanced", "Clock arithmetic", "Ask for the hour now (0 to 23) and a number of hours to add. Print the new hour, how many days later it is, and whether the new hour is in the morning (before 12):\n\n```\nHour now: 22\nHours to add: 5\nNew hour: 3\nDays later: 1\nMorning: True\n```",
         requirements=["Use `%` and `//`.", "Use a comparison for Morning."], constraints=TESTRULES, starter="", stdin="22\n5\n",
         solution='hour = int(input("Hour now: "))\nadd = int(input("Hours to add: "))\nnew_hour = (hour + add) % 24\nprint("New hour:", new_hour)\nprint("Days later:", (hour + add) // 24)\nprint("Morning:", new_hour < 12)',
         out="Hour now: 22\nHours to add: 5\nNew hour: 3\nDays later: 1\nMorning: True", sample_lines=2,
         tests=[T("works for 50 hours", "run_program('9\\n50\\n')", "Hour now: 9\nHours to add: 50\nNew hour: 11\nDays later: 2\nMorning: True", hidden=True),
                T("works for 0 hours", "run_program('13\\n0\\n')", "Hour now: 13\nHours to add: 0\nNew hour: 13\nDays later: 0\nMorning: False", hidden=True)],
         hints=["(hour + add) % 24", "(hour + add) // 24"]),
    task("advanced", "Party guest check", "With `INVITED = [\"ana\", \"bo\", \"cy\"]`, ask for a name (any capitals, spaces allowed around it) and an optional guest's name (empty means none, stored as `None`). Print whether the person is invited, whether they're bringing a guest, and how many people that is (0 if not invited), using booleans as numbers:\n\n```\nName: Bo\nGuest's name (empty if none): Dee\nInvited: True\nBringing a guest: True\nPeople: 2\n```",
         requirements=["Use `in`, `.strip()`, `.lower()`.", "Use `or None` and `is not None`.", "People = invited × (1 + bringing a guest)."], constraints=TESTRULES, starter='INVITED = ["ana", "bo", "cy"]\n', stdin="Bo\nDee\n",
         solution='INVITED = ["ana", "bo", "cy"]\nname = input("Name: ").strip().lower()\nguest = input("Guest\'s name (empty if none): ") or None\ninvited = name in INVITED\nbringing = guest is not None\nprint("Invited:", invited)\nprint("Bringing a guest:", bringing)\nprint("People:", invited * (1 + bringing))',
         out="Name: Bo\nGuest's name (empty if none): Dee\nInvited: True\nBringing a guest: True\nPeople: 2", sample_lines=2,
         tests=[T("not invited", "run_program('Zed\\n\\n')", "Name: Zed\nGuest's name (empty if none): \nInvited: False\nBringing a guest: False\nPeople: 0", hidden=True),
                T("invited, alone", "run_program(' ana \\n\\n')", "Name:  ana \nGuest's name (empty if none): \nInvited: True\nBringing a guest: False\nPeople: 1", hidden=True),
                T("uses is not None", "'is not None' in _SOURCE", True, hidden=True)],
         hints=["name = input(...).strip().lower()", "invited * (1 + bringing): True counts as 1."]),
    task("advanced", "Repair the grade calculator", "This program has three operator bugs: the average is missing brackets, a bonus uses `=+`, and the pass rule uses `or` where every condition must hold. A student passes when the final mark is at least `PASS` **and** every test is at least 40. Fix it so it prints (for `60`, `70`, `80`):\n\n```\nTest 1: 60\nTest 2: 70\nTest 3: 80\nFinal: 75.0\nPassed: True\n```",
         requirements=["Fix every bug.", "Keep `PASS` and the bonus of 5."], constraints=TESTRULES, stdin="60\n70\n80\n",
         starter='PASS = 50\na = int(input("Test 1: "))\nb = int(input("Test 2: "))\nc = int(input("Test 3: "))\naverage = a + b + c / 3\nbonus = 0\nbonus =+ 5\nfinal = average + bonus\nprint("Final:", round(final, 1))\nprint("Passed:", final >= PASS or a >= 40 and b >= 40 and c >= 40)\n',
         solution='PASS = 50\na = int(input("Test 1: "))\nb = int(input("Test 2: "))\nc = int(input("Test 3: "))\naverage = (a + b + c) / 3\nbonus = 0\nbonus += 5\nfinal = average + bonus\nprint("Final:", round(final, 1))\nprint("Passed:", final >= PASS and a >= 40 and b >= 40 and c >= 40)',
         out="Test 1: 60\nTest 2: 70\nTest 3: 80\nFinal: 75.0\nPassed: True", sample_lines=2,
         tests=[T("one low test fails", "run_program('90\\n90\\n30\\n')", "Test 1: 90\nTest 2: 90\nTest 3: 30\nFinal: 75.0\nPassed: False", hidden=True),
                T("low final fails", "run_program('40\\n40\\n40\\n')", "Test 1: 40\nTest 2: 40\nTest 3: 40\nFinal: 45.0\nPassed: False", hidden=True),
                T("uses +=", "'+=' in _SOURCE and '=+' not in _SOURCE", True, hidden=True)],
         hints=["Bracket the sum before dividing.", "Every condition must hold: use and."]),
]

PROJECT = project(
    "Calculator",
    "Build a two-number calculator that shows every arithmetic operator at work, then compares and checks the numbers. It brings together everything from Module 4: arithmetic, assignment, comparison, logical, identity and membership operators, and operator precedence, including a short-circuit trick so that dividing by zero never crashes.",
    objectives=[
        "Apply all seven arithmetic operators to typed numbers.",
        "Compare numbers and combine checks with logical operators.",
        "Use short-circuit evaluation to avoid dividing by zero.",
        "Lay out a clear report with a constant width.",
    ],
    requirements=[
        "Starts with a docstring and has at least three comments.",
        "A constant `WIDTH = 30` used for every border.",
        "Asks for two numbers with `float()`, using the prompts shown below.",
        "Prints one line per operator in the form `a op b = result`, and `a ** 2` for the power line.",
        "When the second number is 0, the `/`, `//` and `%` lines show `None` instead of crashing. Use `safe = b != 0 or None`, then `safe and a / b`: if b is 0, `safe` is `None` and the division never runs.",
        "Prints whether the numbers are equal, whether the first is bigger, whether both are positive and whether both are whole numbers (`.is_integer()`).",
        "The output matches the expected output exactly, for any input.",
    ],
    features=[
        "Two questions.",
        "A bordered title.",
        "Seven calculation lines.",
        "A divider, then four checks.",
        "Safe division by zero.",
    ],
    steps=[
        "Create `calculator.py`: a docstring, then `WIDTH = 30`.",
        "Ask for the two numbers with `float(input(...))`.",
        "Make the borders: `\"=\" * WIDTH` and `\"-\" * WIDTH`.",
        "Work out `safe = b != 0 or None` (precedence: the comparison runs before `or`).",
        "Print the seven calculation lines, using `safe and ...` for the three divisions.",
        "Print the four checks with `==`, `>`, `and` and `.is_integer()`.",
        "Test with the sample input, then with a 0 and with negative and decimal numbers.",
    ],
    expected=D('''
        First number: 17
        Second number: 5
        ==============================
        Calculator
        ==============================
        17.0 + 5.0 = 22.0
        17.0 - 5.0 = 12.0
        17.0 * 5.0 = 85.0
        17.0 / 5.0 = 3.4
        17.0 // 5.0 = 3.0
        17.0 % 5.0 = 2.0
        17.0 ** 2 = 289.0
        ------------------------------
        Equal: False
        First is bigger: True
        Both positive: True
        Whole numbers: True
        ==============================
    ''').rstrip("\n"),
    testing=[
        "Run with `17` and `5` and compare every line with the expected output.",
        "Try `7.5` and `0`: the three division lines must show `None`, and nothing may crash.",
        "Try `-3` and `2`: check `//` and `%` with a negative number.",
        "Submit: sample tests check the first lines and the line count; hidden tests run your program with other answers and check its structure.",
    ],
    assessment=[
        "Correct output for the sample input (40%).",
        "Correct output for other inputs, including 0 and negatives (25%).",
        "Operators, short-circuiting and checks used as required (20%).",
        "Docstring, comments, the constant and clean layout (15%).",
        "Pass mark: all tests pass.",
    ],
    constraints=["Use only what Modules 1 to 4 taught (no `if`)."],
    stdin="17\n5\n",
    starter='"""calculator.py: a two-number calculator."""\n\n# Constants\nWIDTH = 30\n\n# Your code here\n',
    solution='"""calculator.py: a two-number calculator."""\n\n# Constants\nWIDTH = 30\n\n# Questions\na = float(input("First number: "))\nb = float(input("Second number: "))\n\n# None when b is 0, so "safe and ..." skips the division\nsafe = b != 0 or None\nborder = "=" * WIDTH\n\n# Calculations\nprint(border)\nprint("Calculator")\nprint(border)\nprint(a, "+", b, "=", a + b)\nprint(a, "-", b, "=", a - b)\nprint(a, "*", b, "=", a * b)\nprint(a, "/", b, "=", safe and a / b)\nprint(a, "//", b, "=", safe and a // b)\nprint(a, "%", b, "=", safe and a % b)\nprint(a, "** 2 =", a ** 2)\nprint("-" * WIDTH)\n\n# Checks\nprint("Equal:", a == b)\nprint("First is bigger:", a > b)\nprint("Both positive:", a > 0 and b > 0)\nprint("Whole numbers:", a.is_integer() and b.is_integer())\nprint(border)',
    tests=[T("works when dividing by zero", "run_program('7.5\\n0\\n')",
             "First number: 7.5\nSecond number: 0\n==============================\nCalculator\n==============================\n7.5 + 0.0 = 7.5\n7.5 - 0.0 = 7.5\n7.5 * 0.0 = 0.0\n7.5 / 0.0 = None\n7.5 // 0.0 = None\n7.5 % 0.0 = None\n7.5 ** 2 = 56.25\n------------------------------\nEqual: False\nFirst is bigger: True\nBoth positive: False\nWhole numbers: False\n==============================", hidden=True),
           T("works with a negative", "run_program('-3\\n2\\n').split(chr(10))[5:]",
             ["-3.0 + 2.0 = -1.0", "-3.0 - 2.0 = -5.0", "-3.0 * 2.0 = -6.0", "-3.0 / 2.0 = -1.5", "-3.0 // 2.0 = -2.0", "-3.0 % 2.0 = 1.0", "-3.0 ** 2 = 9.0",
              "------------------------------", "Equal: False", "First is bigger: False", "Both positive: False", "Whole numbers: True", "=============================="], hidden=True),
           T("starts with a docstring", "isinstance(_tree().body[0], __import__('ast').Expr) and isinstance(_tree().body[0].value.value, str)", True, hidden=True),
           T("three comments", "_comments() >= 3", True, hidden=True),
           T("uses WIDTH", "'WIDTH' in _assigned() and not _quoted('=====')", True, hidden=True),
           T("no if statements", "_has('If')", False, hidden=True)],
    hints=["safe = b != 0 or None", "print(a, \"/\", b, \"=\", safe and a / b)", "a.is_integer() and b.is_integer()"],
)

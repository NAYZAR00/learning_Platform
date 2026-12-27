"""Module 03 assessments: the exam pool, the practical programming test and the module project.

Each exam attempt draws EXAM_SIZE questions from EXAM, spread across the
lessons; `lesson` says which lesson a question tests (for weak-topic reports)."""
from lib import *

EXAM_SIZE = 20

def q(lesson, question):
    question["lesson"] = lesson
    return question

EXAM = [
    # ---- Lesson 1: Integer
    q(1, output('''
        print(17 // 5, 17 % 5)
    ''', ["3 2", "3.4 2", "2 3"], 0, "17 // 5 is 3 (whole times) and 17 % 5 is the remainder 2.",
        whys={1: "// gives a whole number.", 2: "The quotient comes first."}, topic="Floor division and remainder")),
    q(1, output('''
        print(10 / 2)
    ''', ["5.0", "5", "5.00"], 0, "/ always gives a float, even when it divides exactly.",
        whys={1: "/ never gives an int.", 2: "Python prints 5.0, without extra zeros."}, topic="Division gives a float")),
    q(1, choice("Which is a valid int literal for one million?", ["1_000_000", "1,000,000", "1 000 000", "1.000.000"], 0,
        "Underscores may separate digits; Python ignores them.",
        whys={1: "Commas make a tuple of three numbers.", 2: "Spaces between digits are a SyntaxError.", 3: "Points make it a float (or a SyntaxError)."}, topic="Underscores in numbers")),
    q(1, blanks("Complete the code so it prints `0xff`.", '''
        print(___(255))
    ''', ["hex", "bin", "oct", "int"], ["hex"], "hex() shows a number in base 16.", expect="0xff", topic="Number bases")),
    q(1, error('''
        boxes = 10
        print(boxes / 0)
    ''', 1, "Dividing by zero raises ZeroDivisionError.", raises="ZeroDivisionError", topic="Division gives a float")),
    # ---- Lesson 2: Float
    q(2, output('''
        print(0.1 + 0.2 == 0.3)
    ''', ["False", "True", "0.3"], 0, "0.1 + 0.2 is 0.30000000000000004, so it isn't exactly 0.3.",
        whys={1: "Floats are stored in binary and can't hold 0.1 exactly.", 2: "== gives a boolean."}, topic="Floating-point precision")),
    q(2, output('''
        print(round(3.14159, 2))
    ''', ["3.14", "3.1", "3"], 0, "round(x, 2) keeps two decimals.",
        whys={1: "The 2 means two decimals.", 2: "With a second argument, round() keeps decimals."}, topic="Rounding")),
    q(2, choice("What's the safe way to check that two floats are equal?", ["math.isclose(a, b)", "a == b", "a is b", "int(a) == int(b)"], 0,
        "isclose() allows for tiny rounding errors.",
        whys={1: "Rounding errors can make == fail.", 2: "is compares objects, not values.", 3: "That throws the decimals away."}, topic="Comparing floats")),
    q(2, blanks("Complete the code so it prints `5`.", '''
        import math
        print(math.___(4.2))
    ''', ["ceil", "floor", "trunc", "fabs"], ["ceil"], "ceil() rounds up to the next whole number.", expect="5", topic="Rounding")),
    q(2, arrange("Arrange the lines so the program prints `2`.", ["import math", "x = 2.7", "print(math.floor(x))"],
        "Import first, then store the value, then round it down.", expect="2", topic="Rounding")),
    # ---- Lesson 3: String
    q(3, output('''
        s = "Python"
        print(s[0], s[-1], len(s))
    ''', ["P n 6", "P n 5", "y n 6"], 0, "Index 0 is the first character, -1 the last; there are 6 characters.",
        whys={1: "Python has 6 letters.", 2: "Indexes start at 0."}, topic="Indexes")),
    q(3, output('''
        print("ab" * 3 + "!")
    ''', ["ababab!", "ab3!", "ab!ab!ab!"], 0, "* repeats the text first, then + adds the !.",
        whys={1: "* repeats text; it doesn't join the number.", 2: "* happens before +."}, topic="Joining and repeating")),
    q(3, error('''
        word = "cat"
        word[0] = "b"
    ''', 1, "Strings are immutable: you can't change a character.", raises="TypeError", topic="Immutability")),
    q(3, choice("Which expression is `True`?", ['"py" in "python"', '"Py" in "python"', '"python" in "py"', '"p" in "PYTHON"'], 0,
        "\"py\" appears at the start of \"python\".",
        whys={1: "in is case-sensitive.", 2: "The longer text can't be inside the shorter one.", 3: "in is case-sensitive."}, topic="Joining and repeating")),
    q(3, blanks("Complete the code so it prints `A`.", '''
        print(___(65))
    ''', ["chr", "ord", "str", "hex"], ["chr"], "chr() turns a code number into its character.", expect="A", topic="Characters and codes")),
    # ---- Lesson 4: Boolean
    q(4, output('''
        print(5 > 3 and 2 > 4, not False)
    ''', ["False True", "True True", "False False"], 0, "and needs both sides true; not flips False to True.",
        whys={1: "2 > 4 is False, so the and is False.", 2: "not False is True."}, topic="and, or, not")),
    q(4, output('''
        print(True + True + False)
    ''', ["2", "TrueTrueFalse", "True"], 0, "True counts as 1 and False as 0.",
        whys={1: "Booleans are numbers, not text.", 2: "+ adds them as numbers."}, topic="True is 1")),
    q(4, choice("Which value is truthy?", ['"0"', "0", '""', "None"], 0,
        "Any non-empty string is truthy, even \"0\".",
        whys={1: "Zero is falsy.", 2: "The empty string is falsy.", 3: "None is falsy."}, topic="Truthiness")),
    q(4, blanks("Complete the code so it prints `False`: 25 isn't a teenage age.", '''
        age = 25
        print(age >= 13 ___ age <= 19)
    ''', ["and", "or", "is", "in"], ["and"], "Both conditions must be true, so use and.", expect="False", topic="and, or, not")),
    q(4, arrange("Arrange the lines so the program prints `True`.", ["x = 7", "is_odd = x % 2 == 1", "print(is_odd)"],
        "Store the number, compare, then print.", expect="True", topic="Comparisons")),
    # ---- Lesson 5: None
    q(5, output('''
        x = None
        print(x is None, bool(x))
    ''', ["True False", "True True", "False False"], 0, "x is None; None is falsy.",
        whys={1: "None is falsy.", 2: "x really is None."}, topic="Testing with is")),
    q(5, output('''
        r = print("hi")
        print(r)
    ''', ["hi\nNone", "hi\nhi", "None"], 0, "print() shows hi and returns None.",
        whys={1: "print() returns None, not the text.", 2: "The first print still shows hi."}, topic="Where None comes from")),
    q(5, error('''
        total = None
        total = total + 1
    ''', 1, "None can't be added to a number.", raises="TypeError", topic="Where None comes from")),
    q(5, choice("What's the recommended way to test whether `x` is None?", ["x is None", "x == None", "x = None", "not x"], 0,
        "There's only one None, so test with is.",
        whys={1: "It usually works but isn't recommended.", 2: "= assigns; it doesn't test.", 3: "not x is also True for 0 and \"\"."}, topic="Testing with is")),
    q(5, blanks("Complete the code so it prints `Guest`.", '''
        name = "" ___ "Guest"
        print(name)
    ''', ["or", "and", "is", "in"], ["or"], "\"\" is falsy, so or picks \"Guest\".", expect="Guest", topic="Defaults with or")),
    # ---- Lesson 6: Type checking
    q(6, output('''
        print(isinstance(True, int))
    ''', ["True", "False", "bool"], 0, "bool is a subtype of int, and isinstance accepts subtypes.",
        whys={1: "isinstance accepts subtypes such as bool.", 2: "isinstance returns a boolean."}, topic="The bool surprise")),
    q(6, output('''
        print(type("3.0").__name__)
    ''', ["str", "float", "<class 'str'>"], 0, "The quotes make it a string.",
        whys={1: "Quotes make it text, whatever is inside.", 2: "__name__ gives just the name."}, topic="type()")),
    q(6, choice("Which check is True for both `2` and `2.5`?", ["isinstance(x, (int, float))", "type(x) == float", "isinstance(x, int)", "x.isdigit()"], 0,
        "A tuple of types accepts any of them.",
        whys={1: "2 is an int.", 2: "2.5 is a float.", 3: "isdigit() is a string method."}, topic="isinstance()")),
    q(6, error('''
        price = 5
        print(isinstance(price, "int"))
    ''', 1, "The type must be given without quotes.", raises="TypeError", topic="isinstance()")),
    q(6, blanks("Complete the code so it prints `True`.", '''
        print("2024".___())
    ''', ["isdigit", "isalpha", "isspace", "upper"], ["isdigit"], "isdigit() is True when every character is a digit.", expect="True", topic="Checking text before converting")),
    # ---- Lesson 7: Type conversion
    q(7, output('''
        print(3 + 2.0)
    ''', ["5.0", "5", "32.0"], 0, "The int becomes a float, so the result is a float.",
        whys={1: "Mixing with a float gives a float.", 2: "These are numbers, not text."}, topic="The number ladder")),
    q(7, output('''
        print("3" == 3, 3 == 3.0)
    ''', ["False True", "True True", "False False"], 0, "Text never equals a number; ints and floats compare by value.",
        whys={1: "\"3\" is a string.", 2: "3 and 3.0 have the same value."}, topic="Comparisons across types")),
    q(7, error('''
        age = 20
        print("Age: " + age)
    ''', 1, "Python won't join text and an int automatically.", raises="TypeError", topic="Why text and numbers don't mix")),
    q(7, choice("Which conversion does Python do automatically?", ["int to float in `1 + 0.5`", "str to int in `\"1\" + 2`", "float to int in `7 / 2`", "int to str in `\"a\" + 1`"], 0,
        "Number types widen automatically.",
        whys={1: "Text never converts automatically: TypeError.", 2: "Python never converts down to int.", 3: "Numbers never become text automatically."}, topic="Implicit and explicit")),
    q(7, output('''
        a = input("a: ")
        b = input("b: ")
        print(a + b)
    ''', ["a: 2\nb: 3\n23", "a: 2\nb: 3\n5", "An error"], 0, "input() gives text, so + joins.",
        whys={1: "Nothing converted the text to numbers.", 2: "Joining two strings is allowed."}, prompt="The user types `2`, then `3`. What does the screen show?", topic="Why text and numbers don't mix", stdin="2\n3\n")),
    # ---- Lesson 8: Type casting
    q(8, output('''
        print(int(7.9), round(7.9))
    ''', ["7 8", "8 8", "7 7"], 0, "int() truncates; round() rounds.",
        whys={1: "int() doesn't round.", 2: "round(7.9) is 8."}, topic="int()")),
    q(8, output('''
        print(bool("False"))
    ''', ["True", "False", "An error"], 0, "Any non-empty text is truthy, even \"False\".",
        whys={1: "bool() looks at emptiness, not meaning.", 2: "bool() works on any value."}, topic="bool()")),
    q(8, error('''
        text = "4.5"
        n = int(text)
    ''', 1, "int() can't read decimal text.", raises="ValueError", topic="int()")),
    q(8, blanks("Complete the code so it prints `255`.", '''
        print(int("ff", ___))
    ''', ["16", "2", "10", "8"], ["16"], "ff is hexadecimal: base 16.", expect="255", topic="int()")),
    q(8, arrange("Arrange the lines so the program prints `24`.", ['text = "12"', "n = int(text)", "print(n * 2)"],
        "Store the text, cast it, then calculate.", expect="24", topic="int()")),
]

TESTRULES = ["Use only what Modules 1 to 3 taught: `print()`, `input()`, variables, constants, maths, strings and indexes, comparisons, `and`/`or`/`not`, `None`, `type()`, `isinstance()`, `int()`, `float()`, `str()`, `bool()`, `round()` and the `math` module.",
             "The prompts must match exactly, including the space after the colon.",
             "Your program is tested with other typed answers too."]

TEST = [
    task("advanced", "Better buy", "Compare two packs of the same food. Ask for each pack's price (decimal) and weight in grams (whole number). Print the price per 100 g of each, rounded to 2 decimals, and whether B is cheaper per gram (compare the unrounded values):\n\n```\nPrice A: 2.40\nGrams A: 500\nPrice B: 3.10\nGrams B: 750\nA per 100 g: 0.48\nB per 100 g: 0.41\nB is cheaper: True\n```",
         requirements=["Cast prices with `float()` and grams with `int()`.", "Round only for display."], constraints=TESTRULES, starter="", stdin="2.40\n500\n3.10\n750\n",
         solution='price_a = float(input("Price A: "))\ngrams_a = int(input("Grams A: "))\nprice_b = float(input("Price B: "))\ngrams_b = int(input("Grams B: "))\na = price_a / grams_a * 100\nb = price_b / grams_b * 100\nprint("A per 100 g:", round(a, 2))\nprint("B per 100 g:", round(b, 2))\nprint("B is cheaper:", b < a)',
         out="Price A: 2.40\nGrams A: 500\nPrice B: 3.10\nGrams B: 750\nA per 100 g: 0.48\nB per 100 g: 0.41\nB is cheaper: True", sample_lines=2,
         tests=[T("works when A is cheaper", "run_program('1\\n100\\n5\\n250\\n')", "Price A: 1\nGrams A: 100\nPrice B: 5\nGrams B: 250\nA per 100 g: 1.0\nB per 100 g: 2.0\nB is cheaper: False", hidden=True)],
         hints=["price_a / grams_a * 100", "Compare the unrounded values with <."]),
    task("advanced", "Stopwatch", "Ask for a number of seconds (whole number). Print it as hours, minutes and seconds (use `//` and `%`), as decimal hours rounded to 2 places, and as whole minutes:\n\n```\nSeconds: 3725\nTime: 1 h 2 min 5 s\nHours (decimal): 1.03\nWhole minutes: 62\n```",
         requirements=["Use `//` and `%`.", "Decimal hours come from `/`."], constraints=TESTRULES, starter="", stdin="3725\n",
         solution='seconds = int(input("Seconds: "))\nhours = seconds // 3600\nminutes = seconds % 3600 // 60\nsecs = seconds % 60\nprint("Time:", hours, "h", minutes, "min", secs, "s")\nprint("Hours (decimal):", round(seconds / 3600, 2))\nprint("Whole minutes:", seconds // 60)',
         out="Seconds: 3725\nTime: 1 h 2 min 5 s\nHours (decimal): 1.03\nWhole minutes: 62", sample_lines=2,
         tests=[T("works for 59", "run_program('59\\n')", "Seconds: 59\nTime: 0 h 0 min 59 s\nHours (decimal): 0.02\nWhole minutes: 0", hidden=True),
                T("works for 7200", "run_program('7200\\n')", "Seconds: 7200\nTime: 2 h 0 min 0 s\nHours (decimal): 2.0\nWhole minutes: 120", hidden=True)],
         hints=["seconds // 3600 gives whole hours.", "seconds % 3600 // 60 gives the minutes left."]),
    task("advanced", "Repair the bill splitter", "This program has four type bugs: a bill cast with `int()` (so `45.5` crashes), a number of people never cast, a yes/no answer turned into a boolean with `bool()` (so `no` counts as yes), and a float joined to text with `+`. Fix them so it prints (for `60`, `4`, `yes`):\n\n```\nBill: 60\nPeople: 4\nAdd tip? (yes/no) yes\nEach pays: 16.5\n```",
         requirements=["Fix every bug.", "Keep `+` in the last line.", "Don't use `bool()`."], constraints=TESTRULES, stdin="60\n4\nyes\n",
         starter='TIP_RATE = 0.1\nbill = int(input("Bill: "))\npeople = input("People: ")\ntip = bool(input("Add tip? (yes/no) "))\ntotal = bill + bill * TIP_RATE * tip\nprint("Each pays: " + round(total / people, 2))\n',
         solution='TIP_RATE = 0.1\nbill = float(input("Bill: "))\npeople = int(input("People: "))\ntip = input("Add tip? (yes/no) ").strip() == "yes"\ntotal = bill + bill * TIP_RATE * tip\nprint("Each pays: " + str(round(total / people, 2)))',
         out="Bill: 60\nPeople: 4\nAdd tip? (yes/no) yes\nEach pays: 16.5", sample_lines=2,
         tests=[T("works for 45.5, 2, no", "run_program('45.5\\n2\\nno\\n')", "Bill: 45.5\nPeople: 2\nAdd tip? (yes/no) no\nEach pays: 22.75", hidden=True),
                T("no bool()", "_calls('bool')", 0, hidden=True), T("uses str()", "_calls('str') >= 1", True, hidden=True)],
         hints=["Read each error message: fix one bug, run again.", "Compare the answer with \"yes\" instead of using bool()."]),
]

PROJECT = project(
    "Pet check-in card",
    "Build the check-in program for a pet clinic. It asks about a pet, converts every answer to the right type, and prints a card that shows the values, unit conversions and the types it used. It brings together everything from Module 3: integers, floats, strings, booleans, None, type checking and type casting.",
    objectives=[
        "Read input and cast each answer to the right type.",
        "Turn a yes/no answer into a real boolean and an optional answer into `None`.",
        "Convert between units with int and float maths.",
        "Report types with `type().__name__` and `isinstance()`.",
    ],
    requirements=[
        "Starts with a docstring and has at least three comments.",
        "Constants `CARD_WIDTH = 30`, `MONTHS_PER_YEAR = 12` and `GRAMS_PER_KG = 1000`.",
        "Asks for the pet's name, age in years (float), weight in kg (float), whether it is vaccinated (yes/no) and a microchip number (optional), with the prompts shown below.",
        "Vaccinated is `True` only when the answer (ignoring spaces) is `yes`; don't use `bool()` on the text.",
        "An empty microchip answer is stored as `None` (use `or None`).",
        "Age in months and weight in grams are rounded whole numbers.",
        "Borders are built from `CARD_WIDTH` with `*`.",
        "The output matches the expected output exactly, for any input.",
    ],
    features=[
        "Five questions with clear prompts.",
        "A bordered card with a title.",
        "Age in years and months; weight in kg and grams.",
        "Vaccinated as a boolean.",
        "The microchip number or None, and whether there is one.",
        "The type of the stored weight.",
    ],
    steps=[
        "Create `checkin.py`: a docstring, then the three constants.",
        "Ask the five questions; cast the age and weight with `float()`.",
        "Make `vaccinated` a boolean by comparing the stripped answer with `\"yes\"`.",
        "Store the microchip with `input(...) or None`.",
        "Calculate `months = round(age * MONTHS_PER_YEAR)` and `grams = round(weight * GRAMS_PER_KG)`.",
        "Print the card line by line, using `is not None` and `type(weight).__name__`.",
        "Run it with the sample input, then with other answers (including an empty microchip).",
    ],
    expected=D('''
        Pet name: Bella
        Age (years): 3.5
        Weight (kg): 12.25
        Vaccinated (yes/no): yes
        Microchip (leave empty if none): 985112
        ==============================
        Pet check-in card
        ==============================
        Name: Bella
        Age: 3.5 years (42 months)
        Weight: 12.25 kg (12250 g)
        Vaccinated: True
        Microchip: 985112
        Has microchip: True
        Weight type: float
        ==============================
    ''').rstrip("\n"),
    testing=[
        "Run with the typed input `Bella`, `3.5`, `12.25`, `yes`, `985112` and compare every line with the expected output.",
        "Try a pet with no microchip (press Enter at that question): the card must show `Microchip: None` and `Has microchip: False`.",
        "Answer `no` to vaccinated and check it shows `False`.",
        "Submit: sample tests check the first lines and the line count; hidden tests run your program with other answers and check its structure.",
    ],
    assessment=[
        "Correct output for the sample input (40%).",
        "Correct output for other inputs, including None and False (25%).",
        "Correct casting, booleans and None handling (20%).",
        "Docstring, comments, constants and clean layout (15%).",
        "Pass mark: all tests pass.",
    ],
    constraints=["Use only what Modules 1 to 3 taught."],
    stdin="Bella\n3.5\n12.25\nyes\n985112\n",
    starter='"""checkin.py: the pet clinic check-in card."""\n\n# Constants\nCARD_WIDTH = 30\nMONTHS_PER_YEAR = 12\nGRAMS_PER_KG = 1000\n\n# Your code here\n',
    solution='"""checkin.py: the pet clinic check-in card."""\n\n# Constants\nCARD_WIDTH = 30\nMONTHS_PER_YEAR = 12\nGRAMS_PER_KG = 1000\n\n# Questions, cast to the right types\nname = input("Pet name: ")\nage = float(input("Age (years): "))\nweight = float(input("Weight (kg): "))\nvaccinated = input("Vaccinated (yes/no): ").strip() == "yes"\nmicrochip = input("Microchip (leave empty if none): ") or None\n\n# Conversions\nmonths = round(age * MONTHS_PER_YEAR)\ngrams = round(weight * GRAMS_PER_KG)\nborder = "=" * CARD_WIDTH\n\n# The card\nprint(border)\nprint("Pet check-in card")\nprint(border)\nprint("Name:", name)\nprint("Age:", age, "years (" + str(months), "months)")\nprint("Weight:", weight, "kg (" + str(grams), "g)")\nprint("Vaccinated:", vaccinated)\nprint("Microchip:", microchip)\nprint("Has microchip:", microchip is not None)\nprint("Weight type:", type(weight).__name__)\nprint(border)',
    out=None,
    out_src=None,
    tests=[T("works with no microchip", "run_program('Max\\n10\\n30.5\\nno\\n\\n')",
             "Pet name: Max\nAge (years): 10\nWeight (kg): 30.5\nVaccinated (yes/no): no\nMicrochip (leave empty if none): \n==============================\nPet check-in card\n==============================\nName: Max\nAge: 10.0 years (120 months)\nWeight: 30.5 kg (30500 g)\nVaccinated: False\nMicrochip: None\nHas microchip: False\nWeight type: float\n==============================", hidden=True),
           T("works for a kitten", "run_program('Mia\\n0.25\\n1.8\\n yes \\n77\\n').split(chr(10))[9:14]",
             ["Age: 0.25 years (3 months)", "Weight: 1.8 kg (1800 g)", "Vaccinated: True", "Microchip: 77", "Has microchip: True"], hidden=True),
           T("starts with a docstring", "isinstance(_tree().body[0], __import__('ast').Expr) and isinstance(_tree().body[0].value.value, str)", True, hidden=True),
           T("three comments", "_comments() >= 3", True, hidden=True),
           T("three constants", "{'CARD_WIDTH', 'MONTHS_PER_YEAR', 'GRAMS_PER_KG'} <= set(_assigned())", True, hidden=True),
           T("no bool() on text", "_calls('bool')", 0, hidden=True),
           T("uses None", "'None' in _SOURCE", True, hidden=True),
           T("borders by repetition", "_quoted('=====')", False, hidden=True)],
    hints=["vaccinated = input(...).strip() == \"yes\"", "microchip = input(...) or None",
           "print(\"Age:\", age, \"years (\" + str(months), \"months)\")"],
)

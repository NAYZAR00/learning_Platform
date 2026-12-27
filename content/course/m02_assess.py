"""Module 02 assessments: the exam pool, the practical programming test and the module project.

Each exam attempt draws EXAM_SIZE questions from EXAM, spread across the
lessons; `lesson` says which lesson a question tests (for weak-topic reports)."""
from lib import *

EXAM_SIZE = 20

def q(lesson, question):
    question["lesson"] = lesson
    return question

EXAM = [
    # ---- Lesson 1: Python syntax
    q(1, choice("What happens when a file has a `SyntaxError` on line 5?", ["Nothing runs, not even lines 1 to 4", "Lines 1 to 4 run, then it stops", "Python skips line 5", "Python fixes it automatically"], 0,
        "Python checks the whole file's syntax before running any of it.",
        whys={1: "That's what happens with runtime errors, not syntax errors.", 2: "Python never skips broken lines.", 3: "Python reports errors; it doesn't fix them."}, topic="Reading a SyntaxError")),
    q(1, output('''
        if 5 > 1:
            print("yes")
        print("end")
    ''', ["yes\nend", "end", "yes"], 0, "5 > 1 is true, so the block runs; the last line always runs.",
        whys={1: "5 > 1 is true, so the block runs.", 2: "The unindented line runs after the block."}, topic="Indentation")),
    q(1, error('''
        print("a")
        print("b")
           print("c")
    ''', 2, "Line 3 is indented for no reason: IndentationError.", raises="IndentationError", topic="Indentation")),
    q(1, blanks("Complete the code so it prints `False`: `score` is not a keyword.", '''
        import keyword
        print(keyword.___("score"))
    ''', ["iskeyword", "kwlist", "isidentifier", "softkwlist"], ["iskeyword"], "keyword.iskeyword() answers True or False.", expect="False", topic="Keywords")),
    q(1, arrange("Arrange the lines so the program prints `60`.", ["total = (10 + 20", "         + 30)", "print(total)"],
        "The bracket stays open across two lines, then the total is printed.", expect="60", topic="Long lines")),
    # ---- Lesson 2: Comments
    q(2, output('''
        # print("one")
        print("two")  # print("three")
    ''', ["two", "one\ntwo", "two\nthree"], 0, "Everything after # is ignored, on both lines.",
        whys={1: "Line 1 is a comment.", 2: "The second print() is inside a comment."}, topic="Commenting out code")),
    q(2, output('''
        print("Order #7")
    ''', ["Order #7", "Order", "Order #"], 0, "A # inside quotes is part of the text.",
        whys={1: "The # is inside the quotes, so it isn't a comment.", 2: "The whole text is printed, including 7."}, topic="# inside strings")),
    q(2, choice("Which is the best inline comment for `print(price * 1.2)`?", ["`# add 20% VAT`", "`# multiply price by 1.2`", "`# print`", "`# code`"], 0,
        "It explains why, which the code can't say.",
        whys={1: "That repeats the code.", 2: "It says nothing useful.", 3: "It says nothing useful."}, topic="Good comments")),
    q(2, error('''
        # Area calculator
        print(4 * 5)
        // print the perimeter
        print(2 * (4 + 5))
    ''', 2, "`//` isn't a comment in Python: SyntaxError.", raises="SyntaxError", topic="Writing comments")),
    q(2, blanks("Complete the code so it prints the file's own docstring, `demo.py: a demo.`", '''
        """demo.py: a demo."""
        print(___)
    ''', ["__doc__", "doc", '"doc"', "__name__"], ["__doc__"], "Python stores the docstring in __doc__.", expect="demo.py: a demo.", topic="Docstrings")),
    # ---- Lesson 3: Variables
    q(3, output('''
        a = 10
        b = a
        a = a + 5
        print(a, b)
    ''', ["15 10", "15 15", "10 10"], 0, "b took a's value (10) before a changed.",
        whys={1: "b doesn't follow a when a is reassigned.", 2: "a became 15."}, topic="Names refer to values")),
    q(3, output('''
        total = 0
        total += 4
        total *= 3
        print(total)
    ''', ["12", "7", "4"], 0, "0 + 4 = 4, then 4 × 3 = 12.",
        whys={1: "*= multiplies; it doesn't add.", 2: "total *= 3 changes it again."}, topic="Updating a value")),
    q(3, error('''
        price = 4
        print(price * qty)
        qty = 3
    ''', 1, "Line 2 uses qty before it's created: NameError.", raises="NameError", topic="NameError")),
    q(3, choice("What does `print(type(2.5))` show?", ["<class 'float'>", "<class 'int'>", "<class 'str'>", "2.5"], 0,
        "Numbers with a decimal point are floats.",
        whys={1: "int is for whole numbers.", 2: "2.5 has no quotes, so it isn't text.", 3: "type() shows the kind of value, not the value."}, topic="Dynamic typing")),
    q(3, arrange("Arrange the lines so the program prints `Total: 13.5`.", ["price = 4.5", "quantity = 3", "total = price * quantity", 'print("Total:", total)'],
        "Create the inputs, calculate, then print.", expect="Total: 13.5", topic="Calculating with variables")),
    # ---- Lesson 4: Variable naming rules
    q(4, choice("Which name is **invalid**?", ["my-score", "my_score", "myScore2", "_score"], 0,
        "A hyphen is read as minus.",
        whys={1: "Underscores are allowed.", 2: "Valid (but not Python style).", 3: "Names can start with an underscore."}, topic="Naming rules")),
    q(4, output('''
        print("total2".isidentifier(), "2total".isidentifier())
    ''', ["True False", "False True", "True True"], 0, "Digits are allowed, but not first.",
        whys={1: "total2 is valid; 2total starts with a digit.", 2: "2total starts with a digit."}, topic="Checking names")),
    q(4, error('''
        name = "Ana"
        for = 3
        print(name)
    ''', 1, "`for` is a keyword and can't be a name: SyntaxError.", raises="SyntaxError", topic="Keywords")),
    q(4, choice("Why should you avoid naming a variable `sum`?", ["It hides the built-in sum() function", "It's a keyword", "It's too short", "Names can't contain the letter u"], 0,
        "Assigning to sum shadows the built-in function.",
        whys={1: "sum isn't a keyword; that's why Python lets you do it.", 2: "Length isn't the problem.", 3: "Any letters are allowed."}, topic="Shadowing built-ins")),
    q(4, blanks("Complete the name in Python's style so it prints `Ana`.", '''
        first___name = "Ana"
        print(first_name)
    ''', ["_", "-", "", "."], ["_"], "snake_case joins words with underscores.", expect="Ana", topic="Naming style")),
    # ---- Lesson 5: Constants
    q(5, choice("What does Python do if you reassign `MAX_SIZE`?", ["It changes the value without any error", "It raises a ConstantError", "It ignores the new value", "It raises a SyntaxError"], 0,
        "Capital letters are a convention; Python doesn't enforce them.",
        whys={1: "There's no such error in Python.", 2: "The new value is stored.", 3: "The syntax is valid."}, topic="A convention, not a lock")),
    q(5, output('''
        HOURS_PER_DAY = 24
        days = 2
        print(days * HOURS_PER_DAY)
    ''', ["48", "26", "HOURS_PER_DAY"], 0, "2 × 24 = 48.",
        whys={1: "It multiplies, not adds.", 2: "The constant's value is used, not its name."}, topic="Using constants")),
    q(5, output('''
        import math
        print(round(math.e, 2))
    ''', ["2.72", "2.71", "3.14"], 0, "math.e is 2.71828…, which rounds to 2.72.",
        whys={1: "round() rounds the 8 up.", 2: "That's pi, not e."}, topic="math constants")),
    q(5, error('''
        VAT_RATE = 0.2
        price = 50
        print(price * vat_rate)
    ''', 2, "vat_rate (lower case) is a different name that doesn't exist: NameError.", raises="NameError", topic="Using constants")),
    q(5, arrange("Arrange the lines in the conventional order so the program prints `12.57`.", ["import math", "RADIUS = 2", "print(round(math.pi * RADIUS ** 2, 2))"],
        "Imports first, then constants, then the code.", expect="12.57", topic="Where to put constants")),
    # ---- Lesson 6: Multiple assignment
    q(6, output('''
        x, y, z = 1, 2, 3
        x, z = z, x
        print(x, y, z)
    ''', ["3 2 1", "1 2 3", "3 2 3"], 0, "x and z swap; y doesn't change.",
        whys={1: "The second line swaps x and z.", 2: "The swap evaluates both values first."}, topic="Swapping")),
    q(6, output('''
        h, m = divmod(135, 60)
        print(h, m)
    ''', ["2 15", "15 2", "2.25"], 0, "135 // 60 is 2 and 135 % 60 is 15.",
        whys={1: "The quotient comes first.", 2: "divmod gives whole-number division and a remainder."}, topic="Unpacking results")),
    q(6, error('''
        a, b, c = 1, 2
        print(a)
        print(b)
    ''', 0, "Three names but two values: ValueError: not enough values to unpack.", raises="ValueError", topic="Counts")),
    q(6, output('''
        a = b = 3
        a += 1
        print(a, b)
    ''', ["4 3", "4 4", "3 3"], 0, "a moves to 4; b still refers to 3.",
        whys={1: "Changing a doesn't change b.", 2: "a += 1 changed a."}, topic="Chained assignment")),
    q(6, blanks("Complete the code so it prints `[2, 3]`.", '''
        first, ___rest = 1, 2, 3
        print(rest)
    ''', ["*", "&", "+", "_"], ["*"], "A starred name collects the extra values into a list.", expect="[2, 3]", topic="Counts")),
    # ---- Lesson 7: print()
    q(7, output('''
        print("a", "b", sep="")
        print("c", end="!")
    ''', ["ab\nc!", "a b\nc!", "ab c!"], 0, "sep=\"\" joins a and b; end=\"!\" ends the second line with !.",
        whys={1: "sep=\"\" removes the space.", 2: "The first print still ends with a new line."}, topic="sep and end")),
    q(7, output('''
        n = 3
        print("n" + str(n * 2))
    ''', ["n6", "n 6", "n33"], 0, "str(6) is \"6\", joined with no space.",
        whys={1: "+ adds no space.", 2: "n * 2 is calculated before str()."}, topic="Commas or +")),
    q(7, error('''
        lives = 3
        print("Lives: " + lives)
        print("Go!")
    ''', 1, "Text + number with +: TypeError.", raises="TypeError", topic="Commas or +")),
    q(7, choice("What value does `print()` give back?", ["None", "The text it printed", "True", "0"], 0,
        "print() shows values and returns None.",
        whys={1: "It shows the text but doesn't return it.", 2: "It doesn't report success.", 3: "It returns None, not a number."}, topic="print() returns None")),
    q(7, blanks("Complete the code so it prints `2026-12-17`.", '''
        y, m, d = 2026, 12, 17
        print(y, m, d, ___="-")
    ''', ["sep", "end", "join", "split"], ["sep"], "sep goes between the values.", expect="2026-12-17", topic="sep and end")),
    # ---- Lesson 8: input()
    q(8, output('''
        city = input("City: ")
        print("I love", city)
    ''', ["City: Rome\nI love Rome", "I love Rome", "City:\nI love Rome"], 0, "The typed answer appears after the prompt, then the message.",
        whys={1: "The prompt is shown too.", 2: "The answer appears on the prompt's line."}, prompt="The user types `Rome`. What does the screen show?", topic="Asking and storing", stdin="Rome\n")),
    q(8, output('''
        x = input("x: ")
        print(x * 3)
    ''', ["x: 2\n222", "x: 2\n6", "An error"], 0, "x is the text \"2\", and text × 3 repeats it.",
        whys={1: "x wasn't converted, so it's text.", 2: "Text can be repeated with *."}, prompt="The user types `2`. What does the screen show?", topic="Text, not numbers", stdin="2\n")),
    q(8, output('''
        a = float(input("a: "))
        b = int(input("b: "))
        print(a * b)
    ''', ["a: 1.5\nb: 4\n6.0", "a: 1.5\nb: 4\n6", "a: 1.5\nb: 4\n1.51.51.51.5"], 0, "1.5 × 4 = 6.0: a float times an int is a float.",
        whys={1: "Multiplying by a float gives a float: 6.0.", 2: "Both were converted to numbers."}, prompt="The user types `1.5` and then `4`. What does the screen show?", topic="int() or float()", stdin="1.5\n4\n")),
    q(8, error('''
        answer = "7.5"
        number = int(answer)
        print(number + 1)
    ''', 1, "int() can't convert \"7.5\": ValueError. Use float().", raises="ValueError", topic="int() or float()")),
    q(8, choice("The user types `10`. What does `type(input())` give?", ["<class 'str'>", "<class 'int'>", "<class 'float'>", "<class 'bool'>"], 0,
        "input() always returns text.",
        whys={1: "You'd need int() to get a number.", 2: "You'd need float().", 3: "input() never returns True or False."}, topic="Text, not numbers")),
]

TESTRULES = ["Use only what Modules 1 and 2 taught: `print()`, `input()`, `int()`, `float()`, `str()`, variables, constants, multiple assignment, `divmod()`, `round()`, maths and comments.",
             "Your programs are tested with other typed answers too.",
             "Hints and Pip are switched off during the test."]

TEST = [
    task("advanced", "Order with VAT", "Ask for an item, its price (decimal) and a quantity (whole number). Using the constant `VAT_RATE = 0.2`, print the order summary, rounding money to 2 decimals:\n\n```\nItem: lamp\nPrice: 24.5\nQuantity: 2\n2 x lamp\nSubtotal: 49.0\nVAT: 9.8\nTotal: 58.8\n```",
         requirements=["The constant `VAT_RATE`.", "Three inputs with the right conversions.", "Round money to 2 decimals."], constraints=TESTRULES, starter="", stdin="lamp\n24.5\n2\n",
         solution='VAT_RATE = 0.2\nitem = input("Item: ")\nprice = float(input("Price: "))\nquantity = int(input("Quantity: "))\nsubtotal = round(price * quantity, 2)\nvat = round(subtotal * VAT_RATE, 2)\nprint(quantity, "x", item)\nprint("Subtotal:", subtotal)\nprint("VAT:", vat)\nprint("Total:", round(subtotal + vat, 2))',
         out="Item: lamp\nPrice: 24.5\nQuantity: 2\n2 x lamp\nSubtotal: 49.0\nVAT: 9.8\nTotal: 58.8", sample_lines=2,
         tests=[T("works for 3 mugs at 7.99", "run_program('mug\\n7.99\\n3\\n')", "Item: mug\nPrice: 7.99\nQuantity: 3\n3 x mug\nSubtotal: 23.97\nVAT: 4.79\nTotal: 28.76", hidden=True),
                T("uses VAT_RATE", "'VAT_RATE' in _assigned()", True, hidden=True)],
         hints=["Convert the price with float() and the quantity with int().", "vat = round(subtotal * VAT_RATE, 2)"]),
    task("advanced", "Travel time", "Ask for a distance in km and an average speed in km/h (both whole numbers). Work out the travel time in whole minutes with `round(distance / speed * 60)`, then split it into hours and minutes with `divmod()`:\n\n```\nDistance (km): 150\nSpeed (km/h): 60\nTravel time: 2 h 30 min\n```",
         requirements=["Two `int()` inputs.", "Use `divmod()` with multiple assignment."], constraints=TESTRULES, starter="", stdin="150\n60\n",
         solution='distance = int(input("Distance (km): "))\nspeed = int(input("Speed (km/h): "))\nminutes_total = round(distance / speed * 60)\nhours, minutes = divmod(minutes_total, 60)\nprint("Travel time:", hours, "h", minutes, "min")',
         out="Distance (km): 150\nSpeed (km/h): 60\nTravel time: 2 h 30 min", sample_lines=2,
         tests=[T("works for 45 km at 90 km/h", "run_program('45\\n90\\n')", "Distance (km): 45\nSpeed (km/h): 90\nTravel time: 0 h 30 min", hidden=True),
                T("works for 500 km at 80 km/h", "run_program('500\\n80\\n')", "Distance (km): 500\nSpeed (km/h): 80\nTravel time: 6 h 15 min", hidden=True),
                T("uses divmod", "_calls('divmod')", 1, hidden=True)],
         hints=["round(distance / speed * 60) gives the minutes.", "hours, minutes = divmod(minutes_total, 60)"]),
    task("advanced", "Repair the greeter", "This program has four bugs: a missing space in a prompt, an unconverted input, a misspelt variable and a constant that is changed. Fix them so it prints (for the typed input `Ana` and `16`):\n\n```\nName: Ana\nAge: 16\nHi Ana!\nYou can vote in 2 years.\n```",
         requirements=["Fix every bug.", "`VOTING_AGE` stays 18 and is assigned once."], constraints=TESTRULES, stdin="Ana\n16\n",
         starter='VOTING_AGE = 18\nname = input("Name: ")\nage = input("Age:")\nVOTING_AGE = 16\nprint("Hi " + nam + "!")\nprint("You can vote in", VOTING_AGE - age, "years.")\n',
         solution='VOTING_AGE = 18\nname = input("Name: ")\nage = int(input("Age: "))\nprint("Hi " + name + "!")\nprint("You can vote in", VOTING_AGE - age, "years.")',
         out="Name: Ana\nAge: 16\nHi Ana!\nYou can vote in 2 years.", sample_lines=2,
         tests=[T("works for Bo, 13", "run_program('Bo\\n13\\n')", "Name: Bo\nAge: 13\nHi Bo!\nYou can vote in 5 years.", hidden=True),
                T("VOTING_AGE assigned once", "_assigned().count('VOTING_AGE')", 1, hidden=True)],
         hints=["Read each error message: fix one bug, run again.", "input() gives text: convert the age."]),
]

PROJECT = project(
    "Student sign-up card",
    "Build the sign-up program for a coding club. It asks a new member a few questions, then prints a neat membership card with calculated details. It brings together everything from Module 2: clean syntax, comments, variables with good names, constants, multiple assignment, `print()` layout and `input()` with conversions.",
    objectives=[
        "Write an interactive program that reads and converts user input.",
        "Organise values with constants, clear variable names and multiple assignment.",
        "Lay out output precisely with `print()`, `sep`, `+` and repetition.",
        "Test a program with several different inputs.",
    ],
    requirements=[
        "Starts with a docstring and has at least three comments.",
        "Constants `CLUB_NAME = \"Py Club\"`, `CURRENT_YEAR = 2026`, `CARD_WIDTH = 30` and `FEE_PER_MONTH = 4.5`.",
        "Asks for the name, the birth year (int) and the months to sign up for (int), with the prompts shown below.",
        "Calculates the age this year and the total fee (rounded to 2 decimals).",
        "Splits the months into years and months with `divmod()` and multiple assignment.",
        "Borders are built from `CARD_WIDTH` with `*`; nothing in them is typed by hand.",
        "The output matches the expected output exactly, for any input.",
    ],
    features=[
        "Three questions with clear prompts.",
        "A bordered card headed with the club name.",
        "The member's name and age.",
        "The membership length in years and months.",
        "The total fee.",
        "A welcome line using the member's name.",
    ],
    steps=[
        "Create `signup.py`: a docstring, then the four constants.",
        "Ask the three questions; convert the birth year and months with `int()`.",
        "Calculate `age = CURRENT_YEAR - birth_year` and the fee with `round(months * FEE_PER_MONTH, 2)`.",
        "Use `years, extra_months = divmod(months, 12)`.",
        "Make the border: `border = \"=\" * CARD_WIDTH`.",
        "Print the card line by line; use `sep=\"\"` or `+` where there must be no space.",
        "Run it with the sample input, then with other answers, and compare with the expected output.",
    ],
    expected=D('''
        Name: Ana
        Birth year: 2010
        Months: 15
        ==============================
        Py Club membership card
        ==============================
        Member: Ana (16)
        Length: 1 year(s) 3 month(s)
        Fee: 67.5
        ==============================
        Welcome to Py Club, Ana!
    ''').rstrip("\n"),
    testing=[
        "Run with the typed input `Ana`, `2010`, `15` and compare every line with the expected output.",
        "Try other answers, such as `Bo`, `1999`, `24`: the card must change to match.",
        "Change `CARD_WIDTH` to 20 and check every border follows (then change it back).",
        "Submit: sample tests check the first lines and the line count; hidden tests run your program with other answers and check its structure.",
    ],
    assessment=[
        "Correct output for the sample input (40%).",
        "Correct output for other inputs (25%).",
        "Constants, names and multiple assignment used as required (20%).",
        "Docstring, comments and clean layout (15%).",
        "Pass mark: all tests pass.",
    ],
    constraints=["Use only what Modules 1 and 2 taught."],
    stdin="Ana\n2010\n15\n",
    starter='"""signup.py: the coding club sign-up card."""\n\n# Constants\nCLUB_NAME = "Py Club"\nCURRENT_YEAR = 2026\nCARD_WIDTH = 30\nFEE_PER_MONTH = 4.5\n\n# Your code here\n',
    solution='"""signup.py: the coding club sign-up card."""\n\n# Constants\nCLUB_NAME = "Py Club"\nCURRENT_YEAR = 2026\nCARD_WIDTH = 30\nFEE_PER_MONTH = 4.5\n\n# Questions\nname = input("Name: ")\nbirth_year = int(input("Birth year: "))\nmonths = int(input("Months: "))\n\n# Calculations\nage = CURRENT_YEAR - birth_year\nfee = round(months * FEE_PER_MONTH, 2)\nyears, extra_months = divmod(months, 12)\nborder = "=" * CARD_WIDTH\n\n# The card\nprint(border)\nprint(CLUB_NAME, "membership card")\nprint(border)\nprint("Member: ", name, " (", age, ")", sep="")\nprint("Length:", years, "year(s)", extra_months, "month(s)")\nprint("Fee:", fee)\nprint(border)\nprint("Welcome to " + CLUB_NAME + ", " + name + "!")',
    out=None,
    out_src=None,
    tests=[T("works for Bo, 1999, 24", "run_program('Bo\\n1999\\n24\\n')",
             "Name: Bo\nBirth year: 1999\nMonths: 24\n==============================\nPy Club membership card\n==============================\nMember: Bo (27)\nLength: 2 year(s) 0 month(s)\nFee: 108.0\n==============================\nWelcome to Py Club, Bo!", hidden=True),
           T("works for Zoe, 2014, 5", "run_program('Zoe\\n2014\\n5\\n').split(chr(10))[6:9]", ["Member: Zoe (12)", "Length: 0 year(s) 5 month(s)", "Fee: 22.5"], hidden=True),
           T("starts with a docstring", "isinstance(_tree().body[0], __import__('ast').Expr) and isinstance(_tree().body[0].value.value, str)", True, hidden=True),
           T("three comments", "_comments() >= 3", True, hidden=True),
           T("four constants", "{'CLUB_NAME', 'CURRENT_YEAR', 'CARD_WIDTH', 'FEE_PER_MONTH'} <= set(_assigned())", True, hidden=True),
           T("uses divmod", "_calls('divmod')", 1, hidden=True),
           T("borders by repetition", "_quoted('=====')", False, hidden=True)],
    hints=["Convert the birth year and months with int().", "years, extra_months = divmod(months, 12)",
           "print(\"Member: \", name, \" (\", age, \")\", sep=\"\")"],
)

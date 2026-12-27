"""Module 03, lessons 7-8: Type conversion and Type casting."""
from lib import *

CONV = ["Use what you know so far: the five types, maths, comparisons, `type()`, `isinstance()`, `str()`, `int()`, `float()` and `bool()`.",
        "Spelling, spaces and capital letters in the output must match exactly."]
CAST = ["Use what you know so far plus `int()` (with a base), `float()`, `str()`, `bool()`, `round()` and `.strip()`.",
        "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]

L7 = lesson(
    title="Type conversion",
    minutes=40,
    objectives=[
        "Explain the difference between implicit (automatic) and explicit type conversion.",
        "Predict the result type when `bool`, `int` and `float` are mixed.",
        "Explain why Python never mixes text and numbers automatically.",
        "Recognise where Python converts to `bool` and to `str` for you.",
        "Read and fix `TypeError: unsupported operand type(s)` and `can only concatenate str`.",
    ],
    intro=P("""
        What's `3 + 0.5`? Python answers `3.5` without complaining, even though one value is an `int` and the other a `float`. What's `"3" + 5`? An error.

        Behind both answers is **type conversion**: changing a value from one type to another. Sometimes Python does it for you, automatically and safely. Sometimes it refuses, because guessing could give wrong results. This lesson explains exactly when each happens. The next lesson, type casting, covers converting values yourself.
    """),
    definition=P("""
        **Type conversion** means turning a value of one type into a value of another type.

        - **Implicit conversion** (also called *coercion*) is done automatically by Python, for example `int` → `float` in `3 + 0.5`.
        - **Explicit conversion** (also called **type casting**) is written by you, for example `int("42")`.
        - Python only converts implicitly when no information can be lost in a surprising way: between the number types `bool` → `int` → `float`.
        - Python is **strongly typed**: it never converts text to numbers, or numbers to text, on its own.
    """),
    why=P("""
        - **Predicting results.** Knowing that `int + float` gives a `float` tells you why `2 * 3.0` prints `6.0`.
        - **Avoiding errors.** Mixing text and numbers is the most common beginner `TypeError`.
        - **Understanding input.** Typed input is text and never becomes a number by itself.
        - **Clean output.** Knowing that `print()` converts values to text explains why commas work where `+` doesn't.
    """),
    how=P("""
        When an operator gets two **numbers** of different types, Python converts the "narrower" one to the "wider" one first:

        - `bool` → `int`: `True + 2` is `3`.
        - `int` → `float`: `3 + 0.5` is `3.5`.
        - (and `float` → `complex`, for complex numbers such as `2j`).

        The result has the wider type. `/` is special: it always gives a float, even for two ints.

        For **text and numbers**, Python doesn't guess. Should `"3" + 5` be `8` or `"35"`? Instead of choosing, it raises `TypeError`. You convert explicitly: `int("3") + 5` or `"3" + str(5)`.

        Two places convert automatically in a different way: `print()` turns every value into text with `str()`, and conditions (`if`, `while`, `and`, `or`, `not`) look at a value's **truthiness**, like `bool()` would.
    """),
    syntax=dict(
        code=D('''
            print(3 + 0.5)         # 3.5   int -> float
            print(True + 2)        # 3     bool -> int
            print(4 * 2.0)         # 8.0   int -> float
            print(6 / 3)           # 2.0   / always gives a float

            print(2 == 2.0)        # True  compared as numbers
            print(not "")          # True  "" is treated as False

            # print("3" + 5)       # TypeError: text and numbers never mix
            print("3" + str(5))    # 35    explicit conversion to text
            print(int("3") + 5)    # 8     explicit conversion to a number
        '''),
        notes=[
            "Number types widen: bool → int → float.",
            "The result takes the widest type in the operation.",
            "Text never converts to or from numbers automatically.",
            "`print()` converts each value to text; conditions use truthiness.",
        ],
    ),
    explanation=[
        dict(heading="Implicit and explicit", body=P("""
            *Implicit* means "without being asked". When you write `1 + 2.5`, you didn't ask Python to turn 1 into 1.0, but it did, because that's the only sensible way to add them.

            *Explicit* means you asked: `float(1)`. Explicit conversion is the topic of the next lesson.
        """)),
        dict(heading="The number ladder", body=P("""
            Think of the number types as a ladder: `bool` < `int` < `float` < `complex`. In a mixed operation, the lower value climbs to the higher type:

            - `True + 1` → `int` 2
            - `1 + 1.0` → `float` 2.0
            - `True + 1.5` → `float` 2.5

            Climbing never loses information for normal values. Python won't climb **down** on its own: a float never silently becomes an int.
        """)),
        dict(heading="Why text and numbers don't mix", body=P("""
            Some languages (like JavaScript) convert automatically: `"3" + 5` is `"35"` there, but `"3" * 5` is `15`. That inconsistency causes many bugs, so Python refuses:

            - `"3" + 5` → `TypeError: can only concatenate str (not "int") to str`
            - `5 + "3"` → `TypeError: unsupported operand type(s) for +: 'int' and 'str'`

            One exception that isn't a conversion: `"ab" * 3` is allowed, because repeating text a whole number of times is well defined.
        """)),
        dict(heading="Comparisons across types", body=P("""
            Numbers of different types compare by value: `2 == 2.0` is `True` and `True == 1` is `True`.

            Text and numbers are never equal: `"2" == 2` is `False` (no error). Ordering them is an error: `"2" < 3` raises `TypeError`.
        """)),
        dict(heading="Automatic str and bool", body=P("""
            `print(4, 2.5, True)` works because `print()` calls `str()` on each value. But `+` doesn't: `"Age: " + 30` fails.

            In conditions, Python checks truthiness: `not 0` is `True`, `"" or "default"` is `"default"`. The value isn't changed; Python just treats it as true or false.
        """)),
    ],
    examples=[
        example("int and float mix", '''
            price = 3
            tax = 0.5
            total = price + tax
            print(total, type(total).__name__)
        ''', "3.5 float", [
            "An int.",
            "A float.",
            "Python turns 3 into 3.0 before adding.",
            "The result is a float.",
        ]),
        example("Booleans become numbers", '''
            print(True + True)
            print(True * 2.5)
            print(False + 7)
        ''', "2\n2.5\n7", [
            "True becomes 1: 1 + 1.",
            "True becomes 1, then 1 climbs to float: 2.5.",
            "False becomes 0.",
        ]),
        example("Text and numbers don't mix", '''
            age = 30
            print("Age:", age)
            print("Age: " + str(age))
        ''', "Age: 30\nAge: 30", [
            "An int.",
            "print() converts each value to text itself.",
            "With +, we must convert explicitly; \"Age: \" + age would be a TypeError.",
        ]),
        example("Comparing across types", '''
            print(2 == 2.0)
            print("2" == 2)
            print(True == 1)
        ''', "True\nFalse\nTrue", [
            "Numbers compare by value.",
            "Text is never equal to a number (no error, just False).",
            "True has the value 1.",
        ]),
        example("Why input needs converting", '''
            a = input("First: ")
            b = input("Second: ")
            print(a + b)
            print(int(a) + int(b))
        ''', "First: 4\nSecond: 5\n45\n9", [
            "Typed 4: the string \"4\".",
            "Typed 5: the string \"5\".",
            "Two strings join: \"45\". No automatic conversion.",
            "Converting explicitly gives 9.",
        ], stdin="4\n5\n"),
    ],
    applications=[
        dict(title="Calculations", body="Mixed int and float maths in prices, averages and measurements works without extra code thanks to implicit conversion."),
        dict(title="Counting with conditions", body="Adding booleans counts how many conditions are true, using bool → int conversion."),
        dict(title="Reading files and forms", body="Data from files, web forms and APIs arrives as text and must be converted explicitly before maths."),
        dict(title="Debugging", body="Most `TypeError` messages name the two types involved, pointing straight at the missing conversion."),
    ],
    comparison=dict(
        title="What Python does with mixed types",
        intro="Implicit conversion happens only between number types.",
        columns=["Expression", "Result", "What happened"],
        rows=[
            ["`True + 1`", "`2`", "bool → int"],
            ["`1 + 2.0`", "`3.0`", "int → float"],
            ["`7 / 7`", "`1.0`", "`/` always gives a float"],
            ["`\"1\" + 2`", "TypeError", "No text ↔ number conversion"],
            ["`\"1\" == 1`", "`False`", "Different types, never equal"],
            ["`print(\"n\", 1)`", "`n 1`", "print() converts to text"],
        ],
    ),
    mistakes=[
        mistake("Adding text and a number", '''
            print("Score: " + 10)
        ''', '''
            print("Score: " + str(10))
        ''', "Python won't convert 10 to text by itself: TypeError. Use `str()` or a comma."),
        mistake("Expecting input to be a number", '''
            n = input("Number: ")
            print(n * 2)   # "77" for 7
        ''', '''
            n = int(input("Number: "))
            print(n * 2)   # 14
        ''', "Text times 2 is repeated text. Convert input explicitly."),
        mistake("Expecting a float to become an int", '''
            items = 10 / 2
            print("Items:", items)   # Items: 5.0
        ''', '''
            items = 10 // 2
            print("Items:", items)   # Items: 5
        ''', "Python converts up (int → float), never down. Use `//` or `int()` when you need an int."),
        mistake("Ordering text and numbers", '''
            print("10" < 5)
        ''', '''
            print(int("10") < 5)
        ''', "`<` between str and int is a TypeError. Convert first."),
    ],
    best=[
        "Let Python mix ints and floats; expect a float result.",
        "Convert text explicitly with `int()` or `float()` before doing maths.",
        "Use commas in `print()`, or `str()` with `+`.",
        "Read TypeError messages: they name the two types that didn't fit.",
        "Don't rely on bool → int arithmetic where it hurts readability.",
    ],
    summary=[
        "Type conversion changes a value's type; implicit is automatic, explicit is written by you.",
        "Number types widen automatically: bool → int → float.",
        "Text and numbers never convert automatically: TypeError.",
        "`print()` converts to text; conditions use truthiness.",
        "Different number types compare by value; text never equals a number.",
    ],
    quiz=[
        choice("What is **implicit** type conversion?", ["Conversion Python does automatically", "Conversion you write with int() or str()", "A conversion that loses data", "An error message"], 0,
               "Implicit conversion happens without being asked, like int → float in 1 + 0.5.",
               whys={1: "That's explicit conversion (casting).", 2: "Implicit conversion is designed not to lose data.", 3: "It's a behaviour, not an error."}, topic="Implicit and explicit"),
        output('''
            x = 4 + 1.0
            print(x, type(x).__name__)
        ''', ["5.0 float", "5 int", "5.0 int"], 0, "The int climbs to float, so the result is the float 5.0.",
            whys={1: "Mixing with a float gives a float.", 2: "5.0 is a float."}, topic="The number ladder"),
        output('''
            print(True + 0.5)
        ''', ["1.5", "True0.5", "0.5"], 0, "True becomes 1, then 1 becomes 1.0: 1.5.",
            whys={1: "Booleans are numbers, not text.", 2: "True counts as 1."}, topic="The number ladder"),
        output('''
            print("5" == 5, 5 == 5.0)
        ''', ["False True", "True True", "False False"], 0, "Text never equals a number; ints and floats compare by value.",
            whys={1: "A string is never equal to an int.", 2: "5 and 5.0 have the same value."}, topic="Comparisons across types"),
        output('''
            a = input("a: ")
            print(a * 3)
        ''', ["a: 2\n222", "a: 2\n6", "An error"], 0, "a is the text \"2\", and text * 3 repeats it.",
            whys={1: "input() isn't converted automatically.", 2: "Text times an int is allowed: it repeats."}, prompt="The user types `2`. What does the screen show?", topic="Why text and numbers don't mix", stdin="2\n"),
        error('''
            points = 40
            bonus = "10"
            print(points + bonus)
        ''', 2, "int + str: Python won't convert automatically: TypeError.", raises="TypeError", topic="Why text and numbers don't mix"),
        blanks("Complete the code so it prints `Total: 12`.", '''
            total = 12
            print("Total: " + ___(total))
        ''', ["str", "int", "float", "print"], ["str"], "Convert the number to text before joining with +.", expect="Total: 12", topic="Automatic str and bool"),
        match([["True + 1", "2 (bool to int)"], ["1 + 2.0", "3.0 (int to float)"], ['"1" + 2', "TypeError"], ['"1" == 1', "False"]],
              prompt="Match each expression to its result.", topic="The number ladder"),
        arrange("Arrange the lines so the program prints `7.5`.", ["whole = 5", "part = 2.5", "print(whole + part)"],
                "An int plus a float gives a float.", expect="7.5", topic="The number ladder"),
        write("Print the type name of `3 * 1.0`.", "float", '''
            print(type(3 * 1.0).__name__)
        ''', "type(3 * 1.0).__name__", topic="The number ladder"),
    ],
    tasks=[
        task("easy", "Result types", "Print the result and type name of `2 + 3`, `2 + 3.0` and `True + 3`, one per line:\n\n```\n5 int\n5.0 float\n4 int\n```",
             requirements=["Use `type(...).__name__`."], constraints=CONV, starter="",
             solution='print(2 + 3, type(2 + 3).__name__)\nprint(2 + 3.0, type(2 + 3.0).__name__)\nprint(True + 3, type(True + 3).__name__)', out="5 int\n5.0 float\n4 int",
             tests=[T("uses __name__", "_SOURCE.count('__name__')", 3, hidden=True)], hints=["type(2 + 3.0).__name__", "True counts as 1."]),
        task("easy", "Mixed shopping", "An item costs 4 (int) and a bag costs 0.25 (float). Print the total of 3 items and a bag, and its type name:\n\n```\n12.25\nfloat\n```",
             requirements=["Let Python mix the types."], constraints=CONV, starter="item = 4\nbag = 0.25\n",
             solution='item = 4\nbag = 0.25\ntotal = item * 3 + bag\nprint(total)\nprint(type(total).__name__)', out="12.25\nfloat",
             tests=[T("Python calculates", "_typed(12.25)", False, hidden=True)], hints=["item * 3 + bag", "type(total).__name__"]),
        task("easy", "Equal or not?", "Print `3 == 3.0`, `\"3\" == 3` and `True == 1`:\n\n```\nTrue\nFalse\nTrue\n```",
             requirements=["Three comparisons."], constraints=CONV, starter="",
             solution='print(3 == 3.0)\nprint("3" == 3)\nprint(True == 1)', out="True\nFalse\nTrue", hints=["Numbers compare by value.", "Text never equals a number."]),
        task("easy", "Join with str()", "With `level = 7`, print using `+` (convert the number yourself):\n\n```\nYou reached level 7\n```",
             requirements=["Use `+` and `str()`."], constraints=CONV, starter="level = 7\n",
             solution='level = 7\nprint("You reached level " + str(level))', out="You reached level 7",
             tests=[T("uses str", "_calls('str')", 1), T("uses +", "'+' in _SOURCE", True, hidden=True)], hints=["\"You reached level \" + str(level)", "Mind the space."]),
        task("easy", "Text times three", "Show that text isn't converted: with `t = \"4\"`, print `t * 3` and then `int(t) * 3`:\n\n```\n444\n12\n```",
             requirements=["Two lines."], constraints=CONV, starter='t = "4"\n',
             solution='t = "4"\nprint(t * 3)\nprint(int(t) * 3)', out="444\n12", hints=["t * 3 repeats the text.", "int(t) * 3 multiplies."]),
        task("intermediate", "Add two answers", "Ask for two numbers (they may be decimals). Print what you get by joining the raw text, then the real sum:\n\n```\nFirst: 1.5\nSecond: 2\nJoined: 1.52\nSum: 3.5\n```",
             requirements=["Convert with `float()` for the sum."], constraints=CONV + INP, starter="", stdin="1.5\n2\n",
             solution='a = input("First: ")\nb = input("Second: ")\nprint("Joined:", a + b)\nprint("Sum:", float(a) + float(b))', out="First: 1.5\nSecond: 2\nJoined: 1.52\nSum: 3.5", sample_lines=2,
             tests=[T("works for 10 and 20", "run_program('10\\n20\\n')", "First: 10\nSecond: 20\nJoined: 1020\nSum: 30.0", hidden=True)],
             hints=["a + b joins the text.", "float(a) + float(b)"]),
        task("intermediate", "Count with booleans", "With `temps = 18, 25, 31, 22` unpacked into four variables, print how many days were 20 or warmer by adding comparisons, and that count's type:\n\n```\nWarm days: 3\nint\n```",
             requirements=["Add four comparisons."], constraints=CONV, starter="",
             solution='a, b, c, d = 18, 25, 31, 22\nwarm = (a >= 20) + (b >= 20) + (c >= 20) + (d >= 20)\nprint("Warm days:", warm)\nprint(type(warm).__name__)', out="Warm days: 3\nint",
             tests=[T("Python counts", "_typed(3)", False, hidden=True)], hints=["(a >= 20) is True or False.", "True + True is an int."]),
        task("intermediate", "Division types", "Print `9 / 3`, `9 // 3` and `9.0 // 3`, each with its type name:\n\n```\n3.0 float\n3 int\n3.0 float\n```",
             requirements=["Use `type().__name__`."], constraints=CONV, starter="",
             solution='print(9 / 3, type(9 / 3).__name__)\nprint(9 // 3, type(9 // 3).__name__)\nprint(9.0 // 3, type(9.0 // 3).__name__)', out="3.0 float\n3 int\n3.0 float",
             hints=["/ always gives a float.", "// keeps the wider type of its operands."]),
        task("intermediate", "Truthy defaults", "Ask for a team name; an empty answer should become `\"Team Python\"`. Print the name and its truthiness before the default:\n\n```\nTeam name: Owls\nHad a name: True\nTeam: Owls\n```",
             requirements=["Use `bool()` and `or`."], constraints=CONV + INP, starter="", stdin="Owls\n",
             solution='answer = input("Team name: ")\nprint("Had a name:", bool(answer))\nprint("Team:", answer or "Team Python")', out="Team name: Owls\nHad a name: True\nTeam: Owls",
             tests=[T("works for an empty answer", "run_program('\\n')", "Team name: \nHad a name: False\nTeam: Team Python", hidden=True)], hints=["bool(answer)", "answer or \"Team Python\""]),
        task("intermediate", "Error messages", "Print the type names that the error `\"3\" + 5` would complain about: the left value's type and the right value's type, separated by ` and `:\n\n```\nstr and int\n```",
             requirements=["Use `type().__name__`; don't run the failing sum."], constraints=CONV, starter='left = "3"\nright = 5\n',
             solution='left = "3"\nright = 5\nprint(type(left).__name__, "and", type(right).__name__)', out="str and int",
             tests=[T("doesn't type the names", "_quoted('str') or _quoted('int')", False, hidden=True)], hints=["type(left).__name__", "print(..., \"and\", ...)"]),
        task("advanced", "Average of three", "Ask for three whole-number scores and print their average and its type. Notice that dividing ints gives a float:\n\n```\nScore 1: 8\nScore 2: 9\nScore 3: 10\nAverage: 9.0\nType: float\n```",
             requirements=["Convert with `int()`."], constraints=CONV + INP, starter="", stdin="8\n9\n10\n",
             solution='a = int(input("Score 1: "))\nb = int(input("Score 2: "))\nc = int(input("Score 3: "))\naverage = (a + b + c) / 3\nprint("Average:", average)\nprint("Type:", type(average).__name__)', out="Score 1: 8\nScore 2: 9\nScore 3: 10\nAverage: 9.0\nType: float", sample_lines=2,
             tests=[T("works for 7, 8, 8", "run_program('7\\n8\\n8\\n')", "Score 1: 7\nScore 2: 8\nScore 3: 8\nAverage: 7.666666666666667\nType: float", hidden=True)],
             hints=["(a + b + c) / 3", "/ always gives a float."]),
        task("advanced", "Widest type wins", "Print the type name of each expression: `True + True`, `True + 1`, `True + 1.0` and `1 + 1.0 + 1j` (`1j` is a complex number):\n\n```\nint\nint\nfloat\ncomplex\n```",
             requirements=["Four `type().__name__` lines."], constraints=CONV, starter="",
             solution='print(type(True + True).__name__)\nprint(type(True + 1).__name__)\nprint(type(True + 1.0).__name__)\nprint(type(1 + 1.0 + 1j).__name__)', out="int\nint\nfloat\ncomplex",
             hints=["bool → int → float → complex", "The result takes the widest type."]),
        task("advanced", "Price label", "Ask for a product and a price (decimal). Print one label built only with `+` and `str()`, then the same label with commas in `print()`:\n\n```\nProduct: tea\nPrice: 3.5\ntea costs 3.5\ntea costs 3.5\n```",
             requirements=["Line 1: `+` and `str()`.", "Line 2: commas."], constraints=CONV + INP, starter="", stdin="tea\n3.5\n",
             solution='product = input("Product: ")\nprice = float(input("Price: "))\nprint(product + " costs " + str(price))\nprint(product, "costs", price)', out="Product: tea\nPrice: 3.5\ntea costs 3.5\ntea costs 3.5", sample_lines=2,
             tests=[T("works for jam at 2", "run_program('jam\\n2\\n')", "Product: jam\nPrice: 2\njam costs 2.0\njam costs 2.0", hidden=True), T("uses str", "_calls('str') >= 1", True, hidden=True)],
             hints=["product + \" costs \" + str(price)", "print(product, \"costs\", price)"]),
        task("debugging", "Fix: int plus text", "This crashes with `TypeError`. Fix the last line (keep `+`) so it prints:\n\n```\nTotal: 15\n```",
             requirements=["Keep `+`."], constraints=CONV, starter='count = 15\nprint("Total: " + count)\n',
             solution='count = 15\nprint("Total: " + str(count))', out="Total: 15", hints=["Convert the number to text.", "str(count)"]),
        task("debugging", "Fix: joined instead of added", "This prints `5030` instead of `80`. Fix it:\n\n```\nMorning: 50\nEvening: 30\nTotal: 80\n```",
             requirements=["Keep the prompts."], constraints=CONV + INP, starter='a = input("Morning: ")\nb = input("Evening: ")\nprint("Total:", a + b)\n', stdin="50\n30\n",
             solution='a = int(input("Morning: "))\nb = int(input("Evening: "))\nprint("Total:", a + b)', out="Morning: 50\nEvening: 30\nTotal: 80", sample_lines=2,
             tests=[T("works for 1 and 2", "run_program('1\\n2\\n')", "Morning: 1\nEvening: 2\nTotal: 3", hidden=True)], hints=["input() gives text.", "Convert both with int()."]),
        task("real-world", "Step counter", "A fitness app adds a day's steps from three walks typed in as whole numbers, then works out kilometres with `STEP_LENGTH_M = 0.75` (a float). Print:\n\n```\nWalk 1: 2400\nWalk 2: 3100\nWalk 3: 1800\nSteps: 7300\nDistance: 5.475 km\nType of distance: float\n```",
             requirements=["Convert the inputs with `int()`.", "Distance = steps × STEP_LENGTH_M ÷ 1000."], constraints=CONV + INP, starter="STEP_LENGTH_M = 0.75\n", stdin="2400\n3100\n1800\n",
             solution='STEP_LENGTH_M = 0.75\na = int(input("Walk 1: "))\nb = int(input("Walk 2: "))\nc = int(input("Walk 3: "))\nsteps = a + b + c\ndistance = steps * STEP_LENGTH_M / 1000\nprint("Steps:", steps)\nprint("Distance:", distance, "km")\nprint("Type of distance:", type(distance).__name__)',
             out="Walk 1: 2400\nWalk 2: 3100\nWalk 3: 1800\nSteps: 7300\nDistance: 5.475 km\nType of distance: float", sample_lines=2,
             tests=[T("works for 1000 each", "run_program('1000\\n1000\\n1000\\n')", "Walk 1: 1000\nWalk 2: 1000\nWalk 3: 1000\nSteps: 3000\nDistance: 2.25 km\nType of distance: float", hidden=True)],
             hints=["steps = a + b + c", "steps * STEP_LENGTH_M / 1000"]),
    ],
    challenge=challenge("Easy", "Type detective",
        "Ask for two values. Print the result of joining them as text, then (converting both with `float()`) their sum, product and the sum's type name:\n\n```\nValue 1: 2\nValue 2: 0.5\nAs text: 20.5\nSum: 2.5\nProduct: 1.0\nSum type: float\n```",
        requirements=["Use `float()` for the maths.", "Use `type().__name__`."], constraints=CONV + INP, starter="", stdin="2\n0.5\n",
        solution='a = input("Value 1: ")\nb = input("Value 2: ")\nx, y = float(a), float(b)\nprint("As text:", a + b)\nprint("Sum:", x + y)\nprint("Product:", x * y)\nprint("Sum type:", type(x + y).__name__)',
        out="Value 1: 2\nValue 2: 0.5\nAs text: 20.5\nSum: 2.5\nProduct: 1.0\nSum type: float", sample_lines=2,
        tests=[T("works for 3 and 4", "run_program('3\\n4\\n')", "Value 1: 3\nValue 2: 4\nAs text: 34\nSum: 7.0\nProduct: 12.0\nSum type: float", hidden=True)],
        hints=["a + b joins the text.", "x, y = float(a), float(b)"]),
)

L8 = lesson(
    title="Type casting",
    minutes=50,
    objectives=[
        "Convert values explicitly with `int()`, `float()`, `str()` and `bool()`.",
        "Know which conversions can fail and why (`ValueError`).",
        "Convert text in other bases with `int(text, base)`.",
        "Choose between `int()`, `round()` and `//` when turning floats into ints.",
        "Clean typed input with `.strip()` and convert it safely.",
    ],
    intro=P("""
        In the last lesson Python converted values for you, but only between numbers. Everything else is up to you: turning typed text into a number, a number into text for a message, or any value into `True` or `False`.

        Doing it yourself is called **type casting**. It takes just four functions, but each has rules worth knowing: what they accept, what they reject, and what they quietly change.
    """),
    definition=P("""
        **Type casting** is explicitly converting a value to another type by calling the type as a function:

        - `int(x)`: a whole number. Accepts ints, floats (cuts off the decimals) and whole-number text such as `"42"` or `" -7 "`.
        - `float(x)`: a float. Accepts numbers and text such as `"3.5"`, `"1e3"`, `"inf"`.
        - `str(x)`: text. Accepts any value.
        - `bool(x)`: `True` or `False`, by truthiness. Accepts any value.

        Converting text that doesn't fit raises **`ValueError`**: `int("4.5")`, `int("ten")`, `float("")`.
    """),
    why=P("""
        - **Using input.** Every number a user types must be cast before you can calculate.
        - **Building messages.** `str()` lets you join numbers into text with `+`.
        - **Reading data.** Files, CSVs and web APIs deliver text that must be cast to numbers.
        - **Controlling precision.** Choosing between `int()`, `round()` and `//` decides how a float becomes whole.
    """),
    how=P("""
        Each type, called as a function, builds a **new** value of that type from the one you give. The original is unchanged.

        `int()` and `float()` read text carefully: surrounding spaces and a leading `+` or `-` are allowed, and underscores between digits too (`"1_000"`). Anything else raises `ValueError` with a message showing the text: `invalid literal for int() with base 10: '4.5'`.

        `int()` on a float **truncates**: it drops the fractional part, moving towards zero (`int(-2.9)` is `-2`). It never rounds.

        `int(text, base)` reads text in another base: `int("ff", 16)` is 255 and `int("1010", 2)` is 10.
    """),
    syntax=dict(
        code=D('''
            print(int("42") + 1)        # 43
            print(int(3.99))            # 3     truncates
            print(int(" -7 "))          # -7    spaces and sign are fine
            print(float("2.5") * 2)     # 5.0
            print(float(3))             # 3.0
            print(str(9.5) + "/10")     # 9.5/10
            print(bool(0), bool("0"))   # False True
            print(int("ff", 16))        # 255   text in base 16
            print(int(float("4.5")))    # 4     text -> float -> int
        '''),
        notes=[
            "Casting builds a new value; the original doesn't change.",
            "`int()` truncates floats; use `round()` to round.",
            "`int(\"4.5\")` fails: go through `float()` first.",
            "`bool()` of any non-empty string is `True`, even `\"False\"` and `\"0\"`.",
        ],
    ),
    explanation=[
        dict(heading="int()", body=P("""
            `int()` makes a whole number:

            - from a float: drops the decimals, towards zero: `int(7.9)` is 7, `int(-7.9)` is -7.
            - from text: the text must be a whole number, optionally with spaces and a sign: `int("  12 ")` is 12. `int("12.0")` and `int("")` raise `ValueError`.
            - from a bool: `int(True)` is 1.

            With a second argument it reads other bases: `int("777", 8)`, `int("1F", 16)`, `int("101", 2)`.
        """)),
        dict(heading="float()", body=P("""
            `float()` accepts ints (`float(2)` is `2.0`) and text in decimal or scientific form (`"3.14"`, `"-0.5"`, `"6.02e23"`). It also understands `"inf"`, `"-inf"` and `"nan"`. A comma decimal (`"3,5"`) raises `ValueError`.

            To turn text like `"4.5"` into an int, cast twice: `int(float("4.5"))`, or `round(float("4.5"))` to round.
        """)),
        dict(heading="str()", body=P("""
            `str()` works on every value: `str(42)` is `"42"`, `str(3.0)` is `"3.0"`, `str(True)` is `"True"`, `str(None)` is `"None"`. It's what `print()` uses behind the scenes.

            Casting to text and back doesn't always give the original type: `str(5)` → `"5"` → `int("5")` → `5` works, but `str(5.0)` → `"5.0"` → `int()` fails.
        """)),
        dict(heading="bool()", body=P("""
            `bool()` follows truthiness: `False` for `0`, `0.0`, `""`, `None` and empty collections; `True` for everything else.

            So `bool("False")` is `True`! To turn a typed yes/no into a boolean, compare instead: `answer == "yes"`.
        """)),
        dict(heading="Cleaning input before casting", body=P("""
            Users type extra spaces, and `int()` copes with those. But many other strings fail. Two habits help:

            - `.strip()` removes spaces at both ends (useful before comparing: `answer.strip() == "yes"`).
            - `.isdigit()` checks text before `int()` (from the type checking lesson).

            Module 10 adds `try`/`except` to catch a `ValueError` and ask again.
        """)),
    ],
    examples=[
        example("Text to numbers", '''
            count = int("12")
            price = float("2.50")
            print(count * price)
        ''', "30.0", [
            "The text \"12\" becomes the int 12.",
            "The text \"2.50\" becomes the float 2.5.",
            "Now they can be multiplied.",
        ]),
        example("int() truncates, round() rounds", '''
            x = 7.8
            print(int(x), round(x))
            print(int(-7.8), round(-7.8))
        ''', "7 8\n-7 -8", [
            "A float.",
            "int() drops the decimals; round() goes to the nearest.",
            "For negatives, int() moves towards zero.",
        ]),
        example("Numbers to text", '''
            score = 9.5
            label = "Score: " + str(score) + "/10"
            print(label)
            print(len(str(1000000)))
        ''', "Score: 9.5/10\n7", [
            "A float.",
            "str() makes text so + can join it.",
            "The finished label.",
            "Casting to text lets us count digits.",
        ]),
        example("bool() and the \"False\" trap", '''
            print(bool(1), bool(0))
            print(bool("False"), bool(""))
            print("yes" == "yes")
        ''', "True False\nTrue False\nTrue", [
            "Non-zero is True; zero is False.",
            "Any non-empty text is True, even \"False\".",
            "To read a yes/no answer, compare the text instead.",
        ]),
        example("Other bases and two-step casts", '''
            print(int("1010", 2))
            print(int("ff", 16))
            print(int(float("3.7")))
        ''', "10\n255\n3", [
            "Binary text to an int.",
            "Hexadecimal text to an int.",
            "int(\"3.7\") would fail, so cast to float first, then to int.",
        ]),
    ],
    applications=[
        dict(title="Reading CSV files", body="Every value in a CSV file is text; programs cast columns to int and float before analysing them."),
        dict(title="Web forms", body="Servers cast form fields such as quantities and dates and reject values that raise ValueError."),
        dict(title="Colour codes", body="Design tools cast hex text like `\"ff8800\"` with `int(text, 16)` to get colour values."),
        dict(title="Reports", body="Numbers are cast to text with `str()` to build file names, labels and messages."),
    ],
    comparison=dict(
        title="The four casting functions",
        intro="What each one accepts and gives.",
        columns=["Function", "Works on", "Example", "Fails on"],
        rows=[
            ["`int()`", "int, float, bool, whole-number text", "`int(\" 42 \")` → 42", "`\"4.5\"`, `\"ten\"`, `\"\"`"],
            ["`float()`", "int, float, bool, number text", "`float(\"1e3\")` → 1000.0", "`\"3,5\"`, `\"abc\"`, `\"\"`"],
            ["`str()`", "anything", "`str(2.0)` → `\"2.0\"`", "never fails"],
            ["`bool()`", "anything", "`bool(\"0\")` → True", "never fails"],
        ],
    ),
    mistakes=[
        mistake("int() on decimal text", '''
            n = int("4.5")
        ''', '''
            n = int(float("4.5"))
        ''', "`int()` only reads whole-number text: ValueError. Cast to float first (or keep it a float)."),
        mistake("bool() on yes/no text", '''
            agreed = bool("no")   # True!
        ''', '''
            agreed = "no" == "yes"   # False
        ''', "Any non-empty text is truthy. Compare the text to decide."),
        mistake("int() to round", '''
            print(int(2.99))   # 2
        ''', '''
            print(round(2.99))   # 3
        ''', "`int()` truncates. Use `round()` to round."),
        mistake("Casting without keeping the result", '''
            age = input("Age: ")
            int(age)
            print(age + 1)
        ''', '''
            age = int(input("Age: "))
            print(age + 1)
        ''', "Casting returns a new value; it doesn't change the variable. Assign the result."),
    ],
    best=[
        "Cast input as soon as you read it: `int(input(...))`.",
        "Use `float()` when decimals are possible, `int()` for whole counts.",
        "Use `round()` to round and `int()` only to truncate.",
        "Compare text for yes/no answers instead of using `bool()`.",
        "Check or clean text (`.isdigit()`, `.strip()`) before casting when input may be messy.",
    ],
    summary=[
        "Type casting is explicit conversion with `int()`, `float()`, `str()` and `bool()`.",
        "`int()` truncates floats and reads whole-number text; `int(text, base)` reads other bases.",
        "`float()` reads decimal and scientific text.",
        "`str()` and `bool()` work on any value; `bool(\"False\")` is True.",
        "Text that doesn't fit raises `ValueError`.",
    ],
    quiz=[
        output('''
            print(int(9.99), round(9.99))
        ''', ["9 10", "10 10", "9 9"], 0, "int() truncates; round() rounds.",
            whys={1: "int() doesn't round.", 2: "round(9.99) is 10."}, topic="int()"),
        output('''
            print(int(" 12 ") + 1)
        ''', ["13", "An error", " 12 1"], 0, "int() ignores spaces around the number.",
            whys={1: "Surrounding spaces are allowed.", 2: "int() makes a number, so + adds."}, topic="int()"),
        output('''
            print(bool("0"), bool(0))
        ''', ["True False", "False False", "True True"], 0, "\"0\" is non-empty text (truthy); 0 is zero (falsy).",
            whys={1: "Any non-empty string is True.", 2: "The number 0 is False."}, topic="bool()"),
        output('''
            print(int("11", 2))
        ''', ["3", "11", "2"], 0, "\"11\" in binary is 2 + 1 = 3.",
            whys={1: "The second argument says the text is binary.", 2: "11 in base 2 is 3."}, topic="int()"),
        choice("Which cast raises `ValueError`?", ['int("7.0")', 'float("7")', 'str(7.0)', 'int(7.9)'], 0,
               "int() only reads whole-number text.",
               whys={1: "float() reads \"7\" as 7.0.", 2: "str() never fails.", 3: "int() of a float truncates to 7."}, topic="int()"),
        error('''
            text = "3.5"
            n = int(text)
            print(n)
        ''', 1, "int() can't read decimal text: ValueError.", raises="ValueError", topic="int()"),
        blanks("Complete the code so it prints `4`.", '''
            print(int(___("4.8")))
        ''', ["float", "int", "str", "round"], ["float"], "Cast the text to a float first, then int() truncates.", expect="4", topic="float()"),
        match([['int("42")', "42"], ['float("1e2")', "100.0"], ["str(3.0)", '"3.0"'], ['bool("")', "False"]],
              prompt="Match each cast to its result.", topic="The four casting functions"),
        arrange("Arrange the lines so the program prints `Total: 7.5`.", ['a = "2.5"', 'b = "5"', 'print("Total:", float(a) + float(b))'],
                "Store the texts, then cast both to float and add.", expect="Total: 7.5", topic="float()"),
        write("Cast the text `\"256\"` to an int and print it divided by 2 with `//`.", "128", '''
            print(int("256") // 2)
        ''', "int(\"256\") // 2", topic="int()"),
    ],
    tasks=[
        task("easy", "Text to numbers", "Cast `\"15\"` to an int and `\"0.2\"` to a float, then print their product:\n\n```\n3.0\n```",
             requirements=["Use `int()` and `float()`."], constraints=CAST, starter='a = "15"\nb = "0.2"\n',
             solution='a = "15"\nb = "0.2"\nprint(int(a) * float(b))', out="3.0", tests=[T("casts both", "_calls('int') == 1 and _calls('float') == 1", True, hidden=True)],
             hints=["int(a)", "float(b)"]),
        task("easy", "Truncate or round", "With `x = 5.5`, print `int(x)`, `round(x)`, and with `y = 6.5`, `round(y)`:\n\n```\n5 6 6\n```",
             requirements=["One line."], constraints=CAST, starter="x = 5.5\ny = 6.5\n",
             solution='x = 5.5\ny = 6.5\nprint(int(x), round(x), round(y))', out="5 6 6", hints=["int() truncates.", "Halves round to the even number."]),
        task("easy", "Number into text", "With `points = 250`, build the text `\"250 points\"` with `str()` and `+`, then print it and its length:\n\n```\n250 points\n10\n```",
             requirements=["Use `str()`."], constraints=CAST, starter="points = 250\n",
             solution='points = 250\nlabel = str(points) + " points"\nprint(label)\nprint(len(label))', out="250 points\n10",
             tests=[T("uses str", "_calls('str')", 1)], hints=["str(points) + \" points\"", "len(label)"]),
        task("easy", "Truthiness table", "Print `bool()` of `1`, `0.0`, `\"False\"`, `\" \"` and `None` on one line:\n\n```\nTrue False True True False\n```",
             requirements=["Five `bool()` calls."], constraints=CAST, starter="",
             solution='print(bool(1), bool(0.0), bool("False"), bool(" "), bool(None))', out="True False True True False",
             tests=[T("five bool calls", "_calls('bool')", 5, hidden=True)], hints=["Non-empty text is True.", "A space is a character."]),
        task("easy", "Binary and hex text", "Cast `\"11111111\"` from binary and `\"7f\"` from hexadecimal to ints:\n\n```\n255\n127\n```",
             requirements=["Use `int(text, base)`."], constraints=CAST, starter="",
             solution='print(int("11111111", 2))\nprint(int("7f", 16))', out="255\n127", tests=[T("uses bases", "', 2)' in _SOURCE and ', 16)' in _SOURCE", True, hidden=True)],
             hints=["int(\"11111111\", 2)", "int(\"7f\", 16)"]),
        task("intermediate", "Price from text", "Ask for a price like `4.75` and print it rounded to a whole number and truncated:\n\n```\nPrice: 4.75\nRounded: 5\nTruncated: 4\n```",
             requirements=["Cast with `float()` first."], constraints=CAST + INP, starter="", stdin="4.75\n",
             solution='price = float(input("Price: "))\nprint("Rounded:", round(price))\nprint("Truncated:", int(price))', out="Price: 4.75\nRounded: 5\nTruncated: 4",
             tests=[T("works for 9.2", "run_program('9.2\\n')", "Price: 9.2\nRounded: 9\nTruncated: 9", hidden=True)], hints=["float(input(...))", "round() and int()"]),
        task("intermediate", "Yes or no", "Ask `Subscribe? (yes/no) ` and turn the answer into a real boolean by comparing (ignore spaces with `.strip()`):\n\n```\nSubscribe? (yes/no) yes\nSubscribed: True\n```",
             requirements=["Use `.strip()` and `==`.", "Don't use `bool()` on the text."], constraints=CAST + INP, starter="", stdin="yes\n",
             solution='answer = input("Subscribe? (yes/no) ")\nprint("Subscribed:", answer.strip() == "yes")', out="Subscribe? (yes/no) yes\nSubscribed: True",
             tests=[T("works for no", "run_program('no\\n')", "Subscribe? (yes/no) no\nSubscribed: False", hidden=True),
                    T("works for padded yes", "run_program('  yes \\n')", "Subscribe? (yes/no)   yes \nSubscribed: True", hidden=True), T("no bool()", "_calls('bool')", 0, hidden=True)],
             hints=["answer.strip() == \"yes\"", "bool(\"no\") would be True!"]),
        task("intermediate", "Whole number from decimal text", "Ask for a measurement such as `12.9` and print it as a whole number of centimetres, truncated, using a two-step cast:\n\n```\nLength (cm): 12.9\nWhole cm: 12\n```",
             requirements=["`int(float(...))`."], constraints=CAST + INP, starter="", stdin="12.9\n",
             solution='length = input("Length (cm): ")\nprint("Whole cm:", int(float(length)))', out="Length (cm): 12.9\nWhole cm: 12",
             tests=[T("works for 7", "run_program('7\\n')", "Length (cm): 7\nWhole cm: 7", hidden=True)], hints=["int(\"12.9\") would fail.", "int(float(length))"]),
        task("intermediate", "Count the digits", "Ask for a whole number and print how many digits it has by casting it to `int` and back to `str` (this drops leading zeros and spaces):\n\n```\nNumber: 00420\nAs a number: 420\nDigits: 3\n```",
             requirements=["Cast to `int`, then `str`."], constraints=CAST + INP, starter="", stdin="00420\n",
             solution='n = int(input("Number: "))\nprint("As a number:", n)\nprint("Digits:", len(str(n)))', out="Number: 00420\nAs a number: 420\nDigits: 3",
             tests=[T("works for 7", "run_program('7\\n')", "Number: 7\nAs a number: 7\nDigits: 1", hidden=True)], hints=["int() drops leading zeros.", "len(str(n))"]),
        task("intermediate", "Hex colour", "Ask for a hex colour such as `ff8800` and print its red, green and blue parts as ints. Take two characters at a time with indexes:\n\n```\nHex colour: ff8800\nRed: 255\nGreen: 136\nBlue: 0\n```",
             requirements=["Use `int(text, 16)`."], constraints=CAST + INP, starter="", stdin="ff8800\n",
             solution='colour = input("Hex colour: ")\nprint("Red:", int(colour[0] + colour[1], 16))\nprint("Green:", int(colour[2] + colour[3], 16))\nprint("Blue:", int(colour[4] + colour[5], 16))',
             out="Hex colour: ff8800\nRed: 255\nGreen: 136\nBlue: 0", sample_lines=2,
             tests=[T("works for 1e90ff", "run_program('1e90ff\\n')", "Hex colour: 1e90ff\nRed: 30\nGreen: 144\nBlue: 255", hidden=True)],
             hints=["colour[0] + colour[1] is the red part.", "int(..., 16)"]),
        task("advanced", "Round trip", "Show that casting doesn't always round-trip. With `x = 7`, print `int(str(x))`; with `y = 7.0`, print `str(y)` and `int(float(str(y)))`:\n\n```\n7\n7.0\n7\n```",
             requirements=["Three chains of casts."], constraints=CAST, starter="x = 7\ny = 7.0\n",
             solution='x = 7\ny = 7.0\nprint(int(str(x)))\nprint(str(y))\nprint(int(float(str(y))))', out="7\n7.0\n7",
             hints=["int(\"7.0\") would fail.", "Go through float() first."]),
        task("advanced", "Time from text", "Ask for a time as `HH:MM` and print the minutes since midnight. Cast the two-character parts with `int()`:\n\n```\nTime (HH:MM): 07:45\nMinutes since midnight: 465\n```",
             requirements=["Use indexes and `int()`."], constraints=CAST + INP, starter="", stdin="07:45\n",
             solution='time = input("Time (HH:MM): ")\nhours = int(time[0] + time[1])\nminutes = int(time[3] + time[4])\nprint("Minutes since midnight:", hours * 60 + minutes)', out="Time (HH:MM): 07:45\nMinutes since midnight: 465",
             tests=[T("works for 23:59", "run_program('23:59\\n')", "Time (HH:MM): 23:59\nMinutes since midnight: 1439", hidden=True), T("works for 00:00", "run_program('00:00\\n')", "Time (HH:MM): 00:00\nMinutes since midnight: 0", hidden=True)],
             hints=["time[0] + time[1] is the hours text.", "int(\"07\") is 7."]),
        task("advanced", "Grade from percentage", "Ask for a percentage (may have decimals). Print it rounded to a whole percent, and the number of whole stars out of 5 (truncate `percentage / 20`):\n\n```\nPercentage: 87.6\nRounded: 88%\nStars: 4\n```",
             requirements=["Use `float()`, `round()` and `int()`."], constraints=CAST + INP, starter="", stdin="87.6\n",
             solution='percentage = float(input("Percentage: "))\nprint("Rounded: ", round(percentage), "%", sep="")\nprint("Stars:", int(percentage / 20))', out="Percentage: 87.6\nRounded: 88%\nStars: 4",
             tests=[T("works for 100", "run_program('100\\n')", "Percentage: 100\nRounded: 100%\nStars: 5", hidden=True), T("works for 39.9", "run_program('39.9\\n')", "Percentage: 39.9\nRounded: 40%\nStars: 1", hidden=True)],
             hints=["round(percentage)", "int(percentage / 20)"]),
        task("debugging", "Fix: decimal text", "This crashes with `ValueError` for `2.5`. Fix it so decimals work:\n\n```\nHours: 2.5\nMinutes: 150.0\n```",
             requirements=["Keep the prompt."], constraints=CAST + INP, starter='hours = int(input("Hours: "))\nprint("Minutes:", hours * 60)\n', stdin="2.5\n",
             solution='hours = float(input("Hours: "))\nprint("Minutes:", hours * 60)', out="Hours: 2.5\nMinutes: 150.0",
             tests=[T("works for 1", "run_program('1\\n')", "Hours: 1\nMinutes: 60.0", hidden=True)], hints=["int() can't read \"2.5\".", "Use float()."]),
        task("debugging", "Fix: the lost cast", "This program casts but throws the result away, so it crashes. Fix it:\n\n```\nAge: 20\nIn ten years: 30\n```",
             requirements=["Keep the prompt."], constraints=CAST + INP, starter='age = input("Age: ")\nint(age)\nprint("In ten years:", age + 10)\n', stdin="20\n",
             solution='age = int(input("Age: "))\nprint("In ten years:", age + 10)', out="Age: 20\nIn ten years: 30",
             tests=[T("works for 5", "run_program('5\\n')", "Age: 5\nIn ten years: 15", hidden=True)], hints=["int(age) on its own line does nothing useful.", "Assign the result."]),
        task("real-world", "Receipt line parser", "A till reads lines like `3 x 2.40` (quantity, ` x `, unit price). Ask for a line, cast its parts and print the line total. The quantity is the first character and the price starts at index 4:\n\n```\nLine: 3 x 2.40\nQuantity: 3\nUnit price: 2.4\nLine total: 7.2\n```\n\n(Module 5's slicing makes this easier; here, build the price text from the characters at indexes 4 to 7.)",
             requirements=["Cast the quantity with `int()` and the price with `float()`.", "Round the total to 2 decimals."], constraints=CAST + INP, starter="", stdin="3 x 2.40\n",
             solution='line = input("Line: ")\nquantity = int(line[0])\nprice = float(line[4] + line[5] + line[6] + line[7])\nprint("Quantity:", quantity)\nprint("Unit price:", price)\nprint("Line total:", round(quantity * price, 2))',
             out="Line: 3 x 2.40\nQuantity: 3\nUnit price: 2.4\nLine total: 7.2", sample_lines=2,
             tests=[T("works for 5 x 1.99", "run_program('5 x 1.99\\n')", "Line: 5 x 1.99\nQuantity: 5\nUnit price: 1.99\nLine total: 9.95", hidden=True)],
             hints=["int(line[0])", "float(line[4] + line[5] + line[6] + line[7])"]),
    ],
    challenge=challenge("Intermediate", "Unit converter",
        "Ask for a distance in metres as text (decimals allowed). Print it in kilometres (a float rounded to 3 decimals), in whole centimetres (`int`, rounded), as text with a unit, and whether it's zero (as a boolean using `bool()`):\n\n```\nMetres: 1234.56\nKilometres: 1.235\nCentimetres: 123456\nLabel: 1234.56 m\nNon-zero: True\n```",
        requirements=["Use `float()`, `round()`, `str()` and `bool()`."], constraints=CAST + INP, starter="", stdin="1234.56\n",
        solution='metres = float(input("Metres: "))\nprint("Kilometres:", round(metres / 1000, 3))\nprint("Centimetres:", round(metres * 100))\nprint("Label: " + str(metres) + " m")\nprint("Non-zero:", bool(metres))',
        out="Metres: 1234.56\nKilometres: 1.235\nCentimetres: 123456\nLabel: 1234.56 m\nNon-zero: True", sample_lines=2,
        tests=[T("works for 0", "run_program('0\\n')", "Metres: 0\nKilometres: 0.0\nCentimetres: 0\nLabel: 0.0 m\nNon-zero: False", hidden=True),
               T("works for 5", "run_program('5\\n')", "Metres: 5\nKilometres: 0.005\nCentimetres: 500\nLabel: 5.0 m\nNon-zero: True", hidden=True)],
        hints=["round(metres / 1000, 3)", "round(metres * 100)", "\"Label: \" + str(metres) + \" m\""]),
)

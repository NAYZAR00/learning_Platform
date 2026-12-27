"""Module 01, lessons 3-4: Features of Python and Python applications."""
from lib import *

FEATURES = ["Use `print()`, numbers, maths signs (`+ - * / **`), `type()`, `round()` and the `math` and `calendar` modules.",
            "Spelling, spaces and capital letters in the output must match exactly."]
DATA = ["Use `print()`, numbers, maths signs, `round()`, and `sum()`, `len()`, `max()`, `min()` on a list of numbers in square brackets.",
        "Let Python do every calculation: don't type the answers."]

L3 = lesson(
    title="Features of Python",
    minutes=40,
    objectives=[
        "List Python's main features and explain each one in simple words.",
        "See dynamic typing in action with `type()`.",
        "Use the power operator `**` and Python's unlimited whole numbers.",
        "Import a module from the standard library and use it.",
    ],
    intro=P("""
        Why do beginners, scientists and big tech companies all choose the same language? Because of a handful of **features**: built-in qualities that make Python pleasant and powerful to use.

        In this lesson you will meet those features one by one, and for each one you will see it working in real code.
    """),
    definition=P("""
        A **feature** of a programming language is a quality that is built into the language itself, such as how its code looks, how it runs and what comes with it.

        Python's best-known features are: **easy to read**, **interpreted**, **dynamically typed**, **high-level**, **multi-paradigm (including object-oriented)**, **"batteries included"** (a large standard library), **cross-platform**, **free and open source**, and a **huge ecosystem** of extra libraries.
    """),
    why=P("""
        - **Choosing the right tool.** Knowing Python's strengths (and its weaknesses) helps you decide when to use it.
        - **Understanding errors.** Features like dynamic typing explain some error messages you will see later.
        - **Working faster.** "Batteries included" means many problems are already solved for you: you just import the right module.
        - **Interviews.** "What are Python's main features?" is a very common interview question.
    """),
    how=P("""
        Each feature shows up in everyday code:

        - **Easy to read**: Python uses plain words (`and`, `or`, `not`, `import`) and very few symbols.
        - **Indentation**: Python uses spaces at the start of a line to group code, instead of curly brackets `{ }`. This forces tidy code.
        - **Interpreted**: you run code straight away; there is no separate build step.
        - **Dynamically typed**: you never write down what *type* a value is. Python works it out itself while the program runs. `type()` shows the type it chose.
        - **High-level**: Python handles memory for you. Whole numbers can be as big as you like: `2 ** 100` just works.
        - **Batteries included**: Python comes with a **standard library** of more than 200 modules. `import math` gives you square roots and pi; `import calendar` knows about leap years.
        - **Cross-platform**: the same program runs on Windows, macOS and Linux.
        - **Free and open source**: free to use, even in commercial products; anyone can read Python's own source code.
        - **Ecosystem**: over half a million extra packages on PyPI, the Python Package Index, such as NumPy and pandas.
    """),
    syntax=dict(
        code=D('''
            print(type(value))      # which type Python gave a value
            print(base ** power)    # power: 2 ** 3 is 2 * 2 * 2
            print(round(number, 2)) # round to 2 decimal places
            import math             # load a module from the standard library
            print(math.sqrt(number))
        '''),
        notes=[
            "`type()` and `round()` are built-in functions, like `print()`.",
            "`**` raises a number to a power.",
            "`import` loads a module; then you use its tools with a dot: `math.sqrt`, `math.pi`.",
            "Put `import` lines at the very top of your program.",
        ],
    ),
    explanation=[
        dict(heading="Easy to read, and indentation", body=P("""
            Compare Python with many other languages: no semicolons at the end of lines, and no curly brackets around blocks of code. Instead, Python uses **indentation** (spaces at the start of a line) to show which lines belong together. Four spaces is the standard. You will use indentation from Module 6 on; for now, keep every line starting at the left edge.
        """)),
        dict(heading="Dynamically typed", body=P("""
            Every value has a **type**: `42` is an `int` (whole number), `3.5` is a `float` (decimal number), `"hi"` is a `str` (string, meaning text). In languages like Java you must write the type yourself. In Python you don't: Python decides while the program runs. That's what **dynamic typing** means.

            `print(type(42))` shows `<class 'int'>`. The word *class* simply means "kind of value".
        """)),
        dict(heading="High-level: no limits on whole numbers", body=P("""
            In many languages a whole number has a maximum size, and going past it gives wrong answers. Python's whole numbers grow as big as your computer's memory allows: `2 ** 100` prints all 31 digits correctly.
        """)),
        dict(heading="Batteries included: the standard library", body=P("""
            Python ships with ready-made modules for maths, dates, files, the internet, random numbers, compression and much more. To use one, `import` it at the top of your program:

            ```
            import math
            print(math.sqrt(16))
            ```

            `math.sqrt` means "the `sqrt` function that lives in the `math` module". You'll study modules properly in Module 12.
        """)),
        dict(heading="Weaknesses too", body=P("""
            No language is perfect. Pure Python code runs slower than languages such as C, because the interpreter does extra work while the program runs. In practice, heavy number-crunching libraries (NumPy, PyTorch) are written in fast languages underneath, so Python stays quick where it matters. Python is also not the usual choice for phone apps or code that runs inside web browsers.
        """)),
    ],
    examples=[
        example("High-level: really big numbers", '''
            print(2 ** 10)
            print(2 ** 100)
        ''', "1024\n1267650600228229401496703205376", [
            "`**` means power: 2 multiplied by itself 10 times is 1024.",
            "2 to the power 100 has 31 digits. Python's whole numbers have no size limit, so the answer is exact.",
        ]),
        example("Dynamic typing with type()", '''
            print(type(42))
            print(type(3.5))
            print(type("Python"))
        ''', "<class 'int'>\n<class 'float'>\n<class 'str'>", [
            "42 is a whole number, so Python gives it the type `int` (integer).",
            "3.5 has a decimal point, so its type is `float`.",
            "Text in quotes is a `str` (string). You never had to say which type you wanted.",
        ]),
        example("Batteries included: the math module", '''
            import math
            print(math.sqrt(81))
            print(math.pi)
            print(round(math.pi, 2))
        ''', "9.0\n3.141592653589793\n3.14", [
            "Loads the standard library's `math` module. Nothing to download: it comes with Python.",
            "`math.sqrt` finds a square root. It always returns a float, so 9 shows as 9.0.",
            "`math.pi` is the number pi to 15 decimal places.",
            "`round(number, 2)` rounds to 2 decimal places.",
        ]),
        example("The calendar module knows leap years", '''
            import calendar
            print(calendar.isleap(2024))
            print(calendar.isleap(2026))
        ''', "True\nFalse", [
            "Loads `calendar`, another module from the standard library.",
            "2024 is a leap year, so `isleap` answers `True`.",
            "2026 isn't, so the answer is `False`. `True` and `False` are Python's yes and no values.",
        ]),
        example("Indentation groups code", '''
            if 3 > 2:
                print("Indented lines belong to the if.")
            print("This line always runs.")
        ''', "Indented lines belong to the if.\nThis line always runs.", [
            "An `if` runs the lines under it only when its condition is true (you'll learn `if` in Module 6).",
            "This line is indented by 4 spaces, so it belongs to the `if`.",
            "Not indented, so it's outside the `if` and always runs.",
        ], note="Indentation isn't decoration in Python: it changes what the program means."),
    ],
    applications=[
        dict(title="Quick experiments", body="Because Python is interpreted, data scientists try an idea, see the result in seconds and adjust, which speeds up research."),
        dict(title="Cryptography and science", body="Unlimited whole numbers make Python handy for cryptography maths and exact calculations with huge numbers."),
        dict(title="Scripts that work everywhere", body="A cross-platform script written on a Mac runs unchanged on a Linux server or a Windows laptop."),
        dict(title="Glue language", body="Python is often used to connect programs written in other languages, for example calling fast C code from easy Python code."),
    ],
    comparison=dict(
        title="Static typing compared with dynamic typing",
        intro="The biggest difference between Python and languages such as Java or C is who decides the types of values.",
        columns=["", "Dynamic typing (Python)", "Static typing (Java, C)"],
        rows=[
            ["Who chooses the type?", "Python, while the program runs", "You, when you write the code"],
            ["Example", "`age = 30`", "`int age = 30;`"],
            ["Type mistakes found", "When that line runs", "Before the program runs"],
            ["Good for", "Quick, short, flexible code", "Very large programs and teams"],
            ["Optional help", "Type hints (Module 14) add type checking", "Built in"],
        ],
    ),
    mistakes=[
        mistake("Using ^ for powers", '''
            print(2 ^ 3)
        ''', '''
            print(2 ** 3)
        ''', "In Python `^` is not power (it's a bit operation and prints 1 here). Use `**`."),
        mistake("Using a module without importing it", '''
            print(math.sqrt(16))
        ''', '''
            import math
            print(math.sqrt(16))
        ''', "Without `import math`, Python stops with `NameError: name 'math' is not defined`."),
        mistake("Writing the module name with a capital letter", '''
            import Math
        ''', '''
            import math
        ''', "Module names are case-sensitive. `Math` doesn't exist, so you get `ModuleNotFoundError`."),
        mistake("Indenting a line by accident", '''
            print("one")
              print("two")
        ''', '''
            print("one")
            print("two")
        ''', "Extra spaces at the start of a line cause `IndentationError: unexpected indent`."),
    ],
    best=[
        "Put all `import` lines at the top of your program.",
        "Use 4 spaces for each level of indentation, never a mix of tabs and spaces.",
        "Check the standard library before writing something yourself: it may already exist.",
        "Use `type()` when you're unsure what kind of value you have.",
        "Use `round()` only for showing results; keep full precision while calculating.",
    ],
    summary=[
        "Python is easy to read and uses indentation instead of curly brackets.",
        "It is interpreted, high-level and dynamically typed: `type()` shows the type Python chose.",
        "Whole numbers have no size limit; `**` raises to a power.",
        "\"Batteries included\": `import math` and `import calendar` are part of the standard library.",
        "Python is free, open source, cross-platform and has a huge package ecosystem; its main weakness is raw speed.",
    ],
    quiz=[
        choice("What does \"dynamically typed\" mean?", [
            "Python works out the type of each value while the program runs",
            "You must write the type of every value yourself",
            "Python's types change every time you run the program",
            "Python only has one type",
        ], 0, "In Python you never declare types: Python decides them while the program runs.",
            whys={1: "That's static typing, as in Java or C.", 2: "A value's type doesn't change randomly; 42 is always an int.", 3: "Python has many types: int, float, str and more."},
            topic="Dynamic typing"),
        output('''
            print(type(7.0))
        ''', ["<class 'float'>", "<class 'int'>", "7.0"], 0, "7.0 has a decimal point, so it's a `float`, even though its value is a whole number.",
            whys={1: "The decimal point makes it a float.", 2: "`type()` shows the type, not the value."}, topic="Dynamic typing"),
        output('''
            print(3 ** 2)
        ''', ["9", "6", "5"], 0, "`**` is power: 3 to the power 2 is 3 × 3 = 9.",
            whys={1: "That would be 3 * 2.", 2: "That would be 3 + 2."}, topic="Power operator"),
        choice("What does \"batteries included\" mean?", [
            "Python comes with a large standard library of ready-made modules",
            "Python only runs on laptops with batteries",
            "You must buy extra packages before Python works",
            "Python programs use less electricity",
        ], 0, "The standard library (math, calendar, and 200+ more) comes with every Python installation.",
            whys={1: "It's a metaphor: like a toy that comes with batteries, Python works out of the box.", 2: "The standard library is free and already installed.", 3: "It has nothing to do with power use."},
            topic="Standard library"),
        choice("What is one real weakness of Python?", [
            "Pure Python code runs slower than languages like C",
            "It can't do maths",
            "It only works on Windows",
            "It costs a lot of money",
        ], 0, "The interpreter does extra work at run time, so pure Python is slower; fast libraries solve this where it matters.",
            whys={1: "Python is excellent at maths.", 2: "Python is cross-platform.", 3: "Python is free and open source."}, topic="Weaknesses"),
        blanks("Complete the code to print the square root of 49.", '''
            ___ math
            print(math.___(49))
        ''', ["import", "sqrt", "load", "root"], ["import", "sqrt"], "`import math` loads the module and `math.sqrt` calculates square roots.", expect="7.0", topic="Standard library"),
        error('''
            import math
            print(math.pi)
              print(math.sqrt(4))
        ''', 2, "Line 3 starts with extra spaces. Python uses indentation to group code, so an unexpected indent is an error.", raises="IndentationError", topic="Indentation"),
        match([["int", "A whole number, like 42"], ["float", "A number with a decimal point, like 3.5"], ["str", "Text, like \"hello\""],
               ["math", "A standard library module for maths"]], prompt="Match each name to what it is.", topic="Types and modules"),
        arrange("Build a program that prints 10.0: the square root of 100.", ["import math", "print(math.sqrt(100))"],
                "The `import` must come first; using `math` before importing it is a NameError.", expect="10.0", distractors=["print(sqrt(100))"], topic="Standard library"),
        write("Print 2 to the power 20, letting Python calculate it.", "1048576", '''
            print(2 ** 20)
        ''', "Use the power operator: `2 ** 20`.", topic="Power operator"),
    ],
    tasks=[
        task("easy", "What type is 7?", "Use `type()` to print the type of the number `7`.",
             requirements=["Use `type()` inside `print()`."], constraints=FEATURES, starter="",
             solution="print(type(7))", out="<class 'int'>", tests=[T("uses type()", "_calls('type')", 1, hidden=True)],
             hints=["`type(value)` gives the type.", "print(type(7))"]),
        task("easy", "Power of two", "Print 2 to the power 8 using the `**` operator.",
             requirements=["Use `**`.", "Don't type 256."], constraints=FEATURES, starter="",
             solution="print(2 ** 8)", out="256", tests=[T("Python does the maths", "_typed(256)", False, hidden=True)],
             hints=["`a ** b` is a to the power b.", "print(2 ** 8)"]),
        task("easy", "Square root", "Import the `math` module and print the square root of 144.",
             requirements=["Use `math.sqrt`."], constraints=FEATURES, starter="print(math.sqrt(144))\n",
             solution="import math\nprint(math.sqrt(144))", out="12.0", tests=[T("imports math", "_imports('math')", True, hidden=True)],
             hints=["The starter forgets something at the top.", "Add `import math` as the first line."]),
        task("easy", "Pi", "Print the value of pi from the `math` module.",
             requirements=["Use `math.pi`; don't type the digits."], constraints=FEATURES, starter="",
             solution="import math\nprint(math.pi)", out="3.141592653589793", tests=[T("uses math.pi", "_typed('3.14')", False, hidden=True)],
             hints=["Import math first.", "`math.pi` is a value, not a function: no brackets."]),
        task("easy", "Three features", "Print three of Python's features, exactly like this:\n\n```\nEasy to read\nFree and open source\nBatteries included\n```",
             requirements=["Three lines in this order."], constraints=FEATURES, starter="",
             solution='print("Easy to read")\nprint("Free and open source")\nprint("Batteries included")',
             out="Easy to read\nFree and open source\nBatteries included", hints=["One `print()` per line.", "Check the capital letters."]),
        task("intermediate", "Three types", "Print the types of `10`, `2.5` and `\"Python\"`, one per line.",
             requirements=["Three `type()` calls."], constraints=FEATURES, starter="",
             solution='print(type(10))\nprint(type(2.5))\nprint(type("Python"))', out="<class 'int'>\n<class 'float'>\n<class 'str'>",
             tests=[T("uses type() three times", "_calls('type')", 3, hidden=True)],
             hints=["`type()` inside `print()`, three times.", "Text needs quotes."]),
        task("intermediate", "A giant number", "Print `2 to the power 64:` followed by the answer, calculated by Python.\n\n```\n2 to the power 64: 18446744073709551616\n```",
             requirements=["Label, comma, then `2 ** 64`."], constraints=FEATURES, starter="",
             solution='print("2 to the power 64:", 2 ** 64)', out="2 to the power 64: 18446744073709551616",
             tests=[T("Python does the maths", "_typed(18446744073709551616)", False, hidden=True)],
             hints=["Python's whole numbers have no size limit.", "print(\"2 to the power 64:\", 2 ** 64)"]),
        task("intermediate", "Leap years", "Use the `calendar` module to print whether 2024 and 2026 are leap years:\n\n```\n2024 leap year: True\n2026 leap year: False\n```",
             requirements=["Use `calendar.isleap`.", "Don't type True or False."], constraints=FEATURES, starter="",
             solution='import calendar\nprint("2024 leap year:", calendar.isleap(2024))\nprint("2026 leap year:", calendar.isleap(2026))',
             out="2024 leap year: True\n2026 leap year: False",
             tests=[T("asks calendar", "_calls('isleap')", 2, hidden=True)],
             hints=["`import calendar` at the top.", "`calendar.isleap(2024)` gives True or False."]),
        task("intermediate", "Root of two", "Print the square root of 2 with a label:\n\n```\nSquare root of 2: 1.4142135623730951\n```",
             requirements=["Use `math.sqrt`."], constraints=FEATURES, starter="",
             solution='import math\nprint("Square root of 2:", math.sqrt(2))', out="Square root of 2: 1.4142135623730951",
             tests=[T("uses math.sqrt", "_calls('sqrt')", 1, hidden=True)],
             hints=["Import math, then use a label and a comma.", "math.sqrt(2)"]),
        task("intermediate", "Circle area", "A circle's area is pi × radius². Print the area of a circle with radius 3:\n\n```\nCircle area: 28.274333882308138\n```",
             requirements=["Use `math.pi` and `**`."], constraints=FEATURES, starter="",
             solution='import math\nprint("Circle area:", math.pi * 3 ** 2)', out="Circle area: 28.274333882308138",
             tests=[T("Python does the maths", "_typed('28.27')", False, hidden=True)],
             hints=["radius² is `3 ** 2`.", "math.pi * 3 ** 2 (Python does the power before the multiplication)."]),
        task("advanced", "Feature report", "Show three features in action. Print exactly:\n\n```\nHigh-level: 2 ** 100 = 1267650600228229401496703205376\nBatteries included: sqrt(2) = 1.414\nDynamic typing: <class 'str'>\n```\n\nLine 2 rounds the square root to 3 decimal places; line 3 shows the type of `\"Python\"`.",
             requirements=["Calculate every value: `**`, `math.sqrt` with `round`, and `type`."], constraints=FEATURES, starter="",
             solution='import math\nprint("High-level: 2 ** 100 =", 2 ** 100)\nprint("Batteries included: sqrt(2) =", round(math.sqrt(2), 3))\nprint("Dynamic typing:", type("Python"))',
             out="High-level: 2 ** 100 = 1267650600228229401496703205376\nBatteries included: sqrt(2) = 1.414\nDynamic typing: <class 'str'>",
             tests=[T("Python does the maths", "_typed(1267650600228229401496703205376, 1.414)", False, hidden=True)],
             hints=["The text `2 ** 100 =` is part of the label; the real `2 ** 100` comes after a comma.", "round(math.sqrt(2), 3)", "type(\"Python\")"]),
        task("advanced", "Days in a year", "`True` counts as 1 and `False` as 0 in maths. Use that with `calendar.isleap` to print how many days 2024 and 2026 have:\n\n```\nDays in 2024: 366\nDays in 2026: 365\n```",
             requirements=["Calculate the days as `365 + calendar.isleap(year)`.", "Don't type 366."], constraints=FEATURES, starter="",
             solution='import calendar\nprint("Days in 2024:", 365 + calendar.isleap(2024))\nprint("Days in 2026:", 365 + calendar.isleap(2026))',
             out="Days in 2024: 366\nDays in 2026: 365",
             tests=[T("Python does the maths", "_typed(366)", False, hidden=True), T("asks calendar", "_calls('isleap')", 2, hidden=True)],
             hints=["365 + True is 366.", "365 + calendar.isleap(2024)"]),
        task("advanced", "Ways to order", "The number of ways to put n different books in a row is n! (n factorial). `math.factorial(n)` calculates it. Print:\n\n```\nWays to order 10 books: 3628800\nWays to order 20 books: 2432902008176640000\nWays to shuffle 52 cards: 80658175170943878571660636856403766975289505440883277824000000000000\n```",
             requirements=["Use `math.factorial` three times."], constraints=FEATURES, starter="",
             solution='import math\nprint("Ways to order 10 books:", math.factorial(10))\nprint("Ways to order 20 books:", math.factorial(20))\nprint("Ways to shuffle 52 cards:", math.factorial(52))',
             out="Ways to order 10 books: 3628800\nWays to order 20 books: 2432902008176640000\nWays to shuffle 52 cards: 80658175170943878571660636856403766975289505440883277824000000000000",
             tests=[T("uses factorial", "_calls('factorial')", 3, hidden=True)],
             hints=["`math.factorial(10)` is 10 × 9 × … × 1.", "Big numbers are fine in Python."]),
        task("debugging", "Fix: the module name", "This program should print `5.0`, the square root of 25, but it crashes. Fix it.",
             requirements=["Fix the import."], constraints=FEATURES, starter="import Math\nprint(Math.sqrt(25))\n",
             solution="import math\nprint(math.sqrt(25))", out="5.0",
             hints=["`ModuleNotFoundError: No module named 'Math'`", "Module names are lower case."]),
        task("debugging", "Fix: the wrong type", "This program should show that 42 is a whole number, `<class 'int'>`, but it prints `<class 'str'>`. Fix it.",
             requirements=["Print the type of the number 42."], constraints=FEATURES, starter='print(type("42"))\n',
             solution="print(type(42))", out="<class 'int'>", tests=[T("42 is a number", "_number(42)", True, hidden=True)],
             hints=["Quotes turn anything into text.", "Remove the quotes around 42."]),
        task("real-world", "Pizza deal", "Which is more pizza: one 30 cm pizza, or two 20 cm pizzas? A pizza's area is pi × radius², and the radius is half the width. Print:\n\n```\nOne 30 cm pizza: 706.9 square cm\nTwo 20 cm pizzas: 628.3 square cm\nThe single big pizza is bigger.\n```\n\nRound the areas to 1 decimal place.",
             requirements=["Calculate both areas with `math.pi` and `**`, rounded with `round(…, 1)`.", "The last line is plain text."], constraints=FEATURES, starter="",
             solution='import math\nprint("One 30 cm pizza:", round(math.pi * 15 ** 2, 1), "square cm")\nprint("Two 20 cm pizzas:", round(2 * math.pi * 10 ** 2, 1), "square cm")\nprint("The single big pizza is bigger.")',
             out="One 30 cm pizza: 706.9 square cm\nTwo 20 cm pizzas: 628.3 square cm\nThe single big pizza is bigger.",
             tests=[T("Python does the maths", "_typed(706.9, 628.3)", False, hidden=True)], sample_lines=1,
             hints=["A 30 cm pizza has a 15 cm radius.", "Two pizzas: `2 * math.pi * 10 ** 2`.", "round(value, 1)"]),
    ],
    challenge=challenge("Easy", "Feature showcase",
        "Print a showcase of Python features. Every value must be calculated:\n\n```\nPython feature showcase\nBig numbers: 1125899906842624\nSquare root of 2: 1.414\nType of 3.0: <class 'float'>\n2000 was a leap year: True\n```\n\nLine 2 is 2 to the power 50; line 3 is rounded to 3 places.",
        requirements=["Five lines exactly as shown.", "Use `**`, `math.sqrt`, `round`, `type` and `calendar.isleap`."], constraints=FEATURES, starter="",
        solution='import math\nimport calendar\nprint("Python feature showcase")\nprint("Big numbers:", 2 ** 50)\nprint("Square root of 2:", round(math.sqrt(2), 3))\nprint("Type of 3.0:", type(3.0))\nprint("2000 was a leap year:", calendar.isleap(2000))',
        out="Python feature showcase\nBig numbers: 1125899906842624\nSquare root of 2: 1.414\nType of 3.0: <class 'float'>\n2000 was a leap year: True",
        tests=[T("Python does the maths", "_typed(1125899906842624, 1.414)", False, hidden=True), T("asks calendar", "_calls('isleap')", 1, hidden=True)],
        hints=["Import both modules at the top.", "round(math.sqrt(2), 3)", "calendar.isleap(2000)"]),
)

L4 = lesson(
    title="Python applications",
    minutes=40,
    objectives=[
        "Name the main areas where Python is used, with real examples.",
        "Explain why Python suits AI, data science, automation and the web.",
        "Use `sum()`, `len()`, `max()`, `min()` and `round()` to analyse a list of numbers.",
        "Write small programs that solve real-world calculation problems.",
    ],
    intro=P("""
        Python is not just a language for learning: it runs some of the biggest systems in the world. It filters your social-media feed, helps scientists photograph black holes and trains the AI models behind modern chatbots.

        In this lesson you'll tour the main fields that use Python, and in each one you'll write a tiny program of the kind professionals write every day.
    """),
    definition=P("""
        A **Python application** is any real-world use of Python: a program, script or system that solves a problem for people or businesses.

        Python's applications fall into a few big families: **AI and machine learning**, **data science**, **web development**, **automation and scripting**, **science and engineering**, **finance**, **cybersecurity**, **education**, **games**, and **devices** such as the Raspberry Pi.
    """),
    why=P("""
        - **Career direction.** Knowing where Python is used helps you choose what to learn after this course.
        - **Motivation.** Every topic you learn connects to real jobs.
        - **Choosing libraries.** Each field has favourite libraries (pandas for data, Django for the web). Knowing them saves time.
        - **AI engineering.** AI work combines several of these fields: data, maths, automation and web services.
    """),
    how=P("""
        The same core language powers every field; what changes is the **libraries** (ready-made code) people use on top:

        - **AI and machine learning**: PyTorch, TensorFlow, scikit-learn, Hugging Face Transformers.
        - **Data science**: NumPy, pandas, Matplotlib, Jupyter notebooks.
        - **Web development**: Django, Flask, FastAPI (the server side of websites and apps).
        - **Automation**: the standard library plus tools for files, spreadsheets, emails and web pages.
        - **Science and engineering**: SciPy, Astropy, Biopython.
        - **Finance**: pandas for market data, risk calculations and trading research.
        - **Cybersecurity**: scripts that scan networks and analyse logs.
        - **Devices**: MicroPython runs on tiny chips; the Raspberry Pi is programmed in Python.

        Underneath, many of these jobs start the same way: take a collection of numbers, then total, average or compare them. Python has built-in functions for exactly that.
    """),
    syntax=dict(
        code=D('''
            print(sum([3, 5, 7]))     # total: 15
            print(len([3, 5, 7]))     # how many values: 3
            print(max([3, 5, 7]))     # biggest: 7
            print(min([3, 5, 7]))     # smallest: 3
            print(round(2.456, 1))    # rounded: 2.5
        '''),
        notes=[
            "Square brackets `[ ]` with values separated by commas make a **list**: one collection of values. You'll study lists fully in Module 8.",
            "`sum`, `len`, `max` and `min` each take a list and give back one number.",
            "An average is `sum(...) / len(...)`.",
        ],
    ),
    explanation=[
        dict(heading="AI and machine learning", body=P("""
            Machine learning means teaching a computer from examples instead of writing every rule by hand. The core calculation inside a neural network is surprisingly simple: multiply each input by a **weight**, then add everything up. Python's clean maths syntax makes this easy to write, and libraries like PyTorch do it billions of times very quickly.
        """)),
        dict(heading="Data science and analysis", body=P("""
            Data scientists collect data, clean it, summarise it and draw conclusions. The first summary is almost always: how many values, total, average, biggest, smallest. In Python those are `len`, `sum`, `sum / len`, `max` and `min`.
        """)),
        dict(heading="Web development", body=P("""
            When you use Instagram or Pinterest, the code on their servers that stores posts, checks passwords and builds your feed is largely Python (Django). Python handles the server side; the part you see in the browser is HTML, CSS and JavaScript.
        """)),
        dict(heading="Automation and scripting", body=P("""
            A **script** is a short program that does a boring job for you: renaming 500 photos, converting units, filling a spreadsheet or sending a weekly report. Automation is often the first way people use Python at work.
        """)),
        dict(heading="Science, finance and more", body=P("""
            Astronomers, biologists and engineers use Python for calculations and simulations. Banks use it to analyse markets and risk. Teachers use it because it's readable. Game developers use it for tools and small games (Pygame).
        """)),
    ],
    examples=[
        example("Data analysis: a week of sales", '''
            print("Total sales:", sum([120, 95, 140, 80]))
            print("Best day:", max([120, 95, 140, 80]))
            print("Average:", sum([120, 95, 140, 80]) / 4)
        ''', "Total sales: 435\nBest day: 140\nAverage: 108.75", [
            "`sum` adds every value in the list: 120 + 95 + 140 + 80 = 435.",
            "`max` picks the biggest value in the list.",
            "The average is the total divided by the number of days.",
        ]),
        example("Automation: unit conversions", '''
            print("25 C in F:", 25 * 9 / 5 + 32)
            print("100 km in miles:", round(100 * 0.621371, 1))
        ''', "25 C in F: 77.0\n100 km in miles: 62.1", [
            "The Celsius-to-Fahrenheit formula: multiply by 9, divide by 5, add 32. Division makes the answer a float.",
            "One km is 0.621371 miles. `round(…, 1)` keeps one decimal place.",
        ]),
        example("Finance: compound interest", '''
            print("Start:", 1000)
            print("After 3 years at 5%:", round(1000 * 1.05 ** 3, 2))
        ''', "Start: 1000\nAfter 3 years at 5%: 1157.63", [
            "The starting amount of money.",
            "Each year the money grows by 5%, which means multiplying by 1.05. Three years is `1.05 ** 3`. Rounded to cents.",
        ]),
        example("Science: a falling object", '''
            print("Distance after 3 seconds:", 0.5 * 9.81 * 3 ** 2, "metres")
        ''', "Distance after 3 seconds: 44.145 metres", [
            "Physics formula ½ × g × t², where g = 9.81 is gravity. Python does the power first, then the multiplications.",
        ]),
        example("AI: inside one artificial neuron", '''
            print("Inputs: 2, 4, 10")
            print("Weights: 0.5, 0.25, 0.1")
            print("Weighted sum:", 0.5 * 2 + 0.25 * 4 + 0.1 * 10)
        ''', "Inputs: 2, 4, 10\nWeights: 0.5, 0.25, 0.1\nWeighted sum: 3.0", [
            "Just text describing the three inputs the neuron receives.",
            "Each input has a weight that says how important it is.",
            "Multiply each input by its weight and add the results. This weighted sum is the heart of every neural network.",
        ], note="Neural networks repeat this calculation millions of times with different weights; learning means adjusting the weights."),
    ],
    applications=[
        dict(title="Netflix and Spotify recommendations", body="Machine-learning models written in Python suggest what to watch or play next."),
        dict(title="The first image of a black hole (2019)", body="Scientists processed the telescope data with Python libraries such as NumPy and Matplotlib."),
        dict(title="Instagram", body="One of the world's largest Django (Python) web applications."),
        dict(title="Office automation", body="Accountants and analysts automate spreadsheets and reports with Python scripts."),
        dict(title="Raspberry Pi projects", body="Students build weather stations, robots and smart lights programmed in Python."),
    ],
    comparison=dict(
        title="Python's role in each field",
        intro="Python is strong in some fields and less common in others.",
        columns=["Field", "Python's role", "Main tools", "Other common languages"],
        rows=[
            ["AI and machine learning", "The main language", "PyTorch, TensorFlow, scikit-learn", "C++ (under the hood)"],
            ["Data science", "The main language", "pandas, NumPy, Jupyter", "R, SQL"],
            ["Web back end", "Very common", "Django, Flask, FastAPI", "JavaScript (Node.js), Java, Go"],
            ["Automation", "Very common", "Standard library", "Bash, PowerShell"],
            ["Mobile apps", "Rare", "Kivy, BeeWare", "Swift, Kotlin"],
            ["Browser front end", "Very rare", "PyScript", "JavaScript"],
        ],
    ),
    mistakes=[
        mistake("Dividing by the wrong count for an average", '''
            print(sum([10, 20, 30]) / 2)
        ''', '''
            print(sum([10, 20, 30]) / len([10, 20, 30]))
        ''', "Three values need dividing by 3. Using `len` means the count is always right, even when you add values."),
        mistake("Giving sum() separate numbers instead of a list", '''
            print(sum(10, 20, 30))
        ''', '''
            print(sum([10, 20, 30]))
        ''', "`sum` needs one collection of numbers. Without the square brackets you get a `TypeError`."),
        mistake("Rounding too early", '''
            print(round(0.1, 0) * 1000)
        ''', '''
            print(round(0.1 * 1000, 0))
        ''', "Round only the final answer. Rounding in the middle throws away information (the first line prints 0.0)."),
        mistake("Believing Python is only for one job", "", "", "Python is general-purpose. The libraries change from field to field, but the language is the same."),
    ],
    best=[
        "Label every number you print so readers know what it means.",
        "Use `len()` instead of typing the count yourself.",
        "Round only the final results you show to people.",
        "Learn the main library of a field when you specialise (pandas for data, Django for the web, PyTorch for AI).",
        "Start automating small, boring tasks: it's the fastest way to get value from Python.",
    ],
    summary=[
        "Python is used in AI, data science, web back ends, automation, science, finance, security, education and devices.",
        "Each field uses its own libraries on top of the same language.",
        "`sum`, `len`, `max`, `min` and `round` summarise a list of numbers; average = sum / len.",
        "A neuron's weighted sum (inputs × weights, added up) is the basic calculation of neural networks.",
        "Python is rare for mobile apps and in-browser code, where other languages lead.",
    ],
    quiz=[
        choice("Which field uses Python as its main language?", ["Machine learning", "iPhone apps", "Code that runs inside web browsers", "Writing operating systems"], 0,
               "Almost every machine-learning library is used from Python.",
               whys={1: "iPhone apps are mostly written in Swift.", 2: "Browsers run JavaScript.", 3: "Operating systems are mostly written in C and C++."}, topic="Fields"),
        choice("What is Django used for?", ["Building the server side of websites", "Drawing charts", "Training neural networks", "Making phone calls"], 0,
               "Django is a Python web framework; Instagram is built with it.",
               whys={1: "Charts are Matplotlib's job.", 2: "That's PyTorch or TensorFlow.", 3: "Django is for websites."}, topic="Libraries"),
        output('''
            print(max([4, 17, 9]))
            print(len([4, 17, 9]))
        ''', ["17\n3", "17\n30", "4\n3"], 0, "`max` gives the biggest value (17); `len` counts the values (3).",
            whys={1: "`len` counts values; it doesn't add them.", 2: "4 is the smallest value; that's `min`."}, topic="Built-in functions"),
        output('''
            print(sum([2, 4, 6]) / len([2, 4, 6]))
        ''', ["4.0", "4", "12"], 0, "The total is 12 and there are 3 values; 12 / 3 = 4.0. Division with `/` always gives a float.",
            whys={1: "`/` always gives a float, so it shows 4.0.", 2: "12 is the total before dividing."}, topic="Averages"),
        choice("What is a script?", ["A short program that automates a task", "A film written in Python", "A kind of error", "A list of numbers"], 0,
               "Scripts automate jobs like renaming files or building reports.",
               whys={1: "In programming, a script is a short program.", 2: "Errors are exceptions, not scripts.", 3: "A list of numbers is a list."}, topic="Automation"),
        blanks("Complete the code to print the average of the three scores.", '''
            print(___([70, 80, 90]) / ___([70, 80, 90]))
        ''', ["sum", "len", "max", "min"], ["sum", "len"], "Average = total (`sum`) divided by how many values (`len`).", expect="80.0", topic="Averages"),
        error('''
            print("Scores")
            print(sum(70, 80, 90))
            print("Done")
        ''', 1, "`sum` needs one list: `sum([70, 80, 90])`. Separate numbers cause a TypeError.", raises="TypeError", topic="Built-in functions"),
        match([["pandas", "Data analysis"], ["Django", "Websites"], ["PyTorch", "Deep learning"], ["MicroPython", "Tiny devices"]],
              prompt="Match each tool to its field.", topic="Libraries"),
        arrange("Order the lines to print a sales report: a title first, then the total, then the best day.",
                ['print("Sales report")', 'print("Total:", sum([5, 8, 3]))', 'print("Best:", max([5, 8, 3]))'],
                "Reports start with a title; Python prints in the order of the lines.", expect="Sales report\nTotal: 16\nBest: 8", topic="Reports"),
        write("Print the smallest value in `[31, 12, 45, 8, 27]` using `min()`.", "8", '''
            print(min([31, 12, 45, 8, 27]))
        ''', "Put the list inside `min( )`.", topic="Built-in functions"),
    ],
    tasks=[
        task("easy", "Five fields", "Print five fields that use Python, one per line:\n\n```\nArtificial intelligence\nData science\nWeb development\nAutomation\nScience\n```",
             requirements=["Five lines in this order."], constraints=DATA, starter="",
             solution='print("Artificial intelligence")\nprint("Data science")\nprint("Web development")\nprint("Automation")\nprint("Science")',
             out="Artificial intelligence\nData science\nWeb development\nAutomation\nScience", hints=["One `print()` per line.", "Check capital letters."]),
        task("easy", "Add them up", "Print the total of `[3, 5, 7]` using `sum()`.",
             requirements=["Use `sum()` on the list."], constraints=DATA, starter="",
             solution="print(sum([3, 5, 7]))", out="15", tests=[T("uses sum()", "_calls('sum')", 1, hidden=True)],
             hints=["Lists use square brackets.", "print(sum([3, 5, 7]))"]),
        task("easy", "Biggest value", "Print the biggest number in `[12, 45, 7, 30]` using `max()`.",
             requirements=["Use `max()`."], constraints=DATA, starter="",
             solution="print(max([12, 45, 7, 30]))", out="45", tests=[T("uses max()", "_calls('max')", 1, hidden=True)],
             hints=["`max` picks the biggest value.", "print(max([12, 45, 7, 30]))"]),
        task("easy", "How many scores?", "Print how many scores are in `[88, 92, 75, 64, 99]` using `len()`.",
             requirements=["Use `len()`."], constraints=DATA, starter="",
             solution="print(len([88, 92, 75, 64, 99]))", out="5", tests=[T("uses len()", "_calls('len')", 1, hidden=True)],
             hints=["`len` counts the values.", "print(len([88, 92, 75, 64, 99]))"]),
        task("easy", "Coldest day", "These are a week's temperatures: `[14, 9, 11, 6, 13, 15, 10]`. Print the lowest with a label:\n\n```\nColdest: 6\n```",
             requirements=["Use `min()`."], constraints=DATA, starter="",
             solution='print("Coldest:", min([14, 9, 11, 6, 13, 15, 10]))', out="Coldest: 6", tests=[T("uses min()", "_calls('min')", 1, hidden=True)],
             hints=["Label, comma, then `min([...])`.", "`min` picks the smallest value."]),
        task("intermediate", "Average score", "Print the average of `[80, 90, 70, 100]`:\n\n```\nAverage score: 85.0\n```",
             requirements=["Average = `sum(...) / len(...)`."], constraints=DATA, starter="",
             solution='print("Average score:", sum([80, 90, 70, 100]) / len([80, 90, 70, 100]))', out="Average score: 85.0",
             tests=[T("uses sum() and len()", "_calls('sum') >= 1 and _calls('len') >= 1", True, hidden=True)],
             hints=["Total divided by count.", "sum([...]) / len([...])"]),
        task("intermediate", "Hot day", "Convert 30 °C to Fahrenheit (multiply by 9, divide by 5, add 32):\n\n```\n30 C is 86.0 F\n```",
             requirements=["Python calculates 86.0."], constraints=DATA, starter="",
             solution='print("30 C is", 30 * 9 / 5 + 32, "F")', out="30 C is 86.0 F",
             tests=[T("Python does the maths", "_typed(86, 86.0)", False, hidden=True)],
             hints=["Three values: text, the formula, text.", "30 * 9 / 5 + 32"]),
        task("intermediate", "Basket with tax", "A shopping basket has items costing `[4.5, 3.0, 2.5]`. Tax adds 10%, which means multiplying by 1.1. Print the total, rounded to 2 decimal places:\n\n```\nTotal with tax: 11.0\n```",
             requirements=["Use `sum`, `* 1.1` and `round(…, 2)`."], constraints=DATA, starter="",
             solution='print("Total with tax:", round(sum([4.5, 3.0, 2.5]) * 1.1, 2))', out="Total with tax: 11.0",
             tests=[T("Python does the maths", "_typed(11, 11.0)", False, hidden=True)],
             hints=["Without rounding you'd see 11.000000000000002: computers store decimals approximately.", "round(sum([...]) * 1.1, 2)"]),
        task("intermediate", "Data range", "The **range** of some data is the biggest value minus the smallest. Print the range of `[15, 22, 9, 31, 18]`:\n\n```\nRange: 22\n```",
             requirements=["Use `max` and `min`."], constraints=DATA, starter="",
             solution='print("Range:", max([15, 22, 9, 31, 18]) - min([15, 22, 9, 31, 18]))', out="Range: 22",
             tests=[T("uses max and min", "_calls('max') >= 1 and _calls('min') >= 1", True, hidden=True)],
             hints=["max(...) - min(...)", "Both need the same list."]),
        task("intermediate", "One neuron", "A neuron receives inputs 10 and 5 with weights 0.4 and 0.6. Print its weighted sum:\n\n```\nNeuron output: 7.0\n```",
             requirements=["Multiply each input by its weight, then add."], constraints=DATA, starter="",
             solution='print("Neuron output:", 0.4 * 10 + 0.6 * 5)', out="Neuron output: 7.0",
             tests=[T("Python does the maths", "_typed(7, 7.0)", False, hidden=True)],
             hints=["0.4 * 10 + 0.6 * 5", "Multiplication happens before addition."]),
        task("advanced", "Sales report", "A shop's daily sales were `[250, 410, 180, 320, 290]`. Print this report:\n\n```\nDays: 5\nTotal: 1450\nAverage: 290.0\nBest: 410\nWorst: 180\n```",
             requirements=["Calculate every number with `len`, `sum`, `max` and `min`."], constraints=DATA, starter="",
             solution='print("Days:", len([250, 410, 180, 320, 290]))\nprint("Total:", sum([250, 410, 180, 320, 290]))\nprint("Average:", sum([250, 410, 180, 320, 290]) / len([250, 410, 180, 320, 290]))\nprint("Best:", max([250, 410, 180, 320, 290]))\nprint("Worst:", min([250, 410, 180, 320, 290]))',
             out="Days: 5\nTotal: 1450\nAverage: 290.0\nBest: 410\nWorst: 180",
             tests=[T("Python does the maths", "_typed(1450, '290.0')", False, hidden=True)],
             hints=["Five lines, each a label and a calculation.", "Average = sum / len."]),
        task("advanced", "Savings growth", "You save 500 at 4% interest per year (multiply by 1.04 each year). Print the amount after 1, 2 and 3 years, rounded to 2 places:\n\n```\nAfter 1 year: 520.0\nAfter 2 years: 540.8\nAfter 3 years: 562.43\n```",
             requirements=["Use `**` for the years and `round(…, 2)`."], constraints=DATA, starter="",
             solution='print("After 1 year:", round(500 * 1.04 ** 1, 2))\nprint("After 2 years:", round(500 * 1.04 ** 2, 2))\nprint("After 3 years:", round(500 * 1.04 ** 3, 2))',
             out="After 1 year: 520.0\nAfter 2 years: 540.8\nAfter 3 years: 562.43",
             tests=[T("Python does the maths", "_typed(520, 540.8, 562.43)", False, hidden=True)],
             hints=["After n years: 500 * 1.04 ** n.", "round(..., 2)"]),
        task("advanced", "Class statistics", "Test scores: `[72, 88, 95, 61, 84, 79]`. Print:\n\n```\nStudents: 6\nAverage: 79.8\nHighest: 95\nLowest: 61\nSpread: 34\n```\n\nRound the average to 1 decimal place. Spread is highest minus lowest.",
             requirements=["Calculate every number."], constraints=DATA, starter="",
             solution='print("Students:", len([72, 88, 95, 61, 84, 79]))\nprint("Average:", round(sum([72, 88, 95, 61, 84, 79]) / len([72, 88, 95, 61, 84, 79]), 1))\nprint("Highest:", max([72, 88, 95, 61, 84, 79]))\nprint("Lowest:", min([72, 88, 95, 61, 84, 79]))\nprint("Spread:", max([72, 88, 95, 61, 84, 79]) - min([72, 88, 95, 61, 84, 79]))',
             out="Students: 6\nAverage: 79.8\nHighest: 95\nLowest: 61\nSpread: 34",
             tests=[T("Python does the maths", "_typed(79.8, 34)", False, hidden=True)],
             hints=["round(sum(...) / len(...), 1)", "Spread = max - min."]),
        task("debugging", "Fix: the wrong average", "This program should print `Average: 20.0` but prints `Average: 30.0`. Fix it so it works for any list.",
             requirements=["Divide by the number of values using `len()`."], constraints=DATA,
             starter='print("Average:", sum([10, 20, 30]) / 2)\n', solution='print("Average:", sum([10, 20, 30]) / len([10, 20, 30]))', out="Average: 20.0",
             tests=[T("uses len()", "_calls('len')", 1, hidden=True)],
             hints=["How many values are there?", "Replace 2 with `len([10, 20, 30])`."]),
        task("debugging", "Fix: sum without a list", "This program crashes with a `TypeError`. It should print `Total: 60`.",
             requirements=["Fix the call to `sum`."], constraints=DATA,
             starter='print("Total:", sum(10, 20, 30))\n', solution='print("Total:", sum([10, 20, 30]))', out="Total: 60",
             hints=["`sum` takes one list.", "Add square brackets around the numbers."]),
        task("real-world", "Step counter", "A fitness app recorded a week of steps: `[8000, 10500, 6200, 12000, 9300, 7400, 11000]`. Print the weekly summary:\n\n```\nWeekly steps report\nTotal steps: 64400\nDaily average: 9200\nBest day: 12000\nLowest day: 6200\n```\n\nThe daily average is rounded to a whole number with `round()`.",
             requirements=["Calculate every number.", "`round(x)` with no second value rounds to a whole number."], constraints=DATA, starter="",
             solution='print("Weekly steps report")\nprint("Total steps:", sum([8000, 10500, 6200, 12000, 9300, 7400, 11000]))\nprint("Daily average:", round(sum([8000, 10500, 6200, 12000, 9300, 7400, 11000]) / len([8000, 10500, 6200, 12000, 9300, 7400, 11000])))\nprint("Best day:", max([8000, 10500, 6200, 12000, 9300, 7400, 11000]))\nprint("Lowest day:", min([8000, 10500, 6200, 12000, 9300, 7400, 11000]))',
             out="Weekly steps report\nTotal steps: 64400\nDaily average: 9200\nBest day: 12000\nLowest day: 6200",
             tests=[T("Python does the maths", "_typed(64400, 9200)", False, hidden=True)], sample_lines=2,
             hints=["Copy the list carefully into each calculation.", "round(sum(...) / len(...)) gives 9200, not 9200.0."]),
    ],
    challenge=challenge("Easy", "Tiny neuron",
        "A neuron has inputs `1.0, 0.5, 2.0`, weights `0.2, 0.8, 0.5` and a **bias** of `0.1` (an extra number added at the end). Print:\n\n```\nInputs: 1.0 0.5 2.0\nWeights: 0.2 0.8 0.5\nBias: 0.1\nOutput: 1.7\n```\n\nThe output is input1 × weight1 + input2 × weight2 + input3 × weight3 + bias, rounded to 2 decimal places.",
        requirements=["Four lines exactly as shown.", "Calculate the output."], constraints=DATA, starter="",
        solution='print("Inputs: 1.0 0.5 2.0")\nprint("Weights: 0.2 0.8 0.5")\nprint("Bias: 0.1")\nprint("Output:", round(1.0 * 0.2 + 0.5 * 0.8 + 2.0 * 0.5 + 0.1, 2))',
        out="Inputs: 1.0 0.5 2.0\nWeights: 0.2 0.8 0.5\nBias: 0.1\nOutput: 1.7",
        tests=[T("Python does the maths", "_typed(1.7)", False, hidden=True)],
        hints=["The first three lines are plain text.", "Without rounding you'd get 1.7000000000000002.", "round(1.0 * 0.2 + 0.5 * 0.8 + 2.0 * 0.5 + 0.1, 2)"]),
)

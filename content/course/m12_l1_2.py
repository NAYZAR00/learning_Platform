"""Module 12, lessons 1-2: Import and Built-in modules."""
from lib import *
from m11_l1_2 import INP

MOD = ["Use what you know so far, up to this lesson.",
       "Spelling, spaces and capital letters in the output must match exactly."]


def imports(*names):
    """A hidden test: the code imports each of these modules."""
    return T("imports " + ", ".join(names), f"set({list(names)!r}) <= _imported()", True, hidden=True)


L1 = lesson(
    title="Import",
    minutes=35,
    objectives=[
        "Explain what a module is and why Python splits code into modules.",
        "Load a module with `import` and use its contents with a dot.",
        "Bring in single names with `from ... import`.",
        "Shorten names with `as`.",
        "Explore a module with `dir()` and `help()`.",
    ],
    intro=P("""
        You've already used `import csv`, `import json` and `import os` as ready-made tools. Now it's time to see what `import` really does.

        Python itself is small. Most of its power lives in **modules**: files of ready-written code for maths, dates, random numbers, the web and much more. `import` is how you borrow them.
    """),
    definition=P("""
        A **module** is a file of Python code (functions, variables, classes) that other programs can use. **Importing** runs that file once and gives you access to what it defines:

        ```
        import math
        print(math.sqrt(25))    # 5.0
        ```

        `math` is the module; `math.sqrt` is a function inside it.
    """),
    why=P("""
        - **Don't reinvent the wheel**: thousands of tested functions are ready to use.
        - **Stay organised**: each module groups related tools under one name.
        - **Avoid clashes**: `math.floor` and your own `floor` can live side by side.
    """),
    how=P("""
        1. `import math` finds the module, runs it once, and creates the name `math`.
        2. `math.sqrt` reaches inside it with a dot.
        3. `from math import sqrt` copies just the name `sqrt` into your program.
        4. `import statistics as st` gives the module a shorter name.
        5. Python looks for modules in the folders listed in `sys.path`; a missing one raises `ModuleNotFoundError`.
    """),
    syntax=dict(
        code=D('''
            import math
            from random import randint
            import statistics as st

            print(math.floor(4.7))
            print(st.mean([2, 4, 6]))
        '''),
        notes=[
            "Import a whole module.",
            "Import one name from a module.",
            "Import a module under a shorter name.",
            "Use the module name and a dot.",
            "Use the short name.",
        ],
    ),
    explanation=[
        dict(heading="import", body=P("""
            ```
            import math
            area = math.pi * 3 ** 2
            ```

            Put imports at the **top** of the file. Everything from the module is reached with `module.name`.
        """)),
        dict(heading="from ... import", body=P("""
            ```
            from math import sqrt, ceil
            print(sqrt(16), ceil(2.1))
            ```

            The names are used without the module prefix. Avoid `from math import *`: it brings in everything, and you can't tell where names came from.
        """)),
        dict(heading="Aliases with as", body=P("""
            ```
            import statistics as st
            from math import factorial as fact
            ```

            Handy for long names. Some aliases are traditions: `import pandas as pd`, `import numpy as np`.
        """)),
        dict(heading="Where Python finds modules", body=P("""
            Python searches, in order:

            1. the folder of the program you're running,
            2. the standard library that comes with Python,
            3. packages installed with pip (lesson 5).

            The list is in `sys.path`. If nothing matches: `ModuleNotFoundError: No module named '...'`.
        """)),
        dict(heading="dir() and help()", body=P("""
            ```
            import math
            print(dir(math))          # every name in the module
            help(math.sqrt)           # its documentation
            print(math.sqrt.__doc__)  # just the doc text
            ```

            Great for discovering what a module offers.
        """)),
    ],
    examples=[
        example("Importing a module", '''
            import math

            print(math.sqrt(49))
            print(math.pi)
        ''', "7.0\n3.141592653589793", [
            "Load the math module.",
            "A function from it.",
            "A value from it.",
        ]),
        example("Importing names", '''
            from math import sqrt, ceil

            print(sqrt(16), ceil(2.1))
        ''', "4.0 3", [
            "Bring in two names.",
            "Use them without math. in front.",
        ]),
        example("Aliases", '''
            import statistics as stats
            from math import factorial as fact

            print(stats.mean([2, 4, 9]), fact(5))
        ''', "5 120", [
            "A shorter name for the module.",
            "A shorter name for a function.",
            "Use both.",
        ]),
        example("When a module can't be found", '''
            import sys

            print(type(sys.path).__name__)
            try:
                import no_such_module_xyz
            except ModuleNotFoundError as e:
                print(e)
        ''', "list\nNo module named 'no_such_module_xyz'", [
            "sys knows where Python looks.",
            "sys.path is a list of folders.",
            "Try...",
            "...a module that doesn't exist.",
            "Python couldn't find it...",
            "...and says so.",
        ]),
        example("Exploring with dir()", '''
            import math

            print([name for name in dir(math) if name.startswith("is")])
            print(math.sqrt.__doc__)
        ''', "['isclose', 'isfinite', 'isinf', 'isnan', 'isqrt']\nReturn the square root of x.", [
            "Load math.",
            "Names in math starting with is.",
            "The documentation of sqrt.",
        ]),
    ],
    applications=[
        dict(title="Maths and science", body="math, statistics and fractions for calculations."),
        dict(title="Games", body="random for dice, cards and shuffles."),
        dict(title="Data work", body="csv, json and later pandas, all imported."),
        dict(title="Big projects", body="Split your own code into modules (lesson 3)."),
    ],
    comparison=dict(
        title="Ways to import",
        intro="Four forms, one module.",
        columns=["Form", "Use it as", "Good for"],
        rows=[
            ["`import math`", "`math.sqrt(9)`", "clarity: you see where it came from"],
            ["`from math import sqrt`", "`sqrt(9)`", "a few names used often"],
            ["`import math as m`", "`m.sqrt(9)`", "long module names"],
            ["`from math import *`", "`sqrt(9)`", "avoid: names appear from nowhere"],
        ],
    ),
    mistakes=[
        mistake("Forgetting the module name", '''
            import math
            print(sqrt(9))          # NameError
        ''', '''
            import math
            print(math.sqrt(9))
        ''', "import math creates only the name math."),
        mistake("Using a module before importing it", '''
            print(math.pi)
            import math
        ''', '''
            import math
            print(math.pi)
        ''', "Put imports at the top."),
        mistake("Naming a variable like a module", '''
            import math
            math = 10
            print(math.sqrt(4))     # AttributeError
        ''', '''
            import math
            total = 10
            print(math.sqrt(4))
        ''', "The variable replaced the module."),
        mistake("A typo in the module name", '''
            import maths            # ModuleNotFoundError
        ''', '''
            import math
        ''', "Module names must be exact."),
    ],
    best=[
        "Put all imports at the top of the file.",
        "Prefer import module, or from module import a few names.",
        "Avoid from module import *.",
        "Use aliases for long names, and the usual ones (np, pd).",
        "Don't reuse a module's name for a variable.",
    ],
    summary=[
        "A module is a file of reusable Python code.",
        "import module gives you module.name.",
        "from module import name brings in one name.",
        "as gives a module or name a shorter alias.",
        "dir() lists a module's names; missing modules raise ModuleNotFoundError.",
    ],
    quiz=[
        output('''
            import math
            print(math.floor(3.9), math.ceil(3.1))
        ''', ["3 4", "4 3", "3.9 3.1"], 0, "floor rounds down, ceil rounds up.",
            whys={1: "That's the other way round.", 2: "They round to whole numbers."}, topic="import"),
        output('''
            from math import sqrt
            print(sqrt(81))
        ''', ["9.0", "9", "81"], 0, "sqrt returns a float.",
            whys={1: "sqrt always gives a float.", 2: "It's the square root."}, topic="from ... import"),
        output('''
            import statistics as st
            print(st.median([5, 1, 9]))
        ''', ["5", "1", "9"], 0, "The middle value of 1, 5, 9.",
            whys={1: "That's the smallest.", 2: "That's the largest."}, topic="Aliases with as"),
        output('''
            import math
            print("sqrt" in dir(math), "square" in dir(math))
        ''', ["True False", "True True", "False False"], 0, "dir() lists the names a module really has.",
            whys={1: "math has no square function.", 2: "sqrt is in math."}, topic="dir() and help()"),
        choice("After `import math`, which line works?", ["print(math.pi)", "print(pi)", "print(math(pi))", "print(math.PI)"], 0,
               "Reach inside with a dot.", whys={1: "Only math was created, not pi.", 2: "math isn't a function.", 3: "Names are case-sensitive."}, topic="import"),
        choice("Where does Python look first for a module you import?", ["The folder of the program being run", "The internet", "Your Documents folder", "Only the standard library"], 0,
               "Then the standard library, then installed packages.", whys={1: "Python never downloads on import.", 2: "Not unless it's in sys.path.", 3: "Your own folder comes first."}, topic="Where Python finds modules"),
        error('''
            print("Loading...")
            import maths
            print(maths.pi)
        ''', 1, "The module is called math, not maths.", raises="ModuleNotFoundError", topic="Where Python finds modules"),
        blanks("Complete the code so it prints `120`.", '''
            ___ math import factorial ___ fact
            print(fact(5))
        ''', ["from", "as", "import", "with"], ["from", "as"], "from math import factorial as fact", expect="120", topic="Aliases with as"),
        match([["import math", "Use math.sqrt"], ["from math import sqrt", "Use sqrt"], ["import math as m", "Use m.sqrt"], ["dir(math)", "List the names in math"]],
              prompt="Match each line to what it lets you do.", topic="from ... import"),
        arrange("Arrange the lines so the program prints `3.0`.", ["import math", "side = 9", "root = math.sqrt(side)", "print(root)"],
                "Import first, then use it.", expect="3.0", topic="import"),
        write("Import `ceil` from math and print how many 6-egg boxes are needed for 20 eggs.", "4", '''
            from math import ceil
            print(ceil(20 / 6))
        ''', "ceil rounds up.", topic="from ... import"),
    ],
    tasks=[
        task("easy", "Circle area", "Import math and print the area of a circle with radius 3 (π r², 2 decimals):\n\n```\nArea: 28.27\n```",
             requirements=["Use math.pi."], constraints=MOD, starter="radius = 3\n",
             solution='import math\n\nradius = 3\nprint(f"Area: {math.pi * radius ** 2:.2f}")', out="Area: 28.27", tests=[imports("math")], hints=["import math at the top.", "math.pi * radius ** 2"]),
        task("easy", "Hypotenuse", "Use `from math import sqrt` to print the long side of a right-angled triangle with sides 3 and 4:\n\n```\n5.0\n```",
             requirements=["Use from ... import."], constraints=MOD, starter="a = 3\nb = 4\n",
             solution='from math import sqrt\n\na = 3\nb = 4\nprint(sqrt(a ** 2 + b ** 2))', out="5.0", tests=[T("from import", "_has('ImportFrom')", True, hidden=True)], hints=["from math import sqrt", "sqrt(a ** 2 + b ** 2)"]),
        task("easy", "Mean and median", "Import statistics as `st` and print the mean and median of MARKS:\n\n```\nMean: 79\nMedian: 85\n```",
             requirements=["Use the alias st."], constraints=MOD, starter="MARKS = [70, 85, 90, 65, 85]\n",
             solution='import statistics as st\n\nMARKS = [70, 85, 90, 65, 85]\nprint("Mean:", st.mean(MARKS))\nprint("Median:", st.median(MARKS))', out="Mean: 79\nMedian: 85", tests=[T("alias", "'st.' in _SOURCE and 'as st' in _SOURCE", True, hidden=True)], hints=["import statistics as st", "st.mean(MARKS) and st.median(MARKS)"]),
        task("easy", "Egg boxes", "Ask how many eggs there are and print how many 12-egg boxes are needed, using `ceil` from math:\n\n```\nEggs: 47\nBoxes: 4\n```",
             requirements=["Round up with ceil."], constraints=MOD + INP, stdin="47\n", starter="",
             solution='from math import ceil\n\neggs = int(input("Eggs: "))\nprint("Boxes:", ceil(eggs / 12))', out="Eggs: 47\nBoxes: 4", sample_lines=2,
             tests=[T("exact", "run_program('24\\n')", "Eggs: 24\nBoxes: 2", hidden=True), T("one", "run_program('1\\n')", "Eggs: 1\nBoxes: 1", hidden=True)], hints=["from math import ceil", "ceil(eggs / 12)"]),
        task("easy", "Is it in math?", "Use `dir(math)` to print whether each name in NAMES exists in the math module:\n\n```\ntau: True\ncube: False\nfactorial: True\n```",
             requirements=["Use dir()."], constraints=MOD, starter='NAMES = ["tau", "cube", "factorial"]\n',
             solution='import math\n\nNAMES = ["tau", "cube", "factorial"]\nfor name in NAMES:\n    print(f"{name}: {name in dir(math)}")', out="tau: True\ncube: False\nfactorial: True", tests=[T("dir", "_calls('dir') >= 1", True, hidden=True)], hints=["name in dir(math)", "Loop over NAMES."]),
        task("intermediate", "Optional extra", "Try to import a module called `fancy_colours`. If it isn't installed, print `fancy_colours not installed: using plain text`. Then print the message in capitals:\n\n```\nfancy_colours not installed: using plain text\nWELL DONE!\n```",
             requirements=["Catch ModuleNotFoundError."], constraints=MOD, starter='MESSAGE = "Well done!"\n',
             solution='MESSAGE = "Well done!"\ntry:\n    import fancy_colours\nexcept ModuleNotFoundError:\n    print("fancy_colours not installed: using plain text")\nprint(MESSAGE.upper())', out="fancy_colours not installed: using plain text\nWELL DONE!",
             tests=[T("catches", "'ModuleNotFoundError' in _SOURCE", True, hidden=True), imports("fancy_colours")], hints=["Put the import inside try.", "except ModuleNotFoundError:"]),
        task("intermediate", "Walking route", "Use `math.dist` to add up the distances between the POINTS in order. Print the total to 2 decimals:\n\n```\nPath length: 18.00\n```",
             requirements=["Use math.dist."], constraints=MOD, starter="POINTS = [(0, 0), (3, 4), (6, 8), (6, 0)]\n",
             solution='import math\n\nPOINTS = [(0, 0), (3, 4), (6, 8), (6, 0)]\ntotal = 0\nfor i in range(len(POINTS) - 1):\n    total += math.dist(POINTS[i], POINTS[i + 1])\nprint(f"Path length: {total:.2f}")', out="Path length: 18.00", tests=[T("dist", "_calls('dist') >= 1", True, hidden=True)], hints=["math.dist(p, q) is the straight-line distance.", "Pair each point with the next."]),
        task("intermediate", "Sine table", "Print the sine of each angle in ANGLES (degrees), to 2 decimals, using `math.radians` and `math.sin`:\n\n```\n0: 0.00\n30: 0.50\n90: 1.00\n180: 0.00\n```",
             requirements=["Convert degrees to radians first."], constraints=MOD, starter="ANGLES = [0, 30, 90, 180]\n",
             solution='import math\n\nANGLES = [0, 30, 90, 180]\nfor a in ANGLES:\n    print(f"{a}: {math.sin(math.radians(a)):.2f}")', out="0: 0.00\n30: 0.50\n90: 1.00\n180: 0.00", tests=[T("radians", "_calls('radians') >= 1", True, hidden=True)], hints=["math.radians(a)", "math.sin(...) works in radians."]),
        task("intermediate", "Simplify a fraction", "Ask for a fraction like `12/18` and print it in its simplest form using `gcd` from math:\n\n```\nFraction: 12/18\nSimplified: 2/3\n```",
             requirements=["Use gcd."], constraints=MOD + INP, stdin="12/18\n", starter="",
             solution='from math import gcd\n\ntop, bottom = input("Fraction: ").split("/")\ntop, bottom = int(top), int(bottom)\nd = gcd(top, bottom)\nprint(f"Simplified: {top // d}/{bottom // d}")', out="Fraction: 12/18\nSimplified: 2/3", sample_lines=2,
             tests=[T("other", "run_program('7/21\\n').split(chr(10))[1]", "Simplified: 1/3", hidden=True), T("already", "run_program('5/9\\n').split(chr(10))[1]", "Simplified: 5/9", hidden=True)], hints=["split(\"/\") gives the two numbers.", "Divide both by gcd(top, bottom)."]),
        task("intermediate", "Fair split", "Ask for a bill and a number of people. Print what each pays, rounded **up** to the penny with math.ceil so the bill is always covered:\n\n```\nBill: 100\nPeople: 3\nEach pays: £33.34\n```",
             requirements=["Round up in pennies."], constraints=MOD + INP, stdin="100\n3\n", starter="",
             solution='import math\n\nbill = float(input("Bill: "))\npeople = int(input("People: "))\neach = math.ceil(bill * 100 / people) / 100\nprint(f"Each pays: £{each:.2f}")', out="Bill: 100\nPeople: 3\nEach pays: £33.34", sample_lines=2,
             tests=[T("even", "run_program('10\\n4\\n').split(chr(10))[2]", "Each pays: £2.50", hidden=True)], hints=["Work in pennies: bill * 100.", "math.ceil(...) / 100"]),
        task("advanced", "Module explorer", "Write `public_names(module)` that returns the sorted names in a module that don't start with `_`. Print the first five public names of math, then the ones starting with `f`:\n\n```\n['acos', 'acosh', 'asin', 'asinh', 'atan']\n['fabs', 'factorial', 'floor', 'fmod', 'frexp', 'fsum']\n```",
             requirements=["Pass the module itself to the function."], constraints=MOD, starter="import math\n",
             solution='import math\n\n\ndef public_names(module):\n    return sorted(name for name in dir(module) if not name.startswith("_"))\n\n\nprint(public_names(math)[:5])\nprint([n for n in public_names(math) if n.startswith("f")])',
             out="['acos', 'acosh', 'asin', 'asinh', 'atan']\n['fabs', 'factorial', 'floor', 'fmod', 'frexp', 'fsum']", tests=[T("statistics", "'mean' in public_names(__import__('statistics')) and not any(n.startswith('_') for n in public_names(math))", True, hidden=True)], hints=["A module is a value you can pass around.", "dir(module), then filter and sort."]),
        task("advanced", "Fast prime test", "Write `is_prime(n)` that checks divisors only up to `math.isqrt(n)`. Print the primes below 30 on one line:\n\n```\n2 3 5 7 11 13 17 19 23 29\n```",
             requirements=["Use math.isqrt."], constraints=MOD, starter="import math\n",
             solution='import math\n\n\ndef is_prime(n):\n    if n < 2:\n        return False\n    for d in range(2, math.isqrt(n) + 1):\n        if n % d == 0:\n            return False\n    return True\n\n\nprint(" ".join(str(n) for n in range(30) if is_prime(n)))', out="2 3 5 7 11 13 17 19 23 29",
             tests=[T("values", "[is_prime(1), is_prime(49), is_prime(97), is_prime(7919)]", [False, False, True, True], hidden=True), T("isqrt", "_calls('isqrt') >= 1", True, hidden=True)], hints=["math.isqrt(n) is the whole-number square root.", "Check range(2, math.isqrt(n) + 1)."]),
        task("advanced", "Doubling time", "Ask for a yearly interest rate (%) and print how many whole years it takes money to double: `ceil(log(2) / log(1 + rate / 100))`:\n\n```\nRate %: 7\nYears to double: 11\n```",
             requirements=["Use math.log and math.ceil."], constraints=MOD + INP, stdin="7\n", starter="",
             solution='import math\n\nrate = float(input("Rate %: "))\nyears = math.ceil(math.log(2) / math.log(1 + rate / 100))\nprint("Years to double:", years)', out="Rate %: 7\nYears to double: 11", sample_lines=2,
             tests=[T("10", "run_program('10\\n').split(chr(10))[1]", "Years to double: 8", hidden=True), T("100", "run_program('100\\n').split(chr(10))[1]", "Years to double: 1", hidden=True)], hints=["math.log is the natural logarithm.", "Round up with math.ceil."]),
        task("debugging", "Fix: NameError", "`import math` only creates the name `math`. Fix the line that uses sqrt:\n\n```\n9.0\n```",
             requirements=["Keep import math."], constraints=MOD, starter="import math\n\nprint(sqrt(81))\n",
             solution="import math\n\nprint(math.sqrt(81))", out="9.0", hints=["sqrt lives inside math.", "math.sqrt(81)"]),
        task("debugging", "Fix: the module was replaced", "A variable called `math` replaces the module, so `math.ceil` fails. Rename the variable to `whole`:\n\n```\n7\n8\n```",
             requirements=["Keep the module name math."], constraints=MOD, starter="import math\n\nprice = 7.8\nmath = math.floor(price)\nprint(math)\nprint(math.ceil(price))\n",
             solution="import math\n\nprice = 7.8\nwhole = math.floor(price)\nprint(whole)\nprint(math.ceil(price))", out="7\n8", hints=["After math = ..., math is a number.", "Use a different variable name."]),
        task("real-world", "Pizza party", "Ask for the number of guests and slices each. A pizza has 8 slices and costs £9.50. Print the pizzas needed (rounded up with math) and the cost:\n\n```\nGuests: 13\nSlices each: 3\nPizzas: 5\nCost: £47.50\n```",
             requirements=["Use math.ceil."], constraints=MOD + INP, stdin="13\n3\n", starter="",
             solution='import math\n\nguests = int(input("Guests: "))\nslices = int(input("Slices each: "))\npizzas = math.ceil(guests * slices / 8)\nprint("Pizzas:", pizzas)\nprint(f"Cost: £{pizzas * 9.5:.2f}")', out="Guests: 13\nSlices each: 3\nPizzas: 5\nCost: £47.50", sample_lines=2,
             tests=[T("exact", "run_program('8\\n2\\n').split(chr(10))[2:]", ["Pizzas: 2", "Cost: £19.00"], hidden=True)], hints=["Total slices = guests * slices.", "math.ceil(total / 8)"]),
    ],
    challenge=challenge("Intermediate", "Largest angle",
        "For each triangle in TRIANGLES (three sides, longest last), print its largest angle in degrees to 1 decimal, using the cosine rule: `acos((a² + b² - c²) / (2ab))`:\n\n```\n3-4-5: 90.0\n5-5-5: 60.0\n7-8-9: 73.4\n```",
        requirements=["Use math.acos and math.degrees."], constraints=MOD, starter="TRIANGLES = [(3, 4, 5), (5, 5, 5), (7, 8, 9)]\n",
        solution='import math\n\nTRIANGLES = [(3, 4, 5), (5, 5, 5), (7, 8, 9)]\nfor a, b, c in TRIANGLES:\n    angle = math.degrees(math.acos((a ** 2 + b ** 2 - c ** 2) / (2 * a * b)))\n    print(f"{a}-{b}-{c}: {angle:.1f}")',
        out="3-4-5: 90.0\n5-5-5: 60.0\n7-8-9: 73.4", tests=[imports("math")], hints=["math.acos gives radians.", "math.degrees converts to degrees."]),
)

L2 = lesson(
    title="Built-in modules",
    minutes=40,
    objectives=[
        "Use math for rounding, roots and other calculations.",
        "Make random choices, and repeat them with a seed.",
        "Work with dates using datetime.",
        "Find facts about Python itself with sys.",
        "Pick the right module for a job.",
    ],
    intro=P("""
        Python comes with "batteries included": hundreds of modules installed with it, ready to import. You don't need to download anything.

        This lesson tours four you'll use constantly: **math**, **random**, **datetime** and **sys**.
    """),
    definition=P("""
        A **built-in** (standard) module ships with Python itself:

        ```
        import math, random, datetime, sys
        ```

        Each one groups tools for one kind of job: calculations, chance, dates and the Python system.
    """),
    why=P("""
        - **Tested**: used by millions of programs.
        - **Always there**: anyone with Python has them.
        - **Fast**: many are written in C under the hood.
    """),
    how=P("""
        1. `math`: `floor`, `ceil`, `sqrt`, `pi`, `factorial`, `gcd`, `isqrt`.
        2. `random`: `randint`, `choice`, `shuffle`, `sample`; `random.seed(n)` makes the "random" sequence repeat exactly.
        3. `datetime`: `date(2026, 3, 14)`, `timedelta(days=7)`, subtracting dates, `strftime` for formatting.
        4. `sys`: `sys.version_info`, `sys.path`, `sys.argv`.
    """),
    syntax=dict(
        code=D('''
            import random
            from datetime import date, timedelta

            random.seed(42)
            print(random.randint(1, 6))
            print(date(2026, 3, 14) + timedelta(days=30))
        '''),
        notes=[
            "Random numbers.",
            "Dates and gaps between dates.",
            "Fix the starting point, so results repeat.",
            "A dice roll: always 6 with this seed.",
            "30 days later: 2026-04-13.",
        ],
    ),
    explanation=[
        dict(heading="math", body=P("""
            ```
            math.floor(7.8)     # 7
            math.ceil(7.2)      # 8
            math.factorial(5)   # 120
            math.gcd(12, 18)    # 6
            math.isqrt(50)      # 7
            ```
        """)),
        dict(heading="random", body=P("""
            ```
            random.randint(1, 6)          # 1 to 6, both included
            random.choice(["a", "b"])     # one item
            random.shuffle(cards)         # mixes the list in place
            random.sample(range(1, 50), 6)  # 6 different items
            random.seed(42)               # same "random" results every run
            ```

            Seeds make programs testable: games use no seed, tests use one.
        """)),
        dict(heading="datetime", body=P("""
            ```
            from datetime import date, timedelta
            d = date(2026, 3, 14)
            d.year, d.month, d.day
            d + timedelta(days=7)
            (date(2026, 12, 25) - d).days
            d.strftime("%A %d %B %Y")      # Saturday 14 March 2026
            date.fromisoformat("2026-05-30")
            ```
        """)),
        dict(heading="sys", body=P("""
            ```
            sys.version_info.major   # 3
            sys.path                 # where imports are searched
            sys.argv                 # words typed after the program name
            ```
        """)),
        dict(heading="Choosing a module", body=P("""
            | Job | Module |
            |---|---|
            | calculations | math, statistics |
            | chance, games | random |
            | dates and times | datetime |
            | files and folders | os, pathlib, shutil |
            | data formats | csv, json |

            Search "python standard library" plus your task before writing it yourself.
        """)),
    ],
    examples=[
        example("A math toolkit", '''
            import math

            print(math.floor(7.8), math.ceil(7.2), math.factorial(5), math.gcd(12, 18))
        ''', "7 8 120 6", [
            "Load math.",
            "Round down, round up, 5!, greatest common divisor.",
        ]),
        example("Repeatable dice", '''
            import random

            random.seed(42)
            print([random.randint(1, 6) for _ in range(5)])
        ''', "[6, 1, 1, 6, 3]", [
            "Load random.",
            "Fix the seed.",
            "Five rolls: the same five every run.",
        ]),
        example("Choices and shuffles", '''
            import random

            random.seed(7)
            print(random.choice(["rock", "paper", "scissors"]))
            random.seed(3)
            cards = [1, 2, 3, 4, 5]
            random.shuffle(cards)
            print(cards)
        ''', "paper\n[1, 3, 4, 5, 2]", [
            "Load random.",
            "A seed for the choice.",
            "Pick one item.",
            "A seed for the shuffle.",
            "A list to mix.",
            "shuffle changes the list itself.",
            "The new order.",
        ]),
        example("Dates", '''
            from datetime import date, timedelta

            pi_day = date(2026, 3, 14)
            print(pi_day.strftime("%A %d %B %Y"))
            print((date(2026, 12, 25) - pi_day).days, "days to Christmas")
            print(pi_day + timedelta(days=30))
        ''', "Saturday 14 March 2026\n286 days to Christmas\n2026-04-13", [
            "Load the date tools.",
            "A date.",
            "Format it in words.",
            "Subtracting dates gives a gap; .days is its length.",
            "Adding a gap gives a new date.",
        ]),
        example("Facts about Python", '''
            import sys

            print(sys.version_info.major)
            print(sys.version_info >= (3, 8))
            print(type(sys.argv).__name__)
        ''', "3\nTrue\nlist", [
            "Load sys.",
            "The main Python version.",
            "Is it at least 3.8?",
            "argv is a list of words.",
        ]),
    ],
    applications=[
        dict(title="Games", body="random for dice, cards, enemies and loot."),
        dict(title="Planners", body="datetime for due dates, countdowns and ages."),
        dict(title="Calculators", body="math for geometry, finance and science."),
        dict(title="Tools", body="sys for checking the Python version and reading command-line words."),
    ],
    comparison=dict(
        title="random tools",
        intro="Which one to use.",
        columns=["Tool", "Gives", "Example"],
        rows=[
            ["`randint(a, b)`", "a whole number from a to b", "a dice roll"],
            ["`choice(seq)`", "one item", "a random player"],
            ["`shuffle(list)`", "nothing; mixes the list", "shuffling cards"],
            ["`sample(seq, k)`", "k different items", "lottery numbers"],
        ],
    ),
    mistakes=[
        mistake("Seeding after drawing", '''
            print(random.randint(1, 100))
            random.seed(1)
        ''', '''
            random.seed(1)
            print(random.randint(1, 100))
        ''', "The seed only affects what comes after it."),
        mistake("Saving shuffle's result", '''
            cards = random.shuffle(cards)    # cards is now None
        ''', '''
            random.shuffle(cards)
        ''', "shuffle changes the list and returns None."),
        mistake("Month and day swapped", '''
            date(2026, 25, 12)     # ValueError: month must be in 1..12
        ''', '''
            date(2026, 12, 25)
        ''', "date takes year, month, day."),
        mistake("Expecting randint to exclude the end", '''
            random.randint(1, 6)   # can be 6
        ''', '''
            random.randrange(1, 6)  # 1 to 5
        ''', "randint includes both ends."),
    ],
    best=[
        "Seed random in tests and examples, not in real games.",
        "Use date objects, not strings, for date maths.",
        "Format dates with strftime at the end.",
        "Check the standard library before writing your own tool.",
        "Import only the modules you use.",
    ],
    summary=[
        "math: rounding, roots, factorials and constants.",
        "random: randint, choice, shuffle, sample and seed.",
        "datetime: date, timedelta, subtraction and strftime.",
        "sys: version information, the import path and argv.",
        "The standard library has a module for most everyday jobs.",
    ],
    quiz=[
        output('''
            import random
            random.seed(42)
            print(random.randint(1, 6), random.randint(1, 6))
        ''', ["6 1", "1 6", "6 6"], 0, "Seed 42 always starts 6, 1.",
            whys={1: "The order is fixed by the seed.", 2: "The second roll is 1."}, topic="random"),
        output('''
            from datetime import date
            print((date(2026, 1, 10) - date(2026, 1, 1)).days)
        ''', ["9", "10", "1"], 0, "The gap between the 1st and the 10th is 9 days.",
            whys={1: "Count the gap, not the days.", 2: "It's the whole gap."}, topic="datetime"),
        output('''
            import math
            print(math.isqrt(50), math.gcd(8, 12))
        ''', ["7 4", "7.07 4", "7 8"], 0, "isqrt gives the whole-number root; gcd the greatest common divisor.",
            whys={1: "isqrt returns an int.", 2: "4 divides both 8 and 12."}, topic="math"),
        output('''
            import random
            cards = [1, 2, 3]
            result = random.shuffle(cards)
            print(result)
        ''', ["None", "[1, 2, 3]", "A shuffled list"], 0, "shuffle changes the list and returns None.",
            whys={1: "The result isn't the list.", 2: "Look at the list itself, not the result."}, topic="random"),
        choice("Which makes a program's random numbers the same every run?", ["random.seed(1)", "random.shuffle()", "random.same()", "import random as fixed"], 0,
               "A seed fixes the sequence.", whys={1: "That mixes a list.", 2: "There's no such function.", 3: "An alias changes nothing."}, topic="random"),
        choice("Which module would you use to find what day of the week 1 January 2030 is?", ["datetime", "math", "random", "sys"], 0,
               "Dates live in datetime.", whys={1: "math is for calculations.", 2: "random is for chance.", 3: "sys is about Python itself."}, topic="Choosing a module"),
        error('''
            from datetime import date
            birthday = date(2026, 30, 5)
            print(birthday)
        ''', 1, "date takes year, month, day: there's no month 30.", raises="ValueError", topic="datetime"),
        blanks("Complete the code so it prints `2026-01-08`.", '''
            from datetime import date, ___
            start = date(2026, 1, 1)
            print(start + timedelta(___=7))
        ''', ["timedelta", "days", "weeks", "time"], ["timedelta", "days"], "timedelta(days=7) is a 7-day gap.", expect="2026-01-08", topic="datetime"),
        match([["math", "Square roots and rounding"], ["random", "Dice rolls and shuffles"], ["datetime", "Countdowns and due dates"], ["sys", "The Python version"]],
              prompt="Match each module to a job.", topic="Choosing a module"),
        arrange("Arrange the lines so the program prints `True`.", ["import sys", "major = sys.version_info.major", "print(major == 3)"],
                "Import, read the version, compare.", expect="True", topic="sys"),
        write("Seed random with 42 and print a list of three dice rolls (randint 1 to 6).", "[6, 1, 1]", '''
            import random
            random.seed(42)
            print([random.randint(1, 6) for _ in range(3)])
        ''', "Seed first, then roll.", topic="random"),
    ],
    tasks=[
        task("easy", "Five dice", "Seed random with 42, roll five dice (randint 1 to 6), and print the rolls and their total:\n\n```\n[6, 1, 1, 6, 3]\nTotal: 17\n```",
             requirements=["Seed with 42."], constraints=MOD, starter="",
             solution='import random\n\nrandom.seed(42)\nrolls = [random.randint(1, 6) for _ in range(5)]\nprint(rolls)\nprint("Total:", sum(rolls))', out="[6, 1, 1, 6, 3]\nTotal: 17", tests=[T("seed", "_calls('seed') >= 1 and _calls('randint') >= 1", True, hidden=True)], hints=["random.seed(42) first.", "A list comprehension with randint(1, 6)."]),
        task("easy", "Today's helper", "Seed random with 2026 and pick today's helper from NAMES with `random.choice`:\n\n```\nToday's helper: Ana\n```",
             requirements=["Use random.choice."], constraints=MOD, starter='NAMES = ["Ana", "Ben", "Cy", "Dee"]\n',
             solution='import random\n\nNAMES = ["Ana", "Ben", "Cy", "Dee"]\nrandom.seed(2026)\nprint("Today\'s helper:", random.choice(NAMES))', out="Today's helper: Ana", tests=[T("choice", "_calls('choice') >= 1", True, hidden=True)], hints=["random.seed(2026)", "random.choice(NAMES)"]),
        task("easy", "Independence Day", "Make the date 4 July 2026 and print it with `strftime(\"%A %d %B %Y\")`:\n\n```\nSaturday 04 July 2026\n```",
             requirements=["Use datetime.date."], constraints=MOD, starter="",
             solution='from datetime import date\n\nprint(date(2026, 7, 4).strftime("%A %d %B %Y"))', out="Saturday 04 July 2026", tests=[imports("datetime")], hints=["date(2026, 7, 4)", "%A is the weekday, %B the month name."]),
        task("easy", "Countdown", "Print how many days there are from 20 July 2026 to 1 September 2026:\n\n```\n43 days until school starts\n```",
             requirements=["Subtract two dates."], constraints=MOD, starter="",
             solution='from datetime import date\n\ngap = date(2026, 9, 1) - date(2026, 7, 20)\nprint(gap.days, "days until school starts")', out="43 days until school starts", tests=[imports("datetime")], hints=["Subtracting dates gives a timedelta.", ".days"]),
        task("easy", "Famous numbers", "Print math.pi and math.e to 4 decimals, then whether math.tau equals 2 × math.pi:\n\n```\npi: 3.1416\ne: 2.7183\ntau is 2 pi: True\n```",
             requirements=["Use the math constants."], constraints=MOD, starter="",
             solution='import math\n\nprint(f"pi: {math.pi:.4f}")\nprint(f"e: {math.e:.4f}")\nprint("tau is 2 pi:", math.tau == 2 * math.pi)', out="pi: 3.1416\ne: 2.7183\ntau is 2 pi: True", tests=[imports("math")], hints=["f\"{math.pi:.4f}\"", "math.tau == 2 * math.pi"]),
        task("intermediate", "Coin flips", "Seed random with 99 and flip a coin 8 times with `random.choice(\"HT\")`. Print the flips joined together and the counts:\n\n```\nTTHHHHHH\nHeads: 6, tails: 2\n```",
             requirements=["Seed with 99."], constraints=MOD, starter="",
             solution='import random\n\nrandom.seed(99)\nflips = "".join(random.choice("HT") for _ in range(8))\nprint(flips)\nprint(f"Heads: {flips.count(\'H\')}, tails: {flips.count(\'T\')}")', out="TTHHHHHH\nHeads: 6, tails: 2", tests=[T("seed", "_calls('seed') >= 1", True, hidden=True)], hints=["\"\".join(...) builds the string.", "count(\"H\")"]),
        task("intermediate", "Shuffled quiz", "Seed random with 3, shuffle QUESTIONS and print them numbered:\n\n```\n1. Capital of France?\n2. 7 x 8?\n3. Largest planet?\n4. H2O is?\n5. Fastest land animal?\n```",
             requirements=["Use random.shuffle."], constraints=MOD, starter='QUESTIONS = ["Capital of France?", "Fastest land animal?", "7 x 8?", "Largest planet?", "H2O is?"]\n',
             solution='import random\n\nQUESTIONS = ["Capital of France?", "Fastest land animal?", "7 x 8?", "Largest planet?", "H2O is?"]\nrandom.seed(3)\nrandom.shuffle(QUESTIONS)\nfor n, q in enumerate(QUESTIONS, start=1):\n    print(f"{n}. {q}")',
             out="1. Capital of France?\n2. 7 x 8?\n3. Largest planet?\n4. H2O is?\n5. Fastest land animal?", tests=[T("shuffle", "_calls('shuffle') >= 1", True, hidden=True)], hints=["shuffle changes the list itself.", "enumerate(..., start=1)"]),
        task("intermediate", "Lottery numbers", "Seed random with 10 and draw 6 different numbers from 1 to 49 with `random.sample`. Print them sorted:\n\n```\nNumbers: 1 3 28 31 37 49\n```",
             requirements=["Use random.sample."], constraints=MOD, starter="",
             solution='import random\n\nrandom.seed(10)\nnumbers = sorted(random.sample(range(1, 50), 6))\nprint("Numbers:", " ".join(str(n) for n in numbers))', out="Numbers: 1 3 28 31 37 49", tests=[T("sample", "_calls('sample') >= 1", True, hidden=True)], hints=["random.sample(range(1, 50), 6)", "sorted(...)"]),
        task("intermediate", "How old?", "Ask for a birth date as `YYYY-MM-DD` and print the age in whole years on TODAY:\n\n```\nBorn: 2012-05-30\nAge: 14\n```",
             requirements=["Use date.fromisoformat."], constraints=MOD + INP, stdin="2012-05-30\n", starter="from datetime import date\n\nTODAY = date(2026, 12, 19)\n",
             solution='from datetime import date\n\nTODAY = date(2026, 12, 19)\nborn = date.fromisoformat(input("Born: "))\nage = TODAY.year - born.year\nif (TODAY.month, TODAY.day) < (born.month, born.day):\n    age -= 1\nprint("Age:", age)', out="Born: 2012-05-30\nAge: 14", sample_lines=2,
             tests=[T("birthday today", "run_program('2012-12-19\\n').split(chr(10))[1]", "Age: 14", hidden=True), T("tomorrow", "run_program('2012-12-20\\n').split(chr(10))[1]", "Age: 13", hidden=True)], hints=["Start with the difference in years.", "Subtract 1 if this year's birthday hasn't come yet."]),
        task("intermediate", "Library due date", "Ask for the borrowing date (`YYYY-MM-DD`). Books are due 21 days later. Print the due date with `strftime(\"%a %d %b %Y\")`:\n\n```\nBorrowed: 2026-12-10\nDue: Thu 31 Dec 2026\n```",
             requirements=["Use timedelta."], constraints=MOD + INP, stdin="2026-12-10\n", starter="",
             solution='from datetime import date, timedelta\n\nborrowed = date.fromisoformat(input("Borrowed: "))\ndue = borrowed + timedelta(days=21)\nprint("Due:", due.strftime("%a %d %b %Y"))', out="Borrowed: 2026-12-10\nDue: Thu 31 Dec 2026", sample_lines=2,
             tests=[T("new year", "run_program('2026-12-20\\n').split(chr(10))[1]", "Due: Sun 10 Jan 2027", hidden=True)], hints=["timedelta(days=21)", "%a is the short weekday, %b the short month."]),
        task("advanced", "Dice totals", "Seed random with 8 and roll two dice 1000 times. Count the totals and print the three most common (most first), then how often 2 and 12 came up:\n\n```\n7: 179\n8: 154\n6: 133\nSnake eyes: 25\nDouble six: 23\n```",
             requirements=["Roll both dice for each throw, in that order."], constraints=MOD, starter="",
             solution='import random\n\nrandom.seed(8)\ncounts = {}\nfor _ in range(1000):\n    total = random.randint(1, 6) + random.randint(1, 6)\n    counts[total] = counts.get(total, 0) + 1\nfor total in sorted(counts, key=counts.get, reverse=True)[:3]:\n    print(f"{total}: {counts[total]}")\nprint("Snake eyes:", counts[2])\nprint("Double six:", counts[12])',
             out="7: 179\n8: 154\n6: 133\nSnake eyes: 25\nDouble six: 23", tests=[T("seed", "_calls('seed') >= 1", True, hidden=True)], hints=["A dictionary counts each total.", "sorted(counts, key=counts.get, reverse=True)"]),
        task("advanced", "Password maker", "Write `make_password()` that picks 6 letters from LETTERS then 2 digits from DIGITS with random.choice. Seed with 5 and print a password:\n\n```\nwjnzxt29\n```",
             requirements=["Letters first, then digits."], constraints=MOD, starter='import random\n\nLETTERS = "abcdefghjkmnpqrstuvwxyz"\nDIGITS = "23456789"\n',
             solution='import random\n\nLETTERS = "abcdefghjkmnpqrstuvwxyz"\nDIGITS = "23456789"\n\n\ndef make_password():\n    letters = "".join(random.choice(LETTERS) for _ in range(6))\n    digits = "".join(random.choice(DIGITS) for _ in range(2))\n    return letters + digits\n\n\nrandom.seed(5)\nprint(make_password())',
             out="wjnzxt29", tests=[T("shape", "(lambda p: len(p) == 8 and p[:6].isalpha() and p[6:].isdigit())(make_password())", True, hidden=True)], hints=["\"\".join(random.choice(LETTERS) for _ in range(6))", "Seed before calling the function."]),
        task("advanced", "Friday the 13th", "Print the months of 2026 whose 13th falls on a Friday (`weekday()` is 4 for Friday), then how many there are:\n\n```\nFebruary\nMarch\nNovember\n3 in 2026\n```",
             requirements=["Use date.weekday()."], constraints=MOD, starter="",
             solution='from datetime import date\n\ncount = 0\nfor month in range(1, 13):\n    d = date(2026, month, 13)\n    if d.weekday() == 4:\n        print(d.strftime("%B"))\n        count += 1\nprint(count, "in 2026")', out="February\nMarch\nNovember\n3 in 2026", tests=[T("weekday", "_calls('weekday') >= 1", True, hidden=True)], hints=["Monday is 0, so Friday is 4.", "%B gives the month name."]),
        task("debugging", "Fix: seed too late", "The seed comes after the random number, so the result changes every run. Move it so the program always prints:\n\n```\n18\n```",
             requirements=["Seed with 1."], constraints=MOD, starter="import random\n\nprint(random.randint(1, 100))\nrandom.seed(1)\n",
             solution="import random\n\nrandom.seed(1)\nprint(random.randint(1, 100))", out="18", hints=["A seed only affects later random calls.", "Swap the two lines."]),
        task("debugging", "Fix: month and day", "`date` takes year, month, day, but the program swaps month and day. Fix it so it prints Christmas Day's weekday:\n\n```\nFriday\n```",
             requirements=["Keep strftime(\"%A\")."], constraints=MOD, starter='from datetime import date\n\nchristmas = date(2026, 25, 12)\nprint(christmas.strftime("%A"))\n',
             solution='from datetime import date\n\nchristmas = date(2026, 12, 25)\nprint(christmas.strftime("%A"))', out="Friday", hints=["There's no month 25.", "date(2026, 12, 25)"]),
        task("real-world", "Guess the number", "Seed random with 4 and pick a secret number from 1 to 20. Ask for guesses until it's right, saying `Too low` or `Too high`, and `Please type a number` for bad input (not counted). Then print the number of guesses:\n\n```\nGuess: 10\nToo high\nGuess: 5\nToo low\nGuess: abc\nPlease type a number\nGuess: 8\nCorrect in 3 guesses!\n```",
             requirements=["Seed with 4 before choosing the number."], constraints=MOD + INP, stdin="10\n5\nabc\n8\n", starter="",
             solution='import random\n\nrandom.seed(4)\nsecret = random.randint(1, 20)\nguesses = 0\nwhile True:\n    try:\n        guess = int(input("Guess: "))\n    except ValueError:\n        print("Please type a number")\n        continue\n    guesses += 1\n    if guess < secret:\n        print("Too low")\n    elif guess > secret:\n        print("Too high")\n    else:\n        print(f"Correct in {guesses} guesses!")\n        break',
             out="Guess: 10\nToo high\nGuess: 5\nToo low\nGuess: abc\nPlease type a number\nGuess: 8\nCorrect in 3 guesses!", sample_lines=2,
             tests=[T("first try", "run_program('8\\n')", "Guess: 8\nCorrect in 1 guesses!", hidden=True)], hints=["random.seed(4), then random.randint(1, 20).", "Catch ValueError around int(input(...))."]),
    ],
    challenge=challenge("Intermediate", "Birthday weekdays",
        "Print the weekday of a 30 May birthday for each year from 2026 to 2030:\n\n```\n2026: Saturday\n2027: Sunday\n2028: Tuesday\n2029: Wednesday\n2030: Thursday\n```",
        requirements=["Use datetime.date and strftime."], constraints=MOD, starter="",
        solution='from datetime import date\n\nfor year in range(2026, 2031):\n    print(f"{year}: {date(year, 5, 30).strftime(\'%A\')}")', out="2026: Saturday\n2027: Sunday\n2028: Tuesday\n2029: Wednesday\n2030: Thursday",
        tests=[imports("datetime")], hints=["Loop over range(2026, 2031).", "strftime(\"%A\")"]),
)

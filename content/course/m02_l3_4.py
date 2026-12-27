"""Module 02, lessons 3-4: Variables and Variable naming rules."""
from lib import *

VAR = ["Use variables, `=`, `+=`, `print()`, text, numbers and maths.",
       "Spelling, spaces and capital letters in the output must match exactly."]
NAMES = ["Use variables, `print()`, text, numbers, maths and the `keyword` module.",
         "Spelling, spaces and capital letters in the output must match exactly."]

L3 = lesson(
    title="Variables",
    minutes=50,
    objectives=[
        "Create a variable with `=` and use it in `print()` and calculations.",
        "Change a variable's value, including updating it from its own value (`x = x + 1`, `x += 1`).",
        "Explain that a variable is a name that refers to a value.",
        "Use `type()` to see what kind of value a variable holds.",
        "Recognise and fix a `NameError`.",
    ],
    intro=P("""
        So far every number and every piece of text has been typed straight into `print()`. That works for tiny programs, but real programs need to **remember** things: a player's score, a price, a user's name.

        A **variable** is how a program remembers. You give a value a name, and from then on you can use the name instead of the value. Change the value in one place and everything that uses the name follows.

        Variables are the single most important idea in this module. Almost every line of code you write from now on will use them.
    """),
    definition=P("""
        A **variable** is a name that refers to a value stored in the computer's memory.

        - You create one with an **assignment**: `score = 10`. The name goes on the left, `=`, then the value.
        - `=` means **"store this value under this name"**, not "is equal to".
        - Using the name gives you the value: `print(score)` shows `10`.
        - Assigning again replaces the value: after `score = 25`, `score` refers to 25.
    """),
    why=P("""
        - **Remember results.** Store a calculation once and use it many times.
        - **Readable code.** `price * quantity` says far more than `4.5 * 3`.
        - **Easy changes.** Change one variable and every calculation using it updates.
        - **Programs that react.** User input, file data and game state all live in variables.
    """),
    how=P("""
        When Python runs `total = price * quantity`:

        - It works out the right-hand side first, using the current values of `price` and `quantity`.
        - It creates the result value in memory.
        - It attaches the name `total` to that value (replacing anything `total` referred to before).

        Some consequences:

        - A variable must be assigned **before** it's used, or Python raises `NameError`.
        - `x = x + 1` makes sense: Python reads the old `x`, adds 1, then attaches `x` to the new value. `x += 1` is the shortcut.
        - `b = a` makes `b` refer to the same value as `a` right now. Changing `a` later with a new assignment doesn't change `b`.
        - Python variables don't have a fixed type: the same name can refer to a number now and to text later. `type(x)` tells you what it refers to at the moment.
    """),
    syntax=dict(
        code=D('''
            name = "Ana"                 # create: name = value
            age = 30
            print(name, age)             # use: the name gives the value

            age = 31                     # reassign: replace the value
            age = age + 1                # update from the old value
            age += 1                     # shortcut for age = age + 1

            print(type(age))             # <class 'int'>
        '''),
        notes=[
            "The name is always on the left of `=`, the value on the right.",
            "The right-hand side is worked out first, then the result is stored.",
            "`+=`, `-=`, `*=` and `/=` update a variable from its own value.",
            "Text values need quotes; names of variables never do.",
        ],
    ),
    explanation=[
        dict(heading="Creating and using variables", body=P("""
            `city = "Lisbon"` creates a variable called `city` that refers to the text `"Lisbon"`. From then on, writing `city` (without quotes) gives you that value. With quotes, `"city"` is just the four letters c-i-t-y.

            You can use variables anywhere you could use the value itself: in `print()`, in sums, and to create other variables.
        """)),
        dict(heading="Changing a value", body=P("""
            Assigning to an existing name replaces its value. Programs do this all the time: a score goes up, a balance goes down, a counter counts.

            `steps = steps + 500` reads as "take the current steps, add 500, and store the result back in steps". The shortcut `steps += 500` does the same. There are also `-=`, `*=` and `/=`.
        """)),
        dict(heading="Names refer to values", body=P("""
            Think of a variable as a **label** stuck on a value, not a box the value lives in. After `b = a`, both labels are stuck on the same value. If you then write `a = 100`, the label `a` moves to the new value 100; `b` stays where it was.

            This is why `backup = original` followed by `original = 250` leaves `backup` with the old value.
        """)),
        dict(heading="Dynamic typing and type()", body=P("""
            In some languages you must declare that a variable holds a whole number and nothing else. Python is **dynamically typed**: a variable just refers to whatever value it was last given.

            `type(value)` tells you the kind of value: `<class 'int'>` for whole numbers, `<class 'float'>` for decimals, `<class 'str'>` for text, `<class 'bool'>` for `True`/`False`. Module 3 covers these types in detail.
        """)),
        dict(heading="NameError", body=P("""
            `NameError: name 'totl' is not defined` means Python met a name that was never assigned. The usual causes:

            - A typo: `totl` instead of `total`.
            - A different capital letter: `Total` instead of `total`.
            - Using the variable **before** the line that creates it.
            - Forgetting quotes around text, so Python thinks the text is a name.
        """)),
    ],
    examples=[
        example("Creating and using variables", '''
            city = "Lisbon"
            population = 545000
            print(city)
            print(population)
        ''', "Lisbon\n545000", [
            "`city` now refers to the text \"Lisbon\".",
            "`population` refers to the whole number 545000.",
            "Using the name gives its value: Lisbon.",
            "And the number: 545000.",
        ]),
        example("Changing a value", '''
            score = 10
            print(score)
            score = 25
            print(score)
        ''', "10\n25", [
            "Creates `score` with the value 10.",
            "Shows 10.",
            "Replaces the value: `score` now refers to 25.",
            "Shows the new value, 25.",
        ]),
        example("Calculating with variables", '''
            price = 4.5
            quantity = 3
            total = price * quantity
            print("Total:", total)
        ''', "Total: 13.5", [
            "The price of one item.",
            "How many items.",
            "Python multiplies the two values and stores the result in `total`.",
            "Shows a label and the result.",
        ], note="Change `quantity` to 10 and run again: `total` follows automatically."),
        example("Updating from the old value", '''
            steps = 1000
            steps = steps + 500
            steps += 250
            print(steps)
        ''', "1750", [
            "Start with 1000 steps.",
            "Read the old value (1000), add 500, store 1500 back in `steps`.",
            "The shortcut: add 250 to the current value, giving 1750.",
            "Shows the final value.",
        ]),
        example("One name, different types", '''
            x = 7
            print(type(x))
            x = "seven"
            print(type(x))
        ''', "<class 'int'>\n<class 'str'>", [
            "`x` refers to a whole number.",
            "`type()` reports `int`, Python's whole-number type.",
            "Now `x` refers to text instead. Python allows this.",
            "`type()` reports `str`, the text type.",
        ]),
    ],
    applications=[
        dict(title="Games", body="Scores, lives, levels and positions are all variables updated many times a second."),
        dict(title="Shopping apps", body="Prices, quantities, discounts and totals are stored in variables and recalculated when you change your basket."),
        dict(title="Data science", body="A whole dataset is loaded into one variable, such as `sales`, and analysed through that name."),
        dict(title="Settings", body="Programs keep options such as `language = \"en\"` or `dark_mode = True` in variables that change how they behave."),
    ],
    comparison=dict(
        title="= in Python and = in maths",
        intro="The symbol is the same, but the meaning is different.",
        columns=["", "Maths", "Python"],
        rows=[
            ["Meaning of `=`", "Both sides are equal", "Store the right side under the name on the left"],
            ["`x = x + 1`", "Impossible", "Increase x by 1"],
            ["`5 = x`", "Same as x = 5", "SyntaxError: the name must be on the left"],
            ["Checking equality", "`=`", "`==` (Module 4)"],
        ],
    ),
    mistakes=[
        mistake("Using a variable before creating it", '''
            print(total)
            total = 5 + 7
        ''', '''
            total = 5 + 7
            print(total)
        ''', "Python runs top to bottom, so on line 1 `total` doesn't exist yet: `NameError`."),
        mistake("A typo in the name", '''
            message = "Hi"
            print(mesage)
        ''', '''
            message = "Hi"
            print(message)
        ''', "`mesage` is a different name that was never assigned: `NameError: name 'mesage' is not defined`."),
        mistake("Quotes around the variable name", '''
            name = "Ana"
            print("name")
        ''', '''
            name = "Ana"
            print(name)
        ''', "`\"name\"` in quotes is the text n-a-m-e, so it prints `name` instead of `Ana`."),
        mistake("Value on the left", '''
            10 = score
        ''', '''
            score = 10
        ''', "The name must be on the left: `SyntaxError: cannot assign to literal`."),
    ],
    best=[
        "Give variables names that say what they hold: `total_price`, not `tp`.",
        "Create a variable before you use it, close to where it's first needed.",
        "Use `+=` and friends to update a value from itself.",
        "Calculate values from other variables instead of typing results by hand.",
        "Keep one variable for one meaning; don't reuse `x` for unrelated things.",
    ],
    summary=[
        "A variable is a name that refers to a value; `=` assigns it.",
        "The right side of `=` is worked out first, then stored under the name.",
        "Assigning again replaces the value; `x += 1` updates from the old value.",
        "Python is dynamically typed; `type()` shows the kind of value.",
        "Using a name that was never assigned raises `NameError`.",
    ],
    quiz=[
        choice("What does `=` do in `score = 10`?", ["Stores 10 under the name score", "Checks whether score equals 10", "Prints score", "Adds 10 to score"], 0,
               "`=` is assignment: the name on the left now refers to the value on the right.",
               whys={1: "Checking equality uses `==`.", 2: "Nothing is printed without print().", 3: "Adding would be `score += 10`."}, topic="Assignment"),
        output('''
            a = 5
            a = 8
            print(a)
        ''', ["8", "5", "13"], 0, "The second assignment replaces the value 5 with 8.",
            whys={1: "5 was replaced by the second assignment.", 2: "Assignment replaces; it doesn't add."}, topic="Changing a value"),
        output('''
            x = 3
            y = x
            x = 10
            print(y)
        ''', ["3", "10", "13"], 0, "`y = x` made `y` refer to 3. Moving `x` to 10 later doesn't change `y`.",
            whys={1: "Reassigning x moves only the label x.", 2: "Nothing is added here."}, topic="Names refer to values"),
        output('''
            n = 4
            n = n * 2
            n += 1
            print(n)
        ''', ["9", "8", "5"], 0, "4 * 2 = 8, then += 1 gives 9.",
            whys={1: "Don't forget the last line, n += 1.", 2: "n was doubled first, to 8."}, topic="Updating a value"),
        error('''
            total = 10
            print(totl)
        ''', 1, "Line 2 uses `totl`, a misspelling of `total`: `NameError`.", raises="NameError", topic="NameError"),
        blanks("Complete the code so it prints `Ana`.", '''
            ___ = "Ana"
            print(name)
        ''', ["name", "Name", '"name"', "print"], ["name"], "The variable must be called exactly `name`: names are case-sensitive and have no quotes.", expect="Ana", topic="Assignment"),
        match([["=", "Store a value under a name"], ["x = x + 1", "Increase x by 1"], ["x -= 2", "Decrease x by 2"], ["type(x)", "The kind of value x holds"]],
              prompt="Match each piece of code to what it does.", topic="Assignment"),
        arrange("Arrange the lines so the program prints `20`.", ["width = 4", "height = 5", "print(width * height)"],
                "Both variables must exist before the line that uses them.", expect="20", topic="Calculating with variables"),
        choice("Which line prints the **value** of the variable `city`?", ["`print(city)`", "`print(\"city\")`", "`print(City)`", "`print = city`"], 0,
               "Without quotes, `city` is the variable, so print shows its value.",
               whys={1: "With quotes it's just the text city.", 2: "City with a capital C is a different name.", 3: "That would replace print with the city's value."}, topic="Using variables"),
        write("Create a variable called `language` holding the text `Python`, then print the variable.", "Python", '''
            language = "Python"
            print(language)
        ''', "language = \"Python\" then print(language)", topic="Assignment"),
    ],
    tasks=[
        task("easy", "Store and show", "Create a variable `name` holding `\"Ana\"` and print it.",
             requirements=["A variable called `name`.", "Print the variable, not the text."], constraints=VAR, starter="",
             solution='name = "Ana"\nprint(name)', out="Ana", tests=[T("creates name", "'name' in _assigned()", True)],
             hints=["name = \"Ana\"", "print(name), with no quotes around name."]),
        task("easy", "Two variables", "Create `city = \"Paris\"` and `country = \"France\"`, then use **both variables** in one `print()` to show:\n\n```\nParis is in France\n```",
             requirements=["Variables `city` and `country`.", "Don't type the whole sentence."], constraints=VAR, starter="",
             solution='city = "Paris"\ncountry = "France"\nprint(city, "is in", country)', out="Paris is in France",
             tests=[T("creates both variables", "{'city', 'country'} <= set(_assigned())", True), T("uses the variables", "_quoted('Paris is in')", False, hidden=True)],
             hints=["print() can take several values separated by commas.", "print(city, \"is in\", country)"]),
        task("easy", "Change the value", "Create `score = 10` and print it. Then change `score` to 20 and print it again.\n\n```\n10\n20\n```",
             requirements=["Assign `score` twice.", "Print `score` twice."], constraints=VAR, starter="",
             solution='score = 10\nprint(score)\nscore = 20\nprint(score)', out="10\n20",
             tests=[T("assigns score twice", "_assigned().count('score') >= 2", True)], hints=["Assigning again replaces the value.", "print(score) after each assignment."]),
        task("easy", "Area of a rectangle", "Create `width = 8` and `height = 5`, calculate `area` from them, and print:\n\n```\nArea: 40\n```",
             requirements=["Variables `width`, `height` and `area`.", "Python calculates the area."], constraints=VAR, starter="",
             solution='width = 8\nheight = 5\narea = width * height\nprint("Area:", area)', out="Area: 40",
             tests=[T("creates area", "'area' in _assigned()", True), T("Python calculates", "_typed(40)", False, hidden=True)],
             hints=["area = width * height", "print(\"Area:\", area)"]),
        task("easy", "Lose a life", "A game starts with `lives = 3`. The player loses one: update `lives` from its own value, then print:\n\n```\nLives left: 2\n```",
             requirements=["Start with `lives = 3`.", "Subtract 1 from `lives` (don't just assign 2)."], constraints=VAR, starter="lives = 3\n",
             solution='lives = 3\nlives = lives - 1\nprint("Lives left:", lives)', out="Lives left: 2",
             tests=[T("updates lives", "_assigned().count('lives') >= 2", True, hidden=True), T("Python calculates", "_typed(2)", False, hidden=True)],
             hints=["lives = lives - 1 (or lives -= 1)", "print(\"Lives left:\", lives)"]),
        task("intermediate", "Shopping total", "Apples cost 0.5 each and bread costs 2.25 a loaf. You buy 6 apples and 2 loaves. Use variables for every price and quantity, and print:\n\n```\nApples: 3.0\nBread: 4.5\nTotal: 7.5\n```",
             requirements=["At least four variables for prices and quantities.", "Python calculates every result."], constraints=VAR, starter="",
             solution='apple_price = 0.5\napples = 6\nbread_price = 2.25\nloaves = 2\napple_cost = apple_price * apples\nbread_cost = bread_price * loaves\nprint("Apples:", apple_cost)\nprint("Bread:", bread_cost)\nprint("Total:", apple_cost + bread_cost)',
             out="Apples: 3.0\nBread: 4.5\nTotal: 7.5",
             tests=[T("four or more variables", "len(set(_assigned())) >= 4", True, hidden=True), T("Python calculates", "_typed(3.0, 4.5, 7.5)", False, hidden=True)],
             hints=["Store each price and quantity in its own variable.", "apple_cost = apple_price * apples"]),
        task("intermediate", "Swap with a helper", "Start with `a = \"left\"` and `b = \"right\"`. Swap their values using a third variable, then print `a` and `b`:\n\n```\nright left\n```",
             requirements=["Use a third (temporary) variable.", "Print with `print(a, b)`."], constraints=VAR, starter='a = "left"\nb = "right"\n',
             solution='a = "left"\nb = "right"\ntemp = a\na = b\nb = temp\nprint(a, b)', out="right left",
             tests=[T("three variables", "len(set(_assigned())) >= 3", True, hidden=True), T("swaps the variables", "_quoted('right left')", False, hidden=True),
                    T("prints a and b", "'print(a, b)' in _SOURCE", True, hidden=True)],
             hints=["Save a's value in temp first, or it's lost.", "temp = a, then a = b, then b = temp."]),
        task("intermediate", "Running total", "Start with `total = 0`, then add 15, 27 and 8 to it with `+=` (three lines). Print:\n\n```\nTotal: 50\n```",
             requirements=["Three `+=` updates."], constraints=VAR, starter="total = 0\n",
             solution='total = 0\ntotal += 15\ntotal += 27\ntotal += 8\nprint("Total:", total)', out="Total: 50",
             tests=[T("uses += three times", "_SOURCE.count('+=') >= 3", True), T("Python adds it up", "_typed(50)", False, hidden=True)],
             hints=["total += 15 adds 15 to the current total.", "Print after all three updates."]),
        task("intermediate", "What type is it?", "Create four variables: `age = 30`, `height = 1.75`, `name = \"Ana\"`, `student = True`. Print the type of each, one per line:\n\n```\n<class 'int'>\n<class 'float'>\n<class 'str'>\n<class 'bool'>\n```",
             requirements=["Four variables.", "Four `type()` calls."], constraints=VAR, starter="",
             solution='age = 30\nheight = 1.75\nname = "Ana"\nstudent = True\nprint(type(age))\nprint(type(height))\nprint(type(name))\nprint(type(student))',
             out="<class 'int'>\n<class 'float'>\n<class 'str'>\n<class 'bool'>", tests=[T("four type() calls", "_calls('type')", 4, hidden=True)],
             hints=["print(type(age))", "Don't put quotes around True."]),
        task("intermediate", "Copy, then change", "Create `original = 100` and `backup = original`. Then set `original` to 250 and print both:\n\n```\nOriginal: 250\nBackup: 100\n```",
             requirements=["`backup` is assigned from `original`.", "Print both variables."], constraints=VAR, starter="",
             solution='original = 100\nbackup = original\noriginal = 250\nprint("Original:", original)\nprint("Backup:", backup)', out="Original: 250\nBackup: 100",
             tests=[T("backup copies original", "'backup = original' in _SOURCE", True, hidden=True)],
             hints=["backup = original copies the current value.", "Reassigning original later doesn't change backup."]),
        task("advanced", "Currency exchange", "Convert euros to dollars at `rate = 1.08`, rounding to 2 decimals with `round(value, 2)`. Convert 250 euros, then change `euros` to 80 and convert again, using the **same** rate variable:\n\n```\n250 euros = 270.0 dollars\n80 euros = 86.4 dollars\n```",
             requirements=["One `rate` variable, assigned once.", "Reuse `euros` for both amounts.", "Python calculates both results."], constraints=VAR, starter="",
             solution='rate = 1.08\neuros = 250\nprint(euros, "euros =", round(euros * rate, 2), "dollars")\neuros = 80\nprint(euros, "euros =", round(euros * rate, 2), "dollars")',
             out="250 euros = 270.0 dollars\n80 euros = 86.4 dollars",
             tests=[T("rate assigned once", "_assigned().count('rate')", 1, hidden=True), T("euros reused", "_assigned().count('euros') >= 2", True, hidden=True),
                    T("Python calculates", "_typed(270.0, 270, 86.4)", False, hidden=True)],
             hints=["round(euros * rate, 2)", "Reassign euros = 80 between the two prints."]),
        task("advanced", "Bank account", "A bank account starts at 500. Use one `balance` variable and update it step by step: deposit 120, withdraw 75, then add 2% interest (multiply by 1.02 and round to 2 decimals). Print after each step:\n\n```\nStart: 500\nAfter deposit: 620\nAfter withdrawal: 545\nAfter interest: 555.9\n```",
             requirements=["Only one variable, `balance`, updated each time.", "Python calculates every value."], constraints=VAR, starter="balance = 500\n",
             solution='balance = 500\nprint("Start:", balance)\nbalance += 120\nprint("After deposit:", balance)\nbalance -= 75\nprint("After withdrawal:", balance)\nbalance = round(balance * 1.02, 2)\nprint("After interest:", balance)',
             out="Start: 500\nAfter deposit: 620\nAfter withdrawal: 545\nAfter interest: 555.9", sample_lines=2,
             tests=[T("updates balance", "_assigned().count('balance') >= 4", True, hidden=True), T("Python calculates", "_typed(620, 545, 555.9)", False, hidden=True)],
             hints=["balance += 120", "balance = round(balance * 1.02, 2)"]),
        task("advanced", "Minutes and seconds", "`//` divides and drops the remainder; `%` gives just the remainder. With `total_seconds = 500`, calculate `minutes` and `seconds` and print:\n\n```\n500 seconds is 8 minutes and 20 seconds\n```",
             requirements=["Variables `minutes` and `seconds` calculated from `total_seconds`."], constraints=VAR, starter="total_seconds = 500\n",
             solution='total_seconds = 500\nminutes = total_seconds // 60\nseconds = total_seconds % 60\nprint(total_seconds, "seconds is", minutes, "minutes and", seconds, "seconds")',
             out="500 seconds is 8 minutes and 20 seconds",
             tests=[T("creates minutes and seconds", "{'minutes', 'seconds'} <= set(_assigned())", True), T("Python calculates", "_typed(8, 20)", False, hidden=True)],
             hints=["minutes = total_seconds // 60", "seconds = total_seconds % 60"]),
        task("debugging", "Fix: the typo", "This program stops with a `NameError`. Fix it so it prints `Hi`.",
             requirements=["Keep the variable."], constraints=VAR, starter='message = "Hi"\nprint(mesage)\n',
             solution='message = "Hi"\nprint(message)', out="Hi", hints=["Compare the two names letter by letter.", "message has two s's."]),
        task("debugging", "Fix: too early", "This program uses a variable before creating it. Fix it so it prints `12`.",
             requirements=["Keep the calculation `5 + 7`."], constraints=VAR, starter='print(total)\ntotal = 5 + 7\n',
             solution='total = 5 + 7\nprint(total)', out="12", hints=["Python runs from top to bottom.", "Create total first."]),
        task("real-world", "Café order", "Write the till program for a café. A coffee costs 2.5 and a muffin 3.0. The order is 2 coffees and 1 muffin, with a 10% tip. Use variables for everything and round money to 2 decimals:\n\n```\nCoffee x2: 5.0\nMuffin x1: 3.0\nSubtotal: 8.0\nTip: 0.8\nTotal: 8.8\n```",
             requirements=["Variables for prices, quantities, subtotal, tip and total.", "Python calculates every amount."], constraints=VAR, starter="",
             solution='coffee_price = 2.5\nmuffin_price = 3.0\ncoffees = 2\nmuffins = 1\ncoffee_cost = coffee_price * coffees\nmuffin_cost = muffin_price * muffins\nsubtotal = coffee_cost + muffin_cost\ntip = round(subtotal * 0.10, 2)\ntotal = round(subtotal + tip, 2)\nprint("Coffee x2:", coffee_cost)\nprint("Muffin x1:", muffin_cost)\nprint("Subtotal:", subtotal)\nprint("Tip:", tip)\nprint("Total:", total)',
             out="Coffee x2: 5.0\nMuffin x1: 3.0\nSubtotal: 8.0\nTip: 0.8\nTotal: 8.8", sample_lines=2,
             tests=[T("variables for the amounts", "{'subtotal', 'tip', 'total'} <= set(_assigned())", True, hidden=True), T("Python calculates", "_typed(5.0, 8.0, 0.8, 8.8)", False, hidden=True)],
             hints=["Work out coffee_cost and muffin_cost first.", "tip = round(subtotal * 0.10, 2)", "Name the variables subtotal, tip and total."]),
    ],
    challenge=challenge("Easy", "Rectangle report",
        "Create `length = 12` and `width = 7`. Calculate `area` and `perimeter` (2 × length + 2 × width) and print this report using the variables:\n\n```\nLength: 12\nWidth: 7\nArea: 84\nPerimeter: 38\n```",
        requirements=["Variables `length`, `width`, `area` and `perimeter`.", "Python calculates area and perimeter."], constraints=VAR, starter="length = 12\nwidth = 7\n",
        solution='length = 12\nwidth = 7\narea = length * width\nperimeter = 2 * length + 2 * width\nprint("Length:", length)\nprint("Width:", width)\nprint("Area:", area)\nprint("Perimeter:", perimeter)',
        out="Length: 12\nWidth: 7\nArea: 84\nPerimeter: 38", sample_lines=2,
        tests=[T("creates area and perimeter", "{'area', 'perimeter'} <= set(_assigned())", True), T("Python calculates", "_typed(84, 38)", False, hidden=True)],
        hints=["area = length * width", "perimeter = 2 * length + 2 * width"]),
)

L4 = lesson(
    title="Variable naming rules",
    minutes=40,
    objectives=[
        "State the rules for valid Python names and check them with `str.isidentifier()`.",
        "Avoid keywords and built-in names such as `print`, `sum` and `type`.",
        "Follow Python's naming style: `snake_case` for variables.",
        "Choose meaningful names that make code read like a sentence.",
    ],
    intro=P("""
        Now that you can create variables, you have to name them. Python has a few strict **rules** about which names are allowed at all, and the Python community has **conventions** about which allowed names are good.

        Breaking a rule gives you an error. Breaking a convention gives you code that works but that nobody, including future you, enjoys reading. In this lesson you'll learn both.
    """),
    definition=P("""
        A valid Python name (an **identifier**) must follow these rules:

        - It contains only **letters, digits and underscores** (`_`). No spaces, hyphens or symbols such as `$`.
        - It **doesn't start with a digit**: `player1` is fine, `1player` isn't.
        - It **isn't a keyword**, such as `class`, `for` or `True`.
        - It's **case-sensitive**: `score`, `Score` and `SCORE` are three different names.

        The convention for variable names is **snake_case**: lower-case words joined by underscores, such as `total_price`.
    """),
    why=P("""
        - **Avoid errors.** Invalid names stop the program with a `SyntaxError`.
        - **Readable code.** `hours_per_week * weeks` explains itself; `h * w` doesn't.
        - **Fewer bugs.** Reusing built-in names such as `sum` or `print` breaks them in surprising ways.
        - **Shared style.** Following PEP 8 makes your code look like everyone else's, so others understand it immediately.
    """),
    how=P("""
        When Python reads a name, it checks the characters. A hyphen is read as a minus sign, a space ends the name, and a name starting with a digit is read as a broken number. That's why those names are syntax errors.

        Built-in names such as `print`, `input`, `sum`, `max`, `type`, `len` and `list` are **not** keywords. Python lets you assign to them, but then your variable hides the built-in function for the rest of the program. This is called **shadowing**, and it's a common source of strange errors such as `TypeError: 'int' object is not callable`.

        You can test a candidate name: `"my_name".isidentifier()` checks the character rules, and `keyword.iskeyword("for")` checks for keywords. A usable name passes the first and fails the second.
    """),
    syntax=dict(
        code=D('''
            total_price = 9.99      # good: snake_case, meaningful
            player2 = "Bo"          # digits are fine after the first character
            _hidden = 1             # may start with an underscore
            MAX_SPEED = 120         # UPPER_CASE: a constant (lesson 5)

            # 2nd_player = "Bo"     -> SyntaxError: starts with a digit
            # user-name = "ana"     -> SyntaxError: hyphen
            # class = "5A"          -> SyntaxError: keyword
        '''),
        notes=[
            "Allowed characters: letters, digits, `_`. First character: a letter or `_`.",
            "Variables: `snake_case`. Constants: `UPPER_CASE`. Classes (Module 13): `PascalCase`.",
            "Don't use built-in names (`print`, `input`, `sum`, `max`, `type`, `len`, `list`) for variables.",
            "Avoid single letters except for short, obvious uses; never use `l`, `O` or `I` alone (they look like 1 and 0).",
        ],
    ),
    explanation=[
        dict(heading="The hard rules", body=P("""
            Letters, digits and underscores only; not starting with a digit; not a keyword. Python 3 also allows letters from other alphabets, so `café` and `größe` are valid, but most teams stick to plain English letters so everyone can type them.

            `"total$".isidentifier()` is `False` because of the `$`. `"3d_model".isidentifier()` is `False` because of the first digit.
        """)),
        dict(heading="Case sensitivity", body=P("""
            `score`, `Score` and `SCORE` can exist side by side as three different variables. That's legal but confusing. Pick one style and stick to it: lower case for variables.
        """)),
        dict(heading="snake_case and other styles", body=P("""
            PEP 8 recommends:

            - `snake_case` for variables and functions: `first_name`, `total_cost`.
            - `UPPER_CASE` for constants: `MAX_SIZE`, `PI`.
            - `PascalCase` for classes: `BankAccount` (Module 13).

            `camelCase` (`firstName`) is common in JavaScript and Java, but in Python it looks out of place.
        """)),
        dict(heading="Meaningful names", body=P("""
            A good name says what the value **is**, with units if they matter: `price_per_kg`, `distance_km`, `age_years`. It's worth a few extra letters.

            Short names are fine where the meaning is obvious and the scope is tiny, such as `x` and `y` for coordinates. Avoid vague names like `data`, `thing`, `temp2` and `value` when something more specific fits.
        """)),
        dict(heading="Shadowing built-ins", body=P("""
            If you write `sum = 10 + 20`, the name `sum` now means 30, and the built-in `sum()` function is hidden. A later `sum([1, 2, 3])` fails with `TypeError: 'int' object is not callable`. The fix is to pick another name, such as `total`.

            The same happens with `print`, `input`, `type`, `list`, `max`, `min` and `len`. If your editor colours a name differently, it may be a built-in.
        """)),
    ],
    examples=[
        example("Valid names", '''
            first_name = "Ana"
            age2 = 30
            _secret = "shh"
            print(first_name, age2, _secret)
        ''', "Ana 30 shh", [
            "snake_case: lower-case words joined by an underscore.",
            "Digits are allowed, just not at the start.",
            "A name may start with an underscore.",
            "All three names work.",
        ]),
        example("Checking names with isidentifier()", '''
            print("total_cost".isidentifier())
            print("2nd_place".isidentifier())
            print("my-name".isidentifier())
        ''', "True\nFalse\nFalse", [
            "Letters and an underscore: a valid name.",
            "Starts with a digit: not valid.",
            "Contains a hyphen: not valid (Python would read it as a minus).",
        ]),
        example("Three different names", '''
            score = 1
            Score = 2
            SCORE = 3
            print(score, Score, SCORE)
        ''', "1 2 3", [
            "All lower case.",
            "A capital S makes a different name.",
            "All capitals: a third name.",
            "Three separate values. Legal, but confusing: avoid it.",
        ]),
        example("Names that explain themselves", '''
            hours_per_week = 10
            weeks = 36
            total_hours = hours_per_week * weeks
            print("Total study hours:", total_hours)
        ''', "Total study hours: 360", [
            "The name says exactly what the number means.",
            "Number of weeks in the course.",
            "The calculation reads like a sentence.",
            "Shows the result with a label.",
        ]),
        example("Hiding a built-in by accident", '''
            print("Before")
            print = "oops"
            del print
            print("print works again")
        ''', "Before\nprint works again", [
            "The built-in print() works.",
            "Now the name `print` refers to text, hiding the built-in function. Calling `print()` here would fail.",
            "`del` removes our variable, so the name `print` finds the built-in again.",
            "Back to normal.",
        ], note="In real code, simply never use built-in names for your variables; you won't need `del`."),
    ],
    applications=[
        dict(title="Code reviews", body="Reviewers regularly ask for names to be clearer before code is accepted into a project."),
        dict(title="Data analysis", body="Column-like names such as `monthly_revenue_eur` make notebooks understandable to colleagues who didn't write them."),
        dict(title="Linters", body="Tools such as pylint and ruff warn about camelCase variables, single-letter names and shadowed built-ins."),
        dict(title="APIs and libraries", body="Well-named variables and functions in libraries such as pandas make them easy to learn from their names alone."),
    ],
    comparison=dict(
        title="Naming styles",
        intro="Different styles are used for different kinds of names in Python.",
        columns=["Style", "Example", "Used for in Python"],
        rows=[
            ["snake_case", "`total_price`", "Variables and functions"],
            ["UPPER_CASE", "`MAX_SPEED`", "Constants"],
            ["PascalCase", "`BankAccount`", "Classes"],
            ["camelCase", "`totalPrice`", "Not used in Python (common in JavaScript)"],
            ["_leading_underscore", "`_cache`", "Names meant for internal use"],
        ],
    ),
    mistakes=[
        mistake("Starting with a digit", '''
            2nd_player = "Bo"
        ''', '''
            second_player = "Bo"
        ''', "Names can't start with a digit: `SyntaxError: invalid decimal literal`."),
        mistake("A hyphen instead of an underscore", '''
            user-name = "ana99"
        ''', '''
            user_name = "ana99"
        ''', "Python reads `user-name` as `user minus name`: `SyntaxError: cannot assign to expression`."),
        mistake("Using a keyword", '''
            class = "5A"
        ''', '''
            class_name = "5A"
        ''', "`class` is a keyword: `SyntaxError: invalid syntax`. Add a word to make a new name."),
        mistake("Shadowing a built-in", '''
            sum = 10 + 20
            print(sum([1, 2, 3]))
        ''', '''
            total = 10 + 20
            print(sum([1, 2, 3]))
        ''', "After `sum = 30`, calling `sum(...)` means calling 30: `TypeError: 'int' object is not callable`."),
    ],
    best=[
        "Use snake_case for variables: `first_name`, `total_cost`.",
        "Make names say what the value is, including units: `distance_km`.",
        "Never use built-in names (`sum`, `list`, `type`, `input`, `print`) as variables.",
        "Avoid names that differ only by capital letters.",
        "Prefer plain English letters so everyone can type your names.",
    ],
    summary=[
        "Names use letters, digits and underscores, can't start with a digit and can't be keywords.",
        "Names are case-sensitive.",
        "Python style: `snake_case` variables, `UPPER_CASE` constants, `PascalCase` classes.",
        "`str.isidentifier()` and `keyword.iskeyword()` check names.",
        "Reusing a built-in name hides the built-in (shadowing).",
    ],
    quiz=[
        choice("Which is a valid variable name?", ["total_2", "2total", "total-2", "total 2"], 0,
               "Letters, digits and underscores, not starting with a digit.",
               whys={1: "Names can't start with a digit.", 2: "A hyphen is read as minus.", 3: "A space splits it into two names."}, topic="Naming rules"),
        choice("Which name follows Python's style for variables?", ["first_name", "firstName", "FirstName", "FIRST_NAME"], 0,
               "PEP 8 uses snake_case for variables.",
               whys={1: "camelCase is common in other languages, not Python.", 2: "PascalCase is for classes.", 3: "UPPER_CASE is for constants."}, topic="Naming style"),
        output('''
            apple = 1
            Apple = 2
            print(apple + Apple)
        ''', ["3", "2", "4"], 0, "`apple` and `Apple` are two different variables: 1 + 2.",
            whys={1: "apple (1) is not replaced by Apple: they are different names.", 2: "Each name has its own value: 1 and 2."}, topic="Case sensitivity"),
        output('''
            print("my_var".isidentifier())
            print("my var".isidentifier())
        ''', ["True\nFalse", "False\nTrue", "True\nTrue"], 0, "Underscores are allowed; spaces aren't.",
            whys={1: "my_var is a perfectly valid name.", 2: "A space isn't allowed in a name."}, topic="Checking names"),
        error('''
            winner = "Ana"
            1st_place = "Bo"
            print(winner)
        ''', 1, "Line 2's name starts with a digit, a SyntaxError found before anything runs.", raises="SyntaxError", topic="Naming rules"),
        error('''
            room = 12
            class = "5A"
            print(room)
        ''', 1, "`class` is a keyword and can't be a variable name.", raises="SyntaxError", topic="Keywords"),
        blanks("Complete the name so the program prints `15`.", '''
            total___cost = 15
            print(total_cost)
        ''', ["_", "-", ".", "$"], ["_"], "Only the underscore joins words in a name.", expect="15", topic="Naming rules"),
        match([["snake_case", "Variables and functions"], ["UPPER_CASE", "Constants"], ["PascalCase", "Classes"], ["camelCase", "Not Python style"]],
              prompt="Match each naming style to where it's used.", topic="Naming style"),
        arrange("Arrange the lines so the program prints `Total: 30`.", ["price_per_item = 6", "item_count = 5", 'print("Total:", price_per_item * item_count)'],
                "Create both variables, then use them.", expect="Total: 30", topic="Meaningful names"),
        write("Create a variable `favourite_food` holding `\"pizza\"` and print it.", "pizza", '''
            favourite_food = "pizza"
            print(favourite_food)
        ''', "favourite_food = \"pizza\"", topic="Naming rules"),
    ],
    tasks=[
        task("easy", "Snake case", "Store `\"Ana Garcia\"` in a variable called `full_name` and print it.",
             requirements=["The variable is called `full_name`."], constraints=NAMES, starter="",
             solution='full_name = "Ana Garcia"\nprint(full_name)', out="Ana Garcia", tests=[T("creates full_name", "'full_name' in _assigned()", True)],
             hints=["Join the words with an underscore.", "print(full_name)"]),
        task("easy", "Valid or not?", "Use `isidentifier()` to check four candidate names, one per line: `user_name`, `user name`, `2fast`, `_hidden`.\n\n```\nTrue\nFalse\nFalse\nTrue\n```",
             requirements=["Four `isidentifier()` calls."], constraints=NAMES, starter="",
             solution='print("user_name".isidentifier())\nprint("user name".isidentifier())\nprint("2fast".isidentifier())\nprint("_hidden".isidentifier())',
             out="True\nFalse\nFalse\nTrue", tests=[T("four checks", "_calls('isidentifier')", 4, hidden=True)],
             hints=["\"user_name\".isidentifier()", "Print each answer."]),
        task("easy", "Meaningful names", "Cheese costs 3.2 per kg and you buy 2.5 kg. Use the variables `price_per_kg`, `kilograms` and `total_price`, and print:\n\n```\nTotal price: 8.0\n```",
             requirements=["Exactly these three names.", "Python calculates the total."], constraints=NAMES, starter="",
             solution='price_per_kg = 3.2\nkilograms = 2.5\ntotal_price = price_per_kg * kilograms\nprint("Total price:", total_price)', out="Total price: 8.0",
             tests=[T("uses the three names", "{'price_per_kg', 'kilograms', 'total_price'} <= set(_assigned())", True), T("Python calculates", "_typed(8.0, 8)", False, hidden=True)],
             hints=["total_price = price_per_kg * kilograms", "print(\"Total price:\", total_price)"]),
        task("easy", "Three different names", "Show that names are case-sensitive: create `score = 1`, `Score = 2` and `SCORE = 3` and print all three on one line:\n\n```\n1 2 3\n```",
             requirements=["Three variables that differ only in capital letters."], constraints=NAMES, starter="",
             solution='score = 1\nScore = 2\nSCORE = 3\nprint(score, Score, SCORE)', out="1 2 3",
             tests=[T("three names", "{'score', 'Score', 'SCORE'} <= set(_assigned())", True)], hints=["Each spelling is a separate variable.", "print(score, Score, SCORE)"]),
        task("easy", "Avoid the keyword", "`class` is a keyword, so you can't use it as a name. Store `\"5A\"` in a variable called `class_name` and print:\n\n```\nClass: 5A\n```",
             requirements=["The variable is called `class_name`."], constraints=NAMES, starter="",
             solution='class_name = "5A"\nprint("Class:", class_name)', out="Class: 5A", tests=[T("creates class_name", "'class_name' in _assigned()", True)],
             hints=["class_name = \"5A\"", "print(\"Class:\", class_name)"]),
        task("intermediate", "Rename for clarity", "This program works, but its names say nothing. Rename `a`, `b` and `c` to `width`, `height` and `area` without changing the output:\n\n```\nArea: 24\n```",
             requirements=["No single-letter names.", "Use `width`, `height` and `area`."], constraints=NAMES, starter='a = 6\nb = 4\nc = a * b\nprint("Area:", c)\n',
             solution='width = 6\nheight = 4\narea = width * height\nprint("Area:", area)', out="Area: 24",
             tests=[T("meaningful names", "{'width', 'height', 'area'} <= set(_assigned())", True), T("no single-letter names", "all(len(n) > 1 for n in _assigned())", True, hidden=True)],
             hints=["Rename each variable everywhere it's used.", "c is the area."]),
        task("intermediate", "Keyword or name?", "Print whether each word is a keyword: `lambda`, `lambda_`, `pass`, `passed`. Adding an underscore or letters is a common way to turn a keyword into a usable name.\n\n```\nTrue\nFalse\nTrue\nFalse\n```",
             requirements=["Four `keyword.iskeyword()` calls."], constraints=NAMES, starter="import keyword\n",
             solution='import keyword\nprint(keyword.iskeyword("lambda"))\nprint(keyword.iskeyword("lambda_"))\nprint(keyword.iskeyword("pass"))\nprint(keyword.iskeyword("passed"))',
             out="True\nFalse\nTrue\nFalse", tests=[T("four checks", "_calls('iskeyword')", 4, hidden=True)],
             hints=["keyword.iskeyword(\"lambda\")", "Print each answer on its own line."]),
        task("intermediate", "Two checks per name", "A usable name must pass `isidentifier()` **and** not be a keyword. For `for` and then `for_each`, print both checks on one line:\n\n```\nfor True True\nfor_each True False\n```",
             requirements=["Use both `isidentifier()` and `keyword.iskeyword()` for each word."], constraints=NAMES, starter="import keyword\n",
             solution='import keyword\nprint("for", "for".isidentifier(), keyword.iskeyword("for"))\nprint("for_each", "for_each".isidentifier(), keyword.iskeyword("for_each"))',
             out="for True True\nfor_each True False", tests=[T("both checks twice", "_calls('isidentifier') == 2 and _calls('iskeyword') == 2", True, hidden=True)],
             hints=["print(\"for\", \"for\".isidentifier(), keyword.iskeyword(\"for\"))", "`for` passes the first check but is a keyword."]),
        task("intermediate", "From camelCase to snake_case", "This program uses JavaScript-style names. Rename them to Python style (`first_name`, `last_name`) without changing the output:\n\n```\nAna Garcia\n```",
             requirements=["All names in snake_case (lower case)."], constraints=NAMES, starter='firstName = "Ana"\nlastName = "Garcia"\nprint(firstName, lastName)\n',
             solution='first_name = "Ana"\nlast_name = "Garcia"\nprint(first_name, last_name)', out="Ana Garcia",
             tests=[T("snake_case names", "all(n == n.lower() for n in _assigned())", True), T("uses first_name", "'first_name' in _assigned()", True, hidden=True)],
             hints=["firstName becomes first_name.", "Rename every use, including inside print()."]),
        task("intermediate", "Numbered players", "Digits are allowed after the first character. Create `player1 = \"Ana\"` and `player2 = \"Bo\"` and print:\n\n```\nAna vs Bo\n```",
             requirements=["Variables `player1` and `player2`."], constraints=NAMES, starter="",
             solution='player1 = "Ana"\nplayer2 = "Bo"\nprint(player1, "vs", player2)', out="Ana vs Bo",
             tests=[T("creates both players", "{'player1', 'player2'} <= set(_assigned())", True), T("uses the variables", "_quoted('Ana vs')", False, hidden=True)],
             hints=["print(player1, \"vs\", player2)", "The digit comes at the end of the name."]),
        task("advanced", "Name inspector", "Check six candidate names with `isidentifier()`, one per line: `total`, `total$`, `__init__`, `café`, `3d_model`, `model_3d`.\n\n```\nTrue\nFalse\nTrue\nTrue\nFalse\nTrue\n```\n\nSurprised by `café`? Python 3 allows letters from any alphabet.",
             requirements=["Six `isidentifier()` calls."], constraints=NAMES, starter="",
             solution='print("total".isidentifier())\nprint("total$".isidentifier())\nprint("__init__".isidentifier())\nprint("café".isidentifier())\nprint("3d_model".isidentifier())\nprint("model_3d".isidentifier())',
             out="True\nFalse\nTrue\nTrue\nFalse\nTrue", sample_lines=2, tests=[T("six checks", "_calls('isidentifier')", 6, hidden=True)],
             hints=["\"total$\" has a symbol that isn't allowed.", "A digit is fine at the end but not at the start."]),
        task("advanced", "Don't shadow sum", "This program hides the built-in `sum()` and then crashes. Rename the variable (not the function) so it prints:\n\n```\n30\n6\n```",
             requirements=["Don't assign to `sum`.", "Keep `sum([1, 2, 3])`."], constraints=NAMES, starter='sum = 10 + 20\nprint(sum)\nprint(sum([1, 2, 3]))\n',
             solution='total = 10 + 20\nprint(total)\nprint(sum([1, 2, 3]))', out="30\n6",
             tests=[T("doesn't shadow sum", "'sum' in _assigned()", False, hidden=True), T("still uses sum()", "_calls('sum')", 1, hidden=True)],
             hints=["The error is `'int' object is not callable`.", "Call the variable total instead."]),
        task("advanced", "Readable recipe", "Write a recipe calculation with descriptive snake_case names (at least 4 letters each): 300 g of flour shared over 4 servings. Print:\n\n```\nFlour per serving: 75.0 g\n```",
             requirements=["Every variable name is lower case and at least 4 characters.", "At least three variables.", "Python calculates 75.0."], constraints=NAMES, starter="",
             solution='flour_grams = 300\nservings = 4\ngrams_per_serving = flour_grams / servings\nprint("Flour per serving:", grams_per_serving, "g")', out="Flour per serving: 75.0 g",
             tests=[T("descriptive names", "all(len(n) >= 4 and n == n.lower() for n in _assigned()) and len(set(_assigned())) >= 3", True),
                    T("Python calculates", "_typed(75.0, 75)", False, hidden=True)],
             hints=["flour_grams, servings, grams_per_serving", "Divide with /"]),
        task("debugging", "Fix: starts with a digit", "This program stops with a `SyntaxError`. Rename the variable to `second_player` so it prints `Bo`.",
             requirements=["Use the name `second_player`."], constraints=NAMES, starter='2nd_player = "Bo"\nprint(2nd_player)\n',
             solution='second_player = "Bo"\nprint(second_player)', out="Bo", tests=[T("uses second_player", "'second_player' in _assigned()", True, hidden=True)],
             hints=["Names can't start with a digit.", "Rename it in both lines."]),
        task("debugging", "Fix: hyphen", "This program stops with a `SyntaxError`. Fix the name so it prints `ana99`.",
             requirements=["Use an underscore instead of the hyphen."], constraints=NAMES, starter='user-name = "ana99"\nprint(user-name)\n',
             solution='user_name = "ana99"\nprint(user_name)', out="ana99", tests=[T("uses user_name", "'user_name' in _assigned()", True, hidden=True)],
             hints=["Python reads - as minus.", "user_name"]),
        task("real-world", "Gym membership", "A gym charges 35 per month for 12 months plus a joining fee of 20. Students get 10% off the yearly cost. Use clear snake_case names for every value and round money to 2 decimals:\n\n```\nYearly cost: 440\nWith student discount: 396.0\n```",
             requirements=["At least five variables, all snake_case.", "Python calculates both totals."], constraints=NAMES, starter="",
             solution='monthly_fee = 35\nmonths = 12\njoining_fee = 20\nstudent_discount = 0.10\nyearly_cost = monthly_fee * months + joining_fee\ndiscounted_cost = round(yearly_cost * (1 - student_discount), 2)\nprint("Yearly cost:", yearly_cost)\nprint("With student discount:", discounted_cost)',
             out="Yearly cost: 440\nWith student discount: 396.0",
             tests=[T("five or more variables", "len(set(_assigned())) >= 5", True, hidden=True), T("snake_case names", "all(n == n.lower() and len(n) > 1 for n in _assigned())", True, hidden=True),
                    T("Python calculates", "_typed(440, 396.0, 396)", False, hidden=True)],
             hints=["yearly_cost = monthly_fee * months + joining_fee", "Multiply by (1 - student_discount) for 10% off."]),
    ],
    challenge=challenge("Intermediate", "Can I use this name?",
        "For each candidate name, print the word, whether it passes `isidentifier()`, and whether it's a keyword. Start with a header line:\n\n```\nword: identifier? keyword?\nscore: True False\nfor: True True\n2nd: False False\nmy_list: True False\nNone: True True\n```\n\nOnly names showing `True False` can be used as variables.",
        requirements=["Six lines exactly.", "Five `isidentifier()` and five `keyword.iskeyword()` calls."], constraints=NAMES, starter="import keyword\n",
        solution='import keyword\nprint("word: identifier? keyword?")\nprint("score:", "score".isidentifier(), keyword.iskeyword("score"))\nprint("for:", "for".isidentifier(), keyword.iskeyword("for"))\nprint("2nd:", "2nd".isidentifier(), keyword.iskeyword("2nd"))\nprint("my_list:", "my_list".isidentifier(), keyword.iskeyword("my_list"))\nprint("None:", "None".isidentifier(), keyword.iskeyword("None"))',
        out="word: identifier? keyword?\nscore: True False\nfor: True True\n2nd: False False\nmy_list: True False\nNone: True True", sample_lines=2,
        tests=[T("five identifier checks", "_calls('isidentifier')", 5, hidden=True), T("five keyword checks", "_calls('iskeyword')", 5, hidden=True)],
        hints=["print(\"score:\", \"score\".isidentifier(), keyword.iskeyword(\"score\"))", "`None` is a keyword, like True and False."]),
)

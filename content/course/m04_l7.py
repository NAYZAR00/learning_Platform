"""Module 04, lesson 7: Operator precedence."""
from lib import *

PRE = ["Use what you know so far: all the operators from this module, brackets, casting and `round()`.",
       "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]

L7 = lesson(
    title="Operator precedence",
    minutes=45,
    objectives=[
        "List Python's operators from highest to lowest priority.",
        "Predict the result of expressions that mix several operators.",
        "Explain associativity: left to right, except `**`.",
        "Use brackets to make the order of operations clear.",
        "Fix bugs caused by the wrong order of operations.",
    ],
    intro=P("""
        What is `2 + 3 * 4`? If you work left to right you get 20; a maths teacher would say 14. Python agrees with the maths teacher.

        When an expression has several operators, **operator precedence** decides which runs first. You've now met all the everyday operators: arithmetic, comparison, logical, identity and membership. This lesson puts them in one table, so you can read any expression and know exactly what Python will do.
    """),
    definition=P("""
        **Operator precedence** is the order in which Python applies operators in an expression. Operators higher in the table run first.

        | Priority | Operators | Kind |
        |---|---|---|
        | 1 (highest) | `( )` | brackets |
        | 2 | `**` | power |
        | 3 | `+x`, `-x` | unary plus and minus |
        | 4 | `*`, `/`, `//`, `%` | multiply and divide |
        | 5 | `+`, `-` | add and subtract |
        | 6 | `==`, `!=`, `<`, `>`, `<=`, `>=`, `is`, `is not`, `in`, `not in` | comparisons |
        | 7 | `not` | logical not |
        | 8 | `and` | logical and |
        | 9 | `or` | logical or |
        | 10 (lowest) | `:=` | assignment expression |

        **Associativity** decides the order between operators of the **same** priority: left to right for all of them except `**`, which goes right to left.
    """),
    why=P("""
        - **Correct answers.** Most calculation bugs are order-of-operations bugs: `a + b / 2` is not an average.
        - **Reading code.** You'll read expressions others wrote and need to know what they do.
        - **Correct conditions.** `and` before `or` changes which rule a program follows.
        - **Clear code.** Knowing the rules tells you where brackets are needed, and where adding them helps readers anyway.
    """),
    how=P("""
        Python reads the whole expression, then applies the operator with the highest priority first, using its neighbours as operands, and repeats until one value is left.

        ```
        2 + 3 * 4 ** 2
        2 + 3 * 16        # ** first
        2 + 48            # then *
        50                # then +
        ```

        Some details:

        - `**` binds tighter than a minus sign on its left: `-2 ** 2` is `-(2 ** 2)`, which is `-4`. Write `(-2) ** 2` for 4.
        - `**` is right-associative: `2 ** 3 ** 2` is `2 ** 9`, which is `512`.
        - Same-priority operators otherwise go left to right: `100 / 10 / 5` is `(100 / 10) / 5`, `2.0`.
        - Comparisons are all at one level and chain: `a < b == c` means `a < b and b == c`.
        - Arithmetic happens before comparisons, which happen before logic, so `x + 1 > 5 and y < 3` needs no brackets.

        (Python also has bitwise operators such as `&`, `|`, `^`, `<<` between arithmetic and comparisons; you won't need them in this course.)
    """),
    syntax=dict(
        code=D('''
            print(2 + 3 * 4)          # 14   * before +
            print((2 + 3) * 4)        # 20   brackets first
            print(-2 ** 2)            # -4   ** before unary minus
            print(2 ** 3 ** 2)        # 512  ** goes right to left
            print(100 / 10 / 5)       # 2.0  others go left to right

            x = 7
            print(x > 5 and x < 10 or x == 0)       # True: and before or
            print((x > 5 and x < 10) or x == 0)     # same, but clearer
        '''),
        notes=[
            "Brackets always win: use them when in doubt.",
            "`**` > unary `-` > `* / // %` > `+ -` > comparisons > `not` > `and` > `or`.",
            "Everything is left to right except `**`.",
            "Brackets that make code clearer are good, even when they're not needed.",
        ],
    ),
    explanation=[
        dict(heading="Arithmetic order", body=P("""
            Python follows the order you learned in maths (often remembered as BODMAS, BIDMAS or PEMDAS): **B**rackets, **O**rders (powers), **D**ivision and **M**ultiplication, **A**ddition and **S**ubtraction.

            Multiplication and division share a level, so `12 / 3 * 2` goes left to right: `(12 / 3) * 2` is `8.0`, not `2.0`.
        """)),
        dict(heading="The power operator", body=P("""
            `**` is special in two ways:

            1. It binds tighter than a unary minus **on its left**: `-3 ** 2` is `-9`. Bracket the base for a negative base: `(-3) ** 2` is `9`.
            2. It's right-associative, as in maths: `2 ** 3 ** 2` means `2 ** (3 ** 2)`.

            A minus on its **right** works as expected: `2 ** -1` is `0.5`.
        """)),
        dict(heading="Comparisons and logic", body=P("""
            Arithmetic is finished before comparisons, and comparisons before logic:

            ```
            total + delivery > 50 and not express
            # ((total + delivery) > 50) and (not express)
            ```

            Among the logical operators: `not` first, then `and`, then `or`. So `a or b and c` is `a or (b and c)`. If you meant `(a or b) and c`, you must write the brackets.
        """)),
        dict(heading="Brackets for meaning and for readers", body=P("""
            Brackets change the order: `(a + b) / 2` is an average, `a + b / 2` isn't.

            Brackets also help readers even when they don't change anything: `(age >= 65) or (student and total > 20)` is easier to check than the bare version. Don't overdo it; `((x))` is just noise.
        """)),
        dict(heading="Working an expression by hand", body=P("""
            To evaluate a tricky expression, rewrite it step by step, doing the highest-priority operator each time:

            ```
            not 1 + 1 == 2 or 3 > 4
            not 2 == 2 or 3 > 4          # + first
            not True or False            # comparisons
            False or False               # not
            False                        # or
            ```
        """)),
    ],
    examples=[
        example("Multiplication first", '''
            print(2 + 3 * 4, (2 + 3) * 4)
        ''', "14 20", [
            "Without brackets 3 * 4 goes first; with them, 2 + 3 does.",
        ]),
        example("Power binds tightest", '''
            print(-2 ** 2, (-2) ** 2)
        ''', "-4 4", [
            "-2 ** 2 is -(2 ** 2); the bracketed version squares -2.",
        ]),
        example("Right to left for **", '''
            print(2 ** 3 ** 2, (2 ** 3) ** 2)
        ''', "512 64", [
            "2 ** (3 ** 2) is 2 ** 9; forcing the left pair first gives 8 ** 2.",
        ]),
        example("Left to right for the rest", '''
            print(100 / 10 / 5, 10 - 4 - 3)
            print(12 / 3 * 2)
        ''', "2.0 3\n8.0", [
            "(100 / 10) / 5 and (10 - 4) - 3.",
            "/ and * share a level: (12 / 3) * 2.",
        ]),
        example("Logic comes last", '''
            x = 7
            print(x > 5 and x < 10 or x == 0)
            print(not x > 5 + 3)
        ''', "True\nTrue", [
            "A number to test.",
            "(x > 5 and x < 10) or (x == 0): the and part is True.",
            "5 + 3 first, then 7 > 8 is False, then not makes it True.",
        ]),
    ],
    applications=[
        dict(title="Formulas", body="Physics, finance and geometry formulas must be bracketed correctly when typed into code."),
        dict(title="Spreadsheets", body="Spreadsheet formulas follow nearly the same rules; mistakes there come from the same order-of-operations errors."),
        dict(title="Business rules", body="Discount and access rules mix `and` and `or`; brackets make the intended rule explicit."),
        dict(title="Code review", body="Reviewers often ask for brackets in complex expressions so the meaning is obvious."),
    ],
    comparison=dict(
        title="Same numbers, different order",
        intro="Brackets and precedence change the result.",
        columns=["Expression", "Result", "Order"],
        rows=[
            ["`2 + 3 * 4`", "`14`", "* then +"],
            ["`(2 + 3) * 4`", "`20`", "brackets then *"],
            ["`-3 ** 2`", "`-9`", "** then minus"],
            ["`(-3) ** 2`", "`9`", "minus then **"],
            ["`2 ** 3 ** 2`", "`512`", "right to left"],
            ["`True or False and False`", "`True`", "and then or"],
        ],
    ),
    mistakes=[
        mistake("Average without brackets", '''
            average = a + b / 2
        ''', '''
            average = (a + b) / 2
        ''', "Division happens before addition. Bracket the sum."),
        mistake("Squaring a negative number", '''
            print(-4 ** 2)   # -16
        ''', '''
            print((-4) ** 2)  # 16
        ''', "`**` runs before the minus sign."),
        mistake("Mixing and and or", '''
            can_enter = member or age >= 18 and has_ticket
        ''', '''
            can_enter = (member or age >= 18) and has_ticket
        ''', "`and` runs first, so a member gets in without a ticket. Bracket the `or` part."),
        mistake("Dividing by a product", '''
            per_item = total / count * 2   # (total / count) * 2
        ''', '''
            per_item = total / (count * 2)
        ''', "`/` and `*` go left to right. Bracket the divisor."),
    ],
    best=[
        "Bracket sums and differences that should run first.",
        "Bracket negative bases: `(-x) ** 2`.",
        "Add brackets when mixing `and` and `or`.",
        "Split long formulas into named steps.",
        "Check formulas with a value you can work out by hand.",
    ],
    summary=[
        "Precedence decides which operator runs first.",
        "Order: brackets, `**`, unary minus, `* / // %`, `+ -`, comparisons, `not`, `and`, `or`.",
        "Same-level operators go left to right, except `**`.",
        "`-2 ** 2` is `-4`; `2 ** 3 ** 2` is `512`.",
        "Use brackets to change the order and to make it clear.",
    ],
    quiz=[
        choice("In `a + b * c ** d`, which operator runs first?", ["**", "*", "+", "They run left to right"], 0,
               "** has the highest priority of these.",
               whys={1: "* comes after **.", 2: "+ comes last.", 3: "Precedence decides, not position."}, topic="Arithmetic order"),
        output('''
            print(10 - 2 * 3)
        ''', ["4", "24", "-4"], 0, "2 * 3 first, then 10 - 6.",
            whys={1: "* runs before -.", 2: "10 - 6 is 4."}, topic="Arithmetic order"),
        output('''
            print(2 ** 2 ** 3)
        ''', ["256", "64", "12"], 0, "Right to left: 2 ** (2 ** 3) is 2 ** 8.",
            whys={1: "** goes right to left, not left to right.", 2: "** is a power, not multiplication."}, topic="The power operator"),
        output('''
            print(-3 ** 2)
        ''', ["-9", "9", "-6"], 0, "** before the minus: -(3 ** 2).",
            whys={1: "The minus is applied after the power.", 2: "** is a power."}, topic="The power operator"),
        output('''
            print(20 / 4 * 2)
        ''', ["10.0", "2.5", "10"], 0, "/ and * share a level: (20 / 4) * 2.",
            whys={1: "Left to right, not 20 / (4 * 2).", 2: "/ makes the result a float."}, topic="Arithmetic order"),
        error('''
            a = 5
            print((a + 3 * 2)
        ''', 1, "A bracket is opened but never closed.", raises="SyntaxError", topic="Brackets for meaning and for readers"),
        blanks("Complete the code so it prints `64`.", '''
            print((2 ___ 3) ** 2)
        ''', ["**", "*", "+", "//"], ["**"], "(2 ** 3) ** 2 is 8 ** 2.", expect="64", topic="The power operator"),
        match([["**", "Highest arithmetic priority"], ["* / // %", "Before + and -"], ["not", "Before and"], ["or", "Lowest of the logical operators"]],
              prompt="Match each operator group to its place in the order.", topic="Comparisons and logic"),
        arrange("Arrange the lines so the program prints `6.0`.", ["a, b = 4, 8", "average = (a + b) / 2", "print(average)"],
                "Set the values, bracket the sum, then print.", expect="6.0", topic="Brackets for meaning and for readers"),
        write("Print 2 plus 3, multiplied by 4, using brackets.", "20", '''
            print((2 + 3) * 4)
        ''', "print((2 + 3) * 4)", topic="Brackets for meaning and for readers"),
    ],
    tasks=[
        task("easy", "Brackets change it", "Print `2 + 3 * 4`, then `(2 + 3) * 4`:\n\n```\n14\n20\n```",
             requirements=["Two lines."], constraints=PRE, starter="",
             solution='print(2 + 3 * 4)\nprint((2 + 3) * 4)', out="14\n20", tests=[T("Python calculates", "_typed(14, 20)", False, hidden=True)], hints=["* runs first.", "Brackets run before *."]),
        task("easy", "Negative squares", "Print `-5 ** 2` and `(-5) ** 2` on one line:\n\n```\n-25 25\n```",
             requirements=["One line."], constraints=PRE, starter="",
             solution='print(-5 ** 2, (-5) ** 2)', out="-25 25", hints=["** runs before the minus.", "Bracket the base."]),
        task("easy", "Power tower", "Print `2 ** 3 ** 2` and `(2 ** 3) ** 2` on one line:\n\n```\n512 64\n```",
             requirements=["One line."], constraints=PRE, starter="",
             solution='print(2 ** 3 ** 2, (2 ** 3) ** 2)', out="512 64", hints=["** goes right to left.", "Brackets force the left pair first."]),
        task("easy", "Left to right", "Print `100 / 10 / 5` and `100 / (10 / 5)` on one line:\n\n```\n2.0 50.0\n```",
             requirements=["One line."], constraints=PRE, starter="",
             solution='print(100 / 10 / 5, 100 / (10 / 5))', out="2.0 50.0", hints=["Same-level operators go left to right.", "Brackets change it."]),
        task("easy", "Make it 19", "Add brackets to `2 + 3 * 4 - 1` (keep the numbers and operators in the same order) so it prints:\n\n```\n19\n```",
             requirements=["Only add brackets."], constraints=PRE, starter="print(2 + 3 * 4 - 1)\n",
             solution='print((2 + 3) * 4 - 1)', out="19",
             tests=[T("same numbers and operators", "_SOURCE.replace('(', '').replace(')', '').replace(' ', '').replace('print', '').strip()", "2+3*4-1", hidden=True)],
             hints=["Which addition should happen first?", "(2 + 3) * 4 is 20."]),
        task("intermediate", "Celsius to Fahrenheit", "Ask for a temperature in Celsius and print it in Fahrenheit, `c * 9 / 5 + 32`:\n\n```\nCelsius: 25\nFahrenheit: 77.0\n```",
             requirements=["One expression."], constraints=PRE + INP, starter="", stdin="25\n",
             solution='c = float(input("Celsius: "))\nprint("Fahrenheit:", c * 9 / 5 + 32)', out="Celsius: 25\nFahrenheit: 77.0",
             tests=[T("works for -40", "run_program('-40\\n')", "Celsius: -40\nFahrenheit: -40.0", hidden=True), T("works for 100", "run_program('100\\n')", "Celsius: 100\nFahrenheit: 212.0", hidden=True)],
             hints=["c * 9 / 5 + 32 needs no brackets.", "Use float()."]),
        task("intermediate", "Fahrenheit to Celsius", "Ask for a temperature in Fahrenheit and print it in Celsius, `(f - 32) * 5 / 9`, rounded to 1 decimal:\n\n```\nFahrenheit: 98.6\nCelsius: 37.0\n```",
             requirements=["Bracket the subtraction."], constraints=PRE + INP, starter="", stdin="98.6\n",
             solution='f = float(input("Fahrenheit: "))\nprint("Celsius:", round((f - 32) * 5 / 9, 1))', out="Fahrenheit: 98.6\nCelsius: 37.0",
             tests=[T("works for 32", "run_program('32\\n')", "Fahrenheit: 32\nCelsius: 0.0", hidden=True), T("works for 212", "run_program('212\\n')", "Fahrenheit: 212\nCelsius: 100.0", hidden=True)],
             hints=["(f - 32) must happen first.", "round(..., 1)"]),
        task("intermediate", "Average of two", "Ask for two numbers and print their average:\n\n```\nA: 7\nB: 10\nAverage: 8.5\n```",
             requirements=["Bracket the sum."], constraints=PRE + INP, starter="", stdin="7\n10\n",
             solution='a = float(input("A: "))\nb = float(input("B: "))\nprint("Average:", (a + b) / 2)', out="A: 7\nB: 10\nAverage: 8.5", sample_lines=2,
             tests=[T("works for 3 and 3", "run_program('3\\n3\\n')", "A: 3\nB: 3\nAverage: 3.0", hidden=True), T("works for -2 and 6", "run_program('-2\\n6\\n')", "A: -2\nB: 6\nAverage: 2.0", hidden=True)],
             hints=["(a + b) / 2", "a + b / 2 halves only b."]),
        task("intermediate", "and before or", "With `age = 70`, `member = False` and `total = 10`, print `age >= 65 or member and total > 50`, then `(age >= 65 or member) and total > 50`:\n\n```\nTrue\nFalse\n```",
             requirements=["Two lines."], constraints=PRE, starter="age = 70\nmember = False\ntotal = 10\n",
             solution='age = 70\nmember = False\ntotal = 10\nprint(age >= 65 or member and total > 50)\nprint((age >= 65 or member) and total > 50)', out="True\nFalse",
             hints=["and runs first in the first line.", "Brackets make or run first."]),
        task("intermediate", "Discounted price", "Ask for a price and a discount percentage. Print the price to pay, `price - price * pct / 100`, rounded to 2 decimals:\n\n```\nPrice: 80\nDiscount (%): 15\nTo pay: 68.0\n```",
             requirements=["One expression."], constraints=PRE + INP, starter="", stdin="80\n15\n",
             solution='price = float(input("Price: "))\npct = float(input("Discount (%): "))\nprint("To pay:", round(price - price * pct / 100, 2))', out="Price: 80\nDiscount (%): 15\nTo pay: 68.0", sample_lines=2,
             tests=[T("works for 19.99 at 10%", "run_program('19.99\\n10\\n')", "Price: 19.99\nDiscount (%): 10\nTo pay: 17.99", hidden=True)],
             hints=["* and / run before -.", "No brackets needed."]),
        task("advanced", "Quadratic root", "Ask for whole numbers a, b and c and print one root of `ax² + bx + c = 0`: `(-b + (b ** 2 - 4 * a * c) ** 0.5) / (2 * a)`:\n\n```\na: 1\nb: -3\nc: 2\nRoot: 2.0\n```",
             requirements=["Bracket the numerator and the denominator."], constraints=PRE + INP, starter="", stdin="1\n-3\n2\n",
             solution='a = int(input("a: "))\nb = int(input("b: "))\nc = int(input("c: "))\nprint("Root:", (-b + (b ** 2 - 4 * a * c) ** 0.5) / (2 * a))', out="a: 1\nb: -3\nc: 2\nRoot: 2.0", sample_lines=2,
             tests=[T("works for 1, 2, 1", "run_program('1\\n2\\n1\\n')", "a: 1\nb: 2\nc: 1\nRoot: -1.0", hidden=True), T("works for 2, -4, -6", "run_program('2\\n-4\\n-6\\n')", "a: 2\nb: -4\nc: -6\nRoot: 3.0", hidden=True)],
             hints=["(b ** 2 - 4 * a * c) ** 0.5 is the square root part.", "Divide by (2 * a), with brackets."]),
        task("advanced", "Body mass index", "Ask for a weight in kg and a height in cm. Print the BMI, `weight / (height / 100) ** 2`, rounded to 1 decimal:\n\n```\nWeight (kg): 70\nHeight (cm): 175\nBMI: 22.9\n```",
             requirements=["Bracket the conversion to metres."], constraints=PRE + INP, starter="", stdin="70\n175\n",
             solution='weight = float(input("Weight (kg): "))\nheight = float(input("Height (cm): "))\nprint("BMI:", round(weight / (height / 100) ** 2, 1))', out="Weight (kg): 70\nHeight (cm): 175\nBMI: 22.9", sample_lines=2,
             tests=[T("works for 50 kg, 160 cm", "run_program('50\\n160\\n')", "Weight (kg): 50\nHeight (cm): 160\nBMI: 19.5", hidden=True)],
             hints=["(height / 100) ** 2", "Without brackets, ** would square only 100."]),
        task("advanced", "Fully bracketed", "Print `3 + 4 * 2 ** 2 - 6 / 3`. Then print the same expression with brackets showing every step Python takes, and whether the two are equal:\n\n```\n17.0\n17.0\nTrue\n```",
             requirements=["Bracket the power, the product and the division."], constraints=PRE, starter="",
             solution='plain = 3 + 4 * 2 ** 2 - 6 / 3\nbracketed = (3 + (4 * (2 ** 2))) - (6 / 3)\nprint(plain)\nprint(bracketed)\nprint(plain == bracketed)', out="17.0\n17.0\nTrue",
             tests=[T("brackets added", "_SOURCE.count('(') >= 7", True, hidden=True)], hints=["2 ** 2 first, then 4 * 4, then 6 / 3.", "(3 + (4 * (2 ** 2))) - (6 / 3)"]),
        task("debugging", "Fix: squaring -3", "This should print the square of -3 but prints -9. Fix it:\n\n```\nSquare of -3: 9\n```",
             requirements=["Keep `** 2`."], constraints=PRE, starter='print("Square of -3:", -3 ** 2)\n',
             solution='print("Square of -3:", (-3) ** 2)', out="Square of -3: 9", hints=["** runs before the minus.", "(-3) ** 2"]),
        task("debugging", "Fix: and before or", "You can enter if you're a member or an adult, and you must have a ticket. This lets in a member without a ticket. Fix it:\n\n```\nCan enter: False\n```",
             requirements=["Keep the variables."], constraints=PRE, starter='is_member = True\nage = 15\nhas_ticket = False\nprint("Can enter:", is_member or age >= 18 and has_ticket)\n',
             solution='is_member = True\nage = 15\nhas_ticket = False\nprint("Can enter:", (is_member or age >= 18) and has_ticket)', out="Can enter: False", hints=["and runs before or.", "Bracket the or part."]),
        task("real-world", "Restaurant bill", "A bill has two dishes (price and quantity each), a service charge of `SERVICE = 12.5` percent, and is split between some people. Print what each person pays, rounded to 2 decimals, with one expression:\n\n```\nDish 1 price: 12.5\nDish 1 quantity: 2\nDish 2 price: 8\nDish 2 quantity: 1\nPeople: 3\nEach pays: 12.38\n```",
             requirements=["Use the constant.", "One expression for the amount."], constraints=PRE + INP, starter="SERVICE = 12.5\n", stdin="12.5\n2\n8\n1\n3\n",
             solution='SERVICE = 12.5\np1 = float(input("Dish 1 price: "))\nq1 = int(input("Dish 1 quantity: "))\np2 = float(input("Dish 2 price: "))\nq2 = int(input("Dish 2 quantity: "))\npeople = int(input("People: "))\nprint("Each pays:", round((p1 * q1 + p2 * q2) * (1 + SERVICE / 100) / people, 2))',
             out="Dish 1 price: 12.5\nDish 1 quantity: 2\nDish 2 price: 8\nDish 2 quantity: 1\nPeople: 3\nEach pays: 12.38", sample_lines=2,
             tests=[T("works for two people", "run_program('10\\n1\\n10\\n1\\n2\\n')", "Dish 1 price: 10\nDish 1 quantity: 1\nDish 2 price: 10\nDish 2 quantity: 1\nPeople: 2\nEach pays: 11.25", hidden=True)],
             hints=["(p1 * q1 + p2 * q2) is the subtotal.", "Multiply by (1 + SERVICE / 100), then divide by people."]),
    ],
    challenge=challenge("Intermediate", "Distance between points",
        "Ask for two points (whole-number coordinates). Print the straight-line distance `((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5`, rounded to 2 decimals, and the grid distance `abs(x2 - x1) + abs(y2 - y1)`:\n\n```\nx1: 1\ny1: 2\nx2: 4\ny2: 6\nStraight line: 5.0\nGrid distance: 7\n```",
        requirements=["Bracket every difference."], constraints=PRE + INP + ["`abs(x)` gives the size of x without its sign."], starter="", stdin="1\n2\n4\n6\n",
        solution='x1 = int(input("x1: "))\ny1 = int(input("y1: "))\nx2 = int(input("x2: "))\ny2 = int(input("y2: "))\nprint("Straight line:", round(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5, 2))\nprint("Grid distance:", abs(x2 - x1) + abs(y2 - y1))',
        out="x1: 1\ny1: 2\nx2: 4\ny2: 6\nStraight line: 5.0\nGrid distance: 7", sample_lines=2,
        tests=[T("works for the same point", "run_program('0\\n0\\n0\\n0\\n')", "x1: 0\ny1: 0\nx2: 0\ny2: 0\nStraight line: 0.0\nGrid distance: 0", hidden=True),
               T("works with negatives", "run_program('-1\\n-1\\n2\\n3\\n')", "x1: -1\ny1: -1\nx2: 2\ny2: 3\nStraight line: 5.0\nGrid distance: 7", hidden=True),
               T("works for 1,1 to 2,2", "run_program('1\\n1\\n2\\n2\\n')", "x1: 1\ny1: 1\nx2: 2\ny2: 2\nStraight line: 1.41\nGrid distance: 2", hidden=True)],
        hints=["(x2 - x1) ** 2", "Bracket the whole sum before ** 0.5."]),
)

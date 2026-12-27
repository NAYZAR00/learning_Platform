"""Module 09, lessons 3-4: Parameters and Arguments."""
from lib import *
from m09_l1_2 import FN, INP, defines

L3 = lesson(
    title="Parameters",
    minutes=40,
    objectives=[
        "Add parameters to a function header.",
        "Use parameters like variables inside the body.",
        "Write functions with several parameters.",
        "Explain why parameters make functions reusable.",
        "Name parameters clearly.",
    ],
    intro=P("""
        `print_banner()` always prints the same banner. But what if you want a banner with **any** text? You'd need a new function for every message.

        **Parameters** fix this. They let a function receive information each time it's called, so one function handles every case.
    """),
    definition=P("""
        A **parameter** is a variable named in the function's header. It receives a value each time the function is called:

        ```
        def greet(name):
            print(f"Hello, {name}!")

        greet("Ana")     # Hello, Ana!
        greet("Ben")     # Hello, Ben!
        ```

        Here `name` is the parameter. Inside the body it behaves like any other variable.
    """),
    why=P("""
        - **Flexibility**: one `greet(name)` instead of `greet_ana()`, `greet_ben()`...
        - **Clarity**: the header lists exactly what the function needs.
        - **Independence**: the function doesn't rely on variables outside it.
    """),
    how=P("""
        Parameters go inside the brackets, separated by commas: `def area(width, height):`.

        At each call, Python creates the parameters as fresh variables and gives them the values passed in (the **arguments**, next lesson). When the call ends, they disappear.

        A function with three parameters needs three values when called; give fewer or more and Python raises a `TypeError`.
    """),
    syntax=dict(
        code=D('''
            def print_box(text, width):
                print("+" + "-" * width + "+")
                print("|" + text.center(width) + "|")
                print("+" + "-" * width + "+")

            print_box("Hi", 6)
        '''),
        notes=[
            "Two parameters in the header.",
            "Use them like variables.",
            "text and width change per call.",
            "Values are given at the call.",
        ],
    ),
    explanation=[
        dict(heading="One parameter", body=P("""
            ```
            def square(n):
                print(n * n)

            square(4)     # 16
            square(10)    # 100
            ```

            Each call gives `n` a new value.
        """)),
        dict(heading="Several parameters", body=P("""
            ```
            def describe(name, age, city):
                print(f"{name}, {age}, from {city}")
            ```

            Order matters: the first value goes to `name`, the second to `age`, the third to `city`.
        """)),
        dict(heading="Parameters are local variables", body=P("""
            ```
            def double(x):
                x = x * 2
                print(x)

            n = 5
            double(n)    # 10
            print(n)     # 5
            ```

            `x` exists only inside the call. Changing it doesn't change `n` outside.
        """)),
        dict(heading="Making functions reusable", body=P("""
            Look for values that **change** between uses: they should be parameters. Values that are always the same can stay inside.

            ```
            def print_line(char, length):
                print(char * length)
            ```

            Now `print_line("=", 20)` and `print_line("~", 8)` share one function.
        """)),
        dict(heading="Naming parameters", body=P("""
            Choose names that say what the value is: `price`, `name`, `width`, not `a`, `b`, `x` (unless it really is a maths x).

            A docstring can explain them: `\"\"\"Print a box around text, width characters wide.\"\"\"`
        """)),
    ],
    examples=[
        example("A greeting for anyone", '''
            def greet(name):
                print(f"Hello, {name}!")

            greet("Ana")
            greet("Ben")
        ''', "Hello, Ana!\nHello, Ben!", [
            "name is the parameter.",
            "Used in the body.",
            "name is Ana here...",
            "...and Ben here.",
        ]),
        example("Two parameters", '''
            def area(width, height):
                print("Area:", width * height)

            area(3, 4)
            area(10, 2)
        ''', "Area: 12\nArea: 20", [
            "Two parameters.",
            "Both used.",
            "width 3, height 4.",
            "width 10, height 2.",
        ]),
        example("A flexible line", '''
            def line(char, length):
                print(char * length)

            line("=", 12)
            line("~", 6)
        ''', "============\n~~~~~~", [
            "What and how long.",
            "Repeat the character.",
            "Twelve =.",
            "Six ~.",
        ]),
        example("Parameters are local", '''
            def add_ten(x):
                x = x + 10
                print("inside:", x)

            n = 5
            add_ten(n)
            print("outside:", n)
        ''', "inside: 15\noutside: 5", [
            "x gets a copy of the value.",
            "Change x.",
            "15 inside.",
            "n outside.",
            "Pass n's value.",
            "n is unchanged.",
        ]),
        example("Parameters with loops", '''
            def countdown(start):
                for n in range(start, 0, -1):
                    print(n, end=" ")
                print("Go!")

            countdown(3)
            countdown(5)
        ''', "3 2 1 Go!\n5 4 3 2 1 Go!", [
            "Where to start.",
            "Count down from it.",
            "On one line.",
            "Finish the line.",
            "From 3.",
            "From 5.",
        ]),
    ],
    applications=[
        dict(title="Formatting", body="`print_price(name, price)` for every item."),
        dict(title="Drawing", body="`draw_rect(width, height)` of any size."),
        dict(title="Messages", body="`send_reminder(name, day)` per person."),
        dict(title="Maths", body="`show_area(radius)` for any circle."),
    ],
    comparison=dict(
        title="With and without parameters",
        intro="Greeting three people.",
        columns=["", "No parameters", "With a parameter"],
        rows=[
            ["Functions needed", "`greet_ana()`, `greet_ben()`, `greet_cy()`", "`greet(name)`"],
            ["New person", "write a new function", "just call `greet(\"Dee\")`"],
            ["Change the wording", "edit three functions", "edit one line"],
        ],
    ),
    mistakes=[
        mistake("Forgetting the parameter in the header", '''
            def greet():
                print("Hi", name)
        ''', '''
            def greet(name):
                print("Hi", name)
        ''', "name must be a parameter, or it's undefined: NameError."),
        mistake("Wrong number of values", '''
            def area(w, h):
                print(w * h)
            area(5)
        ''', '''
            def area(w, h):
                print(w * h)
            area(5, 3)
        ''', "Two parameters need two values: TypeError."),
        mistake("Expecting a parameter change to leak out", '''
            def reset(score):
                score = 0
            reset(points)     # points unchanged
        ''', '''
            points = 0
        ''', "Assigning to a parameter only changes the local copy."),
        mistake("Using input() instead of a parameter", '''
            def square():
                n = int(input("n: "))
                print(n * n)
        ''', '''
            def square(n):
                print(n * n)
            square(int(input("n: ")))
        ''', "Parameters make the function usable anywhere, including in tests."),
    ],
    best=[
        "Make anything that changes between calls a parameter.",
        "Use descriptive parameter names.",
        "Keep input() outside functions that just process values.",
        "Keep the number of parameters small (three or four at most).",
        "Mention the parameters in the docstring.",
    ],
    summary=[
        "Parameters are names in the header: `def f(a, b):`.",
        "Each call gives them values.",
        "They're local: they exist only during the call.",
        "Order matters with several parameters.",
        "The wrong number of values is a TypeError.",
    ],
    quiz=[
        output('''
            def greet(name):
                print("Hi " + name)

            greet("Cy")
        ''', ["Hi Cy", "Hi name", "An error"], 0, "name holds Cy.",
            whys={1: "name is a variable, not text.", 2: "One parameter, one value: fine."}, topic="One parameter"),
        output('''
            def show(a, b):
                print(b, a)

            show(1, 2)
        ''', ["2 1", "1 2", "An error"], 0, "a is 1, b is 2; b is printed first.",
            whys={1: "The body prints b then a.", 2: "Two values for two parameters."}, topic="Several parameters"),
        output('''
            def change(x):
                x = 100

            n = 1
            change(n)
            print(n)
        ''', ["1", "100", "None"], 0, "Changing x doesn't change n.",
            whys={1: "x is local to the call.", 2: "n still holds 1."}, topic="Parameters are local variables"),
        output('''
            def line(c, n):
                print(c * n)

            line("-", 3)
            line("ab", 2)
        ''', ["---\nabab", "-3\nab2", "---\nab"], 0, "Each string is repeated.",
            whys={1: "* repeats the string.", 2: "\"ab\" * 2 is abab."}, topic="Making functions reusable"),
        choice("In `def total(price, qty):`, what are `price` and `qty`?", ["Parameters", "Arguments", "Return values", "Global variables"], 0,
               "Names in the header are parameters.",
               whys={1: "Arguments are the values at the call.", 2: "There's no return here.", 3: "They're local to the function."}, topic="Several parameters"),
        error('''
            def area(w, h):
                print(w * h)

            area(4)
        ''', 3, "area needs two values but gets one.", raises="TypeError", topic="Several parameters"),
        blanks("Complete the code so it prints `Area: 6`.", '''
            def area(___, height):
                print("Area:", width * ___)

            area(2, 3)
        ''', ["width", "height", "w", "2"], ["width", "height"], "The parameters are width and height.", expect="Area: 6", topic="Several parameters"),
        match([["def f(x):", "x is a parameter"], ["f(5)", "5 is passed in"], ["x = x + 1 inside f", "Changes only the local x"], ["f()", "TypeError: a value is missing"]],
              prompt="Match each line to what it means.", topic="Parameters are local variables"),
        arrange("Arrange the lines so the program prints `Hi Ana`.", ["def greet(name):", '    print("Hi", name)', 'greet("Ana")'],
                "Define with a parameter, then call.", expect="Hi Ana", topic="One parameter"),
        write("Define `cube(n)` that prints n cubed, then call it with 3.", "27", '''
            def cube(n):
                print(n ** 3)

            cube(3)
        ''', "def cube(n):\n    print(n ** 3)\n\ncube(3)", topic="One parameter"),
    ],
    tasks=[
        task("easy", "Greet by name", "Define `greet(name)` that prints `Hello, NAME!`. Call it for Ana and Ben:\n\n```\nHello, Ana!\nHello, Ben!\n```",
             requirements=["One parameter."], constraints=FN, starter="",
             solution='def greet(name):\n    print(f"Hello, {name}!")\n\ngreet("Ana")\ngreet("Ben")', out="Hello, Ana!\nHello, Ben!",
             tests=[T("other name", "output_of(greet, 'Zed')", "Hello, Zed!", hidden=True)], hints=["def greet(name):", "f\"Hello, {name}!\""]),
        task("easy", "Square", "Define `square(n)` that prints `N squared is S`. Call it with 4 and 9:\n\n```\n4 squared is 16\n9 squared is 81\n```",
             requirements=["One parameter."], constraints=FN, starter="",
             solution='def square(n):\n    print(f"{n} squared is {n * n}")\n\nsquare(4)\nsquare(9)', out="4 squared is 16\n9 squared is 81",
             tests=[T("other", "output_of(square, 12)", "12 squared is 144", hidden=True)], hints=["n * n", "Call it twice."]),
        task("easy", "Rectangle area", "Define `area(width, height)` that prints `Area: A`. Call it with 3, 5:\n\n```\nArea: 15\n```",
             requirements=["Two parameters."], constraints=FN, starter="",
             solution='def area(width, height):\n    print("Area:", width * height)\n\narea(3, 5)', out="Area: 15",
             tests=[T("other", "output_of(area, 7, 2)", "Area: 14", hidden=True)], hints=["def area(width, height):", "width * height"]),
        task("easy", "Repeat a word", "Define `repeat(word, times)` that prints the word that many times on one line separated by spaces. Call it with `\"hip\"`, 3:\n\n```\nhip hip hip\n```",
             requirements=["Use the parameters."], constraints=FN, starter="",
             solution='def repeat(word, times):\n    print(" ".join([word] * times))\n\nrepeat("hip", 3)', out="hip hip hip",
             tests=[T("other", "output_of(repeat, 'go', 2)", "go go", hidden=True), T("one", "output_of(repeat, 'x', 1)", "x", hidden=True)], hints=["[word] * times makes a list.", "\" \".join(...)"]),
        task("easy", "Line maker", "Define `line(char, length)` that prints the character repeated. Use it to print:\n\n```\n**********\n-----\n```",
             requirements=["One function, two calls."], constraints=FN, starter="",
             solution='def line(char, length):\n    print(char * length)\n\nline("*", 10)\nline("-", 5)', out="**********\n-----",
             tests=[T("other", "output_of(line, '#', 3)", "###", hidden=True)], hints=["char * length", "Two calls."]),
        task("intermediate", "Box around text", "Define `box(text)` that prints the text inside a box of `+`, `-` and `|`, one space either side:\n\n```\n+-------+\n| Hello |\n+-------+\n```",
             requirements=["The box width follows the text."], constraints=FN, starter="",
             solution='def box(text):\n    border = "+" + "-" * (len(text) + 2) + "+"\n    print(border)\n    print(f"| {text} |")\n    print(border)\n\nbox("Hello")', out="+-------+\n| Hello |\n+-------+",
             tests=[T("short", "output_of(box, 'Hi')", "+----+\n| Hi |\n+----+", hidden=True)], hints=["len(text) + 2 dashes.", "f\"| {text} |\""]),
        task("intermediate", "Times table", "Define `table(n, upto)` that prints the n times table from 1 to upto. Call it with 6, 4:\n\n```\n6 x 1 = 6\n6 x 2 = 12\n6 x 3 = 18\n6 x 4 = 24\n```",
             requirements=["Loop inside the function."], constraints=FN, starter="",
             solution='def table(n, upto):\n    for i in range(1, upto + 1):\n        print(f"{n} x {i} = {n * i}")\n\ntable(6, 4)', out="6 x 1 = 6\n6 x 2 = 12\n6 x 3 = 18\n6 x 4 = 24",
             tests=[T("other", "output_of(table, 3, 2)", "3 x 1 = 3\n3 x 2 = 6", hidden=True), T("zero", "output_of(table, 3, 0)", "", hidden=True)], hints=["range(1, upto + 1)", "f\"{n} x {i} = {n * i}\""]),
        task("intermediate", "Price label", "Define `label(name, price, qty)` that prints `QTY x NAME = £TOTAL` (2 decimals). Call it twice:\n\n```\n3 x pen = £3.60\n1 x pad = £2.50\n```",
             requirements=["Three parameters."], constraints=FN, starter="",
             solution='def label(name, price, qty):\n    print(f"{qty} x {name} = £{price * qty:.2f}")\n\nlabel("pen", 1.20, 3)\nlabel("pad", 2.50, 1)', out="3 x pen = £3.60\n1 x pad = £2.50",
             tests=[T("other", "output_of(label, 'ink', 0.5, 4)", "4 x ink = £2.00", hidden=True)], hints=["price * qty", ":.2f"]),
        task("intermediate", "Grade reporter", "Define `report(name, mark)` that prints `NAME: MARK (pass)` for 50 or more, otherwise `(fail)`. Read a name and mark and call it:\n\n```\nName: Ana\nMark: 64\nAna: 64 (pass)\n```",
             requirements=["Input outside the function."], constraints=FN + INP, starter="", stdin="Ana\n64\n",
             solution='def report(name, mark):\n    result = "pass" if mark >= 50 else "fail"\n    print(f"{name}: {mark} ({result})")\n\nname = input("Name: ")\nmark = int(input("Mark: "))\nreport(name, mark)', out="Name: Ana\nMark: 64\nAna: 64 (pass)", sample_lines=2,
             tests=[T("fail", "output_of(report, 'Ben', 49)", "Ben: 49 (fail)", hidden=True), T("boundary", "output_of(report, 'Cy', 50)", "Cy: 50 (pass)", hidden=True)], hints=["Parameters name and mark.", "Call report after reading."]),
        task("intermediate", "Countdown from anywhere", "Define `countdown(start)` that prints numbers from start down to 1 on one line, then `Go!`:\n\n```\n5 4 3 2 1 Go!\n```",
             requirements=["Use the parameter in range."], constraints=FN, starter="",
             solution='def countdown(start):\n    for n in range(start, 0, -1):\n        print(n, end=" ")\n    print("Go!")\n\ncountdown(5)', out="5 4 3 2 1 Go!",
             tests=[T("one", "output_of(countdown, 1)", "1 Go!", hidden=True), T("zero", "output_of(countdown, 0)", "Go!", hidden=True)], hints=["range(start, 0, -1)", "end=\" \""]),
        task("advanced", "Rectangle drawer", "Define `rectangle(width, height, char)` that prints a hollow rectangle. Call it with 6, 3, `\"#\"`:\n\n```\n######\n#    #\n######\n```",
             requirements=["Handle a height of 1 or 2 too."], constraints=FN, starter="",
             solution='def rectangle(width, height, char):\n    for row in range(height):\n        if row == 0 or row == height - 1:\n            print(char * width)\n        else:\n            print(char + " " * (width - 2) + char)\n\nrectangle(6, 3, "#")', out="######\n#    #\n######",
             tests=[T("tall", "output_of(rectangle, 3, 4, '*')", "***\n* *\n* *\n***", hidden=True), T("flat", "output_of(rectangle, 4, 1, '=')", "====", hidden=True)], hints=["First and last rows are full.", "width - 2 spaces in between."]),
        task("advanced", "List printer", "Define `print_list(title, items)` that prints the title, a dash line as long as the title, then each item numbered:\n\n```\nShopping\n--------\n1. milk\n2. eggs\n```",
             requirements=["Two parameters; one is a list."], constraints=FN, starter="",
             solution='def print_list(title, items):\n    print(title)\n    print("-" * len(title))\n    for n, item in enumerate(items, start=1):\n        print(f"{n}. {item}")\n\nprint_list("Shopping", ["milk", "eggs"])', out="Shopping\n--------\n1. milk\n2. eggs",
             tests=[T("other", "output_of(print_list, 'To do', ['a'])", "To do\n-----\n1. a", hidden=True), T("empty", "output_of(print_list, 'X', [])", "X\n-", hidden=True)], hints=["\"-\" * len(title)", "enumerate(items, start=1)"]),
        task("advanced", "Bar chart", "Define `bar(label, value)` that prints the label padded to 6, then `#` repeated value times, then the value. Use it for each entry in VOTES:\n\n```\nRed   ##### 5\nBlue  ### 3\nGreen ######## 8\n```",
             requirements=["Call bar in a loop."], constraints=FN, starter='VOTES = {"Red": 5, "Blue": 3, "Green": 8}\n',
             solution='VOTES = {"Red": 5, "Blue": 3, "Green": 8}\n\ndef bar(label, value):\n    print(f"{label:<6}{\'#\' * value} {value}")\n\nfor label, value in VOTES.items():\n    bar(label, value)', out="Red   ##### 5\nBlue  ### 3\nGreen ######## 8",
             tests=[T("other", "output_of(bar, 'Pink', 2)", "Pink  ## 2", hidden=True)], hints=["f\"{label:<6}\"", "'#' * value"]),
        task("debugging", "Fix: missing parameter", "This raises a NameError. Add the parameter:\n\n```\nWelcome, Cy\n```",
             requirements=["Keep the call."], constraints=FN, starter='def welcome():\n    print("Welcome,", name)\n\nwelcome("Cy")\n',
             solution='def welcome(name):\n    print("Welcome,", name)\n\nwelcome("Cy")', out="Welcome, Cy", hints=["name must be in the header.", "def welcome(name):"]),
        task("debugging", "Fix: too few values", "This raises a TypeError. Fix the call so it prints the area of a 4 by 5 rectangle:\n\n```\nArea: 20\n```",
             requirements=["Keep the function."], constraints=FN, starter='def area(width, height):\n    print("Area:", width * height)\n\narea(4)\n',
             solution='def area(width, height):\n    print("Area:", width * height)\n\narea(4, 5)', out="Area: 20", hints=["Two parameters need two values.", "area(4, 5)"]),
        task("real-world", "Name badges", "Define `badge(name, role, width)` that prints a badge: a `*` border of the given width, then the name and role centred between `*` edges. Read names and roles as `name,role` until `done` and print a badge 20 wide for each:\n\n```\nPerson: Ana,Speaker\n********************\n*       Ana        *\n*     Speaker      *\n********************\nPerson: done\n```",
             requirements=["Inner text is centred in width - 2."], constraints=FN + INP, starter="", stdin="Ana,Speaker\ndone\n",
             solution='def badge(name, role, width):\n    print("*" * width)\n    print("*" + name.center(width - 2) + "*")\n    print("*" + role.center(width - 2) + "*")\n    print("*" * width)\n\nwhile True:\n    line = input("Person: ")\n    if line == "done":\n        break\n    name, role = line.split(",")\n    badge(name, role, 20)',
             out="Person: Ana,Speaker\n********************\n*       Ana        *\n*     Speaker      *\n********************\nPerson: done", sample_lines=2,
             tests=[T("small", "output_of(badge, 'Bo', 'Chef', 8)", "********\n*  Bo  *\n* Chef *\n********", hidden=True)], hints=["text.center(width - 2)", "Split each line on the comma."]),
    ],
    challenge=challenge("Intermediate", "Number pyramid",
        "Define `pyramid(height)` that prints a centred pyramid of numbers, where row r shows r repeated r times with spaces between, centred in `2 * height - 1` characters:\n\n```\n  1\n 2 2\n3 3 3\n```",
        requirements=["Use the parameter for both rows and width."], constraints=FN, starter="",
        solution='def pyramid(height):\n    width = 2 * height - 1\n    for r in range(1, height + 1):\n        row = " ".join([str(r)] * r)\n        print(row.center(width).rstrip())\n\npyramid(3)',
        out="  1\n 2 2\n3 3 3",
        tests=[T("one", "output_of(pyramid, 1)", "1", hidden=True), T("four", "output_of(pyramid, 4).split(chr(10))[0]", "1", hidden=True)],
        hints=["\" \".join([str(r)] * r)", "center(width)"]),
)

L4 = lesson(
    title="Arguments",
    minutes=40,
    objectives=[
        "Tell arguments (values at the call) from parameters (names in the header).",
        "Pass arguments by position in the right order.",
        "Pass variables, expressions and function results as arguments.",
        "Understand what happens when a list is passed and changed.",
        "Fix argument count and order errors.",
    ],
    intro=P("""
        Parameters are the empty boxes in a function's header. **Arguments** are the values you put in those boxes when you call it.

        In `greet("Ana")`, `"Ana"` is the argument. This lesson is about everything you can pass, and the surprises to watch out for.
    """),
    definition=P("""
        An **argument** is a value passed to a function in a call. Arguments are matched to parameters **by position**: the first argument goes to the first parameter, and so on.

        ```
        def describe(name, age):
            print(name, "is", age)

        describe("Ana", 14)      # name="Ana", age=14
        ```

        An argument can be any expression: a literal, a variable, a calculation or another call.
    """),
    why=P("""
        - **Same function, different data**: arguments are what change between calls.
        - **Connecting code**: pass data from input or calculations into functions.
        - **Avoiding bugs**: wrong order or wrong count is a very common mistake.
    """),
    how=P("""
        Python evaluates each argument **first**, then passes the resulting values. In `area(w + 1, h * 2)`, the sums are worked out before the function starts.

        The parameter becomes a new name for the argument's **value**. For numbers and strings (immutable) that means the function can't change your variable. For a **list** or dictionary, the function receives the same object, so if it changes the list (`append`, item assignment), the change is visible outside.
    """),
    syntax=dict(
        code=D('''
            def show_total(price, qty):
                print(f"£{price * qty:.2f}")

            p = 1.25
            show_total(p, 4)           # variable and literal
            show_total(p * 2, len("ab"))  # expressions and a call
        '''),
        notes=[
            "Two parameters.",
            "The body uses them.",
            "Arguments can be variables or literals.",
            "Or any expression, evaluated first.",
        ],
    ),
    explanation=[
        dict(heading="Arguments and parameters", body=P("""
            | | Where | Example |
            |---|---|---|
            | Parameter | in the `def` header | `def greet(name):` |
            | Argument | in the call | `greet("Ana")` |

            People often mix the words up, but the difference helps when reading error messages.
        """)),
        dict(heading="Positional order", body=P("""
            ```
            def divide(a, b):
                print(a / b)

            divide(10, 2)    # 5.0
            divide(2, 10)    # 0.2
            ```

            Swap the arguments and you swap the meaning. Keyword arguments (lesson 7) let you name them instead.
        """)),
        dict(heading="Expressions as arguments", body=P("""
            ```
            show(len(name), name.upper(), score + bonus)
            ```

            Each argument is fully worked out before the call. You can even pass the result of another call: `print(max(a, b))`.
        """)),
        dict(heading="Passing lists", body=P("""
            ```
            def add_bonus(scores):
                for i in range(len(scores)):
                    scores[i] += 5

            marks = [60, 70]
            add_bonus(marks)
            print(marks)    # [65, 75]
            ```

            The function changed the same list. Pass `marks.copy()` if you don't want that.
        """)),
        dict(heading="Argument errors", body=P("""
            - Too few: `TypeError: area() missing 1 required positional argument: 'height'`
            - Too many: `TypeError: area() takes 2 positional arguments but 3 were given`
            - Wrong type: the error comes from inside, e.g. `"3" * "4"`.

            The message names the function and the parameter, so read it carefully.
        """)),
    ],
    examples=[
        example("Matching by position", '''
            def describe(name, age, city):
                print(f"{name} ({age}) lives in {city}")

            describe("Ana", 14, "Leeds")
            describe("Ben", 15, "York")
        ''', "Ana (14) lives in Leeds\nBen (15) lives in York", [
            "Three parameters.",
            "Use all three.",
            "First to name, second to age, third to city.",
            "Same order again.",
        ]),
        example("Order matters", '''
            def divide(a, b):
                print(a / b)

            divide(10, 4)
            divide(4, 10)
        ''', "2.5\n0.4", [
            "a then b.",
            "a over b.",
            "10 / 4.",
            "4 / 10.",
        ]),
        example("Expressions as arguments", '''
            def show(label, value):
                print(f"{label}: {value}")

            word = "python"
            show("Length", len(word))
            show("Shout", word.upper() + "!")
        ''', "Length: 6\nShout: PYTHON!", [
            "Two parameters.",
            "Print them.",
            "A variable.",
            "A call as an argument.",
            "An expression as an argument.",
        ]),
        example("Passing input", '''
            def greet(name, times):
                for _ in range(times):
                    print("Hi", name)

            name = input("Name: ")
            greet(name, 2)
        ''', "Name: Cy\nHi Cy\nHi Cy", [
            "Two parameters.",
            "Repeat.",
            "Print.",
            "Read outside the function.",
            "Pass it in.",
        ], stdin="Cy\n"),
        example("Lists can be changed", '''
            def add_item(basket, item):
                basket.append(item)

            mine = ["milk"]
            add_item(mine, "eggs")
            print(mine)
        ''', "['milk', 'eggs']", [
            "The list comes in.",
            "Changing it in place...",
            "The original list.",
            "Pass it.",
            "...changes it outside too.",
        ]),
    ],
    applications=[
        dict(title="Calculators", body="Pass the user's numbers into `add(a, b)`."),
        dict(title="Data processing", body="Pass a list of records into `print_report(records)`."),
        dict(title="Games", body="`move(player, direction)`."),
        dict(title="Testing", body="Call a function with many different arguments to check it."),
    ],
    comparison=dict(
        title="What a function can change",
        intro="Passing different kinds of value.",
        columns=["Argument", "Function does", "Seen outside?"],
        rows=[
            ["a number `n`", "`x = x + 1`", "no"],
            ["a string `s`", "`s = s.upper()`", "no"],
            ["a list `lst`", "`lst.append(1)`", "yes"],
            ["a list `lst`", "`lst = [1]` (new list)", "no"],
        ],
    ),
    mistakes=[
        mistake("Arguments in the wrong order", '''
            def label(name, price):
                print(name, price)
            label(2.5, "pad")
        ''', '''
            def label(name, price):
                print(name, price)
            label("pad", 2.5)
        ''', "Positional arguments match in order."),
        mistake("Too many arguments", '''
            def greet(name):
                print("Hi", name)
            greet("Ana", "Ben")
        ''', '''
            def greet(name):
                print("Hi", name)
            greet("Ana")
            greet("Ben")
        ''', "One parameter takes one argument: TypeError."),
        mistake("Passing a string where a number is needed", '''
            def double(n):
                print(n * 2)
            double(input("n: "))     # "44" for 4
        ''', '''
            def double(n):
                print(n * 2)
            double(int(input("n: ")))
        ''', "input() gives a string; convert it first."),
        mistake("Changing a list you meant to keep", '''
            def clear(items):
                items.clear()
            clear(saved)          # saved is now empty
        ''', '''
            def clear(items):
                items.clear()
            clear(saved.copy())
        ''', "Pass a copy if the function changes the list."),
    ],
    best=[
        "Pass arguments in the order of the parameters.",
        "Convert input to the right type before passing it.",
        "Pass a copy of a list when the original must not change.",
        "Keep calls readable; store complicated expressions in variables first.",
        "Read argument error messages: they name the missing parameter.",
    ],
    summary=[
        "Arguments are the values passed in a call.",
        "They match parameters by position.",
        "Any expression can be an argument; it's evaluated first.",
        "Functions can change lists passed to them.",
        "Wrong counts raise TypeError with a helpful message.",
    ],
    quiz=[
        output('''
            def minus(a, b):
                print(a - b)

            minus(3, 10)
        ''', ["-7", "7", "13"], 0, "a is 3, b is 10.",
            whys={1: "The order is a - b.", 2: "It subtracts."}, topic="Positional order"),
        output('''
            def show(x):
                print(x)

            show(2 + 3 * 4)
        ''', ["14", "20", "2 + 3 * 4"], 0, "The expression is evaluated first: 2 + 12.",
            whys={1: "* goes before +.", 2: "Arguments are evaluated, not passed as text."}, topic="Expressions as arguments"),
        output('''
            def add(lst):
                lst.append(0)

            nums = [1]
            add(nums)
            add(nums)
            print(nums)
        ''', ["[1, 0, 0]", "[1]", "[1, 0]"], 0, "Both calls change the same list.",
            whys={1: "append changes the list in place.", 2: "add is called twice."}, topic="Passing lists"),
        output('''
            def up(word):
                word = word.upper()

            w = "hi"
            up(w)
            print(w)
        ''', ["hi", "HI", "None"], 0, "Strings can't change; word just names a new string.",
            whys={1: "w still refers to the original.", 2: "w was never changed."}, topic="Passing lists"),
        choice("In `greet(\"Ana\")`, what is `\"Ana\"`?", ["An argument", "A parameter", "A return value", "A docstring"], 0,
               "Values at the call are arguments.",
               whys={1: "Parameters are in the header.", 2: "Nothing is returned here.", 3: "Docstrings are in the body."}, topic="Arguments and parameters"),
        error('''
            def greet(name):
                print("Hi", name)

            greet("Ana", "Ben")
        ''', 3, "greet takes one argument but two were given.", raises="TypeError", topic="Argument errors"),
        blanks("Complete the code so it prints `pen: 3`.", '''
            def show(item, count):
                print(f"{item}: {count}")

            show(___, ___)
        ''', ['"pen"', "3", "item", "count"], ['"pen"', "3"], "Pass the item first, then the count.", expect="pen: 3", topic="Positional order"),
        match([["def f(a, b):", "a and b are parameters"], ["f(1, 2)", "1 and 2 are arguments"], ["f(1)", "Missing an argument"], ["f(1, 2, 3)", "One argument too many"]],
              prompt="Match each line to what it shows.", topic="Arguments and parameters"),
        arrange("Arrange the lines so the program prints `6`.", ["def times(a, b):", "    print(a * b)", "x = 2", "times(x, 3)"],
                "Define, set x, call with x and 3.", expect="6", topic="Expressions as arguments"),
        write("Define `show_sum(a, b)` that prints a + b, then call it with 4 and the length of `\"abc\"`.", "7", '''
            def show_sum(a, b):
                print(a + b)

            show_sum(4, len("abc"))
        ''', 'def show_sum(a, b):\n    print(a + b)\n\nshow_sum(4, len("abc"))', topic="Expressions as arguments"),
    ],
    tasks=[
        task("easy", "Pass the right values", "Call `introduce` so it prints:\n\n```\nI'm Cy, I'm 13\n```",
             requirements=["One call with two arguments."], constraints=FN, starter='def introduce(name, age):\n    print(f"I\'m {name}, I\'m {age}")\n',
             solution='def introduce(name, age):\n    print(f"I\'m {name}, I\'m {age}")\n\nintroduce("Cy", 13)', out="I'm Cy, I'm 13", hints=["Name first.", "introduce(\"Cy\", 13)"]),
        task("easy", "Pass a variable", "Store your favourite food in `food` and pass it to `like`:\n\n```\nI like pizza\n```",
             requirements=["Pass the variable, not a literal."], constraints=FN, starter='def like(thing):\n    print("I like", thing)\n',
             solution='def like(thing):\n    print("I like", thing)\n\nfood = "pizza"\nlike(food)', out="I like pizza", tests=[T("variable", "'like(food)' in _SOURCE", True, hidden=True)], hints=["food = \"pizza\"", "like(food)"]),
        task("easy", "Pass an expression", "Call `show` once with the result of `7 * 6`:\n\n```\nThe answer is 42\n```",
             requirements=["Pass 7 * 6 directly."], constraints=FN, starter='def show(n):\n    print("The answer is", n)\n',
             solution='def show(n):\n    print("The answer is", n)\n\nshow(7 * 6)', out="The answer is 42", tests=[T("expression", "not _number(42)", True, hidden=True)], hints=["Arguments can be expressions.", "show(7 * 6)"]),
        task("easy", "Pass input", "Read a name and pass it to `greet`:\n\n```\nName: Dee\nHello, Dee\n```",
             requirements=["Input outside the function."], constraints=FN + INP, starter='def greet(name):\n    print("Hello,", name)\n', stdin="Dee\n",
             solution='def greet(name):\n    print("Hello,", name)\n\ngreet(input("Name: "))', out="Name: Dee\nHello, Dee",
             tests=[T("other", "run_program('Eli\\n')", "Name: Eli\nHello, Eli", hidden=True)], hints=["The result of input() can be passed straight in.", "greet(input(\"Name: \"))"]),
        task("easy", "Right order", "Call `power(base, exp)` so it prints `2 to the 10 is 1024`:\n\n```\n2 to the 10 is 1024\n```",
             requirements=["Order the arguments correctly."], constraints=FN, starter='def power(base, exp):\n    print(f"{base} to the {exp} is {base ** exp}")\n',
             solution='def power(base, exp):\n    print(f"{base} to the {exp} is {base ** exp}")\n\npower(2, 10)', out="2 to the 10 is 1024", hints=["base first.", "power(2, 10)"]),
        task("intermediate", "Converted input", "Write `double(n)` that prints n * 2. Read a number, convert it and pass it:\n\n```\nNumber: 21\n42\n```",
             requirements=["Convert before passing."], constraints=FN + INP, starter="", stdin="21\n",
             solution='def double(n):\n    print(n * 2)\n\ndouble(int(input("Number: ")))', out="Number: 21\n42",
             tests=[T("other", "run_program('5\\n')", "Number: 5\n10", hidden=True), T("function", "output_of(double, 8)", "16", hidden=True)], hints=["int(input(...))", "Pass the int."]),
        task("intermediate", "Loop of arguments", "Call `area(w, h)` for each pair in SIZES:\n\n```\n2 x 3 = 6\n4 x 5 = 20\n1 x 9 = 9\n```",
             requirements=["Unpack each tuple into the call."], constraints=FN, starter='SIZES = [(2, 3), (4, 5), (1, 9)]\n\ndef area(w, h):\n    print(f"{w} x {h} = {w * h}")\n',
             solution='SIZES = [(2, 3), (4, 5), (1, 9)]\n\ndef area(w, h):\n    print(f"{w} x {h} = {w * h}")\n\nfor w, h in SIZES:\n    area(w, h)', out="2 x 3 = 6\n4 x 5 = 20\n1 x 9 = 9", hints=["for w, h in SIZES:", "area(w, h)"]),
        task("intermediate", "Change the list", "Write `add_bonus(scores, bonus)` that adds bonus to every score in the list, changing it in place. Then print the list:\n\n```\n[65, 77, 95]\n```",
             requirements=["The function changes the list; it prints nothing."], constraints=FN, starter="marks = [60, 72, 90]\n",
             solution='marks = [60, 72, 90]\n\ndef add_bonus(scores, bonus):\n    for i in range(len(scores)):\n        scores[i] += bonus\n\nadd_bonus(marks, 5)\nprint(marks)', out="[65, 77, 95]",
             tests=[T("in place", "(lambda x: (add_bonus(x, 1), x)[1])([1, 2])", [2, 3], hidden=True)], hints=["for i in range(len(scores)):", "scores[i] += bonus"]),
        task("intermediate", "Keep the original", "`sort_and_show` sorts the list it gets. Call it so `names` is shown sorted but stays unchanged afterwards:\n\n```\n['Ana', 'Ben', 'Cy']\n['Cy', 'Ana', 'Ben']\n```",
             requirements=["Pass a copy."], constraints=FN, starter='names = ["Cy", "Ana", "Ben"]\n\ndef sort_and_show(items):\n    items.sort()\n    print(items)\n',
             solution='names = ["Cy", "Ana", "Ben"]\n\ndef sort_and_show(items):\n    items.sort()\n    print(items)\n\nsort_and_show(names.copy())\nprint(names)', out="['Ana', 'Ben', 'Cy']\n['Cy', 'Ana', 'Ben']", hints=["names.copy()", "Then print names."]),
        task("intermediate", "Results from calls", "Call `show(label, value)` three times with the length, the upper-case version and the first letter of the word typed:\n\n```\nWord: kiwi\nLength: 4\nUpper: KIWI\nFirst: k\n```",
             requirements=["Pass expressions."], constraints=FN + INP, starter='def show(label, value):\n    print(f"{label}: {value}")\n', stdin="kiwi\n",
             solution='def show(label, value):\n    print(f"{label}: {value}")\n\nword = input("Word: ")\nshow("Length", len(word))\nshow("Upper", word.upper())\nshow("First", word[0])', out="Word: kiwi\nLength: 4\nUpper: KIWI\nFirst: k",
             tests=[T("other", "run_program('fig\\n')", "Word: fig\nLength: 3\nUpper: FIG\nFirst: f", hidden=True)], hints=["len(word)", "word[0]"]),
        task("advanced", "Swap check", "`divide(a, b)` prints a / b to 2 decimals. Read two numbers and call it, putting the larger number first:\n\n```\nFirst: 3\nSecond: 12\n4.00\n```",
             requirements=["Decide the order before calling."], constraints=FN + INP, starter='def divide(a, b):\n    print(f"{a / b:.2f}")\n', stdin="3\n12\n",
             solution='def divide(a, b):\n    print(f"{a / b:.2f}")\n\nx = float(input("First: "))\ny = float(input("Second: "))\nif x >= y:\n    divide(x, y)\nelse:\n    divide(y, x)', out="First: 3\nSecond: 12\n4.00", sample_lines=2,
             tests=[T("already", "run_program('10\\n4\\n').split(chr(10))[-1]", "2.50", hidden=True)], hints=["Compare first.", "divide(bigger, smaller)"]),
        task("advanced", "Record printer", "Write `print_record(name, scores)` that prints the name, the scores joined by commas and the best score. Call it for every student in STUDENTS:\n\n```\nAna: 70, 85, 90 (best 90)\nBen: 55, 60 (best 60)\n```",
             requirements=["Pass the list as an argument."], constraints=FN, starter='STUDENTS = {"Ana": [70, 85, 90], "Ben": [55, 60]}\n',
             solution='STUDENTS = {"Ana": [70, 85, 90], "Ben": [55, 60]}\n\ndef print_record(name, scores):\n    text = ", ".join([str(s) for s in scores])\n    print(f"{name}: {text} (best {max(scores)})")\n\nfor name, scores in STUDENTS.items():\n    print_record(name, scores)', out="Ana: 70, 85, 90 (best 90)\nBen: 55, 60 (best 60)",
             tests=[T("other", "output_of(print_record, 'Cy', [5])", "Cy: 5 (best 5)", hidden=True)], hints=["\", \".join of strings.", "max(scores)"]),
        task("advanced", "Basket builder", "Write `add_to(basket, item, qty)` that appends the item qty times to the basket. Read `item qty` lines until `done`, passing the same basket each time, then print it sorted:\n\n```\nAdd: pear 2\nAdd: apple 1\nAdd: done\n['apple', 'pear', 'pear']\n```",
             requirements=["The function changes the list passed to it."], constraints=FN + INP, starter="", stdin="pear 2\napple 1\ndone\n",
             solution='def add_to(basket, item, qty):\n    for _ in range(qty):\n        basket.append(item)\n\nbasket = []\nwhile True:\n    line = input("Add: ")\n    if line == "done":\n        break\n    item, qty = line.split()\n    add_to(basket, item, int(qty))\nprint(sorted(basket))', out="Add: pear 2\nAdd: apple 1\nAdd: done\n['apple', 'pear', 'pear']", sample_lines=2,
             tests=[T("function", "(lambda b: (add_to(b, 'x', 3), b)[1])([])", ["x", "x", "x"], hidden=True)], hints=["basket.append(item) qty times.", "Pass int(qty)."]),
        task("debugging", "Fix: swapped arguments", "The label is backwards. Fix the call:\n\n```\npad costs £2.50\n```",
             requirements=["Keep the function."], constraints=FN, starter='def label(name, price):\n    print(f"{name} costs £{price:.2f}")\n\nlabel(2.50, "pad")\n',
             solution='def label(name, price):\n    print(f"{name} costs £{price:.2f}")\n\nlabel("pad", 2.50)', out="pad costs £2.50", hints=["Positional arguments match in order.", "Name first."]),
        task("debugging", "Fix: string argument", "Typing 4 prints 44. Fix it so it prints 8:\n\n```\nNumber: 4\n8\n```",
             requirements=["Keep the function."], constraints=FN + INP, starter='def double(n):\n    print(n * 2)\n\ndouble(input("Number: "))\n', stdin="4\n",
             solution='def double(n):\n    print(n * 2)\n\ndouble(int(input("Number: ")))', out="Number: 4\n8",
             tests=[T("other", "run_program('10\\n')", "Number: 10\n20", hidden=True)], hints=["input gives a string.", "int(...)"]),
        task("real-world", "Invoice lines", "Write `invoice_line(item, unit_price, qty)` that prints the item padded to 10, the quantity and the line total. Read `item price qty` until `done`, call it for each and print the total:\n\n```\nLine: pens 1.20 3\npens      x3  £3.60\nLine: ink 4.50 1\nink       x1  £4.50\nLine: done\nTotal: £8.10\n```",
             requirements=["Convert the arguments to numbers before the call."], constraints=FN + INP, starter="", stdin="pens 1.20 3\nink 4.50 1\ndone\n",
             solution='def invoice_line(item, unit_price, qty):\n    print(f"{item:<10}x{qty}  £{unit_price * qty:.2f}")\n\ntotal = 0\nwhile True:\n    line = input("Line: ")\n    if line == "done":\n        break\n    item, price, qty = line.split()\n    price = float(price)\n    qty = int(qty)\n    invoice_line(item, price, qty)\n    total += price * qty\nprint(f"Total: £{total:.2f}")',
             out="Line: pens 1.20 3\npens      x3  £3.60\nLine: ink 4.50 1\nink       x1  £4.50\nLine: done\nTotal: £8.10", sample_lines=2,
             tests=[T("none", "run_program('done\\n')", "Line: done\nTotal: £0.00", hidden=True), T("line", "output_of(invoice_line, 'pad', 2.5, 2)", "pad       x2  £5.00", hidden=True)], hints=["f\"{item:<10}\"", "float and int before calling."]),
    ],
    challenge=challenge("Intermediate", "Temperature table",
        "Write `row(c)` that prints a Celsius value and its Fahrenheit value (`F = C * 9 / 5 + 32`, 1 decimal). Read start, stop and step and call `row` for each value in `range(start, stop + 1, step)`:\n\n```\nStart: 0\nStop: 20\nStep: 10\n0C = 32.0F\n10C = 50.0F\n20C = 68.0F\n```",
        requirements=["Pass each value as an argument."], constraints=FN + INP, starter="", stdin="0\n20\n10\n",
        solution='def row(c):\n    print(f"{c}C = {c * 9 / 5 + 32:.1f}F")\n\nstart = int(input("Start: "))\nstop = int(input("Stop: "))\nstep = int(input("Step: "))\nfor c in range(start, stop + 1, step):\n    row(c)',
        out="Start: 0\nStop: 20\nStep: 10\n0C = 32.0F\n10C = 50.0F\n20C = 68.0F", sample_lines=3,
        tests=[T("negative", "output_of(row, -40)", "-40C = -40.0F", hidden=True)],
        hints=["c * 9 / 5 + 32", "range(start, stop + 1, step)"]),
)

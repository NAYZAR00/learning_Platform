"""Module 09, lessons 1-2: Function definition and Function calls."""
from lib import *

FN = ["Use what you know so far plus functions.",
      "Spelling, spaces and capital letters in the output must match exactly.",
      "The function names must match exactly: the tests call them."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]


def defines(*names):
    """Hidden test: these functions are defined with def."""
    return " and ".join(f"any(type(n).__name__ == 'FunctionDef' and n.name == '{n}' for n in __import__('ast').walk(_tree()))" for n in names)


L1 = lesson(
    title="Function definition",
    minutes=40,
    objectives=[
        "Define a function with `def`, a name, brackets and a colon.",
        "Write an indented function body.",
        "Add a docstring that says what the function does.",
        "Explain that defining a function doesn't run it.",
        "Choose clear function names.",
    ],
    intro=P("""
        You've used many functions already: `print()`, `len()`, `input()`, `sorted()`. Someone wrote each one once, and now everyone calls it by name.

        From this lesson on, you write your own. A function packages a few lines of code under a name, so you can use them again and again without copying them.
    """),
    definition=P("""
        A **function** is a named block of code that runs when you call it. You **define** it with `def`:

        ```
        def greet():
            \"\"\"Print a friendly greeting.\"\"\"
            print("Hello!")
            print("Welcome to Python Academy.")
        ```

        The first line is the **header**: `def`, the function's name, brackets and a colon. The indented lines below are the **body**. The optional string on the first body line is a **docstring**.
    """),
    why=P("""
        - **Reuse**: write the code once, call it many times.
        - **Readability**: `print_receipt()` says what happens; ten lines of prints don't.
        - **Fewer bugs**: fix a problem in one place and every call is fixed.
        - **Structure**: big programs are built from small, testable functions.
    """),
    how=P("""
        When Python reaches a `def`, it **doesn't run the body**. It creates a function object and stores it under the name. The body runs only when the function is **called**, with the name followed by brackets: `greet()`.

        A function must be defined **before** the line that calls it runs, so definitions usually go near the top of the file.

        Function names follow the same rules as variables: lower case with underscores (`print_menu`), usually starting with a verb, because functions *do* things.
    """),
    syntax=dict(
        code=D('''
            def print_banner():
                """Print the shop's banner."""
                print("=" * 20)
                print("  BEAN THERE CAFE")
                print("=" * 20)

            print_banner()
        '''),
        notes=[
            "`def`, a name, brackets and a colon.",
            "A docstring says what it does.",
            "The indented body runs on each call.",
            "The call: the name with brackets.",
        ],
    ),
    explanation=[
        dict(heading="The def statement", body=P("""
            ```
            def name():
                body
            ```

            - `def` starts the definition.
            - The name follows the variable naming rules.
            - The brackets hold parameters (lesson 3); here they're empty.
            - The colon starts the indented body, just like `if` and `for`.
        """)),
        dict(heading="The function body", body=P("""
            The body is every indented line after the header. It can contain anything: variables, `if`, loops, even calls to other functions. It ends where the indentation returns to the `def` level.

            A body can't be empty. Use `pass` while you're still planning:

            ```
            def save_game():
                pass    # TODO
            ```
        """)),
        dict(heading="Docstrings", body=P("""
            A **docstring** is a string literal as the first line of the body:

            ```
            def print_rules():
                \"\"\"Show the rules of the game.\"\"\"
            ```

            It's not a comment: Python keeps it, and `help(print_rules)` shows it. Write one short sentence saying what the function does.
        """)),
        dict(heading="Defining is not running", body=P("""
            ```
            def warn():
                print("Careful!")

            print("Start")
            ```

            This prints only `Start`. The `def` created `warn`, but nothing called it. Forgetting to call a function is one of the most common beginner bugs.
        """)),
        dict(heading="Naming functions", body=P("""
            | Good | Why |
            |---|---|
            | `print_menu` | says what it does |
            | `show_score` | a verb and a noun |
            | `x`, `func1` | too vague (avoid) |
            | `Print_Menu` | capitals are for classes (avoid) |

            Don't reuse built-in names like `print`, `list` or `sum`: your function would hide the real one.
        """)),
    ],
    examples=[
        example("A first function", '''
            def say_hello():
                print("Hello!")

            say_hello()
            say_hello()
        ''', "Hello!\nHello!", [
            "Define it.",
            "The body.",
            "Call it...",
            "...and again.",
        ]),
        example("Defining is not running", '''
            def secret():
                print("You found me")

            print("The function exists:", callable(secret))
        ''', "The function exists: True", [
            "Defined...",
            "...but never called.",
            "callable() checks it is a function.",
        ]),
        example("A docstring", '''
            def show_rules():
                """Print the two rules of the game."""
                print("1. Guess a number")
                print("2. You have 3 tries")

            show_rules()
            print(show_rules.__doc__)
        ''', "1. Guess a number\n2. You have 3 tries\nPrint the two rules of the game.", [
            "The header.",
            "The docstring.",
            "First rule.",
            "Second rule.",
            "Run it.",
            "Python kept the docstring.",
        ]),
        example("Functions with loops", '''
            def draw_line():
                for _ in range(3):
                    print("*" * 5)

            draw_line()
            print("done")
        ''', "*****\n*****\n*****\ndone", [
            "Header.",
            "A loop in the body.",
            "Three rows.",
            "One call runs the whole loop.",
            "Back in the main program.",
        ]),
        example("Placeholder with pass", '''
            def save_game():
                pass

            save_game()
            print("Nothing happened, and no error")
        ''', "Nothing happened, and no error", [
            "Planned for later.",
            "pass fills the body.",
            "Calling it does nothing.",
            "The program carries on.",
        ]),
    ],
    applications=[
        dict(title="Menus", body="`show_menu()` called each time round the loop."),
        dict(title="Reports", body="`print_header()` at the top of every page."),
        dict(title="Games", body="`draw_board()` after every move."),
        dict(title="Planning", body="Write the function headers first, fill the bodies later."),
    ],
    comparison=dict(
        title="Copying code versus a function",
        intro="Printing a banner three times.",
        columns=["", "Copy and paste", "Function"],
        rows=[
            ["Lines of code", "3 lines × 3 = 9", "3-line body + 3 calls"],
            ["Change the banner", "edit 3 places", "edit 1 place"],
            ["Reads like", "a wall of prints", "`print_banner()`"],
        ],
    ),
    mistakes=[
        mistake("Forgetting to call it", '''
            def greet():
                print("Hi")
            # nothing printed
        ''', '''
            def greet():
                print("Hi")
            greet()
        ''', "Defining doesn't run the body."),
        mistake("Calling before defining", '''
            greet()
            def greet():
                print("Hi")
        ''', '''
            def greet():
                print("Hi")
            greet()
        ''', "The def must run first: NameError."),
        mistake("Missing brackets in the call", '''
            greet        # does nothing
        ''', '''
            greet()
        ''', "Without brackets you only name the function."),
        mistake("Unindented body", '''
            def greet():
            print("Hi")
        ''', '''
            def greet():
                print("Hi")
        ''', "The body must be indented: IndentationError."),
    ],
    best=[
        "Name functions with a verb: `print_menu`, `show_total`.",
        "Give every function a one-line docstring.",
        "Put definitions near the top, calls below.",
        "Keep each function to one job.",
        "Use `pass` for functions you'll write later.",
    ],
    summary=[
        "`def name():` followed by an indented body defines a function.",
        "Defining a function doesn't run it; calling does.",
        "A docstring is the first string in the body.",
        "Define before you call.",
        "Name functions like variables, starting with a verb.",
    ],
    quiz=[
        output('''
            def ping():
                print("ping")

            print("start")
        ''', ["start", "ping\nstart", "start\nping"], 0, "ping is defined but never called.",
            whys={1: "Defining doesn't run the body.", 2: "Nothing calls ping."}, topic="Defining is not running"),
        output('''
            def stars():
                print("**")

            stars()
            stars()
            print("end")
        ''', ["**\n**\nend", "**\nend", "end"], 0, "Two calls, then end.",
            whys={1: "stars is called twice.", 2: "The calls run the body."}, topic="The def statement"),
        output('''
            def show():
                """Say hi."""
                print("hi")

            print(show.__doc__)
        ''', ["Say hi.", "hi", "None"], 0, "__doc__ holds the docstring; show isn't called.",
            whys={1: "show is never called.", 2: "The docstring is there."}, topic="Docstrings"),
        output('''
            def count():
                for i in range(1, 4):
                    print(i)

            count()
        ''', ["1\n2\n3", "1\n2\n3\n4", "0\n1\n2"], 0, "range(1, 4) gives 1, 2, 3.",
            whys={1: "4 is excluded.", 2: "It starts at 1."}, topic="The function body"),
        choice("Which is the best name for a function that prints the menu?", ["print_menu", "menu1", "PrintMenu", "print"], 0,
               "Lower case with underscores, starting with a verb.",
               whys={1: "Vague and not a verb.", 2: "Capitals are for classes.", 3: "That hides the built-in print."}, topic="Naming functions"),
        error('''
            hello()

            def hello():
                print("Hello")
        ''', 0, "hello is called before the def has run.", raises="NameError", topic="Defining is not running"),
        blanks("Complete the code so it prints `Hi` once.", '''
            ___ greet():
                print("Hi")

            greet___
        ''', ["def", "()", "function", ":"], ["def", "()"], "def to define, brackets to call.", expect="Hi", topic="The def statement"),
        match([["def", "Starts a definition"], ["greet()", "Calls the function"], ['"""Say hi."""', "A docstring"], ["pass", "An empty body placeholder"]],
              prompt="Match each piece to its role.", topic="The function body"),
        arrange("Arrange the lines so the program prints `Ready` then `Go`.", ["def start():", '    print("Ready")', "start()", 'print("Go")'],
                "Define, call, then continue.", expect="Ready\nGo", topic="The def statement"),
        write("Define a function `beep` that prints `Beep!`, then call it twice.", "Beep!\nBeep!", '''
            def beep():
                print("Beep!")

            beep()
            beep()
        ''', 'def beep():\n    print("Beep!")\n\nbeep()\nbeep()', topic="The def statement"),
    ],
    tasks=[
        task("easy", "Say hello", "Define `say_hello()` that prints `Hello, coder!`, then call it once:\n\n```\nHello, coder!\n```",
             requirements=["Define say_hello with def."], constraints=FN, starter="",
             solution='def say_hello():\n    print("Hello, coder!")\n\nsay_hello()', out="Hello, coder!",
             tests=[T("defined", defines("say_hello"), True, hidden=True), T("prints", "output_of(say_hello)", "Hello, coder!", hidden=True)], hints=["def say_hello():", "Indent the print, then call it."]),
        task("easy", "Banner", "Define `print_banner()` that prints a 20-character line of `=`, the text `   PYTHON ACADEMY` and another line. Call it once:\n\n```\n====================\n   PYTHON ACADEMY\n====================\n```",
             requirements=["Use \"=\" * 20."], constraints=FN, starter="",
             solution='def print_banner():\n    print("=" * 20)\n    print("   PYTHON ACADEMY")\n    print("=" * 20)\n\nprint_banner()', out="====================\n   PYTHON ACADEMY\n====================",
             tests=[T("defined", defines("print_banner"), True, hidden=True)], hints=["Three prints in the body.", "\"=\" * 20"]),
        task("easy", "Call it three times", "The function is written. Call it three times:\n\n```\nTick\nTick\nTick\n```",
             requirements=["Three calls, or a loop with one call."], constraints=FN, starter='def tick():\n    print("Tick")\n',
             solution='def tick():\n    print("Tick")\n\nfor _ in range(3):\n    tick()', out="Tick\nTick\nTick", tests=[T("calls", "_calls('tick') >= 1 and _SOURCE.count('print') == 1", True, hidden=True)], hints=["tick()", "A for loop can call it."]),
        task("easy", "Add a docstring", "Give `show_rules` the docstring `Print the rules.`, call it, then print its docstring:\n\n```\nNo running in the corridor\nPrint the rules.\n```",
             requirements=["Use show_rules.__doc__."], constraints=FN, starter='def show_rules():\n    print("No running in the corridor")\n',
             solution='def show_rules():\n    """Print the rules."""\n    print("No running in the corridor")\n\nshow_rules()\nprint(show_rules.__doc__)', out="No running in the corridor\nPrint the rules.",
             tests=[T("docstring", "show_rules.__doc__", "Print the rules.", hidden=True)], hints=["The first line of the body.", "print(show_rules.__doc__)"]),
        task("easy", "Placeholder", "Define `save()` with only `pass` in its body, call it, and then print `Saved later`:\n\n```\nSaved later\n```",
             requirements=["Use pass."], constraints=FN, starter="",
             solution='def save():\n    pass\n\nsave()\nprint("Saved later")', out="Saved later", tests=[T("pass", "_has('Pass')", True, hidden=True), T("defined", defines("save"), True, hidden=True)], hints=["def save():", "pass"]),
        task("intermediate", "Square of stars", "Define `draw_square()` that prints a 4 by 4 square of `#` using a loop, and call it:\n\n```\n####\n####\n####\n####\n```",
             requirements=["A loop inside the function."], constraints=FN, starter="",
             solution='def draw_square():\n    for _ in range(4):\n        print("#" * 4)\n\ndraw_square()', out="####\n####\n####\n####",
             tests=[T("output", "output_of(draw_square)", "####\n####\n####\n####", hidden=True), T("loop", "_has('For') or _has('While')", True, hidden=True)], hints=["for _ in range(4):", "print(\"#\" * 4)"]),
        task("intermediate", "Two functions", "Define `print_header()` (prints `--- Report ---`) and `print_footer()` (prints `--- End ---`). Call them around the line `Sales: 120`:\n\n```\n--- Report ---\nSales: 120\n--- End ---\n```",
             requirements=["Two functions."], constraints=FN, starter="",
             solution='def print_header():\n    print("--- Report ---")\n\ndef print_footer():\n    print("--- End ---")\n\nprint_header()\nprint("Sales: 120")\nprint_footer()', out="--- Report ---\nSales: 120\n--- End ---",
             tests=[T("defined", defines("print_header", "print_footer"), True, hidden=True)], hints=["Two defs.", "Call header, print, call footer."]),
        task("intermediate", "Menu", "Define `show_menu()` that prints the menu items numbered from 1 using the global list, then call it:\n\n```\n1. Tea\n2. Coffee\n3. Juice\n```",
             requirements=["Loop with enumerate inside the function."], constraints=FN, starter='MENU = ["Tea", "Coffee", "Juice"]\n',
             solution='MENU = ["Tea", "Coffee", "Juice"]\n\ndef show_menu():\n    for n, item in enumerate(MENU, start=1):\n        print(f"{n}. {item}")\n\nshow_menu()', out="1. Tea\n2. Coffee\n3. Juice",
             tests=[T("defined", defines("show_menu"), True, hidden=True)], hints=["enumerate(MENU, start=1)", "Call show_menu() at the end."]),
        task("intermediate", "Countdown function", "Define `countdown()` that prints 3, 2, 1 and `Lift off!` using a while loop, and call it twice:\n\n```\n3\n2\n1\nLift off!\n3\n2\n1\nLift off!\n```",
             requirements=["A while loop inside the function."], constraints=FN, starter="",
             solution='def countdown():\n    n = 3\n    while n > 0:\n        print(n)\n        n -= 1\n    print("Lift off!")\n\ncountdown()\ncountdown()', out="3\n2\n1\nLift off!\n3\n2\n1\nLift off!",
             tests=[T("while", "_has('While')", True, hidden=True), T("output", "output_of(countdown)", "3\n2\n1\nLift off!", hidden=True)], hints=["Start n at 3 inside the function.", "Call it twice."]),
        task("intermediate", "Ask and greet", "Define `greet_user()` that asks for a name and prints a greeting. Call it once:\n\n```\nName: Ana\nHello, Ana!\n```",
             requirements=["The input happens inside the function."], constraints=FN + INP, starter="", stdin="Ana\n",
             solution='def greet_user():\n    name = input("Name: ")\n    print(f"Hello, {name}!")\n\ngreet_user()', out="Name: Ana\nHello, Ana!",
             tests=[T("other", "run_program('Ben\\n')", "Name: Ben\nHello, Ben!", hidden=True), T("defined", defines("greet_user"), True, hidden=True)], hints=["input inside the body.", "Call greet_user()."]),
        task("advanced", "Times table function", "Define `print_table()` that prints the 7 times table from 1 to 5, and call it:\n\n```\n7 x 1 = 7\n7 x 2 = 14\n7 x 3 = 21\n7 x 4 = 28\n7 x 5 = 35\n```",
             requirements=["Use a loop and an f-string."], constraints=FN, starter="",
             solution='def print_table():\n    for i in range(1, 6):\n        print(f"7 x {i} = {7 * i}")\n\nprint_table()', out="7 x 1 = 7\n7 x 2 = 14\n7 x 3 = 21\n7 x 4 = 28\n7 x 5 = 35",
             tests=[T("no typing", "not _typed(28, 35)", True, hidden=True)], hints=["for i in range(1, 6):", "f\"7 x {i} = {7 * i}\""]),
        task("advanced", "Menu loop", "Define `show_menu()` (prints `1) Play  2) Quit`). Then loop: show the menu, ask `Choice: `, print `Playing...` for 1, stop on 2, else print `Try again`:\n\n```\n1) Play  2) Quit\nChoice: 1\nPlaying...\n1) Play  2) Quit\nChoice: 5\nTry again\n1) Play  2) Quit\nChoice: 2\n```",
             requirements=["Call show_menu() inside the loop."], constraints=FN + INP, starter="", stdin="1\n5\n2\n",
             solution='def show_menu():\n    print("1) Play  2) Quit")\n\nwhile True:\n    show_menu()\n    choice = input("Choice: ")\n    if choice == "2":\n        break\n    elif choice == "1":\n        print("Playing...")\n    else:\n        print("Try again")',
             out="1) Play  2) Quit\nChoice: 1\nPlaying...\n1) Play  2) Quit\nChoice: 5\nTry again\n1) Play  2) Quit\nChoice: 2", sample_lines=3,
             tests=[T("quit at once", "run_program('2\\n')", "1) Play  2) Quit\nChoice: 2", hidden=True)], hints=["while True:", "Call show_menu() first in the loop."]),
        task("advanced", "Box drawer", "Define `draw_box()` that prints a hollow 5-wide, 4-tall box using nested logic, and call it:\n\n```\n*****\n*   *\n*   *\n*****\n```",
             requirements=["Use a loop over the rows."], constraints=FN, starter="",
             solution='def draw_box():\n    for row in range(4):\n        if row == 0 or row == 3:\n            print("*" * 5)\n        else:\n            print("*" + " " * 3 + "*")\n\ndraw_box()', out="*****\n*   *\n*   *\n*****",
             tests=[T("output", "output_of(draw_box)", "*****\n*   *\n*   *\n*****", hidden=True)], hints=["First and last rows are full.", "Middle rows: * then 3 spaces then *."]),
        task("debugging", "Fix: never called", "Nothing is printed. Fix it:\n\n```\nWelcome!\n```",
             requirements=["Keep the function."], constraints=FN, starter='def welcome():\n    print("Welcome!")\n',
             solution='def welcome():\n    print("Welcome!")\n\nwelcome()', out="Welcome!", hints=["Defining doesn't run it.", "Add welcome()."]),
        task("debugging", "Fix: called too early", "This raises a NameError. Fix the order:\n\n```\nReady\n```",
             requirements=["Keep the function."], constraints=FN, starter='ready()\n\ndef ready():\n    print("Ready")\n',
             solution='def ready():\n    print("Ready")\n\nready()', out="Ready", hints=["Define first.", "Move the call below the def."]),
        task("real-world", "Receipt printer", "A cafe prints receipts. Define `print_line()` (prints 24 `-`), `print_header()` (a line, `BEAN THERE CAFE` centred in 24, a line) and `print_thanks()` (`Thank you!` centred, then a line). Use them to print this receipt for the global ORDER:\n\n```\n------------------------\n    BEAN THERE CAFE     \nTea x2         £3.00\nCake x1        £2.75\n------------------------\nTotal          £5.75\n       Thank you!       \n------------------------\n```",
             requirements=["print_header uses print_line."], constraints=FN, starter='ORDER = [("Tea", 2, 1.50), ("Cake", 1, 2.75)]\n',
             solution='ORDER = [("Tea", 2, 1.50), ("Cake", 1, 2.75)]\n\ndef print_line():\n    print("-" * 24)\n\ndef print_header():\n    print_line()\n    print(f"{\'BEAN THERE CAFE\':^24}")\n\ndef print_thanks():\n    print(f"{\'Thank you!\':^24}")\n    print_line()\n\nprint_header()\ntotal = 0\nfor name, qty, price in ORDER:\n    cost = qty * price\n    total += cost\n    print(f"{name + \' x\' + str(qty):<15}£{cost:.2f}")\nprint_line()\nprint(f"{\'Total\':<15}£{total:.2f}")\nprint_thanks()',
             out="------------------------\n    BEAN THERE CAFE\nTea x2         £3.00\nCake x1        £2.75\n------------------------\nTotal          £5.75\n       Thank you!\n------------------------",
             tests=[T("defined", defines("print_line", "print_header", "print_thanks"), True, hidden=True), T("reuse", "_calls('print_line') >= 3", True, hidden=True)], hints=["f\"{'text':^24}\" centres.", "f\"{label:<15}\" pads to 15."]),
    ],
    challenge=challenge("Intermediate", "Pattern maker",
        "Define `draw_triangle()` that prints a right triangle of 4 rows (`*`, `**`, ...), and `draw_pattern()` that calls `draw_triangle()` twice with a `~~~~` line between. Call `draw_pattern()`:\n\n```\n*\n**\n***\n****\n~~~~\n*\n**\n***\n****\n```",
        requirements=["draw_pattern calls draw_triangle."], constraints=FN, starter="",
        solution='def draw_triangle():\n    for n in range(1, 5):\n        print("*" * n)\n\ndef draw_pattern():\n    draw_triangle()\n    print("~~~~")\n    draw_triangle()\n\ndraw_pattern()',
        out="*\n**\n***\n****\n~~~~\n*\n**\n***\n****",
        tests=[T("calls", "_calls('draw_triangle') >= 2", True, hidden=True), T("output", "output_of(draw_triangle)", "*\n**\n***\n****", hidden=True)],
        hints=["Functions can call functions.", "range(1, 5)"]),
)

L2 = lesson(
    title="Function calls",
    minutes=40,
    objectives=[
        "Call a function by name with brackets.",
        "Follow the flow of control into a function and back.",
        "Call functions from loops and from other functions.",
        "Use the value a call produces in an expression.",
        "Read a traceback that goes through a function.",
    ],
    intro=P("""
        Defining a function is like writing a recipe card. **Calling** it is actually cooking. Every call runs the whole body from the top, then Python carries on from where the call was made.

        Understanding exactly where the program goes, and when it comes back, is the key to using functions well.
    """),
    definition=P("""
        A **function call** is the function's name followed by brackets: `greet()`. It tells Python to:

        1. pause at the call;
        2. jump into the function and run its body from the top;
        3. come back to the place of the call and continue.

        Calls can stand alone (`greet()`) or be part of an expression (`total = len(items) + 1`), where the call is replaced by the value the function gives back.
    """),
    why=P("""
        - **Reuse**: one definition, any number of calls.
        - **Composition**: functions call other functions to build bigger behaviour.
        - **Debugging**: knowing the flow of control lets you trace exactly what ran.
    """),
    how=P("""
        Python keeps a **call stack**: a list of the functions currently running. When `main()` calls `show_menu()`, `show_menu` goes on top of the stack; when it finishes, it's removed and `main` continues.

        Each call starts fresh: variables created inside the body last only for that call (lesson 11 covers this).

        When an error happens inside a function, the traceback lists every call on the stack, from the outermost call down to the line that failed.
    """),
    syntax=dict(
        code=D('''
            def line():
                print("-" * 10)

            def title():
                line()
                print("Scores")
                line()

            title()
        '''),
        notes=[
            "A simple function.",
            "A function that calls another.",
            "Each call runs line's body.",
            "One call here runs everything above.",
        ],
    ),
    explanation=[
        dict(heading="Flow of control", body=P("""
            ```
            def middle():
                print("2")

            print("1")
            middle()
            print("3")
            ```

            Output: `1`, `2`, `3`. The call jumps into `middle`, runs it, then returns to the next line.
        """)),
        dict(heading="Calling from loops", body=P("""
            ```
            for _ in range(3):
                beep()
            ```

            Each time round the loop, the whole body of `beep` runs. This is how menus redraw, game turns repeat and rows of a report are printed.
        """)),
        dict(heading="Functions calling functions", body=P("""
            A function can call any function that exists when the call runs:

            ```
            def main():
                show_title()
                play()
                show_scores()

            main()
            ```

            A `main()` function that calls the others is a common way to organise a program.
        """)),
        dict(heading="Calls in expressions", body=P("""
            Built-in functions give values back: `n = len(word)`, `print(max(a, b))`. The call is replaced by its result.

            Your functions give back `None` until you use `return` (lesson 5):

            ```
            def hi():
                print("hi")

            x = hi()      # prints hi
            print(x)      # None
            ```
        """)),
        dict(heading="Tracebacks through functions", body=P("""
            ```
            Traceback (most recent call last):
              File "game.py", line 9, in <module>
                main()
              File "game.py", line 6, in main
                show_score()
              File "game.py", line 2, in show_score
                print(score / 0)
            ZeroDivisionError: division by zero
            ```

            Read it bottom-up: the last frame is where it failed; the frames above show how the program got there.
        """)),
    ],
    examples=[
        example("Flow of control", '''
            def middle():
                print("in middle")

            print("before")
            middle()
            print("after")
        ''', "before\nin middle\nafter", [
            "Defined first.",
            "Its body.",
            "Runs first.",
            "Jump in, run, come back.",
            "Continue here.",
        ]),
        example("Calls in a loop", '''
            def cheer():
                print("Hip hip!")

            for _ in range(2):
                cheer()
            print("Hooray!")
        ''', "Hip hip!\nHip hip!\nHooray!", [
            "A tiny function.",
            "Its body.",
            "Twice...",
            "...call it.",
            "After the loop.",
        ]),
        example("Nested calls", '''
            def line():
                print("~" * 8)

            def title():
                line()
                print(" Scores")
                line()

            title()
        ''', "~~~~~~~~\n Scores\n~~~~~~~~", [
            "Helper.",
            "Its body.",
            "Uses the helper.",
            "Call into line.",
            "The title text.",
            "line again.",
            "One call runs it all.",
        ]),
        example("A main function", '''
            def welcome():
                print("Welcome!")

            def goodbye():
                print("Bye!")

            def main():
                welcome()
                goodbye()

            main()
        ''', "Welcome!\nBye!", [
            "First helper.",
            "Its body.",
            "Second helper.",
            "Its body.",
            "main organises the program.",
            "Call one...",
            "...then the other.",
            "Start everything.",
        ]),
        example("Calls give values", '''
            def shout():
                print("HEY")

            result = shout()
            print(result)
            print(len("four"))
        ''', "HEY\nNone\n4", [
            "No return yet.",
            "It just prints.",
            "The call prints, then gives None.",
            "None.",
            "Built-ins give real values.",
        ]),
    ],
    applications=[
        dict(title="Game loops", body="`draw()`, `update()`, `check_win()` each turn."),
        dict(title="Program structure", body="`main()` calling the steps in order."),
        dict(title="Reports", body="`print_row()` once per record."),
        dict(title="Debugging", body="Tracebacks show the chain of calls."),
    ],
    comparison=dict(
        title="Naming versus calling",
        intro="With `def greet(): print('hi')`.",
        columns=["Code", "What happens"],
        rows=[
            ["`greet`", "nothing: it just refers to the function"],
            ["`greet()`", "runs the body, prints hi"],
            ["`x = greet()`", "prints hi, x becomes None"],
            ["`print(greet)`", "shows `<function greet at ...>`"],
        ],
    ),
    mistakes=[
        mistake("Leaving off the brackets", '''
            def menu():
                print("1) Play")
            menu
        ''', '''
            def menu():
                print("1) Play")
            menu()
        ''', "Without () the function isn't called."),
        mistake("Printing a function that prints", '''
            print(greet())    # hi, then None
        ''', '''
            greet()
        ''', "greet already prints; it returns None."),
        mistake("Calling a function that doesn't exist yet", '''
            def main():
                helper()
            main()
            def helper():
                print("help")
        ''', '''
            def main():
                helper()
            def helper():
                print("help")
            main()
        ''', "Every function must be defined before the call runs."),
        mistake("A function that calls itself by accident", '''
            def show():
                print("x")
                show()      # never stops
        ''', '''
            def show():
                print("x")
        ''', "Calling itself with no stop runs until RecursionError (lesson 12)."),
    ],
    best=[
        "Organise programs with a `main()` that calls the steps.",
        "Call helper functions instead of repeating code.",
        "Keep definitions above the final call.",
        "Read tracebacks from the bottom up.",
        "Don't `print()` a call to a function that only prints.",
    ],
    summary=[
        "A call is `name()`; it runs the body and comes back.",
        "Calls can be in loops and inside other functions.",
        "Functions without return give back None.",
        "The call stack tracks which functions are running.",
        "Tracebacks list every call on the way to an error.",
    ],
    quiz=[
        output('''
            def b():
                print("B")

            print("A")
            b()
            print("C")
        ''', ["A\nB\nC", "B\nA\nC", "A\nC\nB"], 0, "The call runs b in the middle.",
            whys={1: "The def doesn't run b.", 2: "b runs at the call, before C."}, topic="Flow of control"),
        output('''
            def dot():
                print(".", end="")

            for _ in range(3):
                dot()
            print("!")
        ''', ["...!", ".\n.\n.\n!", "!"], 0, "Three dots on one line, then !",
            whys={1: "end=\"\" keeps them on one line.", 2: "The loop calls dot three times."}, topic="Calling from loops"),
        output('''
            def inner():
                print("in")

            def outer():
                print("out")
                inner()

            outer()
        ''', ["out\nin", "in\nout", "out"], 0, "outer prints, then calls inner.",
            whys={1: "outer's print runs first.", 2: "inner is called too."}, topic="Functions calling functions"),
        output('''
            def hi():
                print("hi")

            x = hi()
            print(x)
        ''', ["hi\nNone", "hi\nhi", "None"], 0, "The call prints hi and gives back None.",
            whys={1: "x holds the result, not the function.", 2: "The call still prints hi."}, topic="Calls in expressions"),
        choice("In a traceback, where did the error actually happen?", ["The last frame listed", "The first frame listed", "The line with def", "The line with main()"], 0,
               "Read bottom-up: the last frame is the failing line.",
               whys={1: "That's the outermost call.", 2: "def doesn't run the body.", 3: "That's where the chain started."}, topic="Tracebacks through functions"),
        error('''
            def main():
                show()

            main()

            def show():
                print("shown")
        ''', 1, "show doesn't exist yet when main runs; the error is raised inside main.", raises="NameError", topic="Functions calling functions"),
        blanks("Complete the code so it prints `Go` three times.", '''
            def go():
                print("Go")

            for _ in ___(3):
                ___()
        ''', ["range", "go", "print", "len"], ["range", "go"], "Loop three times, calling go.", expect="Go\nGo\nGo", topic="Calling from loops"),
        match([["greet", "Names the function, doesn't run it"], ["greet()", "Runs the body"], ["x = greet()", "Runs it and stores the result"], ["main()", "Starts a program organised in functions"]],
              prompt="Match each line to what it does.", topic="Calls in expressions"),
        arrange("Arrange the lines so the program prints `1`, `2`, `3`.", ["def two():", '    print("2")', 'print("1")', "two()", 'print("3")'],
                "Define, print 1, call, print 3.", expect="1\n2\n3", topic="Flow of control"),
        write("Define `line()` that prints `----` and `box()` that calls `line()`, prints `|  |`, then calls `line()`. Call `box()`.", "----\n|  |\n----", '''
            def line():
                print("----")

            def box():
                line()
                print("|  |")
                line()

            box()
        ''', 'def line():\n    print("----")\n\ndef box():\n    line()\n    print("|  |")\n    line()\n\nbox()', topic="Functions calling functions"),
    ],
    tasks=[
        task("easy", "Make the calls", "Call the functions so the output is:\n\n```\nGood morning\nGood night\nGood morning\n```",
             requirements=["Only calls; no new prints."], constraints=FN, starter='def morning():\n    print("Good morning")\n\ndef night():\n    print("Good night")\n',
             solution='def morning():\n    print("Good morning")\n\ndef night():\n    print("Good night")\n\nmorning()\nnight()\nmorning()', out="Good morning\nGood night\nGood morning",
             tests=[T("prints", "_SOURCE.count('print')", 2, hidden=True)], hints=["morning()", "Three calls in order."]),
        task("easy", "Loop of calls", "Call `ring()` five times using a loop:\n\n```\nRing!\nRing!\nRing!\nRing!\nRing!\n```",
             requirements=["A loop with one call."], constraints=FN, starter='def ring():\n    print("Ring!")\n',
             solution='def ring():\n    print("Ring!")\n\nfor _ in range(5):\n    ring()', out="Ring!\nRing!\nRing!\nRing!\nRing!", tests=[T("one call", "_calls('ring')", 1, hidden=True)], hints=["for _ in range(5):", "ring() inside."]),
        task("easy", "Helper function", "Write `divider()` that prints `*****`, and use it to print this:\n\n```\n*****\nMenu\n*****\n```",
             requirements=["Call divider twice."], constraints=FN, starter="",
             solution='def divider():\n    print("*****")\n\ndivider()\nprint("Menu")\ndivider()', out="*****\nMenu\n*****", tests=[T("calls", "_calls('divider')", 2, hidden=True)], hints=["def divider():", "Call, print, call."]),
        task("easy", "A main function", "Write `start()` (prints `Starting`), `finish()` (prints `Finished`) and `main()` that calls both. Call only `main()`:\n\n```\nStarting\nFinished\n```",
             requirements=["Only main() is called at the top level."], constraints=FN, starter="",
             solution='def start():\n    print("Starting")\n\ndef finish():\n    print("Finished")\n\ndef main():\n    start()\n    finish()\n\nmain()', out="Starting\nFinished",
             tests=[T("defined", defines("start", "finish", "main"), True, hidden=True), T("output", "output_of(main)", "Starting\nFinished", hidden=True)], hints=["main's body calls the other two.", "main() at the bottom."]),
        task("easy", "None back", "Call `wave()`, store the result in `result` and print it:\n\n```\n*waves*\nNone\n```",
             requirements=["Store the call's result."], constraints=FN, starter='def wave():\n    print("*waves*")\n',
             solution='def wave():\n    print("*waves*")\n\nresult = wave()\nprint(result)', out="*waves*\nNone", hints=["result = wave()", "print(result)"]),
        task("intermediate", "Trace the flow", "Without changing the functions, add calls so the output is:\n\n```\nA\nB\nC\nB\nC\n```",
             requirements=["Use the functions; at most 2 calls at the top level."], constraints=FN, starter='def a():\n    print("A")\n\ndef bc():\n    print("B")\n    print("C")\n',
             solution='def a():\n    print("A")\n\ndef bc():\n    print("B")\n    print("C")\n\na()\nfor _ in range(2):\n    bc()', out="A\nB\nC\nB\nC", hints=["a() once.", "bc() twice."]),
        task("intermediate", "Row printer", "Write `print_row()` that prints `| . | . | . |`. Print a 3-row grid with a border line before, between and after rows, using `print_border()` (prints `+---+---+---+`):\n\n```\n+---+---+---+\n| . | . | . |\n+---+---+---+\n| . | . | . |\n+---+---+---+\n| . | . | . |\n+---+---+---+\n```",
             requirements=["Two functions and a loop."], constraints=FN, starter="",
             solution='def print_border():\n    print("+---+---+---+")\n\ndef print_row():\n    print("| . | . | . |")\n\nprint_border()\nfor _ in range(3):\n    print_row()\n    print_border()', out="+---+---+---+\n| . | . | . |\n+---+---+---+\n| . | . | . |\n+---+---+---+\n| . | . | . |\n+---+---+---+",
             tests=[T("defined", defines("print_border", "print_row"), True, hidden=True)], hints=["Border first.", "Then row and border, three times."]),
        task("intermediate", "Count the calls", "Each call to `visit()` adds 1 to the global list `visits` (it's already written). Call it until there are 4 visits, then print the count:\n\n```\nVisits: 4\n```",
             requirements=["Use a while loop checking len(visits)."], constraints=FN, starter='visits = []\n\ndef visit():\n    visits.append(1)\n',
             solution='visits = []\n\ndef visit():\n    visits.append(1)\n\nwhile len(visits) < 4:\n    visit()\nprint("Visits:", len(visits))', out="Visits: 4", tests=[T("while", "_has('While')", True, hidden=True)], hints=["while len(visits) < 4:", "visit()"]),
        task("intermediate", "Menu dispatcher", "Ask for a choice and call the matching function: `a` → `add_item()`, `r` → `remove_item()`, anything else prints `Unknown`:\n\n```\nChoice: r\nRemoving an item\n```",
             requirements=["Call the functions from if/elif."], constraints=FN + INP, starter='def add_item():\n    print("Adding an item")\n\ndef remove_item():\n    print("Removing an item")\n', stdin="r\n",
             solution='def add_item():\n    print("Adding an item")\n\ndef remove_item():\n    print("Removing an item")\n\nchoice = input("Choice: ")\nif choice == "a":\n    add_item()\nelif choice == "r":\n    remove_item()\nelse:\n    print("Unknown")', out="Choice: r\nRemoving an item",
             tests=[T("add", "run_program('a\\n')", "Choice: a\nAdding an item", hidden=True), T("other", "run_program('z\\n')", "Choice: z\nUnknown", hidden=True)], hints=["if choice == \"a\":", "add_item()"]),
        task("intermediate", "Repeat until done", "Write `show_help()` that prints `Type a word, or stop to finish`. Call it once, then keep asking `Word: ` and printing each word in capitals until the user types `stop` (any case); then print `Bye`:\n\n```\nType a word, or stop to finish\nWord: hi\nHI\nWord: stop\nBye\n```",
             requirements=["Define and call show_help."], constraints=FN + INP, starter="", stdin="hi\nstop\n",
             solution='def show_help():\n    print("Type a word, or stop to finish")\n\nshow_help()\nwhile True:\n    word = input("Word: ")\n    if word.lower() == "stop":\n        break\n    print(word.upper())\nprint("Bye")', out="Type a word, or stop to finish\nWord: hi\nHI\nWord: stop\nBye",
             tests=[T("several", "run_program('a\\nb\\nSTOP\\n')", "Type a word, or stop to finish\nWord: a\nA\nWord: b\nB\nWord: STOP\nBye", hidden=True), T("defined", defines("show_help"), True, hidden=True)], hints=["def show_help():", "Then a while True loop."]),
        task("advanced", "Three-level calls", "Write `brick()` (prints `[]`, no newline, using `end=\"\"`), `wall_row()` (calls `brick()` 4 times then prints an empty line end) and `wall()` (calls `wall_row()` 3 times). Call `wall()`:\n\n```\n[][][][]\n[][][][]\n[][][][]\n```",
             requirements=["Each function calls the one below it."], constraints=FN, starter="",
             solution='def brick():\n    print("[]", end="")\n\ndef wall_row():\n    for _ in range(4):\n        brick()\n    print()\n\ndef wall():\n    for _ in range(3):\n        wall_row()\n\nwall()', out="[][][][]\n[][][][]\n[][][][]",
             tests=[T("defined", defines("brick", "wall_row", "wall"), True, hidden=True), T("row", "output_of(wall_row)", "[][][][]", hidden=True)], hints=["print(\"[]\", end=\"\")", "print() ends the row."]),
        task("advanced", "Game turns", "Write `play_turn()` that asks `Move: ` and prints `You moved MOVE`. Call it for exactly 3 turns with the turn number printed first:\n\n```\nTurn 1\nMove: up\nYou moved up\nTurn 2\nMove: left\nYou moved left\nTurn 3\nMove: up\nYou moved up\nGame over\n```",
             requirements=["The input happens inside play_turn."], constraints=FN + INP, starter="", stdin="up\nleft\nup\n",
             solution='def play_turn():\n    move = input("Move: ")\n    print("You moved", move)\n\nfor turn in range(1, 4):\n    print("Turn", turn)\n    play_turn()\nprint("Game over")', out="Turn 1\nMove: up\nYou moved up\nTurn 2\nMove: left\nYou moved left\nTurn 3\nMove: up\nYou moved up\nGame over", sample_lines=3,
             tests=[T("other", "run_program('a\\nb\\nc\\n').split(chr(10))[-2]", "You moved c", hidden=True), T("defined", defines("play_turn"), True, hidden=True)], hints=["for turn in range(1, 4):", "play_turn() asks and prints."]),
        task("advanced", "Organised program", "Organise this program into `show_title()`, `show_items()` and `show_total()`, all called from `main()`. The output must stay:\n\n```\n== SHOP ==\npen £1.20\npad £2.50\nTotal £3.70\n```",
             requirements=["Four functions; only main() called at the top level."], constraints=FN, starter='ITEMS = [("pen", 1.20), ("pad", 2.50)]\nprint("== SHOP ==")\nfor name, price in ITEMS:\n    print(f"{name} £{price:.2f}")\ntotal = 0\nfor name, price in ITEMS:\n    total += price\nprint(f"Total £{total:.2f}")\n',
             solution='ITEMS = [("pen", 1.20), ("pad", 2.50)]\n\ndef show_title():\n    print("== SHOP ==")\n\ndef show_items():\n    for name, price in ITEMS:\n        print(f"{name} £{price:.2f}")\n\ndef show_total():\n    total = 0\n    for name, price in ITEMS:\n        total += price\n    print(f"Total £{total:.2f}")\n\ndef main():\n    show_title()\n    show_items()\n    show_total()\n\nmain()', out="== SHOP ==\npen £1.20\npad £2.50\nTotal £3.70",
             tests=[T("defined", defines("show_title", "show_items", "show_total", "main"), True, hidden=True), T("total", "output_of(show_total)", "Total £3.70", hidden=True)], hints=["Move each part into its own def.", "main() calls them in order."]),
        task("debugging", "Fix: no brackets", "Nothing prints. Fix the calls:\n\n```\nLoading...\nDone\n```",
             requirements=["Keep the functions."], constraints=FN, starter='def load():\n    print("Loading...")\n\ndef done():\n    print("Done")\n\nload\ndone\n',
             solution='def load():\n    print("Loading...")\n\ndef done():\n    print("Done")\n\nload()\ndone()', out="Loading...\nDone", hints=["A call needs brackets.", "load()"]),
        task("debugging", "Fix: printed None", "This prints an extra `None`. Fix it:\n\n```\nHello\n```",
             requirements=["Keep the function."], constraints=FN, starter='def hello():\n    print("Hello")\n\nprint(hello())\n',
             solution='def hello():\n    print("Hello")\n\nhello()', out="Hello", hints=["hello already prints.", "Call it without print."]),
        task("real-world", "Traffic light", "Write `red()`, `amber()` and `green()` that each print their colour in capitals, and `cycle()` that calls them in the order red, amber, green, amber. Ask how many cycles and run them, numbering each:\n\n```\nCycles: 2\nCycle 1\nRED\nAMBER\nGREEN\nAMBER\nCycle 2\nRED\nAMBER\nGREEN\nAMBER\n```",
             requirements=["cycle calls the colour functions."], constraints=FN + INP, starter="", stdin="2\n",
             solution='def red():\n    print("RED")\n\ndef amber():\n    print("AMBER")\n\ndef green():\n    print("GREEN")\n\ndef cycle():\n    red()\n    amber()\n    green()\n    amber()\n\ncount = int(input("Cycles: "))\nfor n in range(1, count + 1):\n    print("Cycle", n)\n    cycle()',
             out="Cycles: 2\nCycle 1\nRED\nAMBER\nGREEN\nAMBER\nCycle 2\nRED\nAMBER\nGREEN\nAMBER",
             tests=[T("zero", "run_program('0\\n')", "Cycles: 0", hidden=True), T("cycle", "output_of(cycle)", "RED\nAMBER\nGREEN\nAMBER", hidden=True)], hints=["cycle() calls the four in order.", "for n in range(1, count + 1):"]),
    ],
    challenge=challenge("Intermediate", "Song chorus",
        "Write `chorus()` (prints `La la la` and `Sing along!`) and `verse()` that asks `Line: ` and prints it. Ask how many verses; after each verse sing the chorus:\n\n```\nVerses: 2\nLine: The sun is up\nThe sun is up\nLa la la\nSing along!\nLine: The day is new\nThe day is new\nLa la la\nSing along!\n```",
        requirements=["Two functions called from a loop."], constraints=FN + INP, starter="", stdin="2\nThe sun is up\nThe day is new\n",
        solution='def chorus():\n    print("La la la")\n    print("Sing along!")\n\ndef verse():\n    line = input("Line: ")\n    print(line)\n\nfor _ in range(int(input("Verses: "))):\n    verse()\n    chorus()',
        out="Verses: 2\nLine: The sun is up\nThe sun is up\nLa la la\nSing along!\nLine: The day is new\nThe day is new\nLa la la\nSing along!", sample_lines=3,
        tests=[T("one", "run_program('1\\nhey\\n')", "Verses: 1\nLine: hey\nhey\nLa la la\nSing along!", hidden=True)],
        hints=["Call verse() then chorus() in the loop.", "range(int(input(...)))"]),
)

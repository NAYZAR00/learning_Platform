"""Module 09, lessons 11-12: Variable scope and Recursion."""
from lib import *
from m09_l1_2 import FN, INP, defines

NO_GLOBAL = "not _has('Global')"
NO_LOOPS = "not _has('For') and not _has('While')"


def recursive(name):
    """Hidden test: the function calls itself."""
    return ("any(type(f).__name__ == 'FunctionDef' and f.name == '{0}' and any(type(c).__name__ == 'Call' and getattr(c.func, 'id', '') == '{0}' "
            "for c in __import__('ast').walk(f)) for f in __import__('ast').walk(_tree()))").format(name)


L11 = lesson(
    title="Variable scope",
    minutes=40,
    objectives=[
        "Tell local variables from global variables.",
        "Explain why a function's variables disappear when it returns.",
        "Read global values safely inside a function.",
        "Use `global` only when you really must, and know why to avoid it.",
        "Pass values in and return them out instead of sharing globals.",
    ],
    intro=P("""
        You've seen that changing a parameter inside a function doesn't change the variable outside. That's **scope** at work: the rules for where a name can be seen.

        Understanding scope explains a whole family of confusing bugs, and leads to cleaner functions that pass values in and return them out.
    """),
    definition=P("""
        A variable's **scope** is the part of the program where it can be used.

        - A **local** variable is created inside a function (including its parameters). It exists only while that call runs.
        - A **global** variable is created at the top level of the file. Code anywhere in the file can read it.

        ```
        total = 0          # global

        def add(n):
            result = n + 1     # local
            return result
        ```
    """),
    why=P("""
        - **Safety**: functions can use any local names without clashing with the rest of the program.
        - **Predictability**: a function that only uses its parameters always behaves the same.
        - **Debugging**: knowing which variable a name refers to explains `NameError` and `UnboundLocalError`.
    """),
    how=P("""
        When Python meets a name, it looks it up in order (often called **LEGB**):

        1. **L**ocal: inside the current function;
        2. **E**nclosing: inside any function this one is nested in;
        3. **G**lobal: the top level of the file;
        4. **B**uilt-in: names like `print`, `len`.

        **Assigning** to a name inside a function makes it local to that function, for the whole function. So if a function assigns `count = ...` anywhere, every `count` in that function is local, even before the assignment, which causes `UnboundLocalError`.

        `global count` at the top of a function says "assignments to count change the global one". It works, but makes code harder to follow; returning a value is usually better.
    """),
    syntax=dict(
        code=D('''
            RATE = 0.2            # global constant

            def with_tax(price):
                tax = price * RATE    # reads the global; tax is local
                return price + tax

            print(with_tax(50))
        '''),
        notes=[
            "Defined at the top level.",
            "price is local (a parameter).",
            "Reading a global is fine.",
            "tax vanishes when the call ends.",
            "Pass values in, get results out.",
        ],
    ),
    explanation=[
        dict(heading="Local variables", body=P("""
            ```
            def greet():
                message = "Hi"
                print(message)

            greet()
            print(message)    # NameError: message is local to greet
            ```

            Each call gets fresh local variables.
        """)),
        dict(heading="Global variables", body=P("""
            ```
            SCHOOL = "Oak Academy"

            def header():
                print(SCHOOL)    # reading a global works
            ```

            Constants in capitals are a good use of globals.
        """)),
        dict(heading="Shadowing", body=P("""
            ```
            name = "global"

            def show():
                name = "local"    # a new local, hides the global
                print(name)

            show()       # local
            print(name)  # global
            ```

            Same name, two separate variables.
        """)),
        dict(heading="The global keyword", body=P("""
            ```
            count = 0

            def bump():
                global count
                count += 1
            ```

            Without `global`, `count += 1` raises `UnboundLocalError`, because assigning makes `count` local. Prefer returning: `count = bump(count)`.
        """)),
        dict(heading="Passing and returning instead", body=P("""
            ```
            def bump(count):
                return count + 1

            score = 0
            score = bump(score)
            ```

            The function's effect is visible right at the call. This is easier to test and reuse.
        """)),
    ],
    examples=[
        example("Locals disappear", '''
            def make_total():
                total = 10 + 5
                print("inside:", total)

            make_total()
            print("total" in globals())
        ''', "inside: 15\nFalse", [
            "A function...",
            "...with a local variable.",
            "Visible inside.",
            "Run it.",
            "There's no global called total.",
        ]),
        example("Reading a global", '''
            GREETING = "Welcome"

            def greet(name):
                return f"{GREETING}, {name}!"

            print(greet("Ana"))
        ''', "Welcome, Ana!", [
            "A global constant.",
            "name is local.",
            "Reading GREETING is fine.",
            "Use it.",
        ]),
        example("Shadowing", '''
            colour = "blue"

            def paint():
                colour = "red"
                print("inside:", colour)

            paint()
            print("outside:", colour)
        ''', "inside: red\noutside: blue", [
            "Global colour.",
            "A function...",
            "...creates its own local colour.",
            "The local one.",
            "Call it.",
            "The global is untouched.",
        ]),
        example("The global keyword", '''
            visits = 0

            def visit():
                global visits
                visits += 1

            visit()
            visit()
            print(visits)
        ''', "2", [
            "A global counter.",
            "A function...",
            "...that declares it will change the global.",
            "Now this changes the global.",
            "Once.",
            "Twice.",
            "The global was changed.",
        ]),
        example("Return instead of global", '''
            def visit(count):
                return count + 1

            visits = 0
            visits = visit(visits)
            visits = visit(visits)
            print(visits)
        ''', "2", [
            "Take the value in...",
            "...give the new one back.",
            "The program owns the variable.",
            "Update it with the result.",
            "Again.",
            "Same result, clearer flow.",
        ]),
    ],
    applications=[
        dict(title="Constants", body="`TAX_RATE`, `MAX_LIVES` read by many functions."),
        dict(title="Helpers", body="Local working variables like `total` and `i` never clash."),
        dict(title="Games", body="Pass the state into `update(state)` and return the new state."),
        dict(title="Debugging", body="UnboundLocalError usually means a missing parameter or return."),
    ],
    comparison=dict(
        title="Local versus global variables",
        intro="Where they live and who can use them.",
        columns=["", "Local", "Global"],
        rows=[
            ["Created", "inside a function", "at the top level"],
            ["Lives for", "one call", "the whole program"],
            ["Readable from", "that function only", "anywhere in the file"],
            ["Changed inside a function", "freely", "only with `global`"],
        ],
    ),
    mistakes=[
        mistake("Using a local outside its function", '''
            def calc():
                result = 6 * 7
            calc()
            print(result)        # NameError
        ''', '''
            def calc():
                return 6 * 7
            result = calc()
            print(result)
        ''', "Return the value instead."),
        mistake("Changing a global without declaring it", '''
            score = 0
            def win():
                score += 10       # UnboundLocalError
        ''', '''
            score = 0
            def win(score):
                return score + 10
            score = win(score)
        ''', "Assignment makes score local; pass and return it."),
        mistake("Relying on globals for input", '''
            def area():
                return width * height    # depends on globals
        ''', '''
            def area(width, height):
                return width * height
        ''', "Parameters make the function self-contained."),
        mistake("Shadowing a built-in", '''
            list = [1, 2]
            list("abc")          # TypeError: list is now a list!
        ''', '''
            items = [1, 2]
            list("abc")
        ''', "Don't reuse names like list, sum, max for variables."),
    ],
    best=[
        "Use parameters for input and return for output.",
        "Keep globals for constants, in CAPITALS.",
        "Avoid `global` except in tiny scripts.",
        "Don't shadow built-in names.",
        "Keep functions short so their locals are easy to track.",
    ],
    summary=[
        "Local variables live inside one call.",
        "Global variables live at the top level and can be read anywhere.",
        "Assigning inside a function makes the name local.",
        "`global name` lets a function change a global (use sparingly).",
        "Passing and returning beats sharing globals.",
    ],
    quiz=[
        output('''
            x = 1

            def f():
                x = 2
                print(x)

            f()
            print(x)
        ''', ["2\n1", "2\n2", "1\n1"], 0, "The x inside f is a separate local.",
            whys={1: "The global isn't changed.", 2: "f prints its own x."}, topic="Shadowing"),
        output('''
            RATE = 3

            def times_rate(n):
                return n * RATE

            print(times_rate(4))
        ''', ["12", "4", "An error"], 0, "Reading a global inside a function works.",
            whys={1: "RATE is 3.", 2: "Reading globals is allowed."}, topic="Global variables"),
        output('''
            n = 0

            def inc():
                global n
                n += 5

            inc()
            inc()
            print(n)
        ''', ["10", "0", "5"], 0, "global lets inc change the global n twice.",
            whys={1: "global changes the outside n.", 2: "inc runs twice."}, topic="The global keyword"),
        output('''
            def add_one(n):
                return n + 1

            count = 5
            count = add_one(count)
            print(count)
        ''', ["6", "5", "None"], 0, "The returned value is stored back in count.",
            whys={1: "count is reassigned.", 2: "add_one returns a value."}, topic="Passing and returning instead"),
        choice("A variable created inside a function is...", ["local to that function", "global", "built-in", "shared by all functions"], 0,
               "Assigned inside a function means local.",
               whys={1: "Only top-level names are global.", 2: "Built-ins are names like len.", 3: "Each function has its own locals."}, topic="Local variables"),
        error('''
            score = 0

            def win():
                score = score + 10

            win()
        ''', 3, "score is local in win (it's assigned there), so reading it first fails.", raises="UnboundLocalError", topic="The global keyword"),
        blanks("Complete the code so it prints `1`.", '''
            clicks = 0

            def click():
                ___ clicks
                clicks += 1

            click()
            print(clicks)
        ''', ["global", "local", "return", "def"], ["global"], "Declare that clicks is the global one.", expect="1", topic="The global keyword"),
        match([["Local", "Lives for one call"], ["Global", "Defined at the top level"], ["global x", "Lets a function change x"], ["Shadowing", "A local hides a global of the same name"]],
              prompt="Match each term to its meaning.", topic="Local variables"),
        arrange("Arrange the lines so the program prints `3`.", ["def bump(n):", "    return n + 1", "total = 2", "total = bump(total)", "print(total)"],
                "Define, set, update with the return value, print.", expect="3", topic="Passing and returning instead"),
        write("Define `double(n)` returning n * 2. Starting from `value = 3`, double it twice by passing and returning, then print it.", "12", '''
            def double(n):
                return n * 2

            value = 3
            value = double(value)
            value = double(value)
            print(value)
        ''', "def double(n):\n    return n * 2\n\nvalue = 3\nvalue = double(value)\nvalue = double(value)\nprint(value)", topic="Passing and returning instead"),
    ],
    tasks=[
        task("easy", "Use a constant", "Define `with_vat(price)` that uses the global `VAT` and returns the price with VAT:\n\n```\n60.0\n```",
             requirements=["Read the global; don't pass it."], constraints=FN, starter="VAT = 0.2\n",
             solution="VAT = 0.2\n\ndef with_vat(price):\n    return price * (1 + VAT)\n\nprint(with_vat(50))", out="60.0",
             tests=[T("value", "with_vat(10)", 12.0, hidden=True)], hints=["Globals can be read inside functions.", "price * (1 + VAT)"]),
        task("easy", "Return, don't leak", "Make `calc` return its result so the last line works:\n\n```\n42\n```",
             requirements=["No global keyword."], constraints=FN, starter="def calc():\n    answer = 6 * 7\n\nprint(calc())\n",
             solution="def calc():\n    answer = 6 * 7\n    return answer\n\nprint(calc())", out="42",
             tests=[T("no global", NO_GLOBAL, True, hidden=True)], hints=["answer is local.", "return answer"]),
        task("easy", "Shadow check", "Without changing the function, add two prints after the call so the output is:\n\n```\ninside: 99\noutside: 1\n```",
             requirements=["Print the global after the call."], constraints=FN, starter='x = 1\n\ndef show():\n    x = 99\n    print("inside:", x)\n',
             solution='x = 1\n\ndef show():\n    x = 99\n    print("inside:", x)\n\nshow()\nprint("outside:", x)', out="inside: 99\noutside: 1", hints=["Call show() first.", "The global x is still 1."]),
        task("easy", "A counter with global", "Complete `tick` using `global` so the program prints 3:\n\n```\n3\n```",
             requirements=["Use the global keyword."], constraints=FN, starter="ticks = 0\n\ndef tick():\n    ticks += 1\n\ntick()\ntick()\ntick()\nprint(ticks)\n",
             solution="ticks = 0\n\ndef tick():\n    global ticks\n    ticks += 1\n\ntick()\ntick()\ntick()\nprint(ticks)", out="3", tests=[T("global", "_has('Global')", True, hidden=True)], hints=["Assigning makes ticks local.", "global ticks"]),
        task("easy", "A counter without global", "Rewrite the counter so `tick(n)` returns n + 1 and the program stores the result:\n\n```\n3\n```",
             requirements=["No global keyword."], constraints=FN, starter="",
             solution="def tick(n):\n    return n + 1\n\nticks = 0\nticks = tick(ticks)\nticks = tick(ticks)\nticks = tick(ticks)\nprint(ticks)", out="3",
             tests=[T("value", "tick(9)", 10, hidden=True), T("no global", NO_GLOBAL, True, hidden=True)], hints=["def tick(n): return n + 1", "ticks = tick(ticks)"]),
        task("intermediate", "Parameters not globals", "`area` reads the globals `w` and `h`. Rewrite it to take them as parameters and print the areas of 3×4 and 5×6:\n\n```\n12\n30\n```",
             requirements=["area uses only its parameters."], constraints=FN, starter="w = 3\nh = 4\n\ndef area():\n    return w * h\n\nprint(area())\n",
             solution="def area(w, h):\n    return w * h\n\nprint(area(3, 4))\nprint(area(5, 6))", out="12\n30",
             tests=[T("value", "area(2, 2)", 4, hidden=True)], hints=["def area(w, h):", "Remove the globals."]),
        task("intermediate", "Bank balance", "Write `deposit(balance, amount)` and `withdraw(balance, amount)` that return the new balance (a withdrawal bigger than the balance leaves it unchanged). Run the actions and print the balance after each:\n\n```\ndeposit 50 -> 150\nwithdraw 30 -> 120\nwithdraw 500 -> 120\n```",
             requirements=["No global keyword."], constraints=FN, starter='ACTIONS = [("deposit", 50), ("withdraw", 30), ("withdraw", 500)]\n',
             solution='ACTIONS = [("deposit", 50), ("withdraw", 30), ("withdraw", 500)]\n\ndef deposit(balance, amount):\n    return balance + amount\n\ndef withdraw(balance, amount):\n    if amount > balance:\n        return balance\n    return balance - amount\n\nbalance = 100\nfor action, amount in ACTIONS:\n    if action == "deposit":\n        balance = deposit(balance, amount)\n    else:\n        balance = withdraw(balance, amount)\n    print(f"{action} {amount} -> {balance}")',
             out="deposit 50 -> 150\nwithdraw 30 -> 120\nwithdraw 500 -> 120", tests=[T("withdraw", "withdraw(10, 10)", 0, hidden=True), T("no global", NO_GLOBAL, True, hidden=True)], hints=["Each function returns the new balance.", "balance = deposit(balance, amount)"]),
        task("intermediate", "Local working variables", "Write `stats(nums)` returning the total and average. Use local names `total` and `count`; then show that the global `total` is untouched:\n\n```\n(15, 5.0)\nglobal total: 999\n```",
             requirements=["Don't change the global."], constraints=FN, starter="total = 999\n",
             solution='total = 999\n\ndef stats(nums):\n    total = 0\n    count = 0\n    for n in nums:\n        total += n\n        count += 1\n    return total, total / count\n\nprint(stats([2, 4, 9]))\nprint("global total:", total)', out="(15, 5.0)\nglobal total: 999",
             tests=[T("value", "stats([1, 1])", (2, 1.0), hidden=True), T("no global", NO_GLOBAL, True, hidden=True)], hints=["The local total hides the global.", "return total, total / count"]),
        task("intermediate", "Don't shadow built-ins", "This program breaks because it uses `sum` as a variable. Rename the variable to `total` so both lines work:\n\n```\n10\n6\n```",
             requirements=["Keep the built-in sum working."], constraints=FN, starter="sum = 0\nfor n in [1, 2, 3, 4]:\n    sum += n\nprint(sum)\nprint(sum([1, 2, 3]))\n",
             solution="total = 0\nfor n in [1, 2, 3, 4]:\n    total += n\nprint(total)\nprint(sum([1, 2, 3]))", out="10\n6", tests=[T("not shadowed", "'sum =' not in _SOURCE", True, hidden=True)], hints=["sum is a built-in function.", "Use a different name: total."]),
        task("intermediate", "Game state", "Write `score_point(state, player)` returning a **new** dictionary with that player's score increased by 1 (don't change the one passed in). Read winners until `done` and print the final scores:\n\n```\nPoint to: red\nPoint to: blue\nPoint to: red\nPoint to: done\n{'red': 2, 'blue': 1}\n```",
             requirements=["Return a new dictionary."], constraints=FN + INP, starter="", stdin="red\nblue\nred\ndone\n",
             solution='def score_point(state, player):\n    new = state.copy()\n    new[player] = new.get(player, 0) + 1\n    return new\n\nscores = {"red": 0, "blue": 0}\nwhile True:\n    player = input("Point to: ")\n    if player == "done":\n        break\n    scores = score_point(scores, player)\nprint(scores)',
             out="Point to: red\nPoint to: blue\nPoint to: red\nPoint to: done\n{'red': 2, 'blue': 1}", sample_lines=2,
             tests=[T("unchanged", "(lambda s: (score_point(s, 'a'), s)[1])({'a': 0})", {"a": 0}, hidden=True)], hints=["state.copy()", "Store the returned dictionary."]),
        task("advanced", "Nested functions", "Write `make_counter()` that defines a local `count` and an inner function `step()` which uses `nonlocal count` to add 1 and return it. Return `step`. Print three steps:\n\n```\n1\n2\n3\n```",
             requirements=["Use nonlocal in the inner function."], constraints=FN, starter="",
             solution="def make_counter():\n    count = 0\n\n    def step():\n        nonlocal count\n        count += 1\n        return count\n\n    return step\n\ncounter = make_counter()\nprint(counter())\nprint(counter())\nprint(counter())", out="1\n2\n3",
             tests=[T("separate", "(lambda a, b: (a(), a(), b()))(make_counter(), make_counter())", (1, 2, 1), hidden=True), T("nonlocal", "_has('Nonlocal')", True, hidden=True)], hints=["nonlocal is like global but for the enclosing function.", "return step (no brackets)."]),
        task("advanced", "Refactor away globals", "Rewrite this shop so no function uses `global`: `add(basket, item, price)` returns the new total, and `report(basket, total)` returns the summary line:\n\n```\n3 items, £6.50\n```",
             requirements=["No global keyword."], constraints=FN,
             starter='basket = []\ntotal = 0\n\ndef add(item, price):\n    global total\n    basket.append(item)\n    total += price\n\ndef report():\n    print(f"{len(basket)} items, £{total:.2f}")\n\nadd("pen", 1.5)\nadd("pad", 3.0)\nadd("ink", 2.0)\nreport()\n',
             solution='def add(basket, total, item, price):\n    basket.append(item)\n    return total + price\n\ndef report(basket, total):\n    return f"{len(basket)} items, £{total:.2f}"\n\nbasket = []\ntotal = 0\ntotal = add(basket, total, "pen", 1.5)\ntotal = add(basket, total, "pad", 3.0)\ntotal = add(basket, total, "ink", 2.0)\nprint(report(basket, total))',
             out="3 items, £6.50", tests=[T("no global", NO_GLOBAL, True, hidden=True), T("report", "report(['a'], 2)", "1 items, £2.00", hidden=True)], hints=["Pass basket and total in.", "Return the new total."]),
        task("advanced", "Scope detective", "Each function below is called with the global `n = 10`. Write `results()` returning a list of what each returns, worked out by calling them:\n\n```\n[11, 5, 10]\n```",
             requirements=["Call the three functions."], constraints=FN,
             starter="n = 10\n\ndef a():\n    return n + 1\n\ndef b():\n    n = 5\n    return n\n\ndef c(n=n):\n    return n\n",
             solution="n = 10\n\ndef a():\n    return n + 1\n\ndef b():\n    n = 5\n    return n\n\ndef c(n=n):\n    return n\n\ndef results():\n    return [a(), b(), c()]\n\nprint(results())", out="[11, 5, 10]",
             tests=[T("value", "results()", [11, 5, 10], hidden=True)], hints=["a reads the global.", "b has its own local n."]),
        task("debugging", "Fix: UnboundLocalError", "This crashes with UnboundLocalError. Fix it by passing and returning (no `global`):\n\n```\n20\n```",
             requirements=["No global keyword."], constraints=FN, starter="score = 0\n\ndef win():\n    score = score + 10\n\nwin()\nwin()\nprint(score)\n",
             solution="def win(score):\n    return score + 10\n\nscore = 0\nscore = win(score)\nscore = win(score)\nprint(score)", out="20",
             tests=[T("no global", NO_GLOBAL, True, hidden=True)], hints=["Take score as a parameter.", "score = win(score)"]),
        task("debugging", "Fix: NameError", "This crashes with NameError. Make `make_greeting` return the message and print it:\n\n```\nHello, Fin!\n```",
             requirements=["No global keyword."], constraints=FN, starter='def make_greeting(name):\n    message = f"Hello, {name}!"\n\nmake_greeting("Fin")\nprint(message)\n',
             solution='def make_greeting(name):\n    message = f"Hello, {name}!"\n    return message\n\nprint(make_greeting("Fin"))', out="Hello, Fin!",
             tests=[T("no global", NO_GLOBAL, True, hidden=True)], hints=["message is local.", "Return it and print the call."]),
        task("real-world", "Thermostat", "Write `adjust(temp, target, step=0.5)` that returns temp moved one step towards target (not past it). Read a target, then simulate from 18.0 until it's reached, printing each temperature:\n\n```\nTarget: 19.5\n18.5\n19.0\n19.5\nReached 19.5\n```",
             requirements=["No global keyword; the loop stores each result."], constraints=FN + INP, starter="", stdin="19.5\n",
             solution='def adjust(temp, target, step=0.5):\n    if temp < target:\n        return min(temp + step, target)\n    if temp > target:\n        return max(temp - step, target)\n    return temp\n\ntarget = float(input("Target: "))\ntemp = 18.0\nwhile temp != target:\n    temp = adjust(temp, target)\n    print(temp)\nprint("Reached", temp)',
             out="Target: 19.5\n18.5\n19.0\n19.5\nReached 19.5",
             tests=[T("down", "adjust(20, 19.8)", 19.8, hidden=True), T("same", "adjust(5, 5)", 5, hidden=True), T("no global", NO_GLOBAL, True, hidden=True)], hints=["min/max stop it overshooting.", "temp = adjust(temp, target)"]),
    ],
    challenge=challenge("Intermediate", "Running average",
        "Write `make_averager()` that returns an inner function `add(x)`; each call adds x to a list kept in the enclosing scope and returns the average so far. Print three calls:\n\n```\n10.0\n15.0\n20.0\n```",
        requirements=["The list lives in the enclosing function."], constraints=FN, starter="",
        solution='def make_averager():\n    values = []\n\n    def add(x):\n        values.append(x)\n        return sum(values) / len(values)\n\n    return add\n\navg = make_averager()\nprint(avg(10))\nprint(avg(20))\nprint(avg(30))',
        out="10.0\n15.0\n20.0",
        tests=[T("separate", "(lambda a, b: (a(4), b(8)))(make_averager(), make_averager())", (4.0, 8.0), hidden=True)],
        hints=["values = [] in make_averager.", "append doesn't need nonlocal."]),
)

L12 = lesson(
    title="Recursion",
    minutes=45,
    objectives=[
        "Explain what a recursive function is.",
        "Write a base case and a recursive case.",
        "Trace recursive calls step by step.",
        "Solve problems like factorial, sums and countdowns recursively.",
        "Recognise and avoid infinite recursion.",
    ],
    intro=P("""
        A function can call other functions, and that includes **itself**. That's recursion: solving a problem by solving a smaller version of the same problem.

        Recursion suits problems that contain smaller copies of themselves, such as nested folders, family trees, or a factorial: `5! = 5 × 4!`.
    """),
    definition=P("""
        A **recursive function** is a function that calls itself. Every recursive function needs:

        - a **base case**: a simple input answered directly, with no further call;
        - a **recursive case**: the function calls itself on a **smaller** input and uses the result.

        ```
        def factorial(n):
            if n <= 1:                     # base case
                return 1
            return n * factorial(n - 1)    # recursive case
        ```
    """),
    why=P("""
        - **Natural fit**: some problems are defined recursively (factorial, Fibonacci, nested lists).
        - **Short solutions**: tree-like data is often far simpler with recursion.
        - **A way of thinking**: "assume the smaller problem is solved" is a powerful problem-solving habit.
    """),
    how=P("""
        Each call gets its own local variables and waits for the call it makes to return. For `factorial(3)`:

        ```
        factorial(3) = 3 * factorial(2)
                         factorial(2) = 2 * factorial(1)
                                          factorial(1) = 1      <- base case
                         factorial(2) = 2 * 1 = 2
        factorial(3) = 3 * 2 = 6
        ```

        Calls pile up until the base case, then results flow back. If the input never reaches the base case, the calls never stop and Python raises `RecursionError` (by default after about 1000 levels).
    """),
    syntax=dict(
        code=D('''
            def countdown(n):
                if n == 0:
                    print("Lift off!")
                    return
                print(n)
                countdown(n - 1)

            countdown(3)
        '''),
        notes=[
            "The function...",
            "Base case: stop at 0.",
            "Do the final step.",
            "Don't call again.",
            "Do this step.",
            "Recursive case: a smaller problem.",
            "Start it off.",
        ],
    ),
    explanation=[
        dict(heading="Base case", body=P("""
            The base case stops the recursion. Ask: what's the **smallest** input, and what's its answer?

            - factorial: `n <= 1` gives 1
            - sum of a list: empty list gives 0
            - countdown: 0 prints "Lift off!"
        """)),
        dict(heading="Recursive case", body=P("""
            Express the answer using the **same function on a smaller input**:

            ```
            def total(nums):
                if not nums:
                    return 0
                return nums[0] + total(nums[1:])
            ```

            Each call must move towards the base case (smaller n, shorter list).
        """)),
        dict(heading="Tracing calls", body=P("""
            ```
            total([4, 5, 6])
            = 4 + total([5, 6])
            = 4 + (5 + total([6]))
            = 4 + (5 + (6 + total([])))
            = 4 + (5 + (6 + 0))
            = 15
            ```

            Writing the calls out like this is the best way to understand or debug recursion.
        """)),
        dict(heading="Infinite recursion", body=P("""
            ```
            def bad(n):
                return n * bad(n - 1)     # no base case
            ```

            This raises `RecursionError: maximum recursion depth exceeded`. Also check the recursive call really gets smaller: `bad(n + 1)` never reaches 0.
        """)),
        dict(heading="Recursion versus loops", body=P("""
            Anything recursive can be written with a loop, and vice versa. Loops are usually faster and have no depth limit; recursion is clearer for nested or tree-shaped data, such as a list that contains lists.

            ```
            def flatten(items):
                result = []
                for item in items:
                    if isinstance(item, list):
                        result.extend(flatten(item))
                    else:
                        result.append(item)
                return result
            ```
        """)),
    ],
    examples=[
        example("Countdown", '''
            def countdown(n):
                if n == 0:
                    print("Go!")
                    return
                print(n)
                countdown(n - 1)

            countdown(3)
        ''', "3\n2\n1\nGo!", [
            "Calls itself.",
            "Base case.",
            "Final step.",
            "Stop.",
            "This step.",
            "A smaller problem.",
            "Start.",
        ]),
        example("Factorial", '''
            def factorial(n):
                if n <= 1:
                    return 1
                return n * factorial(n - 1)

            print(factorial(5))
            print(factorial(1))
        ''', "120\n1", [
            "n! = n × (n-1)!",
            "Base case.",
            "1! is 1.",
            "Recursive case.",
            "5 × 4 × 3 × 2 × 1.",
            "Straight to the base case.",
        ]),
        example("Sum of a list", '''
            def total(nums):
                if not nums:
                    return 0
                return nums[0] + total(nums[1:])

            print(total([4, 5, 6]))
        ''', "15", [
            "Works on a list.",
            "Empty list...",
            "...sums to 0.",
            "First item plus the sum of the rest.",
            "4 + 5 + 6.",
        ]),
        example("Seeing the calls", '''
            def power(base, exp):
                print("power", base, exp)
                if exp == 0:
                    return 1
                return base * power(base, exp - 1)

            print(power(2, 3))
        ''', "power 2 3\npower 2 2\npower 2 1\npower 2 0\n8", [
            "base to the exp.",
            "Show each call.",
            "Base case.",
            "Anything to the 0 is 1.",
            "One fewer each time.",
            "2 × 2 × 2 × 1.",
        ]),
        example("Nested lists", '''
            def count_items(items):
                count = 0
                for item in items:
                    if isinstance(item, list):
                        count += count_items(item)
                    else:
                        count += 1
                return count

            print(count_items([1, [2, 3], [4, [5, 6]]]))
        ''', "6", [
            "Count everything, however deep.",
            "Local counter.",
            "Each item.",
            "A list inside?",
            "Count inside it recursively.",
            "A plain item.",
            "Count it.",
            "Return the total.",
            "Six numbers at different depths.",
        ]),
    ],
    applications=[
        dict(title="File systems", body="Folders inside folders: list every file recursively."),
        dict(title="Maths", body="Factorials, powers, Fibonacci, greatest common divisor."),
        dict(title="Nested data", body="JSON with lists of dictionaries of lists."),
        dict(title="Puzzles", body="Towers of Hanoi, mazes, permutations."),
    ],
    comparison=dict(
        title="Recursion versus a loop",
        intro="Summing 1 to n.",
        columns=["", "Recursive", "Loop"],
        rows=[
            ["Code", "`return n + sum_to(n - 1)`", "`for i in range(1, n + 1): total += i`"],
            ["Stops when", "the base case is reached", "the range runs out"],
            ["Memory", "one call per level", "one variable"],
            ["Limit", "about 1000 levels", "none"],
        ],
    ),
    mistakes=[
        mistake("No base case", '''
            def factorial(n):
                return n * factorial(n - 1)
        ''', '''
            def factorial(n):
                if n <= 1:
                    return 1
                return n * factorial(n - 1)
        ''', "Without a base case it never stops: RecursionError."),
        mistake("Not getting smaller", '''
            def countdown(n):
                if n == 0:
                    return
                countdown(n)       # same n forever
        ''', '''
            def countdown(n):
                if n == 0:
                    return
                countdown(n - 1)
        ''', "Each call must move towards the base case."),
        mistake("Forgetting to return the recursive result", '''
            def total(nums):
                if not nums:
                    return 0
                nums[0] + total(nums[1:])     # result lost: returns None
        ''', '''
            def total(nums):
                if not nums:
                    return 0
                return nums[0] + total(nums[1:])
        ''', "Return the combined result."),
        mistake("Recursing where a loop is simpler", '''
            def print_all(items):
                if items:
                    print(items[0])
                    print_all(items[1:])
        ''', '''
            def print_all(items):
                for item in items:
                    print(item)
        ''', "For flat sequences, a loop is clearer and has no depth limit."),
    ],
    best=[
        "Write the base case first.",
        "Make sure every call moves towards it.",
        "Return the recursive result.",
        "Trace small inputs by hand.",
        "Use recursion for nested data; loops for flat sequences.",
    ],
    summary=[
        "A recursive function calls itself.",
        "The base case stops it; the recursive case shrinks the problem.",
        "Calls pile up, then results flow back.",
        "Missing or unreachable base cases cause RecursionError.",
        "Recursion shines on nested, tree-shaped data.",
    ],
    quiz=[
        output('''
            def f(n):
                if n == 0:
                    return 0
                return n + f(n - 1)

            print(f(4))
        ''', ["10", "4", "24"], 0, "4 + 3 + 2 + 1 + 0.",
            whys={1: "It adds every number down to 0.", 2: "That's multiplication (4!)."}, topic="Tracing calls"),
        output('''
            def show(n):
                if n == 0:
                    return
                show(n - 1)
                print(n)

            show(3)
        ''', ["1\n2\n3", "3\n2\n1", "0\n1\n2\n3"], 0, "Each print happens after the smaller call returns.",
            whys={1: "The recursive call comes before print.", 2: "n == 0 returns without printing."}, topic="Tracing calls"),
        output('''
            def length(s):
                if s == "":
                    return 0
                return 1 + length(s[1:])

            print(length("code"))
        ''', ["4", "3", "5"], 0, "One for each character.",
            whys={1: "Every character adds 1.", 2: "The empty string adds 0."}, topic="Recursive case"),
        output('''
            def fact(n):
                if n <= 1:
                    return 1
                return n * fact(n - 1)

            print(fact(4))
        ''', ["24", "10", "4"], 0, "4 × 3 × 2 × 1.",
            whys={1: "It multiplies, not adds.", 2: "It keeps multiplying down to 1."}, topic="Base case"),
        choice("What stops a recursive function from calling itself forever?", ["The base case", "The recursive case", "A for loop", "The return type"], 0,
               "The base case returns without another call.",
               whys={1: "That's the part that calls again.", 2: "Recursion doesn't need a loop.", 3: "Python doesn't declare return types."}, topic="Base case"),
        error('''
            def down(n):
                print(n)
                down(n - 1)

            down(3)
        ''', 2, "There's no base case, so it calls itself until the depth limit.", raises="RecursionError", topic="Infinite recursion"),
        blanks("Complete the function so it prints `8`.", '''
            def power(b, e):
                if e == ___:
                    return 1
                return b * ___(b, e - 1)

            print(power(2, 3))
        ''', ["0", "power", "1", "b"], ["0", "power"], "Stop at exponent 0; call power on a smaller exponent.", expect="8", topic="Recursive case"),
        match([["Base case", "Answered directly, no further call"], ["Recursive case", "Calls itself on a smaller input"], ["RecursionError", "Too many nested calls"], ["Tracing", "Writing out each call by hand"]],
              prompt="Match each term to its meaning.", topic="Infinite recursion"),
        arrange("Arrange the lines so the program prints `6`.", ["def total(n):", "    if n == 0:", "        return 0", "    return n + total(n - 1)", "print(total(3))"],
                "Base case first, then the recursive case, then the call.", expect="6", topic="Base case"),
        write("Write a recursive `count_down(n)` that prints n down to 1, one per line, then call it with 3.", "3\n2\n1", '''
            def count_down(n):
                if n == 0:
                    return
                print(n)
                count_down(n - 1)

            count_down(3)
        ''', "def count_down(n):\n    if n == 0:\n        return\n    print(n)\n    count_down(n - 1)\n\ncount_down(3)", topic="Recursion versus loops"),
    ],
    tasks=[
        task("easy", "Countdown", "Write a recursive `countdown(n)` that prints n down to 1, then `Lift off!`. No loops:\n\n```\n3\n2\n1\nLift off!\n```",
             requirements=["No loops."], constraints=FN, starter="",
             solution='def countdown(n):\n    if n == 0:\n        print("Lift off!")\n        return\n    print(n)\n    countdown(n - 1)\n\ncountdown(3)', out="3\n2\n1\nLift off!",
             tests=[T("zero", "output_of(countdown, 0)", "Lift off!", hidden=True), T("recursive", recursive("countdown"), True, hidden=True), T("no loops", NO_LOOPS, True, hidden=True)], hints=["Base case: n == 0.", "countdown(n - 1)"]),
        task("easy", "Factorial", "Write a recursive `factorial(n)`. Print `factorial(6)`:\n\n```\n720\n```",
             requirements=["No loops."], constraints=FN, starter="",
             solution="def factorial(n):\n    if n <= 1:\n        return 1\n    return n * factorial(n - 1)\n\nprint(factorial(6))", out="720",
             tests=[T("small", "[factorial(0), factorial(1), factorial(3)]", [1, 1, 6], hidden=True), T("recursive", recursive("factorial"), True, hidden=True), T("no loops", NO_LOOPS, True, hidden=True)], hints=["Base case n <= 1 returns 1.", "n * factorial(n - 1)"]),
        task("easy", "Sum to n", "Write a recursive `sum_to(n)` returning 1 + 2 + ... + n (0 for n = 0):\n\n```\n55\n```",
             requirements=["No loops."], constraints=FN, starter="",
             solution="def sum_to(n):\n    if n == 0:\n        return 0\n    return n + sum_to(n - 1)\n\nprint(sum_to(10))", out="55",
             tests=[T("zero", "sum_to(0)", 0, hidden=True), T("recursive", recursive("sum_to"), True, hidden=True), T("no loops", NO_LOOPS, True, hidden=True)], hints=["Base case: 0.", "n + sum_to(n - 1)"]),
        task("easy", "Power", "Write a recursive `power(base, exp)` for whole exp ≥ 0:\n\n```\n81\n1\n```",
             requirements=["No ** operator."], constraints=FN, starter="",
             solution="def power(base, exp):\n    if exp == 0:\n        return 1\n    return base * power(base, exp - 1)\n\nprint(power(3, 4))\nprint(power(7, 0))", out="81\n1",
             tests=[T("value", "power(2, 10)", 1024, hidden=True), T("no **", "_has('Pow')", False, hidden=True), T("recursive", recursive("power"), True, hidden=True)], hints=["Anything to the 0 is 1.", "base * power(base, exp - 1)"]),
        task("easy", "String length", "Write a recursive `length(s)` without using `len`:\n\n```\n6\n0\n```",
             requirements=["No len()."], constraints=FN, starter="",
             solution='def length(s):\n    if s == "":\n        return 0\n    return 1 + length(s[1:])\n\nprint(length("python"))\nprint(length(""))', out="6\n0",
             tests=[T("value", "length('ab')", 2, hidden=True), T("no len", "_calls('len')", 0, hidden=True), T("recursive", recursive("length"), True, hidden=True)], hints=["The empty string has length 0.", "1 + length(s[1:])"]),
        task("intermediate", "Sum a list", "Write a recursive `total(nums)` (no loops, no `sum`):\n\n```\n18\n0\n```",
             requirements=["No loops or sum()."], constraints=FN, starter="",
             solution="def total(nums):\n    if not nums:\n        return 0\n    return nums[0] + total(nums[1:])\n\nprint(total([3, 7, 8]))\nprint(total([]))", out="18\n0",
             tests=[T("value", "total([-1, 1, 5])", 5, hidden=True), T("no loops", NO_LOOPS, True, hidden=True), T("no sum", "_calls('sum')", 0, hidden=True)], hints=["Empty list: 0.", "nums[0] + total(nums[1:])"]),
        task("intermediate", "Reverse a string", "Write a recursive `reverse(s)` (no slicing with `[::-1]`, no loops):\n\n```\nnohtyp\n```",
             requirements=["No [::-1] and no loops."], constraints=FN, starter="",
             solution='def reverse(s):\n    if s == "":\n        return ""\n    return reverse(s[1:]) + s[0]\n\nprint(reverse("python"))', out="nohtyp",
             tests=[T("short", "[reverse(''), reverse('a'), reverse('ab')]", ["", "a", "ba"], hidden=True), T("no step slice", "'::-1' not in _SOURCE", True, hidden=True), T("no loops", NO_LOOPS, True, hidden=True)], hints=["reverse of the rest, then the first letter.", "reverse(s[1:]) + s[0]"]),
        task("intermediate", "Count down and up", "Write a recursive `bounce(n)` that prints n down to 1 and back up to n, with one print before and one after the recursive call:\n\n```\n3\n2\n1\n1\n2\n3\n```",
             requirements=["No loops."], constraints=FN, starter="",
             solution="def bounce(n):\n    if n == 0:\n        return\n    print(n)\n    bounce(n - 1)\n    print(n)\n\nbounce(3)", out="3\n2\n1\n1\n2\n3",
             tests=[T("one", "output_of(bounce, 1)", "1\n1", hidden=True), T("no loops", NO_LOOPS, True, hidden=True)], hints=["Print, recurse, print.", "Base case: n == 0."]),
        task("intermediate", "Digit sum", "Write a recursive `digit_sum(n)` for n ≥ 0 using `//` and `%` (no strings):\n\n```\nNumber: 4096\n19\n```",
             requirements=["No str()."], constraints=FN + INP, starter="", stdin="4096\n",
             solution='def digit_sum(n):\n    if n < 10:\n        return n\n    return n % 10 + digit_sum(n // 10)\n\nprint(digit_sum(int(input("Number: "))))', out="Number: 4096\n19",
             tests=[T("value", "[digit_sum(0), digit_sum(999)]", [0, 27], hidden=True), T("no str", "_calls('str')", 0, hidden=True)], hints=["n % 10 is the last digit.", "n // 10 removes it."]),
        task("intermediate", "Fibonacci", "Write a recursive `fib(n)` where fib(0) = 0, fib(1) = 1, and fib(n) = fib(n-1) + fib(n-2). Print the first 10 on one line:\n\n```\n0 1 1 2 3 5 8 13 21 34\n```",
             requirements=["fib is recursive."], constraints=FN, starter="",
             solution='def fib(n):\n    if n < 2:\n        return n\n    return fib(n - 1) + fib(n - 2)\n\nprint(" ".join([str(fib(i)) for i in range(10)]))', out="0 1 1 2 3 5 8 13 21 34",
             tests=[T("value", "fib(15)", 610, hidden=True), T("recursive", recursive("fib"), True, hidden=True)], hints=["Two base cases: 0 and 1.", "fib(n - 1) + fib(n - 2)"]),
        task("advanced", "Flatten", "Write a recursive `flatten(items)` that returns all values from a list of any nesting depth, in order:\n\n```\n[1, 2, 3, 4, 5, 6]\n```",
             requirements=["Works at any depth."], constraints=FN, starter="DATA = [1, [2, 3], [[4], [5, [6]]]]\n",
             solution="DATA = [1, [2, 3], [[4], [5, [6]]]]\n\ndef flatten(items):\n    result = []\n    for item in items:\n        if isinstance(item, list):\n            result.extend(flatten(item))\n        else:\n            result.append(item)\n    return result\n\nprint(flatten(DATA))", out="[1, 2, 3, 4, 5, 6]",
             tests=[T("empty", "flatten([[], [[]]])", [], hidden=True), T("deep", "flatten([[[[[7]]]]])", [7], hidden=True), T("recursive", recursive("flatten"), True, hidden=True)], hints=["isinstance(item, list)", "result.extend(flatten(item))"]),
        task("advanced", "Greatest common divisor", "Write a recursive `gcd(a, b)` using Euclid's rule: gcd(a, 0) = a, otherwise gcd(b, a % b). Read two numbers and print the result:\n\n```\nFirst: 84\nSecond: 36\nGCD: 12\n```",
             requirements=["gcd is recursive."], constraints=FN + INP, starter="", stdin="84\n36\n",
             solution='def gcd(a, b):\n    if b == 0:\n        return a\n    return gcd(b, a % b)\n\na = int(input("First: "))\nb = int(input("Second: "))\nprint("GCD:", gcd(a, b))', out="First: 84\nSecond: 36\nGCD: 12", sample_lines=2,
             tests=[T("values", "[gcd(7, 3), gcd(10, 0), gcd(12, 18)]", [1, 10, 6], hidden=True), T("recursive", recursive("gcd"), True, hidden=True)], hints=["Base case: b == 0.", "gcd(b, a % b)"]),
        task("advanced", "Folder sizes", "A folder is a dictionary: keys are names, values are a file size (int) or another folder (dict). Write a recursive `folder_size(folder)` and print the size of each top-level entry and the total:\n\n```\nnotes.txt: 4\nphotos: 1250\nschool: 340\nTotal: 1594\n```",
             requirements=["Works for any nesting depth."], constraints=FN,
             starter='DRIVE = {\n    "notes.txt": 4,\n    "photos": {"beach.jpg": 600, "trip": {"a.jpg": 400, "b.jpg": 250}},\n    "school": {"maths": {"hw1.txt": 20, "hw2.txt": 20}, "essay.doc": 300},\n}\n',
             solution='DRIVE = {\n    "notes.txt": 4,\n    "photos": {"beach.jpg": 600, "trip": {"a.jpg": 400, "b.jpg": 250}},\n    "school": {"maths": {"hw1.txt": 20, "hw2.txt": 20}, "essay.doc": 300},\n}\n\ndef folder_size(item):\n    if isinstance(item, int):\n        return item\n    return sum([folder_size(child) for child in item.values()])\n\nfor name, item in DRIVE.items():\n    print(f"{name}: {folder_size(item)}")\nprint("Total:", folder_size(DRIVE))',
             out="notes.txt: 4\nphotos: 1250\nschool: 340\nTotal: 1594",
             tests=[T("empty", "folder_size({})", 0, hidden=True), T("deep", "folder_size({'a': {'b': {'c': 9}}})", 9, hidden=True)], hints=["A file (int) is its own size.", "A folder's size is the sum of its children's sizes."]),
        task("debugging", "Fix: no base case", "This raises RecursionError. Add a base case so `fact(0)` and `fact(1)` are 1:\n\n```\n120\n```",
             requirements=["Keep it recursive."], constraints=FN, starter="def fact(n):\n    return n * fact(n - 1)\n\nprint(fact(5))\n",
             solution="def fact(n):\n    if n <= 1:\n        return 1\n    return n * fact(n - 1)\n\nprint(fact(5))", out="120",
             tests=[T("zero", "fact(0)", 1, hidden=True)], hints=["What's the smallest input?", "if n <= 1: return 1"]),
        task("debugging", "Fix: lost result", "This prints `None`. Fix the recursive case so it returns the count of vowels:\n\n```\n4\n```",
             requirements=["Keep it recursive."], constraints=FN, starter='def vowels(s):\n    if s == "":\n        return 0\n    here = 1 if s[0] in "aeiou" else 0\n    here + vowels(s[1:])\n\nprint(vowels("recursion"))\n',
             solution='def vowels(s):\n    if s == "":\n        return 0\n    here = 1 if s[0] in "aeiou" else 0\n    return here + vowels(s[1:])\n\nprint(vowels("recursion"))', out="4",
             tests=[T("value", "vowels('sky')", 0, hidden=True)], hints=["The result is calculated but thrown away.", "return here + vowels(s[1:])"]),
        task("real-world", "Comment thread", "Each comment is a dictionary with `author`, `text` and a list of `replies`. Write a recursive `show(comment, depth=0)` that prints each comment indented two spaces per level, and `count(comment)` returning the number of comments in the thread:\n\n```\nAna: Great post!\n  Ben: Thanks!\n    Ana: :)\n  Cy: Agreed\nComments: 4\n```",
             requirements=["Both functions are recursive."], constraints=FN,
             starter='THREAD = {"author": "Ana", "text": "Great post!", "replies": [\n    {"author": "Ben", "text": "Thanks!", "replies": [\n        {"author": "Ana", "text": ":)", "replies": []},\n    ]},\n    {"author": "Cy", "text": "Agreed", "replies": []},\n]}\n',
             solution='THREAD = {"author": "Ana", "text": "Great post!", "replies": [\n    {"author": "Ben", "text": "Thanks!", "replies": [\n        {"author": "Ana", "text": ":)", "replies": []},\n    ]},\n    {"author": "Cy", "text": "Agreed", "replies": []},\n]}\n\ndef show(comment, depth=0):\n    print("  " * depth + f"{comment[\'author\']}: {comment[\'text\']}")\n    for reply in comment["replies"]:\n        show(reply, depth + 1)\n\ndef count(comment):\n    return 1 + sum([count(reply) for reply in comment["replies"]])\n\nshow(THREAD)\nprint("Comments:", count(THREAD))',
             out="Ana: Great post!\n  Ben: Thanks!\n    Ana: :)\n  Cy: Agreed\nComments: 4",
             tests=[T("single", "count({'author': 'x', 'text': 'y', 'replies': []})", 1, hidden=True), T("show", "output_of(show, {'author': 'x', 'text': 'y', 'replies': []}, 2)", "x: y", hidden=True), T("recursive", recursive("show") + " and " + recursive("count"), True, hidden=True)],
             hints=["show(reply, depth + 1) for each reply.", "count is 1 plus the counts of the replies."]),
    ],
    challenge=challenge("Intermediate", "Palindrome check",
        "Write a recursive `is_palindrome(s)` that ignores case and anything that isn't a letter. Read phrases until `done`:\n\n```\nPhrase: Never odd or even\nTrue\nPhrase: Python\nFalse\nPhrase: done\n```",
        requirements=["The check itself is recursive."], constraints=FN + INP, starter="", stdin="Never odd or even\nPython\ndone\n",
        solution='def is_palindrome(s):\n    if len(s) <= 1:\n        return True\n    if s[0] != s[-1]:\n        return False\n    return is_palindrome(s[1:-1])\n\nwhile True:\n    phrase = input("Phrase: ")\n    if phrase == "done":\n        break\n    letters = "".join([ch.lower() for ch in phrase if ch.isalpha()])\n    print(is_palindrome(letters))',
        out="Phrase: Never odd or even\nTrue\nPhrase: Python\nFalse\nPhrase: done", sample_lines=2,
        tests=[T("short", "[is_palindrome(''), is_palindrome('a'), is_palindrome('ab')]", [True, True, False], hidden=True), T("recursive", recursive("is_palindrome"), True, hidden=True)],
        hints=["Compare the first and last letters.", "is_palindrome(s[1:-1])"]),
)

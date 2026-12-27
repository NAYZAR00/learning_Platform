"""Module 06, lessons 5-6: Nested conditions and Ternary operators."""
from lib import *

NST = ["Use what you know so far: `if`, `elif`, `else` and nesting.",
       "Spelling, spaces and capital letters in the output must match exactly."]
TER = ["Use what you know so far plus conditional expressions (`a if condition else b`).",
       "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]
NESTED = "any(type(n).__name__ == 'If' and any(type(m).__name__ == 'If' for b in n.body for m in __import__('ast').walk(b)) for n in __import__('ast').walk(_tree()))"
IFEXP = "sum(type(n).__name__ == 'IfExp' for n in __import__('ast').walk(_tree()))"
NO_IF_STMT = "not _has('If')"

L5 = lesson(
    title="Nested conditions",
    minutes=45,
    objectives=[
        "Put an `if` statement inside another `if`, `elif` or `else` block.",
        "Trace which blocks run in nested code.",
        "Use nesting when a second question only makes sense after the first.",
        "Flatten unnecessary nesting with `and` or `elif`.",
        "Use early checks to keep nesting shallow.",
    ],
    intro=P("""
        Some decisions come in stages. First: is the user logged in? Only **then**: are they an admin? First: is the input a number? Only **then**: is it in range?

        Putting an `if` inside another `if` is called **nesting**. It's powerful, but deep nesting quickly gets hard to read, so this lesson also shows how to keep it flat.
    """),
    definition=P("""
        A **nested condition** is an `if` statement inside the block of another `if`, `elif` or `else`:

        ```
        if outer_condition:
            if inner_condition:
                both are true
            else:
                outer true, inner false
        else:
            outer false
        ```

        The inner `if` is only checked when the outer block runs. Each level is indented 4 more spaces.
    """),
    why=P("""
        - **Staged questions**: the second check only makes sense after the first passes.
        - **Safety**: check that input is a number before checking its range.
        - **Different follow-ups**: each branch of the outer decision can ask its own next question.
    """),
    how=P("""
        Python runs nested code exactly as you'd expect: it checks the outer condition; if true, it enters the block and meets the inner `if` like any other statement.

        Indentation shows which `else` belongs to which `if`: an `else` pairs with the `if` at the **same** indentation.

        Nesting two `if`s with nothing else in the outer block is the same as one `if` with `and`:

        ```
        if a:              if a and b:
            if b:      =>      do_it()
                do_it()
        ```

        Prefer the flat version unless the outer block needs its own `else` or other code.
    """),
    syntax=dict(
        code=D('''
            logged_in = True
            is_admin = False

            if logged_in:
                print("Welcome back")
                if is_admin:
                    print("Admin tools enabled")
                else:
                    print("Standard account")
            else:
                print("Please log in")
        '''),
        notes=[
            "The inner `if` is indented inside the outer block.",
            "An `else` pairs with the `if` at the same indent.",
            "The inner check only happens when the outer one is true.",
            "Keep nesting to two or three levels.",
        ],
    ),
    explanation=[
        dict(heading="Tracing nested code", body=P("""
            Work from the outside in. For `logged_in = True`, `is_admin = False`: the outer `if` is true, so "Welcome back" prints; then the inner `if` is false, so its `else` prints "Standard account". The outer `else` is skipped.
        """)),
        dict(heading="When nesting is right", body=P("""
            Nest when the outer branch needs its own work or its own `else`, or when the inner check is only **safe** after the outer one:

            ```
            if text.isdigit():
                age = int(text)
                if age >= 18:
                    print("Adult")
                else:
                    print("Child")
            else:
                print("Not a number")
            ```
        """)),
        dict(heading="Flattening with and", body=P("""
            ```
            if age >= 18:                 if age >= 18 and has_ticket:
                if has_ticket:      =>        print("Enter")
                    print("Enter")
            ```

            The flat version says the rule in one line.
        """)),
        dict(heading="Flattening with elif", body=P("""
            An `if` that is the only thing inside an `else` can become an `elif`:

            ```
            if score >= 70:              if score >= 70:
                grade = "A"                  grade = "A"
            else:                  =>    elif score >= 50:
                if score >= 50:              grade = "C"
                    grade = "C"
            ```
        """)),
        dict(heading="Check problems first", body=P("""
            Deep nesting often comes from wrapping all the real work in validity checks. Handle the problem cases first with `if/elif`, and leave the normal case in the final `else`:

            ```
            if not text.isdigit():
                print("Not a number")
            elif int(text) > 120:
                print("Too old")
            else:
                print("OK")
            ```
        """)),
    ],
    examples=[
        example("Login and role", '''
            logged_in = True
            is_admin = False
            if logged_in:
                print("Welcome back")
                if is_admin:
                    print("Admin tools enabled")
                else:
                    print("Standard account")
            else:
                print("Please log in")
        ''', "Welcome back\nStandard account", [
            "Logged in...",
            "...but not an admin.",
            "Outer check: True.",
            "Runs.",
            "Inner check: False...",
            "",
            "...so the inner else...",
            "...runs.",
            "Outer else: skipped.",
            "",
        ]),
        example("Check, then convert, then compare", '''
            text = input("Age: ")
            if text.isdigit():
                age = int(text)
                if age >= 18:
                    print("Adult")
                else:
                    print("Child")
            else:
                print("Not a number")
        ''', "Age: 12\nChild", [
            "Raw text.",
            "Safe to convert?",
            "Yes: convert.",
            "Now the range check is safe.",
            "",
            "12 is under 18...",
            "...so Child.",
            "Only for non-numbers.",
            "",
        ], stdin="12\n"),
        example("Different follow-up questions", '''
            pet = "dog"
            if pet == "dog":
                size = "large"
                if size == "large":
                    print("Big walks needed")
            else:
                print("Indoor pet")
        ''', "Big walks needed", [
            "The pet.",
            "Dog branch.",
            "A detail only dogs have here.",
            "Asked only about dogs.",
            "",
            "Other pets.",
            "",
        ]),
        example("Flattened with and", '''
            age = 20
            has_ticket = True
            if age >= 18 and has_ticket:
                print("Enter")
        ''', "Enter", [
            "Old enough...",
            "...with a ticket.",
            "One flat condition instead of two nested ifs.",
            "",
        ]),
        example("Problems first", '''
            text = input("Score: ")
            if not text.isdigit():
                print("Not a number")
            elif int(text) > 100:
                print("Too high")
            else:
                print("Score saved:", int(text))
        ''', "Score: 85\nScore saved: 85", [
            "Raw text.",
            "Handle bad input first...",
            "",
            "...then out-of-range...",
            "",
            "...the normal case is left, with no nesting.",
            "",
        ], stdin="85\n"),
    ],
    applications=[
        dict(title="Account pages", body="Logged in? Then: which role?"),
        dict(title="Input handling", body="A number? Then: in range?"),
        dict(title="Games", body="Hit the enemy? Then: was it a critical hit?"),
        dict(title="Checkout", body="Card accepted? Then: is the delivery address valid?"),
    ],
    comparison=dict(
        title="Nested or flat?",
        intro="Choose the simplest structure that says the rule.",
        columns=["Situation", "Use"],
        rows=[
            ["Both conditions needed, nothing else to do", "`if a and b:`"],
            ["An `else` holding only another `if`", "`elif`"],
            ["Outer branch has its own work or `else`", "nesting"],
            ["Inner check only safe after the outer", "nesting, or problems-first `elif`"],
        ],
    ),
    mistakes=[
        mistake("The else on the wrong level", '''
            if logged_in:
                if is_admin:
                    print("Admin")
            else:
                print("Standard")   # runs when NOT logged in!
        ''', '''
            if logged_in:
                if is_admin:
                    print("Admin")
                else:
                    print("Standard")
        ''', "An `else` belongs to the `if` it lines up with."),
        mistake("Nesting that should be and", '''
            if age >= 18:
                if has_id:
                    print("Served")
        ''', '''
            if age >= 18 and has_id:
                print("Served")
        ''', "With nothing else in the outer block, `and` is clearer."),
        mistake("Converting before checking", '''
            age = int(text)
            if text.isdigit():
                print(age)
        ''', '''
            if text.isdigit():
                age = int(text)
                print(age)
        ''', "The check must come before the risky conversion."),
        mistake("Too deep", '''
            if a:
                if b:
                    if c:
                        if d:
                            go()
        ''', '''
            if a and b and c and d:
                go()
        ''', "More than two or three levels is hard to follow."),
    ],
    best=[
        "Nest only when the outer branch needs its own work or `else`.",
        "Flatten `if` inside `if` to `and`.",
        "Flatten `else: if` to `elif`.",
        "Handle problem cases first to avoid deep nesting.",
        "Line up every `else` with its own `if`.",
    ],
    summary=[
        "A nested `if` sits inside another block and is checked only when that block runs.",
        "Each level adds 4 spaces of indentation.",
        "`else` pairs with the `if` at the same indentation.",
        "Nesting can often be flattened with `and` or `elif`.",
        "Use nesting for staged, dependent checks.",
    ],
    quiz=[
        output('''
            a, b = True, False
            if a:
                if b:
                    print("both")
                else:
                    print("only a")
            else:
                print("not a")
        ''', ["only a", "both", "not a"], 0, "Outer true, inner false: the inner else.",
            whys={1: "b is False.", 2: "a is True, so the outer else is skipped."}, topic="Tracing nested code"),
        output('''
            x = 5
            if x > 0:
                if x > 10:
                    print("big")
            else:
                print("negative")
            print("end")
        ''', ["end", "big\nend", "negative\nend"], 0, "Outer true, inner false with no inner else.",
            whys={1: "5 isn't above 10.", 2: "The outer condition is true."}, topic="Tracing nested code"),
        output('''
            x = -1
            if x > 0:
                print("A")
                if x > 5:
                    print("B")
            print("C")
        ''', ["C", "A\nC", "A\nB\nC"], 0, "The outer is false, so nothing inside runs.",
            whys={1: "-1 isn't above 0.", 2: "Nothing inside the outer block runs."}, topic="Tracing nested code"),
        output('''
            t = "12"
            if t.isdigit():
                if int(t) >= 18:
                    print("adult")
                else:
                    print("child")
        ''', ["child", "adult", "Nothing"], 0, "A number, and under 18.",
            whys={1: "12 is under 18.", 2: "Both checks lead to the inner else."}, topic="When nesting is right"),
        choice("Which flat code matches `if a:` with only `if b: go()` inside it?", ["if a and b: go()", "if a or b: go()", "if a: go()\\nif b: go()", "if not a and b: go()"], 0,
               "Both must be true.",
               whys={1: "or needs only one.", 2: "That would run go() twice or when only one is true.", 3: "That reverses a."}, topic="Flattening with and"),
        error('''
            ok = True
            if ok:
                if 2 > 1:
                print("yes")
        ''', 3, "The inner block needs one more indent.", raises="IndentationError", topic="Tracing nested code"),
        blanks("Complete the flat version of `if x > 0:` containing `if x < 10:`.", '''
            x = 4
            if x > 0 ___ x < 10:
                print("single digit")
        ''', ["and", "or", "not", "if"], ["and"], "Both conditions must hold.", expect="single digit", topic="Flattening with and"),
        match([["if inside if, nothing else", "Flatten with and"], ["else containing only an if", "Flatten with elif"], ["Inner check unsafe on its own", "Keep the nesting"], ["Four levels deep", "Check problems first"]],
              prompt="Match each situation to the best fix.", topic="Flattening with elif"),
        arrange("Arrange the lines so the program prints `Standard`.", ["logged_in = True", "is_admin = False", "if logged_in:", "    if is_admin:", '        print("Admin")', "    else:", '        print("Standard")'],
                "Outer if, then the inner if-else indented inside.", expect="Standard", topic="Tracing nested code"),
        write("With `n = 7`, print `odd and positive` using an `if n > 0:` with an `if n % 2 == 1:` inside it.", "odd and positive", '''
            n = 7
            if n > 0:
                if n % 2 == 1:
                    print("odd and positive")
        ''', 'n = 7\nif n > 0:\n    if n % 2 == 1:\n        print("odd and positive")', topic="Tracing nested code"),
    ],
    tasks=[
        task("easy", "Account check", "With `logged_in = True` and `is_admin = True`, print `Please log in`, `Standard account` or `Admin account` using a nested if-else:\n\n```\nAdmin account\n```",
             requirements=["Nest the role check inside the login check."], constraints=NST, starter="logged_in = True\nis_admin = True\n",
             solution='logged_in = True\nis_admin = True\nif logged_in:\n    if is_admin:\n        print("Admin account")\n    else:\n        print("Standard account")\nelse:\n    print("Please log in")', out="Admin account", tests=[T("nested", NESTED, True, hidden=True)], hints=["if logged_in: then if is_admin:", "Two else blocks."]),
        task("easy", "Flatten it", "Rewrite this nested code as a single `if` with `and`:\n\n```\nEnjoy the film\n```",
             requirements=["No nesting."], constraints=NST, starter='age = 15\nhas_ticket = True\nif age >= 12:\n    if has_ticket:\n        print("Enjoy the film")\n',
             solution='age = 15\nhas_ticket = True\nif age >= 12 and has_ticket:\n    print("Enjoy the film")', out="Enjoy the film", tests=[T("flat", NESTED, False, hidden=True)], hints=["Join the conditions with and.", "One if."]),
        task("easy", "elif instead", "Rewrite this with `elif` instead of an `if` inside `else`:\n\n```\nB\n```",
             requirements=["No nesting."], constraints=NST, starter='score = 65\nif score >= 70:\n    print("A")\nelse:\n    if score >= 60:\n        print("B")\n    else:\n        print("C")\n',
             solution='score = 65\nif score >= 70:\n    print("A")\nelif score >= 60:\n    print("B")\nelse:\n    print("C")', out="B", tests=[T("flat", "'else:\\n    if' in _SOURCE", False, hidden=True)], hints=["else: if becomes elif.", "Dedent the inner lines."]),
        task("easy", "Weather plan", "With `raining = False` and `temp = 24`: if it's raining print `Take an umbrella`; otherwise, inside the else, print `Wear shorts` if it's above 20 or `Take a jumper` if not:\n\n```\nWear shorts\n```",
             requirements=["Nest the temperature check in the else."], constraints=NST, starter="raining = False\ntemp = 24\n",
             solution='raining = False\ntemp = 24\nif raining:\n    print("Take an umbrella")\nelse:\n    if temp > 20:\n        print("Wear shorts")\n    else:\n        print("Take a jumper")', out="Wear shorts", tests=[T("nested", "'else:\\n    if' in _SOURCE", True, hidden=True)], hints=["else: then an if inside.", "Indent the inner if 4 spaces."]),
        task("easy", "Positive and even", "With `n = 12`, print `positive even`, `positive odd` or `not positive`, nesting the even check inside the positive check:\n\n```\npositive even\n```",
             requirements=["Nested if-else."], constraints=NST, starter="n = 12\n",
             solution='n = 12\nif n > 0:\n    if n % 2 == 0:\n        print("positive even")\n    else:\n        print("positive odd")\nelse:\n    print("not positive")', out="positive even", tests=[T("nested", NESTED, True, hidden=True)], hints=["Outer: n > 0", "Inner: n % 2 == 0"]),
        task("intermediate", "Safe age", "Ask for an age as text. If it's not all digits print `Not a number`. Otherwise convert it and print `Adult` (18+) or `Child`:\n\n```\nAge: 30\nAdult\n```",
             requirements=["Only convert inside the digit check."], constraints=NST + INP, starter="", stdin="30\n",
             solution='text = input("Age: ")\nif text.isdigit():\n    age = int(text)\n    if age >= 18:\n        print("Adult")\n    else:\n        print("Child")\nelse:\n    print("Not a number")', out="Age: 30\nAdult",
             tests=[T("child", "run_program('9\\n')", "Age: 9\nChild", hidden=True), T("words", "run_program('old\\n')", "Age: old\nNot a number", hidden=True)], hints=["if text.isdigit():", "Convert, then compare inside."]),
        task("intermediate", "Ticket machine", "Ask for an age and whether they're a student. Under 18: `£5`. 18 and over: students pay `£7`, others `£10`:\n\n```\nAge: 20\nStudent (yes/no): yes\nPrice: £7\n```",
             requirements=["Ask the student question for everyone, but only use it for adults with a nested if."], constraints=NST + INP, starter="", stdin="20\nyes\n",
             solution='age = int(input("Age: "))\nstudent = input("Student (yes/no): ").strip().lower() == "yes"\nif age < 18:\n    price = 5\nelse:\n    if student:\n        price = 7\n    else:\n        price = 10\nprint(f"Price: £{price}")', out="Age: 20\nStudent (yes/no): yes\nPrice: £7", sample_lines=2,
             tests=[T("child student", "run_program('12\\nyes\\n')", "Age: 12\nStudent (yes/no): yes\nPrice: £5", hidden=True), T("adult", "run_program('40\\nno\\n')", "Age: 40\nStudent (yes/no): no\nPrice: £10", hidden=True)],
             hints=["Outer: age < 18", "Inner (in else): if student"]),
        task("intermediate", "Login", "With `USER = \"ana\"` and `PASSWORD = \"pa55\"`, ask for both. Print `Unknown user` if the username is wrong; otherwise print `Welcome, ana` or `Wrong password`:\n\n```\nUsername: ana\nPassword: pass\nWrong password\n```",
             requirements=["Only check the password for the right user."], constraints=NST + INP, starter='USER = "ana"\nPASSWORD = "pa55"\n', stdin="ana\npass\n",
             solution='USER = "ana"\nPASSWORD = "pa55"\nuser = input("Username: ")\npw = input("Password: ")\nif user == USER:\n    if pw == PASSWORD:\n        print("Welcome,", user)\n    else:\n        print("Wrong password")\nelse:\n    print("Unknown user")', out="Username: ana\nPassword: pass\nWrong password", sample_lines=2,
             tests=[T("ok", "run_program('ana\\npa55\\n')", "Username: ana\nPassword: pa55\nWelcome, ana", hidden=True), T("unknown", "run_program('bo\\npa55\\n')", "Username: bo\nPassword: pa55\nUnknown user", hidden=True)],
             hints=["Outer: user == USER", "Inner: pw == PASSWORD"]),
        task("intermediate", "Problems first", "Rewrite the nested starter with no nesting, handling the problem cases first with `if`/`elif` and the normal case in `else`:\n\n```\nScore: 150\nOut of range\n```",
             requirements=["No nested ifs; same messages."], constraints=NST + INP, starter='text = input("Score: ")\nif text.isdigit():\n    if int(text) <= 100:\n        print("Saved", text)\n    else:\n        print("Out of range")\nelse:\n    print("Not a number")\n', stdin="150\n",
             solution='text = input("Score: ")\nif not text.isdigit():\n    print("Not a number")\nelif int(text) > 100:\n    print("Out of range")\nelse:\n    print("Saved", text)', out="Score: 150\nOut of range",
             tests=[T("ok", "run_program('80\\n')", "Score: 80\nSaved 80", hidden=True), T("words", "run_program('x\\n')", "Score: x\nNot a number", hidden=True), T("flat", NESTED, False, hidden=True)],
             hints=["if not text.isdigit():", "elif int(text) > 100:"]),
        task("intermediate", "Shipping", "Ask for a country and an order total. UK orders: free over £30, else £3. Other countries: free over £100, else £12:\n\n```\nCountry: France\nOrder (£): 80\nShipping: £12\n```",
             requirements=["Nest the total check inside each country branch."], constraints=NST + INP, starter="", stdin="France\n80\n",
             solution='country = input("Country: ").strip().lower()\ntotal = float(input("Order (£): "))\nif country == "uk":\n    if total > 30:\n        shipping = 0\n    else:\n        shipping = 3\nelse:\n    if total > 100:\n        shipping = 0\n    else:\n        shipping = 12\nprint(f"Shipping: £{shipping}")', out="Country: France\nOrder (£): 80\nShipping: £12", sample_lines=2,
             tests=[T("uk free", "run_program('UK\\n31\\n')", "Country: UK\nOrder (£): 31\nShipping: £0", hidden=True), T("uk paid", "run_program('uk\\n30\\n')", "Country: uk\nOrder (£): 30\nShipping: £3", hidden=True), T("abroad free", "run_program('Spain\\n150\\n')", "Country: Spain\nOrder (£): 150\nShipping: £0", hidden=True)],
             hints=["Lower the country.", "Each branch has its own if-else."]),
        task("advanced", "Quadratic roots", "For ax² + bx + c, ask for a, b and c. If a is 0, print `Not a quadratic`. Otherwise use the discriminant d = b² − 4ac: two roots (d > 0, print both with 2 decimals, `+` root first), one root (d = 0), or no real roots:\n\n```\na: 1\nb: -3\nc: 2\nTwo roots: 2.00 and 1.00\n```",
             requirements=["Nest the discriminant chain inside the a check."], constraints=NST + INP, starter="", stdin="1\n-3\n2\n",
             solution='a = float(input("a: "))\nb = float(input("b: "))\nc = float(input("c: "))\nif a == 0:\n    print("Not a quadratic")\nelse:\n    d = b ** 2 - 4 * a * c\n    if d > 0:\n        r1 = (-b + d ** 0.5) / (2 * a)\n        r2 = (-b - d ** 0.5) / (2 * a)\n        print(f"Two roots: {r1:.2f} and {r2:.2f}")\n    elif d == 0:\n        print(f"One root: {-b / (2 * a):.2f}")\n    else:\n        print("No real roots")',
             out="a: 1\nb: -3\nc: 2\nTwo roots: 2.00 and 1.00", sample_lines=2,
             tests=[T("one", "run_program('1\\n2\\n1\\n')", "a: 1\nb: 2\nc: 1\nOne root: -1.00", hidden=True), T("none", "run_program('1\\n0\\n1\\n')", "a: 1\nb: 0\nc: 1\nNo real roots", hidden=True), T("a zero", "run_program('0\\n2\\n1\\n')", "a: 0\nb: 2\nc: 1\nNot a quadratic", hidden=True)],
             hints=["d = b ** 2 - 4 * a * c", "d ** 0.5 is the square root."]),
        task("advanced", "Lift access", "A lift goes to floors 0-10. Floor 10 needs a key card. Ask for a floor (as text) and whether they have a card. Print `Not a floor` for non-numbers, `No such floor` for numbers over 10, `Key card needed` for floor 10 without a card, otherwise `Going to floor N`:\n\n```\nFloor: 10\nKey card (yes/no): no\nKey card needed\n```",
             requirements=["Check the text before converting."], constraints=NST + INP, starter="", stdin="10\nno\n",
             solution='text = input("Floor: ")\ncard = input("Key card (yes/no): ") == "yes"\nif not text.isdigit():\n    print("Not a floor")\nelse:\n    floor = int(text)\n    if floor > 10:\n        print("No such floor")\n    elif floor == 10 and not card:\n        print("Key card needed")\n    else:\n        print("Going to floor", floor)',
             out="Floor: 10\nKey card (yes/no): no\nKey card needed", sample_lines=2,
             tests=[T("card", "run_program('10\\nyes\\n')", "Floor: 10\nKey card (yes/no): yes\nGoing to floor 10", hidden=True), T("high", "run_program('12\\nyes\\n')", "Floor: 12\nKey card (yes/no): yes\nNo such floor", hidden=True), T("text", "run_program('top\\nno\\n')", "Floor: top\nKey card (yes/no): no\nNot a floor", hidden=True), T("normal", "run_program('3\\nno\\n')", "Floor: 3\nKey card (yes/no): no\nGoing to floor 3", hidden=True)],
             hints=["Not a number first.", "Inside else: a small chain."]),
        task("advanced", "Leap year by steps", "Work out a leap year with nested ifs instead of one long expression: divisible by 4? then by 100? then by 400?\n\n```\nYear: 1900\nNot a leap year\n```",
             requirements=["Three nested levels; no `and`/`or`."], constraints=NST + INP, starter="", stdin="1900\n",
             solution='year = int(input("Year: "))\nif year % 4 == 0:\n    if year % 100 == 0:\n        if year % 400 == 0:\n            print("Leap year")\n        else:\n            print("Not a leap year")\n    else:\n        print("Leap year")\nelse:\n    print("Not a leap year")', out="Year: 1900\nNot a leap year",
             tests=[T("2000", "run_program('2000\\n')", "Year: 2000\nLeap year", hidden=True), T("2024", "run_program('2024\\n')", "Year: 2024\nLeap year", hidden=True), T("2023", "run_program('2023\\n')", "Year: 2023\nNot a leap year", hidden=True), T("no and/or", "_has('BoolOp')", False, hidden=True)],
             hints=["Outer: % 4", "Middle: % 100, inner: % 400"]),
        task("debugging", "Fix: the else on the wrong level", "Admins see `Admin`, other logged-in users should see `Standard`, and logged-out users `Please log in`. Fix the indentation:\n\n```\nStandard\n```",
             requirements=["Add the missing outer else too."], constraints=NST, starter='logged_in = True\nis_admin = False\nif logged_in:\n    if is_admin:\n        print("Admin")\nelse:\n    print("Standard")\n',
             solution='logged_in = True\nis_admin = False\nif logged_in:\n    if is_admin:\n        print("Admin")\n    else:\n        print("Standard")\nelse:\n    print("Please log in")', out="Standard", tests=[T("has log in", "_quoted('Please log in')", True, hidden=True)], hints=["The Standard else belongs to the inner if.", "Indent it, then add an outer else."]),
        task("debugging", "Fix: converting too early", "This crashes when the input isn't a number. Fix it so it prints `Not a number` instead:\n\n```\nAge: ten\nNot a number\n```",
             requirements=["Keep both messages."], constraints=NST + INP, starter='text = input("Age: ")\nage = int(text)\nif text.isdigit():\n    print("In 5 years:", age + 5)\nelse:\n    print("Not a number")\n', stdin="ten\n",
             solution='text = input("Age: ")\nif text.isdigit():\n    age = int(text)\n    print("In 5 years:", age + 5)\nelse:\n    print("Not a number")', out="Age: ten\nNot a number",
             tests=[T("number", "run_program('10\\n')", "Age: 10\nIn 5 years: 15", hidden=True)], hints=["int() runs before the check.", "Move it inside the if."]),
        task("real-world", "Cash machine", "With `BALANCE = 120` and `PIN = \"4321\"`, ask for a PIN and an amount. Wrong PIN: `Incorrect PIN`. Right PIN: if the amount isn't a multiple of 10 print `Use multiples of 10`; if it's more than the balance print `Insufficient funds`; otherwise print the cash given and the new balance:\n\n```\nPIN: 4321\nAmount: 50\nTake your cash: £50\nNew balance: £70\n```",
             requirements=["Check the PIN first, then a chain inside."], constraints=NST + INP, starter='BALANCE = 120\nPIN = "4321"\n', stdin="4321\n50\n",
             solution='BALANCE = 120\nPIN = "4321"\npin = input("PIN: ")\namount = int(input("Amount: "))\nif pin == PIN:\n    if amount % 10 != 0:\n        print("Use multiples of 10")\n    elif amount > BALANCE:\n        print("Insufficient funds")\n    else:\n        print(f"Take your cash: £{amount}")\n        print(f"New balance: £{BALANCE - amount}")\nelse:\n    print("Incorrect PIN")',
             out="PIN: 4321\nAmount: 50\nTake your cash: £50\nNew balance: £70", sample_lines=2,
             tests=[T("wrong pin", "run_program('1111\\n50\\n')", "PIN: 1111\nAmount: 50\nIncorrect PIN", hidden=True), T("too much", "run_program('4321\\n200\\n')", "PIN: 4321\nAmount: 200\nInsufficient funds", hidden=True), T("odd amount", "run_program('4321\\n25\\n')", "PIN: 4321\nAmount: 25\nUse multiples of 10", hidden=True)],
             hints=["Outer: pin == PIN", "Inner: multiples, then balance, then success."]),
    ],
    challenge=challenge("Intermediate", "Restaurant table",
        "Ask for party size and whether they booked. Parties over 8 get `Please call us`. Booked parties of 8 or fewer get `Your table is ready`. Unbooked parties: up to 4 get `Table in 10 minutes`, larger ones `Table in 30 minutes`:\n\n```\nParty size: 6\nBooked (yes/no): no\nTable in 30 minutes\n```",
        requirements=["Nest the size check inside the unbooked branch."], constraints=NST + INP, starter="", stdin="6\nno\n",
        solution='size = int(input("Party size: "))\nbooked = input("Booked (yes/no): ").strip().lower() == "yes"\nif size > 8:\n    print("Please call us")\nelif booked:\n    print("Your table is ready")\nelse:\n    if size <= 4:\n        print("Table in 10 minutes")\n    else:\n        print("Table in 30 minutes")',
        out="Party size: 6\nBooked (yes/no): no\nTable in 30 minutes", sample_lines=2,
        tests=[T("big", "run_program('10\\nyes\\n')", "Party size: 10\nBooked (yes/no): yes\nPlease call us", hidden=True), T("booked", "run_program('8\\nYes\\n')", "Party size: 8\nBooked (yes/no): Yes\nYour table is ready", hidden=True), T("small", "run_program('2\\nno\\n')", "Party size: 2\nBooked (yes/no): no\nTable in 10 minutes", hidden=True)],
        hints=["Too big first.", "else: if size <= 4"]),
)

L6 = lesson(
    title="Ternary operators",
    minutes=35,
    objectives=[
        "Write a conditional expression `a if condition else b`.",
        "Use it to choose a value inside an assignment, `print()` or f-string.",
        "Explain the difference between a conditional expression and an if-else statement.",
        "Know when a ternary makes code clearer and when it doesn't.",
        "Avoid hard-to-read nested ternaries.",
    ],
    intro=P("""
        Sometimes an if-else exists only to choose between two **values**:

        ```
        if age >= 18:
            ticket = "Adult"
        else:
            ticket = "Child"
        ```

        Four lines for one choice. Python's **conditional expression**, often called the **ternary operator**, says it in one: `ticket = "Adult" if age >= 18 else "Child"`.
    """),
    definition=P("""
        A **conditional expression** (ternary) has three parts:

        ```
        value_if_true if condition else value_if_false
        ```

        It is an **expression**: it produces a value, so it can go anywhere a value can, such as the right side of `=`, inside `print()` or inside an f-string. Both `if` and `else` are required.
    """),
    why=P("""
        - **Short choices**: plural endings, labels, signs, defaults.
        - **Inside other expressions**: f-strings and function calls, where a statement can't go.
        - **One assignment**: the variable is set in one place.
    """),
    how=P("""
        Python evaluates the **condition first**. If it's truthy, it evaluates and returns the left value; otherwise the right value. The other side is never evaluated, so `x / y if y != 0 else 0` can't divide by zero.

        A ternary has very low precedence, so it takes everything around it: `"Hi " + name if name else "Hi"` means `("Hi " + name) if name else "Hi"`. Add brackets when unsure.

        Ternaries can be chained (`"A" if s >= 70 else "B" if s >= 60 else "C"`), but that's harder to read than an elif chain. Use a ternary for **two** outcomes.
    """),
    syntax=dict(
        code=D('''
            age = 15
            ticket = "Adult" if age >= 18 else "Child"       # "Child"

            n = 1
            print(f"{n} item{'s' if n != 1 else ''}")        # 1 item

            score = 72
            print("Pass" if score >= 50 else "Fail")         # Pass

            name = ""
            shown = name if name else "Guest"                # "Guest"
        '''),
        notes=[
            "True value first, then the condition, then the false value.",
            "`else` is required.",
            "It's an expression: use it where a value goes.",
            "Keep it to one simple choice.",
        ],
    ),
    explanation=[
        dict(heading="Reading a ternary", body=P("""
            Read `"Adult" if age >= 18 else "Child"` as English: "Adult, if the age is at least 18, otherwise Child". The condition sits in the **middle**, unlike most other languages' `cond ? a : b`.
        """)),
        dict(heading="Statement versus expression", body=P("""
            | | if-else statement | Ternary expression |
            |---|---|---|
            | Produces a value | no | yes |
            | Runs several lines | yes | no, one value each side |
            | Fits inside print / f-string | no | yes |
            | Best for | actions, many lines | choosing a value |
        """)),
        dict(heading="In f-strings and prints", body=P("""
            ```
            count = 3
            print(f"You have {count} message{'s' if count != 1 else ''}")
            print("Status:", "online" if active else "offline")
            ```

            Inside an f-string, use the other kind of quotes for the strings in the ternary.
        """)),
        dict(heading="Only one side runs", body=P("""
            ```
            average = total / count if count > 0 else 0
            ```

            When `count` is 0, the division is never evaluated, so there's no `ZeroDivisionError`.
        """)),
        dict(heading="When not to use it", body=P("""
            - When each branch must **do** something (print several lines, update several variables): use if-else.
            - For three or more outcomes: use `elif`.
            - When the line gets long: split it into an if-else.

            Clever one-liners are not the goal; clear code is.
        """)),
    ],
    examples=[
        example("Choosing a value", '''
            age = 15
            ticket = "Adult" if age >= 18 else "Child"
            print(ticket)
        ''', "Child", [
            "An age.",
            "One line instead of a four-line if-else.",
            "Child, because 15 < 18.",
        ]),
        example("Plurals", '''
            for_one = 1
            for_many = 4
            print(f"{for_one} item{'s' if for_one != 1 else ''}")
            print(f"{for_many} item{'s' if for_many != 1 else ''}")
        ''', "1 item\n4 items", [
            "One thing...",
            "...and several.",
            "No s for exactly one.",
            "An s otherwise.",
        ]),
        example("Default when empty", '''
            name = input("Name (optional): ")
            print("Hello,", name if name else "Guest")
        ''', "Name (optional): \nHello, Guest", [
            "Might be left empty.",
            "Empty text is falsy, so Guest is used.",
        ], stdin="\n"),
        example("Safe division", '''
            total, count = 0, 0
            average = total / count if count > 0 else 0
            print("Average:", average)
        ''', "Average: 0", [
            "Nothing counted yet.",
            "The division is never evaluated when count is 0.",
            "No crash.",
        ]),
        example("Sign and absolute value", '''
            n = -7
            sign = "negative" if n < 0 else "non-negative"
            size = -n if n < 0 else n
            print(sign, size)
        ''', "negative 7", [
            "A negative number.",
            "A label.",
            "A number: flip it when it's negative.",
            "Both chosen in one line each.",
        ]),
    ],
    applications=[
        dict(title="User interfaces", body="`\"Log out\" if logged_in else \"Log in\"` on a button."),
        dict(title="Messages", body="Correct plurals and \"Guest\" defaults."),
        dict(title="Calculations", body="Safe averages and minimum charges."),
        dict(title="Data cleaning", body="Replacing missing values with a default."),
    ],
    comparison=dict(
        title="if-else or ternary?",
        intro="The same choice, two ways.",
        columns=["", "if-else", "Ternary"],
        rows=[
            ["Code", "4 lines", "1 line"],
            ["Readable when", "branches do several things", "choosing between two values"],
            ["Works inside expressions", "No", "Yes"],
            ["Outcomes", "two (or more with elif)", "two"],
        ],
    ),
    mistakes=[
        mistake("Missing else", '''
            label = "big" if n > 10
        ''', '''
            label = "big" if n > 10 else "small"
        ''', "A ternary must have both parts: SyntaxError."),
        mistake("Using it for actions", '''
            print("Win") if score > 10 else print("Lose")
        ''', '''
            print("Win" if score > 10 else "Lose")
        ''', "Choose the value, then do the action once."),
        mistake("Precedence surprise", '''
            msg = "Total: " + total if total else "none"
            # either "Total: ..." or just "none"
        ''', '''
            msg = "Total: " + (total if total else "none")
        ''', "The ternary takes everything around it; use brackets."),
        mistake("Nesting ternaries", '''
            g = "A" if s >= 70 else "B" if s >= 60 else "C" if s >= 50 else "F"
        ''', '''
            if s >= 70:
                g = "A"
            elif s >= 60:
                g = "B"
            ...
        ''', "Chains of ternaries are hard to read; use elif."),
    ],
    best=[
        "Use a ternary to choose between two values.",
        "Keep both values short.",
        "Use brackets when combining with other operators.",
        "Use if-else when branches perform actions.",
        "Use elif for three or more outcomes.",
    ],
    summary=[
        "`a if condition else b` gives a when the condition is truthy, otherwise b.",
        "It's an expression, so it works in assignments, prints and f-strings.",
        "Only the chosen side is evaluated.",
        "`else` is required.",
        "Use it for simple two-way choices only.",
    ],
    quiz=[
        output('''
            x = 3
            print("even" if x % 2 == 0 else "odd")
        ''', ["odd", "even", "An error"], 0, "3 % 2 is 1, so the condition is False.",
            whys={1: "3 is odd.", 2: "This is a valid ternary."}, topic="Reading a ternary"),
        output('''
            n = 0
            print(10 / n if n else "none")
        ''', ["none", "An error", "0"], 0, "n is falsy, so the division is skipped.",
            whys={1: "The division never runs.", 2: "The else value is \"none\"."}, topic="Only one side runs"),
        output('''
            k = 2
            print(f"{k} cat{'s' if k != 1 else ''}")
        ''', ["2 cats", "2 cat", "2 cat's"], 0, "k isn't 1, so the s is added.",
            whys={1: "The plural is chosen.", 2: "Only the letter s is added."}, topic="In f-strings and prints"),
        output('''
            name = ""
            print(name or "Guest", name if name else "Guest")
        ''', ["Guest Guest", " Guest", "Guest "], 0, "Both choose Guest for empty text.",
            whys={1: "or also falls back to Guest.", 2: "The ternary also chooses Guest."}, topic="Reading a ternary"),
        choice("Which is a valid ternary?", ['x = "y" if a else "n"', 'x = if a "y" else "n"', 'x = a ? "y" : "n"', 'x = "y" if a'], 0,
               "Value, if, condition, else, value.",
               whys={1: "The true value comes first.", 2: "Python doesn't use ? and :.", 3: "else is required."}, topic="Reading a ternary"),
        error('''
            n = 5
            size = "big" if n > 3
            print(size)
        ''', 1, "A ternary needs an else.", raises="SyntaxError", topic="Reading a ternary"),
        blanks("Complete the code so it prints `Adult`.", '''
            age = 30
            print("Adult" ___ age >= 18 ___ "Child")
        ''', ["if", "else", "then", "or"], ["if", "else"], "Value if condition else value.", expect="Adult", topic="Reading a ternary"),
        match([['"a" if True else "b"', "a"], ['"a" if False else "b"', "b"], ['"a" if 0 else "b"', "b (0 is falsy)"], ['"a" if "x" else "b"', "a (\"x\" is truthy)"]],
              prompt="Match each expression to its value.", topic="Reading a ternary"),
        arrange("Arrange the lines so the program prints `3 items`.", ["n = 3", "word = \"item\" if n == 1 else \"items\"", "print(n, word)"],
                "Set n, choose the word, print.", expect="3 items", topic="In f-strings and prints"),
        write("With `temp = 25`, print `warm` if it's above 20 else `cool`, using a ternary inside print.", "warm", '''
            temp = 25
            print("warm" if temp > 20 else "cool")
        ''', 'temp = 25\nprint("warm" if temp > 20 else "cool")', topic="Reading a ternary"),
    ],
    tasks=[
        task("easy", "Ticket label", "With `age = 12`, set `ticket` to `Adult` or `Child` (under 18) with a ternary and print it:\n\n```\nChild\n```",
             requirements=["One ternary, no if statement."], constraints=TER, starter="age = 12\n",
             solution='age = 12\nticket = "Adult" if age >= 18 else "Child"\nprint(ticket)', out="Child", tests=[T("ternary", IFEXP + " >= 1", True, hidden=True), T("no if", NO_IF_STMT, True, hidden=True)], hints=["\"Adult\" if age >= 18 else \"Child\"", "Assign it to ticket."]),
        task("easy", "Even or odd", "With `n = 9`, print `9 is odd` using a ternary inside the print:\n\n```\n9 is odd\n```",
             requirements=["No if statement."], constraints=TER, starter="n = 9\n",
             solution='n = 9\nprint(n, "is", "even" if n % 2 == 0 else "odd")', out="9 is odd", tests=[T("no if", NO_IF_STMT, True, hidden=True)], hints=["\"even\" if n % 2 == 0 else \"odd\"", "Put it in print()."]),
        task("easy", "Plural", "With `apples = 1` and `pears = 5`, print the counts with correct plurals using ternaries in f-strings:\n\n```\n1 apple\n5 pears\n```",
             requirements=["Two f-strings with ternaries."], constraints=TER, starter="apples = 1\npears = 5\n",
             solution='apples = 1\npears = 5\nprint(f"{apples} apple{\'s\' if apples != 1 else \'\'}")\nprint(f"{pears} pear{\'s\' if pears != 1 else \'\'}")', out="1 apple\n5 pears", tests=[T("two ternaries", IFEXP + " >= 2", True, hidden=True)], hints=["'s' if n != 1 else ''", "Use single quotes inside."]),
        task("easy", "Guest name", "With `name = \"\"`, print a greeting that uses `Guest` when the name is empty:\n\n```\nHello, Guest!\n```",
             requirements=["Use a ternary."], constraints=TER, starter='name = ""\n',
             solution='name = ""\nprint(f"Hello, {name if name else \'Guest\'}!")', out="Hello, Guest!", tests=[T("ternary", IFEXP + " >= 1", True, hidden=True)], hints=["name if name else 'Guest'", "Empty text is falsy."]),
        task("easy", "Rewrite it", "Replace this if-else with a one-line ternary:\n\n```\nStatus: closed\n```",
             requirements=["No if statement."], constraints=TER, starter='hour = 21\nif 9 <= hour < 17:\n    status = "open"\nelse:\n    status = "closed"\nprint("Status:", status)\n',
             solution='hour = 21\nstatus = "open" if 9 <= hour < 17 else "closed"\nprint("Status:", status)', out="Status: closed", tests=[T("no if", NO_IF_STMT, True, hidden=True)], hints=["status = \"open\" if ... else \"closed\"", "Delete the if-else."]),
        task("intermediate", "Pass or fail", "Ask for a score and print `Pass` or `Fail` (50+) with the score, using a ternary:\n\n```\nScore: 63\n63: Pass\n```",
             requirements=["No if statement."], constraints=TER + INP, starter="", stdin="63\n",
             solution='score = int(input("Score: "))\nprint(f"{score}: {\'Pass\' if score >= 50 else \'Fail\'}")', out="Score: 63\n63: Pass",
             tests=[T("fail", "run_program('49\\n')", "Score: 49\n49: Fail", hidden=True), T("no if", NO_IF_STMT, True, hidden=True)], hints=["'Pass' if score >= 50 else 'Fail'", "Inside an f-string."]),
        task("intermediate", "Messages", "Ask how many new messages there are and print `You have N new message(s)` with the right plural, or `No new messages` for 0. Use two ternaries:\n\n```\nNew messages: 1\nYou have 1 new message\n```",
             requirements=["No if statement."], constraints=TER + INP, starter="", stdin="1\n",
             solution='n = int(input("New messages: "))\nword = "message" if n == 1 else "messages"\nprint(f"You have {n} new {word}" if n > 0 else "No new messages")', out="New messages: 1\nYou have 1 new message",
             tests=[T("many", "run_program('4\\n')", "New messages: 4\nYou have 4 new messages", hidden=True), T("none", "run_program('0\\n')", "New messages: 0\nNo new messages", hidden=True), T("no if", NO_IF_STMT, True, hidden=True)],
             hints=["Choose the word first.", "Then choose the whole sentence."]),
        task("intermediate", "Average", "Ask for a total and a count, and print the average with 1 decimal, or 0.0 if the count is 0 (no crash):\n\n```\nTotal: 17\nCount: 4\nAverage: 4.2\n```",
             requirements=["Use a ternary so the division is skipped for 0."], constraints=TER + INP, starter="", stdin="17\n4\n",
             solution='total = float(input("Total: "))\ncount = int(input("Count: "))\naverage = total / count if count > 0 else 0\nprint(f"Average: {average:.1f}")', out="Total: 17\nCount: 4\nAverage: 4.2", sample_lines=2,
             tests=[T("zero", "run_program('10\\n0\\n')", "Total: 10\nCount: 0\nAverage: 0.0", hidden=True), T("no if", NO_IF_STMT, True, hidden=True)], hints=["total / count if count > 0 else 0", ":.1f"]),
        task("intermediate", "Minimum charge", "A taxi costs £2 per km with a minimum fare of £6. Ask for the distance and print the fare using a ternary (no `max`):\n\n```\nDistance (km): 2\nFare: £6.00\n```",
             requirements=["No `max()` and no if statement."], constraints=TER + INP, starter="RATE = 2\nMINIMUM = 6\n", stdin="2\n",
             solution='RATE = 2\nMINIMUM = 6\nkm = float(input("Distance (km): "))\ncost = km * RATE\nfare = cost if cost > MINIMUM else MINIMUM\nprint(f"Fare: £{fare:.2f}")', out="Distance (km): 2\nFare: £6.00",
             tests=[T("long", "run_program('7.5\\n')", "Distance (km): 7.5\nFare: £15.00", hidden=True), T("no max", "_calls('max')", 0, hidden=True), T("no if", NO_IF_STMT, True, hidden=True)], hints=["cost = km * RATE", "cost if cost > MINIMUM else MINIMUM"]),
        task("intermediate", "Online status", "Ask whether the user is online and how many minutes since they were last seen. Print `Online` or `Last seen N min ago`:\n\n```\nOnline (yes/no): no\nMinutes since seen: 12\nLast seen 12 min ago\n```",
             requirements=["One ternary in the print."], constraints=TER + INP, starter="", stdin="no\n12\n",
             solution='online = input("Online (yes/no): ").strip().lower() == "yes"\nminutes = int(input("Minutes since seen: "))\nprint("Online" if online else f"Last seen {minutes} min ago")', out="Online (yes/no): no\nMinutes since seen: 12\nLast seen 12 min ago", sample_lines=2,
             tests=[T("online", "run_program('yes\\n0\\n')", "Online (yes/no): yes\nMinutes since seen: 0\nOnline", hidden=True), T("no if", NO_IF_STMT, True, hidden=True)], hints=["\"Online\" if online else f\"...\"", "Read both answers first."]),
        task("advanced", "Absolute and sign", "Ask for a number and print its size and sign without `abs()` or if statements:\n\n```\nNumber: -4.5\nSize: 4.5\nSign: negative\n```\n\nZero's sign is `zero`.",
             requirements=["Two ternaries; the sign one may be chained once."], constraints=TER + INP, starter="", stdin="-4.5\n",
             solution='n = float(input("Number: "))\nsize = -n if n < 0 else n\nsign = "negative" if n < 0 else "zero" if n == 0 else "positive"\nprint("Size:", size)\nprint("Sign:", sign)', out="Number: -4.5\nSize: 4.5\nSign: negative",
             tests=[T("zero", "run_program('0\\n')", "Number: 0\nSize: 0.0\nSign: zero", hidden=True), T("positive", "run_program('3\\n')", "Number: 3\nSize: 3.0\nSign: positive", hidden=True), T("no abs", "_calls('abs')", 0, hidden=True), T("no if", NO_IF_STMT, True, hidden=True)],
             hints=["-n if n < 0 else n", "\"zero\" if n == 0 else \"positive\" as the else part."]),
        task("advanced", "Bigger of two", "Ask for two numbers and print the bigger and the smaller using ternaries (no `max`/`min`):\n\n```\nA: 3\nB: 8\nBigger: 8\nSmaller: 3\n```",
             requirements=["No `max()`/`min()` and no if statement."], constraints=TER + INP, starter="", stdin="3\n8\n",
             solution='a = int(input("A: "))\nb = int(input("B: "))\nprint("Bigger:", a if a > b else b)\nprint("Smaller:", b if a > b else a)', out="A: 3\nB: 8\nBigger: 8\nSmaller: 3", sample_lines=2,
             tests=[T("first bigger", "run_program('9\\n2\\n')", "A: 9\nB: 2\nBigger: 9\nSmaller: 2", hidden=True), T("no helpers", "_calls('max') + _calls('min')", 0, hidden=True), T("no if", NO_IF_STMT, True, hidden=True)],
             hints=["a if a > b else b", "Swap for the smaller."]),
        task("advanced", "Clock format", "Ask for an hour (0-23) and print it in 12-hour format with am/pm: 0 is 12am, 12 is 12pm:\n\n```\nHour: 15\n3pm\n```",
             requirements=["Use ternaries; no if statements."], constraints=TER + INP, starter="", stdin="15\n",
             solution='hour = int(input("Hour: "))\nsuffix = "am" if hour < 12 else "pm"\nh = hour % 12\nshown = 12 if h == 0 else h\nprint(f"{shown}{suffix}")', out="Hour: 15\n3pm",
             tests=[T("midnight", "run_program('0\\n')", "Hour: 0\n12am", hidden=True), T("noon", "run_program('12\\n')", "Hour: 12\n12pm", hidden=True), T("morning", "run_program('9\\n')", "Hour: 9\n9am", hidden=True), T("no if", NO_IF_STMT, True, hidden=True)],
             hints=["hour % 12 gives 0-11.", "12 if h == 0 else h"]),
        task("debugging", "Fix: missing else", "This doesn't run. Fix it so it prints `Free entry` for children under 5 and `£4` otherwise:\n\n```\n£4\n```",
             requirements=["Keep the ternary."], constraints=TER, starter='age = 9\nprice = "Free entry" if age < 5\nprint(price)\n',
             solution='age = 9\nprice = "Free entry" if age < 5 else "£4"\nprint(price)', out="£4", hints=["A ternary needs else.", "else \"£4\""]),
        task("debugging", "Fix: actions in a ternary", "This works but calls print in both halves. Rewrite it to choose the text with a ternary and call print once:\n\n```\nAccess denied\n```",
             requirements=["Exactly one print call."], constraints=TER, starter='allowed = False\nprint("Welcome") if allowed else print("Access denied")\n',
             solution='allowed = False\nprint("Welcome" if allowed else "Access denied")', out="Access denied", tests=[T("one print", "_calls('print')", 1, hidden=True)], hints=["Choose the value.", "print(... if ... else ...)"]),
        task("real-world", "Shop receipt line", "Ask for an item, quantity and unit price. Orders of 10 or more get 10% off. Print the line with `x` before the quantity, the right plural of `unit`, and either `(bulk discount)` or nothing:\n\n```\nItem: Pen\nQuantity: 12\nUnit price: 0.5\nPen x 12 units = £5.40 (bulk discount)\n```",
             requirements=["Use ternaries; no if statements."], constraints=TER + INP, starter="", stdin="Pen\n12\n0.5\n",
             solution='item = input("Item: ")\nqty = int(input("Quantity: "))\nprice = float(input("Unit price: "))\nbulk = qty >= 10\ntotal = qty * price * (0.9 if bulk else 1)\nunits = "unit" if qty == 1 else "units"\nnote = " (bulk discount)" if bulk else ""\nprint(f"{item} x {qty} {units} = £{total:.2f}{note}")',
             out="Item: Pen\nQuantity: 12\nUnit price: 0.5\nPen x 12 units = £5.40 (bulk discount)", sample_lines=2,
             tests=[T("one", "run_program('Mug\\n1\\n4\\n')", "Item: Mug\nQuantity: 1\nUnit price: 4\nMug x 1 unit = £4.00", hidden=True), T("no if", NO_IF_STMT, True, hidden=True)],
             hints=["0.9 if bulk else 1", "\" (bulk discount)\" if bulk else \"\""]),
    ],
    challenge=challenge("Intermediate", "Battery indicator",
        "Ask for a battery percentage and whether it's charging. Print the level, a 10-block bar (`#` per 10%, `-` for the rest), and a status: `Charging` when charging, else `Low` under 20 or `OK`. Use ternaries, no if statements:\n\n```\nBattery (%): 15\nCharging (yes/no): no\n15% [#---------] Low\n```",
        requirements=["No if statements."], constraints=TER + INP, starter="", stdin="15\nno\n",
        solution='level = int(input("Battery (%): "))\ncharging = input("Charging (yes/no): ").strip().lower() == "yes"\nblocks = level // 10\nbar = "#" * blocks + "-" * (10 - blocks)\nstatus = "Charging" if charging else "Low" if level < 20 else "OK"\nprint(f"{level}% [{bar}] {status}")',
        out="Battery (%): 15\nCharging (yes/no): no\n15% [#---------] Low", sample_lines=2,
        tests=[T("charging", "run_program('15\\nyes\\n')", "Battery (%): 15\nCharging (yes/no): yes\n15% [#---------] Charging", hidden=True), T("ok", "run_program('80\\nno\\n')", "Battery (%): 80\nCharging (yes/no): no\n80% [########--] OK", hidden=True), T("no if", NO_IF_STMT, True, hidden=True)],
        hints=["level // 10 blocks.", "\"Charging\" if charging else (\"Low\" if ... else \"OK\")"]),
)

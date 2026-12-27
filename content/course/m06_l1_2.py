"""Module 06, lessons 1-2: Boolean expressions and if."""
from lib import *

BOO = ["Use what you know so far: comparisons, `and`, `or`, `not`, `in`, `bool()` and string methods. No `if` yet (next lesson).",
       "Spelling, spaces and capital letters in the output must match exactly."]
IFS = ["Use what you know so far plus `if` statements. No `else` or `elif` yet (next lessons).",
       "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]
NO_ELSE = "not any(n.orelse for n in __import__('ast').walk(_tree()) if type(n).__name__ == 'If')"

L1 = lesson(
    title="Boolean expressions",
    minutes=40,
    objectives=[
        "Write expressions that evaluate to `True` or `False`.",
        "Combine conditions with `and`, `or` and `not`.",
        "Predict which values are truthy and which are falsy.",
        "Rewrite conditions with De Morgan's laws.",
        "Store conditions in well-named boolean variables.",
    ],
    intro=P("""
        Every decision a program makes starts with a question that has a yes-or-no answer. Is the password long enough? Is the player out of lives? Is the basket over £50?

        In Python those questions are **boolean expressions**. You met the pieces in Modules 3 and 4: `True` and `False`, comparisons and logical operators. This module puts them to work, so this first lesson sharpens them into reliable conditions.
    """),
    definition=P("""
        A **boolean expression** is any expression whose value is used as `True` or `False`. It's built from:

        - **comparisons**: `==`, `!=`, `<`, `<=`, `>`, `>=`
        - **membership and identity**: `in`, `not in`, `is`, `is not`
        - **logical operators**: `and`, `or`, `not`
        - **boolean methods**: `.isdigit()`, `.startswith()` and friends

        Any value can also be used as a condition: it counts as **truthy** or **falsy**.
    """),
    why=P("""
        - **Every `if`, `while` and filter** in the rest of the course uses one.
        - **Readable rules.** `can_vote = age >= 18 and is_citizen` reads like the rule it describes.
        - **Fewer bugs.** Most logic bugs are conditions that are subtly wrong: `or` instead of `and`, `>` instead of `>=`.
        - **Testing.** You can print a condition to check it before using it to make a decision.
    """),
    how=P("""
        Python evaluates the comparisons first, then `not`, then `and`, then `or` (Module 4's precedence table). Brackets make the grouping explicit.

        `and` and `or` **short-circuit**: in `a and b`, if `a` is falsy, `b` is never evaluated. This lets you guard a risky check: `len(s) > 0 and s[0] == "A"` never indexes an empty string.

        When a non-boolean value is used as a condition, Python calls `bool()` on it. Falsy values are: `False`, `None`, `0`, `0.0`, `""` and empty collections like `[]`. Everything else is truthy.

        **De Morgan's laws** rewrite a negated condition:

        - `not (a and b)` is `not a or not b`
        - `not (a or b)` is `not a and not b`
    """),
    syntax=dict(
        code=D('''
            age = 15
            has_ticket = True
            age >= 12                       # True
            age >= 12 and has_ticket        # True
            not has_ticket                  # False
            13 <= age <= 19                 # True   a teenager
            "a" in "cat"                    # True
            bool("")                        # False  empty text is falsy
            can_enter = age >= 12 and has_ticket
        '''),
        notes=[
            "Comparisons give `True` or `False`.",
            "`and` needs both; `or` needs at least one.",
            "Chained comparisons read like maths.",
            "Store complex conditions in named variables.",
        ],
    ),
    explanation=[
        dict(heading="Comparisons", body=P("""
            Six comparison operators each give a boolean. Watch the boundaries: "at least 18" is `>= 18`, "over 18" is `> 18`. Chained comparisons like `0 <= score <= 100` test a range in one go.

            Text compares letter by letter and is case-sensitive, so normalise it first: `answer.lower() == "yes"`.
        """)),
        dict(heading="and, or, not", body=P("""
            | a | b | `a and b` | `a or b` | `not a` |
            |---|---|---|---|---|
            | True | True | True | True | False |
            | True | False | False | True | False |
            | False | True | False | True | True |
            | False | False | False | False | True |

            Every part of an `or` must be a complete comparison: `x == 1 or x == 2`, never `x == 1 or 2`.
        """)),
        dict(heading="Truthy and falsy", body=P("""
            | Falsy | Truthy |
            |---|---|
            | `False`, `None` | `True` |
            | `0`, `0.0` | any other number, even `-1` |
            | `""` | any non-empty text, even `" "` or `"0"` |
            | `[]` | a list with items |

            `bool(value)` shows how a value will be treated.
        """)),
        dict(heading="De Morgan's laws", body=P("""
            "Not (sunny and warm)" means "not sunny **or** not warm". Moving `not` inside the brackets swaps `and` and `or`:

            ```
            not (a and b)  ==  (not a) or (not b)
            not (a or b)   ==  (not a) and (not b)
            ```

            Use them to turn a confusing `not (...)` into a clearer positive condition.
        """)),
        dict(heading="Naming conditions", body=P("""
            A long condition is easier to read and test in parts:

            ```
            is_adult = age >= 18
            has_id = id_number != ""
            can_buy = is_adult and has_id
            ```

            Name booleans as questions: `is_`, `has_`, `can_`.
        """)),
    ],
    examples=[
        example("Comparisons and ranges", '''
            score = 72
            print(score >= 50, score == 100)
            print(0 <= score <= 100)
        ''', "True False\nTrue", [
            "A test score.",
            "Pass mark reached? Full marks?",
            "A chained range check.",
        ]),
        example("Combining conditions", '''
            age = 15
            with_adult = False
            print(age >= 12 and with_adult)
            print(age >= 18 or with_adult)
            print(not with_adult)
        ''', "False\nFalse\nTrue", [
            "A 15-year-old...",
            "...alone.",
            "Both needed: False.",
            "Either would do, but neither is true.",
            "not flips the value.",
        ]),
        example("Truthy and falsy", '''
            print(bool(0), bool(-3), bool(""), bool(" "))
            print(bool(None), bool([]), bool("0"))
        ''', "False True False True\nFalse False True", [
            "Zero and empty text are falsy; -3 and a space are truthy.",
            "None and an empty list are falsy; the text \"0\" is truthy.",
        ]),
        example("Short-circuit guard", '''
            name = input("Name: ")
            print(len(name) > 0 and name[0].isupper())
        ''', "Name: Ana\nTrue", [
            "Read a name (it might be empty).",
            "name[0] is only checked when the name isn't empty.",
        ], stdin="Ana\n"),
        example("De Morgan", '''
            sunny, warm = True, False
            print(not (sunny and warm))
            print(not sunny or not warm)
        ''', "True\nTrue", [
            "Sunny but not warm.",
            "Not (both).",
            "The same thing, rewritten.",
        ]),
    ],
    applications=[
        dict(title="Access rules", body="`is_member or has_guest_pass`."),
        dict(title="Form validation", body="`email != \"\" and \"@\" in email`."),
        dict(title="Games", body="`lives > 0 and not paused`."),
        dict(title="Shops", body="`total >= 50 or is_prime_member` for free delivery."),
    ],
    comparison=dict(
        title="and versus or",
        intro="Two ways to combine the same two checks.",
        columns=["", "`and`", "`or`"],
        rows=[
            ["True when", "both are true", "at least one is true"],
            ["Short-circuits when", "the left is falsy", "the left is truthy"],
            ["Everyday word", "\"and also\"", "\"or else\" / \"either\""],
            ["Typical use", "all requirements met", "any reason is enough"],
        ],
    ),
    mistakes=[
        mistake("A half condition after or", '''
            print(colour == "red" or "blue")   # always truthy
        ''', '''
            print(colour == "red" or colour == "blue")
        ''', "`\"blue\"` on its own is a truthy string, so the whole condition is always true."),
        mistake("= instead of ==", '''
            print(age = 18)
        ''', '''
            print(age == 18)
        ''', "`=` assigns; `==` compares."),
        mistake("The wrong boundary", '''
            adult = age > 18   # 18-year-olds left out
        ''', '''
            adult = age >= 18
        ''', "\"18 or over\" includes 18: `>=`."),
        mistake("Text \"False\" is truthy", '''
            answer = "False"
            print(bool(answer))   # True!
        ''', '''
            answer = "False"
            print(answer == "True")
        ''', "Any non-empty string is truthy. Compare the text instead."),
    ],
    best=[
        "Name complex conditions with `is_`, `has_`, `can_` variables.",
        "Use brackets when mixing `and` and `or`.",
        "Check the boundary values (exactly 18, exactly 0).",
        "Normalise text with `.strip().lower()` before comparing.",
        "Put the cheap or guarding check first in `and`.",
    ],
    summary=[
        "Boolean expressions evaluate to `True` or `False`.",
        "Build them from comparisons, `in`, `is` and boolean methods.",
        "Combine with `and`, `or`, `not`; they short-circuit.",
        "Falsy: `False`, `None`, `0`, `0.0`, `\"\"`, empty collections.",
        "De Morgan: `not (a and b)` is `not a or not b`.",
    ],
    quiz=[
        output('''
            x = 7
            print(x > 5 and x < 10)
        ''', ["True", "False", "7"], 0, "Both comparisons are true.",
            whys={1: "7 is between 5 and 10.", 2: "Comparisons give booleans."}, topic="and, or, not"),
        output('''
            print(bool("0"), bool(0))
        ''', ["True False", "False False", "True True"], 0, "The text \"0\" isn't empty; the number 0 is falsy.",
            whys={1: "\"0\" is a non-empty string.", 2: "The number 0 is falsy."}, topic="Truthy and falsy"),
        output('''
            print(not (3 > 2 or 1 > 2))
        ''', ["False", "True", "An error"], 0, "The bracket is True, so not gives False.",
            whys={1: "3 > 2 makes the or True.", 2: "This is valid."}, topic="De Morgan's laws"),
        output('''
            s = ""
            print(len(s) > 0 and s[0] == "a")
        ''', ["False", "An IndexError", "True"], 0, "and stops at the first False, so s[0] never runs.",
            whys={1: "Short-circuiting skips the risky part.", 2: "The string is empty."}, topic="and, or, not"),
        choice("Which is the same as `not (a or b)`?", ["not a and not b", "not a or not b", "a and b", "not a or b"], 0,
               "De Morgan: not moves inside and or becomes and.",
               whys={1: "That's not (a and b).", 2: "That's the opposite case.", 3: "Only a is negated."}, topic="De Morgan's laws"),
        error('''
            age = 20
            print(age = 18)
        ''', 1, "= inside print is read as a keyword argument; there's no keyword called age.", raises="TypeError", topic="Comparisons"),
        blanks("Complete the code so it prints `True` for scores from 0 to 100.", '''
            score = 85
            print(0 ___ score ___ 100)
        ''', ["<=", "<=", "<", ">="], ["<=", "<="], "A chained comparison with both ends included.", expect="True", topic="Comparisons"),
        match([['bool("")', "False: empty text"], ['bool(" ")', "True: a space is still text"], ["bool(None)", "False: no value"], ["bool(-1)", "True: a non-zero number"]],
              prompt="Match each call to its result.", topic="Truthy and falsy"),
        arrange("Arrange the lines so the program prints `True`.", ["age = 16", "has_ticket = True", "can_enter = age >= 12 and has_ticket", "print(can_enter)"],
                "Set the facts, combine them, print.", expect="True", topic="Naming conditions"),
        write("With `x = 15`, print whether x is between 10 and 20 (inclusive) using a chained comparison.", "True", '''
            x = 15
            print(10 <= x <= 20)
        ''', 'x = 15\nprint(10 <= x <= 20)', topic="Comparisons"),
    ],
    tasks=[
        task("easy", "Pass or not", "With `score = 49` and `PASS = 50`, print whether the score passes and whether it is exactly one short:\n\n```\nPassed: False\nOne short: True\n```",
             requirements=["Use comparisons."], constraints=BOO, starter="PASS = 50\nscore = 49\n",
             solution='PASS = 50\nscore = 49\nprint("Passed:", score >= PASS)\nprint("One short:", score == PASS - 1)', out="Passed: False\nOne short: True", hints=["score >= PASS", "PASS - 1"]),
        task("easy", "Teenager", "With `age = 13`, print whether the age is a teenager (13 to 19) with a chained comparison:\n\n```\nTeenager: True\n```",
             requirements=["One chained comparison."], constraints=BOO, starter="age = 13\n",
             solution='age = 13\nprint("Teenager:", 13 <= age <= 19)', out="Teenager: True", tests=[T("chained", "'<= age <=' in _SOURCE", True, hidden=True)], hints=["13 <= age <= 19", "Both ends included."]),
        task("easy", "Truthy or falsy", "Print `bool()` of `0`, `0.5`, `\"\"`, `\"False\"` and `None` on one line:\n\n```\nFalse True False True False\n```",
             requirements=["Use `bool()` five times."], constraints=BOO, starter="",
             solution='print(bool(0), bool(0.5), bool(""), bool("False"), bool(None))', out="False True False True False", hints=["Non-empty text is truthy.", "None is falsy."]),
        task("easy", "Weekend", "With `day = \"Sat\"`, print whether it's the weekend, using `or`, and again using `in`:\n\n```\nWeekend: True\nWeekend: True\n```",
             requirements=["One line with `or`, one with `in`."], constraints=BOO, starter='day = "Sat"\n',
             solution='day = "Sat"\nprint("Weekend:", day == "Sat" or day == "Sun")\nprint("Weekend:", day in ["Sat", "Sun"])', out="Weekend: True\nWeekend: True", hints=["day == \"Sat\" or day == \"Sun\"", "day in [...]"]),
        task("easy", "De Morgan", "With `raining = False` and `cold = True`, print `not (raining or cold)` and its De Morgan rewrite:\n\n```\nFalse\nFalse\n```",
             requirements=["The second line must not use brackets after `not`."], constraints=BOO, starter="raining = False\ncold = True\n",
             solution='raining = False\ncold = True\nprint(not (raining or cold))\nprint(not raining and not cold)', out="False\nFalse", tests=[T("rewrite", "'not raining and not cold' in _SOURCE", True, hidden=True)], hints=["not moves inside.", "or becomes and."]),
        task("intermediate", "Can ride", "A ride needs height at least 120 cm and age at least 8, or any age with an adult. Ask for height, age and `yes`/`no` for an adult, and print whether they can ride:\n\n```\nHeight (cm): 125\nAge: 7\nWith an adult (yes/no): yes\nCan ride: True\n```",
             requirements=["Height is always required; then age or adult."], constraints=BOO + INP, starter="", stdin="125\n7\nyes\n",
             solution='height = int(input("Height (cm): "))\nage = int(input("Age: "))\nadult = input("With an adult (yes/no): ").strip().lower() == "yes"\nprint("Can ride:", height >= 120 and (age >= 8 or adult))', out="Height (cm): 125\nAge: 7\nWith an adult (yes/no): yes\nCan ride: True", sample_lines=2,
             tests=[T("too short", "run_program('110\\n10\\nyes\\n')", "Height (cm): 110\nAge: 10\nWith an adult (yes/no): yes\nCan ride: False", hidden=True), T("young, alone", "run_program('130\\n7\\nno\\n')", "Height (cm): 130\nAge: 7\nWith an adult (yes/no): no\nCan ride: False", hidden=True),
                    T("exactly 120 and 8", "run_program('120\\n8\\nno\\n')", "Height (cm): 120\nAge: 8\nWith an adult (yes/no): no\nCan ride: True", hidden=True)],
             hints=["Brackets around the or.", "adult = ... == \"yes\""]),
        task("intermediate", "Strong password", "A password is strong when it has at least 8 characters, is not all letters, and is not all digits. Ask for one and print each check and the result:\n\n```\nPassword: sunny2026\nLong enough: True\nNot all letters: True\nNot all digits: True\nStrong: True\n```",
             requirements=["Name each check."], constraints=BOO + INP, starter="", stdin="sunny2026\n",
             solution='pw = input("Password: ")\nlong_enough = len(pw) >= 8\nnot_letters = not pw.isalpha()\nnot_digits = not pw.isdigit()\nprint("Long enough:", long_enough)\nprint("Not all letters:", not_letters)\nprint("Not all digits:", not_digits)\nprint("Strong:", long_enough and not_letters and not_digits)',
             out="Password: sunny2026\nLong enough: True\nNot all letters: True\nNot all digits: True\nStrong: True",
             tests=[T("all letters", "run_program('sunshine\\n')", "Password: sunshine\nLong enough: True\nNot all letters: False\nNot all digits: True\nStrong: False", hidden=True),
                    T("short", "run_program('a1\\n')", "Password: a1\nLong enough: False\nNot all letters: True\nNot all digits: True\nStrong: False", hidden=True)],
             hints=["not pw.isalpha()", "Combine with and."]),
        task("intermediate", "Leap year", "A year is a leap year if it divides by 4 and not by 100, or if it divides by 400. Ask for a year and print the answer:\n\n```\nYear: 2024\nLeap year: True\n```",
             requirements=["One boolean expression."], constraints=BOO + INP, starter="", stdin="2024\n",
             solution='year = int(input("Year: "))\nprint("Leap year:", year % 4 == 0 and year % 100 != 0 or year % 400 == 0)', out="Year: 2024\nLeap year: True",
             tests=[T("1900", "run_program('1900\\n')", "Year: 1900\nLeap year: False", hidden=True), T("2000", "run_program('2000\\n')", "Year: 2000\nLeap year: True", hidden=True), T("2023", "run_program('2023\\n')", "Year: 2023\nLeap year: False", hidden=True)],
             hints=["year % 4 == 0 and year % 100 != 0", "... or year % 400 == 0"]),
        task("intermediate", "Valid score", "Ask for a score as text and print whether it's valid: all digits **and** between 0 and 100. Use short-circuiting so non-numbers never reach `int()`:\n\n```\nScore: 85\nValid: True\n```",
             requirements=["`.isdigit()` first, then `int()`."], constraints=BOO + INP, starter="", stdin="85\n",
             solution='text = input("Score: ")\nprint("Valid:", text.isdigit() and 0 <= int(text) <= 100)', out="Score: 85\nValid: True",
             tests=[T("too big", "run_program('150\\n')", "Score: 150\nValid: False", hidden=True), T("not a number", "run_program('abc\\n')", "Score: abc\nValid: False", hidden=True)],
             hints=["text.isdigit() and ...", "0 <= int(text) <= 100"]),
        task("intermediate", "Same initial", "Ask for two names and print whether both are non-empty and start with the same letter, ignoring case. Guard the indexing:\n\n```\nFirst: Ana\nSecond: alex\nSame initial: True\n```",
             requirements=["Check both are non-empty before indexing."], constraints=BOO + INP, starter="", stdin="Ana\nalex\n",
             solution='a = input("First: ").strip()\nb = input("Second: ").strip()\nprint("Same initial:", a != "" and b != "" and a[0].lower() == b[0].lower())', out="First: Ana\nSecond: alex\nSame initial: True", sample_lines=2,
             tests=[T("different", "run_program('Bo\\nCy\\n')", "First: Bo\nSecond: Cy\nSame initial: False", hidden=True), T("empty second", "run_program('Bo\\n\\n')", "First: Bo\nSecond: \nSame initial: False", hidden=True)],
             hints=["a != \"\" and b != \"\" and ...", "Lower both letters."]),
        task("advanced", "Valid triangle", "Three lengths make a triangle when each is positive and every pair adds up to more than the third. Ask for three lengths and print the answer:\n\n```\nSide a: 3\nSide b: 4\nSide c: 5\nTriangle: True\n```",
             requirements=["Name the two parts of the rule."], constraints=BOO + INP, starter="", stdin="3\n4\n5\n",
             solution='a = float(input("Side a: "))\nb = float(input("Side b: "))\nc = float(input("Side c: "))\npositive = a > 0 and b > 0 and c > 0\nsides_ok = a + b > c and a + c > b and b + c > a\nprint("Triangle:", positive and sides_ok)', out="Side a: 3\nSide b: 4\nSide c: 5\nTriangle: True", sample_lines=2,
             tests=[T("flat", "run_program('1\\n2\\n3\\n')", "Side a: 1\nSide b: 2\nSide c: 3\nTriangle: False", hidden=True), T("negative", "run_program('-3\\n4\\n5\\n')", "Side a: -3\nSide b: 4\nSide c: 5\nTriangle: False", hidden=True)],
             hints=["a + b > c and ...", "Combine with and."]),
        task("advanced", "Ticket rules", "Entry is allowed if the person has a ticket and isn't banned, **unless** they're staff (staff always get in). Write the rule, then print its De Morgan opposite (`refused`) without using `not (` :\n\n```\nTicket (yes/no): no\nBanned (yes/no): no\nStaff (yes/no): yes\nAllowed: True\nRefused: False\n```",
             requirements=["Refused must use `not` on single values only."], constraints=BOO + INP, starter="", stdin="no\nno\nyes\n",
             solution='ticket = input("Ticket (yes/no): ") == "yes"\nbanned = input("Banned (yes/no): ") == "yes"\nstaff = input("Staff (yes/no): ") == "yes"\nprint("Allowed:", ticket and not banned or staff)\nprint("Refused:", (not ticket or banned) and not staff)', out="Ticket (yes/no): no\nBanned (yes/no): no\nStaff (yes/no): yes\nAllowed: True\nRefused: False", sample_lines=2,
             tests=[T("banned", "run_program('yes\\nyes\\nno\\n')", "Ticket (yes/no): yes\nBanned (yes/no): yes\nStaff (yes/no): no\nAllowed: False\nRefused: True", hidden=True), T("ticket", "run_program('yes\\nno\\nno\\n')", "Ticket (yes/no): yes\nBanned (yes/no): no\nStaff (yes/no): no\nAllowed: True\nRefused: False", hidden=True),
                    T("no not (", "'not (' in _SOURCE", False, hidden=True)],
             hints=["Allowed: ticket and not banned or staff", "Negate each part and swap and/or."]),
        task("advanced", "Odd one out", "Ask for three whole numbers and print whether exactly one of them is odd. Booleans count as 1 and 0:\n\n```\nFirst: 2\nSecond: 7\nThird: 4\nExactly one odd: True\n```",
             requirements=["Add the booleans."], constraints=BOO + INP, starter="", stdin="2\n7\n4\n",
             solution='a = int(input("First: "))\nb = int(input("Second: "))\nc = int(input("Third: "))\nprint("Exactly one odd:", (a % 2 == 1) + (b % 2 == 1) + (c % 2 == 1) == 1)', out="First: 2\nSecond: 7\nThird: 4\nExactly one odd: True", sample_lines=2,
             tests=[T("two odd", "run_program('1\\n3\\n4\\n')", "First: 1\nSecond: 3\nThird: 4\nExactly one odd: False", hidden=True), T("none odd", "run_program('2\\n4\\n6\\n')", "First: 2\nSecond: 4\nThird: 6\nExactly one odd: False", hidden=True)],
             hints=["True + False + False is 1.", "Bracket each comparison."]),
        task("debugging", "Fix: always true", "This prints `True` for any colour. Fix it:\n\n```\nColour: green\nPrimary: False\n```",
             requirements=["Keep the prompt."], constraints=BOO + INP, starter='colour = input("Colour: ")\nprint("Primary:", colour == "red" or "blue" or "yellow")\n', stdin="green\n",
             solution='colour = input("Colour: ")\nprint("Primary:", colour == "red" or colour == "blue" or colour == "yellow")', out="Colour: green\nPrimary: False",
             tests=[T("blue", "run_program('blue\\n')", "Colour: blue\nPrimary: True", hidden=True)], hints=["\"blue\" alone is truthy.", "Repeat colour == each time, or use in."]),
        task("debugging", "Fix: the boundary", "Adults are 18 **or over**, but this says 18-year-olds aren't. Fix it:\n\n```\nAge: 18\nAdult: True\n```",
             requirements=["Keep the prompt."], constraints=BOO + INP, starter='age = int(input("Age: "))\nprint("Adult:", age > 18)\n', stdin="18\n",
             solution='age = int(input("Age: "))\nprint("Adult:", age >= 18)', out="Age: 18\nAdult: True",
             tests=[T("17", "run_program('17\\n')", "Age: 17\nAdult: False", hidden=True)], hints=["\"Or over\" includes 18.", ">="]),
        task("real-world", "Free delivery", "Delivery is free if the basket is at least £50, or the customer is a member and the basket is at least £20. Ask for the basket total and membership, and print the checks:\n\n```\nBasket (£): 25\nMember (yes/no): yes\nOver £50: False\nMember deal: True\nFree delivery: True\n```",
             requirements=["Name both checks."], constraints=BOO + INP, starter="", stdin="25\nyes\n",
             solution='basket = float(input("Basket (£): "))\nmember = input("Member (yes/no): ").strip().lower() == "yes"\nover_50 = basket >= 50\nmember_deal = member and basket >= 20\nprint("Over £50:", over_50)\nprint("Member deal:", member_deal)\nprint("Free delivery:", over_50 or member_deal)',
             out="Basket (£): 25\nMember (yes/no): yes\nOver £50: False\nMember deal: True\nFree delivery: True", sample_lines=2,
             tests=[T("non-member", "run_program('25\\nno\\n')", "Basket (£): 25\nMember (yes/no): no\nOver £50: False\nMember deal: False\nFree delivery: False", hidden=True),
                    T("big basket", "run_program('50\\nNO\\n')", "Basket (£): 50\nMember (yes/no): NO\nOver £50: True\nMember deal: False\nFree delivery: True", hidden=True)],
             hints=["member and basket >= 20", "over_50 or member_deal"]),
    ],
    challenge=challenge("Intermediate", "Exam eligibility",
        "A student can sit the exam if attendance is at least 75% and coursework is submitted, or if they have a medical note. Ask for attendance, coursework and medical note, and print the result and, using De Morgan, whether they're blocked:\n\n```\nAttendance (%): 70\nCoursework in (yes/no): yes\nMedical note (yes/no): no\nCan sit: False\nBlocked: True\n```",
        requirements=["Blocked must not use `not (`."], constraints=BOO + INP, starter="", stdin="70\nyes\nno\n",
        solution='attendance = int(input("Attendance (%): "))\ncoursework = input("Coursework in (yes/no): ") == "yes"\nmedical = input("Medical note (yes/no): ") == "yes"\nprint("Can sit:", attendance >= 75 and coursework or medical)\nprint("Blocked:", (attendance < 75 or not coursework) and not medical)',
        out="Attendance (%): 70\nCoursework in (yes/no): yes\nMedical note (yes/no): no\nCan sit: False\nBlocked: True", sample_lines=2,
        tests=[T("medical", "run_program('50\\nno\\nyes\\n')", "Attendance (%): 50\nCoursework in (yes/no): no\nMedical note (yes/no): yes\nCan sit: True\nBlocked: False", hidden=True), T("no not (", "'not (' in _SOURCE", False, hidden=True)],
        hints=["The opposite of >= 75 is < 75.", "Swap and/or as you negate."]),
)

L2 = lesson(
    title="if",
    minutes=40,
    objectives=[
        "Write an `if` statement with a condition, a colon and an indented block.",
        "Run several statements only when a condition is true.",
        "Use several independent `if` statements in a row.",
        "Use truthy values and boolean variables as conditions.",
        "Fix indentation errors.",
    ],
    intro=P("""
        Until now, every program ran every line, top to bottom. Real programs **decide**: show a warning only if the battery is low, give a discount only for members, print "Well done!" only for full marks.

        The `if` statement is how a Python program chooses whether to run some code.
    """),
    definition=P("""
        An **`if` statement** runs a block of code only when its condition is truthy:

        ```
        if condition:
            statement
            statement
        ```

        - The line ends with a **colon**.
        - The **block** is the lines indented underneath (4 spaces by convention).
        - When the condition is falsy, Python skips the whole block and carries on after it.
    """),
    why=P("""
        - **Programs react** to input and data instead of always doing the same thing.
        - **Warnings and extras**: only when needed.
        - **Validation**: reject bad input before it causes a crash.
        - **Every later topic** (loops, functions, classes) uses `if`.
    """),
    how=P("""
        Python evaluates the condition and calls `bool()` on the result. If it's `True`, the indented block runs; then execution continues with the first line after the block. If it's `False`, the block is skipped.

        **Indentation is the syntax.** The block ends at the first line indented less than the block. Mixing indentation levels raises `IndentationError`.

        Several `if` statements in a row are **independent**: each is checked, so several blocks can run.

        A block can't be empty. Use `pass` as a placeholder while you're still writing it.
    """),
    syntax=dict(
        code=D('''
            temperature = 31

            if temperature > 30:
                print("It's hot!")
                print("Drink water.")

            if temperature < 0:
                print("Freezing!")      # skipped

            print("Done")               # always runs
        '''),
        notes=[
            "Colon at the end of the `if` line.",
            "Indent the block by 4 spaces.",
            "Un-indent to end the block.",
            "Each separate `if` is checked on its own.",
        ],
    ),
    explanation=[
        dict(heading="Condition, colon, block", body=P("""
            The three parts of an `if`:

            1. the keyword `if`
            2. a condition, then `:`
            3. an indented block of one or more statements

            Forgetting the colon is a `SyntaxError`; forgetting the indent is an `IndentationError`.
        """)),
        dict(heading="Indentation", body=P("""
            ```
            if score == 100:
                print("Perfect!")      # inside
                bonus = 10             # inside
            print("Score:", score)     # outside: always runs
            ```

            Use 4 spaces for each level (editors insert them when you press Tab). All lines in a block must line up exactly.
        """)),
        dict(heading="Several ifs", body=P("""
            Each `if` is a separate decision:

            ```
            if age >= 13:
                print("Can join the club")
            if age >= 18:
                print("Can vote")
            ```

            For an age of 20, **both** print. When only one of several options should run, you need `elif` (lesson 4).
        """)),
        dict(heading="Truthy conditions", body=P("""
            Any value works as a condition. `if name:` means "if the name isn't empty"; `if items:` means "if the list has items". With a boolean variable write `if is_member:`, not `if is_member == True:`.
        """)),
        dict(heading="Updating values in an if", body=P("""
            A common pattern sets a default, then changes it when a condition holds:

            ```
            price = 10
            if is_student:
                price = price * 0.8
            print(price)
            ```
        """)),
    ],
    examples=[
        example("A simple if", '''
            temperature = 31
            if temperature > 30:
                print("It's hot!")
            print("Done")
        ''', "It's hot!\nDone", [
            "Today's temperature.",
            "31 > 30 is True...",
            "...so the block runs.",
            "Not indented: always runs.",
        ]),
        example("Skipped block", '''
            temperature = 12
            if temperature > 30:
                print("It's hot!")
                print("Drink water.")
            print("Done")
        ''', "Done", [
            "A cool day.",
            "12 > 30 is False...",
            "...so both indented lines...",
            "...are skipped.",
            "Execution continues here.",
        ]),
        example("Independent ifs", '''
            age = int(input("Age: "))
            if age >= 13:
                print("Can join the club")
            if age >= 18:
                print("Can vote")
        ''', "Age: 20\nCan join the club\nCan vote", [
            "Read an age.",
            "First check...",
            "...true for 20.",
            "Second check, separate from the first...",
            "...also true.",
        ], stdin="20\n"),
        example("Default then adjust", '''
            price = 10.0
            member = input("Member (yes/no): ") == "yes"
            if member:
                price = price * 0.9
            print(f"Price: £{price:.2f}")
        ''', "Member (yes/no): yes\nPrice: £9.00", [
            "The normal price.",
            "A boolean from the answer.",
            "Members only...",
            "...get 10% off.",
            "Always print the final price.",
        ], stdin="yes\n"),
        example("Truthy text", '''
            nickname = input("Nickname (optional): ")
            if nickname:
                print("Hi,", nickname)
            print("Welcome!")
        ''', "Nickname (optional): Kai\nHi, Kai\nWelcome!", [
            "The user may leave this empty.",
            "Non-empty text is truthy.",
            "Only greet by nickname if one was typed.",
            "Always runs.",
        ], stdin="Kai\n"),
    ],
    applications=[
        dict(title="Warnings", body="`if battery < 20: print(\"Low battery\")`."),
        dict(title="Discounts", body="Adjust a price only for members or coupons."),
        dict(title="Input checks", body="Report a problem only when input is invalid."),
        dict(title="Achievements", body="Award a badge only when a target is reached."),
    ],
    comparison=dict(
        title="Boolean expression or if statement?",
        intro="Last lesson printed conditions; now they choose what runs.",
        columns=["", "Expression", "`if` statement"],
        rows=[
            ["Example", "`print(score >= 50)`", "`if score >= 50: print(\"Pass\")`"],
            ["Output", "always prints True/False", "prints only when true"],
            ["Can run several lines", "No", "Yes, the whole block"],
            ["Changes flow", "No", "Yes"],
        ],
    ),
    mistakes=[
        mistake("Missing colon", '''
            if score > 50
                print("Pass")
        ''', '''
            if score > 50:
                print("Pass")
        ''', "Every `if` line ends with a colon: SyntaxError."),
        mistake("Missing indent", '''
            if score > 50:
            print("Pass")
        ''', '''
            if score > 50:
                print("Pass")
        ''', "The block must be indented: IndentationError."),
        mistake("A line that should be inside", '''
            if score == 100:
                print("Perfect!")
            bonus = 10     # always runs!
        ''', '''
            if score == 100:
                print("Perfect!")
                bonus = 10
        ''', "Only indented lines belong to the block."),
        mistake("Comparing booleans with == True", '''
            if is_member == True:
                print("Welcome back")
        ''', '''
            if is_member:
                print("Welcome back")
        ''', "The boolean is already the condition."),
    ],
    best=[
        "Use 4 spaces per indent level.",
        "Keep blocks short; move long work into variables first.",
        "Write `if flag:` and `if not flag:` for booleans.",
        "Use `pass` only as a temporary placeholder.",
        "Test both the true and the false case.",
    ],
    summary=[
        "`if condition:` runs the indented block when the condition is truthy.",
        "The block is defined by indentation; it ends when the indent ends.",
        "When false, the block is skipped and the program carries on.",
        "Separate `if` statements are checked independently.",
        "Missing colons and indents are syntax errors.",
    ],
    quiz=[
        output('''
            x = 5
            if x > 3:
                print("big")
            print("end")
        ''', ["big\nend", "end", "big"], 0, "The condition is true, then the last line always runs.",
            whys={1: "5 > 3 is True, so big prints.", 2: "end isn't in the block."}, topic="Condition, colon, block"),
        output('''
            x = 2
            if x > 3:
                print("big")
                print("really")
            print("end")
        ''', ["end", "really\nend", "big\nreally\nend"], 0, "Both indented lines are skipped.",
            whys={1: "really is inside the block too.", 2: "2 > 3 is False."}, topic="Indentation"),
        output('''
            n = 20
            if n > 10:
                print("A")
            if n > 15:
                print("B")
        ''', ["A\nB", "A", "B"], 0, "Two separate ifs: both are true.",
            whys={1: "The second if is checked too.", 2: "The first if is true too."}, topic="Several ifs"),
        output('''
            name = ""
            if name:
                print("Hi")
            print("Bye")
        ''', ["Bye", "Hi\nBye", "Hi"], 0, "An empty string is falsy.",
            whys={1: "\"\" is falsy, so Hi is skipped.", 2: "Bye always prints."}, topic="Truthy conditions"),
        choice("What ends an `if` block?", ["The first line indented less than the block", "A blank line", "A semicolon", "The word end"], 0,
               "Indentation defines the block.",
               whys={1: "Blank lines don't end blocks.", 2: "Python doesn't use semicolons for this.", 3: "Python has no end keyword."}, topic="Indentation"),
        error('''
            score = 80
            if score > 50
                print("Pass")
        ''', 1, "The if line needs a colon.", raises="SyntaxError", topic="Condition, colon, block"),
        blanks("Complete the code so it prints `Hot`.", '''
            temp = 35
            ___ temp > 30___
                print("Hot")
        ''', ["if", ":", "when", ";"], ["if", ":"], "if, the condition, then a colon.", expect="Hot", topic="Condition, colon, block"),
        match([["if x:", "Runs when x is truthy"], ["if not x:", "Runs when x is falsy"], ["The colon", "Ends the if line"], ["Indentation", "Marks the block"]],
              prompt="Match each part to its meaning.", topic="Condition, colon, block"),
        arrange("Arrange the lines so the program prints `Price: 8.0`.", ["price = 10.0", "member = True", "if member:", "    price = price * 0.8", 'print("Price:", price)'],
                "Default, condition, adjust inside the block, then print outside.", expect="Price: 8.0", topic="Updating values in an if"),
        write("With `lives = 0`, print `Game over` only if lives is 0.", "Game over", '''
            lives = 0
            if lives == 0:
                print("Game over")
        ''', 'lives = 0\nif lives == 0:\n    print("Game over")', topic="Condition, colon, block"),
    ],
    tasks=[
        task("easy", "Hot day", "With `temperature = 33`, print `Stay in the shade!` only if it's over 30, then always print `Have a nice day`:\n\n```\nStay in the shade!\nHave a nice day\n```",
             requirements=["One `if`."], constraints=IFS, starter="temperature = 33\n",
             solution='temperature = 33\nif temperature > 30:\n    print("Stay in the shade!")\nprint("Have a nice day")', out="Stay in the shade!\nHave a nice day", tests=[T("uses if", "_has('If')", True, hidden=True)], hints=["if temperature > 30:", "The last print isn't indented."]),
        task("easy", "Perfect score", "With `score = 100`, print `Perfect!` and `+10 bonus` inside one `if`, then the score:\n\n```\nPerfect!\n+10 bonus\nScore: 100\n```",
             requirements=["Two lines in the block."], constraints=IFS, starter="score = 100\n",
             solution='score = 100\nif score == 100:\n    print("Perfect!")\n    print("+10 bonus")\nprint("Score:", score)', out="Perfect!\n+10 bonus\nScore: 100", tests=[T("uses if", "_has('If')", True, hidden=True)], hints=["Indent both prints.", "score == 100"]),
        task("easy", "Skip it", "With `battery = 85`, print `Low battery` only if it's under 20. Then print the level. Nothing else should print:\n\n```\nBattery: 85%\n```",
             requirements=["Use `if`."], constraints=IFS, starter="battery = 85\n",
             solution='battery = 85\nif battery < 20:\n    print("Low battery")\nprint(f"Battery: {battery}%")', out="Battery: 85%", tests=[T("uses if", "_has('If')", True, hidden=True), T("checks Low battery", "_quoted('Low battery')", True, hidden=True)], hints=["The block is skipped.", "if battery < 20:"]),
        task("easy", "Two badges", "With `points = 120`, print `Bronze badge` if points are at least 50 and `Silver badge` if at least 100 (two separate ifs):\n\n```\nBronze badge\nSilver badge\n```",
             requirements=["Two independent `if` statements."], constraints=IFS, starter="points = 120\n",
             solution='points = 120\nif points >= 50:\n    print("Bronze badge")\nif points >= 100:\n    print("Silver badge")', out="Bronze badge\nSilver badge", tests=[T("two ifs", "sum(type(n).__name__ == 'If' for n in __import__('ast').walk(_tree()))", 2, hidden=True)], hints=["Two if lines.", "Both are true for 120."]),
        task("easy", "Member price", "With `price = 20.0` and `member = True`, take 25% off for members, then print the price with 2 decimals:\n\n```\nPrice: £15.00\n```",
             requirements=["Change the price inside an `if`."], constraints=IFS, starter="price = 20.0\nmember = True\n",
             solution='price = 20.0\nmember = True\nif member:\n    price = price * 0.75\nprint(f"Price: £{price:.2f}")', out="Price: £15.00", tests=[T("if member", "'if member:' in _SOURCE", True, hidden=True)], hints=["if member:", "price = price * 0.75"]),
        task("intermediate", "Even number", "Ask for a whole number and print `Even` only if it's even. Always print `Checked`:\n\n```\nNumber: 8\nEven\nChecked\n```",
             requirements=["Use `%`."], constraints=IFS + INP, starter="", stdin="8\n",
             solution='n = int(input("Number: "))\nif n % 2 == 0:\n    print("Even")\nprint("Checked")', out="Number: 8\nEven\nChecked",
             tests=[T("odd", "run_program('7\\n')", "Number: 7\nChecked", hidden=True), T("no else", NO_ELSE, True, hidden=True)], hints=["n % 2 == 0", "Checked is outside the block."]),
        task("intermediate", "Speeding", "Ask for a speed. If it's over the limit of 30, print how far over it is. Always print `Drive safely`:\n\n```\nSpeed: 42\nOver the limit by 12\nDrive safely\n```",
             requirements=["Use a constant `LIMIT = 30`."], constraints=IFS + INP, starter="LIMIT = 30\n", stdin="42\n",
             solution='LIMIT = 30\nspeed = int(input("Speed: "))\nif speed > LIMIT:\n    print("Over the limit by", speed - LIMIT)\nprint("Drive safely")', out="Speed: 42\nOver the limit by 12\nDrive safely",
             tests=[T("exactly 30", "run_program('30\\n')", "Speed: 30\nDrive safely", hidden=True)], hints=["speed > LIMIT", "speed - LIMIT"]),
        task("intermediate", "Optional nickname", "Ask for a name and an optional nickname. If a nickname was typed, use it instead. Print a greeting:\n\n```\nName: Robert\nNickname (optional): Bob\nHello, Bob!\n```",
             requirements=["Use a truthy check `if nickname:`."], constraints=IFS + INP, starter="", stdin="Robert\nBob\n",
             solution='name = input("Name: ")\nnickname = input("Nickname (optional): ")\nif nickname:\n    name = nickname\nprint(f"Hello, {name}!")', out="Name: Robert\nNickname (optional): Bob\nHello, Bob!", sample_lines=2,
             tests=[T("no nickname", "run_program('Robert\\n\\n')", "Name: Robert\nNickname (optional): \nHello, Robert!", hidden=True), T("truthy check", "'if nickname:' in _SOURCE", True, hidden=True)],
             hints=["if nickname:", "name = nickname"]),
        task("intermediate", "Make it positive", "Ask for a number. If it's negative, make it positive by multiplying by -1 (don't use `abs`). Print it:\n\n```\nNumber: -7.5\nSize: 7.5\n```",
             requirements=["No `abs()`."], constraints=IFS + INP, starter="", stdin="-7.5\n",
             solution='n = float(input("Number: "))\nif n < 0:\n    n = n * -1\nprint("Size:", n)', out="Number: -7.5\nSize: 7.5",
             tests=[T("positive", "run_program('3\\n')", "Number: 3\nSize: 3.0", hidden=True), T("no abs", "_calls('abs')", 0, hidden=True)], hints=["if n < 0:", "n = n * -1"]),
        task("intermediate", "Order warnings", "Ask for a quantity. Print `Bulk order` if it's 100 or more, and `Check stock` if it's more than 50 (independent checks). Always print the quantity:\n\n```\nQuantity: 120\nBulk order\nCheck stock\nQuantity: 120\n```",
             requirements=["Two independent ifs."], constraints=IFS + INP, starter="", stdin="120\n",
             solution='qty = int(input("Quantity: "))\nif qty >= 100:\n    print("Bulk order")\nif qty > 50:\n    print("Check stock")\nprint("Quantity:", qty)', out="Quantity: 120\nBulk order\nCheck stock\nQuantity: 120",
             tests=[T("75", "run_program('75\\n')", "Quantity: 75\nCheck stock\nQuantity: 75", hidden=True), T("10", "run_program('10\\n')", "Quantity: 10\nQuantity: 10", hidden=True)],
             hints=["Two separate if statements.", "Order matters for the output."]),
        task("advanced", "Swap into order", "Ask for two numbers. If the first is bigger than the second, swap them, so they print smallest first:\n\n```\nFirst: 9\nSecond: 4\nIn order: 4 9\n```",
             requirements=["Swap with `a, b = b, a` inside an `if`."], constraints=IFS + INP, starter="", stdin="9\n4\n",
             solution='a = int(input("First: "))\nb = int(input("Second: "))\nif a > b:\n    a, b = b, a\nprint("In order:", a, b)', out="First: 9\nSecond: 4\nIn order: 4 9", sample_lines=2,
             tests=[T("already ordered", "run_program('2\\n5\\n')", "First: 2\nSecond: 5\nIn order: 2 5", hidden=True), T("no min/max", "_calls('min') + _calls('max')", 0, hidden=True)],
             hints=["if a > b:", "a, b = b, a"]),
        task("advanced", "Biggest of three", "Ask for three numbers and print the biggest without `max()`: assume the first is biggest, then update it with two `if` statements:\n\n```\nA: 4\nB: 11\nC: 7\nBiggest: 11\n```",
             requirements=["No `max()`."], constraints=IFS + INP, starter="", stdin="4\n11\n7\n",
             solution='a = int(input("A: "))\nb = int(input("B: "))\nc = int(input("C: "))\nbiggest = a\nif b > biggest:\n    biggest = b\nif c > biggest:\n    biggest = c\nprint("Biggest:", biggest)', out="A: 4\nB: 11\nC: 7\nBiggest: 11", sample_lines=2,
             tests=[T("last", "run_program('1\\n2\\n3\\n')", "A: 1\nB: 2\nC: 3\nBiggest: 3", hidden=True), T("first", "run_program('9\\n2\\n3\\n')", "A: 9\nB: 2\nC: 3\nBiggest: 9", hidden=True), T("no max", "_calls('max')", 0, hidden=True)],
             hints=["biggest = a", "if b > biggest: biggest = b"]),
        task("advanced", "Problem report", "Ask for a username and an age. Print a line for each problem found (empty username; username with spaces; age under 13), then the number of problems:\n\n```\nUsername: ana li\nAge: 10\nUsername has spaces\nToo young\nProblems: 2\n```",
             requirements=["Count with `+= 1` inside each if."], constraints=IFS + INP, starter="", stdin="ana li\n10\n",
             solution='user = input("Username: ")\nage = int(input("Age: "))\nproblems = 0\nif user == "":\n    print("Username is empty")\n    problems += 1\nif " " in user:\n    print("Username has spaces")\n    problems += 1\nif age < 13:\n    print("Too young")\n    problems += 1\nprint("Problems:", problems)',
             out="Username: ana li\nAge: 10\nUsername has spaces\nToo young\nProblems: 2", sample_lines=2,
             tests=[T("all fine", "run_program('ana\\n14\\n')", "Username: ana\nAge: 14\nProblems: 0", hidden=True), T("empty", "run_program('\\n20\\n')", "Username: \nAge: 20\nUsername is empty\nProblems: 1", hidden=True)],
             hints=["problems = 0 first.", "problems += 1 in each block."]),
        task("debugging", "Fix: the colon and indent", "This program doesn't run. Fix both errors:\n\n```\nWinner!\n```",
             requirements=["Keep the condition."], constraints=IFS, starter='score = 10\nif score >= 10\nprint("Winner!")\n',
             solution='score = 10\nif score >= 10:\n    print("Winner!")', out="Winner!", hints=["Add a colon.", "Indent the print."]),
        task("debugging", "Fix: the stray line", "The bonus should only be added for a perfect score, but it's always added. Fix it:\n\n```\nScore: 90\nTotal: 90\n```",
             requirements=["Keep both lines."], constraints=IFS + INP, starter='score = int(input("Score: "))\ntotal = score\nif score == 100:\n    print("Perfect!")\ntotal = total + 10\nprint("Total:", total)\n', stdin="90\n",
             solution='score = int(input("Score: "))\ntotal = score\nif score == 100:\n    print("Perfect!")\n    total = total + 10\nprint("Total:", total)', out="Score: 90\nTotal: 90",
             tests=[T("100", "run_program('100\\n')", "Score: 100\nPerfect!\nTotal: 110", hidden=True)], hints=["Only indented lines are in the block.", "Indent the total line."]),
        task("real-world", "Parking charge", "Parking costs £2.50 per hour. Blue badge holders park free. Stays over 4 hours get an extra £5 fee. Ask for the hours and badge, and print the charge:\n\n```\nHours: 5\nBlue badge (yes/no): no\nOverstay fee added\nCharge: £17.50\n```",
             requirements=["Work out the charge, then adjust it with ifs. The badge check comes last."], constraints=IFS + INP, starter="RATE = 2.50\nOVERSTAY = 5\n", stdin="5\nno\n",
             solution='RATE = 2.50\nOVERSTAY = 5\nhours = int(input("Hours: "))\nbadge = input("Blue badge (yes/no): ").strip().lower() == "yes"\ncharge = hours * RATE\nif hours > 4:\n    print("Overstay fee added")\n    charge += OVERSTAY\nif badge:\n    charge = 0\nprint(f"Charge: £{charge:.2f}")',
             out="Hours: 5\nBlue badge (yes/no): no\nOverstay fee added\nCharge: £17.50", sample_lines=2,
             tests=[T("short stay", "run_program('2\\nno\\n')", "Hours: 2\nBlue badge (yes/no): no\nCharge: £5.00", hidden=True), T("badge", "run_program('6\\nYES\\n')", "Hours: 6\nBlue badge (yes/no): YES\nOverstay fee added\nCharge: £0.00", hidden=True)],
             hints=["charge = hours * RATE", "if badge: charge = 0"]),
    ],
    challenge=challenge("Intermediate", "Sort three",
        "Ask for three numbers and print them from smallest to largest, using only `if` statements and swaps (no `sorted`, `min` or `max`). Three compare-and-swap steps are enough: a-b, b-c, then a-b again:\n\n```\nA: 8\nB: 3\nC: 5\nSorted: 3 5 8\n```",
        requirements=["Three ifs with swaps."], constraints=IFS + INP, starter="", stdin="8\n3\n5\n",
        solution='a = int(input("A: "))\nb = int(input("B: "))\nc = int(input("C: "))\nif a > b:\n    a, b = b, a\nif b > c:\n    b, c = c, b\nif a > b:\n    a, b = b, a\nprint("Sorted:", a, b, c)',
        out="A: 8\nB: 3\nC: 5\nSorted: 3 5 8", sample_lines=2,
        tests=[T("reversed", "run_program('9\\n6\\n1\\n')", "A: 9\nB: 6\nC: 1\nSorted: 1 6 9", hidden=True), T("sorted", "run_program('1\\n2\\n3\\n')", "A: 1\nB: 2\nC: 3\nSorted: 1 2 3", hidden=True),
               T("no helpers", "_calls('sorted') + _calls('min') + _calls('max')", 0, hidden=True)],
        hints=["Swap a and b if a > b.", "Then b and c, then a and b again."]),
)

"""Module 04, lessons 3-4: Comparison operators and Logical operators."""
from lib import *

CMP = ["Use what you know so far plus the comparison operators `== != < > <= >=`, chained comparisons and `math.isclose()`.",
       "Spelling, spaces and capital letters in the output must match exactly."]
LOG = ["Use what you know so far plus `and`, `or` and `not`. No `if` statements yet: print the results of expressions.",
       "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]

CHAINED = "any(len(n.ops) >= 2 for n in __import__('ast').walk(_tree()) if type(n).__name__ == 'Compare')"

L3 = lesson(
    title="Comparison operators",
    minutes=40,
    objectives=[
        "Use the six comparison operators `== != < > <= >=`.",
        "Write chained comparisons such as `0 <= x <= 100`.",
        "Predict how strings compare, character by character.",
        "Compare floats safely with `math.isclose()`.",
        "Know which comparisons between different types work and which raise errors.",
    ],
    intro=P("""
        Is the answer right? Is the player old enough? Is the basket over the free-delivery limit? Which name comes first alphabetically?

        Every decision a program makes starts with a **comparison**. In Module 3 you met booleans; this lesson looks closely at the operators that produce them, including some surprises with text and floats.
    """),
    definition=P("""
        A **comparison operator** compares two values and gives `True` or `False`:

        | Operator | Meaning | Example | Result |
        |---|---|---|---|
        | `==` | equal to | `5 == 5` | `True` |
        | `!=` | not equal to | `5 != 3` | `True` |
        | `<` | less than | `3 < 5` | `True` |
        | `>` | greater than | `3 > 5` | `False` |
        | `<=` | less than or equal to | `5 <= 5` | `True` |
        | `>=` | greater than or equal to | `4 >= 5` | `False` |

        Comparisons can be **chained**: `a < b < c` means `a < b and b < c`.
    """),
    why=P("""
        - **Decisions.** `if` statements (Module 6) and loops (Module 7) run on comparisons.
        - **Validation.** Checking that an age, a score or a quantity is in range.
        - **Sorting and searching.** Putting names in order relies on comparing text.
        - **Testing.** Every automatic test, including the ones checking your tasks, compares what your program printed with what was expected.
    """),
    how=P("""
        - **Numbers** compare by value, across `int`, `float` and `bool`: `2 == 2.0` and `True == 1` are `True`.
        - **Strings** compare character by character using each character's Unicode code (`ord()`). The first difference decides. So `"apple" < "banana"`, but `"Zebra" < "apple"` (capital letters come before lower-case) and `"10" < "9"` (the character `"1"` comes before `"9"`). If one string is the start of the other, the shorter one is smaller: `"ab" < "abc"`.
        - **Different types**: `==` and `!=` always work (a string is simply never equal to a number), but ordering a string against a number with `<` raises `TypeError`.
        - **Chaining**: `0 <= x <= 100` checks both comparisons, and evaluates `x` only once.
        - **Floats**: tiny rounding errors make `==` unreliable; use `math.isclose(a, b)`.
    """),
    syntax=dict(
        code=D('''
            score = 85
            print(score == 100, score != 100)     # False True
            print(score >= 80, score < 50)        # True False
            print(0 <= score <= 100)              # True  chained
            print("apple" < "banana")             # True  alphabetical
            print("Zebra" < "apple")              # True  capitals first
            print("5" == 5)                       # False different types

            import math
            print(math.isclose(0.1 + 0.2, 0.3))   # True
        '''),
        notes=[
            "`==` compares; `=` assigns.",
            "`<=` and `>=`: the `<` or `>` always comes first.",
            "Chain comparisons instead of repeating the variable.",
            "Compare floats with `math.isclose()`, not `==`.",
        ],
    ),
    explanation=[
        dict(heading="Equal and not equal", body=P("""
            `==` asks "do these have the same value?" and `!=` asks the opposite. They work on any two values:

            ```
            "yes" == "yes"    # True
            "Yes" == "yes"    # False: case matters
            7 == 7.0          # True: same value
            "7" == 7          # False: text is never a number
            ```
        """)),
        dict(heading="Ordering numbers", body=P("""
            `<`, `>`, `<=` and `>=` order numbers as you'd expect. The difference between `<` and `<=` is whether equal values count: `80 >= 80` is `True`, `80 > 80` is `False`. Many bugs come from choosing the wrong one at a boundary, so test the boundary value.
        """)),
        dict(heading="Chained comparisons", body=P("""
            Python lets you chain comparisons the way maths does:

            ```
            13 <= age <= 19     # same as 13 <= age and age <= 19
            ```

            Any operators can be chained (`a < b == c`), but keep chains readable: ranges are the main use.
        """)),
        dict(heading="Comparing text", body=P("""
            Strings are compared one character at a time by their Unicode codes: `ord("A")` is 65, `ord("Z")` 90, `ord("a")` 97. So:

            - `"cat" < "dog"`: `c` comes before `d`.
            - `"Dog" < "cat"`: every capital comes before every lower-case letter.
            - `"10" < "9"`: text digits compare as characters, not numbers.

            To compare numbers that arrived as text, convert them first.
        """)),
        dict(heading="Floats and different types", body=P("""
            `0.1 + 0.2 == 0.3` is `False` because of binary rounding. `math.isclose(a, b)` is `True` when the values are equal to about 9 significant digits.

            Ordering values of unrelated types fails: `5 < "6"` raises `TypeError: '<' not supported between instances of 'int' and 'str'`.
        """)),
    ],
    examples=[
        example("Six comparisons", '''
            a, b = 7, 3
            print(a == b, a != b)
            print(a > b, a < b, a >= 7, b <= 2)
        ''', "False True\nTrue False True False", [
            "Two numbers.",
            "Not equal, so == is False and != is True.",
            "7 is bigger; 7 >= 7 counts equal values; 3 isn't <= 2.",
        ]),
        example("Chained comparisons", '''
            age = 15
            print(13 <= age <= 19)
            print(0 < age < 13)
        ''', "True\nFalse", [
            "A teenager.",
            "Both parts are true.",
            "15 isn't below 13, so the whole chain is False.",
        ]),
        example("Comparing text", '''
            print("apple" < "banana")
            print("Zebra" < "apple")
            print("10" < "9")
        ''', "True\nTrue\nTrue", [
            "a comes before b.",
            "Capital Z (90) comes before lower-case a (97).",
            "The character 1 comes before 9, so the text is smaller.",
        ]),
        example("Floats and isclose()", '''
            import math
            total = 0.1 + 0.2
            print(total == 0.3)
            print(math.isclose(total, 0.3))
        ''', "False\nTrue", [
            "isclose() lives in the math module.",
            "This is 0.30000000000000004.",
            "Not exactly equal.",
            "Close enough, so isclose() says True.",
        ]),
        example("Checking an answer", '''
            answer = int(input("Answer to 6 x 7: "))
            print("Correct:", answer == 42)
            print("Too high:", answer > 42)
        ''', "Answer to 6 x 7: 45\nCorrect: False\nToo high: True", [
            "Read the answer as a number.",
            "Compare it with the right answer.",
            "Check which side it's on.",
        ], stdin="45\n", note="Try 42 and 40 in the Typed input box."),
    ],
    applications=[
        dict(title="Forms", body="Checking that an age is between 18 and 120 or a quantity is at least 1."),
        dict(title="Games", body="Has the score beaten the high score? Is the player's health above zero?"),
        dict(title="Sorting", body="Ordering names alphabetically and prices from lowest to highest."),
        dict(title="Science and data", body="Comparing measurements with thresholds, using tolerances for floats."),
    ],
    comparison=dict(
        title="What different values compare like",
        intro="Results of `==` and `<` across types.",
        columns=["Comparison", "Result", "Why"],
        rows=[
            ["`2 == 2.0`", "`True`", "Numbers compare by value"],
            ["`True == 1`", "`True`", "True has the value 1"],
            ["`\"2\" == 2`", "`False`", "Text never equals a number"],
            ["`\"2\" < 3`", "TypeError", "Text and numbers can't be ordered"],
            ["`\"B\" < \"a\"`", "`True`", "Capitals have smaller codes"],
            ["`\"10\" < \"9\"`", "`True`", "Text compares character by character"],
        ],
    ),
    mistakes=[
        mistake("Using = to compare", '''
            print(score = 100)
        ''', '''
            print(score == 100)
        ''', "`=` assigns; inside print() it's an error. Compare with `==`."),
        mistake("Comparing typed text with a number", '''
            age = input("Age: ")
            print(age >= 18)
        ''', '''
            age = int(input("Age: "))
            print(age >= 18)
        ''', "input() gives text, and `<`/`>=` between text and a number is a TypeError."),
        mistake("Wrong operator at the boundary", '''
            print("Passed:", score > 80)   # 80 fails!
        ''', '''
            print("Passed:", score >= 80)
        ''', "Decide whether the boundary value counts, and test it."),
        mistake("Comparing floats with ==", '''
            print(0.1 * 3 == 0.3)   # False
        ''', '''
            import math
            print(math.isclose(0.1 * 3, 0.3))   # True
        ''', "Floats carry tiny errors. Use `math.isclose()`."),
    ],
    best=[
        "Use `==` for comparing and `=` only for assigning.",
        "Convert input before comparing it with numbers.",
        "Use chained comparisons for ranges.",
        "Test the boundary values: equal, one below, one above.",
        "Compare floats with `math.isclose()`.",
    ],
    summary=[
        "Six comparison operators give `True` or `False`.",
        "Chains like `a < b < c` check every link.",
        "Strings compare character by character by Unicode code.",
        "Text never equals a number; ordering them raises TypeError.",
        "Use `math.isclose()` for floats.",
    ],
    quiz=[
        choice("Which operator means \"not equal to\"?", ["!=", "<>", "=/=", "!=="], 0,
               "!= is Python's not-equal operator.",
               whys={1: "<> was removed in Python 3.", 2: "That isn't a Python operator.", 3: "That's JavaScript, not Python."}, topic="Equal and not equal"),
        output('''
            print(3 != 3.0)
        ''', ["False", "True", "An error"], 0, "3 and 3.0 have the same value, so they aren't unequal.",
            whys={1: "Numbers compare by value.", 2: "Comparing an int and a float is fine."}, topic="Equal and not equal"),
        output('''
            x = 5
            print(1 < x < 4)
        ''', ["False", "True", "An error"], 0, "1 < 5 is true but 5 < 4 is false, so the chain is False.",
            whys={1: "Every link must be true.", 2: "Chaining is allowed."}, topic="Chained comparisons"),
        output('''
            print("cat" < "dog", "Cat" < "cat")
        ''', ["True True", "True False", "False True"], 0, "c comes before d; capital C comes before lower-case c.",
            whys={1: "Capitals have smaller codes than lower-case letters.", 2: "c comes before d."}, topic="Comparing text"),
        output('''
            print("10" < "9")
        ''', ["True", "False", "An error"], 0, "Text compares character by character: \"1\" comes before \"9\".",
            whys={1: "These are strings, not numbers.", 2: "Two strings can be ordered."}, topic="Comparing text"),
        error('''
            limit = 5
            print(limit < "6")
        ''', 1, "An int can't be ordered against a str.", raises="TypeError", topic="Floats and different types"),
        blanks("Complete the code so it prints `True`.", '''
            score = 80
            print(score ___ 80)
        ''', [">=", ">", "!=", "<"], [">="], "80 >= 80 is True because equal values count.", expect="True", topic="Ordering numbers"),
        match([["==", "Equal to"], ["!=", "Not equal to"], ["<=", "Less than or equal to"], [">", "Greater than"]],
              prompt="Match each operator to its meaning.", topic="Equal and not equal"),
        arrange("Arrange the lines so the program prints `True`.", ["age = 16", "is_teen = 13 <= age <= 19", "print(is_teen)"],
                "Store the age, check the range, then print.", expect="True", topic="Chained comparisons"),
        write("Print whether `7 * 6` equals 42.", "True", '''
            print(7 * 6 == 42)
        ''', "print(7 * 6 == 42)", topic="Equal and not equal"),
    ],
    tasks=[
        task("easy", "Six answers", "With `a = 12` and `b = 20`, print `a == b`, `a != b`, `a < b`, `a > b`, `a <= b` and `a >= b` on one line:\n\n```\nFalse True True False True False\n```",
             requirements=["Six comparisons."], constraints=CMP, starter="a = 12\nb = 20\n",
             solution='a = 12\nb = 20\nprint(a == b, a != b, a < b, a > b, a <= b, a >= b)', out="False True True False True False",
             tests=[T("six comparisons", "sum(len(n.ops) for n in __import__('ast').walk(_tree()) if type(n).__name__ == 'Compare')", 6, hidden=True)], hints=["print(a == b, a != b, ...)", "Six expressions separated by commas."]),
        task("easy", "Comfortable room", "A room is comfortable between 18 and 25 degrees (inclusive). With `temp = 23`, print the check using one chained comparison:\n\n```\nComfortable: True\n```",
             requirements=["Use a chained comparison."], constraints=CMP, starter="temp = 23\n",
             solution='temp = 23\nprint("Comfortable:", 18 <= temp <= 25)', out="Comfortable: True", tests=[T("chained", CHAINED, True, hidden=True)], hints=["18 <= temp <= 25", "<= includes the ends."]),
        task("easy", "Alphabetical", "Print `\"apple\" < \"banana\"`, `\"apple\" < \"Apple\"` and `\"a\" < \"aa\"` on one line:\n\n```\nTrue False True\n```",
             requirements=["Three comparisons."], constraints=CMP, starter="",
             solution='print("apple" < "banana", "apple" < "Apple", "a" < "aa")', out="True False True", hints=["Capitals have smaller codes.", "A shorter start is smaller."]),
        task("easy", "Text versus number", "Print `\"5\" == 5`, `5 == 5.0` and `\"5\" == str(5)` on one line:\n\n```\nFalse True True\n```",
             requirements=["Three comparisons."], constraints=CMP, starter="",
             solution='print("5" == 5, 5 == 5.0, "5" == str(5))', out="False True True", hints=["Text is never equal to a number.", "str(5) is \"5\"."]),
        task("easy", "Nearly 0.3", "Print whether `0.1 * 3 == 0.3`, then whether they're close with `math.isclose()`:\n\n```\nFalse\nTrue\n```",
             requirements=["Import `math`."], constraints=CMP, starter="",
             solution='import math\nprint(0.1 * 3 == 0.3)\nprint(math.isclose(0.1 * 3, 0.3))', out="False\nTrue", tests=[T("uses isclose", "_calls('isclose')", 1, hidden=True)], hints=["import math", "math.isclose(a, b)"]),
        task("intermediate", "Guess check", "The secret number is `SECRET = 7`. Ask for a guess and print whether it's correct, too low and too high:\n\n```\nGuess: 4\nCorrect: False\nToo low: True\nToo high: False\n```",
             requirements=["Use the constant."], constraints=CMP + INP, starter="SECRET = 7\n", stdin="4\n",
             solution='SECRET = 7\nguess = int(input("Guess: "))\nprint("Correct:", guess == SECRET)\nprint("Too low:", guess < SECRET)\nprint("Too high:", guess > SECRET)', out="Guess: 4\nCorrect: False\nToo low: True\nToo high: False",
             tests=[T("works for 7", "run_program('7\\n')", "Guess: 7\nCorrect: True\nToo low: False\nToo high: False", hidden=True), T("works for 9", "run_program('9\\n')", "Guess: 9\nCorrect: False\nToo low: False\nToo high: True", hidden=True)],
             hints=["guess == SECRET", "guess < SECRET"]),
        task("intermediate", "Pass mark", "The pass mark is `PASS_MARK = 80` (80 passes). Ask for a score and print whether it passed:\n\n```\nScore: 79\nPassed: False\n```",
             requirements=["Use the constant.", "80 must pass."], constraints=CMP + INP, starter="PASS_MARK = 80\n", stdin="79\n",
             solution='PASS_MARK = 80\nscore = int(input("Score: "))\nprint("Passed:", score >= PASS_MARK)', out="Score: 79\nPassed: False",
             tests=[T("80 passes", "run_program('80\\n')", "Score: 80\nPassed: True", hidden=True), T("100 passes", "run_program('100\\n')", "Score: 100\nPassed: True", hidden=True)],
             hints=["Which operator includes 80?", "score >= PASS_MARK"]),
        task("intermediate", "Which comes first?", "Ask for two words and print whether the first comes before the second (Python's order) and whether they're the same:\n\n```\nFirst word: pear\nSecond word: apple\nFirst comes first: False\nSame word: False\n```",
             requirements=["Compare the text directly."], constraints=CMP + INP, starter="", stdin="pear\napple\n",
             solution='a = input("First word: ")\nb = input("Second word: ")\nprint("First comes first:", a < b)\nprint("Same word:", a == b)', out="First word: pear\nSecond word: apple\nFirst comes first: False\nSame word: False", sample_lines=2,
             tests=[T("capitals come first", "run_program('Kiwi\\nkiwi\\n')", "First word: Kiwi\nSecond word: kiwi\nFirst comes first: True\nSame word: False", hidden=True),
                    T("same word", "run_program('fig\\nfig\\n')", "First word: fig\nSecond word: fig\nFirst comes first: False\nSame word: True", hidden=True)],
             hints=["a < b", "a == b"]),
        task("intermediate", "Ticket type", "Ask for an age and print three checks: Child (under 13), Teen (13 to 19) and Adult (20 or over). Use a chained comparison for Teen:\n\n```\nAge: 15\nChild: False\nTeen: True\nAdult: False\n```",
             requirements=["Use a chained comparison."], constraints=CMP + INP, starter="", stdin="15\n",
             solution='age = int(input("Age: "))\nprint("Child:", age < 13)\nprint("Teen:", 13 <= age <= 19)\nprint("Adult:", age >= 20)', out="Age: 15\nChild: False\nTeen: True\nAdult: False",
             tests=[T("works for 12", "run_program('12\\n')", "Age: 12\nChild: True\nTeen: False\nAdult: False", hidden=True), T("works for 20", "run_program('20\\n')", "Age: 20\nChild: False\nTeen: False\nAdult: True", hidden=True),
                    T("chained", CHAINED, True, hidden=True)],
             hints=["13 <= age <= 19", "Test the boundaries 12, 13, 19 and 20."]),
        task("intermediate", "Close enough", "Ask for two decimal numbers and print whether they're exactly equal and whether they're close (`math.isclose()`):\n\n```\nFirst: 0.3\nSecond: 0.30000000000000004\nExactly equal: False\nClose: True\n```",
             requirements=["Use `==` and `math.isclose()`."], constraints=CMP + INP, starter="", stdin="0.3\n0.30000000000000004\n",
             solution='import math\na = float(input("First: "))\nb = float(input("Second: "))\nprint("Exactly equal:", a == b)\nprint("Close:", math.isclose(a, b))', out="First: 0.3\nSecond: 0.30000000000000004\nExactly equal: False\nClose: True", sample_lines=2,
             tests=[T("works for 1 and 1.1", "run_program('1\\n1.1\\n')", "First: 1\nSecond: 1.1\nExactly equal: False\nClose: False", hidden=True)],
             hints=["import math", "math.isclose(a, b)"]),
        task("advanced", "In order?", "Ask for three whole numbers and print whether they never go down (`a <= b <= c`) and whether they strictly go up (`a < b < c`):\n\n```\nA: 3\nB: 3\nC: 8\nNever goes down: True\nStrictly goes up: False\n```",
             requirements=["Use chained comparisons."], constraints=CMP + INP, starter="", stdin="3\n3\n8\n",
             solution='a = int(input("A: "))\nb = int(input("B: "))\nc = int(input("C: "))\nprint("Never goes down:", a <= b <= c)\nprint("Strictly goes up:", a < b < c)', out="A: 3\nB: 3\nC: 8\nNever goes down: True\nStrictly goes up: False", sample_lines=2,
             tests=[T("works for 1 2 3", "run_program('1\\n2\\n3\\n')", "A: 1\nB: 2\nC: 3\nNever goes down: True\nStrictly goes up: True", hidden=True),
                    T("works for 5 4 9", "run_program('5\\n4\\n9\\n')", "A: 5\nB: 4\nC: 9\nNever goes down: False\nStrictly goes up: False", hidden=True)],
             hints=["a <= b <= c", "a < b < c"]),
        task("advanced", "Level by counting", "Without `if`, work out a level from a score by adding comparisons (True counts as 1): `(score >= 50) + (score >= 70) + (score >= 90)`:\n\n```\nScore: 75\nLevel: 2\n```",
             requirements=["Add three comparisons."], constraints=CMP + INP, starter="", stdin="75\n",
             solution='score = int(input("Score: "))\nprint("Level:", (score >= 50) + (score >= 70) + (score >= 90))', out="Score: 75\nLevel: 2",
             tests=[T("works for 95", "run_program('95\\n')", "Score: 95\nLevel: 3", hidden=True), T("works for 10", "run_program('10\\n')", "Score: 10\nLevel: 0", hidden=True), T("works for 50", "run_program('50\\n')", "Score: 50\nLevel: 1", hidden=True)],
             hints=["(score >= 50) is 1 or 0.", "Add three of them."]),
        task("advanced", "Version numbers", "Ask for an old and a new version as major and minor numbers. Print whether the new one is newer, comparing `major * 1000 + minor`. Then show why text comparison fails by comparing the versions as text such as `\"3.12\"`:\n\n```\nOld major: 3\nOld minor: 9\nNew major: 3\nNew minor: 12\nNewer: True\nText says newer: False\n```",
             requirements=["Compare numbers for Newer.", "Build the text with `str()` for the second line."], constraints=CMP + INP, starter="", stdin="3\n9\n3\n12\n",
             solution='old_major = int(input("Old major: "))\nold_minor = int(input("Old minor: "))\nnew_major = int(input("New major: "))\nnew_minor = int(input("New minor: "))\nprint("Newer:", new_major * 1000 + new_minor > old_major * 1000 + old_minor)\nold_text = str(old_major) + "." + str(old_minor)\nnew_text = str(new_major) + "." + str(new_minor)\nprint("Text says newer:", new_text > old_text)',
             out="Old major: 3\nOld minor: 9\nNew major: 3\nNew minor: 12\nNewer: True\nText says newer: False", sample_lines=2,
             tests=[T("works for 1.0 to 2.0", "run_program('1\\n0\\n2\\n0\\n')", "Old major: 1\nOld minor: 0\nNew major: 2\nNew minor: 0\nNewer: True\nText says newer: True", hidden=True),
                    T("works for an older version", "run_program('2\\n5\\n2\\n1\\n')", "Old major: 2\nOld minor: 5\nNew major: 2\nNew minor: 1\nNewer: False\nText says newer: False", hidden=True)],
             hints=["new_major * 1000 + new_minor", "\"3.12\" > \"3.9\" compares the characters 1 and 9."]),
        task("debugging", "Fix: = instead of ==", "This crashes with `TypeError` because `=` is used where a comparison belongs. Fix it:\n\n```\nMatch: True\n```",
             requirements=["Keep the variable."], constraints=CMP, starter='answer = 42\nprint("Match:", answer = 42)\n',
             solution='answer = 42\nprint("Match:", answer == 42)', out="Match: True", hints=["One = assigns.", "Use =="]),
        task("debugging", "Fix: comparing text with a number", "This crashes with `TypeError`. Fix it:\n\n```\nAge: 21\nAdult: True\n```",
             requirements=["Keep the prompt."], constraints=CMP + INP, starter='age = input("Age: ")\nprint("Adult:", age >= 18)\n', stdin="21\n",
             solution='age = int(input("Age: "))\nprint("Adult:", age >= 18)', out="Age: 21\nAdult: True",
             tests=[T("works for 9", "run_program('9\\n')", "Age: 9\nAdult: False", hidden=True)], hints=["input() gives text.", "int(input(...))"]),
        task("real-world", "Speed camera", "The speed limit is `LIMIT = 50`. Ask for a speed and print whether it's over the limit, by how much (0 if not over: use `max(0, ...)`), and whether it's more than 10 over:\n\n```\nSpeed: 63\nOver the limit: True\nOver by: 13\nMore than 10 over: True\n```",
             requirements=["Use the constant.", "Use `max()` for Over by."], constraints=CMP + INP + ["`max(a, b)` gives the larger value."], starter="LIMIT = 50\n", stdin="63\n",
             solution='LIMIT = 50\nspeed = int(input("Speed: "))\nover = max(0, speed - LIMIT)\nprint("Over the limit:", speed > LIMIT)\nprint("Over by:", over)\nprint("More than 10 over:", over > 10)', out="Speed: 63\nOver the limit: True\nOver by: 13\nMore than 10 over: True",
             tests=[T("works for 50", "run_program('50\\n')", "Speed: 50\nOver the limit: False\nOver by: 0\nMore than 10 over: False", hidden=True),
                    T("works for 58", "run_program('58\\n')", "Speed: 58\nOver the limit: True\nOver by: 8\nMore than 10 over: False", hidden=True), T("works for 60", "run_program('60\\n')", "Speed: 60\nOver the limit: True\nOver by: 10\nMore than 10 over: False", hidden=True)],
             hints=["max(0, speed - LIMIT)", "Exactly 10 over isn't more than 10."]),
    ],
    challenge=challenge("Easy", "Letter position",
        "Ask for a single lower-case letter. Print whether it really is a lower-case letter (`\"a\" <= ch <= \"z\"`), its position in the alphabet (`ord(ch) - ord(\"a\") + 1`) and whether it's in the first half (a to m):\n\n```\nLetter: k\nLower-case letter: True\nPosition: 11\nFirst half: True\n```",
        requirements=["Use a chained comparison on text.", "Use `ord()`."], constraints=CMP + INP, starter="", stdin="k\n",
        solution='ch = input("Letter: ")\nprint("Lower-case letter:", "a" <= ch <= "z")\nprint("Position:", ord(ch) - ord("a") + 1)\nprint("First half:", ch <= "m")', out="Letter: k\nLower-case letter: True\nPosition: 11\nFirst half: True",
        tests=[T("works for z", "run_program('z\\n')", "Letter: z\nLower-case letter: True\nPosition: 26\nFirst half: False", hidden=True), T("works for m", "run_program('m\\n')", "Letter: m\nLower-case letter: True\nPosition: 13\nFirst half: True", hidden=True),
               T("chained", CHAINED, True, hidden=True)],
        hints=["\"a\" <= ch <= \"z\"", "ord(\"a\") is 97."]),
)

L4 = lesson(
    title="Logical operators",
    minutes=45,
    objectives=[
        "Combine conditions with `and`, `or` and `not`.",
        "Read and build truth tables.",
        "Use short-circuit evaluation to avoid errors.",
        "Explain that `and` and `or` return one of their operands.",
        "Rewrite conditions with De Morgan's laws.",
    ],
    intro=P("""
        Real rules usually have more than one part. You can ride the roller coaster if you're tall enough **and** old enough. Delivery is free if the basket is over 50 **or** you're a member. The shop is open if it's **not** a holiday.

        **Logical operators** join simple comparisons into rules like these. You met them briefly with booleans in Module 3; this lesson shows exactly how they work, including the shortcuts Python takes.
    """),
    definition=P("""
        **Logical operators** combine truth values:

        - `a and b` is true only if **both** a and b are true.
        - `a or b` is true if **at least one** of them is true.
        - `not a` is true if a is false, and false if a is true.

        | a | b | `a and b` | `a or b` | `not a` |
        |---|---|---|---|---|
        | True | True | True | True | False |
        | True | False | False | True | False |
        | False | True | False | True | True |
        | False | False | False | False | True |
    """),
    why=P("""
        - **Real rules have several parts.** Eligibility, discounts, permissions and validation all combine conditions.
        - **Safety.** Short-circuiting lets you check that something is safe before using it, like `n != 0 and total / n > 5`.
        - **Defaults.** `name or "Guest"` picks a fallback in one expression.
        - **Clear logic.** Knowing De Morgan's laws helps you simplify confusing conditions.
    """),
    how=P("""
        Python evaluates logical operators **left to right** and stops as soon as the answer is known. This is called **short-circuit evaluation**:

        - `a and b`: if `a` is falsy, the answer is `a`, and `b` is never evaluated. Otherwise the answer is `b`.
        - `a or b`: if `a` is truthy, the answer is `a`, and `b` is never evaluated. Otherwise the answer is `b`.

        So `and` and `or` return one of their **operands**, not necessarily `True` or `False`: `0 or "none"` is `"none"`, and `3 and 5` is `5`. `not` always returns a bool.

        Priority: `not` binds tightest, then `and`, then `or`. So `a or b and c` means `a or (b and c)`. All three come after comparisons, so `x > 1 and x < 9` needs no brackets.
    """),
    syntax=dict(
        code=D('''
            age, height = 9, 135
            print(age >= 8 and height >= 120)     # True: both
            print(age < 5 or age > 65)            # False: neither
            print(not age < 5)                    # True

            n = 0
            print(n != 0 and 10 / n > 1)          # False, no error: stopped early

            print(0 or "none", 3 and 5)           # none 5
            print(not (age < 5 or age > 65))      # True
        '''),
        notes=[
            "Logical operators are words: `and`, `or`, `not` (not `&&`, `||`, `!`).",
            "`not` first, then `and`, then `or`; use brackets for clarity.",
            "Put the safety check on the left of `and`.",
            "Each side must be a full condition: `x == 1 or x == 2`, not `x == 1 or 2`.",
        ],
    ),
    explanation=[
        dict(heading="and, or, not", body=P("""
            `and` is strict: everything must be true. `or` is generous: one true part is enough. `not` flips a value.

            ```
            can_ride = age >= 8 and height >= 120
            weekend = day == "Saturday" or day == "Sunday"
            open_today = not holiday
            ```
        """)),
        dict(heading="Short-circuit evaluation", body=P("""
            Python stops as soon as it knows the answer. With `and`, a false left side means the right side is skipped; with `or`, a true left side does the same.

            This lets the left side **guard** the right side:

            ```
            n != 0 and total / n > 5      # never divides by zero
            text != "" and text[0] == "A" # never indexes an empty string
            ```

            Swapping the two sides would crash when n is 0 or the text is empty.
        """)),
        dict(heading="and and or return values", body=P("""
            `and` and `or` return the operand that decided the result:

            - `"" or "Guest"` → `"Guest"` (the first truthy value).
            - `"Ana" or "Guest"` → `"Ana"`.
            - `0 and 10` → `0` (the first falsy value).
            - `3 and 5` → `5` (all truthy, so the last one).

            Used in `print()` or assignments this gives defaults. Inside `if` (Module 6) only the truthiness matters.
        """)),
        dict(heading="Priority and brackets", body=P("""
            `not` > `and` > `or`. So:

            ```
            True or False and False      # True or (False and False) -> True
            not True or True             # (not True) or True -> True
            ```

            When mixing `and` and `or`, add brackets to show what you mean, even when they're not needed.
        """)),
        dict(heading="De Morgan's laws", body=P("""
            Two rules for moving `not` inside brackets:

            - `not (a and b)` is the same as `not a or not b`.
            - `not (a or b)` is the same as `not a and not b`.

            "Not (raining or cold)" means "not raining and not cold". Use whichever form reads more naturally.
        """)),
    ],
    examples=[
        example("The truth table in code", '''
            print(True and False, True or False, not True)
        ''', "False True False", [
            "and needs both; or needs one; not flips.",
        ]),
        example("Combining conditions", '''
            age = 16
            has_ticket = True
            print(age >= 12 and has_ticket)
            print(age < 5 or age > 65)
        ''', "True\nFalse", [
            "An age.",
            "A boolean.",
            "Both parts are true.",
            "Neither part is true.",
        ]),
        example("Short-circuit saves the day", '''
            n = 0
            print(n != 0 and 10 / n > 1)
        ''', "False", [
            "Zero would break a division.",
            "n != 0 is False, so Python never evaluates 10 / n.",
        ]),
        example("and and or return values", '''
            print(0 or "default", 3 and 5, None or 0)
        ''', "default 5 0", [
            "0 is falsy, so or gives \"default\"; both 3 and 5 are truthy, so and gives the last; None is falsy, so or gives 0.",
        ]),
        example("De Morgan's laws", '''
            raining = False
            cold = True
            print(not (raining or cold))
            print(not raining and not cold)
        ''', "False\nFalse", [
            "Not raining...",
            "...but cold.",
            "It's not true that it's neither: False.",
            "The same rule written the other way: same answer.",
        ]),
    ],
    applications=[
        dict(title="Access rules", body="Websites check that a user is logged in and has permission before showing a page."),
        dict(title="Shops", body="Discounts and free delivery combine basket totals, membership and promotions."),
        dict(title="Validation", body="A form field must be non-empty and the right length and only letters."),
        dict(title="Games", body="A level is complete when all enemies are gone or the timer runs out."),
    ],
    comparison=dict(
        title="The three logical operators",
        intro="What each returns and when it stops.",
        columns=["Operator", "True when", "Returns", "Stops early when"],
        rows=[
            ["`a and b`", "Both are truthy", "The first falsy operand, or the last", "a is falsy"],
            ["`a or b`", "At least one is truthy", "The first truthy operand, or the last", "a is truthy"],
            ["`not a`", "a is falsy", "Always `True` or `False`", "Never (one operand)"],
        ],
    ),
    mistakes=[
        mistake("x == 1 or 2", '''
            colour = "green"
            print(colour == "red" or "blue")   # blue!
        ''', '''
            colour = "green"
            print(colour == "red" or colour == "blue")   # False
        ''', "Each side of `or` is its own condition. `\"blue\"` alone is truthy, so it's returned."),
        mistake("Using && or ||", '''
            print(a > 0 && b > 0)
        ''', '''
            print(a > 0 and b > 0)
        ''', "Python uses the words `and`, `or`, `not`: SyntaxError otherwise."),
        mistake("The guard on the wrong side", '''
            print(10 / n > 1 and n != 0)   # crashes when n is 0
        ''', '''
            print(n != 0 and 10 / n > 1)
        ''', "Short-circuiting works left to right; the check must come first."),
        mistake("and where or was meant", '''
            print("Weekend:", day == "Saturday" and day == "Sunday")   # always False
        ''', '''
            print("Weekend:", day == "Saturday" or day == "Sunday")
        ''', "A day can't be both. Read the rule aloud to choose `and` or `or`."),
    ],
    best=[
        "Write a complete comparison on each side of `and` and `or`.",
        "Use brackets when mixing `and` and `or`.",
        "Put cheap or safety checks on the left.",
        "Use `value or default` for simple defaults.",
        "Simplify `not` around brackets with De Morgan's laws.",
    ],
    summary=[
        "`and` needs both, `or` needs one, `not` flips.",
        "Python stops evaluating as soon as the answer is known.",
        "`and`/`or` return one of their operands; `not` returns a bool.",
        "Priority: `not`, then `and`, then `or`.",
        "`not (a and b)` == `not a or not b`; `not (a or b)` == `not a and not b`.",
    ],
    quiz=[
        choice("When is `a or b` true?", ["When at least one of a and b is true", "Only when both are true", "Only when exactly one is true", "Only when both are false"], 0,
               "or needs just one true side.",
               whys={1: "That's and.", 2: "or is also true when both are true.", 3: "That's when or is false."}, topic="and, or, not"),
        output('''
            print(not 5 > 3)
        ''', ["False", "True", "An error"], 0, "5 > 3 is True, and not flips it.",
            whys={1: "The comparison happens first, then not.", 2: "not before a comparison is fine."}, topic="Priority and brackets"),
        output('''
            print(True or False and False)
        ''', ["True", "False", "An error"], 0, "and goes first: True or (False and False) is True.",
            whys={1: "and binds tighter than or.", 2: "This is valid code."}, topic="Priority and brackets"),
        output('''
            print(0 or "" or "x")
        ''', ["x", "True", "0"], 0, "or returns the first truthy value.",
            whys={1: "or returns an operand, not True.", 2: "0 is falsy, so or keeps looking."}, topic="and and or return values"),
        output('''
            x = 0
            print(x != 0 and 5 / x > 1)
        ''', ["False", "An error", "True"], 0, "The left side is False, so the division never runs.",
            whys={1: "Short-circuiting skips the division.", 2: "x != 0 is False."}, topic="Short-circuit evaluation"),
        error('''
            a = True
            print(a and)
        ''', 1, "and needs a value on both sides.", raises="SyntaxError", topic="and, or, not"),
        blanks("Complete the code so it prints `True`.", '''
            x = 15
            print(x > 10 ___ x < 12)
        ''', ["or", "and", "not", "is"], ["or"], "x > 10 is true, so or is true; and would be false.", expect="True", topic="and, or, not"),
        match([["and", "True only if both are true"], ["or", "True if at least one is true"], ["not", "Flips True and False"], ["Short-circuit", "Stops once the answer is known"]],
              prompt="Match each term to its meaning.", topic="and, or, not"),
        arrange("Arrange the lines so the program prints `True`.", ["sunny = True", "warm = False", "print(sunny and not warm)"],
                "Set both values, then combine them.", expect="True", topic="and, or, not"),
        write("Print whether 7 is greater than 1 and less than 10, using `and`.", "True", '''
            print(7 > 1 and 7 < 10)
        ''', "print(7 > 1 and 7 < 10)", topic="and, or, not"),
    ],
    tasks=[
        task("easy", "Truth table row", "With `a = True` and `b = False`, print `a and b`, `a or b`, `not a` and `not b` on one line:\n\n```\nFalse True False True\n```",
             requirements=["Four expressions."], constraints=LOG, starter="a = True\nb = False\n",
             solution='a = True\nb = False\nprint(a and b, a or b, not a, not b)', out="False True False True", hints=["a and b", "not b"]),
        task("easy", "Ride check", "You can ride if you're at least 120 cm tall and at least 8 years old. With `height = 135` and `age = 9`, print:\n\n```\nCan ride: True\n```",
             requirements=["Use `and`."], constraints=LOG, starter="height = 135\nage = 9\n",
             solution='height = 135\nage = 9\nprint("Can ride:", height >= 120 and age >= 8)', out="Can ride: True", tests=[T("uses and", "' and ' in _SOURCE", True, hidden=True)], hints=["height >= 120 and age >= 8", "Both must be true."]),
        task("easy", "Weekend", "With `day = \"Sunday\"`, print whether it's the weekend (Saturday or Sunday):\n\n```\nWeekend: True\n```",
             requirements=["Use `or` with two full comparisons."], constraints=LOG, starter='day = "Sunday"\n',
             solution='day = "Sunday"\nprint("Weekend:", day == "Saturday" or day == "Sunday")', out="Weekend: True",
             tests=[T("two comparisons", "_SOURCE.count('day ==')", 2, hidden=True)], hints=["day == \"Saturday\" or day == \"Sunday\"", "Each side needs day =="]),
        task("easy", "Defaults", "With `name = \"\"` and `count = 0`, use `or` to print a default for each:\n\n```\nAnonymous\nnone\n```",
             requirements=["Use `or`."], constraints=LOG, starter='name = ""\ncount = 0\n',
             solution='name = ""\ncount = 0\nprint(name or "Anonymous")\nprint(count or "none")', out="Anonymous\nnone", hints=["name or \"Anonymous\"", "0 is falsy too."]),
        task("easy", "De Morgan check", "With `a = True` and `b = False`, print `not (a and b)` and `not a or not b` to see they match:\n\n```\nTrue True\n```",
             requirements=["Both forms."], constraints=LOG, starter="a = True\nb = False\n",
             solution='a = True\nb = False\nprint(not (a and b), not a or not b)', out="True True", hints=["not (a and b)", "not a or not b"]),
        task("intermediate", "Leap year", "A year is a leap year if it's divisible by 4 but not by 100, or if it's divisible by 400. Ask for a year and print:\n\n```\nYear: 2024\nLeap year: True\n```",
             requirements=["Combine `%`, `and` and `or`."], constraints=LOG + INP, starter="", stdin="2024\n",
             solution='year = int(input("Year: "))\nprint("Leap year:", (year % 4 == 0 and year % 100 != 0) or year % 400 == 0)', out="Year: 2024\nLeap year: True",
             tests=[T("1900 isn't", "run_program('1900\\n')", "Year: 1900\nLeap year: False", hidden=True), T("2000 is", "run_program('2000\\n')", "Year: 2000\nLeap year: True", hidden=True),
                    T("2023 isn't", "run_program('2023\\n')", "Year: 2023\nLeap year: False", hidden=True)],
             hints=["year % 4 == 0 and year % 100 != 0", "... or year % 400 == 0"]),
        task("intermediate", "Safe division", "Ask for two whole numbers A and B. Print whether A / B is bigger than 1, without crashing when B is 0 (short-circuit):\n\n```\nA: 10\nB: 4\nBigger than 1: True\n```",
             requirements=["Guard the division with `and`."], constraints=LOG + INP, starter="", stdin="10\n4\n",
             solution='a = int(input("A: "))\nb = int(input("B: "))\nprint("Bigger than 1:", b != 0 and a / b > 1)', out="A: 10\nB: 4\nBigger than 1: True", sample_lines=2,
             tests=[T("works when B is 0", "run_program('5\\n0\\n')", "A: 5\nB: 0\nBigger than 1: False", hidden=True), T("works for 1 and 4", "run_program('1\\n4\\n')", "A: 1\nB: 4\nBigger than 1: False", hidden=True)],
             hints=["b != 0 and ...", "The check must come first."]),
        task("intermediate", "Club entry", "You can enter the club if you're 18 or over, or if you're a member aged 16 or over. Ask and print:\n\n```\nMember (yes/no): no\nAge: 17\nCan enter: False\n```",
             requirements=["Turn the answer into a boolean with `== \"yes\"`.", "Use brackets to show the rule."], constraints=LOG + INP, starter="", stdin="no\n17\n",
             solution='member = input("Member (yes/no): ") == "yes"\nage = int(input("Age: "))\nprint("Can enter:", age >= 18 or (member and age >= 16))', out="Member (yes/no): no\nAge: 17\nCan enter: False", sample_lines=2,
             tests=[T("member aged 17", "run_program('yes\\n17\\n')", "Member (yes/no): yes\nAge: 17\nCan enter: True", hidden=True), T("adult non-member", "run_program('no\\n30\\n')", "Member (yes/no): no\nAge: 30\nCan enter: True", hidden=True),
                    T("member aged 15", "run_program('yes\\n15\\n')", "Member (yes/no): yes\nAge: 15\nCan enter: False", hidden=True)],
             hints=["member = input(...) == \"yes\"", "age >= 18 or (member and age >= 16)"]),
        task("intermediate", "Exactly one pet", "Ask two yes/no questions and print whether exactly one answer is yes (one, but not both):\n\n```\nHas a cat? (yes/no) yes\nHas a dog? (yes/no) no\nExactly one pet: True\n```",
             requirements=["Use `and`, `or` and `not`."], constraints=LOG + INP, starter="", stdin="yes\nno\n",
             solution='cat = input("Has a cat? (yes/no) ") == "yes"\ndog = input("Has a dog? (yes/no) ") == "yes"\nprint("Exactly one pet:", (cat and not dog) or (dog and not cat))', out="Has a cat? (yes/no) yes\nHas a dog? (yes/no) no\nExactly one pet: True", sample_lines=2,
             tests=[T("both", "run_program('yes\\nyes\\n')", "Has a cat? (yes/no) yes\nHas a dog? (yes/no) yes\nExactly one pet: False", hidden=True), T("neither", "run_program('no\\nno\\n')", "Has a cat? (yes/no) no\nHas a dog? (yes/no) no\nExactly one pet: False", hidden=True),
                    T("just a dog", "run_program('no\\nyes\\n')", "Has a cat? (yes/no) no\nHas a dog? (yes/no) yes\nExactly one pet: True", hidden=True)],
             hints=["(cat and not dog) or (dog and not cat)", "cat != dog also works for booleans."]),
        task("intermediate", "Username check", "A username is valid if it has 3 to 12 characters, only letters and digits (`.isalnum()`), and doesn't start with a digit. Ask for one and print whether it's valid:\n\n```\nUsername: ana99\nValid: True\n```",
             requirements=["One expression with `and` and `not`."], constraints=LOG + INP, starter="", stdin="ana99\n",
             solution='u = input("Username: ")\nprint("Valid:", 3 <= len(u) <= 12 and u.isalnum() and not u[0].isdigit())', out="Username: ana99\nValid: True",
             tests=[T("starts with a digit", "run_program('9lives\\n')", "Username: 9lives\nValid: False", hidden=True), T("too short", "run_program('ab\\n')", "Username: ab\nValid: False", hidden=True),
                    T("has a space", "run_program('ana 99\\n')", "Username: ana 99\nValid: False", hidden=True)],
             hints=["3 <= len(u) <= 12", "not u[0].isdigit()"]),
        task("advanced", "Discount rules", "A customer gets a discount if they're under 18, 65 or over, or a student, and their total is at least 20. Ask and print:\n\n```\nAge: 30\nStudent (yes/no): yes\nTotal: 25.5\nDiscount: True\n```",
             requirements=["Use brackets around the `or` part."], constraints=LOG + INP, starter="", stdin="30\nyes\n25.5\n",
             solution='age = int(input("Age: "))\nstudent = input("Student (yes/no): ") == "yes"\ntotal = float(input("Total: "))\nprint("Discount:", (age < 18 or age >= 65 or student) and total >= 20)', out="Age: 30\nStudent (yes/no): yes\nTotal: 25.5\nDiscount: True", sample_lines=2,
             tests=[T("pensioner with a small basket", "run_program('70\\nno\\n10\\n')", "Age: 70\nStudent (yes/no): no\nTotal: 10\nDiscount: False", hidden=True),
                    T("teen at exactly 20", "run_program('16\\nno\\n20\\n')", "Age: 16\nStudent (yes/no): no\nTotal: 20\nDiscount: True", hidden=True),
                    T("adult non-student", "run_program('40\\nno\\n100\\n')", "Age: 40\nStudent (yes/no): no\nTotal: 100\nDiscount: False", hidden=True)],
             hints=["(age < 18 or age >= 65 or student)", "... and total >= 20"]),
        task("advanced", "First nickname", "Ask for three nicknames (any may be left empty). Print the first one that isn't empty, or `Anonymous` if all are empty, with one `or` chain:\n\n```\nNickname 1: Kit\nNickname 2: Zed\nNickname 3: Amy\nUsing: Kit\n```",
             requirements=["One `or` chain."], constraints=LOG + INP, starter="", stdin="Kit\nZed\nAmy\n",
             solution='a = input("Nickname 1: ")\nb = input("Nickname 2: ")\nc = input("Nickname 3: ")\nprint("Using:", a or b or c or "Anonymous")', out="Nickname 1: Kit\nNickname 2: Zed\nNickname 3: Amy\nUsing: Kit", sample_lines=2,
             tests=[T("first is empty", "run_program('\\nZed\\nAmy\\n')", "Nickname 1: \nNickname 2: Zed\nNickname 3: Amy\nUsing: Zed", hidden=True),
                    T("all empty", "run_program('\\n\\n\\n')", "Nickname 1: \nNickname 2: \nNickname 3: \nUsing: Anonymous", hidden=True)],
             hints=["or returns the first truthy value.", "a or b or c or \"Anonymous\""]),
        task("advanced", "Capital first?", "Ask for some text and print whether it starts with a capital letter (`.isupper()`), without crashing on empty text: guard with `text != \"\" and ...`:\n\n```\nText: Hello\nStarts with a capital: True\n```",
             requirements=["Guard with `and`."], constraints=LOG + INP, starter="", stdin="Hello\n",
             solution='text = input("Text: ")\nprint("Starts with a capital:", text != "" and text[0].isupper())', out="Text: Hello\nStarts with a capital: True",
             tests=[T("works for empty text", "run_program('\\n')", "Text: \nStarts with a capital: False", hidden=True), T("works for hello", "run_program('hello\\n')", "Text: hello\nStarts with a capital: False", hidden=True)],
             hints=["text[0] crashes on empty text.", "text != \"\" and text[0].isupper()"]),
        task("debugging", "Fix: or with a bare value", "This prints `Primary: blue` instead of a boolean. Fix it so each colour is compared:\n\n```\nPrimary: False\n```",
             requirements=["Keep `or`."], constraints=LOG, starter='colour = "green"\nprint("Primary:", colour == "red" or "blue" or "yellow")\n',
             solution='colour = "green"\nprint("Primary:", colour == "red" or colour == "blue" or colour == "yellow")', out="Primary: False",
             tests=[T("three comparisons", "_SOURCE.count('colour ==')", 3, hidden=True)], hints=["\"blue\" on its own is truthy.", "colour == \"blue\""]),
        task("debugging", "Fix: or instead of and", "To vote you must be 18 or over and registered. This says a 16-year-old can vote. Fix it:\n\n```\nCan vote: False\n```",
             requirements=["Keep the variables."], constraints=LOG, starter='age = 16\nregistered = True\nprint("Can vote:", age >= 18 or registered)\n',
             solution='age = 16\nregistered = True\nprint("Can vote:", age >= 18 and registered)', out="Can vote: False", hints=["Both conditions must hold.", "and"]),
        task("real-world", "Free delivery", "Delivery is free if the basket is at least 50 or the customer is a member, but never for express delivery. Ask and print:\n\n```\nBasket total: 42.5\nMember (yes/no): yes\nExpress (yes/no): no\nFree delivery: True\n```",
             requirements=["Use `and`, `or`, `not` and brackets."], constraints=LOG + INP, starter="", stdin="42.5\nyes\nno\n",
             solution='total = float(input("Basket total: "))\nmember = input("Member (yes/no): ") == "yes"\nexpress = input("Express (yes/no): ") == "yes"\nprint("Free delivery:", (total >= 50 or member) and not express)', out="Basket total: 42.5\nMember (yes/no): yes\nExpress (yes/no): no\nFree delivery: True", sample_lines=2,
             tests=[T("express is never free", "run_program('60\\nno\\nyes\\n')", "Basket total: 60\nMember (yes/no): no\nExpress (yes/no): yes\nFree delivery: False", hidden=True),
                    T("big basket", "run_program('60\\nno\\nno\\n')", "Basket total: 60\nMember (yes/no): no\nExpress (yes/no): no\nFree delivery: True", hidden=True),
                    T("small basket", "run_program('10\\nno\\nno\\n')", "Basket total: 10\nMember (yes/no): no\nExpress (yes/no): no\nFree delivery: False", hidden=True)],
             hints=["(total >= 50 or member)", "... and not express"]),
    ],
    challenge=challenge("Intermediate", "Rock, paper, scissors judge",
        "Ask for two moves (`rock`, `paper` or `scissors`). Print whether it's a draw, whether player 1 wins and whether player 2 wins. Rock beats scissors, scissors beats paper, paper beats rock:\n\n```\nPlayer 1: rock\nPlayer 2: scissors\nDraw: False\nPlayer 1 wins: True\nPlayer 2 wins: False\n```",
        requirements=["Player 1 wins: three `and` pairs joined with `or`.", "Player 2 wins: neither a draw nor a player 1 win."], constraints=LOG + INP, starter="", stdin="rock\nscissors\n",
        solution='a = input("Player 1: ")\nb = input("Player 2: ")\ndraw = a == b\np1 = (a == "rock" and b == "scissors") or (a == "scissors" and b == "paper") or (a == "paper" and b == "rock")\nprint("Draw:", draw)\nprint("Player 1 wins:", p1)\nprint("Player 2 wins:", not draw and not p1)',
        out="Player 1: rock\nPlayer 2: scissors\nDraw: False\nPlayer 1 wins: True\nPlayer 2 wins: False", sample_lines=2,
        tests=[T("a draw", "run_program('paper\\npaper\\n')", "Player 1: paper\nPlayer 2: paper\nDraw: True\nPlayer 1 wins: False\nPlayer 2 wins: False", hidden=True),
               T("player 2 wins", "run_program('rock\\npaper\\n')", "Player 1: rock\nPlayer 2: paper\nDraw: False\nPlayer 1 wins: False\nPlayer 2 wins: True", hidden=True),
               T("scissors beats paper", "run_program('scissors\\npaper\\n')", "Player 1: scissors\nPlayer 2: paper\nDraw: False\nPlayer 1 wins: True\nPlayer 2 wins: False", hidden=True)],
        hints=["(a == \"rock\" and b == \"scissors\") or ...", "Player 2 wins: not draw and not p1"]),
)

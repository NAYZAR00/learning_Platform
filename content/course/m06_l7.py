"""Module 06, lesson 7: match-case."""
from lib import *

MAT = ["Use what you know so far plus `match`/`case` (Python 3.10 or newer).",
       "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]
HAS_MATCH = "_has('Match')"
NO_IF_STMT = "not _has('If')"

L7 = lesson(
    title="match-case",
    minutes=45,
    objectives=[
        "Choose a branch by comparing one value with `match` and `case`.",
        "Use `case _:` as a catch-all.",
        "Combine several values in one case with `|`.",
        "Add extra conditions to a case with a guard (`if`).",
        "Capture parts of a value with patterns, such as a list's items.",
        "Decide between `match-case` and an `elif` chain.",
    ],
    intro=P("""
        Menus, commands and codes often check **one value** against a list of possibilities:

        ```
        if command == "start": ...
        elif command == "stop": ...
        elif command == "pause": ...
        ```

        Since Python 3.10, `match-case` does this more neatly, and it can do much more: match several values at once, add conditions, and even pull apart lists. It's called **structural pattern matching**.
    """),
    definition=P("""
        A **match statement** compares a value (the **subject**) with a series of **patterns**, and runs the block of the first `case` that matches:

        ```
        match value:
            case pattern1:
                block 1
            case pattern2 | pattern3:
                block 2
            case _:
                anything else
        ```

        - A **literal pattern** (`"start"`, `1`, `None`) matches an equal value.
        - `|` means "or".
        - `_` is the **wildcard**: it matches anything.
        - A **guard** `case x if x > 0:` adds a condition.
    """),
    why=P("""
        - **Menus and commands**: one tidy block per option.
        - **Readability**: the value is written once, not in every comparison.
        - **Patterns**: match the shape of data, like `[x, y]` or `["move", direction]`, and capture its parts in one step.
        - **Modern Python**: you'll meet it in newer code and libraries.
    """),
    how=P("""
        Python evaluates the subject once, then tries each `case` from the top. The first pattern that matches wins; its block runs and the statement ends. If no case matches and there's no `case _:`, nothing happens (no error).

        Literal patterns compare with `==`, except `None`, `True` and `False`, which compare with `is`.

        A bare **name** in a pattern is a **capture**: it matches anything and stores the value in that name. So `case x:` matches everything, just like `_`. To compare with a constant, use a literal or a dotted name, not a plain variable.

        A **sequence pattern** like `case [a, b]:` matches a list with exactly two items and stores them in `a` and `b`. `case ["go", place]:` matches a two-item list whose first item is `"go"`.

        A guard is checked only after the pattern matches: `case n if n < 0:`.
    """),
    syntax=dict(
        code=D('''
            command = input("Command: ").strip().lower()

            match command:
                case "start":
                    print("Starting")
                case "stop" | "quit" | "exit":
                    print("Stopping")
                case "":
                    print("Type something")
                case _:
                    print("Unknown command:", command)
        '''),
        notes=[
            "`match` and each `case` end with a colon.",
            "Cases are indented inside `match`; blocks inside each case.",
            "`|` lists alternatives.",
            "`case _:` is the catch-all, like `else`.",
        ],
    ),
    explanation=[
        dict(heading="Literal cases", body=P("""
            ```
            match day:
                case "Sat" | "Sun":
                    print("Weekend")
                case "Mon" | "Tue" | "Wed" | "Thu" | "Fri":
                    print("Weekday")
                case _:
                    print("Not a day")
            ```

            Numbers, strings, `None`, `True` and `False` can all be literal patterns.
        """)),
        dict(heading="The wildcard", body=P("""
            `case _:` matches anything and should come **last**; any case after it can never be reached (Python reports a `SyntaxError` for an unreachable catch-all). Leave it out when "no match" should simply do nothing.
        """)),
        dict(heading="Guards", body=P("""
            A guard adds an `if` to a case:

            ```
            match number:
                case 0:
                    print("zero")
                case n if n < 0:
                    print("negative")
                case n:
                    print("positive")
            ```

            `n` captures the value; the guard then decides.
        """)),
        dict(heading="Capture names and constants", body=P("""
            | Pattern | Matches |
            |---|---|
            | `"red"` | the text "red" |
            | `0 \\| 1` | 0 or 1 |
            | `_` | anything (no name stored) |
            | `x` | anything, stored in x |
            | `[a, b]` | any 2-item list, items stored |
            | `["go", d]` | a 2-item list starting with "go" |

            A plain name always **captures**. `case LIMIT:` does not compare with your constant `LIMIT`; it matches everything.
        """)),
        dict(heading="match or elif?", body=P("""
            Use `match` when you compare **one value** with many fixed options or shapes. Use `elif` for ranges and unrelated conditions (`score >= 70`, `age < 18 and member`). Ranges are possible in `match` with guards, but `elif` reads better for them.

            `match` needs Python 3.10 or newer.
        """)),
    ],
    examples=[
        example("A command menu", '''
            command = input("Command: ").strip().lower()
            match command:
                case "start":
                    print("Starting")
                case "stop" | "quit":
                    print("Stopping")
                case _:
                    print("Unknown command")
        ''', "Command: QUIT\nStopping", [
            "Read and tidy a command.",
            "The subject is compared with each case.",
            "Not start...",
            "",
            "...quit matches one of the alternatives.",
            "This block runs; the match is finished.",
            "Not reached.",
            "",
        ], stdin="QUIT\n"),
        example("Numbers and the wildcard", '''
            dice = 6
            match dice:
                case 1:
                    print("Unlucky")
                case 6:
                    print("Roll again!")
                case _:
                    print("Move", dice)
        ''', "Roll again!", [
            "A dice roll.",
            "Compare it...",
            "Not 1.",
            "",
            "6 matches.",
            "",
            "Skipped.",
            "",
        ]),
        example("Guards", '''
            n = -3
            match n:
                case 0:
                    print("zero")
                case x if x < 0:
                    print(x, "is negative")
                case x:
                    print(x, "is positive")
        ''', "-3 is negative", [
            "A negative number.",
            "",
            "Not 0.",
            "",
            "x captures -3; the guard is true.",
            "",
            "Not reached.",
            "",
        ]),
        example("Matching a list's shape", '''
            words = input("Do: ").split()
            match words:
                case ["go", direction]:
                    print("Going", direction)
                case ["take", item]:
                    print("You take the", item)
                case _:
                    print("I don't understand")
        ''', "Do: go north\nGoing north", [
            "Split a command into a list of words.",
            "Match its shape.",
            "Two words, the first is go: direction captures the second.",
            "",
            "Another shape.",
            "",
            "Anything else.",
            "",
        ], stdin="go north\n"),
        example("Capture trap", '''
            LIMIT = 10
            value = 3
            match value:
                case LIMIT:
                    print("Matched, and LIMIT is now", LIMIT)
        ''', "Matched, and LIMIT is now 3", [
            "A constant...",
            "...and a different value.",
            "",
            "A plain name captures: it matches anything...",
            "...and overwrites LIMIT!",
        ]),
    ],
    applications=[
        dict(title="Menus", body="Each option gets its own case; `case _` reports invalid choices."),
        dict(title="Text adventures and bots", body="`[\"go\", direction]` style commands."),
        dict(title="Status codes", body="`case 200:`, `case 404:`, `case 500 | 503:`."),
        dict(title="Data handling", body="Matching the shape of messages and records."),
    ],
    comparison=dict(
        title="elif chain or match?",
        intro="Both pick one branch.",
        columns=["", "`if-elif-else`", "`match-case`"],
        rows=[
            ["Compares", "any conditions", "one subject with patterns"],
            ["Best for", "ranges, mixed rules", "fixed options, shapes"],
            ["Catch-all", "`else:`", "`case _:`"],
            ["Several options", "`x == a or x == b`", "`case a | b:`"],
            ["Python version", "all", "3.10+"],
        ],
    ),
    mistakes=[
        mistake("Matching a variable that captures", '''
            LIMIT = 10
            match n:
                case LIMIT:          # captures, matches everything!
                    print("at limit")
        ''', '''
            LIMIT = 10
            match n:
                case x if x == LIMIT:
                    print("at limit")
        ''', "A plain name in a case always captures; compare with a guard."),
        mistake("Wildcard first", '''
            match choice:
                case _:
                    print("Invalid")
                case "1":
                    print("Start")
        ''', '''
            match choice:
                case "1":
                    print("Start")
                case _:
                    print("Invalid")
        ''', "`case _` matches everything: SyntaxError when other cases follow it."),
        mistake("Using or instead of |", '''
            case "y" or "yes":
        ''', '''
            case "y" | "yes":
        ''', "Patterns use `|` for alternatives."),
        mistake("Forgetting to normalise", '''
            match input("Quit? "):
                case "yes":
                    ...
        ''', '''
            match input("Quit? ").strip().lower():
                case "yes":
                    ...
        ''', "Literal cases are exact: `\"Yes \"` won't match `\"yes\"`."),
    ],
    best=[
        "Use `match` for one value against fixed options or shapes.",
        "Normalise text before matching.",
        "Put `case _:` last, and include it for menus.",
        "Use guards (`case x if ...`) to compare with variables.",
        "Prefer `elif` for numeric ranges.",
    ],
    summary=[
        "`match subject:` tries each `case` in order; the first match wins.",
        "`|` combines alternatives; `_` matches anything.",
        "Guards add a condition: `case x if x > 0:`.",
        "Plain names capture values; they don't compare.",
        "Sequence patterns like `[\"go\", d]` match a list's shape.",
    ],
    quiz=[
        output('''
            x = "b"
            match x:
                case "a":
                    print(1)
                case "b" | "c":
                    print(2)
                case _:
                    print(3)
        ''', ["2", "3", "2\n3"], 0, "\"b\" matches the second case.",
            whys={1: "A specific case matched first.", 2: "Only the first match runs."}, topic="Literal cases"),
        output('''
            n = 7
            match n:
                case 1:
                    print("one")
        ''', ["Nothing is printed", "An error", "one"], 0, "No case matches and there's no wildcard.",
            whys={1: "No match is not an error.", 2: "7 isn't 1."}, topic="The wildcard"),
        output('''
            n = 12
            match n:
                case x if x > 10:
                    print("big", x)
                case x:
                    print("small", x)
        ''', ["big 12", "small 12", "big x"], 0, "x captures 12 and the guard is true.",
            whys={1: "The first case's guard is true.", 2: "x holds the value."}, topic="Guards"),
        output('''
            cmd = "go east".split()
            match cmd:
                case ["go", d]:
                    print("to", d)
                case _:
                    print("?")
        ''', ["to east", "?", "to go"], 0, "A two-word list starting with \"go\".",
            whys={1: "The shape matches.", 2: "d captures the second word."}, topic="Capture names and constants"),
        choice("What does `case limit:` (a plain name) do?", ["Matches anything and stores it in limit", "Compares with the variable limit", "Raises an error", "Matches only None"], 0,
               "Plain names are capture patterns.",
               whys={1: "That's the common trap.", 2: "It's valid.", 3: "None is a separate literal."}, topic="Capture names and constants"),
        error('''
            choice = "1"
            match choice:
                case _:
                    print("anything")
                case "1":
                    print("one")
        ''', 2, "case _ matches everything, so the cases after it could never run; Python reports this line.", raises="SyntaxError", topic="The wildcard"),
        blanks("Complete the code so it prints `weekend`.", '''
            day = "Sun"
            match day:
                case "Sat" ___ "Sun":
                    print("weekend")
                case ___:
                    print("weekday")
        ''', ["|", "_", "or", "else"], ["|", "_"], "| for alternatives, _ for the catch-all.", expect="weekend", topic="Literal cases"),
        match([["case \"a\":", "Matches the text a"], ["case \"a\" | \"b\":", "Matches a or b"], ["case _:", "Matches anything"], ["case x if x > 0:", "Matches positive values"]],
              prompt="Match each case to what it matches.", topic="Capture names and constants"),
        arrange("Arrange the lines so the program prints `Stopping`.", ['cmd = "quit"', "match cmd:", '    case "start":', '        print("Starting")', '    case "stop" | "quit":', '        print("Stopping")'],
                "match, then each case with its block.", expect="Stopping", topic="Literal cases"),
        write("With `light = \"red\"`, use match to print `Stop` for red and `Go` for anything else.", "Stop", '''
            light = "red"
            match light:
                case "red":
                    print("Stop")
                case _:
                    print("Go")
        ''', 'light = "red"\nmatch light:\n    case "red":\n        print("Stop")\n    case _:\n        print("Go")', topic="Literal cases"),
    ],
    tasks=[
        task("easy", "Day type", "With `day = \"Wed\"`, print `Weekend` for Sat or Sun, `Weekday` for Mon to Fri, else `Not a day`:\n\n```\nWeekday\n```",
             requirements=["Use match with `|`."], constraints=MAT, starter='day = "Wed"\n',
             solution='day = "Wed"\nmatch day:\n    case "Sat" | "Sun":\n        print("Weekend")\n    case "Mon" | "Tue" | "Wed" | "Thu" | "Fri":\n        print("Weekday")\n    case _:\n        print("Not a day")', out="Weekday", tests=[T("uses match", HAS_MATCH, True, hidden=True), T("no if", NO_IF_STMT, True, hidden=True)], hints=["case \"Sat\" | \"Sun\":", "case _:"]),
        task("easy", "Dice", "With `roll = 1`, print `Unlucky!` for 1, `Roll again!` for 6, else `Move N`:\n\n```\nUnlucky!\n```",
             requirements=["Use match."], constraints=MAT, starter="roll = 1\n",
             solution='roll = 1\nmatch roll:\n    case 1:\n        print("Unlucky!")\n    case 6:\n        print("Roll again!")\n    case _:\n        print("Move", roll)', out="Unlucky!", tests=[T("uses match", HAS_MATCH, True, hidden=True)], hints=["case 1:", "case _: print(\"Move\", roll)"]),
        task("easy", "Rewrite the elif chain", "Rewrite this elif chain as a match statement:\n\n```\nBonjour\n```",
             requirements=["No if statements."], constraints=MAT, starter='lang = "fr"\nif lang == "en":\n    print("Hello")\nelif lang == "fr":\n    print("Bonjour")\nelif lang == "es":\n    print("Hola")\nelse:\n    print("?")\n',
             solution='lang = "fr"\nmatch lang:\n    case "en":\n        print("Hello")\n    case "fr":\n        print("Bonjour")\n    case "es":\n        print("Hola")\n    case _:\n        print("?")', out="Bonjour", tests=[T("uses match", HAS_MATCH, True, hidden=True), T("no if", NO_IF_STMT, True, hidden=True)], hints=["match lang:", "One case per language."]),
        task("easy", "No catch-all", "With `code = 404`, print `OK` for 200, `Not found` for 404 and `Server error` for 500 or 503. Other codes print nothing. Always print `Done`:\n\n```\nNot found\nDone\n```",
             requirements=["No `case _`."], constraints=MAT, starter="code = 404\n",
             solution='code = 404\nmatch code:\n    case 200:\n        print("OK")\n    case 404:\n        print("Not found")\n    case 500 | 503:\n        print("Server error")\nprint("Done")', out="Not found\nDone", tests=[T("no wildcard", "'case _' in _SOURCE", False, hidden=True), T("uses match", HAS_MATCH, True, hidden=True)], hints=["case 500 | 503:", "Done is outside the match."]),
        task("easy", "Sign with guards", "With `n = 0`, print `zero`, `negative` or `positive` with match, using a literal case and guards:\n\n```\nzero\n```",
             requirements=["Use `case 0`, a guard, and a capture."], constraints=MAT, starter="n = 0\n",
             solution='n = 0\nmatch n:\n    case 0:\n        print("zero")\n    case x if x < 0:\n        print("negative")\n    case x:\n        print("positive")', out="zero", tests=[T("guard", "' if ' in _SOURCE and 'case 0' in _SOURCE", True, hidden=True), T("uses match", HAS_MATCH, True, hidden=True)], hints=["case x if x < 0:", "case x: catches the rest."]),
        task("intermediate", "Command menu", "Ask for a command (any case, spaces allowed) and react: `start` → `Starting`, `stop`/`quit`/`exit` → `Stopping`, empty → `Type a command`, anything else → `Unknown: <command>`:\n\n```\nCommand:  Exit \nStopping\n```",
             requirements=["Normalise before matching."], constraints=MAT + INP, starter="", stdin=" Exit \n",
             solution='cmd = input("Command: ").strip().lower()\nmatch cmd:\n    case "start":\n        print("Starting")\n    case "stop" | "quit" | "exit":\n        print("Stopping")\n    case "":\n        print("Type a command")\n    case _:\n        print("Unknown:", cmd)', out="Command:  Exit\nStopping",
             tests=[T("start", "run_program('START\\n')", "Command: START\nStarting", hidden=True), T("empty", "run_program('\\n')", "Command: \nType a command", hidden=True), T("other", "run_program('jump\\n')", "Command: jump\nUnknown: jump", hidden=True)],
             hints=[".strip().lower()", "case \"\": for empty input."]),
        task("intermediate", "Calculator", "Ask for two numbers and an operator (`+ - * /`). Print the result; for `/` with a zero second number print `Can't divide by zero` (use a guard); for other operators print `Unknown operator`:\n\n```\nFirst: 9\nSecond: 4\nOperator: *\n9.0 * 4.0 = 36.0\n```",
             requirements=["Use match with a guard for division by zero."], constraints=MAT + INP, starter="", stdin="9\n4\n*\n",
             solution='a = float(input("First: "))\nb = float(input("Second: "))\nop = input("Operator: ").strip()\nmatch op:\n    case "+":\n        print(a, "+", b, "=", a + b)\n    case "-":\n        print(a, "-", b, "=", a - b)\n    case "*":\n        print(a, "*", b, "=", a * b)\n    case "/" if b == 0:\n        print("Can\'t divide by zero")\n    case "/":\n        print(a, "/", b, "=", a / b)\n    case _:\n        print("Unknown operator")',
             out="First: 9\nSecond: 4\nOperator: *\n9.0 * 4.0 = 36.0", sample_lines=2,
             tests=[T("divide", "run_program('9\\n4\\n/\\n')", "First: 9\nSecond: 4\nOperator: /\n9.0 / 4.0 = 2.25", hidden=True), T("zero", "run_program('9\\n0\\n/\\n')", "First: 9\nSecond: 0\nOperator: /\nCan't divide by zero", hidden=True), T("bad op", "run_program('1\\n2\\n^\\n')", "First: 1\nSecond: 2\nOperator: ^\nUnknown operator", hidden=True)],
             hints=["case \"/\" if b == 0: before case \"/\":", "case _: for unknown operators."]),
        task("intermediate", "Yes or no", "Ask `Continue?` and accept many answers: `y`, `yes`, `yep`, `sure` mean yes; `n`, `no`, `nope` mean no; anything else is unclear:\n\n```\nContinue? Yep\nContinuing\n```",
             requirements=["Two cases with `|` and a wildcard."], constraints=MAT + INP, starter="", stdin="Yep\n",
             solution='answer = input("Continue? ").strip().lower()\nmatch answer:\n    case "y" | "yes" | "yep" | "sure":\n        print("Continuing")\n    case "n" | "no" | "nope":\n        print("Stopping")\n    case _:\n        print("Please answer yes or no")', out="Continue? Yep\nContinuing",
             tests=[T("no", "run_program('NOPE\\n')", "Continue? NOPE\nStopping", hidden=True), T("unclear", "run_program('maybe\\n')", "Continue? maybe\nPlease answer yes or no", hidden=True)],
             hints=["Lower first.", "case \"y\" | \"yes\" | ...:"]),
        task("intermediate", "Month length", "Ask for a month number and print its days (February has 28). Use `|` to group the months:\n\n```\nMonth: 9\n30 days\n```",
             requirements=["Three groups and a wildcard."], constraints=MAT + INP, starter="", stdin="9\n",
             solution='m = int(input("Month: "))\nmatch m:\n    case 1 | 3 | 5 | 7 | 8 | 10 | 12:\n        print("31 days")\n    case 4 | 6 | 9 | 11:\n        print("30 days")\n    case 2:\n        print("28 days")\n    case _:\n        print("Not a month")', out="Month: 9\n30 days",
             tests=[T("31", "run_program('12\\n')", "Month: 12\n31 days", hidden=True), T("feb", "run_program('2\\n')", "Month: 2\n28 days", hidden=True), T("bad", "run_program('13\\n')", "Month: 13\nNot a month", hidden=True)],
             hints=["case 4 | 6 | 9 | 11:", "case _: Not a month"]),
        task("intermediate", "Grade with guards", "Ask for a score and print A (70+), B (60+), C (50+) or Fail with match and guards only, plus `Invalid` for scores outside 0-100 first:\n\n```\nScore: 61\nB\n```",
             requirements=["One capture with guards per case."], constraints=MAT + INP, starter="", stdin="61\n",
             solution='score = int(input("Score: "))\nmatch score:\n    case s if s < 0 or s > 100:\n        print("Invalid")\n    case s if s >= 70:\n        print("A")\n    case s if s >= 60:\n        print("B")\n    case s if s >= 50:\n        print("C")\n    case _:\n        print("Fail")', out="Score: 61\nB",
             tests=[T("A", "run_program('70\\n')", "Score: 70\nA", hidden=True), T("fail", "run_program('12\\n')", "Score: 12\nFail", hidden=True), T("invalid", "run_program('101\\n')", "Score: 101\nInvalid", hidden=True), T("no if", NO_IF_STMT, True, hidden=True)],
             hints=["case s if s >= 70:", "Invalid first."]),
        task("advanced", "Adventure commands", "Split a command into words and match its shape: `go <dir>` → `You go <dir>`, `take <item>` → `You take the <item>`, `look` → `You see a dark room`, `quit` → `Bye`, anything else → `I don't understand`:\n\n```\n> take lamp\nYou take the lamp\n```",
             requirements=["Use sequence patterns on `.split()`."], constraints=MAT + INP, starter="", stdin="take lamp\n",
             solution='words = input("> ").strip().lower().split()\nmatch words:\n    case ["go", direction]:\n        print("You go", direction)\n    case ["take", item]:\n        print("You take the", item)\n    case ["look"]:\n        print("You see a dark room")\n    case ["quit"]:\n        print("Bye")\n    case _:\n        print("I don\'t understand")',
             out="> take lamp\nYou take the lamp",
             tests=[T("go", "run_program('GO north\\n')", "> GO north\nYou go north", hidden=True), T("look", "run_program('look\\n')", "> look\nYou see a dark room", hidden=True), T("too long", "run_program('go north now\\n')", "> go north now\nI don't understand", hidden=True), T("empty", "run_program('\\n')", "> \nI don't understand", hidden=True)],
             hints=["words = ....split()", "case [\"go\", direction]:"]),
        task("advanced", "Point position", "Ask for x and y (whole numbers) and match the pair `(x, y)` (a tuple) to print `Origin`, `On the x-axis`, `On the y-axis` or `Somewhere else`:\n\n```\nx: 0\ny: 5\nOn the y-axis\n```",
             requirements=["Match a tuple with patterns like `(0, 0)` and `(0, _)`."], constraints=MAT + INP, starter="", stdin="0\n5\n",
             solution='x = int(input("x: "))\ny = int(input("y: "))\nmatch (x, y):\n    case (0, 0):\n        print("Origin")\n    case (_, 0):\n        print("On the x-axis")\n    case (0, _):\n        print("On the y-axis")\n    case _:\n        print("Somewhere else")', out="x: 0\ny: 5\nOn the y-axis", sample_lines=2,
             tests=[T("origin", "run_program('0\\n0\\n')", "x: 0\ny: 0\nOrigin", hidden=True), T("x axis", "run_program('4\\n0\\n')", "x: 4\ny: 0\nOn the x-axis", hidden=True), T("else", "run_program('2\\n3\\n')", "x: 2\ny: 3\nSomewhere else", hidden=True)],
             hints=["match (x, y):", "case (_, 0): any x, y is 0."]),
        task("advanced", "Limit check", "With `LIMIT = 100`, ask for a number and print `At the limit`, `Over the limit` or `Under the limit` using match. Remember a plain `case LIMIT:` would capture, so compare with guards:\n\n```\nNumber: 100\nAt the limit\n```",
             requirements=["Use guards that compare with LIMIT."], constraints=MAT + INP, starter="LIMIT = 100\n", stdin="100\n",
             solution='LIMIT = 100\nn = int(input("Number: "))\nmatch n:\n    case x if x == LIMIT:\n        print("At the limit")\n    case x if x > LIMIT:\n        print("Over the limit")\n    case _:\n        print("Under the limit")', out="Number: 100\nAt the limit",
             tests=[T("over", "run_program('150\\n')", "Number: 150\nOver the limit", hidden=True), T("under", "run_program('7\\n')", "Number: 7\nUnder the limit", hidden=True), T("no capture trap", "'case LIMIT' in _SOURCE", False, hidden=True)],
             hints=["case x if x == LIMIT:", "case _: for the rest."]),
        task("debugging", "Fix: the capture trap", "Every number prints `Jackpot!`. Fix it so only 7 does:\n\n```\nNumber: 3\nTry again\n```",
             requirements=["Keep the LUCKY constant."], constraints=MAT + INP, starter='LUCKY = 7\nn = int(input("Number: "))\nmatch n:\n    case LUCKY:\n        print("Jackpot!")\n    case _:\n        print("Try again")\n', stdin="3\n",
             solution='LUCKY = 7\nn = int(input("Number: "))\nmatch n:\n    case x if x == LUCKY:\n        print("Jackpot!")\n    case _:\n        print("Try again")', out="Number: 3\nTry again",
             tests=[T("7", "run_program('7\\n')", "Number: 7\nJackpot!", hidden=True)], hints=["A plain name captures anything.", "Use a guard: case x if x == LUCKY:"]),
        task("debugging", "Fix: or in a pattern", "This doesn't recognise `n`. Fix the pattern:\n\n```\nAnswer: n\nNo\n```",
             requirements=["Keep the two cases."], constraints=MAT + INP, starter='answer = input("Answer: ")\nmatch answer:\n    case "y" | "yes":\n        print("Yes")\n    case "n" or "no":\n        print("No")\n    case _:\n        print("?")\n', stdin="n\n",
             solution='answer = input("Answer: ")\nmatch answer:\n    case "y" | "yes":\n        print("Yes")\n    case "n" | "no":\n        print("No")\n    case _:\n        print("?")', out="Answer: n\nNo",
             tests=[T("no", "run_program('no\\n')", "Answer: no\nNo", hidden=True)], hints=["Patterns use |.", "case \"n\" | \"no\":"]),
        task("real-world", "Coffee machine", "Show the menu prompt and ask for a choice and a size. Prices: 1 Espresso £2.00, 2 Latte £2.80, 3 Tea £1.60. Size `large` adds £0.50. Print the order or `Invalid choice`:\n\n```\n1) Espresso 2) Latte 3) Tea: 2\nSize (regular/large): large\nLatte (large): £3.30\n```",
             requirements=["Match the choice to set the name and price; a ternary for the size."], constraints=MAT + INP, starter="", stdin="2\nlarge\n",
             solution='choice = input("1) Espresso 2) Latte 3) Tea: ").strip()\nsize = input("Size (regular/large): ").strip().lower()\nextra = 0.5 if size == "large" else 0\nmatch choice:\n    case "1":\n        print(f"Espresso ({size}): £{2.00 + extra:.2f}")\n    case "2":\n        print(f"Latte ({size}): £{2.80 + extra:.2f}")\n    case "3":\n        print(f"Tea ({size}): £{1.60 + extra:.2f}")\n    case _:\n        print("Invalid choice")',
             out="1) Espresso 2) Latte 3) Tea: 2\nSize (regular/large): large\nLatte (large): £3.30", sample_lines=2,
             tests=[T("tea", "run_program('3\\nregular\\n')", "1) Espresso 2) Latte 3) Tea: 3\nSize (regular/large): regular\nTea (regular): £1.60", hidden=True), T("bad", "run_program('9\\nlarge\\n')", "1) Espresso 2) Latte 3) Tea: 9\nSize (regular/large): large\nInvalid choice", hidden=True), T("uses match", HAS_MATCH, True, hidden=True)],
             hints=["extra = 0.5 if size == \"large\" else 0", "One case per drink."]),
    ],
    challenge=challenge("Intermediate", "Unit converter",
        "Ask for a value and a conversion like `km to miles`. Split it and match the shape `[from, \"to\", to]` with specific pairs: km→miles (× 0.621371), miles→km (÷ 0.621371), kg→lb (× 2.20462), lb→kg (÷ 2.20462). Print the result with 2 decimals, or `Can't convert that`:\n\n```\nValue: 10\nConvert: km to miles\n10.0 km = 6.21 miles\n```",
        requirements=["Use sequence patterns."], constraints=MAT + INP, starter="", stdin="10\nkm to miles\n",
        solution='value = float(input("Value: "))\nparts = input("Convert: ").strip().lower().split()\nmatch parts:\n    case ["km", "to", "miles"]:\n        print(f"{value} km = {value * 0.621371:.2f} miles")\n    case ["miles", "to", "km"]:\n        print(f"{value} miles = {value / 0.621371:.2f} km")\n    case ["kg", "to", "lb"]:\n        print(f"{value} kg = {value * 2.20462:.2f} lb")\n    case ["lb", "to", "kg"]:\n        print(f"{value} lb = {value / 2.20462:.2f} kg")\n    case _:\n        print("Can\'t convert that")',
        out="Value: 10\nConvert: km to miles\n10.0 km = 6.21 miles", sample_lines=2,
        tests=[T("lb", "run_program('5\\nLB to KG\\n')", "Value: 5\nConvert: LB to KG\n5.0 lb = 2.27 kg", hidden=True), T("bad", "run_program('5\\nkm to kg\\n')", "Value: 5\nConvert: km to kg\nCan't convert that", hidden=True)],
        hints=["parts = ....split()", "case [\"km\", \"to\", \"miles\"]:"]),
)

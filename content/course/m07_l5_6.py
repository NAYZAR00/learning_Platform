"""Module 07, lessons 5-6: continue and pass."""
from lib import *

CON = ["Use what you know so far plus `continue`.",
       "Spelling, spaces and capital letters in the output must match exactly."]
PAS = ["Use what you know so far plus `pass`.",
       "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]
HAS_CONTINUE = "_has('Continue')"
HAS_PASS = "_has('Pass')"
NO_PASS = "not _has('Pass')"

L5 = lesson(
    title="continue",
    minutes=35,
    objectives=[
        "Skip the rest of one iteration with `continue`.",
        "Filter out unwanted items at the top of a loop body.",
        "Use `continue` safely in `while` loops.",
        "Tell `continue` and `break` apart.",
        "Choose between `continue` and an `if-else`.",
    ],
    intro=P("""
        `break` abandons the whole loop. Often you only want to skip **one** item: a blank line in a file, an invalid score, a word that's too short. The loop should carry on with the next one.

        That's what `continue` does.
    """),
    definition=P("""
        **`continue`** ends the **current iteration** straight away and jumps back to the top of the loop for the next one. In a `for` loop that means the next item; in a `while` loop the condition is checked again.

        ```
        for item in items:
            if unwanted:
                continue
            handle item     # skipped for unwanted items
        ```
    """),
    why=P("""
        - **Filtering**: ignore blanks, invalid values or items that don't match.
        - **Flatter code**: deal with the special case first, then write the main work without extra indentation.
        - **Input loops**: say "try again" and go round once more.
    """),
    how=P("""
        When Python meets `continue`, it skips every remaining line of the body for this iteration. Nothing after the loop is affected and the loop doesn't end.

        In a **`while` loop**, make sure the variable that moves the loop on is updated **before** `continue`, or the same iteration repeats forever:

        ```
        n = 0
        while n < 5:
            n += 1          # update first
            if n == 3:
                continue
            print(n)        # 1 2 4 5
        ```
    """),
    syntax=dict(
        code=D('''
            for n in [4, -2, 7, -5, 1]:
                if n < 0:
                    continue
                print(n)
        '''),
        notes=[
            "`continue` sits inside an `if`.",
            "It skips the print for negative numbers.",
            "The loop goes on to the next item.",
            "Prints 4, 7 and 1.",
        ],
    ),
    explanation=[
        dict(heading="Skipping an iteration", body=P("""
            | n | n < 0? | what happens |
            |---|---|---|
            | 4 | no | printed |
            | -2 | yes | continue: skip |
            | 7 | no | printed |
            | -5 | yes | continue: skip |
            | 1 | no | printed |
        """)),
        dict(heading="Filtering", body=P("""
            Put the "ignore this" tests at the top of the body, each with `continue`. Everything below them only sees good items:

            ```
            for line in lines:
                if line == "":
                    continue
                if line.startswith("#"):
                    continue
                print(line)
            ```
        """)),
        dict(heading="continue in while loops", body=P("""
            Because `continue` jumps straight to the condition, any update written **after** it is skipped. Update first, or you'll create an infinite loop:

            ```
            i = 0
            while i < 5:
                if i == 2:
                    continue    # i stays 2 forever!
                i += 1
            ```
        """)),
        dict(heading="continue versus if-else", body=P("""
            These do the same thing:

            ```
            for n in numbers:          for n in numbers:
                if n < 0:                  if n >= 0:
                    continue                   print(n)
                print(n)
            ```

            For one short action, the `if` version is simpler. `continue` pays off when the main work is several lines long or there are several things to skip.
        """)),
        dict(heading="continue or break?", body=P("""
            | | `continue` | `break` |
            |---|---|---|
            | Ends | this iteration | the whole loop |
            | Next | the next item / condition check | the line after the loop |
            | Typical use | skip bad items | stop once found |
        """)),
    ],
    examples=[
        example("Skip negatives", '''
            for n in [4, -2, 7, -5, 1]:
                if n < 0:
                    continue
                print(n)
        ''', "4\n7\n1", [
            "Each number.",
            "Unwanted?",
            "Skip to the next number.",
            "Only for non-negative numbers.",
        ]),
        example("Skip vowels", '''
            result = ""
            for ch in "education":
                if ch in "aeiou":
                    continue
                result += ch
            print(result)
        ''', "dctn", [
            "Build a new string.",
            "Each letter.",
            "A vowel?",
            "Skip it.",
            "Keep consonants.",
            "The result.",
        ]),
        example("Updating before continue", '''
            n = 0
            while n < 5:
                n += 1
                if n == 3:
                    continue
                print(n)
        ''', "1\n2\n4\n5", [
            "Start.",
            "Condition.",
            "Update first...",
            "...so skipping 3 is safe.",
            "",
            "3 is never printed.",
        ]),
        example("Total of valid entries", '''
            total = 0
            for text in input("Scores: ").split():
                if not text.isdigit():
                    print("Ignoring", text)
                    continue
                total += int(text)
            print("Total:", total)
        ''', "Scores: 10 x 25 abs 5\nIgnoring x\nIgnoring abs\nTotal: 40", [
            "The total.",
            "Each typed word.",
            "Not a number?",
            "Report it...",
            "...and skip it.",
            "Only digits reach here.",
            "10 + 25 + 5.",
        ], stdin="10 x 25 abs 5\n"),
        example("continue versus break", '''
            for n in range(1, 8):
                if n == 3:
                    continue
                if n == 6:
                    break
                print(n)
        ''', "1\n2\n4\n5", [
            "1 to 7.",
            "3 is skipped...",
            "",
            "...but at 6 the loop ends.",
            "",
            "1, 2, 4, 5.",
        ]),
    ],
    applications=[
        dict(title="Cleaning data", body="Skip blank or broken rows."),
        dict(title="Config files", body="Ignore comment lines starting with #."),
        dict(title="Marking", body="Leave out absent students from an average."),
        dict(title="Search filters", body="Skip products that are out of stock."),
    ],
    comparison=dict(
        title="Loop control at a glance",
        intro="What happens to the rest of the loop.",
        columns=["Statement", "Rest of this iteration", "Later iterations"],
        rows=[
            ["(nothing)", "runs", "run"],
            ["`continue`", "skipped", "run"],
            ["`break`", "skipped", "skipped"],
        ],
    ),
    mistakes=[
        mistake("Update after continue in a while loop", '''
            i = 0
            while i < 5:
                if i == 2:
                    continue
                print(i)
                i += 1
        ''', '''
            i = 0
            while i < 5:
                i += 1
                if i == 2:
                    continue
                print(i)
        ''', "The update is skipped, so the loop repeats forever."),
        mistake("Using break when you meant continue", '''
            for n in [3, -1, 4]:
                if n < 0:
                    break      # stops at -1, 4 is lost
                print(n)
        ''', '''
            for n in [3, -1, 4]:
                if n < 0:
                    continue
                print(n)
        ''', "break ends the loop; continue skips one item."),
        mistake("continue at the end of the body", '''
            for n in numbers:
                print(n)
                continue
        ''', '''
            for n in numbers:
                print(n)
        ''', "A continue at the end does nothing; remove it."),
        mistake("continue outside a loop", '''
            if n < 0:
                continue
        ''', '''
            for n in numbers:
                if n < 0:
                    continue
        ''', "continue only works inside a loop: SyntaxError."),
    ],
    best=[
        "Put skip tests at the top of the body.",
        "Update while-loop variables before any continue.",
        "Use a simple if for one short action.",
        "Use continue to avoid deep nesting.",
        "Name what you skip in a comment if it isn't obvious.",
    ],
    summary=[
        "`continue` skips the rest of the current iteration.",
        "The loop carries on with the next item or condition check.",
        "It's mostly used to filter out unwanted items.",
        "In while loops, update before continue.",
        "`break` ends the loop; `continue` skips one round.",
    ],
    quiz=[
        output('''
            for n in range(1, 6):
                if n % 2 == 0:
                    continue
                print(n)
        ''', ["1\n3\n5", "2\n4", "1"], 0, "Even numbers are skipped.",
            whys={1: "Even numbers are the ones skipped.", 2: "continue doesn't end the loop."}, topic="Skipping an iteration"),
        output('''
            count = 0
            for ch in "a b c":
                if ch == " ":
                    continue
                count += 1
            print(count)
        ''', ["3", "5", "2"], 0, "The two spaces are skipped.",
            whys={1: "Spaces aren't counted.", 2: "There are three letters."}, topic="Filtering"),
        output('''
            n = 0
            total = 0
            while n < 4:
                n += 1
                if n == 2:
                    continue
                total += n
            print(total)
        ''', ["8", "10", "6"], 0, "1 + 3 + 4; 2 is skipped.",
            whys={1: "2 isn't added.", 2: "4 is added."}, topic="continue in while loops"),
        output('''
            for w in ["hi", "", "yo"]:
                if not w:
                    continue
                print(w.upper())
        ''', ["HI\nYO", "HI", "HI\n\nYO"], 0, "The empty string is falsy and skipped.",
            whys={1: "continue doesn't stop the loop.", 2: "The empty string is never printed."}, topic="Filtering"),
        choice("What's the difference between `continue` and `break`?", ["continue skips one iteration; break ends the loop", "break skips one iteration; continue ends the loop", "They are the same", "continue restarts the loop from the first item"], 0,
               "continue moves on; break leaves.",
               whys={1: "That's the wrong way round.", 2: "They behave differently.", 3: "It goes to the next item, not the first."}, topic="continue or break?"),
        error('''
            n = -3
            if n < 0:
                continue
            print(n)
        ''', 2, "continue must be inside a loop.", raises="SyntaxError", topic="Skipping an iteration"),
        blanks("Complete the loop so it prints only words longer than 2 letters.", '''
            for word in ["a", "tree", "is", "green"]:
                if len(word) <= 2:
                    ___
                print(word)
        ''', ["continue", "break", "pass", "return"], ["continue"], "Skip short words and keep going.", expect="tree\ngreen", topic="Filtering"),
        match([["continue", "Skips to the next iteration"], ["break", "Ends the loop"], ["Update before continue", "Avoids an infinite while loop"], ["Skip tests at the top", "Keeps the main work unindented"]],
              prompt="Match each idea to its effect.", topic="continue versus if-else"),
        arrange("Arrange the lines so the program prints 1, 2, 4.", ["for n in [1, 2, 3, 4]:", "    if n == 3:", "        continue", "    print(n)"],
                "Loop, test, skip, print.", expect="1\n2\n4", topic="Skipping an iteration"),
        write("Loop over 1 to 10 and print only the numbers that are not multiples of 3, using continue.", "1\n2\n4\n5\n7\n8\n10", '''
            for n in range(1, 11):
                if n % 3 == 0:
                    continue
                print(n)
        ''', "for n in range(1, 11):\n    if n % 3 == 0:\n        continue\n    print(n)", topic="Skipping an iteration"),
    ],
    tasks=[
        task("easy", "Skip the blanks", "Print every name, skipping empty strings, using continue:\n\n```\nAna\nBen\nCy\n```",
             requirements=["Use continue."], constraints=CON, starter='names = ["Ana", "", "Ben", "", "Cy"]\n',
             solution='names = ["Ana", "", "Ben", "", "Cy"]\nfor name in names:\n    if name == "":\n        continue\n    print(name)', out="Ana\nBen\nCy", tests=[T("continue", HAS_CONTINUE, True, hidden=True)], hints=["if name == \"\":", "continue"]),
        task("easy", "Odd only", "Print the odd numbers from 1 to 10 by skipping the even ones with continue:\n\n```\n1\n3\n5\n7\n9\n```",
             requirements=["Use range(1, 11) and continue."], constraints=CON, starter="",
             solution="for n in range(1, 11):\n    if n % 2 == 0:\n        continue\n    print(n)", out="1\n3\n5\n7\n9", tests=[T("continue", HAS_CONTINUE, True, hidden=True)], hints=["n % 2 == 0 is even.", "continue skips it."]),
        task("easy", "No vowels", "Print `word` without its vowels, using continue:\n\n```\nprgrmmng\n```",
             requirements=["Use continue."], constraints=CON, starter='word = "programming"\n',
             solution='word = "programming"\nresult = ""\nfor ch in word:\n    if ch in "aeiou":\n        continue\n    result += ch\nprint(result)', out="prgrmmng", tests=[T("continue", HAS_CONTINUE, True, hidden=True)], hints=["Build result.", "Skip vowels."]),
        task("easy", "Positive total", "Add up only the positive numbers, using continue:\n\n```\nTotal: 15\n```",
             requirements=["Use continue."], constraints=CON, starter="numbers = [4, -3, 6, -1, 5]\n",
             solution='numbers = [4, -3, 6, -1, 5]\ntotal = 0\nfor n in numbers:\n    if n < 0:\n        continue\n    total += n\nprint("Total:", total)', out="Total: 15", tests=[T("continue", HAS_CONTINUE, True, hidden=True)], hints=["Skip negatives.", "total += n"]),
        task("easy", "Skip number 13", "Print room numbers 10 to 15, skipping 13:\n\n```\nRoom 10\nRoom 11\nRoom 12\nRoom 14\nRoom 15\n```",
             requirements=["Use continue."], constraints=CON, starter="",
             solution='for room in range(10, 16):\n    if room == 13:\n        continue\n    print("Room", room)', out="Room 10\nRoom 11\nRoom 12\nRoom 14\nRoom 15", tests=[T("continue", HAS_CONTINUE, True, hidden=True)], hints=["range(10, 16)", "Skip 13."]),
        task("intermediate", "Valid scores", "Ask for scores separated by spaces. Skip anything that isn't a whole number from 0 to 100 (say `Skipping X`), then print the average of the rest with 1 decimal:\n\n```\nScores: 80 abc 120 60\nSkipping abc\nSkipping 120\nAverage: 70.0\n```",
             requirements=["Use continue. Assume at least one valid score."], constraints=CON + INP, starter="", stdin="80 abc 120 60\n",
             solution='count = 0\ntotal = 0\nfor text in input("Scores: ").split():\n    if not text.isdigit() or int(text) > 100:\n        print("Skipping", text)\n        continue\n    count += 1\n    total += int(text)\nprint(f"Average: {total / count:.1f}")', out="Scores: 80 abc 120 60\nSkipping abc\nSkipping 120\nAverage: 70.0",
             tests=[T("all good", "run_program('100 0 50\\n')", "Scores: 100 0 50\nAverage: 50.0", hidden=True), T("continue", HAS_CONTINUE, True, hidden=True)], hints=["Check digits, then range.", "Count only valid ones."]),
        task("intermediate", "Ignore comments", "Process lines of a settings text. Skip blank lines and lines starting with `#`; print the others with their line number (from 1):\n\n```\n2: volume=7\n4: theme=dark\n```",
             requirements=["Use range(len()) and continue."], constraints=CON, starter='LINES = ["# settings", "volume=7", "", "theme=dark", "# end"]\n',
             solution='LINES = ["# settings", "volume=7", "", "theme=dark", "# end"]\nfor i in range(len(LINES)):\n    line = LINES[i]\n    if line == "" or line.startswith("#"):\n        continue\n    print(f"{i + 1}: {line}")', out="2: volume=7\n4: theme=dark", tests=[T("continue", HAS_CONTINUE, True, hidden=True)], hints=["Test blank or #.", "Line numbers are i + 1."]),
        task("intermediate", "Long words", "Ask for a sentence and print the words with at least 4 letters in capitals, counting them:\n\n```\nSentence: the cat ate a large fish\nLARGE\nFISH\n2 long words\n```",
             requirements=["Use continue."], constraints=CON + INP, starter="", stdin="the cat ate a large fish\n",
             solution='count = 0\nfor word in input("Sentence: ").split():\n    if len(word) < 4:\n        continue\n    print(word.upper())\n    count += 1\nprint(count, "long words")', out="Sentence: the cat ate a large fish\nLARGE\nFISH\n2 long words",
             tests=[T("none", "run_program('a b c\\n')", "Sentence: a b c\n0 long words", hidden=True)], hints=["Skip words under 4 letters.", "Count after printing."]),
        task("intermediate", "while with continue", "Use a while loop from 1 to 12 that prints numbers but skips multiples of 4 with continue (update first!):\n\n```\n1\n2\n3\n5\n6\n7\n9\n10\n11\n```",
             requirements=["Use while and continue."], constraints=CON, starter="",
             solution="n = 0\nwhile n < 12:\n    n += 1\n    if n % 4 == 0:\n        continue\n    print(n)", out="1\n2\n3\n5\n6\n7\n9\n10\n11", tests=[T("while", "_has('While')", True, hidden=True), T("continue", HAS_CONTINUE, True, hidden=True)], hints=["Update n before the test.", "n % 4 == 0"]),
        task("intermediate", "In-stock products", "Print each product that is in stock with its price, skipping out-of-stock items, then the number shown:\n\n```\nPen: £1.20\nRuler: £0.80\nShown: 2\n```",
             requirements=["Use continue."], constraints=CON, starter='PRODUCTS = ["Pen", "Pad", "Ruler", "Ink"]\nPRICES = [1.20, 3.50, 0.80, 4.00]\nSTOCK = [12, 0, 5, 0]\n',
             solution='PRODUCTS = ["Pen", "Pad", "Ruler", "Ink"]\nPRICES = [1.20, 3.50, 0.80, 4.00]\nSTOCK = [12, 0, 5, 0]\nshown = 0\nfor i in range(len(PRODUCTS)):\n    if STOCK[i] == 0:\n        continue\n    print(f"{PRODUCTS[i]}: £{PRICES[i]:.2f}")\n    shown += 1\nprint("Shown:", shown)', out="Pen: £1.20\nRuler: £0.80\nShown: 2", tests=[T("continue", HAS_CONTINUE, True, hidden=True)], hints=["Loop over indexes.", "Skip STOCK[i] == 0."]),
        task("advanced", "Clean the phone number", "Ask for a phone number and keep only its digits (skip spaces, dashes and brackets). Print it, and `Valid` if it has 11 digits, else `Invalid`:\n\n```\nPhone: (0161) 496-0000\n01614960000\nValid\n```",
             requirements=["Use continue."], constraints=CON + INP, starter="", stdin="(0161) 496-0000\n",
             solution='phone = input("Phone: ")\ndigits = ""\nfor ch in phone:\n    if not ch.isdigit():\n        continue\n    digits += ch\nprint(digits)\nif len(digits) == 11:\n    print("Valid")\nelse:\n    print("Invalid")', out="Phone: (0161) 496-0000\n01614960000\nValid",
             tests=[T("short", "run_program('123-45\\n')", "Phone: 123-45\n12345\nInvalid", hidden=True), T("continue", HAS_CONTINUE, True, hidden=True)], hints=["Skip non-digits.", "len(digits) == 11"]),
        task("advanced", "Expense report", "Read expenses as `category:amount` until `done`. Skip lines without a colon (`Bad line`), and skip the `personal` category silently. Print the business total:\n\n```\nExpense: travel:30\nExpense: personal:12\nExpense: oops\nBad line\nExpense: food:8.50\nExpense: done\nBusiness total: £38.50\n```",
             requirements=["Use while True, break and continue."], constraints=CON + INP, starter="", stdin="travel:30\npersonal:12\noops\nfood:8.50\ndone\n",
             solution='total = 0\nwhile True:\n    line = input("Expense: ")\n    if line == "done":\n        break\n    if ":" not in line:\n        print("Bad line")\n        continue\n    category, amount = line.split(":")\n    if category == "personal":\n        continue\n    total += float(amount)\nprint(f"Business total: £{total:.2f}")',
             out="Expense: travel:30\nExpense: personal:12\nExpense: oops\nBad line\nExpense: food:8.50\nExpense: done\nBusiness total: £38.50", sample_lines=2,
             tests=[T("empty", "run_program('done\\n')", "Expense: done\nBusiness total: £0.00", hidden=True), T("continue", HAS_CONTINUE, True, hidden=True)],
             hints=["break on done first.", "category, amount = line.split(\":\")"]),
        task("advanced", "Primes in a range", "Print the prime numbers from 2 up to the number given. Skip even numbers above 2 straight away with continue:\n\n```\nUp to: 20\n2 3 5 7 11 13 17 19\n```",
             requirements=["Use continue; collect the primes in a string."], constraints=CON + INP, starter="", stdin="20\n",
             solution='limit = int(input("Up to: "))\nprimes = ""\nfor n in range(2, limit + 1):\n    if n > 2 and n % 2 == 0:\n        continue\n    prime = True\n    d = 3\n    while d * d <= n:\n        if n % d == 0:\n            prime = False\n        d += 2\n    if prime:\n        primes += str(n) + " "\nprint(primes.strip())', out="Up to: 20\n2 3 5 7 11 13 17 19",
             tests=[T("small", "run_program('2\\n')", "Up to: 2\n2", hidden=True), T("thirty", "run_program('30\\n')", "Up to: 30\n2 3 5 7 11 13 17 19 23 29", hidden=True), T("continue", HAS_CONTINUE, True, hidden=True)],
             hints=["Skip even numbers above 2.", "Try odd divisors with a while."]),
        task("debugging", "Fix: break instead of continue", "This should print every word except `skip`, but stops early. Fix it:\n\n```\nred\ngreen\nblue\n```",
             requirements=["Keep the if."], constraints=CON, starter='for word in ["red", "skip", "green", "blue"]:\n    if word == "skip":\n        break\n    print(word)\n',
             solution='for word in ["red", "skip", "green", "blue"]:\n    if word == "skip":\n        continue\n    print(word)', out="red\ngreen\nblue", tests=[T("continue", HAS_CONTINUE, True, hidden=True)], hints=["break ends the loop.", "Use continue."]),
        task("debugging", "Fix: the frozen loop", "This loop never ends. Fix it so it prints 1, 2, 4, 5:\n\n```\n1\n2\n4\n5\n```",
             requirements=["Keep while and continue."], constraints=CON, starter="n = 1\nwhile n <= 5:\n    if n == 3:\n        continue\n    print(n)\n    n += 1\n",
             solution="n = 0\nwhile n < 5:\n    n += 1\n    if n == 3:\n        continue\n    print(n)", out="1\n2\n4\n5", tests=[T("continue", HAS_CONTINUE, True, hidden=True)], hints=["n never gets past 3.", "Update before continue."]),
        task("real-world", "Attendance average", "Each mark is a number or `A` for absent. Skip absences and print how many were present and their average (1 decimal):\n\n```\nMarks: 72 A 85 A 64\nPresent: 3\nAverage: 73.7\n```\n\nIf everyone was absent, print `Present: 0` and `No marks`.",
             requirements=["Use continue."], constraints=CON + INP, starter="", stdin="72 A 85 A 64\n",
             solution='present = 0\ntotal = 0\nfor mark in input("Marks: ").split():\n    if mark.upper() == "A":\n        continue\n    present += 1\n    total += int(mark)\nprint("Present:", present)\nif present:\n    print(f"Average: {total / present:.1f}")\nelse:\n    print("No marks")', out="Marks: 72 A 85 A 64\nPresent: 3\nAverage: 73.7",
             tests=[T("all absent", "run_program('A a\\n')", "Marks: A a\nPresent: 0\nNo marks", hidden=True), T("continue", HAS_CONTINUE, True, hidden=True)], hints=["Skip A (any case).", "Guard the division."]),
    ],
    challenge=challenge("Intermediate", "Hidden message",
        "Ask for text and print only the capital letters, which spell a hidden message. Skip everything else with continue:\n\n```\nText: Please Yell Today, Have Our Note\nPYTHON\n```",
        requirements=["Use continue."], constraints=CON + INP, starter="", stdin="Please Yell Today, Have Our Note\n",
        solution='text = input("Text: ")\nmessage = ""\nfor ch in text:\n    if not ch.isupper():\n        continue\n    message += ch\nprint(message)', out="Text: Please Yell Today, Have Our Note\nPYTHON",
        tests=[T("other", "run_program('Hello Is\\n')", "Text: Hello Is\nHI", hidden=True), T("continue", HAS_CONTINUE, True, hidden=True)],
        hints=["ch.isupper()", "Skip the rest."]),
)

L6 = lesson(
    title="pass",
    minutes=30,
    objectives=[
        "Use `pass` where Python needs a statement but nothing should happen.",
        "Write placeholders while planning a program.",
        "Fix `IndentationError: expected an indented block` with `pass`.",
        "Tell `pass`, `continue` and `break` apart.",
        "Know when to remove a `pass`.",
    ],
    intro=P("""
        Python needs every block (after `if`, `else`, `for`, `while`, `match`...) to contain at least one statement. A comment alone doesn't count.

        Sometimes you genuinely want an empty block: a branch where nothing should happen, or a part of the program you'll write later. `pass` is the statement that does nothing.
    """),
    definition=P("""
        **`pass`** is a statement with no effect. It fills a place where Python's syntax requires a statement:

        ```
        if score > 100:
            pass        # TODO: handle bonus scores later
        ```

        When Python runs it, nothing happens and the program moves on to the next line.
    """),
    why=P("""
        - **Planning**: sketch the structure first, fill in the blocks later.
        - **Doing nothing on purpose**: an explicit "no action" branch makes the intent clear.
        - **Avoiding errors**: an empty block is an `IndentationError`.
        - **Later modules**: empty functions and classes use `pass` too.
    """),
    how=P("""
        `pass` is not a loop-control statement. Inside a loop, it does **not** skip anything: the lines after it in the same block still run.

        ```
        for n in [1, 2, 3]:
            if n == 2:
                pass        # nothing happens...
            print(n)        # ...so 2 is still printed
        ```

        Compare `continue`, which would skip the print.
    """),
    syntax=dict(
        code=D('''
            for n in [3, 0, 5]:
                if n == 0:
                    pass            # zero: nothing to do
                else:
                    print(10 // n)
        '''),
        notes=[
            "`pass` fills the block so it isn't empty.",
            "A comment explains why nothing happens.",
            "Lines after the if-else still run as usual.",
            "Prints 3 and 2.",
        ],
    ),
    explanation=[
        dict(heading="An empty block", body=P("""
            ```
            if ready:
            print("Go")
            ```

            raises `IndentationError: expected an indented block`. Even a comment doesn't fix it:

            ```
            if ready:
                # later
            print("Go")       # still an error
            ```

            Adding `pass` (with the comment if you like) makes it valid.
        """)),
        dict(heading="Placeholders", body=P("""
            While planning, write the structure with `pass` and run it to check the syntax:

            ```
            choice = input("1) Play 2) Quit: ")
            if choice == "1":
                pass   # TODO: the game
            elif choice == "2":
                print("Bye")
            ```

            Search for `pass` before you finish so no placeholder is left behind.
        """)),
        dict(heading="Doing nothing on purpose", body=P("""
            Sometimes "do nothing" is the correct behaviour for one case. A visible `pass` with a comment tells readers you didn't forget that case:

            ```
            match key:
                case "up":
                    y -= 1
                case "down":
                    y += 1
                case _:
                    pass    # other keys are ignored
            ```
        """)),
        dict(heading="pass, continue and break", body=P("""
            | Statement | Effect in a loop |
            |---|---|
            | `pass` | nothing; the next line runs |
            | `continue` | skips the rest of this iteration |
            | `break` | ends the loop |
        """)),
        dict(heading="When to remove pass", body=P("""
            `pass` is only needed when the block would otherwise be empty. Once a block has real code, delete the `pass`. And an `if` whose only content is `pass` with no `else` can usually be removed, or its condition inverted:

            ```
            if n > 0:              if n <= 0:
                pass        =>         print("Not positive")
            else:
                print("Not positive")
            ```
        """)),
    ],
    examples=[
        example("Nothing for zero", '''
            for n in [3, 0, 5]:
                if n == 0:
                    pass
                else:
                    print(10 // n)
        ''', "3\n2", [
            "Each number.",
            "Zero?",
            "Do nothing.",
            "",
            "Safe to divide.",
        ]),
        example("pass doesn't skip", '''
            for n in [1, 2, 3]:
                if n == 2:
                    pass
                print(n)
        ''', "1\n2\n3", [
            "Each number.",
            "When n is 2...",
            "...nothing happens...",
            "...and 2 is still printed.",
        ]),
        example("A planned menu", '''
            choice = input("1) Play 2) Quit: ")
            if choice == "1":
                pass
            elif choice == "2":
                print("Bye")
            print("Menu done")
        ''', "1) Play 2) Quit: 1\nMenu done", [
            "Read a choice.",
            "Option 1...",
            "...isn't written yet.",
            "Option 2.",
            "",
            "Runs either way.",
        ], stdin="1\n"),
        example("Ignoring other keys", '''
            y = 5
            for key in ["up", "x", "up", "down"]:
                match key:
                    case "up":
                        y -= 1
                    case "down":
                        y += 1
                    case _:
                        pass
            print("y =", y)
        ''', "y = 4", [
            "A position.",
            "Some key presses.",
            "Check each key.",
            "",
            "Up moves up.",
            "",
            "Down moves down.",
            "Any other key...",
            "...is ignored on purpose.",
            "5 - 1 - 1 + 1.",
        ]),
        example("pass versus continue", '''
            for word in ["a", "bb", "ccc"]:
                if len(word) == 2:
                    continue
                print(word)
        ''', "a\nccc", [
            "Each word.",
            "Two letters?",
            "continue skips the print; pass wouldn't.",
            "a and ccc.",
        ]),
    ],
    applications=[
        dict(title="Planning", body="Write the program's skeleton first and fill it in later."),
        dict(title="Key handling", body="Ignore keys a game doesn't use."),
        dict(title="Edge cases", body="Show deliberately that one case needs no action."),
        dict(title="Later in the course", body="Empty functions and classes while designing."),
    ],
    comparison=dict(
        title="Three statements that look similar",
        intro="Inside `for n in [1, 2, 3]:` with `if n == 2:` followed by `print(n)`.",
        columns=["In the if", "Output", "Why"],
        rows=[
            ["`pass`", "1 2 3", "nothing happens"],
            ["`continue`", "1 3", "skips the print for 2"],
            ["`break`", "1", "ends the loop at 2"],
        ],
    ),
    mistakes=[
        mistake("A comment as the only content", '''
            if ready:
                # TODO
            print("next")
        ''', '''
            if ready:
                pass  # TODO
            print("next")
        ''', "Comments aren't statements: IndentationError."),
        mistake("Expecting pass to skip", '''
            for n in numbers:
                if n < 0:
                    pass
                total += n     # negatives still added
        ''', '''
            for n in numbers:
                if n < 0:
                    continue
                total += n
        ''', "pass does nothing; use continue to skip."),
        mistake("Leaving placeholders behind", '''
            if choice == "save":
                pass   # TODO
        ''', '''
            if choice == "save":
                print("Saved")
        ''', "Finished programs shouldn't contain TODO passes."),
        mistake("pass next to real code", '''
            if n > 0:
                pass
                print(n)
        ''', '''
            if n > 0:
                print(n)
        ''', "pass is only needed in an otherwise empty block."),
    ],
    best=[
        "Use `pass` only where a block would be empty.",
        "Add a comment saying why nothing happens.",
        "Replace every TODO pass before you finish.",
        "Use `continue`, not `pass`, to skip loop work.",
        "Invert a condition instead of an `if ...: pass` with an else.",
    ],
    summary=[
        "`pass` is a statement that does nothing.",
        "It fills blocks that must not be empty.",
        "A comment alone is not enough.",
        "In a loop, `pass` doesn't skip anything.",
        "Use it for placeholders and deliberate no-ops.",
    ],
    quiz=[
        output('''
            for n in [1, 2, 3]:
                if n == 2:
                    pass
                print(n)
        ''', ["1\n2\n3", "1\n3", "1"], 0, "pass does nothing, so every number prints.",
            whys={1: "That would need continue.", 2: "That would need break."}, topic="pass, continue and break"),
        output('''
            x = 5
            if x > 3:
                pass
            else:
                x = 0
            print(x)
        ''', ["5", "0", "Nothing is printed"], 0, "The if branch runs and does nothing; x stays 5.",
            whys={1: "The else doesn't run.", 2: "print is outside the if."}, topic="Doing nothing on purpose"),
        output('''
            total = 0
            for n in [4, -1, 3]:
                if n < 0:
                    pass
                total += n
            print(total)
        ''', ["6", "7", "3"], 0, "pass doesn't skip, so -1 is added too.",
            whys={1: "-1 is still added.", 2: "4 and 3 are added as well."}, topic="pass, continue and break"),
        output('''
            for ch in "ab":
                pass
            print(ch)
        ''', ["b", "a", "An error"], 0, "The loop runs twice doing nothing; ch ends as the last character.",
            whys={1: "ch takes both values.", 2: "A loop body of pass is valid."}, topic="An empty block"),
        choice("Why does an empty `if` block need `pass`?", ["Every block must contain at least one statement", "pass makes the if run faster", "pass stops the program", "Comments are not allowed in blocks"], 0,
               "Python's syntax requires a statement in every block.",
               whys={1: "It has no effect on speed.", 2: "It does nothing.", 3: "Comments are allowed, but don't count as statements."}, topic="An empty block"),
        error('''
            ready = True
            if ready:
                # nothing yet
            print("done")
        ''', 3, "The if block has only a comment, so Python finds no indented statement.", raises="IndentationError", topic="An empty block"),
        blanks("Fill the empty branch so the program runs and prints `checked`.", '''
            n = 0
            if n == 0:
                ___
            else:
                print(10 / n)
            print("checked")
        ''', ["pass", "continue", "break", "#"], ["pass"], "Outside a loop, only pass can fill the block.", expect="checked", topic="Placeholders"),
        match([["pass", "Does nothing"], ["continue", "Skips to the next iteration"], ["break", "Ends the loop"], ["# comment", "Ignored, not a statement"]],
              prompt="Match each piece to what it does.", topic="pass, continue and break"),
        arrange("Arrange the lines so the program runs and prints `end`.", ["n = 3", "if n > 5:", "    pass", 'print("end")'],
                "The if holds pass; the print runs after.", expect="end", topic="Placeholders"),
        write("Write a for loop over `range(3)` whose body is just `pass`, then print `loop done`.", "loop done", '''
            for i in range(3):
                pass
            print("loop done")
        ''', 'for i in range(3):\n    pass\nprint("loop done")', topic="An empty block"),
    ],
    tasks=[
        task("easy", "Fill the gap", "This program has an empty `if` block and won't run. Make it run using `pass` (keep the comment):\n\n```\nChecked\n```",
             requirements=["Use pass."], constraints=PAS, starter='temperature = 21\nif temperature > 30:\n    # heat warning comes later\nprint("Checked")\n',
             solution='temperature = 21\nif temperature > 30:\n    pass  # heat warning comes later\nprint("Checked")', out="Checked", tests=[T("pass", HAS_PASS, True, hidden=True)], hints=["A comment isn't a statement.", "Add pass."]),
        task("easy", "Empty loop", "Write a loop over `range(5)` whose body is `pass`, then print the loop variable's final value:\n\n```\nLast i: 4\n```",
             requirements=["The loop body is only pass."], constraints=PAS, starter="",
             solution='for i in range(5):\n    pass\nprint("Last i:", i)', out="Last i: 4", tests=[T("pass", HAS_PASS, True, hidden=True)], hints=["for i in range(5):", "i keeps its last value."]),
        task("easy", "Ignore zero", "Print 100 divided by each number with `//`, doing nothing for 0 (use `pass` in that branch):\n\n```\n25\n10\n50\n```",
             requirements=["Use if-else with pass."], constraints=PAS, starter="numbers = [4, 0, 10, 2]\n",
             solution="numbers = [4, 0, 10, 2]\nfor n in numbers:\n    if n == 0:\n        pass\n    else:\n        print(100 // n)", out="25\n10\n50", tests=[T("pass", HAS_PASS, True, hidden=True)], hints=["if n == 0: pass", "else: print"]),
        task("easy", "Placeholder menu", "Write a menu: choice `1` prints `Starting`, `2` is a placeholder (`pass`), anything else prints `Unknown`. Then always print `Menu closed`. The choice is `\"2\"`:\n\n```\nMenu closed\n```",
             requirements=["Use pass for option 2."], constraints=PAS, starter='choice = "2"\n',
             solution='choice = "2"\nif choice == "1":\n    print("Starting")\nelif choice == "2":\n    pass  # coming soon\nelse:\n    print("Unknown")\nprint("Menu closed")', out="Menu closed", tests=[T("pass", HAS_PASS, True, hidden=True)], hints=["elif choice == \"2\": pass", "Menu closed is outside."]),
        task("easy", "Remove the pass", "This block has real code, so the `pass` is pointless. Remove it without changing the output:\n\n```\nPositive\n```",
             requirements=["No pass."], constraints=PAS, starter='n = 4\nif n > 0:\n    pass\n    print("Positive")\n',
             solution='n = 4\nif n > 0:\n    print("Positive")', out="Positive", tests=[T("no pass", NO_PASS, True, hidden=True)], hints=["pass is only for empty blocks.", "Delete it."]),
        task("intermediate", "Arrow keys", "Move a position with key presses: `up` subtracts 1 from y, `down` adds 1, `left` subtracts 1 from x, `right` adds 1. Ignore any other key with `case _: pass`:\n\n```\nKeys: up up left jump down\nx = -1, y = -1\n```",
             requirements=["Use match with a pass case."], constraints=PAS + INP, starter="", stdin="up up left jump down\n",
             solution='x = 0\ny = 0\nfor key in input("Keys: ").split():\n    match key:\n        case "up":\n            y -= 1\n        case "down":\n            y += 1\n        case "left":\n            x -= 1\n        case "right":\n            x += 1\n        case _:\n            pass\nprint(f"x = {x}, y = {y}")', out="Keys: up up left jump down\nx = -1, y = -1",
             tests=[T("right", "run_program('right right x\\n')", "Keys: right right x\nx = 2, y = 0", hidden=True), T("pass", HAS_PASS, True, hidden=True)], hints=["One case per direction.", "case _: pass"]),
        task("intermediate", "pass or continue?", "This should add up only the even numbers, but `pass` doesn't skip anything. Replace it so the total is right:\n\n```\nEven total: 12\n```",
             requirements=["No pass."], constraints=PAS, starter='total = 0\nfor n in [1, 2, 3, 4, 5, 6]:\n    if n % 2 == 1:\n        pass\n    total += n\nprint("Even total:", total)\n',
             solution='total = 0\nfor n in [1, 2, 3, 4, 5, 6]:\n    if n % 2 == 1:\n        continue\n    total += n\nprint("Even total:", total)', out="Even total: 12", tests=[T("no pass", NO_PASS, True, hidden=True)], hints=["pass does nothing.", "continue skips the add."]),
        task("intermediate", "Invert the condition", "Rewrite this so it has no `pass` and no `else`, by inverting the condition:\n\n```\nAge: 15\nToo young\n```",
             requirements=["No pass, no else."], constraints=PAS + INP, starter='age = int(input("Age: "))\nif age >= 18:\n    pass\nelse:\n    print("Too young")\n', stdin="15\n",
             solution='age = int(input("Age: "))\nif age < 18:\n    print("Too young")', out="Age: 15\nToo young",
             tests=[T("adult", "run_program('30\\n')", "Age: 30", hidden=True), T("no pass or else", "not _has('Pass') and 'else' not in _SOURCE", True, hidden=True)], hints=["The opposite of >= is <.", "Keep one if."]),
        task("intermediate", "Skeleton program", "Write the structure of a quiz program: loop over the three questions with `for`, and inside it an if-else that checks `question == \"Q2\"`. Both branches are placeholders (`pass`). After the loop print `Quiz skeleton runs`:\n\n```\nQuiz skeleton runs\n```",
             requirements=["A for loop containing an if-else, both branches pass."], constraints=PAS, starter='QUESTIONS = ["Q1", "Q2", "Q3"]\n',
             solution='QUESTIONS = ["Q1", "Q2", "Q3"]\nfor question in QUESTIONS:\n    if question == "Q2":\n        pass  # TODO: bonus question\n    else:\n        pass  # TODO: normal question\nprint("Quiz skeleton runs")', out="Quiz skeleton runs",
             tests=[T("two passes", "sum(type(n).__name__ == 'Pass' for n in __import__('ast').walk(_tree()))", 2, hidden=True), T("for", "_has('For')", True, hidden=True)], hints=["for question in QUESTIONS:", "pass in both branches."]),
        task("intermediate", "Silent validation", "Read words until `end`. Words made only of letters are kept (printed in capitals); anything else is ignored with `pass`:\n\n```\nWord: cat\nCAT\nWord: 42\nWord: dog\nDOG\nWord: end\n```",
             requirements=["Use while True, break and an if-else with pass."], constraints=PAS + INP, starter="", stdin="cat\n42\ndog\nend\n",
             solution='while True:\n    word = input("Word: ")\n    if word == "end":\n        break\n    if word.isalpha():\n        print(word.upper())\n    else:\n        pass  # ignore anything that isn\'t a word', out="Word: cat\nCAT\nWord: 42\nWord: dog\nDOG\nWord: end", sample_lines=2,
             tests=[T("only end", "run_program('end\\n')", "Word: end", hidden=True), T("pass", HAS_PASS, True, hidden=True)], hints=["isalpha()", "else: pass"]),
        task("advanced", "Traffic lights", "Process a sequence of light colours. Count each `red` and `green`; `amber` needs no action (`pass`); anything else is an error that stops the loop with `Unknown light: X`. Print the counts at the end:\n\n```\nLights: red amber green red\nRed: 2, green: 1\n```",
             requirements=["Use match with a pass case and a break."], constraints=PAS + INP, starter="", stdin="red amber green red\n",
             solution='red = 0\ngreen = 0\nfor light in input("Lights: ").split():\n    match light:\n        case "red":\n            red += 1\n        case "green":\n            green += 1\n        case "amber":\n            pass\n        case _:\n            print("Unknown light:", light)\n            break\nprint(f"Red: {red}, green: {green}")', out="Lights: red amber green red\nRed: 2, green: 1",
             tests=[T("unknown", "run_program('green blue red\\n')", "Lights: green blue red\nUnknown light: blue\nRed: 0, green: 1", hidden=True), T("pass", HAS_PASS, True, hidden=True)], hints=["case \"amber\": pass", "case _: print, then break"]),
        task("advanced", "Grade bands", "Print a grade for each score: 70+ `A`, 50+ `B`, below 50 `C`. Scores over 100 are bonus entries that are skipped silently. Use `pass` for them inside an elif chain so nothing is printed, and count only real scores:\n\n```\nScores: 72 150 45 55\nA\nC\nB\nGraded: 3\n```",
             requirements=["Use pass in the over-100 branch; no continue."], constraints=PAS + INP, starter="", stdin="72 150 45 55\n",
             solution='graded = 0\nfor text in input("Scores: ").split():\n    score = int(text)\n    if score > 100:\n        pass  # bonus entries are ignored\n    elif score >= 70:\n        print("A")\n        graded += 1\n    elif score >= 50:\n        print("B")\n        graded += 1\n    else:\n        print("C")\n        graded += 1\nprint("Graded:", graded)', out="Scores: 72 150 45 55\nA\nC\nB\nGraded: 3",
             tests=[T("bonus only", "run_program('101 200\\n')", "Scores: 101 200\nGraded: 0", hidden=True), T("no continue", "not _has('Continue')", True, hidden=True), T("pass", HAS_PASS, True, hidden=True)],
             hints=["Put the over-100 test first.", "Count in each real branch."]),
        task("advanced", "Fill in the planner", "Replace every placeholder `pass` with real code: `add` increases the count, `remove` decreases it (never below 0), `show` prints `Items: N`. Other commands do nothing:\n\n```\nCommands: add add remove show remove remove show\nItems: 1\nItems: 0\n```",
             requirements=["No pass left except for other commands."], constraints=PAS + INP, starter='count = 0\nfor command in input("Commands: ").split():\n    if command == "add":\n        pass\n    elif command == "remove":\n        pass\n    elif command == "show":\n        pass\n    else:\n        pass\n', stdin="add add remove show remove remove show\n",
             solution='count = 0\nfor command in input("Commands: ").split():\n    if command == "add":\n        count += 1\n    elif command == "remove":\n        if count > 0:\n            count -= 1\n    elif command == "show":\n        print("Items:", count)\n    else:\n        pass', out="Commands: add add remove show remove remove show\nItems: 1\nItems: 0",
             tests=[T("one pass", "sum(type(n).__name__ == 'Pass' for n in __import__('ast').walk(_tree()))", 1, hidden=True), T("other", "run_program('add jump show\\n')", "Commands: add jump show\nItems: 1", hidden=True)],
             hints=["Keep only the else's pass.", "Check count > 0 before removing."]),
        task("debugging", "Fix: a comment isn't enough", "This raises an IndentationError. Fix it without deleting the comment:\n\n```\nDone\n```",
             requirements=["Keep the loop and the comment."], constraints=PAS, starter='for i in range(3):\n    # work goes here later\nprint("Done")\n',
             solution='for i in range(3):\n    pass  # work goes here later\nprint("Done")', out="Done", tests=[T("pass", HAS_PASS, True, hidden=True)], hints=["The loop body is empty.", "Add pass."]),
        task("debugging", "Fix: pass where continue was meant", "Blank names should be skipped, but this prints `Hello, !` for them. Fix it:\n\n```\nHello, Ana!\nHello, Bo!\n```",
             requirements=["Keep the if."], constraints=PAS, starter='for name in ["Ana", "", "Bo"]:\n    if name == "":\n        pass\n    print(f"Hello, {name}!")\n',
             solution='for name in ["Ana", "", "Bo"]:\n    if name == "":\n        continue\n    print(f"Hello, {name}!")', out="Hello, Ana!\nHello, Bo!", tests=[T("no pass", NO_PASS, True, hidden=True)], hints=["pass doesn't skip.", "continue does."]),
        task("real-world", "Thermostat log", "Read temperatures separated by spaces. Below 18 print `T: heating on`, above 24 `T: cooling on`; between 18 and 24 the thermostat does nothing (`pass`). Finally print how many readings needed action:\n\n```\nReadings: 16 20 26 19\n16: heating on\n26: cooling on\nActions: 2\n```",
             requirements=["Use pass for the comfortable range."], constraints=PAS + INP, starter="", stdin="16 20 26 19\n",
             solution='actions = 0\nfor text in input("Readings: ").split():\n    t = int(text)\n    if t < 18:\n        print(f"{t}: heating on")\n        actions += 1\n    elif t > 24:\n        print(f"{t}: cooling on")\n        actions += 1\n    else:\n        pass  # comfortable: no action\nprint("Actions:", actions)', out="Readings: 16 20 26 19\n16: heating on\n26: cooling on\nActions: 2",
             tests=[T("comfortable", "run_program('18 24\\n')", "Readings: 18 24\nActions: 0", hidden=True), T("pass", HAS_PASS, True, hidden=True)], hints=["else: pass", "Count actions in the other branches."]),
    ],
    challenge=challenge("Intermediate", "Command interpreter",
        "Read commands until `quit`. `hello` prints `Hi!`, `count` prints how many commands have been typed so far (including this one), `help` is not written yet (a `pass` placeholder), and anything else prints `Unknown command`:\n\n```\n> hello\nHi!\n> help\n> count\nCommands so far: 3\n> quit\n```",
        requirements=["Use while True, break and pass."], constraints=PAS + INP, starter="", stdin="hello\nhelp\ncount\nquit\n",
        solution='typed = 0\nwhile True:\n    command = input("> ")\n    if command == "quit":\n        break\n    typed += 1\n    if command == "hello":\n        print("Hi!")\n    elif command == "count":\n        print("Commands so far:", typed)\n    elif command == "help":\n        pass  # TODO: help text\n    else:\n        print("Unknown command")',
        out="> hello\nHi!\n> help\n> count\nCommands so far: 3\n> quit", sample_lines=2,
        tests=[T("unknown", "run_program('x\\nquit\\n')", "> x\nUnknown command\n> quit", hidden=True), T("pass", HAS_PASS, True, hidden=True)],
        hints=["Count before checking the command.", "elif command == \"help\": pass"]),
)

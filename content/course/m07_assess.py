"""Module 07 assessments: the exam pool, the practical programming test and the module project.

Each exam attempt draws EXAM_SIZE questions from EXAM, spread across the
lessons; `lesson` says which lesson a question tests (for weak-topic reports)."""
from lib import *

EXAM_SIZE = 20

def q(lesson, question):
    question["lesson"] = lesson
    return question

EXAM = [
    # ---- Lesson 1: while loops
    q(1, output('''
        n = 1
        while n <= 16:
            n = n * 2
        print(n)
    ''', ["32", "16", "64"], 0, "1, 2, 4, 8, 16, 32: 32 is the first value over 16.",
        whys={1: "16 <= 16 is still True, so it doubles once more.", 2: "The loop stops at 32."}, topic="Changing the loop variable")),
    q(1, output('''
        n = 5
        while n > 5:
            n -= 1
        print(n)
    ''', ["5", "0", "4"], 0, "The condition is False at the start, so the body never runs.",
        whys={1: "The body never runs.", 2: "5 > 5 is False."}, topic="Condition and body")),
    q(1, choice("Which loop never ends?", ["n = 1\\nwhile n != 8:\\n    n += 2", "n = 1\\nwhile n < 8:\\n    n += 2", "n = 10\\nwhile n > 0:\\n    n -= 3", "n = 1\\nwhile n < 50:\\n    n *= 3"], 0,
        "n goes 1, 3, 5, 7, 9... and is never exactly 8.",
        whys={1: "n reaches 9, which isn't < 8.", 2: "n reaches -2.", 3: "n reaches 81."}, topic="Infinite loops")),
    q(1, output('''
        total = 0
        n = 3
        while n > 0:
            total += n
            n -= 1
        print(total)
    ''', ["6", "3", "5"], 0, "3 + 2 + 1.",
        whys={1: "Every value down to 1 is added.", 2: "1 is added too."}, topic="Counting and totals")),
    q(1, error('''
        count = 0
        while count < 3:
        count += 1
    ''', 2, "The loop body must be indented.", raises="IndentationError", topic="Condition and body")),
    # ---- Lesson 2: for loops
    q(2, output('''
        count = 0
        for ch in "banana":
            if ch == "a":
                count += 1
        print(count)
    ''', ["3", "6", "2"], 0, "banana has three a's.",
        whys={1: "Only the a's are counted.", 2: "There are three."}, topic="Looping over strings")),
    q(2, output('''
        result = ""
        for word in "big red bus".split():
            result += word[0]
        print(result)
    ''', ["brb", "b", "bigredbus"], 0, "The first letter of each word.",
        whys={1: "The loop visits every word.", 2: "Only word[0] is added."}, topic="Accumulating results")),
    q(2, output('''
        for n in [2, 4, 6]:
            total = 0
            total += n
        print(total)
    ''', ["6", "12", "0"], 0, "total is reset every iteration, so only the last value remains.",
        whys={1: "total = 0 runs each time.", 2: "6 is added after the last reset."}, topic="Accumulating results")),
    q(2, choice("Which task suits a for loop best?", ["Adding up every price in a list", "Asking until the user types quit", "Halving a number until it is below 1", "Retrying until a download succeeds"], 0,
        "A sequence to go through.",
        whys={1: "Unknown number of repeats: while.", 2: "Repeat until a condition: while.", 3: "Repeat until success: while."}, topic="for or while?")),
    q(2, blanks("Complete the loop so it prints each word in capitals.", '''
        for word ___ "hi there".___():
            print(word.upper())
    ''', ["in", "split", "of", "strip"], ["in", "split"], "for ... in, and split() for words.", expect="HI\nTHERE", topic="Looping over a sequence")),
    # ---- Lesson 3: range()
    q(3, output('''
        for n in range(2, 11, 4):
            print(n)
    ''', ["2\n6\n10", "2\n6", "4\n8"], 0, "2, 6, 10; 14 would be past the stop.",
        whys={1: "10 is below the stop 11.", 2: "The range starts at 2."}, topic="One, two or three arguments")),
    q(3, output('''
        print(len(range(10, 20)))
    ''', ["10", "11", "20"], 0, "10 to 19: ten numbers.",
        whys={1: "20 is excluded.", 2: "len counts the numbers, not the stop."}, topic="One, two or three arguments")),
    q(3, output('''
        for n in range(3, 0):
            print(n)
        print("x")
    ''', ["x", "3\n2\n1\nx", "An error"], 0, "Without a negative step the range is empty.",
        whys={1: "Counting down needs step -1.", 2: "Empty ranges aren't errors."}, topic="Empty ranges")),
    q(3, match([["range(3)", "0, 1, 2"], ["range(1, 4)", "1, 2, 3"], ["range(6, 0, -2)", "6, 4, 2"], ["range(0, 7, 3)", "0, 3, 6"]],
        prompt="Match each range to its numbers.", topic="One, two or three arguments")),
    q(3, error('''
        n = 9
        for i in range(n / 3):
            print(i)
    ''', 1, "n / 3 is a float; range() needs an int.", raises="TypeError", topic="One, two or three arguments")),
    # ---- Lesson 4: break
    q(4, output('''
        for n in [5, 8, 12, 3]:
            if n > 10:
                break
            print(n)
    ''', ["5\n8", "5\n8\n12", "5\n8\n3"], 0, "The loop ends at 12, before printing it.",
        whys={1: "break comes before the print.", 2: "3 is never reached."}, topic="Stopping a search")),
    q(4, output('''
        n = 1
        while True:
            n *= 3
            if n > 20:
                break
        print(n)
    ''', ["27", "9", "20"], 0, "3, 9, 27: 27 is the first over 20.",
        whys={1: "9 isn't over 20.", 2: "n is always a power of 3."}, topic="while True with break")),
    q(4, output('''
        for ch in "loops":
            if ch == "p":
                break
        print(ch)
    ''', ["p", "s", "l"], 0, "ch keeps the value it had at the break.",
        whys={1: "The loop stopped at p.", 2: "ch changes each iteration."}, topic="Remembering what was found")),
    q(4, choice("What does `break` do inside an inner loop?", ["Ends only the inner loop", "Ends both loops", "Ends the program", "Skips one inner iteration"], 0,
        "break leaves only the innermost loop.",
        whys={1: "Only the loop it is directly in.", 2: "Only a loop ends.", 3: "That's continue."}, topic="break in for and while")),
    q(4, arrange("Arrange the lines so the program prints `found 15`.", ["for n in [4, 15, 7]:", "    if n > 10:", '        print("found", n)', "        break"],
        "Loop, test, print, break.", expect="found 15", topic="Stopping a search")),
    # ---- Lesson 5: continue
    q(5, output('''
        for n in range(1, 7):
            if n % 3 == 0:
                continue
            print(n)
    ''', ["1\n2\n4\n5", "3\n6", "1\n2"], 0, "Multiples of 3 are skipped.",
        whys={1: "Those are the skipped ones.", 2: "continue doesn't end the loop."}, topic="Skipping an iteration")),
    q(5, output('''
        total = 0
        for n in [5, -2, 4, -1]:
            if n < 0:
                continue
            total += n
        print(total)
    ''', ["9", "6", "11"], 0, "5 + 4; the negatives are skipped.",
        whys={1: "Negatives aren't added.", 2: "-2 and -1 are skipped, not subtracted."}, topic="Filtering")),
    q(5, choice("Why does this loop never end? `i = 0` / `while i < 5:` / `if i == 2: continue` / `i += 1`", ["When i is 2, continue skips the update", "continue ends the loop", "i starts at 0", "while loops can't use continue"], 0,
        "The update comes after continue, so i stays 2.",
        whys={1: "continue doesn't end the loop.", 2: "Starting at 0 is fine.", 3: "They can, if the update comes first."}, topic="continue in while loops")),
    q(5, output('''
        for n in range(1, 8):
            if n == 2:
                continue
            if n == 5:
                break
            print(n)
    ''', ["1\n3\n4", "1\n3\n4\n6\n7", "1\n2\n3\n4"], 0, "2 is skipped and the loop ends at 5.",
        whys={1: "break ends the loop at 5.", 2: "2 is skipped."}, topic="continue or break?")),
    q(5, blanks("Complete the loop so it prints only the non-empty words.", '''
        for w in ["a", "", "b"]:
            if w == "":
                ___
            print(w)
    ''', ["continue", "break", "pass", "else"], ["continue"], "Skip the empty string and carry on.", expect="a\nb", topic="Filtering")),
    # ---- Lesson 6: pass
    q(6, output('''
        for n in [1, 2, 3]:
            if n == 2:
                pass
            print(n)
    ''', ["1\n2\n3", "1\n3", "1"], 0, "pass does nothing, so every number is printed.",
        whys={1: "That would need continue.", 2: "That would need break."}, topic="pass, continue and break")),
    q(6, error('''
        ok = True
        if ok:
            # later
        print("end")
    ''', 3, "The if block has only a comment, so Python finds no indented statement.", raises="IndentationError", topic="An empty block")),
    q(6, choice("Which statement can fill an empty `if` block outside any loop?", ["pass", "continue", "break", "A comment"], 0,
        "pass is a statement that does nothing.",
        whys={1: "continue needs a loop.", 2: "break needs a loop.", 3: "Comments aren't statements."}, topic="An empty block")),
    q(6, output('''
        total = 0
        for n in [3, -1, 2]:
            if n < 0:
                pass
            total += n
        print(total)
    ''', ["4", "5", "6"], 0, "pass doesn't skip, so -1 is added.",
        whys={1: "-1 is still added.", 2: "-1 lowers the total."}, topic="pass, continue and break")),
    q(6, match([["pass", "Does nothing"], ["continue", "Skips the rest of this iteration"], ["break", "Leaves the loop"], ["# TODO", "A comment, not a statement"]],
        prompt="Match each piece to what it does.", topic="pass, continue and break")),
    # ---- Lesson 7: Nested loops
    q(7, output('''
        for a in range(2):
            for b in range(3):
                print(a, b)
    ''', ["0 0\n0 1\n0 2\n1 0\n1 1\n1 2", "0 0\n1 0\n0 1\n1 1\n0 2\n1 2", "0 0\n1 1"], 0, "The inner loop runs completely for each outer value.",
        whys={1: "The inner variable changes fastest.", 2: "Every combination is printed."}, topic="Tracing nested loops")),
    q(7, output('''
        count = 0
        for i in range(4):
            for j in range(i):
                count += 1
        print(count)
    ''', ["6", "16", "4"], 0, "0 + 1 + 2 + 3.",
        whys={1: "The inner range depends on i.", 2: "That counts the outer loop only."}, topic="Inner ranges that depend on the outer")),
    q(7, output('''
        for i in range(3):
            for j in range(3):
                if j == 2:
                    break
            print(i, j)
    ''', ["0 2\n1 2\n2 2", "0 2", "0 0\n0 1"], 0, "Each inner loop breaks at j = 2; the outer loop carries on.",
        whys={1: "break only ends the inner loop.", 2: "The print is in the outer loop."}, topic="break in nested loops")),
    q(7, choice("Where should a per-row total be set to 0?", ["Inside the outer loop, before the inner loop", "Before both loops", "Inside the inner loop", "After both loops"], 0,
        "It must restart for every row.",
        whys={1: "Then it would keep growing across rows.", 2: "Then it would reset for every item.", 3: "Too late."}, topic="Keeping nesting readable")),
    q(7, arrange("Arrange the lines so the program prints a 2 × 3 box of `#`.", ["for row in range(2):", "    for col in range(3):", '        print("#", end="")', "    print()"],
        "Outer, inner, the item, then the newline after the inner loop.", expect="###\n###", topic="Rows and columns")),
    # ---- Lesson 8: Loop else
    q(8, output('''
        for n in [2, 4, 6]:
            if n % 2 == 1:
                print("odd")
                break
        else:
            print("all even")
    ''', ["all even", "odd", "Nothing is printed"], 0, "No break happened, so the loop's else runs.",
        whys={1: "There is no odd number.", 2: "The else runs."}, topic="else means no break")),
    q(8, output('''
        for n in [2, 3, 6]:
            if n % 2 == 1:
                print("odd")
                break
        else:
            print("all even")
    ''', ["odd", "odd\nall even", "all even"], 0, "break skips the loop's else.",
        whys={1: "The else is skipped after break.", 2: "3 is odd."}, topic="Searching without a flag")),
    q(8, output('''
        tries = 2
        while tries > 0:
            tries -= 1
        else:
            print("out of tries")
    ''', ["out of tries", "Nothing is printed", "out of tries\nout of tries"], 0, "The condition became False without a break.",
        whys={1: "The else runs when the condition fails.", 2: "The else runs once."}, topic="while ... else")),
    q(8, choice("In `for x in []: ... else: print(\"done\")`, what happens?", ["done is printed", "Nothing is printed", "An error", "done is printed for every item"], 0,
        "An empty loop ends normally, so the else runs.",
        whys={1: "There was no break.", 2: "Empty loops are fine.", 3: "There are no items."}, topic="else means no break")),
    q(8, error('''
        for n in [1, 2]:
            print(n)
          else:
            print("end")
    ''', 2, "The else must line up with the for.", raises="IndentationError", topic="Lining it up correctly")),
]

TESTRULES = ["Use only what Modules 1 to 7 taught: everything up to conditionals, plus `while`, `for`, `range()`, `break`, `continue`, `pass`, nested loops and loop `else`.",
             "Spelling, spaces and capital letters in the output must match exactly.",
             "The prompts must match exactly, including the space after the colon."]

TEST = [
    task("advanced", "Shopping list", "Read lines like `bread 1.20` until `done`. Skip lines that don't have exactly two parts (print `Skipped: LINE`). Then print the number of items, the total and the most expensive item:\n\n```\nItem: bread 1.20\nItem: cheese\nSkipped: cheese\nItem: milk 0.95\nItem: jam 2.40\nItem: done\nItems: 3\nTotal: £4.55\nMost expensive: jam\n```\n\nIf nothing was added, print `Items: 0` and `Empty list`.",
         requirements=["Use while True, break and continue; no lists of your own, no `max()`."], constraints=TESTRULES, starter="", stdin="bread 1.20\ncheese\nmilk 0.95\njam 2.40\ndone\n",
         solution='count = 0\ntotal = 0\ntop_name = ""\ntop_price = 0\nwhile True:\n    line = input("Item: ")\n    if line == "done":\n        break\n    parts = line.split()\n    if len(parts) != 2:\n        print("Skipped:", line)\n        continue\n    name = parts[0]\n    price = float(parts[1])\n    count += 1\n    total += price\n    if count == 1 or price > top_price:\n        top_name = name\n        top_price = price\nprint("Items:", count)\nif count == 0:\n    print("Empty list")\nelse:\n    print(f"Total: £{total:.2f}")\n    print("Most expensive:", top_name)',
         out="Item: bread 1.20\nItem: cheese\nSkipped: cheese\nItem: milk 0.95\nItem: jam 2.40\nItem: done\nItems: 3\nTotal: £4.55\nMost expensive: jam", sample_lines=2,
         tests=[T("empty", "run_program('done\\n')", "Item: done\nItems: 0\nEmpty list", hidden=True),
                T("tie keeps first", "run_program('a 2\\nb 2\\ndone\\n').split(chr(10))[-1]", "Most expensive: a", hidden=True),
                T("too many parts", "run_program('big red apple 1\\npear 0.5\\ndone\\n')", "Item: big red apple 1\nSkipped: big red apple 1\nItem: pear 0.5\nItem: done\nItems: 1\nTotal: £0.50\nMost expensive: pear", hidden=True),
                T("no max", "_calls('max')", 0, hidden=True), T("continue", "_has('Continue')", True, hidden=True)],
         hints=["break on done, continue on bad lines.", "The first item is always the most expensive so far."]),
    task("advanced", "Staircase", "Ask for a height and print a right-aligned staircase of numbers using nested loops:\n\n```\nHeight: 4\n   1\n  12\n 123\n1234\n```",
         requirements=["Nested loops; spaces then digits on each row."], constraints=TESTRULES, starter="", stdin="4\n",
         solution='h = int(input("Height: "))\nfor row in range(1, h + 1):\n    line = ""\n    for _ in range(h - row):\n        line += " "\n    for n in range(1, row + 1):\n        line += str(n)\n    print(line)', out="Height: 4\n   1\n  12\n 123\n1234",
         tests=[T("one", "run_program('1\\n')", "Height: 1\n1", hidden=True), T("two", "run_program('2\\n')", "Height: 2\n 1\n12", hidden=True),
                T("nested", "any(type(n).__name__ == 'For' and any(type(m).__name__ == 'For' for b in n.body for m in __import__('ast').walk(b)) for n in __import__('ast').walk(_tree()))", True, hidden=True)],
         hints=["Row r: h - r spaces.", "Then the digits 1 to r."]),
    task("advanced", "Repair the prime finder", "This program should list the primes up to a limit and count them. It has three bugs: the limit itself is never checked, the inner loop uses `continue` where it should stop, and the `else` is attached to the wrong statement. Fix it so it prints:\n\n```\nUp to: 11\n2\n3\n5\n7\n11\nPrimes: 5\n```",
         requirements=["Fix every bug; keep the nested loops and the loop else."], constraints=TESTRULES, stdin="11\n",
         starter='limit = int(input("Up to: "))\ncount = 0\nfor n in range(2, limit):\n    for d in range(2, n):\n        if n % d == 0:\n            continue\n        else:\n            print(n)\n            count += 1\nprint("Primes:", count)\n',
         solution='limit = int(input("Up to: "))\ncount = 0\nfor n in range(2, limit + 1):\n    for d in range(2, n):\n        if n % d == 0:\n            break\n    else:\n        print(n)\n        count += 1\nprint("Primes:", count)',
         out="Up to: 11\n2\n3\n5\n7\n11\nPrimes: 5",
         tests=[T("two", "run_program('2\\n')", "Up to: 2\n2\nPrimes: 1", hidden=True), T("twenty", "run_program('20\\n').split(chr(10))[-1]", "Primes: 8", hidden=True),
                T("loop else", "any(type(n).__name__ == 'For' and n.orelse for n in __import__('ast').walk(_tree()))", True, hidden=True)],
         hints=["range(2, limit + 1)", "break, and line the else up with the inner for."]),
]

PROJECT = project(
    "Number guessing game",
    "Build a two-player guessing game. Player 1 types a secret number (checked until it's valid); player 2 has seven guesses. After each guess the game says whether it was too low or too high and shows the range that is still possible. It brings Module 7 together: while loops, for loops with range(), break, continue and the loop else.",
    objectives=[
        "Validate input with a `while True` loop and `break`.",
        "Limit the guesses with `for` and `range()`.",
        "Skip a wasted guess with `continue`.",
        "Report running out of guesses with a loop `else`.",
    ],
    requirements=[
        "Starts with a docstring and has at least three comments.",
        "Constants `LOW = 1`, `HIGH = 100`, `MAX_GUESSES = 7` and `WIDTH = 30`.",
        "Prints the title ` NUMBER GUESSING GAME ` centred in `WIDTH` with `=` fill, between `=` borders, and a closing border at the end.",
        "Asks `Player 1, secret (1-100): ` until the answer is a whole number from LOW to HIGH, printing `Choose a whole number from 1 to 100` after each bad answer (use `while True` and `break`).",
        "Asks `Guess N of 7: ` at most 7 times with a `for` loop over `range()`.",
        "A guess that isn't a whole number prints `Not a number, that guess is lost` and uses up the turn (`continue`).",
        "A wrong guess prints `Too low, try L-H` or `Too high, try L-H`, where L-H is the range still possible (it only ever shrinks).",
        "A right guess prints `Correct! You needed N guesses.` (`guess` for 1) and ends the loop with `break`.",
        "If all guesses are used, the loop's `else` prints `Out of guesses! The number was S.`",
        "The output matches the expected output exactly, for any input.",
    ],
    features=[
        "Secret validation.",
        "Seven numbered guesses.",
        "Shrinking hint range.",
        "Win and lose messages.",
    ],
    steps=[
        "Create `guess.py`: a docstring and the constants.",
        "Print the title block.",
        "Write the secret loop: `while True`, ask, `break` when valid, otherwise the message.",
        "Set `low` and `high` to the limits.",
        "Write `for attempt in range(1, MAX_GUESSES + 1):` and ask for the guess.",
        "Skip non-numbers with `continue`, then handle correct, too low and too high; update `low` or `high` only when the guess narrows the range.",
        "Add the loop's `else` for running out, and the closing border.",
        "Test a win on the first guess, a win on the last guess, a loss, bad secrets and non-number guesses.",
    ],
    expected=D('''
        ==============================
        ==== NUMBER GUESSING GAME ====
        ==============================
        Player 1, secret (1-100): abc
        Choose a whole number from 1 to 100
        Player 1, secret (1-100): 37
        Guess 1 of 7: 50
        Too high, try 1-49
        Guess 2 of 7: 25
        Too low, try 26-49
        Guess 3 of 7: 37
        Correct! You needed 3 guesses.
        ==============================
    ''').rstrip("\n"),
    testing=[
        "Run with `abc`, `37`, `50`, `25`, `37` and compare every line with the expected output.",
        "Secret 37, guess 37: `Correct! You needed 1 guess.`",
        "Use all seven guesses without finding it: the loop's else prints the secret.",
        "Type `x` as a guess: the turn is used up.",
        "Guess outside the hint range (for example 90 after `Too high, try 1-49`): the range must not grow.",
        "Submit: sample tests check the first lines and the line count; hidden tests play other games and check the structure.",
    ],
    assessment=[
        "Correct output for the sample game (40%).",
        "Correct output for other games, including bad input (25%).",
        "while True/break, for/range, continue and the loop else used as required (20%).",
        "Docstring, comments, constants and clean layout (15%).",
        "Pass mark: all tests pass.",
    ],
    constraints=["Use only what Modules 1 to 7 taught."],
    stdin="abc\n37\n50\n25\n37\n",
    starter='"""guess.py: a two-player number guessing game."""\n\n# Constants\nLOW = 1\nHIGH = 100\nMAX_GUESSES = 7\nWIDTH = 30\n\n# Your code here\n',
    solution='''"""guess.py: a two-player number guessing game."""

# Constants
LOW = 1
HIGH = 100
MAX_GUESSES = 7
WIDTH = 30

border = "=" * WIDTH
print(border)
print(f"{' NUMBER GUESSING GAME ':=^{WIDTH}}")
print(border)

# Player 1 chooses the secret; ask until it is valid
while True:
    text = input(f"Player 1, secret ({LOW}-{HIGH}): ").strip()
    if text.isdigit() and LOW <= int(text) <= HIGH:
        secret = int(text)
        break
    print(f"Choose a whole number from {LOW} to {HIGH}")

# Player 2 guesses; the hint range shrinks after each guess
low = LOW
high = HIGH
for attempt in range(1, MAX_GUESSES + 1):
    text = input(f"Guess {attempt} of {MAX_GUESSES}: ").strip()
    if not text.isdigit():
        print("Not a number, that guess is lost")
        continue
    guess = int(text)
    if guess == secret:
        word = "guess" if attempt == 1 else "guesses"
        print(f"Correct! You needed {attempt} {word}.")
        break
    if guess < secret:
        if guess >= low:
            low = guess + 1
        print(f"Too low, try {low}-{high}")
    else:
        if guess <= high:
            high = guess - 1
        print(f"Too high, try {low}-{high}")
else:
    print(f"Out of guesses! The number was {secret}.")

print(border)''',
    tests=[T("first guess", "run_program('37\\n37\\n').split(chr(10))[3:]",
             ["Player 1, secret (1-100): 37", "Guess 1 of 7: 37", "Correct! You needed 1 guess.", "=============================="], hidden=True),
           T("bad secrets", "run_program('0\\n101\\n5\\n5\\n').split(chr(10))[3:8]",
             ["Player 1, secret (1-100): 0", "Choose a whole number from 1 to 100", "Player 1, secret (1-100): 101", "Choose a whole number from 1 to 100", "Player 1, secret (1-100): 5"], hidden=True),
           T("lost", "run_program('5\\nx\\n1\\n2\\n3\\n4\\n6\\n7\\n').split(chr(10))[4:]",
             ["Guess 1 of 7: x", "Not a number, that guess is lost", "Guess 2 of 7: 1", "Too low, try 2-100", "Guess 3 of 7: 2", "Too low, try 3-100", "Guess 4 of 7: 3", "Too low, try 4-100",
              "Guess 5 of 7: 4", "Too low, try 5-100", "Guess 6 of 7: 6", "Too high, try 5-5", "Guess 7 of 7: 7", "Too high, try 5-5", "Out of guesses! The number was 5.", "=============================="], hidden=True),
           T("range never grows", "run_program('64\\n10\\n90\\n5\\n95\\n70\\n60\\n64\\n').split(chr(10))[4:]",
             ["Guess 1 of 7: 10", "Too low, try 11-100", "Guess 2 of 7: 90", "Too high, try 11-89", "Guess 3 of 7: 5", "Too low, try 11-89", "Guess 4 of 7: 95", "Too high, try 11-89",
              "Guess 5 of 7: 70", "Too high, try 11-69", "Guess 6 of 7: 60", "Too low, try 61-69", "Guess 7 of 7: 64", "Correct! You needed 7 guesses.", "=============================="], hidden=True),
           T("starts with a docstring", "isinstance(_tree().body[0], __import__('ast').Expr) and isinstance(_tree().body[0].value.value, str)", True, hidden=True),
           T("three comments", "_comments() >= 3", True, hidden=True),
           T("loop tools", "_has('While') and _has('For') and _has('Break') and _has('Continue') and _calls('range') >= 1", True, hidden=True),
           T("loop else", "any(type(n).__name__ == 'For' and n.orelse for n in __import__('ast').walk(_tree()))", True, hidden=True)],
    hints=["while True: ask, break when valid.", "for attempt in range(1, MAX_GUESSES + 1):", "else: lined up with the for."],
)

"""Module 05 assessments: the exam pool, the practical programming test and the module project.

Each exam attempt draws EXAM_SIZE questions from EXAM, spread across the
lessons; `lesson` says which lesson a question tests (for weak-topic reports)."""
from lib import *

EXAM_SIZE = 20

def q(lesson, question):
    question["lesson"] = lesson
    return question

EXAM = [
    # ---- Lesson 1: String creation
    q(1, output(r'''
        print("a\tb" == "a    b")
    ''', ["False", "True", "An error"], 0, "\\t is one tab character, not four spaces.",
        whys={1: "A tab looks like spaces but is a different character.", 2: "Comparing strings is allowed."}, topic="Escape sequences")),
    q(1, output(r'''
        print(len(r"\n"))
    ''', ["2", "1", "0"], 0, "In a raw string, the backslash and n are two characters.",
        whys={1: "Without r it would be one new-line character.", 2: "The string isn't empty."}, topic="Raw strings")),
    q(1, choice("Which line is a valid string?", ['"She said \'hi\'"', "'It's'", '"Say "hi""', "'Don\\'t\""], 0,
        "Different quotes inside and outside.",
        whys={1: "The apostrophe ends the string.", 2: "The inner double quote ends the string.", 3: "It opens with ' and closes with \"."}, topic="Quotes inside strings")),
    q(1, output('''
        print("ab" * 2 + str(3))
    ''', ["abab3", "ab23", "An error"], 0, "* repeats, then + joins the text \"3\".",
        whys={1: "* repeats the string; it doesn't join the number.", 2: "str() makes the number text, so + works."}, topic="Building strings from other values")),
    q(1, error('''
        age = 12
        print("Age: " + age)
    ''', 1, "+ can't join a string and an int.", raises="TypeError", topic="Building strings from other values")),
    # ---- Lesson 2: Indexing
    q(2, output('''
        s = "keyboard"
        print(s[2] + s[-1])
    ''', ["yd", "ed", "kd"], 0, "Index 2 is y, -1 is d.",
        whys={1: "e is at index 1.", 2: "k is at index 0."}, topic="Negative indexes")),
    q(2, output('''
        s = "abcde"
        print(s[len(s) // 2])
    ''', ["c", "b", "d"], 0, "5 // 2 is 2: the middle.",
        whys={1: "b is at index 1.", 2: "d is at index 3."}, topic="Calculated indexes")),
    q(2, choice("For `s = \"Python\"`, which index does NOT give `n`?", ["6", "5", "-1", "len(s) - 1"], 0,
        "Index 6 is past the end: IndexError.",
        whys={1: "5 is the last index.", 2: "-1 is the last character.", 3: "That's 5."}, topic="IndexError")),
    q(2, error('''
        word = "cat"
        word[0] = "b"
    ''', 1, "Strings can't be changed in place.", raises="TypeError", topic="Strings can't change")),
    q(2, blanks("Complete the code so it prints `P`.", '''
        s = "Python"
        print(s[___])
    ''', ["-6", "-1", "1", "6"], ["-6"], "-6 counts back to the first character.", expect="P", topic="Negative indexes")),
    # ---- Lesson 3: Slicing
    q(3, output('''
        s = "computer"
        print(s[3:6])
    ''', ["put", "pute", "mpu"], 0, "Indexes 3, 4 and 5.",
        whys={1: "Index 6 isn't included.", 2: "Index 3 is p."}, topic="Start and stop")),
    q(3, output('''
        print("abcdef"[1::2])
    ''', ["bdf", "ace", "bcdef"], 0, "Start at 1, every second character.",
        whys={1: "That starts at 0.", 2: "The step skips characters."}, topic="Step")),
    q(3, output('''
        print("hello"[:-2])
    ''', ["hel", "lo", "he"], 0, "Everything except the last two.",
        whys={1: "That's [-2:].", 2: "Only the last two are dropped."}, topic="Leaving positions out")),
    q(3, choice("What does `\"abc\"[1:50]` give?", ['"bc"', "IndexError", '"abc"', '""'], 0,
        "Slices cut positions back to the end.",
        whys={1: "Slices never raise IndexError.", 2: "It starts at index 1.", 3: "There are characters from 1 onwards."}, topic="Slices never crash")),
    q(3, arrange("Arrange the lines so the program prints `Mello`.", ['word = "hello"', 'word = "M" + word[1:]', "print(word)"],
        "Build a new string from a new letter and a slice.", expect="Mello", topic="Building new strings")),
    # ---- Lesson 4: String methods
    q(4, output('''
        print("hELLO wORLD".swapcase())
    ''', ["Hello World", "HELLO WORLD", "hello world"], 0, "Each letter's case flips.",
        whys={1: "That's .upper().", 2: "That's .lower()."}, topic="Changing case")),
    q(4, output('''
        print("--hi--".strip("-"))
    ''', ["hi", "--hi--", "hi--"], 0, "The argument says which characters to remove from both ends.",
        whys={1: "strip(\"-\") removes the dashes.", 2: "That's lstrip(\"-\")."}, topic="Removing whitespace")),
    q(4, output('''
        print("a-b-c-d".replace("-", "", 2))
    ''', ["abc-d", "abcd", "a-b-cd"], 0, "Only the first two dashes are removed.",
        whys={1: "The 2 limits the replacements.", 2: "Replacements start from the left."}, topic="Replace and count")),
    q(4, choice("Which is `False`?", ['"Ana Li".isalpha()', '"ABC".isupper()', '"42".isdigit()', '"a1".isalnum()'], 0,
        "The space isn't a letter.",
        whys={1: "All letters are capitals.", 2: "All digits.", 3: "Letters and digits only."}, topic="Testing text")),
    q(4, match([['"7".zfill(3)', "007"], ['"7".rjust(3)', "  7"], ['"7".ljust(3, ".")', "7.."], ['"7".center(3, "*")', "*7*"]],
        prompt="Match each call to its result.", topic="Padding and alignment")),
    # ---- Lesson 5: String formatting
    q(5, output('''
        print("{:.1f}".format(2.25))
    ''', ["2.2", "2.3", "2.25"], 0, "2.25 is exactly halfway, and Python rounds ties to the even digit: 2.2.",
        whys={1: "A tie goes to the even digit, 2.2, not always up.", 2: ".1f shows one decimal."}, topic="Decimal places")),
    q(5, output('''
        print("{0}-{0}-{1}".format("x", "y"))
    ''', ["x-x-y", "x-y-x", "An error"], 0, "Field 0 is used twice.",
        whys={1: "Numbers pick arguments, not order.", 2: "Fields can repeat."}, topic="Placeholders")),
    q(5, output('''
        print("[{:>5}|{:<5}]".format(1, 2))
    ''', ["[    1|2    ]", "[1    |    2]", "[1|2]"], 0, "> pads on the left, < on the right.",
        whys={1: "The arrows are the other way round.", 2: "The width adds padding."}, topic="Width and alignment")),
    q(5, choice("What does `\"%d items\" % 3` give?", ['"3 items"', '"%d items"', '"3.0 items"', "An error"], 0,
        "%d puts in an integer.",
        whys={1: "The % operator fills the placeholder.", 2: "%d shows a whole number.", 3: "This is valid old-style formatting."}, topic="The old % style")),
    q(5, blanks("Complete the code so it prints `12,345.68`.", '''
        print("{___}".format(12345.678))
    ''', [":,.2f", ":.2f", ":,", ",.2f"], [":,.2f"], "Commas, then two decimals, after a colon.", expect="12,345.68", topic="Thousands and zeros")),
    # ---- Lesson 6: f-strings
    q(6, output('''
        a, b = 3, 4
        print(f"{a}+{b}={a + b}")
    ''', ["3+4=7", "a+b=7", "3+4=a + b"], 0, "Each brace is evaluated.",
        whys={1: "Variables are replaced by their values.", 2: "The expression is calculated."}, topic="Variables and expressions")),
    q(6, output('''
        w = 6
        print(f"[{'ab':>{w}}]")
    ''', ["[    ab]", "[ab    ]", "[ab]"], 0, "The width comes from w: 6, right-aligned.",
        whys={1: "> right-aligns.", 2: "The width pads to 6."}, topic="Format specs")),
    q(6, output('''
        name = "Bo"
        print(f"{name!r}")
    ''', ["'Bo'", "Bo", "name"], 0, "!r shows the repr, with quotes.",
        whys={1: "!r adds the quotes.", 2: "The value is shown, not the variable name."}, topic="Quotes and braces")),
    q(6, output('''
        x = 5
        print(f"{x * 2 = }")
    ''', ["x * 2 = 10", "10", "x*2=10"], 0, "= keeps the expression text exactly as written, spaces included.",
        whys={1: "= also shows the expression.", 2: "The spaces you typed are kept."}, topic="Debugging with =")),
    q(6, error('''
        total = 9
        print(f"Total: {total:.2f}")
        print(f"Avg: {avg}")
    ''', 2, "avg was never created.", raises="NameError", topic="f-strings or format()?")),
    # ---- Lesson 7: String searching
    q(7, output('''
        print("abcabc".find("c", 3))
    ''', ["5", "2", "-1"], 0, "The search starts at index 3, so the second c is found.",
        whys={1: "Index 2 is before the start position.", 2: "There is a c after index 3."}, topic="find and rfind")),
    q(7, output('''
        print("tea" in "steam", "Tea" in "steam")
    ''', ["True False", "True True", "False False"], 0, "\"tea\" is inside \"steam\"; capital T isn't.",
        whys={1: "Searches are case-sensitive.", 2: "s-t-e-a-m contains t-e-a."}, topic="in and not in")),
    q(7, output('''
        url = "http://site.org"
        print(url.startswith(("http://", "https://")))
    ''', ["True", "False", "An error"], 0, "A tuple accepts any of the options.",
        whys={1: "It starts with http://.", 2: "startswith accepts a tuple."}, topic="Beginnings and endings")),
    q(7, choice("`s = \"a=b\"`. Which gives `\"b\"`?", ['s[s.find("=") + 1:]', 's[s.find("="):]', 's[:s.find("=")]', 's.find("b")'], 0,
        "Slice from just after the =.",
        whys={1: "That includes the = sign.", 2: "That's the part before.", 3: "That's the index 2, not the text."}, topic="Search, then slice")),
    q(7, error('''
        s = "hello"
        print(s.find("x"))
        print(s.index("x"))
    ''', 2, ".index() raises an error when the text is missing.", raises="ValueError", topic="find or index?")),
    # ---- Lesson 8: String manipulation
    q(8, output('''
        print("a b  c".split(" "))
    ''', ["['a', 'b', '', 'c']", "['a', 'b', 'c']", "['a b  c']"], 0, "With a separator, empty pieces are kept.",
        whys={1: "That's split() with no argument.", 2: "There are spaces to split at."}, topic="split")),
    q(8, output('''
        print("".join(["P", "y", "!"]))
    ''', ["Py!", "P y !", "['P', 'y', '!']"], 0, "An empty separator glues the pieces directly.",
        whys={1: "The separator is empty, not a space.", 2: "join returns a string."}, topic="join")),
    q(8, output('''
        a, b, c = "x:y:z".rpartition(":")
        print(a, c)
    ''', ["x:y z", "x y:z", "x z"], 0, "rpartition cuts at the last colon.",
        whys={1: "That's partition.", 2: "The first part keeps its colon."}, topic="partition")),
    q(8, blanks("Complete the code so it prints `c-b-a`.", '''
        print("-".join("a b c".split()___))
    ''', ["[::-1]", "[-1]", "[1:]", "[::2]"], ["[::-1]"], "Reverse the list before joining.", expect="c-b-a", topic="Combining tools")),
    q(8, choice("Why join a list once instead of using `+` many times?", ["It's faster and tidier for many pieces", "+ can't join strings", "join adds spaces automatically", "join changes the original strings"], 0,
        "Each + makes a new string; join builds the result once.",
        whys={1: "+ joins strings fine.", 2: "join uses whatever separator you give.", 3: "Strings never change."}, topic="Building strings efficiently")),
]

TESTRULES = ["Use only what Modules 1 to 5 taught: variables, input and casting, data types, operators, and every string tool from this module. No `if` or loops.",
             "Spelling, spaces and capital letters in the output must match exactly.",
             "The prompts must match exactly, including the space after the colon."]

TEST = [
    task("advanced", "Name badge", "Ask for a first name, a last name and the year joined. Print a badge with an inner width of 22: the name in title case and an ID, each centred. The ID is the initials in capitals, the last two digits of the year, and the first three letters of each name in capitals, joined by `-`:\n\n```\nFirst name: ada\nLast name: lovelace\nYear joined: 2026\n+----------------------+\n|     Ada Lovelace     |\n|   ID: AL-26-ADALOV   |\n+----------------------+\n```",
         requirements=["Use slicing, methods and a centring spec."], constraints=TESTRULES, starter="", stdin="ada\nlovelace\n2026\n",
         solution='first = input("First name: ").strip()\nlast = input("Last name: ").strip()\nyear = input("Year joined: ")\nname = f"{first} {last}".title()\nid_code = f"{first[0]}{last[0]}-{year[-2:]}-{first[:3]}{last[:3]}".upper()\nprint("+" + "-" * 22 + "+")\nprint(f"|{name:^22}|")\nprint(f"|{\'ID: \' + id_code:^22}|")\nprint("+" + "-" * 22 + "+")',
         out="First name: ada\nLast name: lovelace\nYear joined: 2026\n+----------------------+\n|     Ada Lovelace     |\n|   ID: AL-26-ADALOV   |\n+----------------------+", sample_lines=2,
         tests=[T("works for Alan Turing", "run_program('ALAN\\nturing\\n1999\\n')", "First name: ALAN\nLast name: turing\nYear joined: 1999\n+----------------------+\n|     Alan Turing      |\n|   ID: AT-99-ALATUR   |\n+----------------------+", hidden=True)],
         hints=["f\"|{name:^22}|\"", "year[-2:] and first[:3]"]),
    task("advanced", "Order line", "An order is typed as `quantity x item @ price`, like `3 x blue mug @ 4.5`. Split it with `.partition()` and print the item in title case, the quantity, the unit price and the line total with 2 decimals:\n\n```\nOrder: 3 x blue mug @ 4.5\nItem: Blue Mug\nQuantity: 3\nUnit price: £4.50\nLine total: £13.50\n```",
         requirements=["Use `.partition()` twice.", "Use `:.2f`."], constraints=TESTRULES, starter="", stdin="3 x blue mug @ 4.5\n",
         solution='order = input("Order: ")\nqty, sep, rest = order.partition(" x ")\nitem, sep, price = rest.partition(" @ ")\nqty = int(qty)\nprice = float(price)\nprint("Item:", item.strip().title())\nprint("Quantity:", qty)\nprint(f"Unit price: £{price:.2f}")\nprint(f"Line total: £{qty * price:.2f}")',
         out="Order: 3 x blue mug @ 4.5\nItem: Blue Mug\nQuantity: 3\nUnit price: £4.50\nLine total: £13.50",
         tests=[T("works for 12 pens", "run_program('12 x gel pen @ 0.99\\n')", "Order: 12 x gel pen @ 0.99\nItem: Gel Pen\nQuantity: 12\nUnit price: £0.99\nLine total: £11.88", hidden=True),
                T("uses partition", "_calls('partition') + _calls('rpartition') >= 2", True, hidden=True)],
         hints=["qty, sep, rest = order.partition(\" x \")", "item, sep, price = rest.partition(\" @ \")"]),
    task("advanced", "Repair the username builder", "This program should make a username from a full name: the first name in lower case plus the first three letters of the last name in lower case. It has three bugs: the stripped name isn't stored, the last name includes the space, and a method is missing its brackets. Fix it so it prints:\n\n```\nFull name:  Ada Lovelace \nUsername: adalov\nLength: 6\n```",
         requirements=["Fix every bug.", "Keep the `.find()` approach."], constraints=TESTRULES, stdin=" Ada Lovelace \n",
         starter='full = input("Full name: ")\nfull.strip()\nfirst = full[:full.find(" ")]\nlast = full[full.find(" "):]\nuser = first.lower + last[:3].lower()\nprint("Username:", user)\nprint("Length:", len(user))\n',
         solution='full = input("Full name: ")\nfull = full.strip()\nfirst = full[:full.find(" ")]\nlast = full[full.find(" ") + 1:]\nuser = first.lower() + last[:3].lower()\nprint("Username:", user)\nprint("Length:", len(user))',
         out="Full name:  Ada Lovelace\nUsername: adalov\nLength: 6",
         tests=[T("works for Grace Hopper", "run_program('Grace Hopper\\n')", "Full name: Grace Hopper\nUsername: gracehop\nLength: 8", hidden=True),
                T("uses find", "_calls('find') >= 2", True, hidden=True)],
         hints=["full = full.strip()", "Start the last name one after the space."]),
]

PROJECT = project(
    "Text Analyser",
    "Build a tool that reads a piece of text and a word to search for, then reports statistics, search results and several transformed versions of the text. It brings together everything from Module 5: creating, indexing, slicing, methods, formatting, f-strings, searching and splitting/joining.",
    objectives=[
        "Measure text with `len()`, `.split()` and `.count()`.",
        "Search text case-insensitively with `.find()`, `in` and `.count()`.",
        "Transform text with slicing, methods, split and join.",
        "Lay out a report with format specs and a constant width.",
    ],
    requirements=[
        "Starts with a docstring and has at least three comments.",
        "A constant `WIDTH = 32` used for every border and for the stat columns.",
        "Asks for the text and the search word with the prompts shown below, stripping both.",
        "The title line is ` TEXT ANALYSER ` centred in `WIDTH` with `=` as the fill.",
        "Stat lines put the label left-aligned and the value right-aligned so each line is exactly `WIDTH` characters (`f\"{label:<20}{value:>12}\"`).",
        "Vowels are counted case-insensitively. Longest and shortest words use `max()` and `min()` with `key=len` (the first one wins a tie).",
        "Search results ignore case: the position (`-1` when missing), whether it was found and how many times.",
        "Palindrome means the text reads the same backwards once spaces are removed and it is lower-cased.",
        "No `if` or loops. The output matches the expected output exactly, for any input.",
    ],
    features=[
        "Two questions.",
        "A centred title between borders.",
        "Five statistics in neat columns.",
        "Three search results.",
        "Five transformations.",
    ],
    steps=[
        "Create `text_analyser.py`: a docstring, then `WIDTH = 32`.",
        "Read the text and the word with `input(...).strip()`; make lower-case copies for searching.",
        "Split the text into words once and reuse the list.",
        "Print the title with `f\"{' TEXT ANALYSER ':=^{WIDTH}}\"` between `=` borders.",
        "Print the statistics with one column spec.",
        "Print the search results using the lower-case copies.",
        "Print the transformations: upper, title, words reversed, snake case and the palindrome check.",
        "Test with the sample, a word that isn't there, and a one-word text.",
    ],
    expected=D('''
        Text: Never odd or even
        Search for: EVEN
        ================================
        ======== TEXT ANALYSER =========
        ================================
        Characters                    17
        Words                          4
        Vowels                         6
        Longest word               Never
        Shortest word                 or
        --------------------------------
        Search: even
        Position: 13
        Found: True
        Times: 1
        --------------------------------
        Upper: NEVER ODD OR EVEN
        Title: Never Odd Or Even
        Reversed words: even or odd Never
        Snake case: never_odd_or_even
        Palindrome: True
        ================================
    ''').rstrip("\n"),
    testing=[
        "Run with `Never odd or even` and `EVEN` and compare every line with the expected output.",
        "Search for a word that isn't there: Position must be -1, Found False and Times 0.",
        "Try a one-word text such as `Racecar`: the longest and shortest word are the same word.",
        "Submit: sample tests check the first lines and the line count; hidden tests run your program with other answers and check its structure.",
    ],
    assessment=[
        "Correct output for the sample input (40%).",
        "Correct output for other inputs (25%).",
        "String tools and format specs used as required (20%).",
        "Docstring, comments, the constant and clean layout (15%).",
        "Pass mark: all tests pass.",
    ],
    constraints=["Use only what Modules 1 to 5 taught (no `if` or loops)."],
    stdin="Never odd or even\nEVEN\n",
    starter='"""text_analyser.py: statistics, search and transformations for a piece of text."""\n\n# Constants\nWIDTH = 32\n\n# Your code here\n',
    solution='''"""text_analyser.py: statistics, search and transformations for a piece of text."""

# Constants
WIDTH = 32

# Questions
text = input("Text: ").strip()
word = input("Search for: ").strip()
lower = text.lower()
target = word.lower()
words = text.split()
border = "=" * WIDTH
line = "-" * WIDTH

# Title
print(border)
print(f"{' TEXT ANALYSER ':=^{WIDTH}}")
print(border)

# Statistics: label left, value right, WIDTH in total
vowels = lower.count("a") + lower.count("e") + lower.count("i") + lower.count("o") + lower.count("u")
print(f"{'Characters':<20}{len(text):>12}")
print(f"{'Words':<20}{len(words):>12}")
print(f"{'Vowels':<20}{vowels:>12}")
print(f"{'Longest word':<20}{max(words, key=len):>12}")
print(f"{'Shortest word':<20}{min(words, key=len):>12}")
print(line)

# Search (case-insensitive)
print("Search:", target)
print("Position:", lower.find(target))
print("Found:", target in lower)
print("Times:", lower.count(target))
print(line)

# Transformations
squashed = lower.replace(" ", "")
print("Upper:", text.upper())
print("Title:", text.title())
print("Reversed words:", " ".join(words[::-1]))
print("Snake case:", "_".join(lower.split()))
print("Palindrome:", squashed == squashed[::-1])
print(border)''',
    tests=[T("works when the word is missing", "run_program('The cat sat\\ndog\\n').split(chr(10))[11:15]",
             ["Search: dog", "Position: -1", "Found: False", "Times: 0"], hidden=True),
           T("works for one word", "run_program('Racecar\\nCAR\\n').split(chr(10))[5:]",
             ["Characters                     7", "Words                          1", "Vowels                         3", "Longest word             Racecar", "Shortest word            Racecar",
              "--------------------------------", "Search: car", "Position: 4", "Found: True", "Times: 1", "--------------------------------",
              "Upper: RACECAR", "Title: Racecar", "Reversed words: Racecar", "Snake case: racecar", "Palindrome: True", "================================"], hidden=True),
           T("starts with a docstring", "isinstance(_tree().body[0], __import__('ast').Expr) and isinstance(_tree().body[0].value.value, str)", True, hidden=True),
           T("three comments", "_comments() >= 3", True, hidden=True),
           T("uses WIDTH", "'WIDTH' in _assigned() and not _quoted('=====')", True, hidden=True),
           T("no if or loops", "_has('If') or _has('IfExp') or _has('For') or _has('While')", False, hidden=True)],
    hints=["words = text.split()", "f\"{'Words':<20}{len(words):>12}\"", "squashed = lower.replace(\" \", \"\")"],
)

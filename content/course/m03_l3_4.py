"""Module 03, lessons 3-4: String and Boolean."""
from lib import *

STR = ["Use what Modules 1-2 taught plus strings: quotes, escapes, `+`, `*`, `len()`, indexing with `[ ]`, `in`, `str()`, `ord()` and `chr()`.",
       "Spelling, spaces and capital letters in the output must match exactly."]
BOOL = ["Use what Modules 1-2 taught plus booleans: `True`, `False`, comparisons (`== != < > <= >=`), `and`, `or`, `not` and `bool()`.",
        "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]

L3 = lesson(
    title="String",
    minutes=50,
    objectives=[
        "Create strings with single, double and triple quotes, including empty strings.",
        "Measure a string with `len()` and read single characters with indexes, including negative ones.",
        "Join and repeat strings with `+` and `*`, and check for a piece of text with `in`.",
        "Explain that strings are immutable.",
        "Know that strings are Unicode, and use `ord()` and `chr()`.",
    ],
    intro=P("""
        Names, messages, passwords, emails, whole books: text is everywhere in programs. Python's type for text is `str`, short for **string**, because a string is a sequence of characters strung together.

        You've printed strings since your first program. Now you'll look at them as a **data type**: how they are stored, how to measure them, how to pick out a single character, and the one rule that surprises beginners: a string can never be changed in place. Module 5 then goes deeper, with slicing, methods and formatting.
    """),
    definition=P("""
        A **string** is an ordered, immutable sequence of Unicode characters. Its type is `str`.

        - Write strings in single or double quotes: `'Ana'` or `"Ana"`. Triple quotes (`\"\"\"...\"\"\"`) allow several lines.
        - `""` is the **empty string**: a string with no characters.
        - Each character has a position, its **index**, starting at 0: in `"cat"`, `"c"` is at index 0.
        - **Immutable** means a string can't be changed after it's created; you make a new string instead.
    """),
    why=P("""
        - **Talking to people.** Every message, label and menu a program shows is a string.
        - **Input is text.** Everything typed by a user or read from a file arrives as a string.
        - **Data.** Names, addresses, IDs and DNA sequences are stored as strings.
        - **Safety.** Because strings never change, they can be shared and reused safely.
    """),
    how=P("""
        Python stores a string as a sequence of **code points**, the numbers Unicode gives to every character in every language: `"A"` is 65, `"é"` is 233, `"😀"` is 128512. `ord()` gives the number for a character and `chr()` the character for a number.

        Indexes count from the start (0, 1, 2…) or from the end (-1 is the last character, -2 the one before). Reading an index that doesn't exist raises `IndexError`.

        Operations never change the original: `"hi" + "!"` creates a new string `"hi!"`. Trying to change a character, such as `word[0] = "C"`, raises `TypeError: 'str' object does not support item assignment`.
    """),
    syntax=dict(
        code=D('''
            name = "Ana"                  # double quotes
            greeting = 'Hello'            # single quotes
            quote = "It's fine"           # an apostrophe inside double quotes
            empty = ""                    # no characters at all

            print(len(name))              # 3
            print(name[0], name[-1])      # A a   first and last character
            print(greeting + ", " + name) # Hello, Ana
            print("-" * 10)               # ----------
            print("na" in "banana")       # True
            print(ord("A"), chr(66))      # 65 B
        '''),
        notes=[
            "Single and double quotes make the same kind of string; choose the one that avoids escaping.",
            "Indexes start at 0; `-1` is the last character.",
            "`+` joins strings; `*` repeats one.",
            "Strings can't be changed: build a new one instead.",
        ],
    ),
    explanation=[
        dict(heading="Quotes", body=P("""
            `'Ana'` and `"Ana"` are identical. Use double quotes when the text has an apostrophe (`"It's"`) and single quotes when it has double quotes (`'She said "hi"'`). Otherwise, escape with a backslash: `'It\\'s'`.

            Triple quotes (`\"\"\"` or `'''`) keep line breaks, which is handy for long messages and docstrings.
        """)),
        dict(heading="Length and indexes", body=P("""
            `len("Python")` is 6. The indexes of `"Python"` are 0 to 5, so `"Python"[0]` is `"P"` and `"Python"[5]` is `"n"`.

            Negative indexes count from the end: `[-1]` is always the last character, whatever the length. `"Python"[6]` raises `IndexError: string index out of range`.
        """)),
        dict(heading="Joining, repeating and searching", body=P("""
            `+` joins (concatenates) strings: `"snow" + "man"` is `"snowman"`. Both sides must be strings, so numbers need `str()` first.

            `*` repeats: `"ab" * 3` is `"ababab"`.

            `in` checks whether one string appears inside another: `"cat" in "concatenate"` is `True`. It's case-sensitive.
        """)),
        dict(heading="Immutability", body=P("""
            You can't change a character inside a string. To "change" one, build a new string and assign it to the variable:

            ```
            word = "cat"
            word = "b" + word[1] + word[2]   # "bat"
            ```

            The old string `"cat"` is untouched; the name `word` now refers to the new string.
        """)),
        dict(heading="Unicode", body=P("""
            Python 3 strings can hold any character from any language, plus emoji. `len()` counts characters, not bytes: `len("café")` is 4.

            `ord(character)` gives its Unicode number and `chr(number)` gives the character back. Capital letters A to Z are 65 to 90; lower case a to z are 97 to 122.
        """)),
    ],
    examples=[
        example("Making strings", '''
            first = "Ana"
            motto = 'Keep it "simple"'
            empty = ""
            print(first, motto)
            print(len(empty))
        ''', 'Ana Keep it "simple"\n0', [
            "Double quotes.",
            "Single quotes let the text contain double quotes.",
            "The empty string: no characters.",
            "Both strings printed with a space between.",
            "The empty string has length 0.",
        ]),
        example("Indexes from both ends", '''
            word = "Python"
            print(word[0], word[1])
            print(word[-1], word[-2])
            print(len(word))
        ''', "P y\nn o\n6", [
            "A six-character string.",
            "Indexes start at 0: P is first, y is second.",
            "Negative indexes count from the end: n is last, o is second-last.",
            "Six characters, so the last positive index is 5.",
        ]),
        example("Joining and repeating", '''
            name = "Bo"
            line = "=" * 8
            print(line)
            print("Hi " + name + "!")
            print(line)
        ''', "========\nHi Bo!\n========", [
            "A short name.",
            "`*` repeats the character 8 times.",
            "The top border.",
            "`+` joins three strings into one.",
            "The bottom border.",
        ]),
        example("Searching with in", '''
            email = "ana@example.com"
            print("@" in email)
            print("Ana" in email)
        ''', "True\nFalse", [
            "An email address.",
            "The @ sign appears, so True.",
            "`in` is case-sensitive: \"Ana\" with a capital A isn't there.",
        ]),
        example("Characters are numbers underneath", '''
            print(ord("A"), ord("a"))
            print(chr(9731))
            print(len("café"))
        ''', "65 97\n☃\n4", [
            "Every character has a Unicode number: A is 65, a is 97.",
            "chr() turns a number back into a character: 9731 is a snowman.",
            "len() counts characters, so the é counts as one.",
        ]),
    ],
    applications=[
        dict(title="User interfaces", body="Labels, buttons and messages are strings, often built by joining text with user data."),
        dict(title="Validation", body="Forms check text with `in` and `len()`: is there an @ in the email, is the password long enough?"),
        dict(title="Bioinformatics", body="DNA is stored as strings of the letters A, C, G and T, and analysed character by character."),
        dict(title="Internationalisation", body="Unicode strings let one program show Japanese, Arabic and emoji side by side."),
    ],
    comparison=dict(
        title="Ways to write a string",
        intro="All four make a `str`; choose the one that fits the text.",
        columns=["Form", "Example", "Use it when"],
        rows=[
            ["Double quotes", "`\"It's here\"`", "The text has apostrophes"],
            ["Single quotes", "`'She said \"hi\"'`", "The text has double quotes"],
            ["Triple quotes", "`\"\"\"Line 1\nLine 2\"\"\"`", "The text spans several lines; docstrings"],
            ["Escapes", "`\"Tab\\there\"`", "You need special characters such as `\\n`, `\\t`, `\\\\`"],
            ["Empty", "`\"\"`", "A string with no characters yet"],
        ],
    ),
    mistakes=[
        mistake("Counting indexes from 1", '''
            word = "cat"
            print(word[1])   # a, not c
        ''', '''
            word = "cat"
            print(word[0])   # c
        ''', "Indexes start at 0. The first character is `[0]`; the last is `[-1]`."),
        mistake("Index past the end", '''
            word = "cat"
            print(word[3])
        ''', '''
            word = "cat"
            print(word[-1])
        ''', "A 3-character string has indexes 0 to 2: `[3]` raises `IndexError`."),
        mistake("Changing a character", '''
            word = "cat"
            word[0] = "b"
        ''', '''
            word = "cat"
            word = "b" + word[1] + word[2]
        ''', "Strings are immutable: `TypeError: 'str' object does not support item assignment`. Build a new string."),
        mistake("Mismatched quotes", '''
            print('It's raining')
        ''', '''
            print("It's raining")
        ''', "The apostrophe ends the single-quoted string early: SyntaxError. Use double quotes."),
    ],
    best=[
        "Pick the quote style that avoids escaping.",
        "Use `[-1]` for the last character instead of `[len(s) - 1]`.",
        "Use `in` to check whether text contains something.",
        "Remember indexes run from 0 to `len(s) - 1`.",
        "Treat strings as unchangeable: assign the new string to a variable.",
    ],
    summary=[
        "`str` holds text: an immutable sequence of Unicode characters.",
        "Quotes can be single, double or triple; `\"\"` is empty.",
        "`len()` counts characters; `s[0]` is the first, `s[-1]` the last.",
        "`+` joins, `*` repeats, `in` searches.",
        "`ord()` and `chr()` convert between characters and their Unicode numbers.",
    ],
    quiz=[
        output('''
            word = "Python"
            print(word[0], word[-1])
        ''', ["P n", "y n", "P o"], 0, "[0] is the first character and [-1] the last.",
            whys={1: "Indexes start at 0, so [0] is P.", 2: "[-1] is the last character, n."}, topic="Length and indexes"),
        choice("What is `len(\"hello world\")`?", ["11", "10", "2", "12"], 0, "The space counts as a character: 5 + 1 + 5.",
               whys={1: "Don't forget the space.", 2: "len() counts characters, not words.", 3: "There are no quotes or hidden characters to count."}, topic="Length and indexes"),
        output('''
            print("ab" * 3 + "!")
        ''', ["ababab!", "ab3!", "ab!ab!ab!"], 0, "* happens first, then + adds the !.",
            whys={1: "* repeats the string.", 2: "* is done before +, so ! is added once."}, topic="Joining and repeating"),
        output('''
            print("Cat" in "concatenate")
        ''', ["False", "True", "Cat"], 0, "in is case-sensitive; only lower-case cat appears.",
            whys={1: "Capital C doesn't match lower-case c.", 2: "in gives True or False."}, topic="Searching with in"),
        error('''
            word = "dog"
            word[0] = "f"
            print(word)
        ''', 1, "Strings are immutable: TypeError.", raises="TypeError", topic="Immutability"),
        error('''
            name = "Ana"
            print(name[0])
            print(name[3])
        ''', 2, "Indexes of a 3-character string are 0-2: IndexError.", raises="IndexError", topic="Length and indexes"),
        blanks("Complete the code so it prints `B`.", '''
            print(___(66))
        ''', ["chr", "ord", "str", "len"], ["chr"], "chr() turns a Unicode number into a character.", expect="B", topic="Unicode"),
        match([["len(s)", "Number of characters"], ["s[0]", "First character"], ["s[-1]", "Last character"], ['""', "The empty string"]],
              prompt="Match each piece of code to its meaning.", topic="Length and indexes"),
        arrange("Arrange the lines so the program prints `bat`.", ['word = "cat"', 'word = "b" + word[1] + word[2]', "print(word)"],
                "Build a new string from pieces of the old one.", expect="bat", topic="Immutability"),
        write("With `city = \"Lima\"`, print its length.", "4", '''
            city = "Lima"
            print(len(city))
        ''', "print(len(city))", starter='city = "Lima"\n', topic="Length and indexes"),
    ],
    tasks=[
        task("easy", "Quotes inside quotes", "Print these two lines, choosing quote styles so no backslashes are needed:\n\n```\nIt's a sunny day\nShe said \"Python is fun\"\n```",
             requirements=["No backslashes."], constraints=STR, starter="",
             solution='print("It\'s a sunny day")\nprint(\'She said "Python is fun"\')', out="It's a sunny day\nShe said \"Python is fun\"",
             tests=[T("no backslashes", "chr(92) in _SOURCE", False)], hints=["Use double quotes around text with an apostrophe.", "Use single quotes around text with double quotes."]),
        task("easy", "First and last", "With `word = \"elephant\"`, print its first and last characters and its length:\n\n```\nFirst: e\nLast: t\nLength: 8\n```",
             requirements=["Use indexes and `len()`."], constraints=STR, starter='word = "elephant"\n',
             solution='word = "elephant"\nprint("First:", word[0])\nprint("Last:", word[-1])\nprint("Length:", len(word))', out="First: e\nLast: t\nLength: 8",
             tests=[T("uses len", "_calls('len')", 1, hidden=True)], hints=["word[0]", "word[-1]"]),
        task("easy", "Banner", "With `title = \"MENU\"`, print it between two lines of 12 `*` characters:\n\n```\n************\nMENU\n************\n```",
             requirements=["Borders made with `*` repetition."], constraints=STR, starter='title = "MENU"\n',
             solution='title = "MENU"\nprint("*" * 12)\nprint(title)\nprint("*" * 12)', out="************\nMENU\n************",
             tests=[T("borders by repetition", "_quoted('****')", False, hidden=True)], hints=["\"*\" * 12", "Print the title between the borders."]),
        task("easy", "Full name", "Join `first = \"Grace\"` and `last = \"Hopper\"` with `+` into a variable `full`, then print it and its length:\n\n```\nGrace Hopper\n12\n```",
             requirements=["Create `full` with `+`."], constraints=STR, starter='first = "Grace"\nlast = "Hopper"\n',
             solution='first = "Grace"\nlast = "Hopper"\nfull = first + " " + last\nprint(full)\nprint(len(full))', out="Grace Hopper\n12",
             tests=[T("creates full", "'full' in _assigned()", True)], hints=["Add a space between the names.", "len(full)"]),
        task("easy", "Letter codes", "Print the Unicode numbers of `\"Z\"` and `\"z\"`, then the character with code 9829:\n\n```\n90 122\n♥\n```",
             requirements=["Use `ord()` and `chr()`."], constraints=STR, starter="",
             solution='print(ord("Z"), ord("z"))\nprint(chr(9829))', out="90 122\n♥", tests=[T("uses ord and chr", "_calls('ord') == 2 and _calls('chr') == 1", True, hidden=True)],
             hints=["ord(\"Z\")", "chr(9829)"]),
        task("intermediate", "Initials", "Ask for a first and last name and print the initials:\n\n```\nFirst name: Ada\nLast name: Lovelace\nInitials: AL\n```",
             requirements=["Use indexes."], constraints=STR + INP, starter="", stdin="Ada\nLovelace\n",
             solution='first = input("First name: ")\nlast = input("Last name: ")\nprint("Initials:", first[0] + last[0])', out="First name: Ada\nLast name: Lovelace\nInitials: AL", sample_lines=2,
             tests=[T("works for Alan Turing", "run_program('Alan\\nTuring\\n')", "First name: Alan\nLast name: Turing\nInitials: AT", hidden=True)],
             hints=["first[0] is the first letter.", "Join the two letters with +."]),
        task("intermediate", "Email check", "Ask for an email address and print whether it contains `@` and whether it contains a `.`:\n\n```\nEmail: ana@example.com\nHas @: True\nHas a dot: True\n```",
             requirements=["Use `in`."], constraints=STR + INP, starter="", stdin="ana@example.com\n",
             solution='email = input("Email: ")\nprint("Has @:", "@" in email)\nprint("Has a dot:", "." in email)', out="Email: ana@example.com\nHas @: True\nHas a dot: True",
             tests=[T("works for a bad address", "run_program('ana.example\\n')", "Email: ana.example\nHas @: False\nHas a dot: True", hidden=True)],
             hints=["\"@\" in email", "\".\" in email"]),
        task("intermediate", "Change the first letter", "Strings can't be changed, so build a new one. With `word = \"mice\"`, make `new_word` with `\"r\"` instead of the first letter (use `word[1]`, `word[2]` and `word[3]`):\n\n```\nmice -> rice\n```",
             requirements=["Don't assign to `word[0]`.", "Build `new_word` from pieces of `word`."], constraints=STR, starter='word = "mice"\n',
             solution='word = "mice"\nnew_word = "r" + word[1] + word[2] + word[3]\nprint(word, "->", new_word)', out="mice -> rice",
             tests=[T("builds new_word", "'new_word' in _assigned()", True), T("doesn't type rice", "_quoted('rice')", False, hidden=True)],
             hints=["\"r\" + word[1] + ...", "The original word stays the same."]),
        task("intermediate", "Password length", "Ask for a password and print its length and whether it has at least 8 characters:\n\n```\nPassword: sunflower\nLength: 9\nLong enough: True\n```",
             requirements=["Use `len()` and `>=`."], constraints=STR + INP, starter="", stdin="sunflower\n",
             solution='password = input("Password: ")\nprint("Length:", len(password))\nprint("Long enough:", len(password) >= 8)', out="Password: sunflower\nLength: 9\nLong enough: True",
             tests=[T("works for a short one", "run_program('abc\\n')", "Password: abc\nLength: 3\nLong enough: False", hidden=True)],
             hints=["len(password)", "len(password) >= 8 gives True or False."]),
        task("intermediate", "Multi-line poem", "Store this poem in one triple-quoted string `poem` and print it, then its length:\n\n```\nRoses are red\nViolets are blue\n30\n```\n\n(The line break counts as a character.)",
             requirements=["One triple-quoted string."], constraints=STR, starter="",
             solution='poem = """Roses are red\nViolets are blue"""\nprint(poem)\nprint(len(poem))', out="Roses are red\nViolets are blue\n30",
             tests=[T("uses triple quotes", "'\"\"\"' in _SOURCE or \"'''\" in _SOURCE", True, hidden=True)], hints=["\"\"\"Roses are red\nViolets are blue\"\"\"", "len(poem)"]),
        task("advanced", "Middle character", "Ask for a word with an odd number of letters and print its middle character, using `len()` and `//`:\n\n```\nWord: rocket\nMiddle: k\n```\n\nFor even lengths, `len(word) // 2` gives the second of the two middle letters, as above.",
             requirements=["Use `len(word) // 2` as the index."], constraints=STR + INP, starter="", stdin="rocket\n",
             solution='word = input("Word: ")\nprint("Middle:", word[len(word) // 2])', out="Word: rocket\nMiddle: k",
             tests=[T("works for level", "run_program('level\\n')", "Word: level\nMiddle: v", hidden=True), T("works for a", "run_program('a\\n')", "Word: a\nMiddle: a", hidden=True)],
             hints=["len(word) // 2 is the middle index.", "word[len(word) // 2]"]),
        task("advanced", "Next letter", "Ask for a single letter and print the next letter in the alphabet using `ord()` and `chr()`:\n\n```\nLetter: g\nNext: h\n```",
             requirements=["Use `ord()` and `chr()`."], constraints=STR + INP, starter="", stdin="g\n",
             solution='letter = input("Letter: ")\nprint("Next:", chr(ord(letter) + 1))', out="Letter: g\nNext: h",
             tests=[T("works for A", "run_program('A\\n')", "Letter: A\nNext: B", hidden=True)], hints=["ord(letter) + 1", "chr(...) turns it back into a letter."]),
        task("advanced", "Underline a title", "Ask for a title and print it underlined with `=` signs exactly as long as the title:\n\n```\nTitle: Python Data Types\nPython Data Types\n=================\n```",
             requirements=["Use `len()` and `*`."], constraints=STR + INP, starter="", stdin="Python Data Types\n",
             solution='title = input("Title: ")\nprint(title)\nprint("=" * len(title))', out="Title: Python Data Types\nPython Data Types\n=================",
             tests=[T("works for Hi", "run_program('Hi\\n')", "Title: Hi\nHi\n==", hidden=True)], hints=["\"=\" * len(title)", "Print the title, then the line."]),
        task("debugging", "Fix: the apostrophe", "This program stops with a `SyntaxError`. Fix it so it prints:\n\n```\nDon't panic\n```",
             requirements=["Keep the apostrophe."], constraints=STR, starter="print('Don't panic')\n",
             solution='print("Don\'t panic")', out="Don't panic", hints=["The apostrophe ends the string early.", "Use double quotes."]),
        task("debugging", "Fix: the last letter", "This should print the last letter of any word but crashes with `IndexError`. Fix it:\n\n```\nLast letter: n\n```",
             requirements=["Work for a word of any length."], constraints=STR, starter='word = "Python"\nprint("Last letter:", word[len(word)])\n',
             solution='word = "Python"\nprint("Last letter:", word[-1])', out="Last letter: n",
             tests=[T("no len(word) index", "'[len(word)]' in _SOURCE", False, hidden=True)], hints=["The last index is len(word) - 1.", "word[-1] is simpler."]),
        task("real-world", "Username maker", "A sign-up form builds a username from the first 3 letters of the first name, the first letter of the surname and the birth year's last two digits. Ask for all three and print:\n\n```\nFirst name: Maria\nSurname: Lopez\nBirth year: 1998\nUsername: MarL98\n```",
             requirements=["Use indexes.", "Keep the year as text and take its last two characters."], constraints=STR + INP, starter="", stdin="Maria\nLopez\n1998\n",
             solution='first = input("First name: ")\nsurname = input("Surname: ")\nyear = input("Birth year: ")\nusername = first[0] + first[1] + first[2] + surname[0] + year[-2] + year[-1]\nprint("Username:", username)',
             out="First name: Maria\nSurname: Lopez\nBirth year: 1998\nUsername: MarL98", sample_lines=2,
             tests=[T("works for Tom Hanks 2004", "run_program('Tom\\nHanks\\n2004\\n')", "First name: Tom\nSurname: Hanks\nBirth year: 2004\nUsername: TomH04", hidden=True)],
             hints=["first[0] + first[1] + first[2]", "year[-2] + year[-1] are the last two digits."]),
    ],
    challenge=challenge("Easy", "Name card",
        "Ask for a name and print it in a box that fits it exactly. The box's inner width is the name's length plus 2 spaces:\n\n```\nName: Ana\n+-----+\n| Ana |\n+-----+\n```",
        requirements=["Use `len()`, `*` and `+`.", "Works for any name."], constraints=STR + INP, starter="", stdin="Ana\n",
        solution='name = input("Name: ")\nborder = "+" + "-" * (len(name) + 2) + "+"\nprint(border)\nprint("| " + name + " |")\nprint(border)', out="Name: Ana\n+-----+\n| Ana |\n+-----+",
        tests=[T("works for Alexandra", "run_program('Alexandra\\n')", "Name: Alexandra\n+-----------+\n| Alexandra |\n+-----------+", hidden=True)],
        hints=["The border has len(name) + 2 dashes.", "\"| \" + name + \" |\""]),
)

L4 = lesson(
    title="Boolean",
    minutes=45,
    objectives=[
        "Use the two boolean values `True` and `False`, and the type `bool`.",
        "Make booleans with comparisons: `== != < > <= >=`.",
        "Combine booleans with `and`, `or` and `not`.",
        "Predict truthiness: which values `bool()` turns into `False`.",
        "Know that booleans are integers underneath: `True + True` is 2.",
    ],
    intro=P("""
        Is the password long enough? Is the user an adult? Is the basket empty? Programs ask yes-or-no questions all the time, and the answers are **booleans**: `True` or `False`.

        Booleans are the simplest type, with just two values, yet every decision a program makes depends on them. In Module 6 you'll use them in `if` statements; here you'll learn to create them, combine them and predict them.
    """),
    definition=P("""
        A **boolean** is a value that is either `True` or `False`. Its type is `bool`, named after the mathematician George Boole.

        - `True` and `False` are keywords and must start with a capital letter.
        - A **comparison** such as `age >= 18` produces a boolean.
        - `and`, `or` and `not` combine booleans.
        - Every value has a **truthiness**: `bool(value)` says whether Python treats it as true or false.
    """),
    why=P("""
        - **Decisions.** `if`, `while` and filters all depend on booleans.
        - **Validation.** Forms check many conditions: long enough, contains @, not empty.
        - **Flags and settings.** `dark_mode = True` and `is_logged_in = False` describe a program's state.
        - **Counting.** Because `True` counts as 1, adding booleans counts how many conditions are met.
    """),
    how=P("""
        Comparisons compare two values and give a `bool`:

        - `==` equal, `!=` not equal, `<` `>` `<=` `>=` for order.
        - Strings compare letter by letter by Unicode number, so `"apple" < "banana"` is `True` and `"Zoo" < "apple"` is `True` (capitals come first).

        Logical operators:

        - `a and b` is `True` only if both are true.
        - `a or b` is `True` if at least one is true.
        - `not a` flips the value.

        `bool` is a subtype of `int`: `True == 1` and `False == 0`, so `True + True` is `2`.
    """),
    syntax=dict(
        code=D('''
            is_raining = True
            has_umbrella = False

            age = 20
            print(age >= 18)                     # True
            print(age == 21, age != 21)          # False True

            print(is_raining and has_umbrella)   # False
            print(is_raining or has_umbrella)    # True
            print(not has_umbrella)              # True

            print(bool(0), bool(""), bool("hi")) # False False True
            print(True + True)                   # 2
        '''),
        notes=[
            "`True` and `False` start with capital letters.",
            "`==` compares; `=` assigns.",
            "Zero, empty strings and `None` are falsy; almost everything else is truthy.",
            "`not` is done first, then `and`, then `or`.",
        ],
    ),
    explanation=[
        dict(heading="True and False", body=P("""
            Booleans are written `True` and `False`, without quotes. `true` (lower case) is just an undefined name and gives `NameError`; `"True"` with quotes is a string, not a boolean.

            Name boolean variables like questions: `is_adult`, `has_paid`, `can_edit`.
        """)),
        dict(heading="Comparisons", body=P("""
            Comparisons work on numbers (`3 < 5`) and on strings (`"a" < "b"`). `==` checks equality, and you can compare an `int` with a `float`: `2 == 2.0` is `True`.

            Comparisons can be chained like in maths: `0 <= score <= 100` means `0 <= score and score <= 100`.
        """)),
        dict(heading="and, or, not", body=P("""
            | a | b | a and b | a or b |
            |---|---|---|---|
            | True | True | True | True |
            | True | False | False | True |
            | False | True | False | True |
            | False | False | False | False |

            `not True` is `False` and `not False` is `True`. Python stops evaluating as soon as the answer is known ("short-circuit"): in `False and x`, `x` is never looked at.
        """)),
        dict(heading="Truthiness", body=P("""
            Any value can be treated as true or false. These are **falsy**:

            - `False`, `None`
            - zero: `0`, `0.0`
            - empty collections: `""`, `[]`, `{}`, `()`

            Everything else is **truthy**, including `"False"` (a non-empty string!), `-1` and `" "` (a space). `bool(value)` shows the result.
        """)),
        dict(heading="Booleans are numbers", body=P("""
            `bool` is built on `int`: `True` behaves like 1 and `False` like 0 in arithmetic. That gives a neat trick for counting: `(score1 >= 50) + (score2 >= 50) + (score3 >= 50)` is the number of passes. `isinstance(True, int)` is `True` for the same reason.
        """)),
    ],
    examples=[
        example("Comparisons make booleans", '''
            age = 17
            print(age >= 18)
            print(age == 17)
            print(type(age >= 18))
        ''', "False\nTrue\n<class 'bool'>", [
            "A number to test.",
            "17 isn't 18 or more: False.",
            "== checks equality: True.",
            "The result of a comparison is a bool.",
        ]),
        example("Combining conditions", '''
            has_ticket = True
            is_member = False
            print(has_ticket and is_member)
            print(has_ticket or is_member)
            print(not is_member)
        ''', "False\nTrue\nTrue", [
            "One condition is true...",
            "...and one is false.",
            "and needs both: False.",
            "or needs at least one: True.",
            "not flips False to True.",
        ]),
        example("Comparing strings", '''
            print("apple" < "banana")
            print("Zebra" < "apple")
            print("cat" == "Cat")
        ''', "True\nTrue\nFalse", [
            "a comes before b, so True.",
            "Capital letters (65-90) have smaller codes than lower case (97-122).",
            "Comparison is case-sensitive.",
        ]),
        example("Truthy and falsy", '''
            print(bool(0), bool(42))
            print(bool(""), bool(" "))
            print(bool("False"))
        ''', "False True\nFalse True\nTrue", [
            "Zero is falsy; any other number is truthy.",
            "The empty string is falsy, but a space is a character, so truthy.",
            "Any non-empty string is truthy, even the text \"False\".",
        ]),
        example("Counting with booleans", '''
            a, b, c = 72, 45, 90
            passes = (a >= 50) + (b >= 50) + (c >= 50)
            print("Passed:", passes)
        ''', "Passed: 2", [
            "Three exam scores.",
            "Each comparison is True (1) or False (0); adding counts the Trues.",
            "Two scores are 50 or more.",
        ]),
    ],
    applications=[
        dict(title="Access control", body="`is_admin or is_owner` decides who may edit a document."),
        dict(title="Form validation", body="`len(password) >= 8 and \"@\" in email` checks a sign-up form."),
        dict(title="Feature flags", body="Apps switch features on and off with boolean settings such as `beta_enabled = True`."),
        dict(title="Data filtering", body="In pandas, `df[df.age >= 18]` keeps the rows where a boolean condition is True."),
    ],
    comparison=dict(
        title="Comparison operators",
        intro="Each gives `True` or `False`.",
        columns=["Operator", "Meaning", "Example", "Result"],
        rows=[
            ["`==`", "equal to", "`5 == 5.0`", "True"],
            ["`!=`", "not equal to", "`\"a\" != \"A\"`", "True"],
            ["`<` `>`", "less / greater than", "`3 > 7`", "False"],
            ["`<=` `>=`", "less / greater or equal", "`18 >= 18`", "True"],
            ["chained", "both comparisons", "`0 <= 50 <= 100`", "True"],
        ],
    ),
    mistakes=[
        mistake("Lower-case true", '''
            done = true
        ''', '''
            done = True
        ''', "`true` is not defined: NameError. Booleans start with a capital letter."),
        mistake("= instead of ==", '''
            print(score = 10)
        ''', '''
            print(score == 10)
        ''', "`=` assigns; `==` compares. Inside print() the first is even an error."),
        mistake("Quotes around True", '''
            is_open = "False"
            print(bool(is_open))   # True!
        ''', '''
            is_open = False
            print(bool(is_open))   # False
        ''', "`\"False\"` is a non-empty string, so it's truthy. Use the keyword without quotes."),
        mistake("Comparing input with a number", '''
            age = input("Age: ")
            print(age >= 18)
        ''', '''
            age = int(input("Age: "))
            print(age >= 18)
        ''', "input() gives a string, and `\"20\" >= 18` is a TypeError. Convert first."),
    ],
    best=[
        "Name booleans as yes/no questions: `is_valid`, `has_items`.",
        "Use `==` to compare and `=` to assign.",
        "Use chained comparisons for ranges: `0 <= x <= 100`.",
        "Remember which values are falsy: 0, empty, `None`, `False`.",
        "Never write booleans in quotes.",
    ],
    summary=[
        "`bool` has two values, `True` and `False`.",
        "Comparisons `== != < > <= >=` produce booleans.",
        "`and` needs both, `or` needs one, `not` flips.",
        "Zero, empty values, `None` and `False` are falsy; the rest are truthy.",
        "`True` is 1 and `False` is 0 in arithmetic.",
    ],
    quiz=[
        output('''
            x = 7
            print(x > 5 and x < 10)
        ''', ["True", "False", "7"], 0, "Both comparisons are true, so and gives True.",
            whys={1: "7 > 5 and 7 < 10 are both true.", 2: "and gives a boolean here."}, topic="and, or, not"),
        output('''
            print(not (3 == 3))
        ''', ["False", "True", "3"], 0, "3 == 3 is True, and not flips it.",
            whys={1: "not flips True to False.", 2: "The result is a boolean."}, topic="and, or, not"),
        output('''
            print(bool(""), bool("0"))
        ''', ["False True", "False False", "True True"], 0, "The empty string is falsy; \"0\" has a character, so it's truthy.",
            whys={1: "\"0\" is a non-empty string, so it's truthy.", 2: "The empty string is falsy."}, topic="Truthiness"),
        output('''
            print(True + True + False)
        ''', ["2", "True", "1"], 0, "True is 1 and False is 0.",
            whys={1: "Adding booleans gives an int.", 2: "There are two Trues."}, topic="Booleans are numbers"),
        choice("Which value is **falsy**?", ["0.0", '"False"', "-1", '" "'], 0,
               "Zero in any number type is falsy.",
               whys={1: "A non-empty string is truthy.", 2: "Any non-zero number is truthy.", 3: "A space is a character, so the string isn't empty."}, topic="Truthiness"),
        error('''
            ready = true
            print(ready)
            print(not ready)
        ''', 0, "true isn't defined; the keyword is True: NameError.", raises="NameError", topic="True and False"),
        blanks("Complete the code so it prints `True`: the score is between 0 and 100.", '''
            score = 75
            print(0 <= score ___ 100)
        ''', ["<=", ">=", "==", "and"], ["<="], "A chained comparison: 0 <= score <= 100.", expect="True", topic="Comparisons"),
        match([["and", "True only if both are true"], ["or", "True if at least one is true"], ["not", "Flips the value"], ["==", "Checks equality"]],
              prompt="Match each operator to what it does.", topic="and, or, not"),
        arrange("Arrange the lines so the program prints `True`.", ["age = 25", "has_id = True", "print(age >= 18 and has_id)"],
                "Set both values, then combine them.", expect="True", topic="and, or, not"),
        write("With `temperature = 30`, print whether it is above 25.", "True", '''
            temperature = 30
            print(temperature > 25)
        ''', "print(temperature > 25)", starter="temperature = 30\n", topic="Comparisons"),
    ],
    tasks=[
        task("easy", "Comparisons", "With `a = 12` and `b = 7`, print `a > b`, `a == b` and `a != b`:\n\n```\nTrue\nFalse\nTrue\n```",
             requirements=["Three comparisons."], constraints=BOOL, starter="a = 12\nb = 7\n",
             solution='a = 12\nb = 7\nprint(a > b)\nprint(a == b)\nprint(a != b)', out="True\nFalse\nTrue",
             tests=[T("no typed booleans", "'True' in _SOURCE or 'False' in _SOURCE", False, hidden=True)], hints=["print(a > b)", "!= means not equal."]),
        task("easy", "Flags", "Create `is_logged_in = True` and `is_admin = False`, then print their types and `not is_admin`:\n\n```\n<class 'bool'> <class 'bool'>\nTrue\n```",
             requirements=["Two boolean variables."], constraints=BOOL, starter="",
             solution='is_logged_in = True\nis_admin = False\nprint(type(is_logged_in), type(is_admin))\nprint(not is_admin)', out="<class 'bool'> <class 'bool'>\nTrue",
             tests=[T("uses not", "'not is_admin' in _SOURCE", True, hidden=True)], hints=["No quotes around True.", "not is_admin"]),
        task("easy", "Adult?", "Ask for an age and print whether the person is 18 or older:\n\n```\nAge: 21\nAdult: True\n```",
             requirements=["Convert with `int()`."], constraints=BOOL + INP, starter="", stdin="21\n",
             solution='age = int(input("Age: "))\nprint("Adult:", age >= 18)', out="Age: 21\nAdult: True",
             tests=[T("works for 17", "run_program('17\\n')", "Age: 17\nAdult: False", hidden=True), T("works for 18", "run_program('18\\n')", "Age: 18\nAdult: True", hidden=True)],
             hints=["age >= 18", "print(\"Adult:\", ...)"]),
        task("easy", "Truthy or falsy?", "Print `bool()` of `0`, `7`, `\"\"` and `\"hello\"`, all on one line:\n\n```\nFalse True False True\n```",
             requirements=["Four `bool()` calls."], constraints=BOOL, starter="",
             solution='print(bool(0), bool(7), bool(""), bool("hello"))', out="False True False True", tests=[T("four bool() calls", "_calls('bool')", 4, hidden=True)],
             hints=["bool(0)", "Empty strings are falsy."]),
        task("easy", "True is one", "Print `True + True`, `True * 10` and `False + 5`:\n\n```\n2\n10\n5\n```",
             requirements=["Let Python calculate."], constraints=BOOL, starter="",
             solution='print(True + True)\nprint(True * 10)\nprint(False + 5)', out="2\n10\n5", hints=["True counts as 1.", "False counts as 0."]),
        task("intermediate", "Teen check", "Ask for an age and print whether it's a teenager (13 to 19), using a chained comparison:\n\n```\nAge: 15\nTeenager: True\n```",
             requirements=["Use one chained comparison."], constraints=BOOL + INP, starter="", stdin="15\n",
             solution='age = int(input("Age: "))\nprint("Teenager:", 13 <= age <= 19)', out="Age: 15\nTeenager: True",
             tests=[T("works for 12", "run_program('12\\n')", "Age: 12\nTeenager: False", hidden=True), T("works for 19", "run_program('19\\n')", "Age: 19\nTeenager: True", hidden=True),
                    T("works for 20", "run_program('20\\n')", "Age: 20\nTeenager: False", hidden=True)],
             hints=["13 <= age <= 19", "This means 13 <= age and age <= 19."]),
        task("intermediate", "Ride rules", "A ride needs height of at least 120 cm **and** an adult with the child unless the child is 12 or older. Ask for height and age and print whether they may ride alone:\n\n```\nHeight (cm): 135\nAge: 13\nCan ride alone: True\n```",
             requirements=["Use `and`."], constraints=BOOL + INP, starter="", stdin="135\n13\n",
             solution='height = int(input("Height (cm): "))\nage = int(input("Age: "))\nprint("Can ride alone:", height >= 120 and age >= 12)', out="Height (cm): 135\nAge: 13\nCan ride alone: True", sample_lines=2,
             tests=[T("works for 115 cm, 14", "run_program('115\\n14\\n')", "Height (cm): 115\nAge: 14\nCan ride alone: False", hidden=True),
                    T("works for 140 cm, 10", "run_program('140\\n10\\n')", "Height (cm): 140\nAge: 10\nCan ride alone: False", hidden=True)],
             hints=["height >= 120 and age >= 12", "Both must be true."]),
        task("intermediate", "Weekend", "Ask for a day name and print whether it's the weekend (`Saturday` or `Sunday`):\n\n```\nDay: Sunday\nWeekend: True\n```",
             requirements=["Use `or`."], constraints=BOOL + INP, starter="", stdin="Sunday\n",
             solution='day = input("Day: ")\nprint("Weekend:", day == "Saturday" or day == "Sunday")', out="Day: Sunday\nWeekend: True",
             tests=[T("works for Monday", "run_program('Monday\\n')", "Day: Monday\nWeekend: False", hidden=True), T("works for Saturday", "run_program('Saturday\\n')", "Day: Saturday\nWeekend: True", hidden=True)],
             hints=["day == \"Saturday\" or day == \"Sunday\"", "Compare the whole word each time."]),
        task("intermediate", "Alphabetical order", "Ask for two words and print whether the first comes before the second in dictionary order (compare lower-case letters only):\n\n```\nFirst word: apple\nSecond word: banana\nFirst comes first: True\n```",
             requirements=["Use `<`."], constraints=BOOL + INP, starter="", stdin="apple\nbanana\n",
             solution='first = input("First word: ")\nsecond = input("Second word: ")\nprint("First comes first:", first < second)', out="First word: apple\nSecond word: banana\nFirst comes first: True", sample_lines=2,
             tests=[T("works for pear, kiwi", "run_program('pear\\nkiwi\\n')", "First word: pear\nSecond word: kiwi\nFirst comes first: False", hidden=True)],
             hints=["Strings compare letter by letter.", "first < second"]),
        task("intermediate", "Leap year", "A year is a leap year if it divides by 4 and not by 100, **or** it divides by 400. Ask for a year and print whether it's a leap year:\n\n```\nYear: 2024\nLeap year: True\n```",
             requirements=["Use `%`, `and`, `or`."], constraints=BOOL + INP, starter="", stdin="2024\n",
             solution='year = int(input("Year: "))\nprint("Leap year:", (year % 4 == 0 and year % 100 != 0) or year % 400 == 0)', out="Year: 2024\nLeap year: True",
             tests=[T("works for 1900", "run_program('1900\\n')", "Year: 1900\nLeap year: False", hidden=True), T("works for 2000", "run_program('2000\\n')", "Year: 2000\nLeap year: True", hidden=True),
                    T("works for 2023", "run_program('2023\\n')", "Year: 2023\nLeap year: False", hidden=True)],
             hints=["year % 4 == 0 means divisible by 4.", "(year % 4 == 0 and year % 100 != 0) or year % 400 == 0"]),
        task("advanced", "Count the passes", "Ask for three test scores and print how many are 50 or more, by adding booleans:\n\n```\nScore 1: 72\nScore 2: 45\nScore 3: 90\nPassed: 2\n```",
             requirements=["Add three comparisons."], constraints=BOOL + INP, starter="", stdin="72\n45\n90\n",
             solution='a = int(input("Score 1: "))\nb = int(input("Score 2: "))\nc = int(input("Score 3: "))\nprint("Passed:", (a >= 50) + (b >= 50) + (c >= 50))', out="Score 1: 72\nScore 2: 45\nScore 3: 90\nPassed: 2", sample_lines=2,
             tests=[T("works for 50, 50, 49", "run_program('50\\n50\\n49\\n')", "Score 1: 50\nScore 2: 50\nScore 3: 49\nPassed: 2", hidden=True)],
             hints=["(a >= 50) is True or False.", "Add the three comparisons together."]),
        task("advanced", "Strong password", "A strong password has at least 8 characters, is not `\"password\"` and contains a digit `\"1\"`, `\"2\"` or `\"3\"`. Ask for one and print each check and the overall result:\n\n```\nPassword: sun123flower\nLong: True\nNot common: True\nHas 1/2/3: True\nStrong: True\n```",
             requirements=["Store each check in a boolean variable.", "Combine them with `and`."], constraints=BOOL + STR + INP, starter="", stdin="sun123flower\n",
             solution='password = input("Password: ")\nis_long = len(password) >= 8\nnot_common = password != "password"\nhas_digit = "1" in password or "2" in password or "3" in password\nprint("Long:", is_long)\nprint("Not common:", not_common)\nprint("Has 1/2/3:", has_digit)\nprint("Strong:", is_long and not_common and has_digit)',
             out="Password: sun123flower\nLong: True\nNot common: True\nHas 1/2/3: True\nStrong: True", sample_lines=2,
             tests=[T("works for password", "run_program('password\\n')", "Password: password\nLong: True\nNot common: False\nHas 1/2/3: False\nStrong: False", hidden=True),
                    T("works for abc2", "run_program('abc2\\n')", "Password: abc2\nLong: False\nNot common: True\nHas 1/2/3: True\nStrong: False", hidden=True)],
             hints=["is_long = len(password) >= 8", "\"1\" in password or \"2\" in password or \"3\" in password"]),
        task("advanced", "Short-circuit", "Show that `and` stops early. Print `False and (1 / 0 == 0)`, then `True or (1 / 0 == 0)`. Neither crashes, because Python never evaluates the division:\n\n```\nFalse\nTrue\n```",
             requirements=["Keep the division by zero in both lines."], constraints=BOOL, starter="",
             solution='print(False and (1 / 0 == 0))\nprint(True or (1 / 0 == 0))', out="False\nTrue",
             tests=[T("keeps the division", "_SOURCE.count('1 / 0')", 2)], hints=["False and ... is already False.", "True or ... is already True."]),
        task("debugging", "Fix: lower-case true", "This program stops with a `NameError`. Fix it so it prints:\n\n```\nTrue\nFalse\n```",
             requirements=["Keep the variable `is_open`."], constraints=BOOL, starter='is_open = true\nprint(is_open)\nprint(not is_open)\n',
             solution='is_open = True\nprint(is_open)\nprint(not is_open)', out="True\nFalse", hints=["Booleans start with a capital letter.", "True"]),
        task("debugging", "Fix: the text comparison", "This crashes with `TypeError` when comparing the input with 100. Fix it:\n\n```\nScore: 120\nNew record: True\n```",
             requirements=["Keep the prompt."], constraints=BOOL + INP, starter='score = input("Score: ")\nprint("New record:", score > 100)\n', stdin="120\n",
             solution='score = int(input("Score: "))\nprint("New record:", score > 100)', out="Score: 120\nNew record: True",
             tests=[T("works for 99", "run_program('99\\n')", "Score: 99\nNew record: False", hidden=True)], hints=["input() returns a string.", "Convert with int()."]),
        task("real-world", "Free delivery", "A shop gives free delivery when the basket is 50 or more **or** the customer is a member. Ask for the basket total (decimal) and member status (`yes`/`no`) and print:\n\n```\nBasket total: 42.5\nMember (yes/no): yes\nMember: True\nFree delivery: True\n```",
             requirements=["Turn the answer into a boolean with `==`.", "Combine with `or`."], constraints=BOOL + INP, starter="", stdin="42.5\nyes\n",
             solution='total = float(input("Basket total: "))\nis_member = input("Member (yes/no): ") == "yes"\nprint("Member:", is_member)\nprint("Free delivery:", total >= 50 or is_member)',
             out="Basket total: 42.5\nMember (yes/no): yes\nMember: True\nFree delivery: True", sample_lines=2,
             tests=[T("works for 42.5, no", "run_program('42.5\\nno\\n')", "Basket total: 42.5\nMember (yes/no): no\nMember: False\nFree delivery: False", hidden=True),
                    T("works for 50, no", "run_program('50\\nno\\n')", "Basket total: 50\nMember (yes/no): no\nMember: False\nFree delivery: True", hidden=True)],
             hints=["is_member = input(...) == \"yes\"", "total >= 50 or is_member"]),
    ],
    challenge=challenge("Intermediate", "Triangle checker",
        "Three lengths make a triangle only if each is shorter than the sum of the other two. Ask for three whole lengths and print whether they make a triangle, and whether it is equilateral (all equal):\n\n```\nSide a: 3\nSide b: 4\nSide c: 5\nTriangle: True\nEquilateral: False\n```",
        requirements=["Use comparisons with `and`.", "A chained `==` for equilateral."], constraints=BOOL + INP, starter="", stdin="3\n4\n5\n",
        solution='a = int(input("Side a: "))\nb = int(input("Side b: "))\nc = int(input("Side c: "))\nprint("Triangle:", a < b + c and b < a + c and c < a + b)\nprint("Equilateral:", a == b == c)',
        out="Side a: 3\nSide b: 4\nSide c: 5\nTriangle: True\nEquilateral: False", sample_lines=2,
        tests=[T("works for 1, 2, 3", "run_program('1\\n2\\n3\\n')", "Side a: 1\nSide b: 2\nSide c: 3\nTriangle: False\nEquilateral: False", hidden=True),
               T("works for 6, 6, 6", "run_program('6\\n6\\n6\\n')", "Side a: 6\nSide b: 6\nSide c: 6\nTriangle: True\nEquilateral: True", hidden=True)],
        hints=["a < b + c and b < a + c and c < a + b", "a == b == c"]),
)

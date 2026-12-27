"""Module 05, lessons 1-2: String creation and Indexing."""
from lib import *

CRE = ["Use what you know so far plus quotes, triple quotes, escape sequences, raw strings, `str()`, `+`, `*` and `len()`.",
       "Spelling, spaces and capital letters in the output must match exactly."]
IDX = ["Use what you know so far plus indexing with `[ ]` (positive and negative). No slicing (`[a:b]`) yet.",
       "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]

L1 = lesson(
    title="String creation",
    minutes=45,
    objectives=[
        "Create strings with single, double and triple quotes.",
        "Put quotes inside strings without breaking them.",
        "Use escape sequences such as `\\n`, `\\t` and `\\\\`.",
        "Write raw strings for text full of backslashes.",
        "Build strings from other values with `str()`, `+` and `*`.",
    ],
    intro=P("""
        Text is everywhere in programs: names, messages, file paths, web pages, chat replies. In Python, text is a **string**.

        You've used simple strings since Module 1. This module goes much further: slicing, searching, formatting and changing text. It starts with the different ways to **create** a string, including the special characters that let one string hold quotes, tabs and several lines.
    """),
    definition=P("""
        A **string** (`str`) is a sequence of characters. You create one with a **string literal**: text between quotes.

        - `'single'` and `"double"` quotes make the same kind of string.
        - `\"\"\"triple quotes\"\"\"` (or `'''...'''`) can span several lines.
        - An **escape sequence** starts with a backslash and stands for a special character: `\\n` new line, `\\t` tab, `\\\\` a backslash, `\\'` and `\\"` quotes.
        - A **raw string** `r"..."` treats backslashes as ordinary characters.
        - `str(value)` turns any value into a string.
    """),
    why=P("""
        - **Messages.** Every prompt, label and report is a string.
        - **Real-world text** contains apostrophes, quotes, tabs and line breaks; you need to be able to write them.
        - **File paths and patterns** (Windows paths, regular expressions) are full of backslashes; raw strings keep them readable.
        - **Multi-line text** such as letters, help pages and templates is easiest with triple quotes.
    """),
    how=P("""
        Python reads a string literal from its opening quote to the matching closing quote. Inside, a backslash tells Python that the next character means something special. So `"Line 1\\nLine 2"` holds 13 characters, one of which is a single new-line character.

        Which quotes you use doesn't change the string: `'hi' == "hi"`. Choose the kind that avoids escaping: `"It's"` or `'She said "hi"'`.

        Triple-quoted strings keep their line breaks and indentation exactly as typed.

        A raw string `r"C:\\new"` keeps the backslash and the `n` as two characters. (A raw string can't end with a single backslash.)

        Two literals written next to each other are joined automatically: `"Py" "thon"` is `"Python"`. This is handy for splitting a long string over lines inside brackets.
    """),
    syntax=dict(
        code=D(r'''
            a = 'single quotes'
            b = "double quotes"
            c = """triple quotes
            can span lines"""
            d = "It's \"quoted\""          # escaped double quotes
            e = "Tab:\tNew line:\nEnd"     # escape sequences
            f = r"C:\new\table"            # raw: backslashes kept
            g = str(42) + "!" * 3          # "42!!!"
            h = ""                         # the empty string
        '''),
        notes=[
            "Choose the quote type that avoids escaping.",
            "`\\n` is one character: a line break.",
            "Use raw strings for Windows paths and regular expressions.",
            "`\"\"` is a valid string with length 0.",
        ],
    ),
    explanation=[
        dict(heading="Single, double and triple quotes", body=P("""
            `'...'` and `"..."` are interchangeable; PEP 8 just asks you to be consistent. Triple quotes `\"\"\"...\"\"\"` let a string run over several lines, and are also used for docstrings (Module 2).

            ```
            poem = \"\"\"Roses are red,
            Violets are blue.\"\"\"
            ```
        """)),
        dict(heading="Quotes inside strings", body=P("""
            A string ends at the next quote of the same kind, so `'It's'` breaks: Python sees `'It'` and then stray text. Three fixes:

            - use the other kind of quote: `"It's"`
            - escape the quote: `'It\\'s'`
            - use triple quotes: `\"\"\"She said "it's fine"\"\"\"`
        """)),
        dict(heading="Escape sequences", body=P("""
            | Sequence | Means |
            |---|---|
            | `\\n` | new line |
            | `\\t` | tab |
            | `\\\\` | one backslash |
            | `\\'` | single quote |
            | `\\"` | double quote |
            | `\\u00e9` | the Unicode character with code 00e9 (é) |

            Each sequence counts as **one** character in `len()`.
        """)),
        dict(heading="Raw strings", body=P("""
            In `"C:\\new"`, Python reads `\\n` as a new line. Prefix the string with `r` to switch escapes off: `r"C:\\new"` is exactly the six characters you typed.

            Raw strings are common for Windows paths and for regular expressions, which use many backslashes.
        """)),
        dict(heading="Building strings from other values", body=P("""
            - `str(x)` converts any value: `str(3.5)` is `"3.5"`.
            - `+` joins strings; `*` repeats one: `"-" * 10`.
            - Adjacent literals join without `+`: `("Hello, " "world")`.

            Module 5's later lessons show more powerful tools: `.join()`, `.format()` and f-strings.
        """)),
    ],
    examples=[
        example("Three kinds of quotes", '''
            a = 'single'
            b = "double"
            c = """triple"""
            print(a, b, c)
        ''', "single double triple", [
            "Single quotes.",
            "Double quotes.",
            "Triple quotes.",
            "All three are ordinary strings.",
        ]),
        example("Quotes inside quotes", r'''
            print("It's fine")
            print('She said "hi"')
            print("It\'s \"escaped\"")
        ''', 'It\'s fine\nShe said "hi"\nIt\'s "escaped"', [
            "Double quotes outside, an apostrophe inside.",
            "Single quotes outside, double quotes inside.",
            "Backslashes escape the quotes.",
        ]),
        example("Escape sequences", r'''
            print("Line 1\nLine 2")
            print("Name:\tAna")
            print("C:\\new")
        ''', "Line 1\nLine 2\nName:\tAna\nC:\\new", [
            "\\n starts a new line.",
            "\\t inserts a tab.",
            "\\\\ prints one backslash.",
        ]),
        example("Multi-line text", '''
            poem = """Roses are red,
            Violets are blue."""
            print(poem)
            print(len(poem))
        ''', "Roses are red,\nViolets are blue.\n32", [
            "Triple quotes start a string that continues...",
            "...onto the next line.",
            "The line break is kept.",
            "14 + 1 (the line break) + 17 characters.",
        ]),
        example("Raw strings and str()", r'''
            print(r"C:\new\table")
            print(str(42) + str(3.5))
        ''', "C:\\new\\table\n423.5", [
            "r switches escapes off, so the backslashes stay.",
            "str() makes text, so + joins it.",
        ]),
    ],
    applications=[
        dict(title="User interfaces", body="Every button label, prompt and error message is a string."),
        dict(title="Files and paths", body="Paths like `r\"C:\\Users\\Ana\"` and file contents are strings."),
        dict(title="Templates", body="Emails, letters and web pages start as multi-line strings."),
        dict(title="Data exchange", body="CSV and JSON data travel as text and are turned into strings in Python."),
    ],
    comparison=dict(
        title="Ways to write a string",
        intro="All of these create `str` values.",
        columns=["Literal", "Good for", "Example"],
        rows=[
            ["`'...'`", "Short text, text with double quotes", "`'Say \"hi\"'`"],
            ["`\"...\"`", "Short text, text with apostrophes", "`\"It's\"`"],
            ["`\"\"\"...\"\"\"`", "Several lines, docstrings", "a letter or help text"],
            ["`r\"...\"`", "Backslashes", "`r\"C:\\new\"`"],
            ["`str(x)`", "Other values as text", "`str(3.5)`"],
        ],
    ),
    mistakes=[
        mistake("Quote clash", r'''
            print('It's sunny')
        ''', r'''
            print("It's sunny")
        ''', "The apostrophe ends the string early: SyntaxError. Switch quote type or escape it."),
        mistake("Accidental escapes in paths", r'''
            print("C:\new_folder")   # a line break!
        ''', r'''
            print(r"C:\new_folder")
        ''', "`\\n` is a new line. Use a raw string or `\\\\`."),
        mistake("Forgetting to close a string", '''
            print("Hello)
        ''', '''
            print("Hello")
        ''', "SyntaxError: unterminated string literal."),
        mistake("Joining a number with +", '''
            print("Age: " + 12)
        ''', '''
            print("Age: " + str(12))
        ''', "`+` only joins strings: TypeError. Convert with `str()`."),
    ],
    best=[
        "Pick one quote style and use it consistently.",
        "Switch quote type instead of escaping when you can.",
        "Use triple quotes for multi-line text.",
        "Use raw strings for paths and patterns.",
        "Convert numbers with `str()` before joining.",
    ],
    summary=[
        "Strings are text, written in single, double or triple quotes.",
        "Escape sequences like `\\n` and `\\t` are single special characters.",
        "Raw strings keep backslashes as typed.",
        "`str()`, `+` and `*` build strings from other values.",
        "Adjacent string literals are joined automatically.",
    ],
    quiz=[
        choice("Which literal can span several lines as typed?", ['"""..."""', '"..."', "'...'", 'r"..."'], 0,
               "Triple quotes keep line breaks.",
               whys={1: "A double-quoted string must end on the same line.", 2: "A single-quoted string must end on the same line.", 3: "Raw strings change backslashes, not lines."}, topic="Single, double and triple quotes"),
        output(r'''
            print("Hi\nthere")
        ''', ["Hi\nthere", "Hi\\nthere", "Hi there"], 0, "\\n is a line break.",
            whys={1: "Without r, \\n is an escape sequence.", 2: "\\n is a new line, not a space."}, topic="Escape sequences"),
        output(r'''
            print(len("a\nb"))
        ''', ["3", "4", "2"], 0, "a, a new line and b: three characters.",
            whys={1: "\\n is one character, not two.", 2: "The new line counts too."}, topic="Escape sequences"),
        output(r'''
            print('It\'s')
        ''', ["It's", "It\\'s", "An error"], 0, "\\' puts an apostrophe inside single quotes.",
            whys={1: "The backslash isn't printed.", 2: "The escaped quote doesn't end the string."}, topic="Quotes inside strings"),
        output(r'''
            print(r"a\nb")
        ''', ["a\\nb", "a\nb", "anb"], 0, "In a raw string the backslash stays.",
            whys={1: "r switches escapes off.", 2: "The backslash is kept."}, topic="Raw strings"),
        error('''
            name = "Ana"
            print('It's Ana')
        ''', 1, "The apostrophe closes the string early.", raises="SyntaxError", topic="Quotes inside strings"),
        blanks("Complete the code so it prints `C:\\new`.", r'''
            text = ___"C:\new"
            print(text)
        ''', ["r", "f", "b", "u"], ["r"], "A raw string keeps \\n as a backslash and an n.", expect="C:\\new", topic="Raw strings"),
        match([["\\n", "New line"], ["\\t", "Tab"], ["\\\\", "Backslash"], ['\\"', "Double quote"]],
              prompt="Match each escape sequence to its character.", topic="Escape sequences"),
        arrange("Arrange the lines so the program prints `Python`.", ['first = "Py"', 'second = "thon"', "print(first + second)"],
                "Make both parts, then join them.", expect="Python", topic="Building strings from other values"),
        write("Print `Hello` and `World` on two lines with one `print()` and `\\n`.", "Hello\nWorld", r'''
            print("Hello\nWorld")
        ''', 'print("Hello\\nWorld")', topic="Escape sequences"),
    ],
    tasks=[
        task("easy", "Both kinds of quote", "Print this exact sentence, which contains both kinds of quote:\n\n```\nShe said \"it's fine\"\n```",
             requirements=["One `print()`."], constraints=CRE, starter="",
             solution=r'''print('She said "it\'s fine"')''', out='She said "it\'s fine"', hints=["Triple quotes can hold both kinds.", "Or escape one kind with a backslash."]),
        task("easy", "Two lines, one print", "With a single `print()` and `\\n`, print:\n\n```\nRoses are red\nViolets are blue\n```",
             requirements=["Exactly one `print()`."], constraints=CRE, starter="",
             solution='print("Roses are red\\nViolets are blue")', out="Roses are red\nViolets are blue", tests=[T("one print", "_calls('print')", 1, hidden=True)], hints=["\\n starts a new line.", "Put it between the two lines."]),
        task("easy", "Tabbed table", "Print a tiny table with `\\t` between the columns:\n\n```\nName\tAge\nAna\t12\n```",
             requirements=["Use `\\t`."], constraints=CRE, starter="",
             solution='print("Name\\tAge")\nprint("Ana\\t12")', out="Name\tAge\nAna\t12", tests=[T("uses tabs", "'\\\\t' in _SOURCE", True, hidden=True)], hints=["\\t is a tab.", "One print per row."]),
        task("easy", "Windows path", "Print this path exactly:\n\n```\nC:\\Users\\Ana\\notes.txt\n```",
             requirements=["Use a raw string or `\\\\`."], constraints=CRE, starter="",
             solution='print(r"C:\\Users\\Ana\\notes.txt")', out="C:\\Users\\Ana\\notes.txt", hints=["\\n in \\notes would be a new line!", "r\"...\""]),
        task("easy", "Counting escapes", "Print the length of `\"a\\tb\\nc\"` and of the raw string `r\"a\\tb\"`:\n\n```\n5 4\n```",
             requirements=["Use `len()`."], constraints=CRE, starter="",
             solution='print(len("a\\tb\\nc"), len(r"a\\tb"))', out="5 4", hints=["Each escape is one character.", "In a raw string, \\t is two characters."]),
        task("intermediate", "Thank-you note", "Ask for a name and print a note built with `+` and `\\n` in one string:\n\n```\nName: Ana\nDear Ana,\n\nThank you for your help.\nBest wishes\n```",
             requirements=["Build one string and print it once."], constraints=CRE + INP, starter="", stdin="Ana\n",
             solution='name = input("Name: ")\nnote = "Dear " + name + ",\\n\\nThank you for your help.\\nBest wishes"\nprint(note)', out="Name: Ana\nDear Ana,\n\nThank you for your help.\nBest wishes",
             tests=[T("works for Bo", "run_program('Bo\\n')", "Name: Bo\nDear Bo,\n\nThank you for your help.\nBest wishes", hidden=True), T("prints once", "_calls('print')", 1, hidden=True)],
             hints=["\\n\\n makes an empty line.", "\"Dear \" + name + \",\\n\\n...\""]),
        task("intermediate", "Quote the speaker", "Ask for a quote and its author. Print the quote in double quotes, then the author on the next line after two spaces and a dash:\n\n```\nQuote: Be kind\nAuthor: Ana\n\"Be kind\"\n  - Ana\n```",
             requirements=["Add the quote marks with strings."], constraints=CRE + INP, starter="", stdin="Be kind\nAna\n",
             solution='quote = input("Quote: ")\nauthor = input("Author: ")\nprint(\'"\' + quote + \'"\')\nprint("  - " + author)', out='Quote: Be kind\nAuthor: Ana\n"Be kind"\n  - Ana', sample_lines=2,
             tests=[T("works for another quote", "run_program('Keep going\\nBo\\n')", 'Quote: Keep going\nAuthor: Bo\n"Keep going"\n  - Bo', hidden=True)],
             hints=["'\"' is a string holding one double quote.", "\"  - \" + author"]),
        task("intermediate", "Join or add", "Ask for two whole numbers. Print them joined as text, then their sum, building each line with `+` and `str()`:\n\n```\nFirst: 12\nSecond: 34\nJoined: 1234\nSum: 46\n```",
             requirements=["Use `+` and `str()`."], constraints=CRE + INP, starter="", stdin="12\n34\n",
             solution='a = input("First: ")\nb = input("Second: ")\nprint("Joined: " + a + b)\nprint("Sum: " + str(int(a) + int(b)))', out="First: 12\nSecond: 34\nJoined: 1234\nSum: 46", sample_lines=2,
             tests=[T("works for 5 and 5", "run_program('5\\n5\\n')", "First: 5\nSecond: 5\nJoined: 55\nSum: 10", hidden=True)], hints=["input() already gives text.", "str(int(a) + int(b))"]),
        task("intermediate", "Empty box", "Ask for a width and draw an empty box with `+`, `-`, `|` and spaces, using `*`:\n\n```\nWidth: 5\n+-----+\n|     |\n+-----+\n```",
             requirements=["Use `*` for the repeated characters."], constraints=CRE + INP, starter="", stdin="5\n",
             solution='w = int(input("Width: "))\nprint("+" + "-" * w + "+")\nprint("|" + " " * w + "|")\nprint("+" + "-" * w + "+")', out="Width: 5\n+-----+\n|     |\n+-----+",
             tests=[T("works for 2", "run_program('2\\n')", "Width: 2\n+--+\n|  |\n+--+", hidden=True)], hints=["\"-\" * w", "\"|\" + \" \" * w + \"|\""]),
        task("intermediate", "Path inspector", "Ask for a file path and print its length and whether it contains a backslash (`\"\\\\\" in path`):\n\n```\nPath: C:\\temp\nLength: 7\nHas a backslash: True\n```",
             requirements=["Write the backslash as `\"\\\\\"`."], constraints=CRE + INP, starter="", stdin="C:\\temp\n",
             solution='path = input("Path: ")\nprint("Length:", len(path))\nprint("Has a backslash:", "\\\\" in path)', out="Path: C:\\temp\nLength: 7\nHas a backslash: True",
             tests=[T("works for notes.txt", "run_program('notes.txt\\n')", "Path: notes.txt\nLength: 9\nHas a backslash: False", hidden=True)],
             hints=["Typed text is never escaped: a typed backslash is one character.", "\"\\\\\" is a string with one backslash."]),
        task("advanced", "Star banner", "Ask for a word and print it in a banner of stars, sized to the word:\n\n```\nWord: Python\n**********\n* Python *\n**********\n```",
             requirements=["Work out the border length from `len()`."], constraints=CRE + INP, starter="", stdin="Python\n",
             solution='word = input("Word: ")\nborder = "*" * (len(word) + 4)\nprint(border)\nprint("* " + word + " *")\nprint(border)', out="Word: Python\n**********\n* Python *\n**********",
             tests=[T("works for Hi", "run_program('Hi\\n')", "Word: Hi\n******\n* Hi *\n******", hidden=True)], hints=["The middle line is len(word) + 4 characters.", "\"*\" * (len(word) + 4)"]),
        task("advanced", "Unicode escapes", "Print `café` using the escape `\\u00e9` and its length, then the Greek letter pi using `\\N{GREEK SMALL LETTER PI}`:\n\n```\ncafé 4\nπ\n```",
             requirements=["Use both escapes; don't type é or π."], constraints=CRE, starter="",
             solution='word = "caf\\u00e9"\nprint(word, len(word))\nprint("\\N{GREEK SMALL LETTER PI}")', out="café 4\nπ",
             tests=[T("uses escapes", "'é' not in _SOURCE and 'π' not in _SOURCE", True, hidden=True)], hints=["\"caf\\u00e9\"", "\\N{...} uses the character's name."]),
        task("advanced", "Joined without +", "Build `message` from three string literals placed next to each other inside brackets, over three lines, with no `+`:\n\n```\nPython joins these\n```",
             requirements=["No `+`.", "Three literals on separate lines."], constraints=CRE, starter="",
             solution='message = ("Python "\n           "joins "\n           "these")\nprint(message)', out="Python joins these",
             tests=[T("no +", "'+' in _SOURCE", False, hidden=True), T("three lines", "len(_SOURCE.strip().splitlines()) >= 4", True, hidden=True)], hints=["(\"Python \" \"joins \" \"these\")", "Spaces belong inside the quotes."]),
        task("debugging", "Fix: quote clash", "This doesn't run. Fix it:\n\n```\nIt's sunny\n```",
             requirements=["Keep the text."], constraints=CRE, starter="print('It's sunny')\n",
             solution='print("It\'s sunny")', out="It's sunny", hints=["The apostrophe ends the string.", "Use double quotes outside."]),
        task("debugging", "Fix: the surprise line break", "This prints the path on two lines. Fix it:\n\n```\nC:\\new_folder\n```",
             requirements=["Keep the path."], constraints=CRE, starter='print("C:\\new_folder")\n',
             solution='print(r"C:\\new_folder")', out="C:\\new_folder", hints=["\\n is a new line.", "Use a raw string."]),
        task("real-world", "Address label", "Ask for a name, a street and a city. Build one label string with `\\n` between the lines, print it, then print how many characters it has:\n\n```\nName: Ana Silva\nStreet: 12 Rose Lane\nCity: Leeds\nAna Silva\n12 Rose Lane\nLeeds\nCharacters: 28\n```",
             requirements=["Build the label as one string."], constraints=CRE + INP, starter="", stdin="Ana Silva\n12 Rose Lane\nLeeds\n",
             solution='name = input("Name: ")\nstreet = input("Street: ")\ncity = input("City: ")\nlabel = name + "\\n" + street + "\\n" + city\nprint(label)\nprint("Characters:", len(label))',
             out="Name: Ana Silva\nStreet: 12 Rose Lane\nCity: Leeds\nAna Silva\n12 Rose Lane\nLeeds\nCharacters: 28", sample_lines=2,
             tests=[T("works for a short address", "run_program('Bo\\n1 A St\\nYork\\n')", "Name: Bo\nStreet: 1 A St\nCity: York\nBo\n1 A St\nYork\nCharacters: 14", hidden=True)],
             hints=["name + \"\\n\" + street + ...", "Each \\n counts as one character."]),
    ],
    challenge=challenge("Easy", "Speech bubble",
        "Ask for something to say and draw a speech bubble around it, sized to the text:\n\n```\nSay: Hi!\n _____\n< Hi! >\n -----\n```",
        requirements=["Size the lines with `len()`."], constraints=CRE + INP, starter="", stdin="Hi!\n",
        solution='text = input("Say: ")\nprint(" " + "_" * (len(text) + 2))\nprint("< " + text + " >")\nprint(" " + "-" * (len(text) + 2))', out="Say: Hi!\n _____\n< Hi! >\n -----",
        tests=[T("works for Hello there", "run_program('Hello there\\n')", "Say: Hello there\n _____________\n< Hello there >\n -------------", hidden=True)],
        hints=["The bubble is len(text) + 2 wide.", "\" \" + \"_\" * (len(text) + 2)"]),
)

L2 = lesson(
    title="Indexing",
    minutes=40,
    objectives=[
        "Get one character from a string with an index.",
        "Count positions from 0, and from the end with negative indexes.",
        "Work out the last and middle positions with `len()`.",
        "Recognise `IndexError` and why it happens.",
        "Explain why you can't change a character in a string.",
    ],
    intro=P("""
        A string is a row of characters, one after another, like beads on a thread. Often you need just one of them: the first letter of a name for initials, the last character of a code to check it, the digit in a particular position.

        **Indexing** picks out one character by its position. You saw it briefly in Module 3; this lesson makes it second nature.
    """),
    definition=P("""
        Every character in a string has an **index**, its position number.

        - Indexes start at **0**: the first character is `s[0]`.
        - The last character is `s[len(s) - 1]`.
        - **Negative indexes** count from the end: `s[-1]` is the last character, `s[-2]` the one before it.
        - Using an index that doesn't exist raises `IndexError`.

        ```
         P   y   t   h   o   n
         0   1   2   3   4   5
        -6  -5  -4  -3  -2  -1
        ```
    """),
    why=P("""
        - **Initials and codes.** The first letter of a name, the check digit of a code.
        - **Validation.** Does this ID start with a letter? Is the last character a digit?
        - **Reading formats.** Picking the parts of a date like `2026-12-17` or a time like `09:45`.
        - **Foundations.** Slicing (next lesson), lists and loops all build on indexes.
    """),
    how=P("""
        `s[i]` returns a **new string** of length 1 holding the character at position i. Python has no separate "character" type.

        Valid indexes run from `0` to `len(s) - 1`, and from `-1` down to `-len(s)`. A negative index `-k` means `len(s) - k`.

        The index can be any expression that gives an `int`: `s[len(s) // 2]`, `s[n - 1]`. A float or a string index raises `TypeError`.

        Strings are **immutable**: `s[0] = "J"` raises `TypeError: 'str' object does not support item assignment`. To "change" a string, build a new one (slicing and methods in the next lessons make this easy).
    """),
    syntax=dict(
        code=D('''
            word = "Python"
            print(word[0])                # P   first
            print(word[3])                # h   fourth
            print(word[-1])               # n   last
            print(word[-2])               # o   second to last
            print(word[len(word) - 1])    # n   last, the long way
            print(word[len(word) // 2])   # h   middle

            # word[6]       IndexError: string index out of range
            # word[0] = "J" TypeError: strings can't be changed
        '''),
        notes=[
            "The first index is 0, not 1.",
            "`-1` is the easiest way to get the last character.",
            "The index must be an int.",
            "Indexing gives a new one-character string.",
        ],
    ),
    explanation=[
        dict(heading="Counting from zero", body=P("""
            The index is how many characters come **before** this one. The first character has none before it, so its index is 0. This is why the last index is `len(s) - 1`: in `"Python"` (6 characters) it's 5.
        """)),
        dict(heading="Negative indexes", body=P("""
            Counting from the end is so common that Python supports it directly. `s[-1]` is the last character, whatever the length. `s[-len(s)]` is the first.

            Think of `s[-k]` as `s[len(s) - k]`.
        """)),
        dict(heading="Calculated indexes", body=P("""
            Any whole-number expression works as an index:

            ```
            s[len(s) // 2]   # middle (for odd lengths)
            s[n - 1]         # the n-th character, counting from 1
            s[int(text)]     # an index typed by the user
            ```
        """)),
        dict(heading="IndexError", body=P("""
            Asking for a position that isn't there raises `IndexError: string index out of range`. Common causes: using `len(s)` instead of `len(s) - 1`, counting from 1, or indexing an empty string (`""[0]`).
        """)),
        dict(heading="Strings can't change", body=P("""
            Because strings are immutable, you can read `s[0]` but not assign to it. Build a new string instead:

            ```
            name = "jane"
            name = name[0].upper() + name[1] + name[2] + name[3]   # "Jane"
            ```

            Slicing (next lesson) and `.capitalize()` (lesson 4) do this far more neatly.
        """)),
    ],
    examples=[
        example("Counting from zero", '''
            word = "Python"
            print(word[0], word[1], word[5])
        ''', "P y n", [
            "Six characters, indexes 0 to 5.",
            "The first, second and last characters.",
        ]),
        example("Negative indexes", '''
            word = "Python"
            print(word[-1], word[-2], word[-6])
        ''', "n o P", [
            "The same word.",
            "Last, second to last, and the first (6 from the end).",
        ]),
        example("Last and middle", '''
            text = "racecar"
            print(text[len(text) - 1])
            print(text[len(text) // 2])
        ''', "r\ne", [
            "Seven characters.",
            "Index 6, the last.",
            "7 // 2 is 3: the middle character.",
        ]),
        example("Characters are strings", '''
            c = "Python"[0]
            print(c, type(c).__name__, len(c))
        ''', "P str 1", [
            "Index straight into a literal.",
            "The result is a string of length 1.",
        ]),
        example("Initials", '''
            first = input("First name: ")
            last = input("Last name: ")
            print("Initials:", first[0] + last[0])
        ''', "First name: Ada\nLast name: Lovelace\nInitials: AL", [
            "Read the first name.",
            "Read the last name.",
            "Join the first character of each.",
        ], stdin="Ada\nLovelace\n"),
    ],
    applications=[
        dict(title="Codes and IDs", body="Product codes, postcodes and serial numbers often have meaning in particular positions."),
        dict(title="Formatting names", body="Initials, short names and capital letters use the first character."),
        dict(title="Dates and times", body="Fixed formats like `YYYY-MM-DD` put each part at known indexes."),
        dict(title="Games", body="Word games check particular letters, such as the first and last."),
    ],
    comparison=dict(
        title="Positive and negative indexes",
        intro="Two ways to reach the same character in `\"Python\"`.",
        columns=["Character", "Positive", "Negative"],
        rows=[
            ["P", "`0`", "`-6`"],
            ["y", "`1`", "`-5`"],
            ["h", "`3`", "`-3`"],
            ["o", "`4`", "`-2`"],
            ["n", "`5`", "`-1`"],
        ],
    ),
    mistakes=[
        mistake("Using len(s) as an index", '''
            print(word[len(word)])
        ''', '''
            print(word[len(word) - 1])   # or word[-1]
        ''', "The last index is one less than the length: IndexError otherwise."),
        mistake("Counting from 1", '''
            print("Second letter:", word[2])
        ''', '''
            print("Second letter:", word[1])
        ''', "Index 2 is the third character."),
        mistake("Changing a character", '''
            name[0] = "J"
        ''', '''
            name = "J" + name[1] + name[2] + name[3]
        ''', "Strings are immutable: TypeError. Build a new string."),
        mistake("A text index", '''
            pos = input("Position: ")
            print(word[pos])
        ''', '''
            pos = int(input("Position: "))
            print(word[pos])
        ''', "Indexes must be ints: TypeError."),
    ],
    best=[
        "Use `s[-1]` for the last character.",
        "Remember the last positive index is `len(s) - 1`.",
        "Convert typed positions with `int()`.",
        "Check the length before indexing text that might be short or empty.",
        "Build new strings instead of trying to change characters.",
    ],
    summary=[
        "`s[i]` gives the character at index i, counting from 0.",
        "Negative indexes count from the end: `s[-1]` is the last.",
        "Valid indexes: `0` to `len(s) - 1` and `-1` to `-len(s)`.",
        "A missing index raises `IndexError`.",
        "Strings are immutable: you can read characters but not change them.",
    ],
    quiz=[
        choice("What is the index of the first character of a string?", ["0", "1", "-1", "It depends on the length"], 0,
               "Python counts from 0.",
               whys={1: "1 is the second character.", 2: "-1 is the last character.", 3: "The first index is always 0."}, topic="Counting from zero"),
        output('''
            print("hello"[1])
        ''', ["e", "h", "l"], 0, "Index 1 is the second character.",
            whys={1: "h is at index 0.", 2: "l is at index 2."}, topic="Counting from zero"),
        output('''
            print("hello"[-1])
        ''', ["o", "h", "An error"], 0, "-1 is the last character.",
            whys={1: "h is the first character.", 2: "Negative indexes are allowed."}, topic="Negative indexes"),
        output('''
            s = "abc"
            print(s[len(s) - 1])
        ''', ["c", "b", "An error"], 0, "len(s) - 1 is 2, the last index.",
            whys={1: "2 is the index of c.", 2: "2 is a valid index."}, topic="Calculated indexes"),
        output('''
            print("12345"[2] * 2)
        ''', ["33", "6", "4"], 0, "Index 2 is the text \"3\", and text * 2 repeats it.",
            whys={1: "The character is text, not a number.", 2: "Index 2 is the third character, 3."}, topic="Calculated indexes"),
        error('''
            s = "cat"
            print(s[3])
        ''', 1, "\"cat\" has indexes 0 to 2.", raises="IndexError", topic="IndexError"),
        blanks("Complete the code so it prints `n`.", '''
            print("Python"[___])
        ''', ["-1", "6", "1", "0"], ["-1"], "-1 is the last character.", expect="n", topic="Negative indexes"),
        match([["s[0]", "First character"], ["s[-1]", "Last character"], ["s[1]", "Second character"], ["s[-2]", "Second to last character"]],
              prompt="Match each index to the character it gives.", topic="Negative indexes"),
        arrange("Arrange the lines so the program prints `H`.", ['word = "Hello"', "first = word[0]", "print(first)"],
                "Store the word, take index 0, then print it.", expect="H", topic="Counting from zero"),
        write("Print the last character of `\"Python\"` using a negative index.", "n", '''
            print("Python"[-1])
        ''', 'print("Python"[-1])', topic="Negative indexes"),
    ],
    tasks=[
        task("easy", "First and last", "With `word = \"banana\"`, print its first and last characters:\n\n```\nb a\n```",
             requirements=["Use indexes 0 and -1."], constraints=IDX, starter='word = "banana"\n',
             solution='word = "banana"\nprint(word[0], word[-1])', out="b a", hints=["word[0]", "word[-1]"]),
        task("easy", "Third from each end", "With `word = \"Python\"`, print the third character and the third from the end:\n\n```\nt h\n```",
             requirements=["One positive and one negative index."], constraints=IDX, starter='word = "Python"\n',
             solution='word = "Python"\nprint(word[2], word[-3])', out="t h", hints=["The third character has index 2.", "word[-3]"]),
        task("easy", "Using len()", "With `s = \"Indexing\"`, print the last character using `len()`, and the first using `-len(s)`:\n\n```\ng I\n```",
             requirements=["Use `len()` in both indexes."], constraints=IDX, starter='s = "Indexing"\n',
             solution='s = "Indexing"\nprint(s[len(s) - 1], s[-len(s)])', out="g I", tests=[T("uses len", "_calls('len')", 2, hidden=True)], hints=["s[len(s) - 1]", "s[-len(s)]"]),
        task("easy", "Digits in a code", "With `code = \"A7X93\"`, print the characters at indexes 1 and 3 joined, then their sum as numbers:\n\n```\n79\n16\n```",
             requirements=["Use indexes; convert with `int()` for the sum."], constraints=IDX, starter='code = "A7X93"\n',
             solution='code = "A7X93"\nprint(code[1] + code[3])\nprint(int(code[1]) + int(code[3]))', out="79\n16", hints=["code[1] is the text \"7\".", "int(code[1]) + int(code[3])"]),
        task("easy", "Middle letter", "With `word = \"level\"`, print its middle letter using `len(word) // 2`:\n\n```\nv\n```",
             requirements=["Calculate the index."], constraints=IDX, starter='word = "level"\n',
             solution='word = "level"\nprint(word[len(word) // 2])', out="v", tests=[T("calculated", "_calls('len')", 1, hidden=True)], hints=["len(word) // 2 is 2.", "word[len(word) // 2]"]),
        task("intermediate", "Three initials", "Ask for a first, middle and last name and print the initials with dots:\n\n```\nFirst name: Ana\nMiddle name: Maria\nLast name: Torres\nInitials: A.M.T.\n```",
             requirements=["Use index 0 of each name."], constraints=IDX + INP, starter="", stdin="Ana\nMaria\nTorres\n",
             solution='first = input("First name: ")\nmiddle = input("Middle name: ")\nlast = input("Last name: ")\nprint("Initials:", first[0] + "." + middle[0] + "." + last[0] + ".")', out="First name: Ana\nMiddle name: Maria\nLast name: Torres\nInitials: A.M.T.", sample_lines=2,
             tests=[T("works for J R Tolkien", "run_program('John\\nRonald\\nTolkien\\n')", "First name: John\nMiddle name: Ronald\nLast name: Tolkien\nInitials: J.R.T.", hidden=True)], hints=["first[0]", "Join with \".\""]),
        task("intermediate", "Same at both ends?", "Ask for a word and print its first and last letters and whether they're the same:\n\n```\nWord: tomato\nFirst: t\nLast: o\nSame: False\n```",
             requirements=["Use indexes 0 and -1."], constraints=IDX + INP, starter="", stdin="tomato\n",
             solution='word = input("Word: ")\nprint("First:", word[0])\nprint("Last:", word[-1])\nprint("Same:", word[0] == word[-1])', out="Word: tomato\nFirst: t\nLast: o\nSame: False",
             tests=[T("works for level", "run_program('level\\n')", "Word: level\nFirst: l\nLast: l\nSame: True", hidden=True)], hints=["word[0] == word[-1]", "Compare the two characters."]),
        task("intermediate", "The n-th character", "Ask for some text and a position counted from 1, and print the character there:\n\n```\nText: Python\nPosition: 3\nCharacter: t\n```",
             requirements=["Convert the position to an index."], constraints=IDX + INP, starter="", stdin="Python\n3\n",
             solution='text = input("Text: ")\nn = int(input("Position: "))\nprint("Character:", text[n - 1])', out="Text: Python\nPosition: 3\nCharacter: t", sample_lines=2,
             tests=[T("works for position 5", "run_program('hello\\n5\\n')", "Text: hello\nPosition: 5\nCharacter: o", hidden=True), T("works for position 1", "run_program('xyz\\n1\\n')", "Text: xyz\nPosition: 1\nCharacter: x", hidden=True)],
             hints=["Position 1 is index 0.", "text[n - 1]"]),
        task("intermediate", "Counting from the end", "Ask for some text and a number n, and print the n-th character from the end:\n\n```\nText: Python\nFrom the end: 2\nCharacter: o\n```",
             requirements=["Use a negative index."], constraints=IDX + INP, starter="", stdin="Python\n2\n",
             solution='text = input("Text: ")\nn = int(input("From the end: "))\nprint("Character:", text[-n])', out="Text: Python\nFrom the end: 2\nCharacter: o", sample_lines=2,
             tests=[T("works for the last", "run_program('hello\\n1\\n')", "Text: hello\nFrom the end: 1\nCharacter: o", hidden=True)], hints=["The last character is text[-1].", "text[-n]"]),
        task("intermediate", "Date parts", "Ask for a date as `YYYY-MM-DD` and print the day and month as numbers, built from the characters at their indexes:\n\n```\nDate: 2026-12-07\nDay: 7\nMonth: 12\n```",
             requirements=["Use indexes and `int()`."], constraints=IDX + INP, starter="", stdin="2026-12-07\n",
             solution='date = input("Date: ")\nprint("Day:", int(date[8] + date[9]))\nprint("Month:", int(date[5] + date[6]))', out="Date: 2026-12-07\nDay: 7\nMonth: 12",
             tests=[T("works for 1999-01-31", "run_program('1999-01-31\\n')", "Date: 1999-01-31\nDay: 31\nMonth: 1", hidden=True)], hints=["The day is at indexes 8 and 9.", "int(\"07\") is 7."]),
        task("advanced", "Mirror ends", "Ask for a word of at least two letters and print whether its first two letters mirror its last two (`word[0] == word[-1]` and `word[1] == word[-2]`):\n\n```\nWord: radar\nMirror ends: True\n```",
             requirements=["Use positive and negative indexes."], constraints=IDX + INP, starter="", stdin="radar\n",
             solution='word = input("Word: ")\nprint("Mirror ends:", word[0] == word[-1] and word[1] == word[-2])', out="Word: radar\nMirror ends: True",
             tests=[T("works for robot", "run_program('robot\\n')", "Word: robot\nMirror ends: False", hidden=True), T("works for abca", "run_program('abca\\n')", "Word: abca\nMirror ends: False", hidden=True),
                    T("works for abba", "run_program('abba\\n')", "Word: abba\nMirror ends: True", hidden=True)],
             hints=["word[1] == word[-2]", "Combine with and."]),
        task("advanced", "The middle", "Ask for a word and print its middle: one letter for odd lengths, two for even lengths. Without `if`, join `word[(len(word) - 1) // 2]` with `word[len(word) // 2]` repeated `(len(word) % 2 == 0)` times:\n\n```\nWord: Python\nMiddle: th\n```",
             requirements=["No `if`."], constraints=IDX + INP, starter="", stdin="Python\n",
             solution='word = input("Word: ")\nn = len(word)\nprint("Middle:", word[(n - 1) // 2] + word[n // 2] * (n % 2 == 0))', out="Word: Python\nMiddle: th",
             tests=[T("odd length", "run_program('level\\n')", "Word: level\nMiddle: v", hidden=True), T("two letters", "run_program('ab\\n')", "Word: ab\nMiddle: ab", hidden=True),
                    T("one letter", "run_program('a\\n')", "Word: a\nMiddle: a", hidden=True), T("no if", "_has('If') or _has('IfExp')", False, hidden=True)],
             hints=["For 6 letters the middle indexes are 2 and 3.", "text * True is the text; text * False is \"\"."]),
        task("advanced", "Shift a letter", "With `ALPHABET = \"abcdefghijklmnopqrstuvwxyz\"`, ask for a lower-case letter and a shift. Print the letter that many places later, wrapping round: `ALPHABET[(ord(letter) - ord(\"a\") + shift) % 26]`:\n\n```\nLetter: x\nShift: 3\nResult: a\n```",
             requirements=["Index into `ALPHABET`."], constraints=IDX + INP, starter='ALPHABET = "abcdefghijklmnopqrstuvwxyz"\n', stdin="x\n3\n",
             solution='ALPHABET = "abcdefghijklmnopqrstuvwxyz"\nletter = input("Letter: ")\nshift = int(input("Shift: "))\nprint("Result:", ALPHABET[(ord(letter) - ord("a") + shift) % 26])', out="Letter: x\nShift: 3\nResult: a", sample_lines=2,
             tests=[T("works for a + 1", "run_program('a\\n1\\n')", "Letter: a\nShift: 1\nResult: b", hidden=True), T("works for m + 13", "run_program('m\\n13\\n')", "Letter: m\nShift: 13\nResult: z", hidden=True),
                    T("works backwards", "run_program('c\\n-3\\n')", "Letter: c\nShift: -3\nResult: z", hidden=True)],
             hints=["ord(letter) - ord(\"a\") is the letter's position.", "% 26 wraps round, even for negative shifts."]),
        task("debugging", "Fix: off by one", "This crashes with `IndexError`. Fix it:\n\n```\nLast: n\n```",
             requirements=["Keep the variable."], constraints=IDX, starter='word = "Python"\nprint("Last:", word[len(word)])\n',
             solution='word = "Python"\nprint("Last:", word[-1])', out="Last: n", hints=["The last index is len(word) - 1.", "Or use -1."]),
        task("debugging", "Fix: a text index", "This crashes with `TypeError: string indices must be integers`. Fix it:\n\n```\nIndex: 2\nCharacter: t\n```",
             requirements=["Keep the prompt."], constraints=IDX + INP, starter='word = "Python"\npos = input("Index: ")\nprint("Character:", word[pos])\n', stdin="2\n",
             solution='word = "Python"\npos = int(input("Index: "))\nprint("Character:", word[pos])', out="Index: 2\nCharacter: t",
             tests=[T("works for -1", "run_program('-1\\n')", "Index: -1\nCharacter: n", hidden=True)], hints=["input() gives text.", "int(input(...))"]),
        task("real-world", "Product code check", "A product code is one letter then four digits, like `B2026`. Ask for a code and print its category (first character) and whether it's valid. Check the length first so short codes don't crash:\n\n```\nCode: B2026\nCategory: B\nValid: True\n```",
             requirements=["Use `len()`, indexes, `.isalpha()` and `.isdigit()`."], constraints=IDX + INP, starter="", stdin="B2026\n",
             solution='code = input("Code: ")\nprint("Category:", code[0])\nprint("Valid:", len(code) == 5 and code[0].isalpha() and code[1].isdigit() and code[2].isdigit() and code[3].isdigit() and code[4].isdigit())',
             out="Code: B2026\nCategory: B\nValid: True",
             tests=[T("works for 2026B", "run_program('2026B\\n')", "Code: 2026B\nCategory: 2\nValid: False", hidden=True), T("works for B20", "run_program('B20\\n')", "Code: B20\nCategory: B\nValid: False", hidden=True),
                    T("works for BX026", "run_program('BX026\\n')", "Code: BX026\nCategory: B\nValid: False", hidden=True)],
             hints=["len(code) == 5 and ...", "code[1].isdigit()"]),
    ],
    challenge=challenge("Intermediate", "Name tag",
        "Ask for a first and last name. Print a short name (first initial, a dot, a space and the last name), a code of both initials, a dash and the total number of letters, and the last letter of each name:\n\n```\nFirst name: Ada\nLast name: Lovelace\nShort name: A. Lovelace\nCode: AL-11\nEnds with: a/e\n```",
        requirements=["Use indexes and `len()`."], constraints=IDX + INP, starter="", stdin="Ada\nLovelace\n",
        solution='first = input("First name: ")\nlast = input("Last name: ")\nprint("Short name:", first[0] + ". " + last)\nprint("Code:", first[0] + last[0] + "-" + str(len(first) + len(last)))\nprint("Ends with:", first[-1] + "/" + last[-1])',
        out="First name: Ada\nLast name: Lovelace\nShort name: A. Lovelace\nCode: AL-11\nEnds with: a/e", sample_lines=2,
        tests=[T("works for Bo Li", "run_program('Bo\\nLi\\n')", "First name: Bo\nLast name: Li\nShort name: B. Li\nCode: BL-4\nEnds with: o/i", hidden=True)],
        hints=["first[0] + \". \" + last", "str(len(first) + len(last))"]),
)

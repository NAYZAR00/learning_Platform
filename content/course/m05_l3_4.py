"""Module 05, lessons 3-4: Slicing and String methods."""
from lib import *

SLC = ["Use what you know so far plus indexing and slicing (`[start:stop:step]`).",
       "Spelling, spaces and capital letters in the output must match exactly."]
MET = ["Use what you know so far plus string methods (`.upper()`, `.strip()`, `.replace()`, `.count()`, `.title()` and the others in this lesson).",
       "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]

L3 = lesson(
    title="Slicing",
    minutes=45,
    objectives=[
        "Take part of a string with `s[start:stop]`.",
        "Leave out start or stop to slice from the beginning or to the end.",
        "Use negative positions in slices.",
        "Skip characters with a step, and reverse a string with `[::-1]`.",
        "Explain why slices never raise `IndexError`.",
    ],
    intro=P("""
        Indexing gives you one character. Very often you want a **piece**: the first three letters of a month, the year from a date, a file name without its extension, the last four digits of a card number.

        **Slicing** cuts a piece out of a string in one step. It's one of Python's most loved features, and it works the same way on lists and tuples later in the course.
    """),
    definition=P("""
        A **slice** `s[start:stop]` is a new string holding the characters from index `start` **up to but not including** index `stop`.

        - Leave out `start` to begin at 0: `s[:3]`.
        - Leave out `stop` to go to the end: `s[3:]`.
        - Negative positions count from the end: `s[-3:]` is the last three characters.
        - A third number is the **step**: `s[::2]` takes every second character, and `s[::-1]` reverses the string.
    """),
    why=P("""
        - **Extracting fields** from fixed formats: dates, times, codes.
        - **Trimming**: dropping a prefix, a suffix or a file extension.
        - **Masking**: showing only the last digits of a card or phone number.
        - **Reversing**: palindromes and puzzles use `[::-1]`.
    """),
    how=P("""
        Think of the positions as falling **between** the characters:

        ```
         | P | y | t | h | o | n |
         0   1   2   3   4   5   6
        -6  -5  -4  -3  -2  -1
        ```

        `s[1:4]` takes everything between gap 1 and gap 4: `"yth"`. The length of a slice is `stop - start` (when both are in range).

        Slices are forgiving: positions past the end are cut back to the end, so `"abc"[1:100]` is `"bc"` and `"abc"[5:]` is `""`. Only single-character **indexing** raises `IndexError`.

        With a negative step, Python walks backwards, so the start should be **after** the stop: `s[4:1:-1]` is `"oht"`. Leaving both out with step -1 gives the whole string reversed.

        A slice always makes a **new** string; the original never changes.
    """),
    syntax=dict(
        code=D('''
            s = "Python"
            s[0:2]     # "Py"      indexes 0 and 1
            s[2:]      # "thon"    from 2 to the end
            s[:4]      # "Pyth"    from the start up to 4
            s[-3:]     # "hon"     the last three
            s[:-1]     # "Pytho"   all but the last
            s[::2]     # "Pto"     every second character
            s[::-1]    # "nohtyP"  reversed
            s[:]       # "Python"  a full copy
        '''),
        notes=[
            "The stop position is not included.",
            "`s[:n] + s[n:]` is always the whole string.",
            "Out-of-range slice positions are cut back; no error.",
            "A negative step walks backwards.",
        ],
    ),
    explanation=[
        dict(heading="Start and stop", body=P("""
            `s[a:b]` includes index `a` and stops **before** index `b`. That makes the arithmetic tidy: `s[0:3]` has 3 characters, and splitting at any point `n` with `s[:n]` and `s[n:]` loses nothing and repeats nothing.
        """)),
        dict(heading="Leaving positions out", body=P("""
            `s[:n]` is the first n characters; `s[n:]` is everything after the first n. `s[:]` is the whole string.

            Combined with negatives: `s[-n:]` is the last n characters and `s[:-n]` drops the last n.
        """)),
        dict(heading="Slices never crash", body=P("""
            | Expression | Result |
            |---|---|
            | `"abc"[3]` | `IndexError` |
            | `"abc"[3:]` | `""` |
            | `"abc"[1:100]` | `"bc"` |
            | `"abc"[2:1]` | `""` (start after stop) |

            This is useful (no crash on short text) and dangerous (a wrong slice quietly gives `""`).
        """)),
        dict(heading="Step", body=P("""
            `s[start:stop:step]` takes every `step`-th character. `"abcdefg"[::3]` is `"adg"`; `"abcdefg"[1::2]` is `"bdf"`.

            A negative step goes right to left: `s[::-1]` reverses. `s[-1:-4:-1]` is the last three characters, backwards.
        """)),
        dict(heading="Building new strings", body=P("""
            Strings can't change, but slices make replacing parts easy:

            ```
            word = "jello"
            word = "h" + word[1:]      # "hello"
            ```
        """)),
    ],
    examples=[
        example("First, middle, last", '''
            s = "Python"
            print(s[:2], s[2:4], s[4:])
        ''', "Py th on", [
            "Six characters.",
            "Indexes 0-1, 2-3 and 4-5.",
        ]),
        example("Negative positions", '''
            file = "report.pdf"
            print(file[-3:])
            print(file[:-4])
        ''', "pdf\nreport", [
            "A file name.",
            "The last three characters: the extension.",
            "Everything except the last four: \".pdf\".",
        ]),
        example("Step and reverse", '''
            s = "abcdefgh"
            print(s[::2], s[1::2])
            print(s[::-1])
        ''', "aceg bdfh\nhgfedcba", [
            "Eight letters.",
            "Even positions, then odd positions.",
            "The whole string, backwards.",
        ]),
        example("Slices are forgiving", '''
            s = "abc"
            print(s[1:100])
            print(len(s[5:]))
        ''', "bc\n0", [
            "Three characters.",
            "100 is cut back to the end.",
            "Starting past the end gives the empty string.",
        ]),
        example("Masking a card number", '''
            card = input("Card: ")
            print("Card: ****" + card[-4:])
        ''', "Card: 4111222233334444\nCard: ****4444", [
            "Read the number as text.",
            "Keep only the last four digits.",
        ], stdin="4111222233334444\n"),
    ],
    applications=[
        dict(title="Dates and times", body="`date[:4]` is the year of `\"2026-12-17\"`; `time[3:]` is the minutes of `\"09:45\"`."),
        dict(title="Privacy", body="Receipts and apps show `\"****\" + card[-4:]`."),
        dict(title="File names", body="Separating the name from the extension."),
        dict(title="Text previews", body="`text[:100]` shows the start of a long message."),
    ],
    comparison=dict(
        title="Indexing or slicing?",
        intro="Both use square brackets.",
        columns=["", "Indexing `s[i]`", "Slicing `s[a:b]`"],
        rows=[
            ["Gives", "One character", "A piece (any length, even 0)"],
            ["Out of range", "`IndexError`", "Cut back, no error"],
            ["Empty string", "`\"\"[0]` crashes", "`\"\"[:3]` is `\"\"`"],
            ["Typical use", "First letter, check digit", "Year, extension, preview"],
        ],
    ),
    mistakes=[
        mistake("Expecting stop to be included", '''
            print("Python"[0:3])   # hoping for "Pyth"
        ''', '''
            print("Python"[0:4])   # "Pyth"
        ''', "The stop position is left out."),
        mistake("Wrong direction with a negative step", '''
            print("Python"[1:4:-1])   # "" (empty)
        ''', '''
            print("Python"[4:1:-1])   # "oht"
        ''', "Going backwards, start must come after stop."),
        mistake("Trying to change a slice", '''
            s[0:2] = "Jy"
        ''', '''
            s = "Jy" + s[2:]
        ''', "Strings are immutable: TypeError. Build a new string."),
        mistake("Silent empty results", '''
            year = date[10:14]   # "" for "2026-12-17"
        ''', '''
            year = date[:4]
        ''', "A wrong slice doesn't crash; it quietly returns `\"\"`. Check your positions."),
    ],
    best=[
        "Remember: start included, stop excluded.",
        "Use `s[:n]` and `s[-n:]` for the first and last n characters.",
        "Use `[::-1]` to reverse.",
        "Prefer slicing to several single indexes joined with `+`.",
        "Check results on short and empty input, since slices don't warn you.",
    ],
    summary=[
        "`s[start:stop]` gives characters from start up to, not including, stop.",
        "Missing start means 0; missing stop means the end.",
        "Negative positions count from the end.",
        "`s[::step]` skips; `s[::-1]` reverses.",
        "Slices never raise `IndexError` and always make a new string.",
    ],
    quiz=[
        output('''
            print("Python"[1:4])
        ''', ["yth", "ytho", "Pyt"], 0, "Indexes 1, 2 and 3.",
            whys={1: "The stop index 4 isn't included.", 2: "Index 1 is y, not P."}, topic="Start and stop"),
        output('''
            print("Python"[-2:])
        ''', ["on", "o", "Pytho"], 0, "The last two characters.",
            whys={1: "Leaving out stop goes to the end.", 2: "That's [:-1]."}, topic="Leaving positions out"),
        output('''
            print("abcdef"[::2])
        ''', ["ace", "bdf", "abc"], 0, "Every second character from index 0.",
            whys={1: "That would be [1::2].", 2: "A step of 2 skips characters."}, topic="Step"),
        output('''
            print("abc"[5:])
        ''', ["Nothing is printed", "An IndexError", "abc"], 0, "A slice past the end is the empty string, so print shows an empty line.",
            whys={1: "Slices never raise IndexError.", 2: "Nothing is left after position 5."}, topic="Slices never crash"),
        choice("Which expression reverses `s`?", ["s[::-1]", "s[-1]", "s[:-1]", "s[-1:]"], 0, "A step of -1 walks backwards over everything.",
               whys={1: "That's only the last character.", 2: "That drops the last character.", 3: "That's only the last character, as a slice."}, topic="Step"),
        error('''
            word = "cat"
            word[0:1] = "b"
            print(word)
        ''', 1, "Strings are immutable; you can't assign to a slice.", raises="TypeError", topic="Building new strings"),
        blanks("Complete the code so it prints `2026`.", '''
            date = "2026-12-17"
            print(date[___])
        ''', [":4", "0:3", "4:", "-4:"], [":4"], "The first four characters.", expect="2026", topic="Leaving positions out"),
        match([["s[:3]", "First three characters"], ["s[-3:]", "Last three characters"], ["s[3:]", "All but the first three"], ["s[:-3]", "All but the last three"]],
              prompt="Match each slice to what it gives.", topic="Leaving positions out"),
        arrange("Arrange the lines so the program prints `hello`.", ['word = "jello"', 'word = "h" + word[1:]', "print(word)"],
                "Make the word, replace the first letter with a slice, print.", expect="hello", topic="Building new strings"),
        write("Print `\"Python\"` reversed using a slice.", "nohtyP", '''
            print("Python"[::-1])
        ''', 'print("Python"[::-1])', topic="Step"),
    ],
    tasks=[
        task("easy", "First three", "With `month = \"December\"`, print its first three letters:\n\n```\nDec\n```",
             requirements=["Use a slice."], constraints=SLC, starter='month = "December"\n',
             solution='month = "December"\nprint(month[:3])', out="Dec", hints=["Leave out the start.", "month[:3]"]),
        task("easy", "Year, month, day", "With `date = \"2026-12-17\"`, print the three parts with slices:\n\n```\n2026 12 17\n```",
             requirements=["Three slices."], constraints=SLC, starter='date = "2026-12-17"\n',
             solution='date = "2026-12-17"\nprint(date[:4], date[5:7], date[8:])', out="2026 12 17", hints=["The month is at indexes 5 and 6.", "date[5:7]"]),
        task("easy", "Extension", "With `file = \"holiday.jpeg\"`, print the name and the extension (the last 4 characters) separately:\n\n```\nholiday\njpeg\n```",
             requirements=["Use negative positions."], constraints=SLC, starter='file = "holiday.jpeg"\n',
             solution='file = "holiday.jpeg"\nprint(file[:-5])\nprint(file[-4:])', out="holiday\njpeg", hints=["The last 5 characters are \".jpeg\".", "file[-4:]"]),
        task("easy", "Backwards", "With `word = \"stressed\"`, print it reversed:\n\n```\ndesserts\n```",
             requirements=["Use a slice with a step."], constraints=SLC, starter='word = "stressed"\n',
             solution='word = "stressed"\nprint(word[::-1])', out="desserts", hints=["A step of -1.", "word[::-1]"]),
        task("easy", "Every other letter", "With `secret = \"Hweolrldo\"`, print the hidden word at the even positions and the one at the odd positions:\n\n```\nHello\nword\n```",
             requirements=["Use steps."], constraints=SLC, starter='secret = "Hweolrldo"\n',
             solution='secret = "Hweolrldo"\nprint(secret[::2])\nprint(secret[1::2])', out="Hello\nword", hints=["secret[::2]", "Start the second at 1."]),
        task("intermediate", "Time parts", "Ask for a time as `HH:MM` and print the hours and minutes as numbers and the total minutes since midnight:\n\n```\nTime: 09:45\nHours: 9\nMinutes: 45\nSince midnight: 585\n```",
             requirements=["Use slices and `int()`."], constraints=SLC + INP, starter="", stdin="09:45\n",
             solution='time = input("Time: ")\nh = int(time[:2])\nm = int(time[3:])\nprint("Hours:", h)\nprint("Minutes:", m)\nprint("Since midnight:", h * 60 + m)', out="Time: 09:45\nHours: 9\nMinutes: 45\nSince midnight: 585",
             tests=[T("works for 23:59", "run_program('23:59\\n')", "Time: 23:59\nHours: 23\nMinutes: 59\nSince midnight: 1439", hidden=True)], hints=["time[:2] and time[3:]", "h * 60 + m"]),
        task("intermediate", "Hide the card", "Ask for a card number and print it with every digit but the last four replaced by `*`:\n\n```\nCard: 4111222233334444\n************4444\n```",
             requirements=["Work out the number of stars with `len()`."], constraints=SLC + INP, starter="", stdin="4111222233334444\n",
             solution='card = input("Card: ")\nprint("*" * (len(card) - 4) + card[-4:])', out="Card: 4111222233334444\n************4444",
             tests=[T("works for 8 digits", "run_program('12345678\\n')", "Card: 12345678\n****5678", hidden=True)], hints=["len(card) - 4 stars.", "card[-4:]"]),
        task("intermediate", "Palindrome check", "Ask for a word and print whether it reads the same backwards:\n\n```\nWord: level\nPalindrome: True\n```",
             requirements=["Compare with the reversed word."], constraints=SLC + INP, starter="", stdin="level\n",
             solution='word = input("Word: ")\nprint("Palindrome:", word == word[::-1])', out="Word: level\nPalindrome: True",
             tests=[T("works for hello", "run_program('hello\\n')", "Word: hello\nPalindrome: False", hidden=True), T("works for noon", "run_program('noon\\n')", "Word: noon\nPalindrome: True", hidden=True)], hints=["word[::-1]", "Compare with =="]),
        task("intermediate", "Swap the halves", "Ask for a word and print it with its two halves swapped (the first half is `len(word) // 2` letters):\n\n```\nWord: python\nSwapped: honpyt\n```",
             requirements=["Use slices at the middle."], constraints=SLC + INP, starter="", stdin="python\n",
             solution='word = input("Word: ")\nmid = len(word) // 2\nprint("Swapped:", word[mid:] + word[:mid])', out="Word: python\nSwapped: honpyt",
             tests=[T("works for odd lengths", "run_program('abcde\\n')", "Word: abcde\nSwapped: cdeab", hidden=True)], hints=["mid = len(word) // 2", "word[mid:] + word[:mid]"]),
        task("intermediate", "Preview", "Ask for a message and print its first 10 characters followed by `...`. Short messages still get `...`:\n\n```\nMessage: Meeting moved to Friday\nPreview: Meeting mo...\n```",
             requirements=["Use a slice."], constraints=SLC + INP, starter="", stdin="Meeting moved to Friday\n",
             solution='msg = input("Message: ")\nprint("Preview:", msg[:10] + "...")', out="Message: Meeting moved to Friday\nPreview: Meeting mo...",
             tests=[T("works for short text", "run_program('Hi\\n')", "Message: Hi\nPreview: Hi...", hidden=True)], hints=["Slices don't crash on short text.", "msg[:10] + \"...\""]),
        task("advanced", "Rotate", "Ask for a word and a number n, and rotate the word left by n places (wrapping round, so n can be bigger than the word):\n\n```\nWord: python\nRotate by: 2\nResult: thonpy\n```",
             requirements=["Use `%` and slices."], constraints=SLC + INP, starter="", stdin="python\n2\n",
             solution='word = input("Word: ")\nn = int(input("Rotate by: ")) % len(word)\nprint("Result:", word[n:] + word[:n])', out="Word: python\nRotate by: 2\nResult: thonpy", sample_lines=2,
             tests=[T("wraps round", "run_program('abc\\n4\\n')", "Word: abc\nRotate by: 4\nResult: bca", hidden=True), T("zero", "run_program('abc\\n0\\n')", "Word: abc\nRotate by: 0\nResult: abc", hidden=True)],
             hints=["n % len(word) keeps n in range.", "word[n:] + word[:n]"]),
        task("advanced", "Last three backwards", "Ask for a word of at least three letters and print its last three letters in reverse order with ONE slice:\n\n```\nWord: python\nResult: noh\n```",
             requirements=["One slice with a negative step."], constraints=SLC + INP, starter="", stdin="python\n",
             solution='word = input("Word: ")\nprint("Result:", word[-1:-4:-1])', out="Word: python\nResult: noh",
             tests=[T("works for abc", "run_program('abc\\n')", "Word: abc\nResult: cba", hidden=True)], hints=["Start at -1 and stop before -4.", "word[-1:-4:-1]"]),
        task("advanced", "Middle part", "Ask for a word and print the word without its first and last two letters, then that middle reversed:\n\n```\nWord: computer\nMiddle: mput\nReversed: tupm\n```",
             requirements=["Use slices."], constraints=SLC + INP, starter="", stdin="computer\n",
             solution='word = input("Word: ")\nmiddle = word[2:-2]\nprint("Middle:", middle)\nprint("Reversed:", middle[::-1])', out="Word: computer\nMiddle: mput\nReversed: tupm",
             tests=[T("works for keyboard", "run_program('keyboard\\n')", "Word: keyboard\nMiddle: yboa\nReversed: aoby", hidden=True)], hints=["word[2:-2]", "Then reverse it."]),
        task("debugging", "Fix: one letter short", "This should print `Pyth` but prints `Pyt`. Fix it:\n\n```\nPyth\n```",
             requirements=["Keep the slice."], constraints=SLC, starter='word = "Python"\nprint(word[0:3])\n',
             solution='word = "Python"\nprint(word[0:4])', out="Pyth", hints=["The stop isn't included.", "Use 4."]),
        task("debugging", "Fix: empty reverse", "This should print the first four letters backwards but prints an empty line. Fix it:\n\n```\nhtyP\n```",
             requirements=["Keep a negative step."], constraints=SLC, starter='word = "Python"\nprint(word[0:4:-1])\n',
             solution='word = "Python"\nprint(word[3::-1])', out="htyP", hints=["Going backwards, start after stop.", "word[3::-1]"]),
        task("real-world", "Postcode formatter", "A UK-style postcode is typed without a space, like `SW1A1AA`. The last three characters are the inward code. Print it with a space before them, and the two parts:\n\n```\nPostcode: SW1A1AA\nFormatted: SW1A 1AA\nArea part: SW1A\nLocal part: 1AA\n```",
             requirements=["Use negative slices."], constraints=SLC + INP, starter="", stdin="SW1A1AA\n",
             solution='code = input("Postcode: ")\nprint("Formatted:", code[:-3] + " " + code[-3:])\nprint("Area part:", code[:-3])\nprint("Local part:", code[-3:])', out="Postcode: SW1A1AA\nFormatted: SW1A 1AA\nArea part: SW1A\nLocal part: 1AA",
             tests=[T("works for LS11UR", "run_program('LS11UR\\n')", "Postcode: LS11UR\nFormatted: LS1 1UR\nArea part: LS1\nLocal part: 1UR", hidden=True)], hints=["code[-3:] is the last three.", "code[:-3]"]),
    ],
    challenge=challenge("Intermediate", "Pig Latin",
        "Turn a word into simple Pig Latin: move the first letter to the end and add `ay`. Also print the word's mirror (the word followed by itself reversed):\n\n```\nWord: python\nPig Latin: ythonpay\nMirror: pythonnohtyp\n```",
        requirements=["Use slices."], constraints=SLC + INP, starter="", stdin="python\n",
        solution='word = input("Word: ")\nprint("Pig Latin:", word[1:] + word[0] + "ay")\nprint("Mirror:", word + word[::-1])', out="Word: python\nPig Latin: ythonpay\nMirror: pythonnohtyp",
        tests=[T("works for hello", "run_program('hello\\n')", "Word: hello\nPig Latin: ellohay\nMirror: helloolleh", hidden=True)],
        hints=["word[1:] + word[0]", "word[::-1]"]),
)

L4 = lesson(
    title="String methods",
    minutes=50,
    objectives=[
        "Call methods on strings with dot notation.",
        "Change case with `.upper()`, `.lower()`, `.title()`, `.capitalize()` and `.swapcase()`.",
        "Clean text with `.strip()`, `.lstrip()` and `.rstrip()`.",
        "Use `.replace()` and `.count()`.",
        "Test text with `.isdigit()`, `.isalpha()`, `.isupper()` and friends.",
        "Chain methods, and remember they return new strings.",
    ],
    intro=P("""
        Strings come with dozens of built-in tools called **methods**. They tidy messy input, change capitals, swap words and answer questions like "is this all digits?".

        You've met a few already (`.upper()`, `.isdigit()`). This lesson tours the most useful ones. Searching (`.find()`, `.startswith()`) and splitting/joining get lessons of their own later in this module.
    """),
    definition=P("""
        A **method** is a function that belongs to a value. You call it with a dot: `text.upper()`.

        String methods **never change** the original string (strings are immutable). They **return a new** string, number or boolean, which you print or store:

        ```
        name = "  ana  "
        name = name.strip().title()   # "Ana"
        ```
    """),
    why=P("""
        - **Messy input.** Users type extra spaces and random capitals. `.strip()` and `.lower()` fix that.
        - **Consistent output.** Names in `.title()`, codes in `.upper()`.
        - **Validation.** `.isdigit()` checks before `int()` crashes.
        - **Text processing.** Counting and replacing words is the start of data cleaning.
    """),
    how=P("""
        `text.method(arguments)` runs the method on `text`. Python looks the method up on the `str` type, so `"abc".upper()` and `str.upper("abc")` are the same call.

        Because each method returns a new string, you can **chain** them, left to right: `"  Hi  ".strip().lower()` strips first, then lowers.

        Forgetting to store the result is the classic bug: `name.strip()` on its own line does nothing useful. Write `name = name.strip()`.

        `help(str)` or `dir("")` lists every method.
    """),
    syntax=dict(
        code=D('''
            s = "  Hello, World  "
            s.strip()               # "Hello, World"
            s.upper()               # "  HELLO, WORLD  "
            s.lower()               # "  hello, world  "
            "ada lovelace".title()  # "Ada Lovelace"
            "hello".capitalize()    # "Hello"
            "banana".count("a")     # 3
            "banana".replace("a", "o")      # "bonono"
            "banana".replace("a", "o", 1)   # "bonana"  (only the first)
            "123".isdigit()         # True
            "abc".isalpha()         # True
        '''),
        notes=[
            "Methods use a dot and brackets.",
            "They return new values; store or print them.",
            "`.replace(old, new, count)` can limit how many are replaced.",
            "`is...` methods return `True` or `False`.",
        ],
    ),
    explanation=[
        dict(heading="Changing case", body=P("""
            | Method | `"hello WORLD"` becomes |
            |---|---|
            | `.upper()` | `"HELLO WORLD"` |
            | `.lower()` | `"hello world"` |
            | `.title()` | `"Hello World"` |
            | `.capitalize()` | `"Hello world"` |
            | `.swapcase()` | `"HELLO world"` |

            For comparing text regardless of case, lower both sides: `a.lower() == b.lower()`. (`.casefold()` is an even stronger version for other languages.)
        """)),
        dict(heading="Removing whitespace", body=P("""
            `.strip()` removes spaces, tabs and new lines from both ends (never the middle). `.lstrip()` does only the left, `.rstrip()` only the right.

            With an argument it removes those characters instead: `"...hi!!".strip(".!")` is `"hi"`.
        """)),
        dict(heading="Replace and count", body=P("""
            `.replace(old, new)` swaps every occurrence; add a third argument to limit it. Replacing with `""` deletes: `"1,000".replace(",", "")` is `"1000"`.

            `.count(sub)` counts non-overlapping occurrences: `"aaaa".count("aa")` is 2.
        """)),
        dict(heading="Testing text", body=P("""
            | Method | True when every character is... |
            |---|---|
            | `.isdigit()` | a digit |
            | `.isalpha()` | a letter |
            | `.isalnum()` | a letter or digit |
            | `.isspace()` | whitespace |
            | `.isupper()` / `.islower()` | upper / lower case (letters only checked) |

            All return `False` for the empty string, except that `.isupper()`/`.islower()` need at least one letter.
        """)),
        dict(heading="Padding and alignment", body=P("""
            `.center(width)`, `.ljust(width)` and `.rjust(width)` pad a string to a width, with spaces or a character you choose: `"7".rjust(3, "0")` is `"007"`. `.zfill(width)` pads numbers with zeros.
        """)),
    ],
    examples=[
        example("Case methods", '''
            s = "hello WORLD"
            print(s.upper(), "|", s.lower())
            print(s.title(), "|", s.capitalize())
        ''', "HELLO WORLD | hello world\nHello World | Hello world", [
            "Mixed case.",
            "All capitals, then all small.",
            "Each word capitalised, then only the first letter.",
        ]),
        example("Cleaning input", '''
            raw = input("Name: ")
            name = raw.strip().title()
            print("[" + name + "]")
        ''', "Name:   aNA sILVA  \n[Ana Silva]", [
            "Messy typing with spaces and odd capitals.",
            "Strip, then title-case, in one chain.",
            "Brackets show there are no spaces left.",
        ], stdin="  aNA sILVA  \n"),
        example("Replace and count", '''
            s = "banana"
            print(s.count("a"), s.replace("a", "o"))
            print("1,250,000".replace(",", ""))
        ''', "3 bonono\n1250000", [
            "A word with three a's.",
            "Count them, then swap each for o.",
            "Replacing with \"\" deletes the commas.",
        ]),
        example("Tests", '''
            print("2026".isdigit(), "20.5".isdigit())
            print("Ana".isalpha(), "Ana Li".isalpha())
            print("ABC".isupper(), "".isdigit())
        ''', "True False\nTrue False\nTrue False", [
            "The dot is not a digit.",
            "The space is not a letter.",
            "The empty string isn't all digits.",
        ]),
        example("Originals don't change", '''
            word = "python"
            word.upper()
            print(word)
            word = word.upper()
            print(word, word.center(10, "*"))
        ''', "python\nPYTHON **PYTHON**", [
            "A lower-case word.",
            "The result is thrown away.",
            "So word is unchanged.",
            "Store the new string.",
            "Now it's upper case; center pads to 10.",
        ]),
    ],
    applications=[
        dict(title="Sign-up forms", body="`email.strip().lower()` stores addresses consistently."),
        dict(title="Search", body="Lower-casing both sides makes search ignore capitals."),
        dict(title="Data cleaning", body="Removing commas, currency signs and spaces before `float()`."),
        dict(title="Reports", body="`.ljust()` and `.rjust()` line up columns."),
    ],
    comparison=dict(
        title="Functions or methods?",
        intro="Both run code on a value; the way you call them differs.",
        columns=["", "Built-in function", "String method"],
        rows=[
            ["Call", "`len(s)`", "`s.upper()`"],
            ["Works on", "Many types", "Strings only"],
            ["Examples", "`len`, `str`, `print`, `type`", "`.strip`, `.replace`, `.count`"],
            ["Changes s?", "No", "No (returns a new value)"],
        ],
    ),
    mistakes=[
        mistake("Not storing the result", '''
            name = "  ana "
            name.strip()
            print(name)   # still "  ana "
        ''', '''
            name = "  ana "
            name = name.strip()
            print(name)
        ''', "Methods return a new string; the original never changes."),
        mistake("Forgetting the brackets", '''
            print(name.upper)
        ''', '''
            print(name.upper())
        ''', "Without `()` you print the method itself, not its result."),
        mistake("Calling a string method on a number", '''
            n = 42
            print(n.isdigit())
        ''', '''
            n = "42"
            print(n.isdigit())
        ''', "`int` has no `.isdigit()`: AttributeError."),
        mistake("Expecting strip to remove inner spaces", '''
            "a  b".strip()   # still "a  b"
        ''', '''
            "a  b".replace(" ", "")   # "ab"
        ''', "`.strip()` only touches the ends."),
    ],
    best=[
        "Strip and normalise case as soon as input arrives.",
        "Always store or use a method's result.",
        "Chain short, clear sequences of methods.",
        "Check with `.isdigit()` before converting with `int()`.",
        "Compare text case-insensitively with `.lower()` on both sides.",
    ],
    summary=[
        "Methods are called with a dot: `s.upper()`.",
        "They return new values; strings never change.",
        "Case: `upper`, `lower`, `title`, `capitalize`, `swapcase`.",
        "Cleaning: `strip`, `replace`; counting: `count`.",
        "Testing: `isdigit`, `isalpha`, `isalnum`, `isupper`, `islower`.",
    ],
    quiz=[
        output('''
            print("hello world".title())
        ''', ["Hello World", "Hello world", "HELLO WORLD"], 0, ".title() capitalises every word.",
            whys={1: "That's .capitalize().", 2: "That's .upper()."}, topic="Changing case"),
        output('''
            print("[" + "  hi  ".strip() + "]")
        ''', ["[hi]", "[  hi  ]", "[hi  ]"], 0, ".strip() removes spaces from both ends.",
            whys={1: "The spaces are removed.", 2: "That's .lstrip()."}, topic="Removing whitespace"),
        output('''
            print("banana".count("an"))
        ''', ["2", "1", "3"], 0, "b-an-an-a: two.",
            whys={1: "There are two \"an\"s.", 2: "Count looks for the whole \"an\"."}, topic="Replace and count"),
        output('''
            s = "cat"
            s.upper()
            print(s)
        ''', ["cat", "CAT", "An error"], 0, "The result of .upper() was thrown away.",
            whys={1: "s itself never changes.", 2: "Calling a method without storing it is allowed."}, topic="Changing case"),
        choice("Which is `True`?", ['"123".isdigit()', '"12.3".isdigit()', '"-12".isdigit()', '"".isdigit()'], 0,
               "Only plain digits count.",
               whys={1: "The dot isn't a digit.", 2: "The minus sign isn't a digit.", 3: "The empty string gives False."}, topic="Testing text"),
        error('''
            age = 12
            print(age.upper())
        ''', 1, "Integers don't have string methods.", raises="AttributeError", topic="Testing text"),
        blanks("Complete the code so it prints `bonono`.", '''
            print("banana".___("a", "o"))
        ''', ["replace", "count", "strip", "swap"], ["replace"], ".replace(old, new) swaps every match.", expect="bonono", topic="Replace and count"),
        match([[".upper()", "All capitals"], [".lower()", "All small letters"], [".strip()", "Remove spaces at both ends"], [".isalpha()", "True if all letters"]],
              prompt="Match each method to what it does.", topic="Changing case"),
        arrange("Arrange the lines so the program prints `Ana`.", ['name = "  aNA  "', "name = name.strip()", "name = name.capitalize()", "print(name)"],
                "Strip the spaces, then fix the capitals, then print.", expect="Ana", topic="Removing whitespace"),
        write("Print `\"Python\"` in capitals with a method.", "PYTHON", '''
            print("Python".upper())
        ''', 'print("Python".upper())', topic="Changing case"),
    ],
    tasks=[
        task("easy", "Shout and whisper", "With `msg = \"Hello There\"`, print it in capitals, then in small letters:\n\n```\nHELLO THERE\nhello there\n```",
             requirements=["Use methods."], constraints=MET, starter='msg = "Hello There"\n',
             solution='msg = "Hello There"\nprint(msg.upper())\nprint(msg.lower())', out="HELLO THERE\nhello there", hints=[".upper()", ".lower()"]),
        task("easy", "Tidy name", "With `name = \"   grace hopper  \"`, print it stripped and in title case, inside brackets:\n\n```\n[Grace Hopper]\n```",
             requirements=["Chain two methods."], constraints=MET, starter='name = "   grace hopper  "\n',
             solution='name = "   grace hopper  "\nprint("[" + name.strip().title() + "]")', out="[Grace Hopper]", hints=["name.strip().title()", "Add the brackets with +."]),
        task("easy", "Count the letters", "With `word = \"Mississippi\"`, print how many s, i and p it has:\n\n```\ns: 4\ni: 4\np: 2\n```",
             requirements=["Use `.count()`."], constraints=MET, starter='word = "Mississippi"\n',
             solution='word = "Mississippi"\nprint("s:", word.count("s"))\nprint("i:", word.count("i"))\nprint("p:", word.count("p"))', out="s: 4\ni: 4\np: 2", hints=["word.count(\"s\")", "Three prints."]),
        task("easy", "Remove the commas", "With `amount = \"1,250,000\"`, remove the commas, convert to a number and print double it:\n\n```\n2500000\n```",
             requirements=["Use `.replace()`."], constraints=MET, starter='amount = "1,250,000"\n',
             solution='amount = "1,250,000"\nprint(int(amount.replace(",", "")) * 2)', out="2500000", hints=["Replace \",\" with \"\".", "Then int()."]),
        task("easy", "Padded numbers", "Print 7, 42 and 365 each padded to 3 digits with zeros, using `.zfill()`:\n\n```\n007\n042\n365\n```",
             requirements=["Use `.zfill()`."], constraints=MET, starter="",
             solution='print("7".zfill(3))\nprint("42".zfill(3))\nprint("365".zfill(3))', out="007\n042\n365", hints=["zfill works on strings.", "\"7\".zfill(3)"]),
        task("intermediate", "Email cleaner", "Ask for an email address and print it stripped and in lower case, and its length:\n\n```\nEmail:   Ana.Silva@Example.COM \nClean: ana.silva@example.com\nLength: 21\n```",
             requirements=["Chain `.strip()` and `.lower()`."], constraints=MET + INP, starter="", stdin="  Ana.Silva@Example.COM \n",
             solution='email = input("Email: ").strip().lower()\nprint("Clean:", email)\nprint("Length:", len(email))', out="Email:   Ana.Silva@Example.COM\nClean: ana.silva@example.com\nLength: 21",
             tests=[T("works for BO@X.IO", "run_program('BO@X.IO\\n')", "Email: BO@X.IO\nClean: bo@x.io\nLength: 7", hidden=True)], hints=["input(...).strip().lower()", "len() after cleaning."]),
        task("intermediate", "Same answer?", "Ask for a capital city and print whether it's Paris, ignoring capitals and extra spaces:\n\n```\nCapital of France: PARIS \nCorrect: True\n```",
             requirements=["Normalise before comparing."], constraints=MET + INP, starter="", stdin="PARIS \n",
             solution='answer = input("Capital of France: ")\nprint("Correct:", answer.strip().lower() == "paris")', out="Capital of France: PARIS\nCorrect: True",
             tests=[T("works for paris", "run_program('paris\\n')", "Capital of France: paris\nCorrect: True", hidden=True), T("works for Lyon", "run_program('Lyon\\n')", "Capital of France: Lyon\nCorrect: False", hidden=True)], hints=[".strip().lower()", "Compare with \"paris\"."]),
        task("intermediate", "Censor a word", "Ask for a sentence and a word, and replace every copy of the word with stars of the same length. Print how many were replaced:\n\n```\nSentence: bad day, bad luck\nWord: bad\nResult: *** day, *** luck\nReplaced: 2\n```",
             requirements=["Use `.replace()`, `.count()` and `*`."], constraints=MET + INP, starter="", stdin="bad day, bad luck\nbad\n",
             solution='text = input("Sentence: ")\nword = input("Word: ")\nprint("Result:", text.replace(word, "*" * len(word)))\nprint("Replaced:", text.count(word))', out="Sentence: bad day, bad luck\nWord: bad\nResult: *** day, *** luck\nReplaced: 2", sample_lines=2,
             tests=[T("works when missing", "run_program('all good\\nbad\\n')", "Sentence: all good\nWord: bad\nResult: all good\nReplaced: 0", hidden=True)], hints=["\"*\" * len(word)", "text.count(word)"]),
        task("intermediate", "Is it a number?", "Ask for a value and print whether it is all digits, all letters, and letters-or-digits:\n\n```\nValue: abc123\nDigits: False\nLetters: False\nLetters or digits: True\n```",
             requirements=["Use the `is...` methods."], constraints=MET + INP, starter="", stdin="abc123\n",
             solution='v = input("Value: ")\nprint("Digits:", v.isdigit())\nprint("Letters:", v.isalpha())\nprint("Letters or digits:", v.isalnum())', out="Value: abc123\nDigits: False\nLetters: False\nLetters or digits: True",
             tests=[T("works for 2026", "run_program('2026\\n')", "Value: 2026\nDigits: True\nLetters: False\nLetters or digits: True", hidden=True), T("works for a b", "run_program('a b\\n')", "Value: a b\nDigits: False\nLetters: False\nLetters or digits: False", hidden=True)],
             hints=[".isdigit()", ".isalnum()"]),
        task("intermediate", "Centered title", "Ask for a title and print it centered in 20 characters, padded with `=`, in capitals:\n\n```\nTitle: Menu\n========MENU========\n```",
             requirements=["Use `.upper()` and `.center()`."], constraints=MET + INP, starter="", stdin="Menu\n",
             solution='title = input("Title: ")\nprint(title.upper().center(20, "="))', out="Title: Menu\n========MENU========",
             tests=[T("works for Specials", "run_program('Specials\\n')", "Title: Specials\n======SPECIALS======", hidden=True)], hints=[".center(20, \"=\")", "Chain after .upper()."]),
        task("advanced", "Vowel count", "Ask for a sentence and print how many vowels it has (a, e, i, o, u, either case):\n\n```\nSentence: Programming Is Fun\nVowels: 5\n```",
             requirements=["Lower it once, then `.count()` each vowel."], constraints=MET + INP, starter="", stdin="Programming Is Fun\n",
             solution='s = input("Sentence: ").lower()\nprint("Vowels:", s.count("a") + s.count("e") + s.count("i") + s.count("o") + s.count("u"))', out="Sentence: Programming Is Fun\nVowels: 5",
             tests=[T("works for AEIOU", "run_program('AEIOU xyz\\n')", "Sentence: AEIOU xyz\nVowels: 5", hidden=True), T("works for rhythm", "run_program('rhythm\\n')", "Sentence: rhythm\nVowels: 0", hidden=True)], hints=["Lower first so capitals count.", "Add five counts."]),
        task("advanced", "Price cleaner", "Ask for a price typed any way like ` £1,299.50 ` and print it as a float, then with 20% off rounded to 2 places:\n\n```\nPrice:  £1,299.50 \nPrice: 1299.5\nSale: 1039.6\n```",
             requirements=["Use `.strip()` with an argument and `.replace()`."], constraints=MET + INP, starter="", stdin=" £1,299.50 \n",
             solution='raw = input("Price: ")\nprice = float(raw.strip().strip("£").replace(",", ""))\nprint("Price:", price)\nprint("Sale:", round(price * 0.8, 2))', out="Price:  £1,299.50\nPrice: 1299.5\nSale: 1039.6",
             tests=[T("works without symbol", "run_program('50\\n')", "Price: 50\nPrice: 50.0\nSale: 40.0", hidden=True)], hints=[".strip(\"£\") removes the symbol.", ".replace(\",\", \"\")"]),
        task("advanced", "Swap two words", "Ask for a sentence and two words, and swap every copy of the first with the second (use a placeholder like `#` that won't be in the text):\n\n```\nSentence: cats chase dogs\nFirst: cats\nSecond: dogs\nResult: dogs chase cats\n```",
             requirements=["Three `.replace()` calls."], constraints=MET + INP, starter="", stdin="cats chase dogs\ncats\ndogs\n",
             solution='s = input("Sentence: ")\na = input("First: ")\nb = input("Second: ")\nprint("Result:", s.replace(a, "#").replace(b, a).replace("#", b))', out="Sentence: cats chase dogs\nFirst: cats\nSecond: dogs\nResult: dogs chase cats", sample_lines=2,
             tests=[T("works for yes and no", "run_program('yes no yes\\nyes\\nno\\n')", "Sentence: yes no yes\nFirst: yes\nSecond: no\nResult: no yes no", hidden=True)],
             hints=["Replacing a with b directly loses track of which was which.", "a → #, b → a, # → b"]),
        task("debugging", "Fix: the unchanged name", "This prints the name with its spaces. Fix it:\n\n```\n[Ana]\n```",
             requirements=["Keep `.strip()`."], constraints=MET, starter='name = "  Ana  "\nname.strip()\nprint("[" + name + "]")\n',
             solution='name = "  Ana  "\nname = name.strip()\nprint("[" + name + "]")', out="[Ana]", hints=["Methods return a new string.", "name = name.strip()"]),
        task("debugging", "Fix: missing brackets", "This prints something like `<built-in method upper ...>`. Fix it:\n\n```\nPYTHON\n```",
             requirements=["Keep `.upper`."], constraints=MET, starter='word = "python"\nprint(word.upper)\n',
             solution='word = "python"\nprint(word.upper())', out="PYTHON", hints=["Call the method.", "word.upper()"]),
        task("real-world", "Username maker", "Ask for a full name and a birth year. Make a username: the name stripped, lower case, spaces removed, plus the last two digits of the year. Print whether the username is letters-or-digits only:\n\n```\nFull name:  Ada Lovelace \nBirth year: 1815\nUsername: adalovelace15\nValid: True\n```",
             requirements=["Use methods and a slice."], constraints=MET + INP, starter="", stdin=" Ada Lovelace \n1815\n",
             solution='name = input("Full name: ")\nyear = input("Birth year: ")\nuser = name.strip().lower().replace(" ", "") + year[-2:]\nprint("Username:", user)\nprint("Valid:", user.isalnum())', out="Full name:  Ada Lovelace\nBirth year: 1815\nUsername: adalovelace15\nValid: True", sample_lines=2,
             tests=[T("works with a hyphen", "run_program('Jean-Luc Picard\\n2305\\n')", "Full name: Jean-Luc Picard\nBirth year: 2305\nUsername: jean-lucpicard05\nValid: False", hidden=True)],
             hints=[".strip().lower().replace(\" \", \"\")", "year[-2:]"]),
    ],
    challenge=challenge("Intermediate", "Text statistics",
        "Ask for a sentence. Print it stripped in title case, then its number of characters (after stripping), spaces, capital-free version, and whether it's all lower case already:\n\n```\nSentence:   the quick Brown fox \nTitle: The Quick Brown Fox\nCharacters: 19\nSpaces: 3\nLower: the quick brown fox\nWas lower: False\n```",
        requirements=["Use methods."], constraints=MET + INP, starter="", stdin="  the quick Brown fox \n",
        solution='s = input("Sentence: ").strip()\nprint("Title:", s.title())\nprint("Characters:", len(s))\nprint("Spaces:", s.count(" "))\nprint("Lower:", s.lower())\nprint("Was lower:", s.islower())',
        out="Sentence:   the quick Brown fox\nTitle: The Quick Brown Fox\nCharacters: 19\nSpaces: 3\nLower: the quick brown fox\nWas lower: False",
        tests=[T("works for hi there", "run_program('hi there\\n')", "Sentence: hi there\nTitle: Hi There\nCharacters: 8\nSpaces: 1\nLower: hi there\nWas lower: True", hidden=True)],
        hints=["Strip once at the start.", "s.count(\" \")"]),
)

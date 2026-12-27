"""Module 05, lessons 7-8: String searching and String manipulation."""
from lib import *

SRC = ["Use what you know so far plus `in`, `.find()`, `.rfind()`, `.index()`, `.startswith()`, `.endswith()` and `.count()`.",
       "Spelling, spaces and capital letters in the output must match exactly."]
MAN = ["Use what you know so far plus `.split()`, `.join()`, `.partition()` and the other tools in this lesson. No loops or `if` yet.",
       "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]

L7 = lesson(
    title="String searching",
    minutes=45,
    objectives=[
        "Check whether text contains something with `in`.",
        "Find where a substring is with `.find()` and `.rfind()`.",
        "Explain the difference between `.find()` and `.index()`.",
        "Check beginnings and endings with `.startswith()` and `.endswith()`.",
        "Combine searching with slicing to pull out parts of text.",
    ],
    intro=P("""
        Is there an `@` in this email? Where does the domain start? Does this file end in `.pdf`? How many times does a word appear?

        Searching answers these questions. Combined with slicing, it lets you pull out exactly the part you need, even when you don't know in advance where it is.
    """),
    definition=P("""
        **String searching** looks for a **substring** (a piece of text) inside a string.

        - `sub in s`: `True` if it appears anywhere.
        - `s.find(sub)`: the index where it **first** starts, or `-1` if it's missing.
        - `s.rfind(sub)`: the index of the **last** match, or `-1`.
        - `s.index(sub)`: like `.find()`, but raises `ValueError` if missing.
        - `s.startswith(x)` / `s.endswith(x)`: `True` or `False`.
        - `s.count(sub)`: how many times it appears.
    """),
    why=P("""
        - **Validation**: an email needs an `@`; a file must be `.csv`.
        - **Extraction**: the domain after `@`, the text between brackets.
        - **Filtering**: messages that mention a keyword.
        - **Parsing**: finding separators like `:`, `=` or `,` in data.
    """),
    how=P("""
        All searches are **case-sensitive**: `"Py" in "python"` is `False`. Lower both sides for a case-insensitive search.

        `.find()` scans left to right and returns the index of the first character of the first match. An optional start (and end) limits the search: `s.find("a", 3)` starts looking at index 3, which is how you find the second match.

        `-1` is not a valid "not found" index for slicing: `s[s.find("x"):]` with a missing `x` gives just the last character. Always check for `-1` (or use `in`) before slicing with a found position.

        `.startswith()` and `.endswith()` accept a tuple of options: `name.endswith((".jpg", ".png"))`.
    """),
    syntax=dict(
        code=D('''
            email = "ana.silva@example.com"
            "@" in email                  # True
            email.find("@")               # 9
            email.find("#")               # -1   not found
            email.rfind(".")              # 17   the last dot
            email.index("@")              # 9    (ValueError if missing)
            email.startswith("ana")       # True
            email.endswith((".com", ".org"))   # True
            email.count(".")              # 2
            email[email.find("@") + 1:]   # "example.com"
        '''),
        notes=[
            "Searches are case-sensitive.",
            "`.find()` gives `-1` when missing; `.index()` raises an error.",
            "`.rfind()` searches from the right.",
            "Find a position, then slice from it.",
        ],
    ),
    explanation=[
        dict(heading="in and not in", body=P("""
            The simplest search: `"cat" in "concatenate"` is `True`. Use `not in` for the opposite. It's the clearest choice when you only need yes or no.
        """)),
        dict(heading="find and rfind", body=P("""
            ```
            s = "banana"
            s.find("an")     # 1
            s.rfind("an")    # 3
            s.find("an", 2)  # 3   start looking at index 2
            s.find("x")      # -1
            ```
        """)),
        dict(heading="find or index?", body=P("""
            | | `.find()` | `.index()` |
            |---|---|---|
            | Found | index | index |
            | Missing | `-1` | `ValueError` |
            | Use when | missing is normal | missing is a bug |
        """)),
        dict(heading="Beginnings and endings", body=P("""
            `.startswith()` and `.endswith()` are clearer than slicing: `name.endswith(".pdf")` instead of `name[-4:] == ".pdf"`. Pass a tuple to accept several: `url.startswith(("http://", "https://"))`.
        """)),
        dict(heading="Search, then slice", body=P("""
            Find the position of a marker, then slice around it:

            ```
            line = "name=Ana"
            eq = line.find("=")
            key, value = line[:eq], line[eq + 1:]   # "name", "Ana"
            ```

            `.partition()` (next lesson) does this split in one step.
        """)),
    ],
    examples=[
        example("Contains?", '''
            msg = "Meeting at 3pm"
            print("3pm" in msg, "4pm" in msg)
            print("meeting" in msg.lower())
        ''', "True False\nTrue", [
            "A message.",
            "One is there, one isn't.",
            "Lower first for a case-insensitive check.",
        ]),
        example("First and last", '''
            s = "banana"
            print(s.find("a"), s.rfind("a"), s.find("z"))
            print(s.find("a", 2))
        ''', "1 5 -1\n3", [
            "Three a's.",
            "First, last, and missing (-1).",
            "Start looking at index 2.",
        ]),
        example("Domain from an email", '''
            email = input("Email: ")
            at = email.find("@")
            print("User:", email[:at])
            print("Domain:", email[at + 1:])
        ''', "Email: ana@example.com\nUser: ana\nDomain: example.com", [
            "Read an email.",
            "Where the @ is.",
            "Everything before it.",
            "Everything after it.",
        ], stdin="ana@example.com\n"),
        example("Starts and ends", '''
            file = "Report_2026.PDF"
            print(file.startswith("Report"))
            print(file.lower().endswith((".pdf", ".doc")))
        ''', "True\nTrue", [
            "A file name with a capital extension.",
            "Does it begin with Report?",
            "Lower it, then check two endings at once.",
        ]),
        example("Text between brackets", '''
            s = "Total (incl. VAT): 12.00"
            start = s.find("(") + 1
            end = s.find(")")
            print(s[start:end])
        ''', "incl. VAT", [
            "A label with brackets.",
            "Just after the (.",
            "The ) itself.",
            "Slice between them.",
        ]),
    ],
    applications=[
        dict(title="Form checks", body="`\"@\" in email` and `.endswith(\".com\")` style checks."),
        dict(title="Log files", body="Finding lines that contain `ERROR`."),
        dict(title="Config files", body="Splitting `key=value` lines at the `=`."),
        dict(title="URLs", body="Checking `startswith(\"https://\")`."),
    ],
    comparison=dict(
        title="Which search?",
        intro="Choose by the answer you need.",
        columns=["Question", "Tool", "Returns"],
        rows=[
            ["Is it there?", "`in`", "`True`/`False`"],
            ["Where (first)?", "`.find()`", "index or `-1`"],
            ["Where (last)?", "`.rfind()`", "index or `-1`"],
            ["Where (must exist)?", "`.index()`", "index or error"],
            ["How many?", "`.count()`", "a number"],
            ["Starts/ends with?", "`.startswith()`/`.endswith()`", "`True`/`False`"],
        ],
    ),
    mistakes=[
        mistake("Treating -1 as found", '''
            pos = s.find("x")
            print(s[pos:])   # last character when missing!
        ''', '''
            print("x" in s)  # check first
        ''', "`-1` is a valid index (the last character), so the slice silently goes wrong."),
        mistake("Using find as a yes/no", '''
            print(bool("ab".find("a")))   # False: index 0!
        ''', '''
            print("a" in "ab")            # True
        ''', "A match at index 0 is falsy. Use `in` for yes/no."),
        mistake("Case-sensitive surprise", '''
            print("python" in "I love Python")   # False
        ''', '''
            print("python" in "I love Python".lower())
        ''', "Lower both sides for case-insensitive searches."),
        mistake("index on missing text", '''
            print("abc".index("z"))
        ''', '''
            print("abc".find("z"))   # -1
        ''', "`.index()` raises `ValueError` when it finds nothing."),
    ],
    best=[
        "Use `in` when you only need yes or no.",
        "Use `.find()` when missing is normal and check for `-1`.",
        "Use `.startswith()`/`.endswith()` instead of slicing comparisons.",
        "Lower text first for case-insensitive search.",
        "Find a marker's position, then slice relative to it.",
    ],
    summary=[
        "`in` checks whether a substring is present.",
        "`.find()`/`.rfind()` give the first/last index, or `-1`.",
        "`.index()` raises `ValueError` when missing.",
        "`.startswith()`/`.endswith()` check the ends, and accept tuples.",
        "Searching is case-sensitive.",
    ],
    quiz=[
        output('''
            print("hello".find("l"))
        ''', ["2", "3", "-1"], 0, "The first l is at index 2.",
            whys={1: "3 is the second l; .rfind() would give it.", 2: "There is an l."}, topic="find and rfind"),
        output('''
            print("hello".find("z"))
        ''', ["-1", "0", "An error"], 0, ".find() gives -1 when missing.",
            whys={1: "0 would mean a match at the start.", 2: "Only .index() raises an error."}, topic="find and rfind"),
        output('''
            print("banana".rfind("a"))
        ''', ["5", "1", "3"], 0, "The last a is at index 5.",
            whys={1: "That's the first a.", 2: "That's the middle a."}, topic="find and rfind"),
        output('''
            print("Python" in "I like python")
        ''', ["False", "True", "An error"], 0, "Searches are case-sensitive.",
            whys={1: "P and p are different.", 2: "in works on strings."}, topic="in and not in"),
        choice("When should you prefer `.index()` to `.find()`?", ["When the text must be there, so missing is a bug", "When the text might be missing", "When you want the last match", "When you only need True or False"], 0,
               "An error makes the bug visible straight away.",
               whys={1: ".find() handles that without an error.", 2: "That's .rfind().", 3: "Use in for that."}, topic="find or index?"),
        error('''
            s = "abc"
            print(s.index("d"))
        ''', 1, "\"d\" isn't in the string.", raises="ValueError", topic="find or index?"),
        blanks("Complete the code so it prints `True`.", '''
            print("report.pdf".___(".pdf"))
        ''', ["endswith", "startswith", "find", "count"], ["endswith"], "Check the ending.", expect="True", topic="Beginnings and endings"),
        match([["in", "True or False"], [".find()", "First index or -1"], [".index()", "First index or ValueError"], [".count()", "Number of matches"]],
              prompt="Match each tool to what it returns.", topic="find or index?"),
        arrange("Arrange the lines so the program prints `example.com`.", ['email = "ana@example.com"', 'at = email.find("@")', "print(email[at + 1:])"],
                "Find the @, then slice after it.", expect="example.com", topic="Search, then slice"),
        write("Print whether `\"data.csv\"` ends with `.csv`.", "True", '''
            print("data.csv".endswith(".csv"))
        ''', 'print("data.csv".endswith(".csv"))', topic="Beginnings and endings"),
    ],
    tasks=[
        task("easy", "Has an at sign", "With `email = \"bo@mail.com\"`, print whether it contains `@` and whether it contains a space:\n\n```\nTrue False\n```",
             requirements=["Use `in`."], constraints=SRC, starter='email = "bo@mail.com"\n',
             solution='email = "bo@mail.com"\nprint("@" in email, " " in email)', out="True False", hints=["\"@\" in email", "\" \" in email"]),
        task("easy", "Where is it?", "With `s = \"mississippi\"`, print the first and last index of `ss`, and the result of searching for `x`:\n\n```\n2 5 -1\n```",
             requirements=["Use `.find()` and `.rfind()`."], constraints=SRC, starter='s = "mississippi"\n',
             solution='s = "mississippi"\nprint(s.find("ss"), s.rfind("ss"), s.find("x"))', out="2 5 -1", hints=[".find(\"ss\")", ".rfind(\"ss\")"]),
        task("easy", "Image file?", "With `name = \"holiday.JPG\"`, print whether it's an image (`.jpg`, `.png` or `.gif`, any case):\n\n```\nImage: True\n```",
             requirements=["Use `.endswith()` with a tuple."], constraints=SRC, starter='name = "holiday.JPG"\n',
             solution='name = "holiday.JPG"\nprint("Image:", name.lower().endswith((".jpg", ".png", ".gif")))', out="Image: True", hints=["Lower first.", ".endswith((\".jpg\", \".png\", \".gif\"))"]),
        task("easy", "Second match", "With `s = \"one two one two one\"`, print the index of the second `one` by starting the search after the first:\n\n```\n8\n```",
             requirements=["Use `.find()` with a start position."], constraints=SRC, starter='s = "one two one two one"\n',
             solution='s = "one two one two one"\nprint(s.find("one", s.find("one") + 1))', out="8", tests=[T("no typed 8", "_typed(8)", False, hidden=True)], hints=["Start one past the first match.", "s.find(\"one\", first + 1)"]),
        task("easy", "Secure link", "With `url = \"https://example.com\"`, print whether it starts with `https://` and how many dots it has:\n\n```\nSecure: True\nDots: 1\n```",
             requirements=["Use `.startswith()` and `.count()`."], constraints=SRC, starter='url = "https://example.com"\n',
             solution='url = "https://example.com"\nprint("Secure:", url.startswith("https://"))\nprint("Dots:", url.count("."))', out="Secure: True\nDots: 1", hints=[".startswith(\"https://\")", ".count(\".\")"]),
        task("intermediate", "User and domain", "Ask for an email and print the user part and the domain:\n\n```\nEmail: grace@navy.mil\nUser: grace\nDomain: navy.mil\n```",
             requirements=["Find the `@` and slice."], constraints=SRC + INP, starter="", stdin="grace@navy.mil\n",
             solution='email = input("Email: ")\nat = email.find("@")\nprint("User:", email[:at])\nprint("Domain:", email[at + 1:])', out="Email: grace@navy.mil\nUser: grace\nDomain: navy.mil",
             tests=[T("works for a.b@c.org", "run_program('a.b@c.org\\n')", "Email: a.b@c.org\nUser: a.b\nDomain: c.org", hidden=True)], hints=["at = email.find(\"@\")", "email[at + 1:]"]),
        task("intermediate", "File parts", "Ask for a file name and split it at the **last** dot into name and extension:\n\n```\nFile: my.holiday.photo.jpg\nName: my.holiday.photo\nExtension: jpg\n```",
             requirements=["Use `.rfind()`."], constraints=SRC + INP, starter="", stdin="my.holiday.photo.jpg\n",
             solution='f = input("File: ")\ndot = f.rfind(".")\nprint("Name:", f[:dot])\nprint("Extension:", f[dot + 1:])', out="File: my.holiday.photo.jpg\nName: my.holiday.photo\nExtension: jpg",
             tests=[T("works for notes.txt", "run_program('notes.txt\\n')", "File: notes.txt\nName: notes\nExtension: txt", hidden=True)], hints=["The last dot: .rfind(\".\")", "Slice either side."]),
        task("intermediate", "Keyword alert", "Ask for a message and print whether it mentions `urgent` (any case) and where the word starts in the lower-cased message (-1 if missing):\n\n```\nMessage: This is URGENT, call me\nUrgent: True\nPosition: 8\n```",
             requirements=["Lower the message once."], constraints=SRC + INP, starter="", stdin="This is URGENT, call me\n",
             solution='msg = input("Message: ").lower()\nprint("Urgent:", "urgent" in msg)\nprint("Position:", msg.find("urgent"))', out="Message: This is URGENT, call me\nUrgent: True\nPosition: 8",
             tests=[T("works when missing", "run_program('See you soon\\n')", "Message: See you soon\nUrgent: False\nPosition: -1", hidden=True)], hints=["input(...).lower()", "\"urgent\" in msg"]),
        task("intermediate", "Between brackets", "Ask for text that contains `(` and `)` and print what's between them:\n\n```\nText: Python (programming language)\nInside: programming language\n```",
             requirements=["Use `.find()` twice."], constraints=SRC + INP, starter="", stdin="Python (programming language)\n",
             solution='text = input("Text: ")\nprint("Inside:", text[text.find("(") + 1:text.find(")")])', out="Text: Python (programming language)\nInside: programming language",
             tests=[T("works for (42)", "run_program('Answer (42) found\\n')", "Text: Answer (42) found\nInside: 42", hidden=True)], hints=["Start after the (.", "Stop at the )."]),
        task("intermediate", "Count a word", "Ask for a sentence and a word, and print how many times the word appears, ignoring case:\n\n```\nSentence: The cat saw the dog\nWord: THE\nCount: 2\n```",
             requirements=["Lower both."], constraints=SRC + INP, starter="", stdin="The cat saw the dog\nTHE\n",
             solution='s = input("Sentence: ").lower()\nw = input("Word: ").lower()\nprint("Count:", s.count(w))', out="Sentence: The cat saw the dog\nWord: THE\nCount: 2", sample_lines=2,
             tests=[T("works for cat", "run_program('Cat cat CAT\\ncat\\n')", "Sentence: Cat cat CAT\nWord: cat\nCount: 3", hidden=True)], hints=[".lower() both.", "s.count(w)"]),
        task("advanced", "Valid-looking email", "Ask for an email. It looks valid if: it has exactly one `@`, the `@` isn't first, there's a `.` after the `@`, and it has no spaces. Print the checks and the result:\n\n```\nEmail: ana@example.com\nOne @: True\nDot after @: True\nNo spaces: True\nLooks valid: True\n```",
             requirements=["Combine searches with `and`."], constraints=SRC + INP, starter="", stdin="ana@example.com\n",
             solution='e = input("Email: ")\none = e.count("@") == 1 and e.find("@") > 0\ndot = e.find(".", e.find("@")) != -1\nspaces = " " not in e\nprint("One @:", one)\nprint("Dot after @:", dot)\nprint("No spaces:", spaces)\nprint("Looks valid:", one and dot and spaces)',
             out="Email: ana@example.com\nOne @: True\nDot after @: True\nNo spaces: True\nLooks valid: True",
             tests=[T("rejects a@b", "run_program('ana.x@example\\n')", "Email: ana.x@example\nOne @: True\nDot after @: False\nNo spaces: True\nLooks valid: False", hidden=True),
                    T("rejects @ first", "run_program('@example.com\\n')", "Email: @example.com\nOne @: False\nDot after @: True\nNo spaces: True\nLooks valid: False", hidden=True),
                    T("rejects spaces", "run_program('a b@c.com\\n')", "Email: a b@c.com\nOne @: True\nDot after @: True\nNo spaces: False\nLooks valid: False", hidden=True)],
             hints=["e.find(\"@\") > 0 means not first.", "e.find(\".\", start) searches after the @."]),
        task("advanced", "Second word", "Ask for a sentence with at least three words and print its second word, using the positions of the first two spaces:\n\n```\nSentence: The quick brown fox\nSecond word: quick\n```",
             requirements=["Use `.find()` with a start."], constraints=SRC + INP, starter="", stdin="The quick brown fox\n",
             solution='s = input("Sentence: ")\na = s.find(" ")\nb = s.find(" ", a + 1)\nprint("Second word:", s[a + 1:b])', out="Sentence: The quick brown fox\nSecond word: quick",
             tests=[T("works for I am here", "run_program('I am here\\n')", "Sentence: I am here\nSecond word: am", hidden=True)], hints=["a = first space", "b = s.find(\" \", a + 1)"]),
        task("advanced", "Key and value", "Ask for a setting like `volume = 7` (spaces around `=` are optional). Print the key and value stripped, and whether the value is a number:\n\n```\nSetting: volume = 7\nKey: volume\nValue: 7\nNumber: True\n```",
             requirements=["Use `.find()`, slices and `.strip()`."], constraints=SRC + INP, starter="", stdin="volume = 7\n",
             solution='s = input("Setting: ")\neq = s.find("=")\nkey = s[:eq].strip()\nvalue = s[eq + 1:].strip()\nprint("Key:", key)\nprint("Value:", value)\nprint("Number:", value.isdigit())', out="Setting: volume = 7\nKey: volume\nValue: 7\nNumber: True",
             tests=[T("works without spaces", "run_program('theme=dark\\n')", "Setting: theme=dark\nKey: theme\nValue: dark\nNumber: False", hidden=True)], hints=["Slice either side of the =.", ".strip() both parts."]),
        task("debugging", "Fix: wrong extension", "This should print the extension `gz` but prints `tar.gz`. Fix it:\n\n```\ngz\n```",
             requirements=["Keep the slice."], constraints=SRC, starter='f = "backup.tar.gz"\nprint(f[f.find(".") + 1:])\n',
             solution='f = "backup.tar.gz"\nprint(f[f.rfind(".") + 1:])', out="gz", hints=["You want the last dot.", ".rfind()"]),
        task("debugging", "Fix: the crash", "This crashes with `ValueError` when the text has no colon. Make it print `-1` instead:\n\n```\n-1\n```",
             requirements=["Keep the search."], constraints=SRC, starter='s = "no colon here"\nprint(s.index(":"))\n',
             solution='s = "no colon here"\nprint(s.find(":"))', out="-1", hints=[".index() raises an error.", ".find() returns -1."]),
        task("real-world", "Log line reader", "A log line looks like `2026-12-17 09:45 ERROR Disk full`. Ask for one and print the time, the level (the word after the time), the message, and whether it's an error:\n\n```\nLog: 2026-12-17 09:45 ERROR Disk full\nTime: 09:45\nLevel: ERROR\nMessage: Disk full\nError: True\n```",
             requirements=["Date and time have fixed widths; find the space after the level."], constraints=SRC + INP, starter="", stdin="2026-12-17 09:45 ERROR Disk full\n",
             solution='log = input("Log: ")\nspace = log.find(" ", 17)\nlevel = log[17:space]\nprint("Time:", log[11:16])\nprint("Level:", level)\nprint("Message:", log[space + 1:])\nprint("Error:", level == "ERROR")',
             out="Log: 2026-12-17 09:45 ERROR Disk full\nTime: 09:45\nLevel: ERROR\nMessage: Disk full\nError: True",
             tests=[T("works for INFO", "run_program('2026-01-02 23:10 INFO Backup done\\n')", "Log: 2026-01-02 23:10 INFO Backup done\nTime: 23:10\nLevel: INFO\nMessage: Backup done\nError: False", hidden=True)],
             hints=["The level starts at index 17.", "log.find(\" \", 17) ends it."]),
    ],
    challenge=challenge("Intermediate", "Hashtag finder",
        "Ask for a post containing one hashtag. Print the hashtag (from `#` up to the next space, or the end), and whether the post starts with it. Hint: add a space to the end of the post before searching, so there's always a space to find:\n\n```\nPost: Loving the sun #summer today\nHashtag: #summer\nStarts with it: False\n```",
        requirements=["Use `.find()` with a start."], constraints=SRC + INP, starter="", stdin="Loving the sun #summer today\n",
        solution='post = input("Post: ")\ntext = post + " "\nstart = text.find("#")\ntag = text[start:text.find(" ", start)]\nprint("Hashtag:", tag)\nprint("Starts with it:", post.startswith(tag))',
        out="Post: Loving the sun #summer today\nHashtag: #summer\nStarts with it: False",
        tests=[T("works at the end", "run_program('Great match #win\\n')", "Post: Great match #win\nHashtag: #win\nStarts with it: False", hidden=True),
               T("works at the start", "run_program('#tbt to last year\\n')", "Post: #tbt to last year\nHashtag: #tbt\nStarts with it: True", hidden=True)],
        hints=["text = post + \" \"", "text.find(\" \", start)"]),
)

L8 = lesson(
    title="String manipulation",
    minutes=50,
    objectives=[
        "Split text into a list of words with `.split()`.",
        "Join a list of strings with `.join()`.",
        "Cut text at a separator with `.partition()`.",
        "Reverse words, build acronyms and reformat text by combining tools.",
        "Choose between `+`, `.join()` and f-strings for building text.",
    ],
    intro=P("""
        You can now create, index, slice, search and format strings. The last step is **manipulation**: taking text apart and putting it back together differently. Turn `"red,green,blue"` into three colours. Turn three words into `"red - green - blue"`. Swap first and last names. Reverse the words in a sentence.

        Two methods do most of this work: `.split()` and `.join()`.
    """),
    definition=P("""
        **String manipulation** means changing the shape of text by combining string tools.

        - `s.split(sep)` cuts a string at each `sep` and returns a **list** of the pieces. With no argument it splits on any whitespace and drops empty pieces.
        - `sep.join(pieces)` glues a list of strings together with `sep` between them.
        - `s.partition(sep)` cuts at the **first** `sep` and returns three parts: before, the separator, after.
        - `s.splitlines()` splits at line breaks.
    """),
    why=P("""
        - **Data**: CSV lines like `"Ana,12,London"` are split into fields.
        - **Words**: counting, reversing or capitalising words starts with `.split()`.
        - **Output**: `", ".join(names)` makes readable lists.
        - **Parsing**: `.partition("=")` splits settings and headers cleanly.
    """),
    how=P("""
        `.split()` returns a **list**, a sequence you can index, slice and measure with `len()` just like a string (Module 8 covers lists in depth). `"a b c".split()` is `["a", "b", "c"]`.

        `.join()` is called on the **separator**, not the list: `"-".join(["a", "b"])` is `"a-b"`. Every item must be a string, or it raises `TypeError`.

        Splitting and joining are opposites: `sep.join(s.split(sep)) == s`.

        Because lists can be sliced too, `" ".join(s.split()[::-1])` reverses the word order, and `" ".join(s.split())` squashes repeated spaces.

        `.partition()` always returns 3 parts, even when the separator is missing (then the last two are `""`), so it never crashes. `.rpartition()` cuts at the last separator.
    """),
    syntax=dict(
        code=D('''
            "a,b,c".split(",")          # ['a', 'b', 'c']
            "  two   words ".split()    # ['two', 'words']
            "a,b,c".split(",", 1)       # ['a', 'b,c']   at most 1 cut
            "-".join(["a", "b", "c"])   # 'a-b-c'
            "".join(["P", "y"])         # 'Py'
            "key=value".partition("=")  # ('key', '=', 'value')
            "a.b.c".rpartition(".")     # ('a.b', '.', 'c')
            "line 1\\nline 2".splitlines()   # ['line 1', 'line 2']
        '''),
        notes=[
            "`.split()` gives a list of strings.",
            "`.join()` is called on the separator.",
            "`.partition()` always gives exactly three parts.",
            "With no argument, `.split()` handles any amount of whitespace.",
        ],
    ),
    explanation=[
        dict(heading="split", body=P("""
            ```
            "Ana,12,London".split(",")     # ['Ana', '12', 'London']
            "a,,b".split(",")              # ['a', '', 'b']   empty piece kept
            "  a   b ".split()             # ['a', 'b']       whitespace squashed
            ```

            Get one piece by indexing the list: `"Ana,12,London".split(",")[2]` is `"London"`. Count words with `len(s.split())`.
        """)),
        dict(heading="join", body=P("""
            `sep.join(list)` puts `sep` **between** items (not at the ends):

            ```
            ", ".join(["tea", "milk", "bread"])   # 'tea, milk, bread'
            "\\n".join(["one", "two"])             # two lines
            ```

            Numbers must be converted first: `"-".join(["1", "2"])` works, `"-".join([1, 2])` doesn't.
        """)),
        dict(heading="partition", body=P("""
            `before, sep, after = s.partition(":")` unpacks the three parts into variables. Compared with `.find()` and slicing, there's no index arithmetic and no `-1` trap.
        """)),
        dict(heading="Combining tools", body=P("""
            | Goal | Code |
            |---|---|
            | Reverse word order | `" ".join(s.split()[::-1])` |
            | Tidy spaces | `" ".join(s.split())` |
            | Change separator | `"-".join(s.split("/"))` or `.replace("/", "-")` |
            | Last word | `s.split()[-1]` |
            | Word count | `len(s.split())` |
        """)),
        dict(heading="Building strings efficiently", body=P("""
            `+` is fine for a few pieces. For many pieces, collect them in a list and `.join()` once: it's faster and tidier. For mixing text with values, f-strings are clearest.
        """)),
    ],
    examples=[
        example("Split into pieces", '''
            row = "Ana,12,London"
            parts = row.split(",")
            print(parts)
            print(parts[0], len(parts))
        ''', "['Ana', '12', 'London']\nAna 3", [
            "A comma-separated line.",
            "Cut at every comma.",
            "A list of three strings.",
            "Index it and count it like a string.",
        ]),
        example("Join with a separator", '''
            words = ["red", "green", "blue"]
            print(", ".join(words))
            print(" -> ".join(words))
        ''', "red, green, blue\nred -> green -> blue", [
            "A list of words.",
            "Comma and space between each.",
            "Any separator works.",
        ]),
        example("Reverse the words", '''
            s = input("Sentence: ")
            print(" ".join(s.split()[::-1]))
        ''', "Sentence: Python is fun\nfun is Python", [
            "Read a sentence.",
            "Split, reverse the list, join with spaces.",
        ], stdin="Python is fun\n"),
        example("Partition", '''
            header = "Content-Type: text/html"
            name, sep, value = header.partition(": ")
            print(name, "|", value)
            print("nocolon".partition(":"))
        ''', "Content-Type | text/html\n('nocolon', '', '')", [
            "An HTTP-style header.",
            "Three parts, unpacked into three names.",
            "Before and after the separator.",
            "Missing separator: no crash.",
        ]),
        example("Tidy and re-separate", '''
            messy = "  too   many    spaces  "
            print("[" + " ".join(messy.split()) + "]")
            print("-".join("2026/12/17".split("/")))
        ''', "[too many spaces]\n2026-12-17", [
            "Extra spaces everywhere.",
            "split() squashes whitespace; join puts single spaces back.",
            "Swap one separator for another.",
        ]),
    ],
    applications=[
        dict(title="CSV data", body="Each line is split at commas into fields."),
        dict(title="Search engines", body="Queries are split into words before matching."),
        dict(title="Display", body="`\", \".join(names)` shows lists to people."),
        dict(title="Web requests", body="Headers like `Name: value` are partitioned."),
    ],
    comparison=dict(
        title="split, partition and find",
        intro="Three ways to cut `\"name=Ana\"` at the `=`.",
        columns=["Tool", "Code", "Result", "Missing separator"],
        rows=[
            ["`split`", "`s.split(\"=\")`", "`['name', 'Ana']`", "`['name=Ana']`"],
            ["`partition`", "`s.partition(\"=\")`", "`('name', '=', 'Ana')`", "`(s, '', '')`"],
            ["`find` + slice", "`s[:s.find(\"=\")]`", "`'name'`", "wrong slice (-1)"],
        ],
    ),
    mistakes=[
        mistake("Calling join on the list", '''
            print(["a", "b"].join("-"))
        ''', '''
            print("-".join(["a", "b"]))
        ''', "Lists have no `.join()`: AttributeError. Call it on the separator."),
        mistake("Joining numbers", '''
            print("-".join([1, 2, 3]))
        ''', '''
            print("-".join(["1", "2", "3"]))
        ''', "`.join()` needs strings: TypeError."),
        mistake("split(' ') with extra spaces", '''
            print("a  b".split(" "))   # ['a', '', 'b']
        ''', '''
            print("a  b".split())      # ['a', 'b']
        ''', "With no argument, `.split()` ignores runs of spaces."),
        mistake("Expecting split to change the string", '''
            s = "a,b"
            s.split(",")
            print(s[0])   # 'a' is just the first character
        ''', '''
            parts = "a,b".split(",")
            print(parts[0])
        ''', "`.split()` returns a new list; store it."),
    ],
    best=[
        "Use `.split()` with no argument for words.",
        "Call `.join()` on the separator.",
        "Use `.partition()` to split at one separator safely.",
        "Build many pieces into a list, then join once.",
        "Tidy spacing with `\" \".join(s.split())`.",
    ],
    summary=[
        "`.split(sep)` gives a list of pieces; no argument splits on whitespace.",
        "`sep.join(list)` glues strings with `sep` between them.",
        "`.partition()` returns before, separator and after.",
        "Lists from `.split()` can be indexed, sliced and measured.",
        "Combining split, slice and join reshapes text in one line.",
    ],
    quiz=[
        output('''
            print("a,b,c".split(","))
        ''', ["['a', 'b', 'c']", "abc", "a b c"], 0, ".split() returns a list.",
            whys={1: "The pieces aren't joined back together.", 2: "A list prints with brackets and quotes."}, topic="split"),
        output('''
            print("-".join(["x", "y", "z"]))
        ''', ["x-y-z", "-x-y-z-", "xyz"], 0, "The separator goes between items only.",
            whys={1: "Nothing is added at the ends.", 2: "The - goes between them."}, topic="join"),
        output('''
            print(len("  the  cat sat ".split()))
        ''', ["3", "5", "14"], 0, "Whitespace runs are ignored: three words.",
            whys={1: "Empty pieces aren't kept by split().", 2: "That's the number of characters."}, topic="split"),
        output('''
            print("one two three".split()[-1])
        ''', ["three", "e", "one"], 0, "The last item of the list.",
            whys={1: "Indexing the list gives a word, not a letter.", 2: "-1 is the last item."}, topic="Combining tools"),
        choice("What does `\"k=v=w\".partition(\"=\")` return?", ["('k', '=', 'v=w')", "['k', 'v', 'w']", "('k=v', '=', 'w')", "('k', 'v=w')"], 0,
               "partition cuts at the first separator into three parts.",
               whys={1: "That's split().", 2: "That's rpartition().", 3: "The separator is included as the middle part."}, topic="partition"),
        error('''
            nums = [1, 2, 3]
            print(", ".join(nums))
        ''', 1, ".join() needs strings, not ints.", raises="TypeError", topic="join"),
        blanks("Complete the code so it prints `fun is Python`.", '''
            s = "Python is fun"
            print(" ".join(s.split()___))
        ''', ["[::-1]", "[-1]", ".reverse", "[1:]"], ["[::-1]"], "Reverse the list of words.", expect="fun is Python", topic="Combining tools"),
        match([[".split()", "Text to a list"], [".join()", "A list to text"], [".partition()", "Three parts at the first separator"], [".splitlines()", "Split at line breaks"]],
              prompt="Match each method to what it does.", topic="split"),
        arrange("Arrange the lines so the program prints `2026-12-17`.", ['date = "2026/12/17"', 'parts = date.split("/")', 'print("-".join(parts))'],
                "Split at the slashes, then join with dashes.", expect="2026-12-17", topic="Combining tools"),
        write("Print the words of `\"a b c\"` joined with `+`.", "a+b+c", '''
            print("+".join("a b c".split()))
        ''', 'print("+".join("a b c".split()))', topic="join"),
    ],
    tasks=[
        task("easy", "CSV fields", "With `row = \"Ana,12,London\"`, split it and print each field on its own line with a label:\n\n```\nName: Ana\nAge: 12\nCity: London\n```",
             requirements=["Use `.split(\",\")`."], constraints=MAN, starter='row = "Ana,12,London"\n',
             solution='row = "Ana,12,London"\nparts = row.split(",")\nprint("Name:", parts[0])\nprint("Age:", parts[1])\nprint("City:", parts[2])', out="Name: Ana\nAge: 12\nCity: London", hints=["parts = row.split(\",\")", "parts[0]"]),
        task("easy", "Shopping list", "With `items = [\"eggs\", \"milk\", \"bread\"]`, print them joined with commas, then one per line:\n\n```\neggs, milk, bread\neggs\nmilk\nbread\n```",
             requirements=["Two `.join()` calls."], constraints=MAN, starter='items = ["eggs", "milk", "bread"]\n',
             solution='items = ["eggs", "milk", "bread"]\nprint(", ".join(items))\nprint("\\n".join(items))', out="eggs, milk, bread\neggs\nmilk\nbread", hints=["\", \".join(items)", "\"\\n\".join(items)"]),
        task("easy", "Word count", "With `text = \"  The quick  brown fox  \"`, print how many words it has and the tidied text:\n\n```\nWords: 4\nThe quick brown fox\n```",
             requirements=["Use `.split()` with no argument."], constraints=MAN, starter='text = "  The quick  brown fox  "\n',
             solution='text = "  The quick  brown fox  "\nwords = text.split()\nprint("Words:", len(words))\nprint(" ".join(words))', out="Words: 4\nThe quick brown fox", hints=["len(text.split())", "\" \".join(...)"]),
        task("easy", "Key and value", "With `setting = \"colour=blue\"`, use `.partition()` to print the key and value:\n\n```\ncolour -> blue\n```",
             requirements=["Use `.partition()`."], constraints=MAN, starter='setting = "colour=blue"\n',
             solution='setting = "colour=blue"\nkey, sep, value = setting.partition("=")\nprint(key, "->", value)', out="colour -> blue", hints=["Three names on the left.", "key, sep, value = ..."]),
        task("easy", "New separator", "With `date = \"17/12/2026\"`, print it with dashes and with the parts reversed (`2026-12-17`):\n\n```\n17-12-2026\n2026-12-17\n```",
             requirements=["Use split and join."], constraints=MAN, starter='date = "17/12/2026"\n',
             solution='date = "17/12/2026"\nparts = date.split("/")\nprint("-".join(parts))\nprint("-".join(parts[::-1]))', out="17-12-2026\n2026-12-17", hints=["parts = date.split(\"/\")", "parts[::-1]"]),
        task("intermediate", "Reverse the words", "Ask for a sentence and print its words in reverse order:\n\n```\nSentence: I love coding in Python\nReversed: Python in coding love I\n```",
             requirements=["Split, slice, join."], constraints=MAN + INP, starter="", stdin="I love coding in Python\n",
             solution='s = input("Sentence: ")\nprint("Reversed:", " ".join(s.split()[::-1]))', out="Sentence: I love coding in Python\nReversed: Python in coding love I",
             tests=[T("works for one word", "run_program('Hello\\n')", "Sentence: Hello\nReversed: Hello", hidden=True)], hints=["s.split()[::-1]", "\" \".join(...)"]),
        task("intermediate", "Name flip", "Ask for a full name as `First Last` and print it as `LAST, First`:\n\n```\nName: ada lovelace\nLOVELACE, Ada\n```",
             requirements=["Use `.split()`."], constraints=MAN + INP, starter="", stdin="ada lovelace\n",
             solution='first, last = input("Name: ").split()\nprint(last.upper() + ", " + first.capitalize())', out="Name: ada lovelace\nLOVELACE, Ada",
             tests=[T("works for Alan Turing", "run_program('Alan Turing\\n')", "Name: Alan Turing\nTURING, Alan", hidden=True)], hints=["first, last = ....split()", "last.upper()"]),
        task("intermediate", "Acronym", "Ask for three words and make an acronym from their first letters in capitals (split, then take `[0]` of each):\n\n```\nWords: portable network graphics\nAcronym: PNG\n```",
             requirements=["Use `.split()` and indexing."], constraints=MAN + INP, starter="", stdin="portable network graphics\n",
             solution='w = input("Words: ").split()\nprint("Acronym:", (w[0][0] + w[1][0] + w[2][0]).upper())', out="Words: portable network graphics\nAcronym: PNG",
             tests=[T("works for as soon as", "run_program('as soon possible\\n')", "Words: as soon possible\nAcronym: ASP", hidden=True)], hints=["w[0][0] is the first letter of the first word.", ".upper() at the end."]),
        task("intermediate", "Slug maker", "Turn a title into a web address slug: strip, lower case, words joined with `-`:\n\n```\nTitle:   My First  Blog Post \nSlug: my-first-blog-post\n```",
             requirements=["Use split and join."], constraints=MAN + INP, starter="", stdin="  My First  Blog Post \n",
             solution='title = input("Title: ")\nprint("Slug:", "-".join(title.lower().split()))', out="Title:   My First  Blog Post\nSlug: my-first-blog-post",
             tests=[T("works for Hello World", "run_program('Hello World\\n')", "Title: Hello World\nSlug: hello-world", hidden=True)], hints=["title.lower().split()", "\"-\".join(...)"]),
        task("intermediate", "Header parts", "Ask for an HTTP-style header like `Host: example.com` and print the name and value, using `.partition(\":\")` and stripping the value:\n\n```\nHeader: Host: example.com\nName: Host\nValue: example.com\n```",
             requirements=["Use `.partition()`."], constraints=MAN + INP, starter="", stdin="Host: example.com\n",
             solution='name, sep, value = input("Header: ").partition(":")\nprint("Name:", name)\nprint("Value:", value.strip())', out="Header: Host: example.com\nName: Host\nValue: example.com",
             tests=[T("only first colon", "run_program('Time: 09:45\\n')", "Header: Time: 09:45\nName: Time\nValue: 09:45", hidden=True)], hints=["partition cuts at the first colon.", "value.strip()"]),
        task("advanced", "Title case, my way", "`.title()` capitalises after apostrophes (`It'S`). Instead, capitalise each word with `.capitalize()`. For a sentence of exactly four words:\n\n```\nSentence: it's a SUNNY day\nResult: It's A Sunny Day\n```",
             requirements=["Split into four names, then join."], constraints=MAN + INP, starter="", stdin="it's a SUNNY day\n",
             solution='a, b, c, d = input("Sentence: ").split()\nprint("Result:", " ".join([a.capitalize(), b.capitalize(), c.capitalize(), d.capitalize()]))', out="Sentence: it's a SUNNY day\nResult: It's A Sunny Day",
             tests=[T("works for another", "run_program(\"don't STOP me now\\n\")", "Sentence: don't STOP me now\nResult: Don't Stop Me Now", hidden=True)], hints=["a, b, c, d = ....split()", "\" \".join([...])"]),
        task("advanced", "Middle words", "Ask for a sentence and print it without its first and last words, and how many words are left:\n\n```\nSentence: please keep these words thanks\nMiddle: keep these words\nWords kept: 3\n```",
             requirements=["Slice the list."], constraints=MAN + INP, starter="", stdin="please keep these words thanks\n",
             solution='words = input("Sentence: ").split()\nmiddle = words[1:-1]\nprint("Middle:", " ".join(middle))\nprint("Words kept:", len(middle))', out="Sentence: please keep these words thanks\nMiddle: keep these words\nWords kept: 3",
             tests=[T("two words", "run_program('hello there\\n')", "Sentence: hello there\nMiddle: \nWords kept: 0", hidden=True)], hints=["words[1:-1]", "\" \".join(middle)"]),
        task("advanced", "Path tools", "Ask for a file path with `/` separators. Print the folder (everything before the last `/`), the file name, and the folder names joined with ` > `:\n\n```\nPath: home/ana/docs/cv.pdf\nFolder: home/ana/docs\nFile: cv.pdf\nBreadcrumb: home > ana > docs\n```",
             requirements=["Use `.rpartition()`, split and join."], constraints=MAN + INP, starter="", stdin="home/ana/docs/cv.pdf\n",
             solution='folder, sep, file = input("Path: ").rpartition("/")\nprint("Folder:", folder)\nprint("File:", file)\nprint("Breadcrumb:", " > ".join(folder.split("/")))', out="Path: home/ana/docs/cv.pdf\nFolder: home/ana/docs\nFile: cv.pdf\nBreadcrumb: home > ana > docs",
             tests=[T("works for a short path", "run_program('pics/cat.png\\n')", "Path: pics/cat.png\nFolder: pics\nFile: cat.png\nBreadcrumb: pics", hidden=True)], hints=["rpartition cuts at the last /.", "\" > \".join(folder.split(\"/\"))"]),
        task("debugging", "Fix: join on the list", "This crashes with `AttributeError`. Fix it:\n\n```\na-b-c\n```",
             requirements=["Keep the separator."], constraints=MAN, starter='letters = ["a", "b", "c"]\nprint(letters.join("-"))\n',
             solution='letters = ["a", "b", "c"]\nprint("-".join(letters))', out="a-b-c", hints=["join belongs to the separator.", "\"-\".join(letters)"]),
        task("debugging", "Fix: empty words", "This counts 6 words because of double spaces. Fix it so it counts 3:\n\n```\n3\n```",
             requirements=["Keep `.split`."], constraints=MAN, starter='s = "one  two   three"\nprint(len(s.split(" ")))\n',
             solution='s = "one  two   three"\nprint(len(s.split()))', out="3", hints=["split(\" \") keeps empty pieces.", "Use split() with no argument."]),
        task("real-world", "Contact card", "Ask for a CSV line `name,email,phone` and print a contact card. The name in title case, the email in lower case, and the phone digits with spaces removed:\n\n```\nCSV: ada LOVELACE,Ada@Example.com,07700 900 123\nName: Ada Lovelace\nEmail: ada@example.com\nPhone: 07700900123\n```",
             requirements=["Split into three names, then clean each."], constraints=MAN + INP, starter="", stdin="ada LOVELACE,Ada@Example.com,07700 900 123\n",
             solution='name, email, phone = input("CSV: ").split(",")\nprint("Name:", name.strip().title())\nprint("Email:", email.strip().lower())\nprint("Phone:", "".join(phone.split()))',
             out="CSV: ada LOVELACE,Ada@Example.com,07700 900 123\nName: Ada Lovelace\nEmail: ada@example.com\nPhone: 07700900123",
             tests=[T("works with spaces after commas", "run_program('bo li, BO@X.IO, 123 45\\n')", "CSV: bo li, BO@X.IO, 123 45\nName: Bo Li\nEmail: bo@x.io\nPhone: 12345", hidden=True)],
             hints=["name, email, phone = ....split(\",\")", "\"\".join(phone.split())"]),
    ],
    challenge=challenge("Intermediate", "Sentence stats",
        "Ask for a sentence. Print the number of words, the first and last words, the longest of the first and last words (use `max(..., key=len)`), and the sentence with `_` instead of spaces:\n\n```\nSentence: Strings are surprisingly powerful\nWords: 4\nFirst: Strings\nLast: powerful\nLonger end: powerful\nSnake: Strings_are_surprisingly_powerful\n```",
        requirements=["Use split and join."], constraints=MAN + INP, starter="", stdin="Strings are surprisingly powerful\n",
        solution='words = input("Sentence: ").split()\nprint("Words:", len(words))\nprint("First:", words[0])\nprint("Last:", words[-1])\nprint("Longer end:", max(words[0], words[-1], key=len))\nprint("Snake:", "_".join(words))',
        out="Sentence: Strings are surprisingly powerful\nWords: 4\nFirst: Strings\nLast: powerful\nLonger end: powerful\nSnake: Strings_are_surprisingly_powerful",
        tests=[T("works for a short one", "run_program('Python rocks\\n')", "Sentence: Python rocks\nWords: 2\nFirst: Python\nLast: rocks\nLonger end: Python\nSnake: Python_rocks", hidden=True)],
        hints=["words = ....split()", "max(a, b, key=len)"]),
)

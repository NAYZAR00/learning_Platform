"""Module 11, lessons 1-2: Opening files and Reading files."""
from lib import *

FILE = ["Use what you know so far, up to this lesson.",
        "Spelling, spaces and capital letters in the output must match exactly.",
        "Use the file names given: the tests read and write those files."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]


def mk(name, text):
    """Setup code that creates a file for an exercise (writing is taught in lesson 3)."""
    return (f"# Setup: this creates {name} for the exercise\n"
            f"setup = open({name!r}, \"w\", encoding=\"utf-8\")\n"
            f"setup.write({text!r})\n"
            f"setup.close()\n\n")


OPENS = "_calls('open') >= 2"   # the setup opens once; the learner's code must open too

L1 = lesson(
    title="Opening files",
    minutes=35,
    objectives=[
        "Explain why programs store data in files.",
        "Open a file with `open()` and a mode.",
        "Choose between the read, write and append modes.",
        "Give a file name or path, and an encoding.",
        "Handle a file that can't be opened.",
    ],
    intro=P("""
        Everything your programs have stored so far vanished the moment they finished. Variables live in memory, and memory is wiped when a program ends.

        **Files** are how programs remember: a saved game, a shopping list, a year of exam results. In this module you'll read and write text, CSV and JSON files. It all starts with one function: `open()`.
    """),
    definition=P("""
        `open()` connects your program to a file on disk and gives back a **file object** you use to read or write:

        ```
        f = open("notes.txt", "r", encoding="utf-8")
        print(f.read())
        f.close()
        ```

        The arguments are the file's **name** (or path), the **mode** (`"r"` read, `"w"` write, `"a"` append) and the **encoding**, the way text is stored as bytes.
    """),
    why=P("""
        - **Data that lasts**: files keep information after the program stops.
        - **Sharing**: other programs (and people) can open the same files.
        - **Big data**: a file can hold far more than you'd ever type in.
    """),
    how=P("""
        1. `open(name, mode, encoding="utf-8")` asks the operating system for the file.
        2. In read mode the file must already exist, or Python raises `FileNotFoundError`.
        3. Write and append modes create the file if it's missing.
        4. You use the file object (`read()`, `write()`, ...), then `close()` it.

        In this lesson the exercises create their files for you in a **setup** block. Writing files properly comes in lesson 3.
    """),
    syntax=dict(
        code=D('''
            setup = open("hello.txt", "w", encoding="utf-8")
            setup.write("Hello, file!")
            setup.close()

            f = open("hello.txt", "r", encoding="utf-8")
            print(f.read())
            f.close()
        '''),
        notes=[
            "Setup: open a new file for writing.",
            "Put some text in it.",
            "Close it so the text is saved.",
            "Open the same file for reading.",
            "read() gives back the whole text.",
            "Close the file when you're done.",
        ],
    ),
    explanation=[
        dict(heading="The open() function", body=P("""
            ```
            f = open("scores.txt", "r", encoding="utf-8")
            ```

            `open()` returns a file object. Keep it in a variable (often `f` or `file`) and call methods on it. The file stays open until you call `f.close()`.
        """)),
        dict(heading="File modes", body=P("""
            | Mode | Meaning | If the file is missing | If it exists |
            |---|---|---|---|
            | `"r"` | read (the default) | `FileNotFoundError` | read from the start |
            | `"w"` | write | create it | **empty it first** |
            | `"a"` | append | create it | add to the end |
            | `"x"` | create | create it | `FileExistsError` |

            Leaving the mode out means `"r"`.
        """)),
        dict(heading="File paths", body=P("""
            A plain name like `"notes.txt"` means "in the current folder", the folder your program runs in.

            A path adds folders: `"data/notes.txt"`. Use forward slashes `/`; they work on every system. The folder must already exist.
        """)),
        dict(heading="Text encoding", body=P("""
            Computers store text as bytes. The **encoding** says how. `"utf-8"` handles every language and emoji, and is the standard today:

            ```
            open("menu.txt", "r", encoding="utf-8")
            ```

            Always give it: without it, Python uses the computer's default, which differs between systems.
        """)),
        dict(heading="When a file can't be opened", body=P("""
            ```
            try:
                f = open("missing.txt", encoding="utf-8")
            except FileNotFoundError:
                print("No such file")
            ```

            Other problems raise `IsADirectoryError` (a folder's name) or `PermissionError` (not allowed). All of them are kinds of `OSError`.
        """)),
    ],
    examples=[
        example("Open, read, close", '''
            setup = open("greeting.txt", "w", encoding="utf-8")
            setup.write("Good morning!")
            setup.close()

            f = open("greeting.txt", "r", encoding="utf-8")
            text = f.read()
            f.close()
            print(text)
        ''', "Good morning!", [
            "Setup: create a file.",
            "Give it some text.",
            "Save it by closing.",
            "Open it for reading.",
            "Read all of it into a variable.",
            "Close it.",
            "Use the text.",
        ]),
        example("The file object", '''
            setup = open("info.txt", "w", encoding="utf-8")
            setup.close()

            f = open("info.txt", "r", encoding="utf-8")
            print(f.name)
            print(f.mode)
            print(f.closed)
            f.close()
            print(f.closed)
        ''', "info.txt\nr\nFalse\nTrue", [
            "Setup: create an empty file.",
            "Close it.",
            "Open it for reading.",
            "The name it was opened with.",
            "The mode.",
            "Still open, so closed is False.",
            "Close it...",
            "...and now closed is True.",
        ]),
        example("Read is the default mode", '''
            setup = open("motto.txt", "w", encoding="utf-8")
            setup.write("Keep going.")
            setup.close()

            f = open("motto.txt", encoding="utf-8")
            print(f.mode, "-", f.read())
            f.close()
        ''', "r - Keep going.", [
            "Setup...",
            "...some text...",
            "...saved.",
            "No mode given...",
            "...so it's \"r\".",
            "Close it.",
        ]),
        example("A missing file", '''
            try:
                f = open("no_such_notes.txt", encoding="utf-8")
                print(f.read())
                f.close()
            except FileNotFoundError as e:
                print("Can't open:", e.filename)
        ''', "Can't open: no_such_notes.txt", [
            "Try...",
            "...to open a file that doesn't exist.",
            "Skipped.",
            "Skipped.",
            "Read mode needs the file to exist.",
            "e.filename names the missing file.",
        ]),
        example("Write mode empties the file", '''
            setup = open("draft.txt", "w", encoding="utf-8")
            setup.write("old text")
            setup.close()

            f = open("draft.txt", "w", encoding="utf-8")
            f.close()

            f = open("draft.txt", encoding="utf-8")
            print(repr(f.read()))
            f.close()
        ''', "''", [
            "Setup: a file...",
            "...with some text...",
            "...saved.",
            "Opening in \"w\" mode empties it straight away...",
            "...even though nothing is written.",
            "Open it again to look.",
            "Empty: the old text is gone.",
            "Close it.",
        ]),
    ],
    applications=[
        dict(title="Saved games", body="Load the player's progress when the game starts."),
        dict(title="Settings", body="Read a settings file so choices are remembered."),
        dict(title="School data", body="Open a file of marks instead of typing them in."),
        dict(title="Logs", body="Open a log file to add a line for every event."),
    ],
    comparison=dict(
        title="Which mode?",
        intro="Choosing the mode for open().",
        columns=["You want to", "Mode", "Careful"],
        rows=[
            ["look at what's in a file", "`\"r\"`", "the file must exist"],
            ["save new contents", "`\"w\"`", "old contents are deleted"],
            ["add to the end", "`\"a\"`", "earlier contents stay"],
            ["make a brand-new file only", "`\"x\"`", "fails if it already exists"],
        ],
    ),
    mistakes=[
        mistake("Opening with \"w\" to read", '''
            f = open("scores.txt", "w", encoding="utf-8")
            print(f.read())
        ''', '''
            f = open("scores.txt", "r", encoding="utf-8")
            print(f.read())
        ''', "\"w\" empties the file, and you can't read in write mode."),
        mistake("Forgetting the quotes", '''
            f = open(notes.txt)
        ''', '''
            f = open("notes.txt", encoding="utf-8")
        ''', "The name is a string."),
        mistake("No encoding", '''
            f = open("menu.txt")
        ''', '''
            f = open("menu.txt", encoding="utf-8")
        ''', "Without it, the result can differ between computers."),
        mistake("Never closing", '''
            f = open("log.txt", "a", encoding="utf-8")
            f.write("done\\n")
        ''', '''
            f = open("log.txt", "a", encoding="utf-8")
            f.write("done\\n")
            f.close()
        ''', "Closing makes sure the data is saved and the file is released."),
    ],
    best=[
        "Always give an encoding: `encoding=\"utf-8\"`.",
        "Pick the mode deliberately; remember \"w\" empties the file.",
        "Close every file you open.",
        "Catch `FileNotFoundError` when the file might be missing.",
        "Use forward slashes in paths.",
    ],
    summary=[
        "Files keep data after a program ends.",
        "`open(name, mode, encoding=\"utf-8\")` returns a file object.",
        "Modes: r (read), w (write, empties), a (append), x (create).",
        "Reading a missing file raises FileNotFoundError.",
        "Close a file when you've finished with it.",
    ],
    quiz=[
        output('''
            setup = open("q_mode.txt", "w", encoding="utf-8")
            setup.close()

            f = open("q_mode.txt", encoding="utf-8")
            print(f.mode)
            f.close()
        ''', ["r", "w", "a"], 0, "With no mode, open() reads.",
            whys={1: "\"w\" must be given.", 2: "\"a\" must be given."}, topic="File modes"),
        output('''
            setup = open("q_wipe.txt", "w", encoding="utf-8")
            setup.write("abc")
            setup.close()

            f = open("q_wipe.txt", "w", encoding="utf-8")
            f.close()
            f = open("q_wipe.txt", encoding="utf-8")
            print(len(f.read()))
            f.close()
        ''', ["0", "3", "abc"], 0, "Opening with \"w\" empties the file.",
            whys={1: "The text was wiped by the second \"w\".", 2: "len() gives a number."}, topic="File modes"),
        output('''
            setup = open("q_name.txt", "w", encoding="utf-8")
            setup.close()
            f = open("q_name.txt", encoding="utf-8")
            print(f.name, f.closed)
            f.close()
        ''', ["q_name.txt False", "q_name.txt True", "r False"], 0, "The file is still open when printed.",
            whys={1: "close() hasn't run yet.", 2: "f.name is the file's name."}, topic="The open() function"),
        error('''
            f = open("never_made_q.txt", "r", encoding="utf-8")
            print(f.read())
            f.close()
        ''', 0, "Read mode needs the file to exist.", raises="FileNotFoundError", topic="When a file can't be opened"),
        choice("Which mode adds to the end of a file and keeps what's already there?", ['"a"', '"w"', '"r"', '"x"'], 0,
               "Append mode.", whys={1: "That empties the file.", 2: "That only reads.", 3: "That only creates new files."}, topic="File modes"),
        choice("Why should you write `encoding=\"utf-8\"`?", ["So the text is read the same way on every computer", "To make the file smaller", "Because open() needs it to run", "To open the file faster"], 0,
               "Default encodings differ between systems.", whys={1: "Size isn't the point.", 2: "It runs without it, but may misread text.", 3: "Speed isn't the point."}, topic="Text encoding"),
        choice('What does the name `"data/notes.txt"` mean?', ["notes.txt inside a folder called data", "A file called data with a note", "Two files: data and notes.txt", "A website address"], 0,
               "Folders come before the file name, separated by /.", whys={1: "data is a folder.", 2: "It's one path.", 3: "It's a file path."}, topic="File paths"),
        blanks("Complete the code so it prints `Can't find it`.", '''
            try:
                f = ___("missing_q_file.txt", encoding="utf-8")
            except ___:
                print("Can't find it")
        ''', ["open", "FileNotFoundError", "read", "ValueError"], ["open", "FileNotFoundError"], "open() raises FileNotFoundError.", expect="Can't find it", topic="When a file can't be opened"),
        match([['"r"', "Read an existing file"], ['"w"', "Write, emptying the file first"], ['"a"', "Add to the end"], ['"x"', "Create a new file only"]],
              prompt="Match each mode to what it does.", topic="File modes"),
        arrange("Arrange the lines so the program prints `ready`.", ['setup = open("q_ready.txt", "w", encoding="utf-8")', 'setup.write("ready")', "setup.close()", 'f = open("q_ready.txt", encoding="utf-8")', "print(f.read())", "f.close()"],
                "Create the file, then open, read and close it.", expect="ready", topic="The open() function"),
        write('Open `q_hi.txt` (it\'s created for you below) for reading with utf-8, print its text and close it.\n\n```\nsetup = open("q_hi.txt", "w", encoding="utf-8")\nsetup.write("hi")\nsetup.close()\n```', "hi", '''
            setup = open("q_hi.txt", "w", encoding="utf-8")
            setup.write("hi")
            setup.close()
            f = open("q_hi.txt", "r", encoding="utf-8")
            print(f.read())
            f.close()
        ''', "open, read, close.", topic="Text encoding"),
    ],
    tasks=[
        task("easy", "Open and print", "Open `poem.txt` for reading, print its contents and close it:\n\n```\nRoses are red\n```",
             requirements=["Use open(), read() and close()."], constraints=FILE, starter=mk("poem.txt", "Roses are red"),
             solution=mk("poem.txt", "Roses are red") + 'f = open("poem.txt", "r", encoding="utf-8")\nprint(f.read())\nf.close()', out="Roses are red",
             tests=[T("opens", OPENS, True, hidden=True), T("closes", "_calls('close') >= 2", True, hidden=True)], hints=["open(\"poem.txt\", \"r\", encoding=\"utf-8\")", "print(f.read()), then f.close()"]),
        task("easy", "File facts", "Open `facts.txt` and print its name, its mode and whether it's closed, then close it and print `closed` again:\n\n```\nfacts.txt\nr\nFalse\nTrue\n```",
             requirements=["Use f.name, f.mode and f.closed."], constraints=FILE, starter=mk("facts.txt", ""),
             solution=mk("facts.txt", "") + 'f = open("facts.txt", "r", encoding="utf-8")\nprint(f.name)\nprint(f.mode)\nprint(f.closed)\nf.close()\nprint(f.closed)', out="facts.txt\nr\nFalse\nTrue",
             tests=[T("opens", OPENS, True, hidden=True)], hints=["f.name, f.mode and f.closed are attributes: no brackets.", "Print f.closed before and after close()."]),
        task("easy", "Count the characters", "Read `word.txt` and print how many characters it has:\n\n```\nCharacters: 11\n```",
             requirements=["Use len() on the text."], constraints=FILE, starter=mk("word.txt", "programming"),
             solution=mk("word.txt", "programming") + 'f = open("word.txt", encoding="utf-8")\ntext = f.read()\nf.close()\nprint("Characters:", len(text))', out="Characters: 11",
             tests=[T("opens", OPENS, True, hidden=True)], hints=["Save f.read() in a variable.", "len(text)"]),
        task("easy", "Handle a missing file", "Try to open `secret.txt` (it doesn't exist). Catch the error and print `secret.txt not found`:\n\n```\nsecret.txt not found\n```",
             requirements=["Catch FileNotFoundError."], constraints=FILE, starter="",
             solution='try:\n    f = open("secret.txt", encoding="utf-8")\n    print(f.read())\n    f.close()\nexcept FileNotFoundError:\n    print("secret.txt not found")', out="secret.txt not found",
             tests=[T("try", "_has('Try')", True, hidden=True), T("catches", "'FileNotFoundError' in _SOURCE", True, hidden=True)], hints=["Put open() in a try block.", "except FileNotFoundError:"]),
        task("easy", "Shout the file", "Read `quiet.txt` and print its text in capital letters:\n\n```\nPLEASE BE QUIET\n```",
             requirements=["Read the file; don't type the text."], constraints=FILE, starter=mk("quiet.txt", "please be quiet"),
             solution=mk("quiet.txt", "please be quiet") + 'f = open("quiet.txt", encoding="utf-8")\ntext = f.read()\nf.close()\nprint(text.upper())', out="PLEASE BE QUIET",
             tests=[T("opens", OPENS, True, hidden=True), T("not typed", "'PLEASE' not in _SOURCE", True, hidden=True)], hints=["Read into a variable first.", "text.upper()"]),
        task("intermediate", "Ask for a file name", "Ask for a file name, then print its text, or `No file called NAME` if it doesn't exist. Two files are created for you:\n\n```\nFile: a.txt\napple\n```",
             requirements=["Catch FileNotFoundError."], constraints=FILE + INP, stdin="a.txt\n", starter=mk("a.txt", "apple") + mk("b.txt", "banana"),
             solution=mk("a.txt", "apple") + mk("b.txt", "banana") + 'name = input("File: ")\ntry:\n    f = open(name, encoding="utf-8")\nexcept FileNotFoundError:\n    print("No file called", name)\nelse:\n    print(f.read())\n    f.close()',
             out="File: a.txt\napple", tests=[T("other", "run_program('b.txt\\n')", "File: b.txt\nbanana", hidden=True), T("missing", "run_program('c.txt\\n')", "File: c.txt\nNo file called c.txt", hidden=True)], hints=["open(name, encoding=\"utf-8\") inside try.", "Read and close in else."]),
        task("intermediate", "Read function", "Write `read_text(name)` that returns the whole text of a file, or `None` if it doesn't exist. Print the results for `motto.txt` and `nope.txt`:\n\n```\nTry, try again\nNone\n```",
             requirements=["Close the file before returning."], constraints=FILE, starter=mk("motto.txt", "Try, try again"),
             solution=mk("motto.txt", "Try, try again") + 'def read_text(name):\n    try:\n        f = open(name, encoding="utf-8")\n    except FileNotFoundError:\n        return None\n    text = f.read()\n    f.close()\n    return text\n\nprint(read_text("motto.txt"))\nprint(read_text("nope.txt"))',
             out="Try, try again\nNone", tests=[T("value", "read_text('motto.txt')", "Try, try again", hidden=True), T("missing", "read_text('zzz.txt')", None, hidden=True)], hints=["Return None in the except block.", "Read, close, then return the text."]),
        task("intermediate", "Count the words", "Read `speech.txt` and print how many words it has:\n\n```\nWords: 9\n```",
             requirements=["Use split()."], constraints=FILE, starter=mk("speech.txt", "We shall go on to the end, whatever happens."),
             solution=mk("speech.txt", "We shall go on to the end, whatever happens.") + 'f = open("speech.txt", encoding="utf-8")\ntext = f.read()\nf.close()\nprint("Words:", len(text.split()))', out="Words: 9",
             tests=[T("opens", OPENS, True, hidden=True)], hints=["text.split() splits on spaces.", "len() of the list."]),
        task("intermediate", "Which mode?", "Write `mode_for(task)` that returns `\"r\"` for `read`, `\"w\"` for `replace`, `\"a\"` for `add` and `\"x\"` for `new`, using a dictionary. Print them:\n\n```\nr\nw\na\nx\n```",
             requirements=["Use a dictionary."], constraints=FILE, starter="",
             solution='MODES = {"read": "r", "replace": "w", "add": "a", "new": "x"}\n\ndef mode_for(task):\n    return MODES[task]\n\nfor t in ["read", "replace", "add", "new"]:\n    print(mode_for(t))', out="r\nw\na\nx",
             tests=[T("values", "[mode_for('add'), mode_for('read')]", ["a", "r"], hidden=True), T("dict", "_has('Dict')", True, hidden=True)], hints=["A dictionary from task to mode.", "Return MODES[task]."]),
        task("intermediate", "Open from a folder", "The setup puts `menu.txt` in a folder called `cafe`. Open it using the path `cafe/menu.txt` and print the text:\n\n```\nTea, coffee, cake\n```",
             requirements=["Use a path with a folder."], constraints=FILE,
             starter='# Setup: this makes the cafe folder and the menu file\nimport os\nos.makedirs("cafe", exist_ok=True)\n' + mk("cafe/menu.txt", "Tea, coffee, cake"),
             solution='# Setup: this makes the cafe folder and the menu file\nimport os\nos.makedirs("cafe", exist_ok=True)\n' + mk("cafe/menu.txt", "Tea, coffee, cake") + 'f = open("cafe/menu.txt", encoding="utf-8")\nprint(f.read())\nf.close()',
             out="Tea, coffee, cake", tests=[T("path", "_SOURCE.count('cafe/menu.txt') >= 2", True, hidden=True)], hints=["The path is \"cafe/menu.txt\".", "Use forward slashes."]),
        task("advanced", "Try several files", "Write `first_existing(names)` that returns the name of the first file in the list that can be opened, or `None`. Use it to print which settings file is used:\n\n```\nUsing: settings.txt\nNone\n```",
             requirements=["Open and close each file you try."], constraints=FILE, starter=mk("settings.txt", "dark mode"),
             solution=mk("settings.txt", "dark mode") + 'def first_existing(names):\n    for name in names:\n        try:\n            f = open(name, encoding="utf-8")\n        except FileNotFoundError:\n            continue\n        f.close()\n        return name\n    return None\n\nprint("Using:", first_existing(["my_settings.txt", "settings.txt", "default.txt"]))\nprint(first_existing(["x.txt", "y.txt"]))',
             out="Using: settings.txt\nNone", tests=[T("first", "first_existing(['settings.txt', 'nope.txt'])", "settings.txt", hidden=True), T("empty", "first_existing([])", None, hidden=True)], hints=["continue to the next name on FileNotFoundError.", "Close the file, then return the name."]),
        task("advanced", "File report", "Write `describe(name)` that returns `NAME: C characters, W words`, or `NAME: missing`. Describe the two files:\n\n```\nnote.txt: 18 characters, 4 words\nlost.txt: missing\n```",
             requirements=["Catch FileNotFoundError."], constraints=FILE, starter=mk("note.txt", "Buy milk and eggs."),
             solution=mk("note.txt", "Buy milk and eggs.") + 'def describe(name):\n    try:\n        f = open(name, encoding="utf-8")\n    except FileNotFoundError:\n        return f"{name}: missing"\n    text = f.read()\n    f.close()\n    return f"{name}: {len(text)} characters, {len(text.split())} words"\n\nprint(describe("note.txt"))\nprint(describe("lost.txt"))',
             out="note.txt: 18 characters, 4 words\nlost.txt: missing", tests=[T("missing", "describe('q.txt')", "q.txt: missing", hidden=True)], hints=["len(text) and len(text.split()).", "Return the missing message in except."]),
        task("advanced", "Safe opener", "Write `open_message(name)` that returns the file's text, or a message: `not found` (FileNotFoundError), `that's a folder` (IsADirectoryError), or `can't open: TYPE` for any other OSError. Test it on a file, a missing file and the folder `box`:\n\n```\nhello\nnot found\nthat's a folder\n```",
             requirements=["Specific errors before OSError."], constraints=FILE,
             starter='# Setup: this makes a folder and a file\nimport os\nos.makedirs("box", exist_ok=True)\n' + mk("hello.txt", "hello"),
             solution='# Setup: this makes a folder and a file\nimport os\nos.makedirs("box", exist_ok=True)\n' + mk("hello.txt", "hello") + 'def open_message(name):\n    try:\n        f = open(name, encoding="utf-8")\n    except FileNotFoundError:\n        return "not found"\n    except IsADirectoryError:\n        return "that\'s a folder"\n    except OSError as e:\n        return "can\'t open: " + type(e).__name__\n    text = f.read()\n    f.close()\n    return text\n\nprint(open_message("hello.txt"))\nprint(open_message("missing.txt"))\nprint(open_message("box"))',
             out="hello\nnot found\nthat's a folder", tests=[T("folder", "open_message('.')", "that's a folder", hidden=True)], hints=["IsADirectoryError happens when you open a folder.", "except OSError as e last."]),
        task("debugging", "Fix: wrong mode", "This program empties the file and then fails to read it. Fix the mode:\n\n```\nKeep this safe\n```",
             requirements=["Change only the mode."], constraints=FILE, starter=mk("safe.txt", "Keep this safe") + 'f = open("safe.txt", "w", encoding="utf-8")\nprint(f.read())\nf.close()\n',
             solution=mk("safe.txt", "Keep this safe") + 'f = open("safe.txt", "r", encoding="utf-8")\nprint(f.read())\nf.close()', out="Keep this safe",
             tests=[T("kept", "_file('safe.txt')", "Keep this safe", hidden=True)], hints=["\"w\" empties the file.", "Use \"r\"."]),
        task("debugging", "Fix: the name", "The file name is missing its quotes, and the extension is wrong. Fix the open line:\n\n```\nTODO: water plants\n```",
             requirements=["Open todo.txt."], constraints=FILE, starter=mk("todo.txt", "TODO: water plants") + 'f = open(todo.text, encoding="utf-8")\nprint(f.read())\nf.close()\n',
             solution=mk("todo.txt", "TODO: water plants") + 'f = open("todo.txt", encoding="utf-8")\nprint(f.read())\nf.close()', out="TODO: water plants", hints=["File names are strings.", "\"todo.txt\""]),
        task("real-world", "Notice board", "A school keeps today's notice in `notice.txt`. Ask for the reader's name and greet them, then show the notice, or `No notice today` if there's no file. Print a line of 20 `-` around the notice:\n\n```\nName: Ana\nHello, Ana!\n--------------------\nSports day is Friday\n--------------------\n```",
             requirements=["Handle a missing notice."], constraints=FILE + INP, stdin="Ana\n", starter=mk("notice.txt", "Sports day is Friday"),
             solution=mk("notice.txt", "Sports day is Friday") + 'name = input("Name: ")\nprint(f"Hello, {name}!")\ntry:\n    f = open("notice.txt", encoding="utf-8")\nexcept FileNotFoundError:\n    print("No notice today")\nelse:\n    print("-" * 20)\n    print(f.read())\n    print("-" * 20)\n    f.close()',
             out="Name: Ana\nHello, Ana!\n--------------------\nSports day is Friday\n--------------------", sample_lines=2,
             tests=[T("other name", "run_program('Bo\\n').split(chr(10))[:2]", ["Name: Bo", "Hello, Bo!"], hidden=True), T("handles missing", "'FileNotFoundError' in _SOURCE", True, hidden=True)], hints=["Greet before opening the file.", "Print the lines in else."]),
    ],
    challenge=challenge("Intermediate", "Longest word in a file",
        "Read `words.txt` and print its longest word and its length (the first one if there's a tie):\n\n```\nextraordinary (13)\n```",
        requirements=["Read the file; don't type the words."], constraints=FILE, starter=mk("words.txt", "an extraordinary day at the seaside"),
        solution=mk("words.txt", "an extraordinary day at the seaside") + 'f = open("words.txt", encoding="utf-8")\nwords = f.read().split()\nf.close()\nlongest = ""\nfor w in words:\n    if len(w) > len(longest):\n        longest = w\nprint(f"{longest} ({len(longest)})")',
        out="extraordinary (13)", tests=[T("opens", OPENS, True, hidden=True)],
        hints=["split() the text into words.", "Keep the longest so far."]),
)

SCORES = "Ana 82\nBen 67\nCy 91\nDee 74\n"

L2 = lesson(
    title="Reading files",
    minutes=40,
    objectives=[
        "Read a whole file with `read()`.",
        "Read one line at a time with `readline()`.",
        "Get a list of lines with `readlines()`.",
        "Loop over a file line by line.",
        "Remove the newline at the end of each line.",
    ],
    intro=P("""
        Once a file is open, there are several ways to get its text out: all at once, one line at a time, or as a list.

        Most data files have **one record per line**: a name and a score, a date and a temperature. Reading line by line, and cleaning each line, is the skill you'll use most.
    """),
    definition=P("""
        A file opened in read mode has methods that return its text:

        - `f.read()` gives the **whole file** as one string.
        - `f.readline()` gives the **next line**, including its `\\n`.
        - `f.readlines()` gives a **list** of all the lines.
        - `for line in f:` goes through the lines one by one.
    """),
    why=P("""
        - **Records**: process each line as one item of data.
        - **Big files**: looping reads a line at a time instead of loading everything.
        - **Flexibility**: grab just the first line (a header) or the whole text.
    """),
    how=P("""
        The file object remembers a **position**. Each read starts where the last one stopped:

        1. `read()` moves the position to the end. Reading again gives `""`.
        2. `readline()` moves it to the start of the next line.
        3. Lines keep their newline `\\n`. Use `line.strip()` (or `rstrip("\\n")`) to remove it.

        When printing a whole file, use `print(text, end="")` if the file ends with a newline, so you don't get an extra blank line.
    """),
    syntax=dict(
        code=D('''
            setup = open("scores.txt", "w", encoding="utf-8")
            setup.write("Ana 82\\nBen 67\\n")
            setup.close()

            f = open("scores.txt", encoding="utf-8")
            for line in f:
                name, score = line.split()
                print(name, "scored", score)
            f.close()
        '''),
        notes=[
            "Setup: a file with one record per line.",
            "Two lines, each ending in a newline.",
            "Save it.",
            "Open it for reading.",
            "Take one line at a time.",
            "Split the line into its two parts.",
            "Use them.",
            "Close the file.",
        ],
    ),
    explanation=[
        dict(heading="read()", body=P("""
            ```
            text = f.read()
            ```

            One string with every character, newlines included. Good for small files or counting words. A second `read()` returns `""` because you're at the end.
        """)),
        dict(heading="readline()", body=P("""
            ```
            first = f.readline()     # "Ana 82\\n"
            second = f.readline()    # "Ben 67\\n"
            ```

            Each call returns the next line, with its `\\n`. At the end of the file it returns `""`. Handy for reading a header line before the rest.
        """)),
        dict(heading="readlines()", body=P("""
            ```
            lines = f.readlines()    # ["Ana 82\\n", "Ben 67\\n"]
            print(len(lines))        # 2
            ```

            A list you can index, count and sort. It loads the whole file into memory.
        """)),
        dict(heading="Looping over a file", body=P("""
            ```
            for line in f:
                print(line.strip())
            ```

            The simplest and most memory-friendly way: one line per loop. Use `enumerate(f, start=1)` for line numbers.
        """)),
        dict(heading="Cleaning lines", body=P("""
            | Method | Removes |
            |---|---|
            | `line.strip()` | spaces and the newline at both ends |
            | `line.rstrip("\\n")` | only the newline at the end |
            | `if not line.strip():` | (a test) skips blank lines |

            Then `split()` the clean line into parts and convert numbers with `int()` or `float()`.
        """)),
    ],
    examples=[
        example("Read everything", '''
            setup = open("haiku.txt", "w", encoding="utf-8")
            setup.write("An old silent pond\\nA frog jumps into the pond\\nSplash! Silence again.\\n")
            setup.close()

            f = open("haiku.txt", encoding="utf-8")
            text = f.read()
            f.close()
            print(text, end="")
            print("Lines:", text.count("\\n"))
        ''', "An old silent pond\nA frog jumps into the pond\nSplash! Silence again.\nLines: 3", [
            "Setup...",
            "...three lines...",
            "...saved.",
            "Open for reading.",
            "The whole file as one string.",
            "Close it.",
            "end=\"\" because the text already ends with a newline.",
            "Each line ends with one \\n.",
        ]),
        example("One line at a time", '''
            setup = open("report.txt", "w", encoding="utf-8")
            setup.write("Weather report\\nSunny\\nWarm\\n")
            setup.close()

            f = open("report.txt", encoding="utf-8")
            title = f.readline().strip()
            first = f.readline().strip()
            f.close()
            print(title.upper())
            print("First:", first)
        ''', "WEATHER REPORT\nFirst: Sunny", [
            "Setup...",
            "...a title and two lines...",
            "...saved.",
            "Open it.",
            "The first line, cleaned.",
            "The next line.",
            "Close it.",
            "Use the title.",
            "Use the next line.",
        ]),
        example("A list of lines", '''
            setup = open("names.txt", "w", encoding="utf-8")
            setup.write("Cy\\nAna\\nBen\\n")
            setup.close()

            f = open("names.txt", encoding="utf-8")
            lines = f.readlines()
            f.close()
            print(lines)
            names = sorted(line.strip() for line in lines)
            print(names)
        ''', "['Cy\\n', 'Ana\\n', 'Ben\\n']\n['Ana', 'Ben', 'Cy']", [
            "Setup...",
            "...three names...",
            "...saved.",
            "Open it.",
            "A list, one item per line.",
            "Close it.",
            "Each item still has its newline.",
            "Strip and sort them.",
            "Clean and in order.",
        ]),
        example("Looping with line numbers", '''
            setup = open("todo.txt", "w", encoding="utf-8")
            setup.write("Feed the cat\\nDo homework\\nCall Gran\\n")
            setup.close()

            f = open("todo.txt", encoding="utf-8")
            for number, line in enumerate(f, start=1):
                print(f"{number}. {line.strip()}")
            f.close()
        ''', "1. Feed the cat\n2. Do homework\n3. Call Gran", [
            "Setup...",
            "...three jobs...",
            "...saved.",
            "Open it.",
            "Loop with a counter starting at 1.",
            "Strip each line before printing.",
            "Close it.",
        ]),
        example("Numbers from a file", '''
            setup = open("scores.txt", "w", encoding="utf-8")
            setup.write("Ana 82\\nBen 67\\n\\nCy 91\\n")
            setup.close()

            total = 0
            count = 0
            f = open("scores.txt", encoding="utf-8")
            for line in f:
                if not line.strip():
                    continue
                name, score = line.split()
                total += int(score)
                count += 1
            f.close()
            print(f"Average of {count}: {total / count:.1f}")
        ''', "Average of 3: 80.0", [
            "Setup...",
            "...records with a blank line in the middle...",
            "...saved.",
            "Running total.",
            "How many records.",
            "Open it.",
            "Each line.",
            "Blank line?",
            "Skip it.",
            "Split into name and score.",
            "Convert the score to a number.",
            "Count it.",
            "Close the file.",
            "Report.",
        ]),
    ],
    applications=[
        dict(title="Marks files", body="Read one student per line and work out averages."),
        dict(title="Word games", body="Load a word list for a spelling or guessing game."),
        dict(title="Logs", body="Scan a log file line by line for errors."),
        dict(title="Headers", body="Read the first line as column names, then the data."),
    ],
    comparison=dict(
        title="Ways to read",
        intro="Which reading method to choose.",
        columns=["Method", "Returns", "Best for"],
        rows=[
            ["`read()`", "one string", "small files, counting, searching"],
            ["`readline()`", "the next line", "a header line, or one line at a time"],
            ["`readlines()`", "a list of lines", "indexing, sorting, counting lines"],
            ["`for line in f`", "each line in turn", "most data files, big files"],
        ],
    ),
    mistakes=[
        mistake("Forgetting the newline", '''
            for line in f:
                print(line)       # blank line after each
        ''', '''
            for line in f:
                print(line.strip())
        ''', "Each line already ends with \\n."),
        mistake("Reading twice", '''
            text = f.read()
            again = f.read()      # "" - already at the end
        ''', '''
            text = f.read()
            again = text
        ''', "Keep the text in a variable instead of reading again."),
        mistake("Converting without stripping", '''
            score = int(line)     # works, but split() first for records
        ''', '''
            name, score = line.split()
            score = int(score)
        ''', "Split the record into parts, then convert the number."),
        mistake("Not skipping blank lines", '''
            for line in f:
                name, score = line.split()    # ValueError on a blank line
        ''', '''
            for line in f:
                if not line.strip():
                    continue
                name, score = line.split()
        ''', "Blank lines have no parts to unpack."),
    ],
    best=[
        "Loop over the file for line-by-line data.",
        "strip() each line before using it.",
        "Skip blank lines in data files.",
        "Keep text in a variable instead of reading twice.",
        "Close the file when you've finished reading.",
    ],
    summary=[
        "read() returns the whole file as a string.",
        "readline() returns the next line; \"\" at the end.",
        "readlines() returns a list of lines.",
        "for line in f: reads one line per loop.",
        "Lines end with \\n: strip() removes it.",
    ],
    quiz=[
        output('''
            setup = open("q_two.txt", "w", encoding="utf-8")
            setup.write("one\\ntwo\\n")
            setup.close()

            f = open("q_two.txt", encoding="utf-8")
            print(len(f.readlines()))
            f.close()
        ''', ["2", "1", "8"], 0, "Two lines, so a list of two.",
            whys={1: "There are two lines.", 2: "That would be characters."}, topic="readlines()"),
        output('''
            setup = open("q_line.txt", "w", encoding="utf-8")
            setup.write("first\\nsecond\\n")
            setup.close()

            f = open("q_line.txt", encoding="utf-8")
            f.readline()
            print(f.readline().strip())
            f.close()
        ''', ["second", "first", "first\nsecond"], 0, "The first call read \"first\", so the next is \"second\".",
            whys={1: "That line was already read.", 2: "Only one line is printed."}, topic="readline()"),
        output('''
            setup = open("q_again.txt", "w", encoding="utf-8")
            setup.write("abc")
            setup.close()

            f = open("q_again.txt", encoding="utf-8")
            a = f.read()
            b = f.read()
            f.close()
            print(len(a), len(b))
        ''', ["3 0", "3 3", "0 3"], 0, "The second read starts at the end.",
            whys={1: "The position is already at the end.", 2: "The first read gets everything."}, topic="read()"),
        output('''
            setup = open("q_loop.txt", "w", encoding="utf-8")
            setup.write("a\\nb\\nc\\n")
            setup.close()

            f = open("q_loop.txt", encoding="utf-8")
            for line in f:
                print(line.strip().upper(), end="")
            f.close()
        ''', ["ABC", "A\nB\nC", "abc"], 0, "Stripped, upper-cased, printed without new lines.",
            whys={1: "end=\"\" keeps them on one line.", 2: "upper() makes capitals."}, topic="Looping over a file"),
        choice("What does `\"Ana 82\\n\".strip()` give?", ['"Ana 82"', '"Ana82"', '"Ana 82\\n"', '["Ana", "82"]'], 0,
               "strip() removes whitespace at the ends only.", whys={1: "The middle space stays.", 2: "The newline is removed.", 3: "That's split()."}, topic="Cleaning lines"),
        choice("What does `readline()` return at the end of a file?", ['An empty string ""', "None", "An error", '"\\n"'], 0,
               "\"\" means there's nothing left.", whys={1: "It returns a string.", 2: "No error is raised.", 3: "A blank line would be \"\\n\"."}, topic="readline()"),
        error('''
            setup = open("q_blank.txt", "w", encoding="utf-8")
            setup.write("Ana 82\\n\\n")
            setup.close()
            f = open("q_blank.txt", encoding="utf-8")
            for line in f:
                name, score = line.split()
            f.close()
        ''', 5, "The blank line splits into an empty list: not enough values to unpack.", raises="ValueError", topic="Cleaning lines"),
        blanks("Complete the loop so it prints `1. tea` and `2. cake`.", '''
            setup = open("q_menu.txt", "w", encoding="utf-8")
            setup.write("tea\\ncake\\n")
            setup.close()
            f = open("q_menu.txt", encoding="utf-8")
            for n, line in ___(f, start=1):
                print(f"{n}. {line.___()}")
            f.close()
        ''', ["enumerate", "strip", "range", "split"], ["enumerate", "strip"], "enumerate numbers the lines; strip removes the newline.", expect="1. tea\n2. cake", topic="Looping over a file"),
        match([["read()", "The whole file as one string"], ["readline()", "The next line"], ["readlines()", "A list of all lines"], ["for line in f", "Each line in turn"]],
              prompt="Match each way of reading to what it gives.", topic="readlines()"),
        arrange("Arrange the lines so the program prints the total `9`.", ['setup = open("q_nums.txt", "w", encoding="utf-8")', 'setup.write("4\\n5\\n")', "setup.close()", "total = 0", 'f = open("q_nums.txt", encoding="utf-8")', "for line in f:", "    total += int(line)", "f.close()", "print(total)"],
                "Create the file, then add up the lines.", expect="9", topic="Looping over a file"),
        write('The file `q_count.txt` holds three lines (created below). Print how many lines it has using readlines().\n\n```\nsetup = open("q_count.txt", "w", encoding="utf-8")\nsetup.write("x\\ny\\nz\\n")\nsetup.close()\n```', "3", '''
            setup = open("q_count.txt", "w", encoding="utf-8")
            setup.write("x\\ny\\nz\\n")
            setup.close()
            f = open("q_count.txt", encoding="utf-8")
            print(len(f.readlines()))
            f.close()
        ''', "len(f.readlines())", topic="read()"),
    ],
    tasks=[
        task("easy", "Number the lines", "Print each line of `jobs.txt` with its number:\n\n```\n1. Wash up\n2. Hoover\n3. Walk the dog\n```",
             requirements=["Loop over the file."], constraints=FILE, starter=mk("jobs.txt", "Wash up\nHoover\nWalk the dog\n"),
             solution=mk("jobs.txt", "Wash up\nHoover\nWalk the dog\n") + 'f = open("jobs.txt", encoding="utf-8")\nfor n, line in enumerate(f, start=1):\n    print(f"{n}. {line.strip()}")\nf.close()', out="1. Wash up\n2. Hoover\n3. Walk the dog",
             tests=[T("opens", OPENS, True, hidden=True)], hints=["enumerate(f, start=1)", "line.strip() removes the newline."]),
        task("easy", "Count the lines", "Print how many lines `diary.txt` has:\n\n```\nLines: 4\n```",
             requirements=["Use readlines()."], constraints=FILE, starter=mk("diary.txt", "Mon: rain\nTue: sun\nWed: rain\nThu: snow\n"),
             solution=mk("diary.txt", "Mon: rain\nTue: sun\nWed: rain\nThu: snow\n") + 'f = open("diary.txt", encoding="utf-8")\nlines = f.readlines()\nf.close()\nprint("Lines:", len(lines))', out="Lines: 4",
             tests=[T("readlines", "_calls('readlines') >= 1", True, hidden=True)], hints=["lines = f.readlines()", "len(lines)"]),
        task("easy", "First line only", "Print just the title (the first line) of `book.txt` in capitals:\n\n```\nTHE HOBBIT\n```",
             requirements=["Use readline()."], constraints=FILE, starter=mk("book.txt", "The Hobbit\nChapter 1\nIn a hole in the ground...\n"),
             solution=mk("book.txt", "The Hobbit\nChapter 1\nIn a hole in the ground...\n") + 'f = open("book.txt", encoding="utf-8")\ntitle = f.readline().strip()\nf.close()\nprint(title.upper())', out="THE HOBBIT",
             tests=[T("readline", "_calls('readline') >= 1", True, hidden=True)], hints=["f.readline() reads one line.", "strip(), then upper()."]),
        task("easy", "Add up the numbers", "Each line of `coins.txt` is a number of pence. Print the total:\n\n```\nTotal: 85p\n```",
             requirements=["Loop and convert with int()."], constraints=FILE, starter=mk("coins.txt", "20\n50\n10\n5\n"),
             solution=mk("coins.txt", "20\n50\n10\n5\n") + 'total = 0\nf = open("coins.txt", encoding="utf-8")\nfor line in f:\n    total += int(line)\nf.close()\nprint(f"Total: {total}p")', out="Total: 85p",
             tests=[T("opens", OPENS, True, hidden=True)], hints=["int() ignores the newline.", "total += int(line)"]),
        task("easy", "Print without gaps", "Print every line of `colours.txt` with no blank lines between them:\n\n```\nred\ngreen\nblue\n```",
             requirements=["Strip each line."], constraints=FILE, starter=mk("colours.txt", "red\ngreen\nblue\n"),
             solution=mk("colours.txt", "red\ngreen\nblue\n") + 'f = open("colours.txt", encoding="utf-8")\nfor line in f:\n    print(line.strip())\nf.close()', out="red\ngreen\nblue",
             tests=[T("opens", OPENS, True, hidden=True)], hints=["print() adds its own newline.", "line.strip()"]),
        task("intermediate", "Class average", "Each line of `marks.txt` is `name mark`. Print the number of students and the average to 1 decimal:\n\n```\nStudents: 4\nAverage: 78.5\n```",
             requirements=["Split each line."], constraints=FILE, starter=mk("marks.txt", SCORES),
             solution=mk("marks.txt", SCORES) + 'total = 0\ncount = 0\nf = open("marks.txt", encoding="utf-8")\nfor line in f:\n    name, mark = line.split()\n    total += int(mark)\n    count += 1\nf.close()\nprint("Students:", count)\nprint(f"Average: {total / count:.1f}")', out="Students: 4\nAverage: 78.5",
             tests=[T("opens", OPENS, True, hidden=True)], hints=["name, mark = line.split()", "Count and total as you go."]),
        task("intermediate", "Top student", "Print the student with the highest mark in `marks.txt`:\n\n```\nTop: Cy with 91\n```",
             requirements=["Read the file; don't type the names."], constraints=FILE, starter=mk("marks.txt", SCORES),
             solution=mk("marks.txt", SCORES) + 'best_name = ""\nbest = -1\nf = open("marks.txt", encoding="utf-8")\nfor line in f:\n    name, mark = line.split()\n    if int(mark) > best:\n        best = int(mark)\n        best_name = name\nf.close()\nprint(f"Top: {best_name} with {best}")', out="Top: Cy with 91",
             tests=[T("not typed", "'Cy' not in _SOURCE.split('setup.close()')[-1]", True, hidden=True)], hints=["Keep the best mark and name so far.", "Compare int(mark)."]),
        task("intermediate", "Skip the blanks", "`shopping.txt` has blank lines in it. Print the items numbered, skipping blanks, then the count:\n\n```\n1. milk\n2. bread\n3. jam\nItems: 3\n```",
             requirements=["Skip blank lines."], constraints=FILE, starter=mk("shopping.txt", "milk\n\nbread\n   \njam\n\n"),
             solution=mk("shopping.txt", "milk\n\nbread\n   \njam\n\n") + 'count = 0\nf = open("shopping.txt", encoding="utf-8")\nfor line in f:\n    item = line.strip()\n    if not item:\n        continue\n    count += 1\n    print(f"{count}. {item}")\nf.close()\nprint("Items:", count)', out="1. milk\n2. bread\n3. jam\nItems: 3",
             tests=[T("opens", OPENS, True, hidden=True)], hints=["A line of spaces strips to \"\".", "Number only the real items."]),
        task("intermediate", "Search the file", "Ask for a word and print every line of `poem.txt` that contains it (any capitals), with its line number, then how many matched:\n\n```\nWord: star\n1: Twinkle twinkle little star\n4: Like a diamond in the sky, a star\nMatches: 2\n```",
             requirements=["Compare in lower case."], constraints=FILE + INP, stdin="star\n",
             starter=mk("poem.txt", "Twinkle twinkle little star\nHow I wonder what you are\nUp above the world so high\nLike a diamond in the sky, a star\n"),
             solution=mk("poem.txt", "Twinkle twinkle little star\nHow I wonder what you are\nUp above the world so high\nLike a diamond in the sky, a star\n") + 'word = input("Word: ").lower()\nmatches = 0\nf = open("poem.txt", encoding="utf-8")\nfor n, line in enumerate(f, start=1):\n    if word in line.lower():\n        print(f"{n}: {line.strip()}")\n        matches += 1\nf.close()\nprint("Matches:", matches)',
             out="Word: star\n1: Twinkle twinkle little star\n4: Like a diamond in the sky, a star\nMatches: 2", sample_lines=2,
             tests=[T("caps", "run_program('HIGH\\n').split(chr(10))[1:]", ["3: Up above the world so high", "Matches: 1"], hidden=True), T("none", "run_program('moon\\n').split(chr(10))[-1]", "Matches: 0", hidden=True)], hints=["word in line.lower()", "enumerate gives line numbers."]),
        task("intermediate", "Header and data", "The first line of `temps.txt` is a heading; the rest are temperatures. Print the heading, then the highest and lowest:\n\n```\nMarch temperatures\nHighest: 14\nLowest: 3\n```",
             requirements=["readline() for the heading, then loop."], constraints=FILE, starter=mk("temps.txt", "March temperatures\n8\n14\n3\n11\n"),
             solution=mk("temps.txt", "March temperatures\n8\n14\n3\n11\n") + 'f = open("temps.txt", encoding="utf-8")\nheading = f.readline().strip()\ntemps = []\nfor line in f:\n    temps.append(int(line))\nf.close()\nprint(heading)\nprint("Highest:", max(temps))\nprint("Lowest:", min(temps))', out="March temperatures\nHighest: 14\nLowest: 3",
             tests=[T("readline", "_calls('readline') >= 1", True, hidden=True)], hints=["After readline(), the loop starts at line 2.", "max() and min() of a list."]),
        task("advanced", "Load a dictionary", "Write `load_prices(name)` that reads `item price` lines into a dictionary of floats, skipping blank lines. Print the dictionary and the total of all prices:\n\n```\n{'tea': 1.5, 'cake': 2.75, 'scone': 2.25}\nTotal: £6.50\n```",
             requirements=["Return a dictionary."], constraints=FILE, starter=mk("prices.txt", "tea 1.50\ncake 2.75\n\nscone 2.25\n"),
             solution=mk("prices.txt", "tea 1.50\ncake 2.75\n\nscone 2.25\n") + 'def load_prices(name):\n    prices = {}\n    f = open(name, encoding="utf-8")\n    for line in f:\n        if not line.strip():\n            continue\n        item, price = line.split()\n        prices[item] = float(price)\n    f.close()\n    return prices\n\nprices = load_prices("prices.txt")\nprint(prices)\nprint(f"Total: £{sum(prices.values()):.2f}")',
             out="{'tea': 1.5, 'cake': 2.75, 'scone': 2.25}\nTotal: £6.50", tests=[T("other file", "(open('p2.txt', 'w').write('pen 1\\n'), load_prices('p2.txt'))[1]", {"pen": 1.0}, hidden=True)], hints=["Skip blank lines first.", "prices[item] = float(price)"]),
        task("advanced", "Bad lines report", "Read `results.txt` (`name score` lines). Valid lines are added up. Lines with the wrong number of parts or a score that isn't a whole number are reported as `Line N skipped: LINE`. Then print the total and the count:\n\n```\nLine 2 skipped: Ben\nLine 4 skipped: Dee ten\nTotal: 173 from 2 lines\n```",
             requirements=["Use try-except for the bad lines."], constraints=FILE, starter=mk("results.txt", "Ana 82\nBen\nCy 91\nDee ten\n"),
             solution=mk("results.txt", "Ana 82\nBen\nCy 91\nDee ten\n") + 'total = 0\ngood = 0\nf = open("results.txt", encoding="utf-8")\nfor n, line in enumerate(f, start=1):\n    try:\n        name, score = line.split()\n        total += int(score)\n    except ValueError:\n        print(f"Line {n} skipped: {line.strip()}")\n    else:\n        good += 1\nf.close()\nprint(f"Total: {total} from {good} lines")',
             out="Line 2 skipped: Ben\nLine 4 skipped: Dee ten\nTotal: 173 from 2 lines", tests=[T("try", "_has('Try')", True, hidden=True)], hints=["Both problems raise ValueError.", "enumerate(f, start=1) for line numbers."]),
        task("advanced", "Word frequency", "Count how often each word appears in `story.txt` (ignore capitals and the punctuation `.,!`). Print the three most common, most first, alphabetically on a tie:\n\n```\nthe: 5\ncat: 2\ndog: 2\n```",
             requirements=["Use a dictionary of counts."], constraints=FILE, starter=mk("story.txt", "The cat saw the dog.\nThe dog saw a bird!\nThe cat, the end.\n"),
             solution=mk("story.txt", "The cat saw the dog.\nThe dog saw a bird!\nThe cat, the end.\n") + 'counts = {}\nf = open("story.txt", encoding="utf-8")\nfor line in f:\n    for word in line.lower().split():\n        word = word.strip(".,!")\n        counts[word] = counts.get(word, 0) + 1\nf.close()\nranked = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))\nfor word, n in ranked[:3]:\n    print(f"{word}: {n}")',
             out="the: 5\ncat: 2\ndog: 2", tests=[T("dict", "_has('Dict')", True, hidden=True)], hints=["word.strip(\".,!\") removes punctuation at the ends.", "sorted with key=lambda pair: (-pair[1], pair[0])"]),
        task("debugging", "Fix: double spacing", "The output has a blank line after every name. Fix it:\n\n```\nAna\nBen\nCy\n```",
             requirements=["Keep the loop."], constraints=FILE, starter=mk("class.txt", "Ana\nBen\nCy\n") + 'f = open("class.txt", encoding="utf-8")\nfor line in f:\n    print(line)\nf.close()\n',
             solution=mk("class.txt", "Ana\nBen\nCy\n") + 'f = open("class.txt", encoding="utf-8")\nfor line in f:\n    print(line.strip())\nf.close()', out="Ana\nBen\nCy", hints=["Each line already ends with a newline.", "line.strip()"]),
        task("debugging", "Fix: reading twice", "The count is always 0 because the file was already read. Use the saved text instead of reading again:\n\n```\nHello there, friend\nWords: 3\n```",
             requirements=["Read the file once."], constraints=FILE, starter=mk("hi.txt", "Hello there, friend") + 'f = open("hi.txt", encoding="utf-8")\nprint(f.read())\nprint("Words:", len(f.read().split()))\nf.close()\n',
             solution=mk("hi.txt", "Hello there, friend") + 'f = open("hi.txt", encoding="utf-8")\ntext = f.read()\nprint(text)\nprint("Words:", len(text.split()))\nf.close()', out="Hello there, friend\nWords: 3",
             tests=[T("once", "_calls('read') == 1", True, hidden=True)], hints=["The second read() starts at the end.", "Save the text in a variable."]),
        task("real-world", "Club register", "`register.txt` has one `name,present` line per member (`yes` or `no`). Print who's here, who's missing and the attendance percentage (whole number):\n\n```\nHere: Ana, Cy, Eli\nMissing: Ben, Dee\nAttendance: 60%\n```",
             requirements=["Split on commas."], constraints=FILE, starter=mk("register.txt", "Ana,yes\nBen,no\nCy,yes\nDee,no\nEli,yes\n"),
             solution=mk("register.txt", "Ana,yes\nBen,no\nCy,yes\nDee,no\nEli,yes\n") + 'here = []\nmissing = []\nf = open("register.txt", encoding="utf-8")\nfor line in f:\n    name, present = line.strip().split(",")\n    if present == "yes":\n        here.append(name)\n    else:\n        missing.append(name)\nf.close()\nprint("Here:", ", ".join(here))\nprint("Missing:", ", ".join(missing))\nprint(f"Attendance: {round(len(here) / (len(here) + len(missing)) * 100)}%")',
             out="Here: Ana, Cy, Eli\nMissing: Ben, Dee\nAttendance: 60%", tests=[T("opens", OPENS, True, hidden=True)], hints=["line.strip().split(\",\")", "\", \".join(names)"]),
    ],
    challenge=challenge("Intermediate", "Longest line",
        "Print the line number and text of the longest line in `lyrics.txt` (the first if there's a tie):\n\n```\nLine 2: Somewhere over the rainbow, way up high\n```",
        requirements=["Loop over the file."], constraints=FILE, starter=mk("lyrics.txt", "Oh what a day\nSomewhere over the rainbow, way up high\nAnd the dreams that you dream\n"),
        solution=mk("lyrics.txt", "Oh what a day\nSomewhere over the rainbow, way up high\nAnd the dreams that you dream\n") + 'best = ""\nbest_n = 0\nf = open("lyrics.txt", encoding="utf-8")\nfor n, line in enumerate(f, start=1):\n    line = line.strip()\n    if len(line) > len(best):\n        best = line\n        best_n = n\nf.close()\nprint(f"Line {best_n}: {best}")',
        out="Line 2: Somewhere over the rainbow, way up high", tests=[T("opens", OPENS, True, hidden=True)],
        hints=["Strip before measuring.", "Keep the longest so far and its number."]),
)

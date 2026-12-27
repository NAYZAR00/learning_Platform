"""Module 11, lessons 5-6: Closing files and the with statement."""
from lib import *
from m11_l1_2 import FILE, INP, mk
from m11_l3_4 import wrote

HAS_FINALLY = "any(type(n).__name__ == 'Try' and n.finalbody for n in __import__('ast').walk(_tree()))"
HAS_WITH = "_has('With')"
NO_CLOSE = "_calls('close') <= 1"   # only the setup block may call close()

L5 = lesson(
    title="Closing files",
    minutes=30,
    objectives=[
        "Explain why every open file must be closed.",
        "Close a file and check `closed`.",
        "Know that written text may wait in memory until the file is closed.",
        "Close a file even when an error happens, with try-finally.",
        "Spot code that leaves files open.",
    ],
    intro=P("""
        Opening a file borrows something from the operating system. Like a library book, it should be **given back**.

        Forgetting to close a file can lose data you wrote, lock the file so other programs can't use it, and, in long programs, run out of files altogether.
    """),
    definition=P("""
        `f.close()` finishes with a file: any text still waiting in memory is written to disk, and the file is released.

        ```
        f = open("save.txt", "w", encoding="utf-8")
        f.write("level 4\\n")
        f.close()
        print(f.closed)     # True
        ```

        After closing, the file object can't be used: reading or writing raises `ValueError`.
    """),
    why=P("""
        - **No lost data**: writes are collected in a **buffer** and only guaranteed on disk after closing.
        - **No locked files**: other programs (or your own code) can open the file again.
        - **No leaks**: a program can only have a limited number of files open at once.
    """),
    how=P("""
        1. Writing puts text in a buffer in memory: fast, but not yet saved.
        2. `close()` **flushes** the buffer to disk and releases the file.
        3. `f.flush()` saves the buffer without closing, if you need it saved now.
        4. If an error happens between `open()` and `close()`, the close line is skipped, so put `close()` in a `finally` block.

        Lesson 6 shows the `with` statement, which does all of this for you.
    """),
    syntax=dict(
        code=D('''
            f = open("scores.txt", "w", encoding="utf-8")
            try:
                for score in [12, 30, 25]:
                    f.write(f"{score}\\n")
            finally:
                f.close()
            print("closed:", f.closed)
        '''),
        notes=[
            "Open the file.",
            "Start the work.",
            "Each score...",
            "...is written.",
            "Whatever happens...",
            "...the file is closed.",
            "Confirm it.",
        ],
    ),
    explanation=[
        dict(heading="Why close files", body=P("""
            - Text you wrote might not be on disk yet.
            - Some systems won't let another program open a file you still hold.
            - Every open file uses a little of the computer's resources.

            Python closes files when the program ends, but don't rely on it: close them as soon as you're done.
        """)),
        dict(heading="close() and closed", body=P("""
            ```
            f.close()
            print(f.closed)    # True
            f.read()           # ValueError: I/O operation on closed file.
            ```

            Calling `close()` twice is harmless. Using the file after closing it is an error.
        """)),
        dict(heading="Unsaved data and flush()", body=P("""
            ```
            f = open("live.txt", "w", encoding="utf-8")
            f.write("step 1\\n")
            f.flush()          # saved now, file still open
            ```

            Useful for logs you want saved straight away. `close()` flushes automatically.
        """)),
        dict(heading="Closing with try-finally", body=P("""
            ```
            f = open("data.txt", encoding="utf-8")
            try:
                total = sum(int(line) for line in f)
            finally:
                f.close()
            ```

            If a line isn't a number, the ValueError still escapes, but only **after** the file is closed.
        """)),
        dict(heading="Spotting open files", body=P("""
            Look for:

            - an `open()` with no matching `close()`
            - a `return` or `break` between `open()` and `close()`
            - risky code (int(), indexing) between `open()` and `close()` with no `finally`
        """)),
    ],
    examples=[
        example("closed before and after", '''
            f = open("demo.txt", "w", encoding="utf-8")
            print(f.closed)
            f.close()
            print(f.closed)
        ''', "False\nTrue", [
            "Open a file.",
            "It's open.",
            "Close it.",
            "Now it's closed.",
        ]),
        example("Using a closed file", '''
            f = open("demo.txt", "w", encoding="utf-8")
            f.close()
            try:
                f.write("too late")
            except ValueError as e:
                print("Error:", e)
        ''', "Error: I/O operation on closed file.", [
            "Open.",
            "Close.",
            "Try...",
            "...writing after closing.",
            "Python refuses...",
            "...with this message.",
        ]),
        example("Closing even after an error", '''
            f = open("nums.txt", "w", encoding="utf-8")
            f.write("4\\nfive\\n6\\n")
            f.close()

            f = open("nums.txt", encoding="utf-8")
            try:
                total = 0
                for line in f:
                    total += int(line)
            except ValueError:
                print("Bad number in the file")
            finally:
                f.close()
            print("Closed:", f.closed)
        ''', "Bad number in the file\nClosed: True", [
            "Setup...",
            "...a bad line in the middle.",
            "Save.",
            "Open for reading.",
            "Try...",
            "...adding...",
            "...each line...",
            "...\"five\" fails here.",
            "The error is handled...",
            "...with a message.",
            "Whatever happened...",
            "...the file is closed.",
            "Confirmed.",
        ]),
        example("flush() saves without closing", '''
            f = open("live.log", "w", encoding="utf-8")
            f.write("started\\n")
            f.flush()

            check = open("live.log", encoding="utf-8")
            print(check.read(), end="")
            check.close()
            f.close()
        ''', "started", [
            "Open a log.",
            "Write a line.",
            "Push it to disk now.",
            "Open the file a second time...",
            "...the line is already saved.",
            "Close the reader.",
            "Close the writer.",
        ]),
        example("A function that always closes", '''
            def count_lines(name):
                f = open(name, encoding="utf-8")
                try:
                    return len(f.readlines())
                finally:
                    f.close()

            f = open("three.txt", "w", encoding="utf-8")
            f.write("a\\nb\\nc\\n")
            f.close()
            print(count_lines("three.txt"))
        ''', "3", [
            "Count a file's lines.",
            "Open it.",
            "Try...",
            "...returning the count...",
            "...but close first, even on return.",
            "finally runs before the function returns.",
            "Setup...",
            "...three lines...",
            "...saved.",
            "Use the function.",
        ]),
    ],
    applications=[
        dict(title="Saving games", body="Make sure the save is really on disk before the game exits."),
        dict(title="Shared files", body="Release a file so another program can open it."),
        dict(title="Long-running programs", body="Servers that open thousands of files must close each one."),
        dict(title="Live logs", body="flush() so a crash doesn't lose the last lines."),
    ],
    comparison=dict(
        title="Ways to make sure a file is closed",
        intro="From risky to safe.",
        columns=["Approach", "Closed after an error?", "Notes"],
        rows=[
            ["No close()", "only when the program ends", "data may be lost"],
            ["close() at the end", "no", "skipped if something fails"],
            ["try-finally", "yes", "safe but wordy"],
            ["with (lesson 6)", "yes", "the usual way"],
        ],
    ),
    mistakes=[
        mistake("Forgetting the brackets", '''
            f.close          # does nothing
        ''', '''
            f.close()
        ''', "Without brackets the method isn't called."),
        mistake("Using a file after closing it", '''
            f.close()
            print(f.read())    # ValueError
        ''', '''
            text = f.read()
            f.close()
            print(text)
        ''', "Read what you need before closing."),
        mistake("Returning before closing", '''
            def first_line(name):
                f = open(name, encoding="utf-8")
                return f.readline()
                f.close()            # never runs
        ''', '''
            def first_line(name):
                f = open(name, encoding="utf-8")
                try:
                    return f.readline()
                finally:
                    f.close()
        ''', "Code after return never runs; finally does."),
        mistake("Closing only on success", '''
            f = open("data.txt", encoding="utf-8")
            total = sum(int(x) for x in f)    # may raise
            f.close()
        ''', '''
            f = open("data.txt", encoding="utf-8")
            try:
                total = sum(int(x) for x in f)
            finally:
                f.close()
        ''', "An error would skip the close line."),
    ],
    best=[
        "Close every file as soon as you've finished with it.",
        "Use try-finally when anything between open and close could fail.",
        "Read the data into variables before closing.",
        "Use flush() for logs that must be saved immediately.",
        "Prefer the with statement (next lesson).",
    ],
    summary=[
        "close() saves buffered text and releases the file.",
        "f.closed tells you whether it's closed.",
        "Using a closed file raises ValueError.",
        "flush() saves without closing.",
        "try-finally closes the file even after errors.",
    ],
    quiz=[
        output('''
            f = open("q_c1.txt", "w", encoding="utf-8")
            a = f.closed
            f.close()
            print(a, f.closed)
        ''', ["False True", "True True", "False False"], 0, "Open, then closed.",
            whys={1: "It was open when a was set.", 2: "close() was called."}, topic="close() and closed"),
        output('''
            f = open("q_c2.txt", "w", encoding="utf-8")
            f.close()
            f.close()
            print("ok")
        ''', ["ok", "Nothing is printed", "ValueError"], 0, "Closing twice is harmless.",
            whys={1: "No error happens.", 2: "A second close() is allowed."}, topic="close() and closed"),
        output('''
            def f():
                g = open("q_c3.txt", "w", encoding="utf-8")
                try:
                    return "done"
                finally:
                    g.close()
                    print("closed")

            print(f())
        ''', ["closed\ndone", "done\nclosed", "done"], 0, "finally runs before the function returns.",
            whys={1: "finally runs first.", 2: "finally still runs."}, topic="Closing with try-finally"),
        output('''
            w = open("q_c4.txt", "w", encoding="utf-8")
            w.write("saved")
            w.flush()
            r = open("q_c4.txt", encoding="utf-8")
            print(r.read())
            r.close()
            w.close()
        ''', ["saved", "Nothing is printed", "None"], 0, "flush() wrote the text to disk.",
            whys={1: "The text was flushed before reading.", 2: "read() returns the text."}, topic="Unsaved data and flush()"),
        choice("What does `close()` do to text you've written but not yet saved?", ["Writes it to disk", "Deletes it", "Nothing", "Prints it"], 0,
               "Closing flushes the buffer.", whys={1: "It saves it.", 2: "It saves it.", 3: "It's written to the file, not the screen."}, topic="Why close files"),
        choice("Why put `close()` in a finally block?", ["So it runs even if an error happens", "To make it run first", "Because close() can't go anywhere else", "To hide errors"], 0,
               "finally always runs.", whys={1: "It runs last.", 2: "It can go anywhere.", 3: "finally doesn't hide errors."}, topic="Closing with try-finally"),
        error('''
            f = open("q_c5.txt", "w", encoding="utf-8")
            f.close()
            f.write("late")
        ''', 2, "Writing to a closed file raises ValueError.", raises="ValueError", topic="close() and closed"),
        blanks("Complete the code so the file is closed even if int() fails.", '''
            g = open("q_c6.txt", "w", encoding="utf-8")
            g.write("x\\n")
            g.close()
            f = open("q_c6.txt", encoding="utf-8")
            try:
                n = int(f.read())
            except ValueError:
                print("bad")
            ___:
                f.___()
            print(f.closed)
        ''', ["finally", "close", "else", "flush"], ["finally", "close"], "finally: f.close()", expect="bad\nTrue", topic="Closing with try-finally"),
        match([["close()", "Saves and releases the file"], ["flush()", "Saves without closing"], ["closed", "True once the file is closed"], ["finally", "Runs the close even after an error"]],
              prompt="Match each tool to its job.", topic="Unsaved data and flush()"),
        arrange("Arrange the lines so the program prints `True`.", ['f = open("q_c7.txt", "w", encoding="utf-8")', "try:", '    f.write("hi")', "finally:", "    f.close()", "print(f.closed)"],
                "open, try the write, close in finally.", expect="True", topic="Spotting open files"),
        write("Open `q_c8.txt` for writing, write `ok` inside a try block, close it in finally, then print `f.closed`.", "True", '''
            f = open("q_c8.txt", "w", encoding="utf-8")
            try:
                f.write("ok")
            finally:
                f.close()
            print(f.closed)
        ''', "try / finally: f.close()", topic="Closing with try-finally"),
    ],
    tasks=[
        task("easy", "Close and check", "Open `log.txt` for writing, write `ready` and a newline, close it, then print whether it's closed:\n\n```\nClosed: True\n```",
             requirements=["Call close()."], constraints=FILE, starter="",
             solution='f = open("log.txt", "w", encoding="utf-8")\nf.write("ready\\n")\nf.close()\nprint("Closed:", f.closed)', out="Closed: True", tests=[wrote("log.txt", "ready\n")], hints=["f.close() with brackets.", "f.closed is True afterwards."]),
        task("easy", "Read before closing", "Read `name.txt`, close it, then print `Hello, NAME!` using the saved text:\n\n```\nHello, Sam!\n```",
             requirements=["Close the file before printing."], constraints=FILE, starter=mk("name.txt", "Sam"),
             solution=mk("name.txt", "Sam") + 'f = open("name.txt", encoding="utf-8")\nname = f.read()\nf.close()\nprint(f"Hello, {name}!")', out="Hello, Sam!",
             tests=[T("close before print", "_SOURCE.rindex('close()') < _SOURCE.rindex('print(')", True, hidden=True)], hints=["Save the text in a variable.", "Close, then print."]),
        task("easy", "Catch a closed file", "Close `x.txt`, then try to read it. Catch the ValueError and print the message:\n\n```\nCan't read: I/O operation on closed file.\n```",
             requirements=["Catch ValueError."], constraints=FILE, starter=mk("x.txt", "x"),
             solution=mk("x.txt", "x") + 'f = open("x.txt", encoding="utf-8")\nf.close()\ntry:\n    f.read()\nexcept ValueError as e:\n    print("Can\'t read:", e)', out="Can't read: I/O operation on closed file.", hints=["Read after close() inside try.", "except ValueError as e:"]),
        task("easy", "try-finally write", "Write the numbers 1 to 3 to `n.txt`, one per line, closing the file in a finally block. Print `closed: True`:\n\n```\nclosed: True\n```",
             requirements=["Use try-finally."], constraints=FILE, starter="",
             solution='f = open("n.txt", "w", encoding="utf-8")\ntry:\n    for n in range(1, 4):\n        f.write(f"{n}\\n")\nfinally:\n    f.close()\nprint("closed:", f.closed)', out="closed: True",
             tests=[wrote("n.txt", "1\n2\n3\n"), T("finally", HAS_FINALLY, True, hidden=True)], hints=["Open before try.", "f.close() in finally."]),
        task("easy", "Flush a log", "Open `live.txt` for writing, write `step 1` and a newline, flush it, and then (before closing) open it a second time to print its contents. Close both:\n\n```\nstep 1\n```",
             requirements=["Use flush()."], constraints=FILE, starter="",
             solution='w = open("live.txt", "w", encoding="utf-8")\nw.write("step 1\\n")\nw.flush()\nr = open("live.txt", encoding="utf-8")\nprint(r.read(), end="")\nr.close()\nw.close()', out="step 1",
             tests=[T("flush", "_calls('flush') >= 1", True, hidden=True)], hints=["w.flush() saves without closing.", "Read with a second file object."]),
        task("intermediate", "Safe total", "Add up the numbers in `values.txt`, closing the file in finally. If a line isn't a number, print `Bad line: LINE` and stop. Print whether the file was closed:\n\n```\nBad line: seven\nClosed: True\n```",
             requirements=["try, except and finally."], constraints=FILE, starter=mk("values.txt", "3\n4\nseven\n9\n"),
             solution=mk("values.txt", "3\n4\nseven\n9\n") + 'f = open("values.txt", encoding="utf-8")\ntry:\n    total = 0\n    for line in f:\n        total += int(line)\n    print("Total:", total)\nexcept ValueError:\n    print("Bad line:", line.strip())\nfinally:\n    f.close()\nprint("Closed:", f.closed)', out="Bad line: seven\nClosed: True",
             tests=[T("finally", HAS_FINALLY, True, hidden=True)], hints=["The loop variable line still holds the bad line.", "f.close() in finally."]),
        task("intermediate", "Closing function", "Write `first_line(name)` that returns the first line of a file (stripped), using try-finally to close it before returning. Print it for `story.txt`:\n\n```\nOnce upon a time\n```",
             requirements=["return inside try; close in finally."], constraints=FILE, starter=mk("story.txt", "Once upon a time\nthere was a dragon\n"),
             solution=mk("story.txt", "Once upon a time\nthere was a dragon\n") + 'def first_line(name):\n    f = open(name, encoding="utf-8")\n    try:\n        return f.readline().strip()\n    finally:\n        f.close()\n\nprint(first_line("story.txt"))', out="Once upon a time",
             tests=[T("value", "first_line('story.txt')", "Once upon a time", hidden=True), T("finally", HAS_FINALLY, True, hidden=True)], hints=["return inside try still runs finally.", "Close in finally."]),
        task("intermediate", "Count open files", "Open each name in NAMES for writing, keeping the file objects in a list. Print how many are open, close them all in a loop, then print how many are open again:\n\n```\nOpen: 3\nOpen: 0\n```",
             requirements=["Use f.closed to count."], constraints=FILE, starter='NAMES = ["a.txt", "b.txt", "c.txt"]\n',
             solution='NAMES = ["a.txt", "b.txt", "c.txt"]\nfiles = [open(name, "w", encoding="utf-8") for name in NAMES]\nprint("Open:", sum(1 for f in files if not f.closed))\nfor f in files:\n    f.close()\nprint("Open:", sum(1 for f in files if not f.closed))', out="Open: 3\nOpen: 0", hints=["not f.closed means it's open.", "Close each one in a loop."]),
        task("intermediate", "Save and confirm", "Write `save(name, lines)` that writes the lines (with newlines) in a try-finally and returns `True` if the file ended up closed. Save TEAM and print the result and the file:\n\n```\nTrue\nAna\nBen\n```",
             requirements=["Return f.closed after the finally."], constraints=FILE, starter='TEAM = ["Ana", "Ben"]\n',
             solution='TEAM = ["Ana", "Ben"]\n\ndef save(name, lines):\n    f = open(name, "w", encoding="utf-8")\n    try:\n        for line in lines:\n            f.write(line + "\\n")\n    finally:\n        f.close()\n    return f.closed\n\nprint(save("team.txt", TEAM))\nf = open("team.txt", encoding="utf-8")\nprint(f.read(), end="")\nf.close()', out="True\nAna\nBen",
             tests=[wrote("team.txt", "Ana\nBen\n"), T("finally", HAS_FINALLY, True, hidden=True)], hints=["return f.closed after the try statement.", "Write each line with a newline."]),
        task("intermediate", "Copy with clean-up", "Copy `src.txt` to `copy.txt`, upper-casing each line. Use try-finally so both files are closed. Print `Copied N lines`:\n\n```\nCopied 2 lines\n```",
             requirements=["Close both files in finally."], constraints=FILE, starter=mk("src.txt", "hello\nworld\n"),
             solution=mk("src.txt", "hello\nworld\n") + 'src = open("src.txt", encoding="utf-8")\ndst = open("copy.txt", "w", encoding="utf-8")\ncount = 0\ntry:\n    for line in src:\n        dst.write(line.upper())\n        count += 1\nfinally:\n    src.close()\n    dst.close()\nprint("Copied", count, "lines")', out="Copied 2 lines",
             tests=[wrote("copy.txt", "HELLO\nWORLD\n"), T("finally", HAS_FINALLY, True, hidden=True)], hints=["Open both before try.", "Close both in finally."]),
        task("advanced", "Average with clean-up", "Write `average_file(name)` that returns the average of the numbers in a file (1 decimal), or `None` if the file is missing, empty or has a bad line. The file must always be closed when it was opened. Test the three files:\n\n```\n5.0\nNone\nNone\n```",
             requirements=["Use try, except and finally."], constraints=FILE, starter=mk("good.txt", "4\n6\n5\n") + mk("bad.txt", "4\nx\n") + mk("empty.txt", ""),
             solution=mk("good.txt", "4\n6\n5\n") + mk("bad.txt", "4\nx\n") + mk("empty.txt", "") + 'def average_file(name):\n    try:\n        f = open(name, encoding="utf-8")\n    except FileNotFoundError:\n        return None\n    try:\n        nums = [int(line) for line in f]\n        return round(sum(nums) / len(nums), 1)\n    except (ValueError, ZeroDivisionError):\n        return None\n    finally:\n        f.close()\n\nfor name in ["good.txt", "bad.txt", "empty.txt"]:\n    print(average_file(name))',
             out="5.0\nNone\nNone", tests=[T("missing", "average_file('nope.txt')", None, hidden=True), T("finally", HAS_FINALLY, True, hidden=True)], hints=["One try for opening, another for reading.", "An empty file divides by zero."]),
        task("advanced", "Leak finder", "Write `leaks(code)` that returns how many `open(` calls in a piece of code have no matching `.close(` (count each and subtract, minimum 0). Test the snippets:\n\n```\n0\n1\n2\n```",
             requirements=["Use count()."], constraints=FILE, starter='SNIPPETS = [\n    "f = open(\'a\')\\nf.close()",\n    "f = open(\'a\')\\ng = open(\'b\')\\ng.close()",\n    "f = open(\'a\')\\ng = open(\'b\')",\n]\n',
             solution='SNIPPETS = [\n    "f = open(\'a\')\\nf.close()",\n    "f = open(\'a\')\\ng = open(\'b\')\\ng.close()",\n    "f = open(\'a\')\\ng = open(\'b\')",\n]\n\ndef leaks(code):\n    return max(0, code.count("open(") - code.count(".close("))\n\nfor s in SNIPPETS:\n    print(leaks(s))', out="0\n1\n2",
             tests=[T("extra closes", "leaks('x.close()')", 0, hidden=True)], hints=["code.count(\"open(\")", "max(0, ...)"]),
        task("advanced", "Transaction file", "Write `apply(name, amounts)` that writes each amount to the file and returns the total. If an amount isn't a number (TypeError when adding), write `ERROR` instead of it, but always close the file in finally. Apply AMOUNTS and print the total and the file:\n\n```\nTotal: 15\n5\n10\nERROR\n```",
             requirements=["try-finally around the loop."], constraints=FILE, starter='AMOUNTS = [5, 10, "lots"]\n',
             solution='AMOUNTS = [5, 10, "lots"]\n\ndef apply(name, amounts):\n    total = 0\n    f = open(name, "w", encoding="utf-8")\n    try:\n        for a in amounts:\n            try:\n                total += a\n            except TypeError:\n                f.write("ERROR\\n")\n            else:\n                f.write(f"{a}\\n")\n    finally:\n        f.close()\n    return total\n\nprint("Total:", apply("tx.txt", AMOUNTS))\nf = open("tx.txt", encoding="utf-8")\nprint(f.read(), end="")\nf.close()',
             out="Total: 15\n5\n10\nERROR", tests=[wrote("tx.txt", "5\n10\nERROR\n"), T("finally", HAS_FINALLY, True, hidden=True)], hints=["An inner try handles each amount.", "The outer finally closes the file."]),
        task("debugging", "Fix: brackets", "The file is never closed because `close` has no brackets. Fix it:\n\n```\nClosed: True\n```",
             requirements=["Call close()."], constraints=FILE, starter='f = open("d.txt", "w", encoding="utf-8")\nf.write("data\\n")\nf.close\nprint("Closed:", f.closed)\n',
             solution='f = open("d.txt", "w", encoding="utf-8")\nf.write("data\\n")\nf.close()\nprint("Closed:", f.closed)', out="Closed: True", tests=[wrote("d.txt", "data\n")], hints=["f.close on its own just names the method.", "f.close()"]),
        task("debugging", "Fix: used after closing", "The program closes the file and then tries to read it. Read the text first, then close:\n\n```\n3 words\n```",
             requirements=["Close after reading."], constraints=FILE, starter=mk("w.txt", "one two three") + 'f = open("w.txt", encoding="utf-8")\nf.close()\ntext = f.read()\nprint(len(text.split()), "words")\n',
             solution=mk("w.txt", "one two three") + 'f = open("w.txt", encoding="utf-8")\ntext = f.read()\nf.close()\nprint(len(text.split()), "words")', out="3 words", hints=["You can't read a closed file.", "Swap the two lines."]),
        task("real-world", "Game save", "Write `save_game(name, level, coins)` that writes `level=L` and `coins=C` lines in a try-finally, and `load_game(name)` that reads them back into a dictionary of ints (closing in finally). Save and load:\n\n```\nSaved\n{'level': 4, 'coins': 250}\n```",
             requirements=["Both functions use try-finally."], constraints=FILE, starter="",
             solution='def save_game(name, level, coins):\n    f = open(name, "w", encoding="utf-8")\n    try:\n        f.write(f"level={level}\\n")\n        f.write(f"coins={coins}\\n")\n    finally:\n        f.close()\n\ndef load_game(name):\n    data = {}\n    f = open(name, encoding="utf-8")\n    try:\n        for line in f:\n            key, value = line.strip().split("=")\n            data[key] = int(value)\n    finally:\n        f.close()\n    return data\n\nsave_game("game.sav", 4, 250)\nprint("Saved")\nprint(load_game("game.sav"))',
             out="Saved\n{'level': 4, 'coins': 250}", tests=[wrote("game.sav", "level=4\ncoins=250\n"), T("round trip", "(save_game('g2.sav', 9, 0), load_game('g2.sav'))[1]", {"level": 9, "coins": 0}, hidden=True)], hints=["split(\"=\") gives the key and value.", "Close in finally in both functions."]),
    ],
    challenge=challenge("Intermediate", "Closed or not?",
        "Open `a.txt` and `b.txt` for writing. Close only `a.txt`. Print each file's name and whether it's closed, then close the other:\n\n```\na.txt closed\nb.txt open\n```",
        requirements=["Use f.closed."], constraints=FILE, starter="",
        solution='a = open("a.txt", "w", encoding="utf-8")\nb = open("b.txt", "w", encoding="utf-8")\na.close()\nfor f in [a, b]:\n    print(f.name, "closed" if f.closed else "open")\nb.close()',
        out="a.txt closed\nb.txt open", tests=[T("closes b", "_calls('close') >= 2", True, hidden=True)],
        hints=["f.name and f.closed.", "\"closed\" if f.closed else \"open\""]),
)

L6 = lesson(
    title="with statement",
    minutes=35,
    objectives=[
        "Open a file with the `with` statement.",
        "Explain that the file closes automatically at the end of the block.",
        "Know that `with` closes the file even when an error happens.",
        "Open several files in one `with`.",
        "Use `with` inside functions.",
    ],
    intro=P("""
        Remembering `close()` (and `try`-`finally`) every time is a chore, and easy to forget.

        Python's `with` statement does it for you. It's how almost all Python code opens files, and from now on it's how you will too.
    """),
    definition=P("""
        `with open(...) as f:` opens the file, runs the indented block, and **closes the file automatically** when the block ends, however it ends:

        ```
        with open("notes.txt", encoding="utf-8") as f:
            text = f.read()
        print(f.closed)    # True
        ```
    """),
    why=P("""
        - **Never forget**: closing happens automatically.
        - **Safe**: the file is closed even if an error or a `return` leaves the block.
        - **Clear**: the indented block shows exactly where the file is in use.
    """),
    how=P("""
        1. `open()` runs and its file object is named after `as`.
        2. The indented block runs.
        3. When the block ends (normally, by `return`/`break`, or by an exception) the file is closed.
        4. Any exception then carries on as usual, so you can still catch it outside.

        It's the same as `try`-`finally` with `f.close()`, in two lines.
    """),
    syntax=dict(
        code=D('''
            with open("pets.txt", "w", encoding="utf-8") as f:
                f.write("cat\\ndog\\n")

            with open("pets.txt", encoding="utf-8") as f:
                for line in f:
                    print(line.strip())
            print("closed:", f.closed)
        '''),
        notes=[
            "Open for writing; f is the file.",
            "Write inside the block.",
            "Open for reading.",
            "Loop over the lines...",
            "...printing each.",
            "After the block, the file is closed.",
        ],
    ),
    explanation=[
        dict(heading="The with statement", body=P("""
            ```
            with open(name, mode, encoding="utf-8") as f:
                ...  # use f here
            ```

            `with`, the `open()` call, `as`, a name, a colon, then an indented block.
        """)),
        dict(heading="Automatic closing", body=P("""
            ```
            with open("a.txt", encoding="utf-8") as f:
                print(f.closed)    # False
            print(f.closed)        # True
            ```

            The name `f` still exists after the block, but the file is closed: read what you need inside.
        """)),
        dict(heading="with and errors", body=P("""
            ```
            try:
                with open("nums.txt", encoding="utf-8") as f:
                    total = sum(int(line) for line in f)
            except FileNotFoundError:
                print("No file")
            except ValueError:
                print("Bad number")
            ```

            `with` closes the file; `try` handles the problem. They work together.
        """)),
        dict(heading="Several files in one with", body=P("""
            ```
            with open("in.txt", encoding="utf-8") as src, open("copy.txt", "w", encoding="utf-8") as dst:
                for line in src:
                    dst.write(line)
            ```

            Separate the `open() as name` parts with commas. Both are closed at the end.
        """)),
        dict(heading="with in functions", body=P("""
            ```
            def read_lines(name):
                with open(name, encoding="utf-8") as f:
                    return [line.strip() for line in f]
            ```

            Returning from inside the block is fine: the file closes on the way out.
        """)),
    ],
    examples=[
        example("Write and read with with", '''
            with open("hello.txt", "w", encoding="utf-8") as f:
                f.write("Hello, with!\\n")

            with open("hello.txt", encoding="utf-8") as f:
                print(f.read(), end="")
        ''', "Hello, with!", [
            "Open for writing.",
            "Write; the block ends and the file closes.",
            "Open for reading.",
            "Read and print.",
        ]),
        example("Closed after the block", '''
            with open("check.txt", "w", encoding="utf-8") as f:
                print("inside:", f.closed)
            print("after:", f.closed)
        ''', "inside: False\nafter: True", [
            "Open.",
            "Still open in the block.",
            "Closed automatically.",
        ]),
        example("Closed even after an error", '''
            with open("mixed.txt", "w", encoding="utf-8") as f:
                f.write("5\\nsix\\n")

            try:
                with open("mixed.txt", encoding="utf-8") as f:
                    for line in f:
                        print(int(line))
            except ValueError:
                print("Bad line found")
            print("closed:", f.closed)
        ''', "5\nBad line found\nclosed: True", [
            "Setup...",
            "...a good line and a bad one.",
            "Try...",
            "...reading...",
            "...each line...",
            "...\"six\" raises ValueError.",
            "Caught outside the with...",
            "...with a message.",
            "The file was still closed.",
        ]),
        example("Two files at once", '''
            with open("names.txt", "w", encoding="utf-8") as f:
                f.write("ana\\nben\\n")

            with open("names.txt", encoding="utf-8") as src, open("upper.txt", "w", encoding="utf-8") as dst:
                for line in src:
                    dst.write(line.upper())

            with open("upper.txt", encoding="utf-8") as f:
                print(f.read(), end="")
        ''', "ANA\nBEN", [
            "Setup...",
            "...two names.",
            "Open one to read and one to write.",
            "Each line...",
            "...copied in capitals.",
            "Check the copy...",
            "...both lines.",
        ]),
        example("A function with with", '''
            def load(name):
                with open(name, encoding="utf-8") as f:
                    return [line.strip() for line in f if line.strip()]

            with open("tasks.txt", "w", encoding="utf-8") as f:
                f.write("wash up\\n\\nhoover\\n")
            print(load("tasks.txt"))
        ''', "['wash up', 'hoover']", [
            "Load the non-blank lines.",
            "Open.",
            "Return straight from the block; the file closes.",
            "Setup...",
            "...with a blank line.",
            "Only the real tasks.",
        ]),
    ],
    applications=[
        dict(title="Every file job", body="with is the standard way to open files in Python."),
        dict(title="Data pipelines", body="Read one file and write another in a single with."),
        dict(title="Helper functions", body="load() and save() functions that never leak files."),
        dict(title="Other resources", body="with also manages network connections and locks (Module 14)."),
    ],
    comparison=dict(
        title="try-finally versus with",
        intro="Two ways to guarantee the file is closed.",
        columns=["", "try-finally", "with"],
        rows=[
            ["Lines of code", "5", "2"],
            ["Closes after errors", "yes", "yes"],
            ["Easy to forget a step", "yes", "no"],
            ["Used in real code", "rarely for files", "almost always"],
        ],
    ),
    mistakes=[
        mistake("Using the file after the block", '''
            with open("a.txt", encoding="utf-8") as f:
                pass
            text = f.read()       # ValueError: closed
        ''', '''
            with open("a.txt", encoding="utf-8") as f:
                text = f.read()
        ''', "Do the reading inside the block."),
        mistake("Forgetting as", '''
            with open("a.txt", encoding="utf-8"):
                text = f.read()       # NameError
        ''', '''
            with open("a.txt", encoding="utf-8") as f:
                text = f.read()
        ''', "as names the file object."),
        mistake("Missing colon or indentation", '''
            with open("a.txt", encoding="utf-8") as f
            text = f.read()
        ''', '''
            with open("a.txt", encoding="utf-8") as f:
                text = f.read()
        ''', "Like if and for: a colon and an indented block."),
        mistake("Calling close() as well", '''
            with open("a.txt", encoding="utf-8") as f:
                text = f.read()
                f.close()
        ''', '''
            with open("a.txt", encoding="utf-8") as f:
                text = f.read()
        ''', "Harmless, but unnecessary: with closes it."),
    ],
    best=[
        "Always open files with with.",
        "Do all the reading or writing inside the block.",
        "Keep the block short: just the file work.",
        "Put try around the with to handle errors.",
        "Open related files together in one with.",
    ],
    summary=[
        "with open(...) as f: opens a file for an indented block.",
        "The file is closed automatically when the block ends.",
        "It's closed even after an error or a return.",
        "Several files can share one with.",
        "with replaces close() and try-finally for files.",
    ],
    quiz=[
        output('''
            with open("q_v1.txt", "w", encoding="utf-8") as f:
                inside = f.closed
            print(inside, f.closed)
        ''', ["False True", "True True", "False False"], 0, "Open in the block, closed after.",
            whys={1: "It's open inside.", 2: "with closed it."}, topic="Automatic closing"),
        output('''
            with open("q_v2.txt", "w", encoding="utf-8") as f:
                f.write("a\\nb\\n")
            with open("q_v2.txt", encoding="utf-8") as f:
                print(len(f.readlines()))
        ''', ["2", "1", "0"], 0, "Two lines were written.",
            whys={1: "There are two lines.", 2: "The first with saved them."}, topic="The with statement"),
        output('''
            def first(name):
                with open(name, encoding="utf-8") as f:
                    return f.readline().strip()

            with open("q_v3.txt", "w", encoding="utf-8") as f:
                f.write("top\\nbottom\\n")
            print(first("q_v3.txt"))
        ''', ["top", "bottom", "top\nbottom"], 0, "readline() reads the first line.",
            whys={1: "Only the first line is read.", 2: "One line is returned."}, topic="with in functions"),
        output('''
            try:
                with open("q_v4.txt", "w", encoding="utf-8") as f:
                    raise ValueError("oops")
            except ValueError:
                print(f.closed)
        ''', ["True", "False", "oops"], 0, "with closes the file even when an error leaves the block.",
            whys={1: "The file is closed on the way out.", 2: "f.closed is printed."}, topic="with and errors"),
        choice("When does a file opened with `with` get closed?", ["When the indented block ends, however it ends", "When you call close()", "When the program ends", "Never"], 0,
               "Automatically at the end of the block.", whys={1: "No call is needed.", 2: "Much earlier.", 3: "It's always closed."}, topic="Automatic closing"),
        choice("How do you open two files in one with?", ['with open("a") as x, open("b") as y:', 'with open("a", "b") as x, y:', 'with open("a") and open("b"):', "You can't"], 0,
               "Separate the parts with a comma.", whys={1: "open() takes one name.", 2: "Use a comma, not and.", 3: "You can."}, topic="Several files in one with"),
        error('''
            with open("q_v5.txt", "w", encoding="utf-8") as f:
                f.write("x")
            f.write("y")
        ''', 2, "After the block the file is closed.", raises="ValueError", topic="Automatic closing"),
        blanks("Complete the code so it prints `ready`.", '''
            ___ open("q_v6.txt", "w", encoding="utf-8") ___ f:
                f.write("ready")
            with open("q_v6.txt", encoding="utf-8") as f:
                print(f.read())
        ''', ["with", "as", "for", "in"], ["with", "as"], "with ... as f:", expect="ready", topic="The with statement"),
        match([["with", "Starts a block that manages the file"], ["as f", "Names the file object"], ["the indented block", "Where the file is used"], ["the end of the block", "Where the file is closed"]],
              prompt="Match each part to its role.", topic="The with statement"),
        arrange("Arrange the lines so the program prints `2.0`.", ['with open("q_v7.txt", "w", encoding="utf-8") as f:', '    f.write("4\\n")', 'with open("q_v7.txt", encoding="utf-8") as f:', "    n = int(f.read())", "print(n / 2)"],
                "Write in one with, read in another, print after.", expect="2.0", topic="with in functions"),
        write("Use with to write `done` to `q_v8.txt`, then use with again to read it and print it.", "done", '''
            with open("q_v8.txt", "w", encoding="utf-8") as f:
                f.write("done")
            with open("q_v8.txt", encoding="utf-8") as f:
                print(f.read())
        ''', "Two with blocks.", topic="The with statement"),
    ],
    tasks=[
        task("easy", "Write with with", "Use with to write `Saved safely` and a newline to `safe.txt`, then print `Done`:\n\n```\nDone\n```",
             requirements=["Use with; no close()."], constraints=FILE, starter="",
             solution='with open("safe.txt", "w", encoding="utf-8") as f:\n    f.write("Saved safely\\n")\nprint("Done")', out="Done", tests=[wrote("safe.txt", "Saved safely\n"), T("with", HAS_WITH, True, hidden=True), T("no close", NO_CLOSE, True, hidden=True)], hints=["with open(..., \"w\", ...) as f:", "Write inside the block."]),
        task("easy", "Read with with", "Use with to read `joke.txt` and print it:\n\n```\nWhy did the computer sneeze? It had a virus.\n```",
             requirements=["Use with."], constraints=FILE, starter=mk("joke.txt", "Why did the computer sneeze? It had a virus.\n"),
             solution=mk("joke.txt", "Why did the computer sneeze? It had a virus.\n") + 'with open("joke.txt", encoding="utf-8") as f:\n    print(f.read(), end="")', out="Why did the computer sneeze? It had a virus.", tests=[T("with", HAS_WITH, True, hidden=True), T("no close", NO_CLOSE, True, hidden=True)], hints=["with open(\"joke.txt\", encoding=\"utf-8\") as f:", "print(f.read(), end=\"\")"]),
        task("easy", "Inside and after", "Open `t.txt` for writing with with. Print `closed` inside the block and after it:\n\n```\nFalse\nTrue\n```",
             requirements=["Print f.closed twice."], constraints=FILE, starter="",
             solution='with open("t.txt", "w", encoding="utf-8") as f:\n    print(f.closed)\nprint(f.closed)', out="False\nTrue", tests=[T("with", HAS_WITH, True, hidden=True)], hints=["One print inside, one after.", "f.closed"]),
        task("easy", "Loop with with", "Use with to print the lines of `planets.txt` in capitals:\n\n```\nMERCURY\nVENUS\nEARTH\n```",
             requirements=["Loop inside the with block."], constraints=FILE, starter=mk("planets.txt", "Mercury\nVenus\nEarth\n"),
             solution=mk("planets.txt", "Mercury\nVenus\nEarth\n") + 'with open("planets.txt", encoding="utf-8") as f:\n    for line in f:\n        print(line.strip().upper())', out="MERCURY\nVENUS\nEARTH", tests=[T("with", HAS_WITH, True, hidden=True), T("no close", NO_CLOSE, True, hidden=True)], hints=["for line in f: inside the block.", "strip(), then upper()."]),
        task("easy", "Append with with", "Use with to append `Wednesday` to `days.txt`, then use with again to print the file:\n\n```\nMonday\nTuesday\nWednesday\n```",
             requirements=["Two with blocks."], constraints=FILE, starter=mk("days.txt", "Monday\nTuesday\n"),
             solution=mk("days.txt", "Monday\nTuesday\n") + 'with open("days.txt", "a", encoding="utf-8") as f:\n    f.write("Wednesday\\n")\nwith open("days.txt", encoding="utf-8") as f:\n    print(f.read(), end="")', out="Monday\nTuesday\nWednesday", tests=[wrote("days.txt", "Monday\nTuesday\nWednesday\n"), T("no close", NO_CLOSE, True, hidden=True)], hints=["Mode \"a\" in the first with.", "Read in the second."]),
        task("intermediate", "Copy with one with", "Open `in.txt` and `out2.txt` in one with and copy the lines, numbering them. Print `Copied`:\n\n```\nCopied\n```",
             requirements=["One with, two files."], constraints=FILE, starter=mk("in.txt", "alpha\nbeta\n"),
             solution=mk("in.txt", "alpha\nbeta\n") + 'with open("in.txt", encoding="utf-8") as src, open("out2.txt", "w", encoding="utf-8") as dst:\n    for n, line in enumerate(src, start=1):\n        dst.write(f"{n} {line}")\nprint("Copied")', out="Copied",
             tests=[wrote("out2.txt", "1 alpha\n2 beta\n"), T("one with", "sum(1 for n in __import__('ast').walk(_tree()) if type(n).__name__ == 'With' and len(n.items) == 2) >= 1", True, hidden=True)], hints=["with open(...) as src, open(...) as dst:", "The line keeps its newline."]),
        task("intermediate", "load and save", "Write `save(name, items)` and `load(name)` using with: save writes one item per line, load returns the list of stripped lines. Save and reload FRUIT:\n\n```\n['apple', 'kiwi', 'plum']\n```",
             requirements=["Both use with."], constraints=FILE, starter='FRUIT = ["apple", "kiwi", "plum"]\n',
             solution='FRUIT = ["apple", "kiwi", "plum"]\n\ndef save(name, items):\n    with open(name, "w", encoding="utf-8") as f:\n        for item in items:\n            f.write(item + "\\n")\n\ndef load(name):\n    with open(name, encoding="utf-8") as f:\n        return [line.strip() for line in f]\n\nsave("fruit.txt", FRUIT)\nprint(load("fruit.txt"))', out="['apple', 'kiwi', 'plum']",
             tests=[T("round trip", "(save('f2.txt', ['x']), load('f2.txt'))[1]", ["x"], hidden=True), T("no close", "_calls('close') == 0", True, hidden=True)], hints=["return inside the with is fine.", "A list comprehension over f."]),
        task("intermediate", "with and try", "Ask for a file name and print its number of lines using with, or `No such file` if it's missing:\n\n```\nFile: data.txt\n3 lines\n```",
             requirements=["try around the with."], constraints=FILE + INP, stdin="data.txt\n", starter=mk("data.txt", "1\n2\n3\n"),
             solution=mk("data.txt", "1\n2\n3\n") + 'name = input("File: ")\ntry:\n    with open(name, encoding="utf-8") as f:\n        print(len(f.readlines()), "lines")\nexcept FileNotFoundError:\n    print("No such file")', out="File: data.txt\n3 lines",
             tests=[T("missing", "run_program('zzz.txt\\n')", "File: zzz.txt\nNo such file", hidden=True), T("with", HAS_WITH, True, hidden=True)], hints=["try:\n    with open(...) as f:", "except FileNotFoundError:"]),
        task("intermediate", "Word count file", "Use with to read `essay.txt`, then use with to write `stats.txt` containing `lines=L`, `words=W` and `chars=C` lines. Print the stats file:\n\n```\nlines=2\nwords=7\nchars=37\n```",
             requirements=["Two with blocks."], constraints=FILE, starter=mk("essay.txt", "Python is fun.\nFiles are useful too.\n"),
             solution=mk("essay.txt", "Python is fun.\nFiles are useful too.\n") + 'with open("essay.txt", encoding="utf-8") as f:\n    text = f.read()\nwith open("stats.txt", "w", encoding="utf-8") as f:\n    f.write(f"lines={text.count(chr(10))}\\n")\n    f.write(f"words={len(text.split())}\\n")\n    f.write(f"chars={len(text)}\\n")\nwith open("stats.txt", encoding="utf-8") as f:\n    print(f.read(), end="")',
             out="lines=2\nwords=7\nchars=37", tests=[wrote("stats.txt", "lines=2\nwords=7\nchars=37\n")], hints=["Read the text in the first with.", "Count newlines for lines."]),
        task("intermediate", "Filter into a new file", "Copy only the lines of `scores.txt` with a score of 50 or more into `passed.txt` (one with, two files). Print how many passed:\n\n```\nPassed: 2\n```",
             requirements=["One with, two files."], constraints=FILE, starter=mk("scores.txt", "Ana 82\nBen 45\nCy 67\nDee 30\n"),
             solution=mk("scores.txt", "Ana 82\nBen 45\nCy 67\nDee 30\n") + 'passed = 0\nwith open("scores.txt", encoding="utf-8") as src, open("passed.txt", "w", encoding="utf-8") as dst:\n    for line in src:\n        name, score = line.split()\n        if int(score) >= 50:\n            dst.write(line)\n            passed += 1\nprint("Passed:", passed)', out="Passed: 2",
             tests=[wrote("passed.txt", "Ana 82\nCy 67\n")], hints=["Write the original line to keep its newline.", "int(score) >= 50"]),
        task("advanced", "Merge sorted files", "`a.txt` and `b.txt` each hold sorted numbers. Read both with with, and write all the numbers in order to `merged.txt`. Print the merged numbers on one line:\n\n```\n1 2 3 5 8 13\n```",
             requirements=["Use with for all three files."], constraints=FILE, starter=mk("a.txt", "1\n3\n8\n") + mk("b.txt", "2\n5\n13\n"),
             solution=mk("a.txt", "1\n3\n8\n") + mk("b.txt", "2\n5\n13\n") + 'nums = []\nfor name in ["a.txt", "b.txt"]:\n    with open(name, encoding="utf-8") as f:\n        nums += [int(line) for line in f]\nnums.sort()\nwith open("merged.txt", "w", encoding="utf-8") as f:\n    for n in nums:\n        f.write(f"{n}\\n")\nprint(" ".join(str(n) for n in nums))',
             out="1 2 3 5 8 13", tests=[wrote("merged.txt", "1\n2\n3\n5\n8\n13\n"), T("no close", "_calls('close') <= 2", True, hidden=True)], hints=["Collect both files' numbers in one list.", "sort(), then write."]),
        task("advanced", "Config reader", "Write `read_config(name)` that uses with to read `key = value` lines into a dictionary, ignoring blank lines and lines starting with `#`, and stripping spaces. Return `{}` for a missing file. Print the settings and a missing file:\n\n```\n{'theme': 'dark', 'volume': '7', 'name': 'Sam Lee'}\n{}\n```",
             requirements=["with inside try."], constraints=FILE, starter=mk("app.cfg", "# settings\ntheme = dark\n\nvolume=7\nname =  Sam Lee \n"),
             solution=mk("app.cfg", "# settings\ntheme = dark\n\nvolume=7\nname =  Sam Lee \n") + 'def read_config(name):\n    settings = {}\n    try:\n        with open(name, encoding="utf-8") as f:\n            for line in f:\n                line = line.strip()\n                if not line or line.startswith("#"):\n                    continue\n                key, value = line.split("=", 1)\n                settings[key.strip()] = value.strip()\n    except FileNotFoundError:\n        return {}\n    return settings\n\nprint(read_config("app.cfg"))\nprint(read_config("none.cfg"))',
             out="{'theme': 'dark', 'volume': '7', 'name': 'Sam Lee'}\n{}", tests=[T("equals in value", "(open('e.cfg', 'w').write('a = b=c\\n'), read_config('e.cfg'))[1]", {"a": "b=c"}, hidden=True)], hints=["split(\"=\", 1) splits only at the first =.", "strip() both parts."]),
        task("advanced", "Safe line reader", "Write `nth_line(name, n)` that returns line n (from 1, stripped) using with, or a message: `no file` or `only L lines`. Test it:\n\n```\nbeta\nonly 3 lines\nno file\n```",
             requirements=["Use with and handle both problems."], constraints=FILE, starter=mk("greek.txt", "alpha\nbeta\ngamma\n"),
             solution=mk("greek.txt", "alpha\nbeta\ngamma\n") + 'def nth_line(name, n):\n    try:\n        with open(name, encoding="utf-8") as f:\n            lines = f.readlines()\n    except FileNotFoundError:\n        return "no file"\n    if not 1 <= n <= len(lines):\n        return f"only {len(lines)} lines"\n    return lines[n - 1].strip()\n\nprint(nth_line("greek.txt", 2))\nprint(nth_line("greek.txt", 5))\nprint(nth_line("latin.txt", 1))',
             out="beta\nonly 3 lines\nno file", tests=[T("edges", "[nth_line('greek.txt', 1), nth_line('greek.txt', 0)]", ["alpha", "only 3 lines"], hidden=True)], hints=["readlines() inside the with.", "Check 1 <= n <= len(lines)."]),
        task("debugging", "Fix: read after the block", "The text is read after the with block has closed the file. Move the read inside:\n\n```\nIn the block\n```",
             requirements=["Read inside the with."], constraints=FILE, starter=mk("b.txt", "In the block") + 'with open("b.txt", encoding="utf-8") as f:\n    pass\ntext = f.read()\nprint(text)\n',
             solution=mk("b.txt", "In the block") + 'with open("b.txt", encoding="utf-8") as f:\n    text = f.read()\nprint(text)', out="In the block", hints=["The file is closed after the block.", "text = f.read() inside it."]),
        task("debugging", "Fix: missing as", "The with line has no `as`, so `f` isn't defined. Fix it:\n\n```\n2 lines\n```",
             requirements=["Keep the with."], constraints=FILE, starter=mk("two.txt", "a\nb\n") + 'with open("two.txt", encoding="utf-8"):\n    print(len(f.readlines()), "lines")\n',
             solution=mk("two.txt", "a\nb\n") + 'with open("two.txt", encoding="utf-8") as f:\n    print(len(f.readlines()), "lines")', out="2 lines", hints=["as names the file object.", "with open(...) as f:"]),
        task("real-world", "Shopping list manager", "Commands until `quit`: `add ITEM` appends the item, `list` prints the items numbered (or `Empty list`), `clear` empties the file. Use with everywhere; the setup starts with an empty `shop.txt`:\n\n```\n> add milk\n> add bread\n> list\n1. milk\n2. bread\n> clear\n> list\nEmpty list\n> quit\n```",
             requirements=["with for every file operation."], constraints=FILE + INP, stdin="add milk\nadd bread\nlist\nclear\nlist\nquit\n", starter=mk("shop.txt", ""),
             solution=mk("shop.txt", "") + 'while True:\n    line = input("> ")\n    if line == "quit":\n        break\n    if line.startswith("add "):\n        with open("shop.txt", "a", encoding="utf-8") as f:\n            f.write(line[4:] + "\\n")\n    elif line == "list":\n        with open("shop.txt", encoding="utf-8") as f:\n            items = [item.strip() for item in f]\n        if not items:\n            print("Empty list")\n        for n, item in enumerate(items, start=1):\n            print(f"{n}. {item}")\n    elif line == "clear":\n        with open("shop.txt", "w", encoding="utf-8") as f:\n            pass',
             out="> add milk\n> add bread\n> list\n1. milk\n2. bread\n> clear\n> list\nEmpty list\n> quit", sample_lines=2,
             tests=[wrote("shop.txt", ""), T("keeps", "run_program('add tea\\nadd jam\\nquit\\n') == '> add tea\\n> add jam\\n> quit' and _file('shop.txt')", "tea\njam\n", hidden=True), T("no close", NO_CLOSE, True, hidden=True)],
             hints=["line[4:] is the item after \"add \".", "Opening with \"w\" and writing nothing empties the file."]),
    ],
    challenge=challenge("Intermediate", "Reverse a file",
        "Use with to read `count.txt` and write its lines in reverse order to `reversed.txt`. Print the new file:\n\n```\nthree\ntwo\none\n```",
        requirements=["Use with."], constraints=FILE, starter=mk("count.txt", "one\ntwo\nthree\n"),
        solution=mk("count.txt", "one\ntwo\nthree\n") + 'with open("count.txt", encoding="utf-8") as f:\n    lines = f.readlines()\nwith open("reversed.txt", "w", encoding="utf-8") as f:\n    for line in reversed(lines):\n        f.write(line)\nwith open("reversed.txt", encoding="utf-8") as f:\n    print(f.read(), end="")',
        out="three\ntwo\none", tests=[wrote("reversed.txt", "three\ntwo\none\n"), T("no close", NO_CLOSE, True, hidden=True)],
        hints=["readlines() gives a list.", "reversed(lines)"]),
)

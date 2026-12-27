"""Module 11, lessons 3-4: Writing files and Appending files."""
from lib import *
from m11_l1_2 import FILE, INP, mk

def wrote(name, text):
    return T(f"{name} contents", f"_file({name!r})", text, hidden=True)

L3 = lesson(
    title="Writing files",
    minutes=40,
    objectives=[
        "Open a file in write mode.",
        "Write text with `write()`.",
        "Add newlines so each record is on its own line.",
        "Write a list of lines with a loop or `writelines()`.",
        "Send `print()` output to a file.",
    ],
    intro=P("""
        Reading files lets programs use data. **Writing** files lets them keep it: save a high score, export a report, store a list for next time.

        Writing is simple, but there's one rule to respect: **write mode starts with an empty file**. Anything that was there before is gone.
    """),
    definition=P("""
        Open a file with mode `"w"` and call `write()` with a string:

        ```
        f = open("report.txt", "w", encoding="utf-8")
        f.write("Total: 42\\n")
        f.close()
        ```

        The file is created if it doesn't exist, and emptied if it does. `write()` doesn't add a newline for you.
    """),
    why=P("""
        - **Save results**: keep what the program worked out.
        - **Reports**: produce a file someone else can open.
        - **Settings and data**: store information for the next run.
    """),
    how=P("""
        1. `open(name, "w", encoding="utf-8")` creates or empties the file.
        2. `f.write(text)` adds the text at the current position and returns the number of characters written.
        3. `write()` only accepts **strings**: convert numbers with `str()` or an f-string.
        4. Add `"\\n"` wherever you want a new line.
        5. `f.close()` saves everything: until then, some text may still be waiting in memory.
    """),
    syntax=dict(
        code=D('''
            f = open("shopping.txt", "w", encoding="utf-8")
            for item in ["milk", "eggs", "jam"]:
                f.write(item + "\\n")
            f.close()

            f = open("shopping.txt", encoding="utf-8")
            print(f.read(), end="")
            f.close()
        '''),
        notes=[
            "Create (or empty) the file for writing.",
            "Each item...",
            "...on its own line.",
            "Close to save it.",
            "Open it again to check.",
            "end=\"\" because the text ends with a newline.",
            "Close it.",
        ],
    ),
    explanation=[
        dict(heading="Opening for writing", body=P("""
            ```
            f = open("scores.txt", "w", encoding="utf-8")
            ```

            - The file doesn't exist? It's created.
            - It exists? It's **emptied** immediately.

            Use `"x"` instead if you must never overwrite an existing file.
        """)),
        dict(heading="write()", body=P("""
            ```
            f.write("Hello")
            f.write(str(42))
            f.write(f"Score: {score}")
            ```

            One string per call. `f.write(42)` raises `TypeError`. Each call continues where the last stopped.
        """)),
        dict(heading="Newlines", body=P("""
            ```
            f.write("one")
            f.write("two")       # file: onetwo
            ```

            ```
            f.write("one\\n")
            f.write("two\\n")     # file: one / two on separate lines
            ```

            End every line, including the last, with `\\n`: then lines are easy to read back.
        """)),
        dict(heading="Writing many lines", body=P("""
            ```
            for name in names:
                f.write(name + "\\n")
            ```

            or

            ```
            f.writelines([name + "\\n" for name in names])
            ```

            `writelines()` writes each string as it is: it doesn't add newlines either.
        """)),
        dict(heading="print() to a file", body=P("""
            ```
            print("Total:", total, file=f)
            ```

            `print(..., file=f)` writes to the file instead of the screen, with spaces between values and a newline at the end, exactly as printing would.
        """)),
    ],
    examples=[
        example("Write and read back", '''
            f = open("note.txt", "w", encoding="utf-8")
            f.write("Remember the milk\\n")
            f.close()

            f = open("note.txt", encoding="utf-8")
            print(f.read(), end="")
            f.close()
        ''', "Remember the milk", [
            "Create the file.",
            "Write one line.",
            "Save it.",
            "Open it to check.",
            "Show what's in it.",
            "Close it.",
        ]),
        example("Numbers need str()", '''
            scores = {"Ana": 82, "Ben": 67}
            f = open("scores.txt", "w", encoding="utf-8")
            for name, score in scores.items():
                f.write(name + " " + str(score) + "\\n")
            f.close()

            f = open("scores.txt", encoding="utf-8")
            print(f.read(), end="")
            f.close()
        ''', "Ana 82\nBen 67", [
            "Data to save.",
            "Create the file.",
            "Each pair...",
            "...as text, one per line.",
            "Save.",
            "Open to check.",
            "Show it.",
            "Close.",
        ]),
        example("write() returns a count", '''
            f = open("count.txt", "w", encoding="utf-8")
            n = f.write("hello\\n")
            f.close()
            print(n, "characters written")
        ''', "6 characters written", [
            "Create the file.",
            "write() returns how many characters it wrote.",
            "Save.",
            "hello plus the newline is 6.",
        ]),
        example("print() into a file", '''
            items = [("Tea", 1.5), ("Cake", 2.75)]
            f = open("receipt.txt", "w", encoding="utf-8")
            for name, price in items:
                print(f"{name:<6}£{price:.2f}", file=f)
            print("Thank you!", file=f)
            f.close()

            f = open("receipt.txt", encoding="utf-8")
            print(f.read(), end="")
            f.close()
        ''', "Tea   £1.50\nCake  £2.75\nThank you!", [
            "What was bought.",
            "Create the file.",
            "Each item...",
            "...printed into the file, newline included.",
            "A last line.",
            "Save.",
            "Open to check.",
            "Show it.",
            "Close.",
        ]),
        example("Write mode replaces", '''
            f = open("status.txt", "w", encoding="utf-8")
            f.write("first version\\n")
            f.close()

            f = open("status.txt", "w", encoding="utf-8")
            f.write("second version\\n")
            f.close()

            f = open("status.txt", encoding="utf-8")
            print(f.read(), end="")
            f.close()
        ''', "second version", [
            "Create the file...",
            "...write something...",
            "...save.",
            "Open with \"w\" again: it's emptied...",
            "...and gets new text.",
            "Save.",
            "Check...",
            "...only the second version is there.",
            "Close.",
        ]),
    ],
    applications=[
        dict(title="High scores", body="Save the best score so the next game can beat it."),
        dict(title="Reports", body="Write a summary file for a teacher or a manager."),
        dict(title="Exports", body="Save a list from your program for another app to open."),
        dict(title="Backups", body="Copy important data to a second file."),
    ],
    comparison=dict(
        title="Ways to write",
        intro="Which writing tool to use.",
        columns=["Tool", "Adds a newline?", "Accepts"],
        rows=[
            ["`f.write(text)`", "no", "one string"],
            ["`f.writelines(list)`", "no", "a list of strings"],
            ["`print(..., file=f)`", "yes", "any values, like print()"],
        ],
    ),
    mistakes=[
        mistake("Writing a number", '''
            f.write(42)          # TypeError
        ''', '''
            f.write(str(42) + "\\n")
        ''', "write() only accepts strings."),
        mistake("No newlines", '''
            for name in names:
                f.write(name)        # AnaBenCy
        ''', '''
            for name in names:
                f.write(name + "\\n")
        ''', "Add \\n to end each line."),
        mistake("Overwriting by accident", '''
            f = open("diary.txt", "w", encoding="utf-8")   # yesterday's entry is gone
        ''', '''
            f = open("diary.txt", "a", encoding="utf-8")   # add to the end
        ''', "Use append mode (next lesson) to keep what's there."),
        mistake("Forgetting to close", '''
            f = open("save.txt", "w", encoding="utf-8")
            f.write("level 3\\n")
            # file never closed
        ''', '''
            f = open("save.txt", "w", encoding="utf-8")
            f.write("level 3\\n")
            f.close()
        ''', "Unclosed files may not be fully saved."),
    ],
    best=[
        "Remember \"w\" empties the file first.",
        "End every line with \\n.",
        "Convert numbers with str() or an f-string.",
        "Use print(..., file=f) for formatted lines.",
        "Close the file to make sure it's saved.",
    ],
    summary=[
        "Mode \"w\" creates or empties a file.",
        "write() takes one string and adds no newline.",
        "writelines() writes a list of strings.",
        "print(..., file=f) writes a line to a file.",
        "Close the file to save it.",
    ],
    quiz=[
        output('''
            f = open("q_w1.txt", "w", encoding="utf-8")
            f.write("ab")
            f.write("cd")
            f.close()
            f = open("q_w1.txt", encoding="utf-8")
            print(f.read())
            f.close()
        ''', ["abcd", "ab\ncd", "cd"], 0, "write() adds no newline.",
            whys={1: "No \\n was written.", 2: "Both writes are in the same open file."}, topic="Newlines"),
        output('''
            f = open("q_w2.txt", "w", encoding="utf-8")
            f.write("old\\n")
            f.close()
            f = open("q_w2.txt", "w", encoding="utf-8")
            f.write("new\\n")
            f.close()
            f = open("q_w2.txt", encoding="utf-8")
            print(f.read().strip())
            f.close()
        ''', ["new", "old\nnew", "old"], 0, "The second \"w\" emptied the file.",
            whys={1: "Write mode doesn't keep old text.", 2: "It was replaced."}, topic="Opening for writing"),
        output('''
            f = open("q_w3.txt", "w", encoding="utf-8")
            print("a", 1, file=f)
            f.close()
            f = open("q_w3.txt", encoding="utf-8")
            print(repr(f.read()))
            f.close()
        ''', ["'a 1\\n'", "'a1'", "'a 1'"], 0, "print adds a space and a newline.",
            whys={1: "print puts a space between values.", 2: "print adds a newline."}, topic="print() to a file"),
        output('''
            f = open("q_w4.txt", "w", encoding="utf-8")
            print(f.write("hi!"))
            f.close()
        ''', ["3", "hi!", "None"], 0, "write() returns the number of characters written.",
            whys={1: "It returns a count, not the text.", 2: "It returns a number."}, topic="write()"),
        choice("What happens to an existing file opened with `\"w\"`?", ["It is emptied", "New text goes at the end", "Python raises an error", "Nothing until you call write()"], 0,
               "Write mode starts with an empty file.", whys={1: "That's append mode.", 2: "That's \"x\" mode.", 3: "It's emptied straight away."}, topic="Opening for writing"),
        choice("Which writes `Ana` and `Ben` on separate lines?", ['f.writelines(["Ana\\n", "Ben\\n"])', 'f.writelines(["Ana", "Ben"])', 'f.write("Ana", "Ben")', 'f.write(["Ana", "Ben"])'], 0,
               "writelines() needs the newlines included.", whys={1: "That gives AnaBen.", 2: "write() takes one string.", 3: "write() needs a string."}, topic="Writing many lines"),
        error('''
            f = open("q_w5.txt", "w", encoding="utf-8")
            score = 10
            f.write(score)
            f.close()
        ''', 2, "write() needs a string, not an int.", raises="TypeError", topic="write()"),
        blanks("Complete the code so the file holds `x` and `y` on separate lines.", '''
            f = open("q_w6.txt", ___, encoding="utf-8")
            for v in ["x", "y"]:
                f.write(v + ___)
            f.close()
            f = open("q_w6.txt", encoding="utf-8")
            print(f.read(), end="")
            f.close()
        ''', ['"w"', '"\\n"', '"r"', '" "'], ['"w"', '"\\n"'], "Write mode, and a newline after each.", expect="x\ny", topic="Newlines"),
        match([["write(text)", "Writes one string, no newline"], ["writelines(list)", "Writes each string in a list"], ["print(..., file=f)", "Writes a line with a newline"], ['open(name, "w")', "Creates or empties a file"]],
              prompt="Match each tool to what it does.", topic="Writing many lines"),
        arrange("Arrange the lines so the program prints `saved`.", ['f = open("q_w7.txt", "w", encoding="utf-8")', 'f.write("saved")', "f.close()", 'f = open("q_w7.txt", encoding="utf-8")', "print(f.read())", "f.close()"],
                "Write and close, then open and read.", expect="saved", topic="Opening for writing"),
        write("Write the numbers 1, 2 and 3 to `q_w8.txt`, one per line, then read the file back and print how many lines it has.", "3", '''
            f = open("q_w8.txt", "w", encoding="utf-8")
            for n in [1, 2, 3]:
                f.write(str(n) + "\\n")
            f.close()
            f = open("q_w8.txt", encoding="utf-8")
            print(len(f.readlines()))
            f.close()
        ''', "str(n) + \"\\n\" for each number.", topic="Writing many lines"),
    ],
    tasks=[
        task("easy", "Save a message", "Write `Hello from Python` (with a newline) to `message.txt`, then read it back and print it:\n\n```\nHello from Python\n```",
             requirements=["Write, close, then read."], constraints=FILE, starter="",
             solution='f = open("message.txt", "w", encoding="utf-8")\nf.write("Hello from Python\\n")\nf.close()\nf = open("message.txt", encoding="utf-8")\nprint(f.read(), end="")\nf.close()', out="Hello from Python",
             tests=[wrote("message.txt", "Hello from Python\n")], hints=["open(\"message.txt\", \"w\", encoding=\"utf-8\")", "Close before reading back."]),
        task("easy", "Save a list", "Write each colour in COLOURS to `colours.txt`, one per line. Then print `Saved N colours`:\n\n```\nSaved 3 colours\n```",
             requirements=["One colour per line."], constraints=FILE, starter='COLOURS = ["red", "green", "blue"]\n',
             solution='COLOURS = ["red", "green", "blue"]\nf = open("colours.txt", "w", encoding="utf-8")\nfor colour in COLOURS:\n    f.write(colour + "\\n")\nf.close()\nprint("Saved", len(COLOURS), "colours")', out="Saved 3 colours",
             tests=[wrote("colours.txt", "red\ngreen\nblue\n")], hints=["Loop over the list.", "colour + \"\\n\""]),
        task("easy", "Save a number", "Save the high score 4200 to `best.txt` (just the number and a newline), then print `High score saved`:\n\n```\nHigh score saved\n```",
             requirements=["Convert the number to text."], constraints=FILE, starter="score = 4200\n",
             solution='score = 4200\nf = open("best.txt", "w", encoding="utf-8")\nf.write(str(score) + "\\n")\nf.close()\nprint("High score saved")', out="High score saved",
             tests=[wrote("best.txt", "4200\n")], hints=["write() needs a string.", "str(score) + \"\\n\""]),
        task("easy", "Times table file", "Write the 7 times table (1 to 5) to `seven.txt` as lines like `1 x 7 = 7`, using print with `file=`. Then print `Done`:\n\n```\nDone\n```",
             requirements=["Use print(..., file=f)."], constraints=FILE, starter="",
             solution='f = open("seven.txt", "w", encoding="utf-8")\nfor n in range(1, 6):\n    print(f"{n} x 7 = {n * 7}", file=f)\nf.close()\nprint("Done")', out="Done",
             tests=[wrote("seven.txt", "1 x 7 = 7\n2 x 7 = 14\n3 x 7 = 21\n4 x 7 = 28\n5 x 7 = 35\n"), T("print file", "'file=' in _SOURCE", True, hidden=True)], hints=["print(..., file=f)", "range(1, 6)"]),
        task("easy", "writelines", "Use `writelines()` to save LINES to `poem.txt` (add the newlines with a list comprehension). Print the file back:\n\n```\nThe sun rose\nThe birds sang\n```",
             requirements=["Use writelines()."], constraints=FILE, starter='LINES = ["The sun rose", "The birds sang"]\n',
             solution='LINES = ["The sun rose", "The birds sang"]\nf = open("poem.txt", "w", encoding="utf-8")\nf.writelines([line + "\\n" for line in LINES])\nf.close()\nf = open("poem.txt", encoding="utf-8")\nprint(f.read(), end="")\nf.close()', out="The sun rose\nThe birds sang",
             tests=[wrote("poem.txt", "The sun rose\nThe birds sang\n"), T("writelines", "_calls('writelines') >= 1", True, hidden=True)], hints=["[line + \"\\n\" for line in LINES]", "f.writelines(...)"]),
        task("intermediate", "Save the scores", "Write SCORES to `scores.txt` as `name score` lines, highest first. Print the file back:\n\n```\nCy 91\nAna 82\nBen 67\n```",
             requirements=["Sort by score, highest first."], constraints=FILE, starter='SCORES = {"Ana": 82, "Ben": 67, "Cy": 91}\n',
             solution='SCORES = {"Ana": 82, "Ben": 67, "Cy": 91}\nf = open("scores.txt", "w", encoding="utf-8")\nfor name in sorted(SCORES, key=lambda n: -SCORES[n]):\n    f.write(f"{name} {SCORES[name]}\\n")\nf.close()\nf = open("scores.txt", encoding="utf-8")\nprint(f.read(), end="")\nf.close()', out="Cy 91\nAna 82\nBen 67",
             tests=[wrote("scores.txt", "Cy 91\nAna 82\nBen 67\n")], hints=["sorted(SCORES, key=lambda n: -SCORES[n])", "f\"{name} {SCORES[name]}\\n\""]),
        task("intermediate", "Ask and save", "Ask for three names and save them to `team.txt`, one per line. Then print `Team saved: N names`:\n\n```\nName 1: Ana\nName 2: Ben\nName 3: Cy\nTeam saved: 3 names\n```",
             requirements=["Write each name as it's typed."], constraints=FILE + INP, stdin="Ana\nBen\nCy\n", starter="",
             solution='f = open("team.txt", "w", encoding="utf-8")\nfor i in range(1, 4):\n    name = input(f"Name {i}: ")\n    f.write(name + "\\n")\nf.close()\nprint("Team saved: 3 names")', out="Name 1: Ana\nName 2: Ben\nName 3: Cy\nTeam saved: 3 names", sample_lines=2,
             tests=[wrote("team.txt", "Ana\nBen\nCy\n"), T("other", "(run_program('Xi\\nYo\\nZed\\n'), _file('team.txt'))[1]", "Xi\nYo\nZed\n", hidden=True)], hints=["Open the file before the loop.", "f\"Name {i}: \""]),
        task("intermediate", "Copy and number", "Read `raw.txt` and write each line to `numbered.txt` with its number in front (`1: ...`). Print how many lines were copied:\n\n```\nCopied 3 lines\n```",
             requirements=["Read one file, write another."], constraints=FILE, starter=mk("raw.txt", "first line\nsecond line\nthird line\n"),
             solution=mk("raw.txt", "first line\nsecond line\nthird line\n") + 'src = open("raw.txt", encoding="utf-8")\ndst = open("numbered.txt", "w", encoding="utf-8")\ncount = 0\nfor n, line in enumerate(src, start=1):\n    dst.write(f"{n}: {line}")\n    count += 1\nsrc.close()\ndst.close()\nprint("Copied", count, "lines")', out="Copied 3 lines",
             tests=[wrote("numbered.txt", "1: first line\n2: second line\n3: third line\n")], hints=["Open two files: one to read, one to write.", "The line already has its newline."]),
        task("intermediate", "Receipt file", "Write a receipt for ORDER to `receipt.txt`: one `ITEM x QTY = £COST` line per item (2 decimals), then `TOTAL £T`. Print the total:\n\n```\nTotal: £6.25\n```",
             requirements=["Use print(..., file=f) or write()."], constraints=FILE, starter='ORDER = [("tea", 2, 1.50), ("cake", 1, 3.25)]\n',
             solution='ORDER = [("tea", 2, 1.50), ("cake", 1, 3.25)]\ntotal = 0\nf = open("receipt.txt", "w", encoding="utf-8")\nfor item, qty, price in ORDER:\n    cost = qty * price\n    total += cost\n    print(f"{item} x {qty} = £{cost:.2f}", file=f)\nprint(f"TOTAL £{total:.2f}", file=f)\nf.close()\nprint(f"Total: £{total:.2f}")', out="Total: £6.25",
             tests=[wrote("receipt.txt", "tea x 2 = £3.00\ncake x 1 = £3.25\nTOTAL £6.25\n")], hints=["Keep a running total.", "print(..., file=f) adds the newline."]),
        task("intermediate", "Upper-case copy", "Write `shout(src, dst)` that copies a file in capital letters and returns how many characters it wrote. Copy `quiet.txt` to `loud.txt`:\n\n```\nWrote 20 characters\n```",
             requirements=["Return the count from write()."], constraints=FILE, starter=mk("quiet.txt", "speak up\nplease!!\n\n "),
             solution=mk("quiet.txt", "speak up\nplease!!\n\n ") + 'def shout(src, dst):\n    f = open(src, encoding="utf-8")\n    text = f.read()\n    f.close()\n    f = open(dst, "w", encoding="utf-8")\n    n = f.write(text.upper())\n    f.close()\n    return n\n\nprint("Wrote", shout("quiet.txt", "loud.txt"), "characters")', out="Wrote 20 characters",
             tests=[wrote("loud.txt", "SPEAK UP\nPLEASE!!\n\n "), T("returns", "shout('quiet.txt', 'q2.txt')", 20, hidden=True)], hints=["Read all the text, then write text.upper().", "write() returns the count."]),
        task("advanced", "Grade report", "Read `marks.txt` (`name mark` lines) and write `report.txt` with `NAME: MARK (GRADE)` lines (A 70+, B 60+, C 50+, F) and a last line `Average: A` (1 decimal). Print `Report written for N students`:\n\n```\nReport written for 4 students\n```",
             requirements=["Read one file, write the report."], constraints=FILE, starter=mk("marks.txt", "Ana 82\nBen 67\nCy 45\nDee 58\n"),
             solution=mk("marks.txt", "Ana 82\nBen 67\nCy 45\nDee 58\n") + 'def grade(mark):\n    if mark >= 70:\n        return "A"\n    if mark >= 60:\n        return "B"\n    if mark >= 50:\n        return "C"\n    return "F"\n\nmarks = []\nsrc = open("marks.txt", encoding="utf-8")\nout = open("report.txt", "w", encoding="utf-8")\nfor line in src:\n    name, mark = line.split()\n    mark = int(mark)\n    marks.append(mark)\n    out.write(f"{name}: {mark} ({grade(mark)})\\n")\nout.write(f"Average: {sum(marks) / len(marks):.1f}\\n")\nsrc.close()\nout.close()\nprint("Report written for", len(marks), "students")',
             out="Report written for 4 students", tests=[wrote("report.txt", "Ana: 82 (A)\nBen: 67 (B)\nCy: 45 (F)\nDee: 58 (C)\nAverage: 63.0\n")], hints=["Write each line as you read it.", "Write the average after the loop."]),
        task("advanced", "Split into two files", "Read `numbers.txt` and write the even numbers to `even.txt` and the odd ones to `odd.txt`, one per line. Print the counts:\n\n```\nEven: 3, odd: 4\n```",
             requirements=["Three files open at once."], constraints=FILE, starter=mk("numbers.txt", "3\n8\n5\n12\n7\n1\n4\n"),
             solution=mk("numbers.txt", "3\n8\n5\n12\n7\n1\n4\n") + 'src = open("numbers.txt", encoding="utf-8")\neven = open("even.txt", "w", encoding="utf-8")\nodd = open("odd.txt", "w", encoding="utf-8")\ne = o = 0\nfor line in src:\n    n = int(line)\n    if n % 2 == 0:\n        even.write(f"{n}\\n")\n        e += 1\n    else:\n        odd.write(f"{n}\\n")\n        o += 1\nsrc.close()\neven.close()\nodd.close()\nprint(f"Even: {e}, odd: {o}")',
             out="Even: 3, odd: 4", tests=[wrote("even.txt", "8\n12\n4\n"), wrote("odd.txt", "3\n5\n7\n1\n")], hints=["Open both output files before the loop.", "Close all three at the end."]),
        task("advanced", "Save without overwriting", "Write `save_new(name, text)` that writes the text to a new file using mode `\"x\"`, returning `saved` or `NAME already exists` (FileExistsError). Try saving `story.txt` twice:\n\n```\nsaved\nstory.txt already exists\n```",
             requirements=["Use mode \"x\"."], constraints=FILE, starter='# Setup: start with no story.txt\nimport os\nif os.path.exists("story.txt"):\n    os.remove("story.txt")\n\n',
             solution='# Setup: start with no story.txt\nimport os\nif os.path.exists("story.txt"):\n    os.remove("story.txt")\n\ndef save_new(name, text):\n    try:\n        f = open(name, "x", encoding="utf-8")\n    except FileExistsError:\n        return f"{name} already exists"\n    f.write(text)\n    f.close()\n    return "saved"\n\nprint(save_new("story.txt", "Once upon a time\\n"))\nprint(save_new("story.txt", "Something else\\n"))',
             out="saved\nstory.txt already exists", tests=[wrote("story.txt", "Once upon a time\n")], hints=["open(name, \"x\", ...) fails if the file exists.", "except FileExistsError:"]),
        task("debugging", "Fix: TypeError", "write() can't take a number. Fix the write line:\n\n```\nSaved\n```",
             requirements=["Keep the newline."], constraints=FILE, starter='count = 17\nf = open("count.txt", "w", encoding="utf-8")\nf.write(count + "\\n")\nf.close()\nprint("Saved")\n',
             solution='count = 17\nf = open("count.txt", "w", encoding="utf-8")\nf.write(str(count) + "\\n")\nf.close()\nprint("Saved")', out="Saved", tests=[wrote("count.txt", "17\n")], hints=["You can't add a number and a string.", "str(count)"]),
        task("debugging", "Fix: one long line", "All the names end up on one line in the file. Fix it:\n\n```\nAna\nBen\nCy\n```",
             requirements=["Keep write()."], constraints=FILE, starter='NAMES = ["Ana", "Ben", "Cy"]\nf = open("names.txt", "w", encoding="utf-8")\nfor name in NAMES:\n    f.write(name)\nf.close()\nf = open("names.txt", encoding="utf-8")\nprint(f.read())\nf.close()\n',
             solution='NAMES = ["Ana", "Ben", "Cy"]\nf = open("names.txt", "w", encoding="utf-8")\nfor name in NAMES:\n    f.write(name + "\\n")\nf.close()\nf = open("names.txt", encoding="utf-8")\nprint(f.read(), end="")\nf.close()', out="Ana\nBen\nCy",
             tests=[wrote("names.txt", "Ana\nBen\nCy\n")], hints=["write() adds no newline.", "Then print with end=\"\" to avoid a blank line at the end."]),
        task("real-world", "Certificate maker", "Ask for a student's name and course, and write `certificate.txt`: a line of 30 `*`, `Certificate of Achievement` centred in 30, a blank line, `Awarded to NAME` centred, `for completing COURSE` centred, and the stars again. Print the file:\n\n```\nName: Ana Lopez\nCourse: Python Basics\n******************************\n  Certificate of Achievement\n\n     Awarded to Ana Lopez\n for completing Python Basics\n******************************\n```",
             requirements=["Use center(30) and rstrip the centred lines."], constraints=FILE + INP, stdin="Ana Lopez\nPython Basics\n", starter="",
             solution='name = input("Name: ")\ncourse = input("Course: ")\nlines = ["*" * 30, "Certificate of Achievement".center(30).rstrip(), "", f"Awarded to {name}".center(30).rstrip(), f"for completing {course}".center(30).rstrip(), "*" * 30]\nf = open("certificate.txt", "w", encoding="utf-8")\nfor line in lines:\n    f.write(line + "\\n")\nf.close()\nf = open("certificate.txt", encoding="utf-8")\nprint(f.read(), end="")\nf.close()',
             out="Name: Ana Lopez\nCourse: Python Basics\n******************************\n  Certificate of Achievement\n\n     Awarded to Ana Lopez\n for completing Python Basics\n******************************", sample_lines=2,
             tests=[T("file", "_file('certificate.txt').split(chr(10))[3]", "     Awarded to Ana Lopez", hidden=True), T("other", "run_program('Bo\\nArt\\n').split(chr(10))[5]", "        Awarded to Bo", hidden=True)],
             hints=["\"text\".center(30) pads both sides.", "rstrip() removes the spaces on the right."]),
    ],
    challenge=challenge("Intermediate", "Squares file",
        "Write `squares.txt` with lines `N squared is S` for 1 to 5, then read it back and print the sum of the squares from the file:\n\n```\nSum: 55\n```",
        requirements=["Read the numbers back from the file."], constraints=FILE, starter="",
        solution='f = open("squares.txt", "w", encoding="utf-8")\nfor n in range(1, 6):\n    f.write(f"{n} squared is {n * n}\\n")\nf.close()\ntotal = 0\nf = open("squares.txt", encoding="utf-8")\nfor line in f:\n    total += int(line.split()[-1])\nf.close()\nprint("Sum:", total)',
        out="Sum: 55", tests=[wrote("squares.txt", "1 squared is 1\n2 squared is 4\n3 squared is 9\n4 squared is 16\n5 squared is 25\n")],
        hints=["Write first, close, then read.", "line.split()[-1] is the last word."]),
)

L4 = lesson(
    title="Appending files",
    minutes=30,
    objectives=[
        "Open a file in append mode.",
        "Add lines to the end without losing what's there.",
        "Choose between write and append.",
        "Keep a log that grows over time.",
        "Add a header only when a file is new.",
    ],
    intro=P("""
        A diary, a game log, a list of sign-ups: some files should **grow**. Each run adds a little more, and nothing is ever lost.

        Write mode would wipe them every time. **Append mode** adds to the end instead.
    """),
    definition=P("""
        Mode `"a"` opens a file for **appending**: every `write()` goes at the end, after what's already there. If the file doesn't exist, it's created.

        ```
        f = open("log.txt", "a", encoding="utf-8")
        f.write("Game started\\n")
        f.close()
        ```
    """),
    why=P("""
        - **History**: keep every entry, not just the latest.
        - **Safety**: you can't wipe the file by accident.
        - **Simplicity**: no need to read the old contents and write them all back.
    """),
    how=P("""
        1. `open(name, "a", encoding="utf-8")` positions you at the end of the file.
        2. Every write lands after the existing text, even if you try to move.
        3. A missing file is created, just like write mode.
        4. As always, end each line with `\\n` so the next append starts on a new line.
    """),
    syntax=dict(
        code=D('''
            f = open("visits.txt", "w", encoding="utf-8")
            f.write("Monday\\n")
            f.close()

            f = open("visits.txt", "a", encoding="utf-8")
            f.write("Tuesday\\n")
            f.close()

            f = open("visits.txt", encoding="utf-8")
            print(f.read(), end="")
            f.close()
        '''),
        notes=[
            "Start a fresh file.",
            "First line.",
            "Save.",
            "Open in append mode.",
            "This goes after Monday.",
            "Save.",
            "Open to check.",
            "Both lines are there.",
            "Close.",
        ],
    ),
    explanation=[
        dict(heading="Append mode", body=P("""
            ```
            f = open("log.txt", "a", encoding="utf-8")
            ```

            Writes always go to the end. The existing text is never changed or removed.
        """)),
        dict(heading="Adding lines to a log", body=P("""
            ```
            def log(message):
                f = open("log.txt", "a", encoding="utf-8")
                f.write(message + "\\n")
                f.close()
            ```

            Call `log(...)` whenever something happens; the file builds up a history.
        """)),
        dict(heading="Write or append?", body=P("""
            | Mode | Existing text | Use for |
            |---|---|---|
            | `"w"` | deleted | the latest version (a report, a save) |
            | `"a"` | kept | history (a log, a diary, sign-ups) |
        """)),
        dict(heading="Building a file over time", body=P("""
            A common pattern: start fresh once with `"w"`, then append many times:

            ```
            f = open("results.txt", "w", encoding="utf-8")
            f.close()                     # empty file
            for round_score in scores:
                f = open("results.txt", "a", encoding="utf-8")
                f.write(f"{round_score}\\n")
                f.close()
            ```
        """)),
        dict(heading="Appending safely", body=P("""
            - End every line with `\\n`, or the next append joins onto it.
            - To add a header only once, check whether the file is new first (for example, try reading it and catch `FileNotFoundError`).
            - Append mode can't read: open the file again with `"r"` to look at it.
        """)),
    ],
    examples=[
        example("Append keeps the old lines", '''
            f = open("diary.txt", "w", encoding="utf-8")
            f.write("Day 1: started Python\\n")
            f.close()

            f = open("diary.txt", "a", encoding="utf-8")
            f.write("Day 2: learned files\\n")
            f.close()

            f = open("diary.txt", encoding="utf-8")
            print(f.read(), end="")
            f.close()
        ''', "Day 1: started Python\nDay 2: learned files", [
            "A fresh diary.",
            "The first entry.",
            "Save.",
            "Append mode...",
            "...adds the second entry at the end.",
            "Save.",
            "Check...",
            "...both entries are there.",
            "Close.",
        ]),
        example("A log function", '''
            def log(message):
                f = open("events.txt", "a", encoding="utf-8")
                f.write(message + "\\n")
                f.close()

            f = open("events.txt", "w", encoding="utf-8")
            f.close()
            log("start")
            log("level 1 complete")
            log("game over")

            f = open("events.txt", encoding="utf-8")
            print(len(f.readlines()), "events logged")
            f.close()
        ''', "3 events logged", [
            "Add one line to the log.",
            "Open for appending.",
            "Write the message.",
            "Close.",
            "Start with an empty log.",
            "Close it.",
            "Log an event...",
            "...and another...",
            "...and another.",
            "Open to count.",
            "Three lines.",
            "Close.",
        ]),
        example("Append creates a missing file", '''
            f = open("signups.txt", "w", encoding="utf-8")
            f.close()

            for name in ["Ana", "Ben"]:
                f = open("signups.txt", "a", encoding="utf-8")
                f.write(name + "\\n")
                f.close()

            f = open("signups.txt", encoding="utf-8")
            print(f.read().split())
            f.close()
        ''', "['Ana', 'Ben']", [
            "Start empty.",
            "Close.",
            "Each sign-up...",
            "...open for appending...",
            "...add the name...",
            "...close.",
            "Open to check.",
            "Both names, in order.",
            "Close.",
        ]),
        example("Forgetting the newline", '''
            f = open("joined.txt", "w", encoding="utf-8")
            f.write("first")
            f.close()

            f = open("joined.txt", "a", encoding="utf-8")
            f.write("second")
            f.close()

            f = open("joined.txt", encoding="utf-8")
            print(f.read())
            f.close()
        ''', "firstsecond", [
            "A fresh file.",
            "No newline at the end...",
            "Save.",
            "Append...",
            "...joins straight on.",
            "Save.",
            "Check...",
            "...one long line.",
            "Close.",
        ]),
        example("A header only once", '''
            def add_score(name, score):
                try:
                    f = open("table.txt", encoding="utf-8")
                    f.close()
                except FileNotFoundError:
                    f = open("table.txt", "w", encoding="utf-8")
                    f.write("NAME SCORE\\n")
                    f.close()
                f = open("table.txt", "a", encoding="utf-8")
                f.write(f"{name} {score}\\n")
                f.close()

            import os
            if os.path.exists("table.txt"):
                os.remove("table.txt")
            add_score("Ana", 82)
            add_score("Ben", 67)
            f = open("table.txt", encoding="utf-8")
            print(f.read(), end="")
            f.close()
        ''', "NAME SCORE\nAna 82\nBen 67", [
            "Add one row to a table.",
            "Does the file exist yet?",
            "Try opening it to read...",
            "...it does: close it again.",
            "It doesn't...",
            "...so create it...",
            "...with a header line...",
            "...and close.",
            "Now append the row.",
            "The data.",
            "Close.",
            "(Lesson 9 explains os.)",
            "Start with no table, so the example...",
            "...is the same every time.",
            "First row: the header is added.",
            "Second row: no second header.",
            "Check.",
            "One header, two rows.",
            "Close.",
        ]),
    ],
    applications=[
        dict(title="Game logs", body="Record each event as it happens."),
        dict(title="Diaries and journals", body="Add a new entry every day."),
        dict(title="Sign-up sheets", body="Add each new member to the list."),
        dict(title="Sensor readings", body="Append a measurement every minute."),
    ],
    comparison=dict(
        title="Write versus append",
        intro="The same code, two different results.",
        columns=["", "\"w\" twice", "\"a\" twice"],
        rows=[
            ["After writing \"A\\n\" then \"B\\n\" in two opens", "B", "A then B"],
            ["Missing file", "created", "created"],
            ["Risk", "losing old data", "file keeps growing"],
        ],
    ),
    mistakes=[
        mistake("Using \"w\" for a log", '''
            f = open("log.txt", "w", encoding="utf-8")
            f.write("new event\\n")     # all earlier events lost
        ''', '''
            f = open("log.txt", "a", encoding="utf-8")
            f.write("new event\\n")
        ''', "Append keeps the history."),
        mistake("No newline", '''
            f.write("event")
        ''', '''
            f.write("event\\n")
        ''', "Otherwise the next append joins onto this line."),
        mistake("Reading in append mode", '''
            f = open("log.txt", "a", encoding="utf-8")
            print(f.read())      # error: not readable
        ''', '''
            f = open("log.txt", encoding="utf-8")
            print(f.read())
        ''', "Open with \"r\" to read."),
        mistake("Duplicate headers", '''
            f = open("table.txt", "a", encoding="utf-8")
            f.write("NAME SCORE\\n")    # added on every run
        ''', '''
            # write the header only when the file is new
        ''', "Check whether the file exists before adding a header."),
    ],
    best=[
        "Use append for history, write for the latest version.",
        "End every appended line with \\n.",
        "Wrap appending in a small function like log().",
        "Add headers only when the file is new.",
        "Reopen with \"r\" to read what you appended.",
    ],
    summary=[
        "Mode \"a\" adds to the end of a file.",
        "Existing text is never changed.",
        "A missing file is created.",
        "Always finish lines with \\n.",
        "Append mode can't read the file.",
    ],
    quiz=[
        output('''
            f = open("q_a1.txt", "w", encoding="utf-8")
            f.write("A\\n")
            f.close()
            f = open("q_a1.txt", "a", encoding="utf-8")
            f.write("B\\n")
            f.close()
            f = open("q_a1.txt", encoding="utf-8")
            print(f.read().split())
            f.close()
        ''', ["['A', 'B']", "['B']", "['A']"], 0, "Append keeps A and adds B.",
            whys={1: "Append doesn't delete.", 2: "B was appended."}, topic="Append mode"),
        output('''
            for word in ["x", "y", "z"]:
                f = open("q_a2.txt", "w", encoding="utf-8")
                f.write(word)
                f.close()
            f = open("q_a2.txt", encoding="utf-8")
            print(f.read())
            f.close()
        ''', ["z", "xyz", "x"], 0, "Each \"w\" open empties the file first.",
            whys={1: "That would need \"a\".", 2: "Later writes replaced it."}, topic="Write or append?"),
        output('''
            f = open("q_a3.txt", "w", encoding="utf-8")
            f.close()
            for word in ["x", "y", "z"]:
                f = open("q_a3.txt", "a", encoding="utf-8")
                f.write(word)
                f.close()
            f = open("q_a3.txt", encoding="utf-8")
            print(f.read())
            f.close()
        ''', ["xyz", "z", "x\ny\nz"], 0, "Each append adds to the end, with no newlines.",
            whys={1: "Append keeps earlier text.", 2: "No \\n was written."}, topic="Appending safely"),
        output('''
            f = open("q_a4.txt", "w", encoding="utf-8")
            f.write("1\\n2\\n")
            f.close()
            f = open("q_a4.txt", "a", encoding="utf-8")
            f.write("3\\n")
            f.close()
            f = open("q_a4.txt", encoding="utf-8")
            print(len(f.readlines()))
            f.close()
        ''', ["3", "1", "2"], 0, "Two lines plus one appended.",
            whys={1: "Append keeps the first two.", 2: "One more was added."}, topic="Building a file over time"),
        choice("Which mode suits a diary you add to every day?", ['"a"', '"w"', '"r"', '"x"'], 0,
               "Append keeps every entry.", whys={1: "That deletes old entries.", 2: "That only reads.", 3: "That fails once the file exists."}, topic="Write or append?"),
        choice("What does append mode do if the file doesn't exist?", ["Creates it", "Raises FileNotFoundError", "Does nothing", "Asks the user"], 0,
               "Like write mode, it creates the file.", whys={1: "Only read mode does that.", 2: "It creates the file.", 3: "It never asks."}, topic="Append mode"),
        error('''
            f = open("q_a5.txt", "a", encoding="utf-8")
            f.write("entry\\n")
            print(f.read())
            f.close()
        ''', 2, "A file opened for appending can't be read.", raises="io.UnsupportedOperation", topic="Appending safely"),
        blanks("Complete the code so the log ends with `start` and `stop` on separate lines.", '''
            f = open("q_a6.txt", "w", encoding="utf-8")
            f.close()
            for event in ["start", "stop"]:
                f = open("q_a6.txt", ___, encoding="utf-8")
                f.write(event + ___)
                f.close()
            f = open("q_a6.txt", encoding="utf-8")
            print(f.read(), end="")
            f.close()
        ''', ['"a"', '"\\n"', '"w"', '" "'], ['"a"', '"\\n"'], "Append each event with a newline.", expect="start\nstop", topic="Adding lines to a log"),
        match([['"w"', "Keeps only the newest text"], ['"a"', "Keeps every line ever written"], ['"r"', "Only looks at the file"], ['"x"', "Refuses to touch an existing file"]],
              prompt="Match each mode to its effect.", topic="Write or append?"),
        arrange("Arrange the lines so the program prints `2 lines`.", ['f = open("q_a7.txt", "w", encoding="utf-8")', 'f.write("one\\n")', "f.close()", 'f = open("q_a7.txt", "a", encoding="utf-8")', 'f.write("two\\n")', "f.close()", 'f = open("q_a7.txt", encoding="utf-8")', 'print(len(f.readlines()), "lines")', "f.close()"],
                "Write, append, then count.", expect="2 lines", topic="Building a file over time"),
        write("Write `log(message)` that appends the message and a newline to `q_log.txt`. Empty the file first, log `a` and `b`, then print the file's lines as a list (split()).", "['a', 'b']", '''
            def log(message):
                f = open("q_log.txt", "a", encoding="utf-8")
                f.write(message + "\\n")
                f.close()

            f = open("q_log.txt", "w", encoding="utf-8")
            f.close()
            log("a")
            log("b")
            f = open("q_log.txt", encoding="utf-8")
            print(f.read().split())
            f.close()
        ''', "Open with \"a\" inside log().", topic="Adding lines to a log"),
    ],
    tasks=[
        task("easy", "Add a line", "`diary.txt` already has one entry. Append `Day 2: sunny` and print the whole file:\n\n```\nDay 1: rainy\nDay 2: sunny\n```",
             requirements=["Use append mode."], constraints=FILE, starter=mk("diary.txt", "Day 1: rainy\n"),
             solution=mk("diary.txt", "Day 1: rainy\n") + 'f = open("diary.txt", "a", encoding="utf-8")\nf.write("Day 2: sunny\\n")\nf.close()\nf = open("diary.txt", encoding="utf-8")\nprint(f.read(), end="")\nf.close()', out="Day 1: rainy\nDay 2: sunny",
             tests=[wrote("diary.txt", "Day 1: rainy\nDay 2: sunny\n"), T("append", "'\"a\"' in _SOURCE", True, hidden=True)], hints=["open(\"diary.txt\", \"a\", encoding=\"utf-8\")", "Remember the newline."]),
        task("easy", "Append in a loop", "`list.txt` starts with `bread`. Append each item in MORE, then print how many lines the file has:\n\n```\nLines: 4\n```",
             requirements=["Append each item."], constraints=FILE, starter=mk("list.txt", "bread\n") + 'MORE = ["milk", "eggs", "jam"]\n',
             solution=mk("list.txt", "bread\n") + 'MORE = ["milk", "eggs", "jam"]\nf = open("list.txt", "a", encoding="utf-8")\nfor item in MORE:\n    f.write(item + "\\n")\nf.close()\nf = open("list.txt", encoding="utf-8")\nprint("Lines:", len(f.readlines()))\nf.close()', out="Lines: 4",
             tests=[wrote("list.txt", "bread\nmilk\neggs\njam\n")], hints=["One append-mode open is enough.", "Count with readlines()."]),
        task("easy", "Log function", "Write `log(message)` that appends a line to `app.log`. The setup empties the file. Log `start` and `stop`, then print the file:\n\n```\nstart\nstop\n```",
             requirements=["Open in append mode inside log()."], constraints=FILE, starter=mk("app.log", ""),
             solution=mk("app.log", "") + 'def log(message):\n    f = open("app.log", "a", encoding="utf-8")\n    f.write(message + "\\n")\n    f.close()\n\nlog("start")\nlog("stop")\nf = open("app.log", encoding="utf-8")\nprint(f.read(), end="")\nf.close()', out="start\nstop",
             tests=[T("log", "(log('extra'), _file('app.log'))[1]", "start\nstop\nextra\n", hidden=True)], hints=["def log(message):", "Open, write, close inside the function."]),
        task("easy", "Numbered entries", "Append `Entry N: TEXT` lines to `journal.txt` (it starts empty) for each item in ENTRIES. Print the file:\n\n```\nEntry 1: woke up\nEntry 2: had breakfast\nEntry 3: went to school\n```",
             requirements=["Append each entry."], constraints=FILE, starter=mk("journal.txt", "") + 'ENTRIES = ["woke up", "had breakfast", "went to school"]\n',
             solution=mk("journal.txt", "") + 'ENTRIES = ["woke up", "had breakfast", "went to school"]\nfor n, text in enumerate(ENTRIES, start=1):\n    f = open("journal.txt", "a", encoding="utf-8")\n    f.write(f"Entry {n}: {text}\\n")\n    f.close()\nf = open("journal.txt", encoding="utf-8")\nprint(f.read(), end="")\nf.close()', out="Entry 1: woke up\nEntry 2: had breakfast\nEntry 3: went to school",
             tests=[wrote("journal.txt", "Entry 1: woke up\nEntry 2: had breakfast\nEntry 3: went to school\n")], hints=["enumerate(ENTRIES, start=1)", "Append mode."]),
        task("easy", "Write or append?", "Write `save(name, text, keep)` that appends when keep is True, and overwrites otherwise. Use it as shown and print the file:\n\n```\nthree\nfour\n```",
             requirements=["Choose the mode from keep."], constraints=FILE, starter="",
             solution='def save(name, text, keep):\n    mode = "a" if keep else "w"\n    f = open(name, mode, encoding="utf-8")\n    f.write(text + "\\n")\n    f.close()\n\nsave("notes.txt", "one", False)\nsave("notes.txt", "two", True)\nsave("notes.txt", "three", False)\nsave("notes.txt", "four", True)\nf = open("notes.txt", encoding="utf-8")\nprint(f.read(), end="")\nf.close()', out="three\nfour",
             tests=[wrote("notes.txt", "three\nfour\n")], hints=["mode = \"a\" if keep else \"w\"", "Write the text with a newline."]),
        task("intermediate", "Sign-up sheet", "Read names until `done` and append each to `signups.txt` (the setup starts it with a header). Then print how many people have signed up (lines minus the header):\n\n```\nName: Ana\nName: Ben\nName: done\nSigned up: 2\n```",
             requirements=["Append each name as it's typed."], constraints=FILE + INP, stdin="Ana\nBen\ndone\n", starter=mk("signups.txt", "SIGN-UPS\n"),
             solution=mk("signups.txt", "SIGN-UPS\n") + 'while True:\n    name = input("Name: ")\n    if name == "done":\n        break\n    f = open("signups.txt", "a", encoding="utf-8")\n    f.write(name + "\\n")\n    f.close()\nf = open("signups.txt", encoding="utf-8")\nprint("Signed up:", len(f.readlines()) - 1)\nf.close()',
             out="Name: Ana\nName: Ben\nName: done\nSigned up: 2", sample_lines=2,
             tests=[wrote("signups.txt", "SIGN-UPS\nAna\nBen\n"), T("three", "run_program('a\\nb\\nc\\ndone\\n').split(chr(10))[-1]", "Signed up: 3", hidden=True)], hints=["Append inside the loop.", "Subtract 1 for the header."]),
        task("intermediate", "Score history", "Append this game's score to `history.txt` (it already holds earlier scores), then print the best score and the number of games:\n\n```\nScore: 75\nGames: 4\nBest: 90\n```",
             requirements=["Append, then read everything back."], constraints=FILE + INP, stdin="75\n", starter=mk("history.txt", "60\n90\n45\n"),
             solution=mk("history.txt", "60\n90\n45\n") + 'score = int(input("Score: "))\nf = open("history.txt", "a", encoding="utf-8")\nf.write(f"{score}\\n")\nf.close()\nscores = []\nf = open("history.txt", encoding="utf-8")\nfor line in f:\n    scores.append(int(line))\nf.close()\nprint("Games:", len(scores))\nprint("Best:", max(scores))',
             out="Score: 75\nGames: 4\nBest: 90", sample_lines=2, tests=[wrote("history.txt", "60\n90\n45\n75\n"), T("new best", "run_program('99\\n').split(chr(10))[-1]", "Best: 99", hidden=True)], hints=["Append first.", "Then read every score back."]),
        task("intermediate", "Timestamped log", "Write `log(time, message)` that appends `[TIME] MESSAGE`. The setup empties `events.log`. Log the EVENTS, then print only the lines containing `ERROR`:\n\n```\n[09:05] ERROR disk full\n[09:20] ERROR no network\n```",
             requirements=["Append with log(), then read the file."], constraints=FILE,
             starter=mk("events.log", "") + 'EVENTS = [("09:00", "start"), ("09:05", "ERROR disk full"), ("09:10", "saved"), ("09:20", "ERROR no network")]\n',
             solution=mk("events.log", "") + 'EVENTS = [("09:00", "start"), ("09:05", "ERROR disk full"), ("09:10", "saved"), ("09:20", "ERROR no network")]\n\ndef log(time, message):\n    f = open("events.log", "a", encoding="utf-8")\n    f.write(f"[{time}] {message}\\n")\n    f.close()\n\nfor time, message in EVENTS:\n    log(time, message)\nf = open("events.log", encoding="utf-8")\nfor line in f:\n    if "ERROR" in line:\n        print(line.strip())\nf.close()',
             out="[09:05] ERROR disk full\n[09:20] ERROR no network", tests=[wrote("events.log", "[09:00] start\n[09:05] ERROR disk full\n[09:10] saved\n[09:20] ERROR no network\n")], hints=["f\"[{time}] {message}\\n\"", "Read back and filter."]),
        task("intermediate", "Header once", "Write `add_row(name, score)` that creates `table.txt` with a `NAME SCORE` header if it doesn't exist yet, then appends the row. The setup deletes any old table. Add two rows and print the file:\n\n```\nNAME SCORE\nAna 82\nBen 67\n```",
             requirements=["Catch FileNotFoundError to detect a new file."], constraints=FILE,
             starter='# Setup: start without a table\nimport os\nif os.path.exists("table.txt"):\n    os.remove("table.txt")\n\n',
             solution='# Setup: start without a table\nimport os\nif os.path.exists("table.txt"):\n    os.remove("table.txt")\n\ndef add_row(name, score):\n    try:\n        f = open("table.txt", encoding="utf-8")\n        f.close()\n    except FileNotFoundError:\n        f = open("table.txt", "w", encoding="utf-8")\n        f.write("NAME SCORE\\n")\n        f.close()\n    f = open("table.txt", "a", encoding="utf-8")\n    f.write(f"{name} {score}\\n")\n    f.close()\n\nadd_row("Ana", 82)\nadd_row("Ben", 67)\nf = open("table.txt", encoding="utf-8")\nprint(f.read(), end="")\nf.close()',
             out="NAME SCORE\nAna 82\nBen 67", tests=[T("third row", "(add_row('Cy', 91), _file('table.txt'))[1]", "NAME SCORE\nAna 82\nBen 67\nCy 91\n", hidden=True)], hints=["Try opening for reading to see if it exists.", "Write the header only in the except block."]),
        task("intermediate", "Merge files", "Append the lines of `new.txt` to `all.txt`, skipping any name that's already in `all.txt`. Print the final list:\n\n```\nAna\nBen\nCy\nDee\n```",
             requirements=["Read both, append the missing names."], constraints=FILE, starter=mk("all.txt", "Ana\nBen\n") + mk("new.txt", "Ben\nCy\nDee\nAna\n"),
             solution=mk("all.txt", "Ana\nBen\n") + mk("new.txt", "Ben\nCy\nDee\nAna\n") + 'f = open("all.txt", encoding="utf-8")\nknown = [line.strip() for line in f]\nf.close()\nsrc = open("new.txt", encoding="utf-8")\nout = open("all.txt", "a", encoding="utf-8")\nfor line in src:\n    name = line.strip()\n    if name not in known:\n        out.write(name + "\\n")\n        known.append(name)\nsrc.close()\nout.close()\nf = open("all.txt", encoding="utf-8")\nprint(f.read(), end="")\nf.close()',
             out="Ana\nBen\nCy\nDee", tests=[wrote("all.txt", "Ana\nBen\nCy\nDee\n")], hints=["Read all.txt into a list first.", "Append only names not in the list."]),
        task("advanced", "Bank statement", "Read transactions until `done` (`+20` or `-5.50`). Append each valid one to `statement.txt` as `+20.00 balance 120.00` (balance starts at 100), refusing anything that would go below zero (`Refused`) and bad numbers (`Bad amount`). Print the final balance:\n\n```\nAmount: +20\nAmount: -150\nRefused\nAmount: abc\nBad amount\nAmount: -5.50\nAmount: done\nBalance: £114.50\n```",
             requirements=["Append only valid transactions."], constraints=FILE + INP, stdin="+20\n-150\nabc\n-5.50\ndone\n", starter=mk("statement.txt", "START 100.00\n"),
             solution=mk("statement.txt", "START 100.00\n") + 'balance = 100.0\nwhile True:\n    text = input("Amount: ")\n    if text == "done":\n        break\n    try:\n        amount = float(text)\n    except ValueError:\n        print("Bad amount")\n        continue\n    if balance + amount < 0:\n        print("Refused")\n        continue\n    balance += amount\n    f = open("statement.txt", "a", encoding="utf-8")\n    f.write(f"{amount:+.2f} balance {balance:.2f}\\n")\n    f.close()\nprint(f"Balance: £{balance:.2f}")',
             out="Amount: +20\nAmount: -150\nRefused\nAmount: abc\nBad amount\nAmount: -5.50\nAmount: done\nBalance: £114.50", sample_lines=2,
             tests=[wrote("statement.txt", "START 100.00\n+20.00 balance 120.00\n-5.50 balance 114.50\n")], hints=["f\"{amount:+.2f}\" always shows the sign.", "Append only after the checks pass."]),
        task("advanced", "Rotating log", "Write `log(message)` that appends to `small.log`, but if the file already has 3 lines it first starts again with just the new message (write mode). Log the five MESSAGES and print the file:\n\n```\nfour\nfive\n```",
             requirements=["Count the lines before choosing the mode."], constraints=FILE, starter=mk("small.log", "") + 'MESSAGES = ["one", "two", "three", "four", "five"]\n',
             solution=mk("small.log", "") + 'MESSAGES = ["one", "two", "three", "four", "five"]\n\ndef log(message):\n    f = open("small.log", encoding="utf-8")\n    count = len(f.readlines())\n    f.close()\n    mode = "w" if count >= 3 else "a"\n    f = open("small.log", mode, encoding="utf-8")\n    f.write(message + "\\n")\n    f.close()\n\nfor m in MESSAGES:\n    log(m)\nf = open("small.log", encoding="utf-8")\nprint(f.read(), end="")\nf.close()',
             out="four\nfive", tests=[T("more", "(log('six'), log('seven'), _file('small.log'))[2]", "seven\n", hidden=True)], hints=["Count the lines first.", "Use \"w\" when there are already 3."]),
        task("advanced", "Daily step tracker", "Append today's steps (typed) as `DAY STEPS` to `steps.txt`, where DAY is the next number after the last line's day. Then print the average of all days (whole number) and whether today beat it:\n\n```\nSteps today: 9000\nDay 4 saved\nAverage: 7250\nAbove average!\n```",
             requirements=["Work out the next day from the file."], constraints=FILE + INP, stdin="9000\n", starter=mk("steps.txt", "1 6000\n2 8000\n3 6000\n"),
             solution=mk("steps.txt", "1 6000\n2 8000\n3 6000\n") + 'steps = int(input("Steps today: "))\nf = open("steps.txt", encoding="utf-8")\nlines = f.readlines()\nf.close()\nday = int(lines[-1].split()[0]) + 1 if lines else 1\nf = open("steps.txt", "a", encoding="utf-8")\nf.write(f"{day} {steps}\\n")\nf.close()\nprint(f"Day {day} saved")\nf = open("steps.txt", encoding="utf-8")\nall_steps = [int(line.split()[1]) for line in f]\nf.close()\naverage = round(sum(all_steps) / len(all_steps))\nprint("Average:", average)\nprint("Above average!" if steps > average else "Keep going!")',
             out="Steps today: 9000\nDay 4 saved\nAverage: 7250\nAbove average!", sample_lines=2,
             tests=[wrote("steps.txt", "1 6000\n2 8000\n3 6000\n4 9000\n"), T("low", "run_program('2000\\n').split(chr(10))[-1]", "Keep going!", hidden=True)], hints=["The last line's first word is the latest day.", "Read the file again after appending."]),
        task("debugging", "Fix: history lost", "Every run wipes the earlier visits. Fix the mode so the visit is added:\n\n```\nMonday\nTuesday\n```",
             requirements=["Change only the mode."], constraints=FILE, starter=mk("visits.txt", "Monday\n") + 'f = open("visits.txt", "w", encoding="utf-8")\nf.write("Tuesday\\n")\nf.close()\nf = open("visits.txt", encoding="utf-8")\nprint(f.read(), end="")\nf.close()\n',
             solution=mk("visits.txt", "Monday\n") + 'f = open("visits.txt", "a", encoding="utf-8")\nf.write("Tuesday\\n")\nf.close()\nf = open("visits.txt", encoding="utf-8")\nprint(f.read(), end="")\nf.close()', out="Monday\nTuesday", tests=[wrote("visits.txt", "Monday\nTuesday\n")], hints=["\"w\" empties the file.", "Use \"a\"."]),
        task("debugging", "Fix: joined lines", "The appended items run together on one line. Fix both write calls:\n\n```\napples\npears\nplums\n```",
             requirements=["Keep append mode."], constraints=FILE, starter=mk("fruit.txt", "") + 'for fruit in ["apples", "pears"]:\n    f = open("fruit.txt", "a", encoding="utf-8")\n    f.write(fruit)\n    f.close()\nf = open("fruit.txt", "a", encoding="utf-8")\nf.write("plums")\nf.close()\nf = open("fruit.txt", encoding="utf-8")\nprint(f.read(), end="")\nf.close()\n',
             solution=mk("fruit.txt", "") + 'for fruit in ["apples", "pears"]:\n    f = open("fruit.txt", "a", encoding="utf-8")\n    f.write(fruit + "\\n")\n    f.close()\nf = open("fruit.txt", "a", encoding="utf-8")\nf.write("plums\\n")\nf.close()\nf = open("fruit.txt", encoding="utf-8")\nprint(f.read(), end="")\nf.close()', out="apples\npears\nplums", tests=[wrote("fruit.txt", "apples\npears\nplums\n")], hints=["Each line needs a newline.", "Both writes."]),
        task("real-world", "Homework tracker", "Commands until `quit`: `add SUBJECT TASK` appends `SUBJECT: TASK` to `homework.txt`; `list` prints the tasks numbered (or `Nothing to do`); anything else prints `Unknown command`. The setup starts with an empty file:\n\n```\n> list\nNothing to do\n> add maths page 12\nAdded\n> add art draw a tree\nAdded\n> list\n1. maths: page 12\n2. art: draw a tree\n> jump\nUnknown command\n> quit\n```",
             requirements=["Append with add; read for list."], constraints=FILE + INP, stdin="list\nadd maths page 12\nadd art draw a tree\nlist\njump\nquit\n", starter=mk("homework.txt", ""),
             solution=mk("homework.txt", "") + 'while True:\n    line = input("> ")\n    if line == "quit":\n        break\n    parts = line.split(maxsplit=2)\n    if len(parts) == 3 and parts[0] == "add":\n        f = open("homework.txt", "a", encoding="utf-8")\n        f.write(f"{parts[1]}: {parts[2]}\\n")\n        f.close()\n        print("Added")\n    elif line == "list":\n        f = open("homework.txt", encoding="utf-8")\n        tasks = [t.strip() for t in f]\n        f.close()\n        if not tasks:\n            print("Nothing to do")\n        for n, t in enumerate(tasks, start=1):\n            print(f"{n}. {t}")\n    else:\n        print("Unknown command")',
             out="> list\nNothing to do\n> add maths page 12\nAdded\n> add art draw a tree\nAdded\n> list\n1. maths: page 12\n2. art: draw a tree\n> jump\nUnknown command\n> quit", sample_lines=2,
             tests=[wrote("homework.txt", "maths: page 12\nart: draw a tree\n"), T("short add", "run_program('add maths\\nquit\\n').split(chr(10))[1]", "Unknown command", hidden=True)], hints=["split(maxsplit=2) keeps the task's spaces together.", "Open in \"a\" for add and \"r\" for list."]),
    ],
    challenge=challenge("Intermediate", "Visitor counter",
        "`count.txt` holds a number. Read it, add 1, and save it back (write mode). Then append `Visitor N` to `visitors.txt` and print `You are visitor N`:\n\n```\nYou are visitor 42\n```",
        requirements=["Read, update and write the counter; append the visitor."], constraints=FILE, starter=mk("count.txt", "41\n") + mk("visitors.txt", "Visitor 41\n"),
        solution=mk("count.txt", "41\n") + mk("visitors.txt", "Visitor 41\n") + 'f = open("count.txt", encoding="utf-8")\nn = int(f.read()) + 1\nf.close()\nf = open("count.txt", "w", encoding="utf-8")\nf.write(f"{n}\\n")\nf.close()\nf = open("visitors.txt", "a", encoding="utf-8")\nf.write(f"Visitor {n}\\n")\nf.close()\nprint("You are visitor", n)',
        out="You are visitor 42", tests=[wrote("count.txt", "42\n"), wrote("visitors.txt", "Visitor 41\nVisitor 42\n")],
        hints=["The counter is replaced: \"w\".", "The list grows: \"a\"."]),
)

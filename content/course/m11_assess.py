"""Module 11 assessments: the exam pool, the practical programming test and the module project.

Each exam attempt draws EXAM_SIZE questions from EXAM, spread across the
lessons; `lesson` says which lesson a question tests (for weak-topic reports)."""
from lib import *
from m11_l1_2 import mk
from m11_l9 import folder

EXAM_SIZE = 20

def q(lesson, question):
    question["lesson"] = lesson
    return question

EXAM = [
    # ---- Lesson 1: Opening files
    q(1, choice("Which mode opens a file only for reading?", ['"r"', '"w"', '"a"', '"x"'], 0,
        "\"r\" is read mode, and the default.", whys={1: "That writes (and empties the file).", 2: "That appends.", 3: "That creates a new file."}, topic="File modes")),
    q(1, error('''
        print("Opening the file...")
        f = open("never_made_x1.txt", encoding="utf-8")
        print(f.read())
    ''', 1, "Read mode needs the file to exist.", raises="FileNotFoundError", topic="When a file can't be opened")),
    q(1, choice("Why pass `encoding=\"utf-8\"` to open()?", ["So letters like é and emoji are read and written the same on every computer", "To make the file smaller", "To open it faster", "Because open() fails without it"], 0,
        "UTF-8 makes text files behave the same everywhere.", whys={1: "It's about which characters can be stored.", 2: "Speed isn't the reason.", 3: "open() works without it, but the default can vary."}, topic="Text encoding")),
    q(1, output('''
        f = open("x_open.txt", "w", encoding="utf-8")
        print(f.name, f.mode)
        f.close()
    ''', ["x_open.txt w", "x_open.txt r", "w x_open.txt"], 0, "The file object remembers its name and mode.",
        whys={1: "It was opened with \"w\".", 2: "name comes first in the print."}, topic="The open() function")),
    q(1, choice('Where does `open("data/scores.txt")` look for the file?', ["In a data folder inside the folder the program runs in", "In the computer's root folder", "Only next to the Python program", "On the internet"], 0,
        "A relative path starts from the current folder.", whys={1: "That needs a path starting with /.", 2: "It's relative to where the program runs.", 3: "open() works with files on disk."}, topic="File paths")),
    # ---- Lesson 2: Reading files
    q(2, output('''
        f = open("x_r1.txt", "w", encoding="utf-8")
        f.write("one\\ntwo\\nthree\\n")
        f.close()
        f = open("x_r1.txt", encoding="utf-8")
        print(f.readline().strip(), len(f.readlines()))
        f.close()
    ''', ["one 2", "one 3", "one\n2"], 0, "readline() takes one line; readlines() gets the other two.",
        whys={1: "The first line was already read.", 2: "print puts a space between the values."}, topic="readline()")),
    q(2, output('''
        f = open("x_r2.txt", "w", encoding="utf-8")
        f.write("a\\nb\\n")
        f.close()
        f = open("x_r2.txt", encoding="utf-8")
        print(repr(f.read()))
        f.close()
    ''', ["'a\\nb\\n'", "'ab'", "['a', 'b']"], 0, "read() returns everything, newlines included.",
        whys={1: "The newlines are kept.", 2: "That would be a list."}, topic="read()")),
    q(2, blanks("Complete the code so it prints the lines without blank gaps.", '''
        f = open("x_r3.txt", "w", encoding="utf-8")
        f.write("red\\nblue\\n")
        f.close()
        f = open("x_r3.txt", encoding="utf-8")
        ___ line in f:
            print(line.___())
        f.close()
    ''', ["for", "strip", "while", "split"], ["for", "strip"], "Loop over the file and strip each line.", expect="red\nblue", topic="Looping over a file")),
    q(2, output('''
        f = open("x_r4.txt", "w", encoding="utf-8")
        f.write("  hi  \\n")
        f.close()
        f = open("x_r4.txt", encoding="utf-8")
        print(len(f.readline().strip()))
        f.close()
    ''', ["2", "7", "6"], 0, "strip() removes the spaces and the newline.",
        whys={1: "strip() removed 5 characters.", 2: "The spaces go too."}, topic="Cleaning lines")),
    q(2, choice("What does `readlines()` return?", ["A list of lines, each ending with \\n", "One string with every line", "The first line only", "The number of lines"], 0,
        "One list item per line.", whys={1: "That's read().", 2: "That's readline().", 3: "Use len() for that."}, topic="readlines()")),
    # ---- Lesson 3: Writing files
    q(3, output('''
        f = open("x_w1.txt", "w", encoding="utf-8")
        f.write("Hi")
        f.write("There")
        f.close()
        f = open("x_w1.txt", encoding="utf-8")
        print(f.read())
        f.close()
    ''', ["HiThere", "Hi\nThere", "There"], 0, "write() adds no newline.",
        whys={1: "No \\n was written.", 2: "Both writes went into the same open file."}, topic="Newlines")),
    q(3, error('''
        f = open("x_w2.txt", "w", encoding="utf-8")
        level = 4
        f.write(level)
        f.close()
    ''', 2, "write() only accepts strings.", raises="TypeError", topic="write()")),
    q(3, choice("What happens when you open an existing file with mode `\"w\"`?", ["It is emptied straight away", "New text is added at the end", "Python raises an error", "It is opened read-only"], 0,
        "Write mode starts from an empty file.", whys={1: "That's append mode.", 2: "That's \"x\".", 3: "\"w\" is for writing."}, topic="Opening for writing")),
    q(3, output('''
        f = open("x_w3.txt", "w", encoding="utf-8")
        print("Total:", 5, file=f)
        f.close()
        f = open("x_w3.txt", encoding="utf-8")
        print(repr(f.read()))
        f.close()
    ''', ["'Total: 5\\n'", "'Total:5'", "'Total: 5'"], 0, "print adds spaces and a newline, even into a file.",
        whys={1: "print separates values with a space.", 2: "print ends with a newline."}, topic="print() to a file")),
    q(3, match([["write(text)", "One string, no newline added"], ["writelines(list)", "Each string in a list, no newlines added"], ["print(..., file=f)", "A line with a newline"], ['open(name, "w")', "Creates or empties the file"]],
        prompt="Match each tool to what it does.", topic="Writing many lines")),
    # ---- Lesson 4: Appending files
    q(4, output('''
        f = open("x_a1.txt", "w", encoding="utf-8")
        f.write("A\\n")
        f.close()
        f = open("x_a1.txt", "a", encoding="utf-8")
        f.write("B\\n")
        f.close()
        f = open("x_a1.txt", encoding="utf-8")
        print(f.read().split())
        f.close()
    ''', ["['A', 'B']", "['B']", "['A']"], 0, "Append keeps A and adds B.",
        whys={1: "Append doesn't delete.", 2: "B was added."}, topic="Append mode")),
    q(4, choice("Which mode suits a log that should keep every entry?", ['"a"', '"w"', '"r"', '"x"'], 0,
        "Append keeps the history.", whys={1: "That wipes earlier entries.", 2: "That only reads.", 3: "That fails once the file exists."}, topic="Write or append?")),
    q(4, output('''
        f = open("x_a2.txt", "w", encoding="utf-8")
        f.close()
        for word in ["up", "down"]:
            f = open("x_a2.txt", "a", encoding="utf-8")
            f.write(word)
            f.close()
        f = open("x_a2.txt", encoding="utf-8")
        print(f.read())
        f.close()
    ''', ["updown", "down", "up\ndown"], 0, "Each append adds to the end, but no newlines were written.",
        whys={1: "Append keeps \"up\".", 2: "No \\n was written."}, topic="Appending safely")),
    q(4, arrange("Arrange the lines so the program prints `2`.", ['f = open("x_a3.txt", "w", encoding="utf-8")', 'f.write("first\\n")', "f.close()", 'f = open("x_a3.txt", "a", encoding="utf-8")', 'f.write("second\\n")', "f.close()", 'f = open("x_a3.txt", encoding="utf-8")', "print(len(f.readlines()))", "f.close()"],
        "Write, append, then count.", expect="2", topic="Building a file over time")),
    # ---- Lesson 5: Closing files
    q(5, output('''
        f = open("x_c1.txt", "w", encoding="utf-8")
        before = f.closed
        f.close()
        print(before, f.closed)
    ''', ["False True", "True True", "False False"], 0, "Open, then closed.",
        whys={1: "It was open at first.", 2: "close() was called."}, topic="close() and closed")),
    q(5, error('''
        f = open("x_c2.txt", "w", encoding="utf-8")
        f.close()
        f.write("too late")
    ''', 2, "You can't write to a closed file.", raises="ValueError", topic="close() and closed")),
    q(5, choice("Why might text you wrote be missing if you never close the file?", ["It may still be waiting in memory, not yet saved to disk", "Python deletes unclosed files", "Unclosed files are read-only", "It always appears anyway"], 0,
        "close() flushes the buffer to disk.", whys={1: "Nothing is deleted.", 2: "That's not what happens.", 3: "It isn't guaranteed."}, topic="Unsaved data and flush()")),
    q(5, output('''
        def first(name):
            f = open(name, "w", encoding="utf-8")
            try:
                return "returned"
            finally:
                f.close()
                print("closed")

        print(first("x_c3.txt"))
    ''', ["closed\nreturned", "returned\nclosed", "returned"], 0, "finally runs before the function hands back its value.",
        whys={1: "finally runs first.", 2: "finally still runs."}, topic="Closing with try-finally")),
    q(5, choice("Which code might leave a file open?", ['f = open("d.txt")\nn = int(f.read())\nf.close()', 'with open("d.txt") as f:\n    n = int(f.read())', 'f = open("d.txt")\ntry:\n    n = int(f.read())\nfinally:\n    f.close()', "None of them"], 0,
        "If int() fails, the close line is skipped.", whys={1: "with always closes.", 2: "finally always closes.", 3: "The first one can leak."}, topic="Spotting open files")),
    # ---- Lesson 6: with statement
    q(6, output('''
        with open("x_v1.txt", "w", encoding="utf-8") as f:
            inside = f.closed
        print(inside, f.closed)
    ''', ["False True", "True True", "False False"], 0, "Open in the block, closed after it.",
        whys={1: "It's open inside the block.", 2: "with closed it."}, topic="Automatic closing")),
    q(6, output('''
        try:
            with open("x_v2.txt", "w", encoding="utf-8") as f:
                raise ValueError("oops")
        except ValueError:
            print(f.closed)
    ''', ["True", "False", "oops"], 0, "with closes the file even when an error leaves the block.",
        whys={1: "It's closed on the way out.", 2: "f.closed is printed."}, topic="with and errors")),
    q(6, blanks("Complete the code so it prints `ready`.", '''
        ___ open("x_v3.txt", "w", encoding="utf-8") ___ f:
            f.write("ready")
        with open("x_v3.txt", encoding="utf-8") as f:
            print(f.read())
    ''', ["with", "as", "for", "in"], ["with", "as"], "with open(...) as f:", expect="ready", topic="The with statement")),
    q(6, choice("How do you open two files in one with?", ['with open("a.txt") as a, open("b.txt") as b:', 'with open("a.txt", "b.txt") as a, b:', 'with open("a.txt") and open("b.txt"):', "You need two separate with statements"], 0,
        "Separate the parts with a comma.", whys={1: "open() takes one file name.", 2: "Use a comma, not and.", 3: "One with can manage both."}, topic="Several files in one with")),
    q(6, output('''
        def load(name):
            with open(name, encoding="utf-8") as f:
                return f.read().split()

        with open("x_v4.txt", "w", encoding="utf-8") as f:
            f.write("a b c")
        print(len(load("x_v4.txt")))
    ''', ["3", "5", "1"], 0, "Returning from inside with is fine: the file closes on the way out.",
        whys={1: "split() gives three words.", 2: "The words are split."}, topic="with in functions")),
    # ---- Lesson 7: CSV files
    q(7, output('''
        import csv
        with open("x_csv1.csv", "w", encoding="utf-8") as f:
            f.write("name,age\\nAna,12\\n")
        with open("x_csv1.csv", encoding="utf-8", newline="") as f:
            print(list(csv.reader(f))[1])
    ''', ["['Ana', '12']", "['Ana', 12]", "['name', 'age']"], 0, "Rows are lists of strings.",
        whys={1: "CSV values are always strings.", 2: "That's row 0."}, topic="csv.reader")),
    q(7, output('''
        import csv
        with open("x_csv2.csv", "w", encoding="utf-8", newline="") as f:
            csv.writer(f).writerow(["Lee, Sam", 30])
        with open("x_csv2.csv", encoding="utf-8") as f:
            print(f.read().strip())
    ''', ['"Lee, Sam",30', "Lee, Sam,30", "['Lee, Sam', 30]"], 0, "Values containing commas are quoted.",
        whys={1: "The writer adds quotes.", 2: "The file holds text."}, topic="What a CSV file is")),
    q(7, error('''
        import csv
        with open("x_csv3.csv", "w", encoding="utf-8") as f:
            f.write("item,qty\\npen,3\\n")
        with open("x_csv3.csv", encoding="utf-8", newline="") as f:
            total = 0
            for row in csv.reader(f):
                total += int(row[1])
    ''', 6, "The header's \"qty\" isn't a number.", raises="ValueError", topic="Converting values")),
    q(7, output('''
        import csv
        with open("x_csv4.csv", "w", encoding="utf-8") as f:
            f.write("name,city\\nAna,Leeds\\n")
        with open("x_csv4.csv", encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                print(row["city"])
    ''', ["Leeds", "city", "Ana"], 0, "DictReader uses the header as keys.",
        whys={1: "The header isn't a data row.", 2: "That's the name column."}, topic="DictReader and DictWriter")),
    q(7, choice("Which writes one CSV row with two columns?", ['writer.writerow(["Ana", 12])', 'writer.writerow("Ana", 12)', 'writer.writerows(["Ana", 12])', 'writer.write("Ana,12")'], 0,
        "writerow takes one list.", whys={1: "It takes one argument.", 2: "writerows needs a list of rows.", 3: "CSV writers have no write()."}, topic="csv.writer")),
    # ---- Lesson 8: JSON files
    q(8, output('''
        import json
        print(json.dumps({"ok": False, "x": None}))
    ''', ['{"ok": false, "x": null}', "{'ok': False, 'x': None}", '{"ok": False, "x": None}'], 0, "JSON spells them false and null.",
        whys={1: "That's Python, not JSON.", 2: "JSON uses lower-case false and null."}, topic="Python and JSON types")),
    q(8, output('''
        import json
        with open("x_j1.json", "w", encoding="utf-8") as f:
            json.dump({"n": [1, 2, 3]}, f)
        with open("x_j1.json", encoding="utf-8") as f:
            print(sum(json.load(f)["n"]))
    ''', ["6", "[1, 2, 3]", "TypeError"], 0, "Lists of numbers come back as lists of numbers.",
        whys={1: "sum() adds them.", 2: "They're ints, not text."}, topic="json.dump and json.load")),
    q(8, error('''
        import json
        with open("x_j2.json", "w", encoding="utf-8") as f:
            f.write("{'a': 1}")
        with open("x_j2.json", encoding="utf-8") as f:
            data = json.load(f)
    ''', 4, "JSON needs double quotes.", raises="json.decoder.JSONDecodeError", topic="Bad or missing JSON")),
    q(8, match([["json.dump", "Data to a file"], ["json.load", "File to data"], ["json.dumps", "Data to a string"], ["json.loads", "String to data"]],
        prompt="Match each function to what it does.", topic="dumps and loads")),
    q(8, output('''
        import json
        print(list(json.loads(json.dumps({7: "seven"}))))
    ''', ["['7']", "[7]", "['seven']"], 0, "JSON keys are always strings.",
        whys={1: "The key became \"7\".", 2: "list() of a dictionary gives its keys."}, topic="What JSON is")),
    # ---- Lesson 9: File management
    q(9, output('''
        import os
        with open("x_m1.txt", "w", encoding="utf-8") as f:
            f.write("hi")
        os.rename("x_m1.txt", "x_m1b.txt")
        print(os.path.exists("x_m1.txt"), os.path.exists("x_m1b.txt"))
    ''', ["False True", "True True", "True False"], 0, "The old name no longer exists.",
        whys={1: "rename doesn't copy.", 2: "The new name exists."}, topic="Renaming and deleting")),
    q(9, choice('What does `os.path.join("data", "a.txt")` give on Linux or macOS?', ['"data/a.txt"', '"dataa.txt"', '"data a.txt"', '["data", "a.txt"]'], 0,
        "join adds the separator.", whys={1: "That's what + would give.", 2: "No space is added.", 3: "It returns a string."}, topic="Paths and sizes")),
    q(9, error('''
        import os
        print("tidying")
        os.remove("never_made_x9.txt")
    ''', 2, "There's no such file to delete.", raises="FileNotFoundError", topic="Checking files exist")),
    q(9, blanks("Complete the code so it prints `True` even when run twice.", '''
        import os
        os.___("x_box", exist_ok=___)
        print(os.path.isdir("x_box"))
    ''', ["makedirs", "True", "mkdir", "False"], ["makedirs", "True"], "makedirs with exist_ok=True.", expect="True", topic="Folders")),
    q(9, match([["os.path.exists", "Is anything at this path?"], ["os.remove", "Delete a file"], ["os.listdir", "Names in a folder"], ["os.path.getsize", "Size in bytes"]],
        prompt="Match each tool to its job.", topic="The os module")),
]

TESTRULES = ["Use only what Modules 1 to 11 taught: everything up to exceptions, plus open(), with, the csv and json modules and the os file functions.",
             "Use the file names given: the tests read the files your program writes.",
             "Spelling, spaces and capital letters in the output must match exactly."]

ARTICLE = "The cat sat on the mat.\nThe dog sat on the log!\nThe cat, the dog and the bird.\n"

T1 = mk("article.txt", ARTICLE) + r'''import json


def word_counts(text):
    counts = {}
    for word in text.split():
        word = word.strip(".,!?").lower()
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


def top_words(counts, n):
    return sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:n]


try:
    with open("article.txt", encoding="utf-8") as f:
        text = f.read()
except FileNotFoundError:
    print("No article found")
else:
    counts = word_counts(text)
    top = top_words(counts, 3)
    stats = {"lines": len(text.splitlines()), "words": len(text.split()), "top": [list(pair) for pair in top]}
    with open("stats.json", "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=2)
    print("Lines:", stats["lines"])
    print("Words:", stats["words"])
    print("Top words:")
    for word, n in top:
        print(f"  {word}: {n}")
    print("Saved stats.json")'''

REGISTER = "name,age,form\nana,12,7B\nben,abc,8A\n,13,7B\ncy,19,9C\ndee,14,\neli,15,9C\n"

T2 = mk("register.csv", REGISTER) + r'''import csv


def check_row(row):
    name, age, form = row
    if not name.strip():
        return "name is missing"
    try:
        age = int(age)
    except ValueError:
        return f"age is not a number: {age}"
    if not 11 <= age <= 18:
        return f"age out of range: {age}"
    if not form.strip():
        return "form is missing"
    return None


def log(message):
    with open("problems.log", "a", encoding="utf-8") as f:
        f.write(message + "\n")


with open("problems.log", "w", encoding="utf-8"):
    pass
valid = []
with open("register.csv", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    next(reader)
    for n, row in enumerate(reader, start=1):
        problem = check_row(row)
        if problem:
            log(f"Row {n}: {problem}")
        else:
            valid.append([row[0].strip().title(), int(row[1]), row[2].strip()])
with open("valid.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "age", "form"])
    writer.writerows(valid)
with open("problems.log", encoding="utf-8") as f:
    problems = f.read()
print(f"Valid: {len(valid)}, problems: {len(problems.splitlines())}")
print(problems, end="")'''

WORK = {"a.txt": "alpha\n", "notes.txt": "buy milk\nfeed cat\n", "pic.png": "PNG", "b.txt": "be\n"}
T3_SETUP = folder("work", WORK).rstrip("\n") + "\nshutil.rmtree('backup', ignore_errors=True)\nif os.path.exists('backup.log'):\n    os.remove('backup.log')\n\n"

T3_FIXED = T3_SETUP + r'''import json


def backup(src, dst):
    """Copy every .txt file from src to dst and return {name: size}."""
    os.makedirs(dst, exist_ok=True)
    sizes = {}
    for name in sorted(os.listdir(src)):
        if not name.endswith(".txt"):
            continue
        with open(os.path.join(src, name), encoding="utf-8") as f:
            text = f.read()
        with open(os.path.join(dst, name), "w", encoding="utf-8") as f:
            f.write(text)
        sizes[name] = os.path.getsize(os.path.join(dst, name))
        with open("backup.log", "a", encoding="utf-8") as log:
            log.write(f"copied {name}\n")
    return sizes


sizes = backup("work", "backup")
with open(os.path.join("backup", "manifest.json"), "w", encoding="utf-8") as f:
    json.dump(sizes, f)
for name, size in sizes.items():
    print(f"{name}: {size} bytes")
print("Total:", sum(sizes.values()), "bytes")
with open("backup.log", encoding="utf-8") as f:
    print(f.read(), end="")'''

T3_BROKEN = (T3_FIXED
             .replace('with open(os.path.join(dst, name), "w", encoding="utf-8") as f:', 'with open(dst + name, "w", encoding="utf-8") as f:')
             .replace('with open("backup.log", "a", encoding="utf-8") as log:', 'with open("backup.log", "w", encoding="utf-8") as log:')
             .replace("sizes[name] = os.path.getsize(os.path.join(dst, name))", "sizes[name] = len(name)"))
assert T3_BROKEN.count("dst + name") == 1 and T3_BROKEN.count('"backup.log", "w"') == 1 and "len(name)" in T3_BROKEN

TEST = [
    task("advanced", "Word statistics", "Write `word_counts(text)`, which returns a dictionary of how often each word appears (lower case, with `.,!?` stripped from both ends), and `top_words(counts, n)`, which returns the n most common `(word, count)` pairs, highest first, ties in alphabetical order. Read `article.txt` (print `No article found` if it's missing), save `stats.json` with `indent=2` holding `lines`, `words` (the number of words from split()) and `top` (the top 3 as `[word, count]` lists), then print the report:\n\n```\nLines: 3\nWords: 19\nTop words:\n  the: 7\n  cat: 2\n  dog: 2\nSaved stats.json\n```",
         requirements=["Use with, json.dump and a try-except for the missing file.", "Define word_counts and top_words."], constraints=TESTRULES,
         starter=mk("article.txt", ARTICLE) + "import json\n", solution=T1,
         out="Lines: 3\nWords: 19\nTop words:\n  the: 7\n  cat: 2\n  dog: 2\nSaved stats.json",
         tests=[T("stats.json", "__import__('json').loads(_file('stats.json'))", {"lines": 3, "words": 19, "top": [["the", 7], ["cat", 2], ["dog", 2]]}, hidden=True),
                T("indented", "_file('stats.json').startswith('{\\n  \"lines\": 3')", True, hidden=True),
                T("word_counts", "word_counts('Hi, hi! HO... ?')", {"hi": 2, "ho": 1}, hidden=True),
                T("top_words", "[list(p) for p in top_words({'b': 2, 'a': 2, 'c': 5, 'd': 1}, 3)]", [["c", 5], ["a", 2], ["b", 2]], hidden=True),
                T("missing file", "'FileNotFoundError' in _SOURCE", True, hidden=True)],
         hints=["word.strip(\".,!?\").lower() cleans each word.", "sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))"]),
    task("advanced", "Register import", "Read `register.csv` (name,age,form). Write `check_row(row)`, which returns the first problem with a row, or `None`: `name is missing`, `age is not a number: AGE`, `age out of range: AGE` (allowed: 11 to 18), or `form is missing`. Start `problems.log` empty, then **append** `Row N: PROBLEM` for each bad row (rows counted from 1 after the header). Save the good rows to `valid.csv` with a `name,age,form` header and names in title case. Finally print the counts and the log:\n\n```\nValid: 2, problems: 4\nRow 2: age is not a number: abc\nRow 3: name is missing\nRow 4: age out of range: 19\nRow 5: form is missing\n```",
         requirements=["Use the csv module.", "Append to problems.log with mode \"a\"."], constraints=TESTRULES,
         starter=mk("register.csv", REGISTER) + "import csv\n", solution=T2,
         out="Valid: 2, problems: 4\nRow 2: age is not a number: abc\nRow 3: name is missing\nRow 4: age out of range: 19\nRow 5: form is missing",
         tests=[T("valid.csv", "_file('valid.csv')", "name,age,form\nAna,12,7B\nEli,15,9C\n", hidden=True),
                T("problems.log", "_file('problems.log')", "Row 2: age is not a number: abc\nRow 3: name is missing\nRow 4: age out of range: 19\nRow 5: form is missing\n", hidden=True),
                T("check_row", "[check_row(['zoe', '11', '7A']), check_row(['zoe', '10', '7A']), check_row([' ', 'x', '']), check_row(['zoe', '18', ' '])]", [None, "age out of range: 10", "name is missing", "form is missing"], hidden=True),
                T("append mode", "'\"a\"' in _SOURCE", True, hidden=True)],
         hints=["Check the name, then the age, then the form: return as soon as one fails.", "Create the log with \"w\" once, then append each problem with \"a\"."]),
    task("advanced", "Repair the backup tool", "This program copies the `.txt` files from `work` into `backup`, saves their sizes to `backup/manifest.json`, and logs each copy to `backup.log`. It has three bugs: the copies are written to the wrong place (the path is glued together with `+`), the log only keeps its last line (wrong mode), and the sizes are the lengths of the names, not of the files. Fix it so it prints:\n\n```\na.txt: 6 bytes\nb.txt: 3 bytes\nnotes.txt: 18 bytes\nTotal: 27 bytes\ncopied a.txt\ncopied b.txt\ncopied notes.txt\n```",
         requirements=["Fix every bug; keep the function, the file names and the messages."], constraints=TESTRULES,
         starter=T3_BROKEN + "\n", solution=T3_FIXED,
         out="a.txt: 6 bytes\nb.txt: 3 bytes\nnotes.txt: 18 bytes\nTotal: 27 bytes\ncopied a.txt\ncopied b.txt\ncopied notes.txt",
         tests=[T("manifest", "__import__('json').loads(_file('backup/manifest.json'))", {"a.txt": 6, "b.txt": 3, "notes.txt": 18}, hidden=True),
                T("copied", "_file('backup/notes.txt')", "buy milk\nfeed cat\n", hidden=True),
                T("no stray files", "__import__('os').path.exists('backupnotes.txt')", False, hidden=True),
                T("backup()", "backup('work', 'backup2')", {"a.txt": 6, "b.txt": 3, "notes.txt": 18}, hidden=True)],
         hints=["Build every path with os.path.join.", "A log that keeps every line uses mode \"a\"; file sizes come from os.path.getsize."]),
]

CONTACTS = r'''"""contacts.py: a contact book saved in a JSON file, with CSV export."""
import csv
import json

# Where the contacts are kept between runs, and where exports go
FILE = "contacts.json"
EXPORT = "contacts.csv"
COMMANDS = "Commands: add, list, find TEXT, edit NAME, delete NAME, export, quit"


def load_contacts():
    """Load the contacts from FILE, or start a new book if it's missing or damaged."""
    try:
        with open(FILE, encoding="utf-8") as f:
            contacts = json.load(f)
    except FileNotFoundError:
        print("No saved contacts: starting a new book")
        return []
    except json.JSONDecodeError:
        print(f"{FILE} is damaged: starting a new book")
        return []
    print("Contacts loaded:", len(contacts))
    return contacts


def save_contacts(contacts):
    """Save the contacts to FILE, sorted by name."""
    contacts.sort(key=lambda c: c["name"])
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(contacts, f, indent=2)


def find_contact(contacts, name):
    """Return the contact with this name (in any case), or None."""
    for contact in contacts:
        if contact["name"].lower() == name.strip().lower():
            return contact
    return None


def phone_problem(phone):
    """Return a message if the phone number isn't valid, otherwise None."""
    digits = phone.replace(" ", "")
    if not digits.isdigit() or len(digits) < 7:
        return "phone must be digits (at least 7)"
    return None


def email_problem(email):
    """Return a message if the email address isn't valid, otherwise None."""
    if email.count("@") != 1 or "." not in email.split("@")[1]:
        return "email needs one @ and a dot after it"
    return None


def contact_problem(name, phone, email, contacts):
    """Return the first problem with a new contact, or None if it's fine."""
    # Check the name first, then the phone, then the email
    if not name.strip():
        return "name is empty"
    existing = find_contact(contacts, name)
    if existing:
        return f"{existing['name']} is already in the book"
    return phone_problem(phone) or email_problem(email)


def show(contacts):
    """Print contacts as a table, sorted by name."""
    print(f"{'Name':<12}{'Phone':<15}Email")
    for c in sorted(contacts, key=lambda c: c["name"]):
        print(f"{c['name']:<12}{c['phone']:<15}{c['email']}")


def add(contacts):
    """Ask for a new contact and add it if it's valid."""
    name = input("Name: ").strip().title()
    phone = input("Phone: ").strip()
    email = input("Email: ").strip().lower()
    problem = contact_problem(name, phone, email, contacts)
    if problem:
        print("Not added:", problem)
        return
    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts(contacts)
    print("Added", name)


def edit(contacts, name):
    """Change one contact's phone or email."""
    contact = find_contact(contacts, name)
    if contact is None:
        print("No contact called", name.strip().title())
        return
    field = input("Field (phone/email): ").strip().lower()
    value = input("New value: ").strip()
    if field == "phone":
        problem = phone_problem(value)
    elif field == "email":
        value = value.lower()
        problem = email_problem(value)
    else:
        problem = "field must be phone or email"
    if problem:
        print("Not updated:", problem)
        return
    contact[field] = value
    save_contacts(contacts)
    print("Updated", contact["name"])


def delete(contacts, name):
    """Remove a contact by name."""
    contact = find_contact(contacts, name)
    if contact is None:
        print("No contact called", name.strip().title())
        return
    contacts.remove(contact)
    save_contacts(contacts)
    print("Deleted", contact["name"])


def export(contacts):
    """Write the contacts to EXPORT as a CSV file."""
    with open(EXPORT, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "phone", "email"])
        writer.writeheader()
        writer.writerows(sorted(contacts, key=lambda c: c["name"]))
    print(f"Exported {len(contacts)} contacts to {EXPORT}")


def main():
    """Load the book, run commands until quit, then save."""
    print("=== CONTACT BOOK ===")
    contacts = load_contacts()
    print(COMMANDS)
    while True:
        # Split the command word from the rest of the line
        parts = input("> ").split(maxsplit=1)
        command = parts[0].lower() if parts else ""
        rest = parts[1] if len(parts) > 1 else ""
        if command == "quit":
            break
        elif command == "add":
            add(contacts)
        elif command == "list":
            if contacts:
                show(contacts)
            else:
                print("No contacts yet")
        elif command == "find" and rest:
            text = rest.lower()
            matches = [c for c in contacts if text in c["name"].lower() or text in c["email"]]
            if matches:
                show(matches)
            else:
                print("No matches")
        elif command == "edit" and rest:
            edit(contacts, rest)
        elif command == "delete" and rest:
            delete(contacts, rest)
        elif command == "export":
            export(contacts)
        else:
            print("Unknown command")
    save_contacts(contacts)
    print(f"Saved {len(contacts)} contacts. Goodbye!")


main()'''

HEAD = ["=== CONTACT BOOK ===", "No saved contacts: starting a new book", "Commands: add, list, find TEXT, edit NAME, delete NAME, export, quit"]
ADD_TWO = "add\\nana diaz\\n07700 900123\\nana@example.com\\nadd\\nbo li\\n0113 496 0000\\nBO@MAIL.COM\\nquit\\n"

PROJECT = project(
    "Contact management system",
    "Build a contact book that remembers its contacts between runs. The user adds, lists, finds, edits and deletes contacts; every change is saved straight away to a JSON file, and the book can be exported as a CSV file for a spreadsheet. A missing or damaged file never crashes the program. It brings Module 11 together: with, json, csv and safe file handling.",
    objectives=[
        "Save and load structured data with json so it survives between runs.",
        "Export data as a CSV file other programs can open.",
        "Handle missing and damaged files without crashing.",
        "Organise a program into small functions with clear jobs.",
    ],
    requirements=[
        "Starts with a docstring and has at least three comments; every function has a docstring.",
        "Constants `FILE = \"contacts.json\"` and `EXPORT = \"contacts.csv\"`.",
        "Every file is opened with `with` and `encoding=\"utf-8\"`.",
        "`load_contacts()` returns the list of contacts from FILE and prints `Contacts loaded: N`; if the file is missing it prints `No saved contacts: starting a new book`, and if the JSON is broken `contacts.json is damaged: starting a new book`, returning `[]` in both cases.",
        "`save_contacts(contacts)` sorts the list by name and saves it with `json.dump(..., indent=2)`. Each contact is a dictionary with `name`, `phone` and `email`.",
        "`find_contact(contacts, name)` returns the contact whose name matches in any case, or `None`.",
        "`contact_problem(name, phone, email, contacts)` returns the first problem, or `None`: `name is empty`; `NAME is already in the book`; `phone must be digits (at least 7)` (spaces allowed); `email needs one @ and a dot after it`.",
        "Commands with the prompt `> ` until `quit`: `add` asks `Name: `, `Phone: ` and `Email: ` (name in title case, email in lower case) and prints `Added NAME` or `Not added: PROBLEM`; `list` prints a table (or `No contacts yet`); `find TEXT` lists contacts whose name or email contains the text, any case (or `No matches`); `edit NAME` asks `Field (phone/email): ` and `New value: ` and prints `Updated NAME` or `Not updated: PROBLEM`; `delete NAME` prints `Deleted NAME`; a missing name prints `No contact called NAME` (title case); `export` writes EXPORT with a `name,phone,email` header and prints `Exported N contacts to contacts.csv`; anything else prints `Unknown command`.",
        "The table has the header `Name`, `Phone`, `Email`, with the name left-aligned in 12 characters and the phone in 15, sorted by name.",
        "Every add, edit and delete saves the file at once. On quit it saves and prints `Saved N contacts. Goodbye!`.",
    ],
    features=[
        "Contacts saved in a JSON file and loaded on the next run.",
        "Checks for empty names, duplicates, bad phone numbers and bad emails.",
        "Case-insensitive find, edit and delete.",
        "CSV export for spreadsheets, and a friendly start when the file is missing or damaged.",
    ],
    steps=[
        "Create `contacts.py` with the docstring, the imports and the constants.",
        "Write `load_contacts` and `save_contacts`, and test them with a missing file, a broken file and a real one.",
        "Write `find_contact` and `contact_problem`, and test each problem message.",
        "Write the `add`, `list` and `find` commands, then `edit`, `delete` and `export`.",
        "Write `main()` with the command loop and call it at the end.",
        "Run the program twice to check the contacts are still there, then delete contacts.json to start fresh.",
    ],
    expected=D('''
        === CONTACT BOOK ===
        No saved contacts: starting a new book
        Commands: add, list, find TEXT, edit NAME, delete NAME, export, quit
        > add
        Name: Sam Lee
        Phone: 0113 496 0000
        Email: Sam@Example.com
        Added Sam Lee
        > add
        Name: ana diaz
        Phone: 07700 900123
        Email: ana@example.com
        Added Ana Diaz
        > add
        Name: SAM LEE
        Phone: 123
        Email: x
        Not added: Sam Lee is already in the book
        > add
        Name: Raj Patel
        Phone: 12ab
        Email: raj@example.com
        Not added: phone must be digits (at least 7)
        > add
        Name: Raj Patel
        Phone: 0161 555 0199
        Email: raj.example.com
        Not added: email needs one @ and a dot after it
        > add
        Name: Raj Patel
        Phone: 0161 555 0199
        Email: raj@example.com
        Added Raj Patel
        > list
        Name        Phone          Email
        Ana Diaz    07700 900123   ana@example.com
        Raj Patel   0161 555 0199  raj@example.com
        Sam Lee     0113 496 0000  sam@example.com
        > find PAT
        Name        Phone          Email
        Raj Patel   0161 555 0199  raj@example.com
        > find zz
        No matches
        > edit ana diaz
        Field (phone/email): phone
        New value: 07700 900999
        Updated Ana Diaz
        > edit ana diaz
        Field (phone/email): mobile
        New value: 1
        Not updated: field must be phone or email
        > edit Bob
        No contact called Bob
        > delete sam lee
        Deleted Sam Lee
        > delete sam lee
        No contact called Sam Lee
        > export
        Exported 2 contacts to contacts.csv
        > fly
        Unknown command
        > quit
        Saved 2 contacts. Goodbye!
    ''').rstrip("\n"),
    testing=[
        "Delete contacts.json, then run the sample commands and compare every line with the expected output.",
        "Run it again and type `list`: the two contacts are still there (`Contacts loaded: 2`).",
        "Put some broken text in contacts.json: the program starts a new book instead of crashing.",
        "Open contacts.csv after `export` and check the header and rows.",
        "Submit: sample tests check the first lines and the line count; hidden tests run other sessions, check the files your program saves and call your functions.",
    ],
    assessment=[
        "Correct output for the sample session (30%).",
        "Correct output for other sessions, including a second run that loads the saved file (30%).",
        "Correct contacts.json and contacts.csv files and function results (25%).",
        "Docstrings, comments, constants and with for every file (15%).",
        "Pass mark: all tests pass.",
    ],
    constraints=["Use only what Modules 1 to 11 taught.", "The program must never crash because of a missing or damaged contacts file."],
    stdin="add\nSam Lee\n0113 496 0000\nSam@Example.com\nadd\nana diaz\n07700 900123\nana@example.com\nadd\nSAM LEE\n123\nx\nadd\nRaj Patel\n12ab\nraj@example.com\nadd\nRaj Patel\n0161 555 0199\nraj.example.com\nadd\nRaj Patel\n0161 555 0199\nraj@example.com\nlist\nfind PAT\nfind zz\nedit ana diaz\nphone\n07700 900999\nedit ana diaz\nmobile\n1\nedit Bob\ndelete sam lee\ndelete sam lee\nexport\nfly\nquit\n",
    starter=r'''"""contacts.py: a contact book saved in a JSON file, with CSV export."""
import csv
import json

# Where the contacts are kept between runs, and where exports go
FILE = "contacts.json"
EXPORT = "contacts.csv"


def load_contacts():
    """Load the contacts from FILE, or start a new book if it's missing or damaged."""
    # TODO: try to json.load the file; handle FileNotFoundError and json.JSONDecodeError
    return []


def save_contacts(contacts):
    """Save the contacts to FILE, sorted by name."""
    # TODO


def main():
    """Load the book, run commands until quit, then save."""
    print("=== CONTACT BOOK ===")
    contacts = load_contacts()
    # TODO: the command loop


main()
''',
    solution=CONTACTS,
    tests=[T("quit at once", "(_fresh('contacts.json'), run_program('quit\\n'))[1].split(chr(10))", HEAD + ["> quit", "Saved 0 contacts. Goodbye!"], hidden=True),
           T("saved between runs", f"(_fresh('contacts.json'), run_program('{ADD_TWO}'), run_program('list\\nfind MAIL\\nquit\\n'))[2].split(chr(10))[1:]",
             ["Contacts loaded: 2", HEAD[2], "> list", "Name        Phone          Email", "Ana Diaz    07700 900123   ana@example.com", "Bo Li       0113 496 0000  bo@mail.com", "> find MAIL", "Name        Phone          Email", "Bo Li       0113 496 0000  bo@mail.com", "> quit", "Saved 2 contacts. Goodbye!"], hidden=True),
           T("json file", f"(_fresh('contacts.json'), run_program('{ADD_TWO}'), __import__('json').loads(_file('contacts.json')))[2]",
             [{"name": "Ana Diaz", "phone": "07700 900123", "email": "ana@example.com"}, {"name": "Bo Li", "phone": "0113 496 0000", "email": "bo@mail.com"}], hidden=True),
           T("indented json", f"(_fresh('contacts.json'), run_program('{ADD_TWO}'), _file('contacts.json').startswith('[\\n  {{\\n    \"name\"'))[2]", True, hidden=True),
           T("damaged file", "(open('contacts.json', 'w').write('{oops'), run_program('list\\nquit\\n'))[1].split(chr(10))[1:5]",
             ["contacts.json is damaged: starting a new book", HEAD[2], "> list", "No contacts yet"], hidden=True),
           T("edit, delete and export", f"(_fresh('contacts.json', 'contacts.csv'), run_program('{ADD_TWO}'), run_program('edit BO LI\\nemail\\nbo@new.org\\nedit bo li\\nphone\\n12\\ndelete ana diaz\\ndelete ana diaz\\nexport\\nfind\\nquit\\n').split(chr(10))[3:], _file('contacts.csv'))[2:]",
             [["> edit BO LI", "Field (phone/email): email", "New value: bo@new.org", "Updated Bo Li", "> edit bo li", "Field (phone/email): phone", "New value: 12", "Not updated: phone must be digits (at least 7)", "> delete ana diaz", "Deleted Ana Diaz", "> delete ana diaz", "No contact called Ana Diaz", "> export", "Exported 1 contacts to contacts.csv", "> find", "Unknown command", "> quit", "Saved 1 contacts. Goodbye!"],
              "name,phone,email\nBo Li,0113 496 0000,bo@new.org\n"], hidden=True),
           T("problems", "[contact_problem('', '1234567', 'a@b.c', []), contact_problem('Ana', '1234567', 'a@b.c', [{'name': 'ANA', 'phone': '', 'email': ''}]), contact_problem('Ana', '123 45 67', 'a@b.c', []), contact_problem('Ana', '123456', 'a@b.c', []), contact_problem('Ana', '1234567', 'a@@b.c', []), contact_problem('Ana', '1234567', 'a@bc', [])]",
             ["name is empty", "ANA is already in the book", None, "phone must be digits (at least 7)", "email needs one @ and a dot after it", "email needs one @ and a dot after it"], hidden=True),
           T("find_contact", "[find_contact([{'name': 'Bo Li'}], ' bo li ')['name'], find_contact([{'name': 'Bo Li'}], 'bo')]", ["Bo Li", None], hidden=True),
           T("starts with a docstring", "isinstance(_tree().body[0], __import__('ast').Expr) and isinstance(_tree().body[0].value.value, str)", True, hidden=True),
           T("three comments", "_comments() >= 3", True, hidden=True),
           T("with for files", "_has('With') and _calls('dump') >= 1 and _calls('load') >= 1 and 'csv.' in _SOURCE", True, hidden=True)],
    hints=["Write and test load_contacts and save_contacts first: everything else builds on them.", "Let find_contact do all the name matching, so add, edit and delete agree.", "Call save_contacts after every change, so nothing is lost if the program stops."],
)

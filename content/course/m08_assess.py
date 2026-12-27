"""Module 08 assessments: the exam pool, the practical programming test and the module project.

Each exam attempt draws EXAM_SIZE questions from EXAM, spread across the
lessons; `lesson` says which lesson a question tests (for weak-topic reports)."""
from lib import *

EXAM_SIZE = 20

def q(lesson, question):
    question["lesson"] = lesson
    return question

EXAM = [
    # ---- Lesson 1: Lists
    q(1, output('''
        x = [4, 8, 15]
        x.append(16)
        print(x[1] + x[-1])
    ''', ["24", "19", "12"], 0, "8 + 16.",
        whys={1: "x[-1] is now 16, not 15.", 2: "x[1] is 8."}, topic="Adding items")),
    q(1, output('''
        a = [1, 2]
        b = a
        a[0] = 9
        print(b)
    ''', ["[9, 2]", "[1, 2]", "An error"], 0, "a and b name the same list.",
        whys={1: "b = a doesn't copy.", 2: "Changing a list item is allowed."}, topic="Lists are mutable")),
    q(1, choice("What does `sorted([3, 1, 2])` return?", ["[1, 2, 3]", "None", "[3, 2, 1]", "6"], 0,
        "sorted returns a new ascending list.",
        whys={1: "That's what .sort() returns.", 2: "That would need reverse=True.", 3: "That's sum."}, topic="Built-in functions on lists")),
    q(1, error('''
        names = ["Ana", "Ben"]
        print(names[1])
        print(names[2])
    ''', 2, "Index 2 is past the end of a 2-item list.", raises="IndexError", topic="Creating lists")),
    q(1, blanks("Complete the code so it prints the total of the list.", '''
        prices = [2, 5, 3]
        total = 0
        for p in ___:
            total ___ p
        print(total)
    ''', ["prices", "+=", "=", "p"], ["prices", "+="], "Loop over the list and add.", expect="10", topic="Looping over a list")),
    # ---- Lesson 2: Tuples
    q(2, output('''
        t = (3, 6, 9)
        a, b, c = t
        print(c - a, len(t))
    ''', ["6 3", "3 3", "-6 3"], 0, "9 - 3, three items.",
        whys={1: "c is 9 and a is 3.", 2: "c - a, not a - c."}, topic="Unpacking")),
    q(2, choice("Which is a tuple with one item?", ["(5,)", "(5)", "[5]", "{5}"], 0,
        "The comma makes the tuple.",
        whys={1: "That's just 5.", 2: "That's a list.", 3: "That's a set."}, topic="Creating tuples")),
    q(2, error('''
        point = (2, 3)
        print(point[0])
        point[0] = 5
    ''', 2, "Tuples can't be changed.", raises="TypeError", topic="Immutability")),
    q(2, output('''
        people = [("Ana", 14), ("Ben", 16)]
        for name, age in people:
            if age > 15:
                print(name)
    ''', ["Ben", "Ana", "Ana\nBen"], 0, "Only Ben is over 15.",
        whys={1: "Ana is 14.", 2: "The if filters out Ana."}, topic="Tuples as records")),
    q(2, match([["(x, y)", "A fixed record: tuple"], ["All the class's marks", "A growing collection: list"], ["t[0] = 1 on a tuple", "TypeError"], ["x, y = y, x", "A swap"]],
        prompt="Match each item to the best description.", topic="Tuple or list?")),
    # ---- Lesson 3: Sets
    q(3, output('''
        s = set("letter")
        print(len(s))
    ''', ["4", "6", "5"], 0, "l, e, t, r.",
        whys={1: "Duplicates are removed.", 2: "There are four different letters."}, topic="No duplicates")),
    q(3, output('''
        a = {1, 2, 3, 4}
        b = {3, 4, 5}
        print(sorted(a - b), sorted(a ^ b))
    ''', ["[1, 2] [1, 2, 5]", "[1, 2] [3, 4]", "[5] [1, 2, 5]"], 0, "In a only; in exactly one.",
        whys={1: "^ is symmetric difference, not intersection.", 2: "a - b keeps a's own items."}, topic="Set operations")),
    q(3, choice("Which creates an empty set?", ["set()", "{}", "set([])[0]", "()"], 0,
        "{} is an empty dictionary.",
        whys={1: "That's a dict.", 2: "Sets can't be indexed.", 3: "That's a tuple."}, topic="Creating sets")),
    q(3, error('''
        tags = {"a", "b"}
        tags.discard("z")
        tags.remove("z")
    ''', 2, "remove raises an error for a missing item; discard doesn't.", raises="KeyError", topic="Adding and removing")),
    q(3, arrange("Arrange the lines so the program prints `True`.", ['seen = set()', 'seen.add("cat")', 'print("cat" in seen)'],
        "Create, add, test.", expect="True", topic="Membership")),
    # ---- Lesson 4: Dictionaries
    q(4, output('''
        d = {"a": 1}
        d["b"] = 2
        d["a"] += 5
        print(d)
    ''', ["{'a': 6, 'b': 2}", "{'a': 1, 'b': 2}", "{'b': 2, 'a': 6}"], 0, "a is updated in place; b is added at the end.",
        whys={1: "a was increased by 5.", 2: "a keeps its first position."}, topic="Adding, changing and deleting")),
    q(4, output('''
        stock = {"pens": 3}
        print(stock.get("ink", "none"), "ink" in stock)
    ''', ["none False", "None False", "An error"], 0, "get uses the default; ink isn't a key.",
        whys={1: "The default given is 'none'.", 2: "get doesn't raise KeyError."}, topic="Reading safely with get()")),
    q(4, output('''
        counts = {}
        for w in ["a", "b", "a", "a"]:
            counts[w] = counts.get(w, 0) + 1
        print(counts)
    ''', ["{'a': 3, 'b': 1}", "{'a': 1, 'b': 1}", "{'b': 1, 'a': 3}"], 0, "a counted three times, b once.",
        whys={1: "Each a adds one.", 2: "Keys are in first-seen order."}, topic="Counting with a dictionary")),
    q(4, error('''
        ages = {"Ana": 14}
        print(ages["Ana"])
        print(ages["Ben"])
    ''', 2, "Ben isn't a key.", raises="KeyError", topic="Keys and values")),
    q(4, blanks("Complete the code so it prints each item and its price.", '''
        menu = {"tea": 1.5, "cake": 2.75}
        for item, price in menu.___():
            print(item, ___)
    ''', ["items", "price", "keys", "item"], ["items", "price"], "items() gives pairs to unpack.", expect="tea 1.5\ncake 2.75", topic="Looping over a dictionary")),
    # ---- Lesson 5: Indexing
    q(5, output('''
        word = "orange"
        print(word[2], word[-3])
    ''', ["a n", "r n", "a g"], 0, "Index 2 is a; -3 is n.",
        whys={1: "Index 2 is the third letter.", 2: "-3 counts back three: n."}, topic="Negative indexes")),
    q(5, output('''
        for i, ch in enumerate("hey"):
            if i == 1:
                print(ch)
    ''', ["e", "h", "y"], 0, "Index 1 is e.",
        whys={1: "h is at index 0.", 2: "y is at index 2."}, topic="enumerate()")),
    q(5, choice('What does `["x", "y", "x"].index("x")` return?', ["0", "2", "[0, 2]", "-1"], 0,
        "The first position.",
        whys={1: "index stops at the first match.", 2: "It returns one number.", 3: "That's what str.find returns when missing."}, topic="Finding positions")),
    q(5, error('''
        name = "sam"
        print(name[0])
        name[0] = "S"
    ''', 2, "Strings can't be changed by index.", raises="TypeError", topic="Changing by index")),
    # ---- Lesson 6: Slicing
    q(6, output('''
        print("butterfly"[3:6])
    ''', ["ter", "tte", "terf"], 0, "Indexes 3, 4, 5.",
        whys={1: "Index 3 is the second t.", 2: "Stop 6 is excluded."}, topic="Start and stop")),
    q(6, output('''
        nums = [1, 2, 3, 4, 5, 6]
        print(nums[::3], nums[-2:])
    ''', ["[1, 4] [5, 6]", "[3, 6] [5, 6]", "[1, 4] [6]"], 0, "Every third from the start; the last two.",
        whys={1: "The step starts at index 0.", 2: "[-2:] has two items."}, topic="Steps")),
    q(6, choice('What is `"abc"[1:50]`?', ['"bc"', "An IndexError", '"b"', '""'], 0,
        "Slice bounds are clipped.",
        whys={1: "Slices never raise IndexError.", 2: "It goes to the end.", 3: "Index 1 is inside the string."}, topic="Slices are safe and new")),
    q(6, output('''
        x = [1, 2, 3, 4]
        x[1:3] = [0]
        print(x)
    ''', ["[1, 0, 4]", "[1, 0, 3, 4]", "[0, 0, 4]"], 0, "Two items replaced by one.",
        whys={1: "Indexes 1 and 2 are both replaced.", 2: "Index 0 is untouched."}, topic="Slice assignment")),
    # ---- Lesson 7: Data structure methods
    q(7, output('''
        x = [1, 2]
        x.append([3])
        x.extend([4, 5])
        print(len(x))
    ''', ["5", "6", "4"], 0, "1, 2, [3], 4, 5.",
        whys={1: "append adds [3] as one item.", 2: "extend adds two items."}, topic="Adding to lists")),
    q(7, output('''
        x = ["a", "b", "c"]
        y = x.pop(0)
        x.insert(1, y)
        print(x)
    ''', ["['b', 'a', 'c']", "['a', 'b', 'c']", "['b', 'c', 'a']"], 0, "a is removed, then put back at index 1.",
        whys={1: "a moved to index 1.", 2: "insert(1, ...) isn't the end."}, topic="Removing from lists")),
    q(7, output('''
        x = [3, 1, 2]
        print(x.sort(), sorted(x, reverse=True))
    ''', ["None [3, 2, 1]", "[1, 2, 3] [3, 2, 1]", "None [1, 2, 3]"], 0, "sort returns None; sorted returns a new list.",
        whys={1: "sort returns None.", 2: "reverse=True sorts high to low."}, topic="In place or new?")),
    q(7, match([["d.update(e)", "Adds or overwrites several pairs"], ["d.pop(k, 0)", "Removes k, returning its value or 0"], ["d.setdefault(k, 0)", "Adds k only if missing"], ["d.items()", "Gives key-value pairs"]],
        prompt="Match each dictionary method to what it does.", topic="Dictionary methods")),
    # ---- Lesson 8: Nested data structures
    q(8, output('''
        g = [[1, 2, 3], [4, 5, 6]]
        print(g[1][0] + g[0][2])
    ''', ["7", "6", "5"], 0, "4 + 3.",
        whys={1: "g[0][2] is 3, not 2.", 2: "g[1][0] is 4."}, topic="Lists of lists")),
    q(8, output('''
        people = [{"name": "Ana", "pets": ["cat"]}]
        people[0]["pets"].append("dog")
        print(people[0]["pets"])
    ''', ["['cat', 'dog']", "['cat']", "['dog']"], 0, "dog is added to Ana's list.",
        whys={1: "append changed the inner list.", 2: "append doesn't replace."}, topic="Lists of dictionaries")),
    q(8, output('''
        rows = [[0] * 2] * 3
        rows[1][1] = 4
        print(rows[0])
    ''', ["[0, 4]", "[0, 0]", "[4, 4]"], 0, "All three rows are the same list.",
        whys={1: "The rows are shared.", 2: "Only column 1 changed."}, topic="Shared inner lists")),
    q(8, blanks("Complete the code so it prints the sum of every mark.", '''
        marks = {"Ana": [70, 80], "Ben": [60]}
        total = 0
        for scores in marks.___():
            for s in ___:
                total += s
        print(total)
    ''', ["values", "scores", "keys", "marks"], ["values", "scores"], "Loop over the lists, then their items.", expect="210", topic="Looping through layers")),
    # ---- Lesson 9: List comprehensions
    q(9, output('''
        print([n + 1 for n in range(3)])
    ''', ["[1, 2, 3]", "[0, 1, 2]", "[1, 2]"], 0, "0+1, 1+1, 2+1.",
        whys={1: "Each value has 1 added.", 2: "range(3) gives three values."}, topic="The basic form")),
    q(9, output('''
        print([w for w in ["hi", "hello", "hey"] if len(w) == 3])
    ''', ["['hey']", "['hi', 'hey']", "['hello']"], 0, "Only hey has three letters.",
        whys={1: "hi has two letters.", 2: "hello has five."}, topic="Filtering with if")),
    q(9, output('''
        print(["odd" if n % 2 else "even" for n in [1, 2]])
    ''', ["['odd', 'even']", "['even', 'odd']", "['odd']"], 0, "1 % 2 is 1 (true): odd; 2 % 2 is 0: even.",
        whys={1: "1 is odd.", 2: "if-else keeps every item."}, topic="Choosing with if-else")),
    q(9, choice("What does `{n % 2 for n in range(5)}` build?", ["The set {0, 1}", "A dictionary", "The list [0, 1, 0, 1, 0]", "A SyntaxError"], 0,
        "Braces without a colon make a set, so duplicates go.",
        whys={1: "There's no key: value.", 2: "Braces don't make a list.", 3: "It's valid."}, topic="Set and dictionary comprehensions")),
]

TESTRULES = ["Use only what Modules 1 to 8 taught: everything up to loops, plus lists, tuples, sets, dictionaries, indexing, slicing, their methods, nested structures and comprehensions.",
             "Spelling, spaces and capital letters in the output must match exactly.",
             "The prompts must match exactly, including the space after the colon."]

TEST = [
    task("advanced", "Gradebook", "Read lines like `ana 70` until `done`. Names are title-cased and a name can appear several times. Skip lines that aren't a name and a whole number (print `Skipped: LINE`). Then print every student alphabetically with their marks and average, and the top student (first alphabetically on a tie):\n\n```\nEntry: ana 70\nEntry: Ben 55\nEntry: ana 90\nEntry: cy\nSkipped: cy\nEntry: done\nAna: [70, 90] average 80.0\nBen: [55] average 55.0\nTop: Ana\n```\n\nIf nothing was entered, print `No entries`.",
         requirements=["Store a dictionary of lists."], constraints=TESTRULES, starter="", stdin="ana 70\nBen 55\nana 90\ncy\ndone\n",
         solution='book = {}\nwhile True:\n    line = input("Entry: ")\n    if line == "done":\n        break\n    parts = line.split()\n    if len(parts) != 2 or not parts[1].isdigit():\n        print("Skipped:", line)\n        continue\n    name = parts[0].title()\n    book.setdefault(name, []).append(int(parts[1]))\nif not book:\n    print("No entries")\nelse:\n    top = None\n    for name in sorted(book):\n        marks = book[name]\n        avg = sum(marks) / len(marks)\n        print(f"{name}: {marks} average {avg:.1f}")\n        if top is None or avg > sum(book[top]) / len(book[top]):\n            top = name\n    print("Top:", top)',
         out="Entry: ana 70\nEntry: Ben 55\nEntry: ana 90\nEntry: cy\nSkipped: cy\nEntry: done\nAna: [70, 90] average 80.0\nBen: [55] average 55.0\nTop: Ana", sample_lines=2,
         tests=[T("empty", "run_program('done\\n')", "Entry: done\nNo entries", hidden=True),
                T("tie", "run_program('zed 60\\namy 60\\ndone\\n').split(chr(10))[-1]", "Top: Amy", hidden=True),
                T("bad mark", "run_program('ana ten\\nana 5\\ndone\\n')", "Entry: ana ten\nSkipped: ana ten\nEntry: ana 5\nEntry: done\nAna: [5] average 5.0\nTop: Ana", hidden=True),
                T("dict", "_has('Dict') or _calls('dict') >= 1", True, hidden=True)],
         hints=["book.setdefault(name, []).append(mark)", "Loop over sorted(book)."]),
    task("advanced", "Word statistics", "Ask for a sentence (at least one word) and, ignoring case, print the number of words, the number of different words (use a set), the most common word with its count (first seen on a tie, counted with a dictionary) and the longest word (first on a tie):\n\n```\nSentence: The cat and the dog and the bird\nWords: 8\nDifferent: 5\nMost common: the (3)\nLongest: bird\n```",
         requirements=["Use a set and a dictionary."], constraints=TESTRULES, starter="", stdin="The cat and the dog and the bird\n",
         solution='words = input("Sentence: ").lower().split()\ncounts = {}\nfor w in words:\n    counts[w] = counts.get(w, 0) + 1\nprint("Words:", len(words))\nprint("Different:", len(set(words)))\ncommon = None\nfor w in counts:\n    if common is None or counts[w] > counts[common]:\n        common = w\nprint(f"Most common: {common} ({counts[common]})")\nlongest = words[0]\nfor w in words:\n    if len(w) > len(longest):\n        longest = w\nprint("Longest:", longest)',
         out="Sentence: The cat and the dog and the bird\nWords: 8\nDifferent: 5\nMost common: the (3)\nLongest: bird",
         tests=[T("case", "run_program('Hi hi HI there\\n')", "Sentence: Hi hi HI there\nWords: 4\nDifferent: 2\nMost common: hi (3)\nLongest: there", hidden=True),
                T("one", "run_program('solo\\n')", "Sentence: solo\nWords: 1\nDifferent: 1\nMost common: solo (1)\nLongest: solo", hidden=True),
                T("set", "_calls('set') >= 1 or _has('Set') or _has('SetComp')", True, hidden=True)],
         hints=["len(set(words))", "counts.get(w, 0) + 1"]),
    task("advanced", "Repair the grid report", "This program should build a numbered square grid and report on it. It has three bugs: every row is the same list, the reversed first row loses an item, and the sorted diagonal prints `None`. Fix it so it prints:\n\n```\nSize: 3\n[1, 2, 3]\n[4, 5, 6]\n[7, 8, 9]\nDiagonal: [1, 5, 9]\nFirst row reversed: [3, 2, 1]\nLargest first: [9, 5, 1]\n```",
         requirements=["Fix every bug; keep the nested loops."], constraints=TESTRULES, stdin="3\n",
         starter='size = int(input("Size: "))\ngrid = [[0] * size] * size\nfor r in range(size):\n    for c in range(size):\n        grid[r][c] = r * size + c + 1\nfor row in grid:\n    print(row)\ndiagonal = []\nfor i in range(size):\n    diagonal.append(grid[i][i])\nprint("Diagonal:", diagonal)\nprint("First row reversed:", grid[0][size:0:-1])\nranked = diagonal.sort(reverse=True)\nprint("Largest first:", ranked)\n',
         solution='size = int(input("Size: "))\ngrid = [[0] * size for _ in range(size)]\nfor r in range(size):\n    for c in range(size):\n        grid[r][c] = r * size + c + 1\nfor row in grid:\n    print(row)\ndiagonal = []\nfor i in range(size):\n    diagonal.append(grid[i][i])\nprint("Diagonal:", diagonal)\nprint("First row reversed:", grid[0][::-1])\nranked = sorted(diagonal, reverse=True)\nprint("Largest first:", ranked)',
         out="Size: 3\n[1, 2, 3]\n[4, 5, 6]\n[7, 8, 9]\nDiagonal: [1, 5, 9]\nFirst row reversed: [3, 2, 1]\nLargest first: [9, 5, 1]",
         tests=[T("two", "run_program('2\\n')", "Size: 2\n[1, 2]\n[3, 4]\nDiagonal: [1, 4]\nFirst row reversed: [2, 1]\nLargest first: [4, 1]", hidden=True),
                T("one", "run_program('1\\n')", "Size: 1\n[1]\nDiagonal: [1]\nFirst row reversed: [1]\nLargest first: [1]", hidden=True)],
         hints=["Build each row separately.", "[::-1] reverses; sorted() returns the list."]),
]

PROJECT = project(
    "Student management system",
    "Build a command-driven student manager. Teachers add students, record marks, list everyone, look a student up, remove students and print a class report. It brings Module 8 together: a dictionary of lists for the data, a tuple of commands, slicing for the command's arguments, sorting, and list and dictionary comprehensions for the report.",
    objectives=[
        "Store records in a dictionary whose values are lists.",
        "Parse commands with `split()` and slicing.",
        "Use dictionary methods such as `pop()` with a default.",
        "Build the class report with list and dictionary comprehensions.",
    ],
    requirements=[
        "Starts with a docstring and has at least three comments.",
        "Constants `WIDTH = 32`, `PASS_MARK = 50` and the tuple `COMMANDS = (\"add\", \"mark\", \"list\", \"find\", \"remove\", \"report\", \"help\", \"quit\")`.",
        "Prints the title ` STUDENT MANAGER ` centred in `WIDTH` with `=` fill between `=` borders, then `Commands: ` and the commands joined with `, `.",
        "Stores students in a dictionary: title-cased name → list of marks.",
        "Reads commands with the prompt `> ` until `quit`; blank lines are ignored; the command word is case-insensitive and its arguments are `parts[1:]`.",
        "`add NAME` prints `Added NAME` or `NAME is already registered`.",
        "`mark NAME N` adds a whole-number mark from 0 to 100 (`Mark N added for NAME`); otherwise `Marks are whole numbers from 0 to 100`, or `No student called NAME`.",
        "`list` prints each student alphabetically as `NAME: [marks] average A` (1 decimal) or `NAME: no marks`, or `No students yet`.",
        "`find NAME` prints `NAME: C marks, best B, average A, pass/fail` (pass is an average of at least PASS_MARK), or `NAME: no marks yet`, or `No student called NAME`.",
        "`remove NAME` prints `Removed NAME` or `No student called NAME` (use `pop()` with a default).",
        "`report` prints `Students with marks: N`, `Passed: ` and the passing names sorted (or `none`), `Class average: A` over every mark, and `Top student: NAME (A)` (first alphabetically on a tie); or `No marks yet`. Use a dictionary comprehension for the averages and list comprehensions for the passing names and all marks.",
        "`help` repeats the commands line; anything else prints `Unknown command, type help`.",
        "On `quit`, prints `Goodbye` and the border.",
    ],
    features=[
        "Add and remove students.",
        "Record and validate marks.",
        "Alphabetical list and single-student look-up.",
        "Class report with pass list, averages and top student.",
    ],
    steps=[
        "Create `students.py`: a docstring and the constants.",
        "Print the title block and the commands line.",
        "Create the empty dictionary and the `while True` loop that reads and splits each command.",
        "Handle `quit`, `help` and `add`.",
        "Handle `mark` with its validation, then `list` and `find`.",
        "Handle `remove` with `pop(name, None)`.",
        "Write `report` with a dictionary comprehension for the averages and list comprehensions for the passing names and all marks.",
        "Test every command, including the error messages, an empty system and a tie for top student.",
    ],
    expected=D('''
        ================================
        ======= STUDENT MANAGER ========
        ================================
        Commands: add, mark, list, find, remove, report, help, quit
        > add ana
        Added Ana
        > add Ben
        Added Ben
        > add ana
        Ana is already registered
        > mark ana 72
        Mark 72 added for Ana
        > mark Ana 91
        Mark 91 added for Ana
        > mark ben 45
        Mark 45 added for Ben
        > mark cy 50
        No student called Cy
        > mark ben 101
        Marks are whole numbers from 0 to 100
        > list
        Ana: [72, 91] average 81.5
        Ben: [45] average 45.0
        > find ana
        Ana: 2 marks, best 91, average 81.5, pass
        > report
        Students with marks: 2
        Passed: Ana
        Class average: 69.3
        Top student: Ana (81.5)
        > remove ben
        Removed Ben
        > list
        Ana: [72, 91] average 81.5
        > fly
        Unknown command, type help
        > quit
        Goodbye
        ================================
    ''').rstrip("\n"),
    testing=[
        "Run with the sample commands and compare every line with the expected output.",
        "Type `report` and `list` before adding anyone: `No marks yet` and `No students yet`.",
        "Try `mark ana 101`, `mark ana x` and `mark zed 5`.",
        "Add two students with the same average: the report's top student is the first alphabetically.",
        "Type commands in capitals (`ADD ana`): they still work.",
        "Submit: sample tests check the first lines and the line count; hidden tests run other sessions and check the structure.",
    ],
    assessment=[
        "Correct output for the sample session (40%).",
        "Correct output for other sessions, including errors (25%).",
        "Dictionary of lists, tuple of commands, slicing and comprehensions used as required (20%).",
        "Docstring, comments, constants and clean layout (15%).",
        "Pass mark: all tests pass.",
    ],
    constraints=["Use only what Modules 1 to 8 taught."],
    stdin="add ana\nadd Ben\nadd ana\nmark ana 72\nmark Ana 91\nmark ben 45\nmark cy 50\nmark ben 101\nlist\nfind ana\nreport\nremove ben\nlist\nfly\nquit\n",
    starter='"""students.py: a student management system."""\n\n# Constants\nWIDTH = 32\nPASS_MARK = 50\nCOMMANDS = ("add", "mark", "list", "find", "remove", "report", "help", "quit")\n\n# Your code here\n',
    solution='''"""students.py: a student management system."""

# Constants
WIDTH = 32
PASS_MARK = 50
COMMANDS = ("add", "mark", "list", "find", "remove", "report", "help", "quit")

border = "=" * WIDTH
print(border)
print(f"{' STUDENT MANAGER ':=^{WIDTH}}")
print(border)
print("Commands:", ", ".join(COMMANDS))

# Each student's name maps to the list of their marks
students = {}

while True:
    parts = input("> ").split()
    if not parts:
        continue
    command = parts[0].lower()
    args = parts[1:]
    if command == "quit":
        break
    elif command == "help":
        print("Commands:", ", ".join(COMMANDS))
    elif command == "add" and len(args) == 1:
        name = args[0].title()
        if name in students:
            print(name, "is already registered")
        else:
            students[name] = []
            print("Added", name)
    elif command == "mark" and len(args) == 2:
        name = args[0].title()
        if name not in students:
            print("No student called", name)
        elif not args[1].isdigit() or int(args[1]) > 100:
            print("Marks are whole numbers from 0 to 100")
        else:
            mark = int(args[1])
            students[name].append(mark)
            print(f"Mark {mark} added for {name}")
    elif command == "list" and not args:
        if not students:
            print("No students yet")
        for name in sorted(students):
            marks = students[name]
            if marks:
                print(f"{name}: {marks} average {sum(marks) / len(marks):.1f}")
            else:
                print(f"{name}: no marks")
    elif command == "find" and len(args) == 1:
        name = args[0].title()
        if name not in students:
            print("No student called", name)
        elif not students[name]:
            print(f"{name}: no marks yet")
        else:
            marks = students[name]
            average = sum(marks) / len(marks)
            result = "pass" if average >= PASS_MARK else "fail"
            print(f"{name}: {len(marks)} marks, best {max(marks)}, average {average:.1f}, {result}")
    elif command == "remove" and len(args) == 1:
        name = args[0].title()
        if students.pop(name, None) is None:
            print("No student called", name)
        else:
            print("Removed", name)
    elif command == "report" and not args:
        # Averages only for students who have marks
        averages = {name: sum(m) / len(m) for name, m in students.items() if m}
        if not averages:
            print("No marks yet")
        else:
            passed = sorted([name for name, avg in averages.items() if avg >= PASS_MARK])
            all_marks = [mark for marks in students.values() for mark in marks]
            top = None
            for name in sorted(averages):
                if top is None or averages[name] > averages[top]:
                    top = name
            print("Students with marks:", len(averages))
            print("Passed:", ", ".join(passed) if passed else "none")
            print(f"Class average: {sum(all_marks) / len(all_marks):.1f}")
            print(f"Top student: {top} ({averages[top]:.1f})")
    else:
        print("Unknown command, type help")

print("Goodbye")
print(border)''',
    tests=[T("empty system", "run_program('list\\nreport\\nfind ana\\nquit\\n').split(chr(10))[4:]",
             ["> list", "No students yet", "> report", "No marks yet", "> find ana", "No student called Ana", "> quit", "Goodbye", "================================"], hidden=True),
           T("bad marks", "run_program('add ana\\nmark ana x\\nmark ana 100\\nmark ANA 0\\nfind ana\\nquit\\n').split(chr(10))[4:]",
             ["> add ana", "Added Ana", "> mark ana x", "Marks are whole numbers from 0 to 100", "> mark ana 100", "Mark 100 added for Ana", "> mark ANA 0", "Mark 0 added for Ana", "> find ana", "Ana: 2 marks, best 100, average 50.0, pass", "> quit", "Goodbye", "================================"], hidden=True),
           T("tie and none passed", "run_program('add zed\\nadd amy\\nmark zed 40\\nmark amy 40\\nreport\\nquit\\n').split(chr(10))[12:17]",
             ["> report", "Students with marks: 2", "Passed: none", "Class average: 40.0", "Top student: Amy (40.0)"], hidden=True),
           T("commands and blanks", "run_program('\\nHELP\\nADD bo\\nfind bo\\nremove bo\\nremove bo\\njump\\nquit\\n').split(chr(10))[4:]",
             ["> ", "> HELP", "Commands: add, mark, list, find, remove, report, help, quit", "> ADD bo", "Added Bo", "> find bo", "Bo: no marks yet", "> remove bo", "Removed Bo", "> remove bo", "No student called Bo", "> jump", "Unknown command, type help", "> quit", "Goodbye", "================================"], hidden=True),
           T("starts with a docstring", "isinstance(_tree().body[0], __import__('ast').Expr) and isinstance(_tree().body[0].value.value, str)", True, hidden=True),
           T("three comments", "_comments() >= 3", True, hidden=True),
           T("data structures", "_has('Dict') and _has('Tuple') and _has('Slice')", True, hidden=True),
           T("comprehensions", "_has('DictComp') and _has('ListComp')", True, hidden=True)],
    hints=["students = {} and students[name] = [] when added.", "args = parts[1:]", "averages = {name: sum(m) / len(m) for name, m in students.items() if m}"],
)

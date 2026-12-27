"""Module 12, lesson 7: Python standard library."""
from lib import *
from m11_l1_2 import INP, mk
from m12_l1_2 import MOD, imports

STORY = "the cat sat on the mat and the dog sat on the log"

L7 = lesson(
    title="Python standard library",
    minutes=45,
    objectives=[
        "Count and group things with `collections`.",
        "Combine and repeat sequences with `itertools`.",
        "Summarise numbers with `statistics`.",
        "Work with paths and copy files using `pathlib` and `shutil`.",
        "Format text with `string` and `textwrap`.",
    ],
    intro=P("""
        Python comes with "batteries included": over 200 modules that are installed with every copy of Python, no pip needed. Together they're the **standard library**.

        You've already used `math`, `random`, `datetime`, `sys`, `os`, `csv` and `json`. This lesson tours five more that save you writing code you'd otherwise write again and again.
    """),
    definition=P("""
        The **standard library** is the set of modules that ships with Python. Import any of them directly:

        ```
        from collections import Counter
        Counter("banana")      # Counter({'a': 3, 'n': 2, 'b': 1})
        ```

        The full list is in the official documentation at docs.python.org.
    """),
    why=P("""
        - **Always there**: no installing, works on every computer with Python.
        - **Tested**: used by millions of programs, so it's reliable.
        - **Less code**: one call replaces a loop you'd have to write and debug.
    """),
    how=P("""
        1. Describe the job: "count words", "average marks", "copy a file".
        2. Check whether a standard module does it (search the docs, or ask Pip).
        3. Import the module or just the name you need.
        4. Read its documentation with `help()` for details.
        5. Reach for pip only when the standard library doesn't cover it.
    """),
    syntax=dict(
        code=D('''
            from collections import Counter
            import statistics
            from pathlib import Path

            print(Counter("hello").most_common(1))
            print(statistics.mean([2, 4, 9]))
            print(Path("notes/day1.txt").suffix)
        '''),
        notes=[
            "Counter counts things.",
            "statistics summarises numbers.",
            "Path handles file paths.",
            "[('l', 2)]",
            "5",
            ".txt",
        ],
    ),
    explanation=[
        dict(heading="collections", body=P("""
            - `Counter(items)` counts each item; `.most_common(n)` gives the top n.
            - `defaultdict(list)` makes missing keys start as an empty list, ideal for grouping.
            - `namedtuple("Point", "x y")` makes small records with named fields.
            - `deque` is a list that's fast to add to and remove from at both ends.
        """)),
        dict(heading="itertools", body=P("""
            - `combinations(items, 2)`: every pair, order doesn't matter.
            - `permutations(items, 2)`: every ordered pair.
            - `product(a, b)`: every pairing of one from a and one from b.
            - `chain(a, b)`: one sequence after another.
            - `cycle(items)`: repeat forever (stop it yourself, e.g. with zip or islice).
            - `accumulate(nums)`: running totals.
        """)),
        dict(heading="statistics", body=P("""
            ```
            import statistics
            statistics.mean(marks)     # average
            statistics.median(marks)   # middle value
            statistics.mode(marks)     # most common
            statistics.stdev(marks)    # how spread out
            ```

            They raise `statistics.StatisticsError` for empty data.
        """)),
        dict(heading="pathlib and shutil", body=P("""
            ```
            from pathlib import Path
            p = Path("photos") / "cat.jpg"     # join with /
            p.name, p.stem, p.suffix          # 'cat.jpg', 'cat', '.jpg'
            p.exists(); p.read_text(); p.write_text("hi")
            sorted(Path("photos").glob("*.jpg"))

            import shutil
            shutil.copy("a.txt", "b.txt")      # copy a file
            shutil.move("b.txt", "old/")       # move or rename
            shutil.rmtree("old")               # delete a folder and everything in it
            ```
        """)),
        dict(heading="string and textwrap", body=P("""
            - `string.ascii_lowercase`, `string.digits`, `string.punctuation`: ready-made character sets.
            - `textwrap.wrap(text, width)`: a list of lines no wider than width.
            - `textwrap.fill(text, width)`: the same lines joined with newlines.
            - `textwrap.shorten(text, width)`: cut to fit, ending with `[...]`.
            - `textwrap.indent(text, "> ")`: put a prefix on every line.
        """)),
    ],
    examples=[
        example("Counting words", '''
            from collections import Counter

            words = "the cat sat on the mat the end".split()
            counts = Counter(words)
            print(counts["the"], counts["dog"])
            print(counts.most_common(2))
        ''', "3 0\n[('the', 3), ('cat', 1)]", [
            "Import just Counter.",
            "A list of words.",
            "Count every word.",
            "Missing items count as 0, no KeyError.",
            "The two most common; ties keep first-seen order.",
        ]),
        example("Grouping with defaultdict", '''
            from collections import defaultdict

            groups = defaultdict(list)
            for name in ["Ana", "Ben", "Amy", "Cy", "Bo"]:
                groups[name[0]].append(name)
            print(dict(groups))
        ''', "{'A': ['Ana', 'Amy'], 'B': ['Ben', 'Bo'], 'C': ['Cy']}", [
            "defaultdict makes missing keys for us.",
            "Each new key starts as an empty list.",
            "For each name...",
            "...add it to the list for its first letter.",
            "Show it as an ordinary dictionary.",
        ]),
        example("Pairs and running totals", '''
            from itertools import combinations, accumulate

            teams = ["Red", "Blue", "Gold"]
            for a, b in combinations(teams, 2):
                print(a, "v", b)
            print(list(accumulate([5, 3, 8])))
        ''', "Red v Blue\nRed v Gold\nBlue v Gold\n[5, 8, 16]", [
            "Two itertools functions.",
            "Three teams.",
            "Every pair plays once...",
            "...print each match.",
            "Running totals: 5, 5+3, 5+3+8.",
        ]),
        example("Summarising marks", '''
            import statistics

            marks = [72, 85, 64, 85, 90]
            print(statistics.mean(marks))
            print(statistics.median(marks))
            print(statistics.mode(marks))
        ''', "79.2\n85\n85", [
            "The statistics module.",
            "Some marks.",
            "The average.",
            "The middle value once sorted.",
            "The most common value.",
        ]),
        example("Paths and wrapping", '''
            from pathlib import Path
            import textwrap

            p = Path("reports") / "march.csv"
            print(p.name, p.stem, p.suffix)
            print(textwrap.fill("Python ships with many useful modules", width=16))
        ''', "march.csv march .csv\nPython ships\nwith many useful\nmodules", [
            "Path objects.",
            "Text wrapping.",
            "Join folder and file with /.",
            "Its parts: name, name without extension, extension.",
            "Lines of at most 16 characters.",
        ]),
    ],
    applications=[
        dict(title="Reports", body="Counter and statistics turn raw data into summaries."),
        dict(title="Tournaments", body="itertools.combinations builds fixture lists."),
        dict(title="File tools", body="pathlib and shutil organise, copy and back up files."),
        dict(title="Text output", body="textwrap keeps messages tidy in a terminal."),
    ],
    comparison=dict(
        title="By hand versus the standard library",
        intro="Same result, less code.",
        columns=["Job", "By hand", "Standard library"],
        rows=[
            ["Count items", "a dict and a loop", "Counter(items)"],
            ["Average", "sum(x) / len(x)", "statistics.mean(x)"],
            ["All pairs", "two nested loops", "combinations(x, 2)"],
            ["File extension", "split on the last dot", "Path(name).suffix"],
        ],
    ),
    mistakes=[
        mistake("Forgetting to import from the module", '''
            counts = Counter(words)      # NameError
        ''', '''
            from collections import Counter
            counts = Counter(words)
        ''', "Standard modules still need importing."),
        mistake("Statistics on empty data", '''
            statistics.mean([])          # StatisticsError
        ''', '''
            if marks:
                print(statistics.mean(marks))
        ''', "Check there is data first."),
        mistake("An endless cycle", '''
            for colour in cycle(["red", "blue"]):
                print(colour)            # never stops
        ''', '''
            for colour, n in zip(cycle(["red", "blue"]), range(4)):
                print(colour)
        ''', "Stop cycle with zip, islice or break."),
        mistake("rmtree on the wrong folder", '''
            shutil.rmtree(folder)        # what if folder is "."?
        ''', '''
            if folder == "backup_old":
                shutil.rmtree(folder)
        ''', "rmtree deletes everything with no undo: check first."),
    ],
    best=[
        "Look in the standard library before writing it yourself or installing a package.",
        "Import the specific names you use: from collections import Counter.",
        "Prefer pathlib for new code that handles paths.",
        "Guard statistics calls against empty data.",
        "Treat shutil.rmtree with great care.",
    ],
    summary=[
        "collections: Counter, defaultdict, namedtuple, deque.",
        "itertools: combinations, permutations, product, chain, cycle, accumulate.",
        "statistics: mean, median, mode, stdev.",
        "pathlib for paths, shutil for copying, moving and deleting.",
        "string for character sets, textwrap for tidy text.",
    ],
    quiz=[
        output('''
            from collections import Counter
            print(Counter("banana").most_common(1))
        ''', ["[('a', 3)]", "[('b', 1)]", "{'a': 3}"], 0, "a appears 3 times.",
            whys={1: "b appears only once.", 2: "most_common returns a list of pairs."}, topic="collections"),
        output('''
            from itertools import combinations
            print(len(list(combinations([1, 2, 3, 4], 2))))
        ''', ["6", "12", "16"], 0, "4 items make 6 unordered pairs.",
            whys={1: "That's permutations: order matters there.", 2: "That's product with itself."}, topic="itertools"),
        output('''
            import statistics
            print(statistics.median([3, 1, 4, 1, 5]))
        ''', ["3", "2.8", "1"], 0, "Sorted: 1 1 3 4 5; the middle is 3.",
            whys={1: "That's the mean.", 2: "That's the mode."}, topic="statistics"),
        output('''
            from pathlib import Path
            print(Path("music/song.mp3").stem)
        ''', ["song", "song.mp3", ".mp3"], 0, "stem is the name without its extension.",
            whys={1: "That's name.", 2: "That's suffix."}, topic="pathlib and shutil"),
        output('''
            import textwrap
            print(textwrap.wrap("one two three four", width=9))
        ''', ["['one two', 'three', 'four']", "['one two three four']", "['one', 'two', 'three', 'four']"], 0, "Each line holds at most 9 characters.",
            whys={1: "The text is wider than 9.", 2: "\"one two\" fits in 9."}, topic="string and textwrap"),
        choice("Which tool gives every ordered pair from a list?", ["itertools.permutations", "itertools.combinations", "itertools.chain", "collections.Counter"], 0,
               "Ordered means (a, b) and (b, a) both appear.", whys={1: "combinations ignores order.", 2: "chain joins sequences.", 3: "Counter counts."}, topic="itertools"),
        choice("What does `string.digits` contain?", ["'0123456789'", "[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]", "'0-9'", "10"], 0,
               "A string of the ten digit characters.", whys={1: "It's a string, not a list.", 2: "It lists every digit.", 3: "It's text, not a count."}, topic="string and textwrap"),
        error('''
            import statistics
            marks = []
            print(statistics.mean(marks))
        ''', 2, "There is no average of no numbers.", raises="statistics.StatisticsError", topic="statistics"),
        blanks("Complete the code so it groups words by length and prints `{3: ['cat', 'dog'], 4: ['bird']}`.", '''
            from collections import ___
            groups = defaultdict(___)
            for w in ["cat", "bird", "dog"]:
                groups[len(w)].append(w)
            print(dict(groups))
        ''', ["defaultdict", "list", "Counter", "dict"], ["defaultdict", "list"], "defaultdict(list) starts each key as [].", expect="{3: ['cat', 'dog'], 4: ['bird']}", topic="collections"),
        match([["Counter", "collections"], ["accumulate", "itertools"], ["stdev", "statistics"], ["copy", "shutil"]],
              prompt="Match each tool to its module.", topic="pathlib and shutil"),
        write("Use `Counter` to print the most common letter in `\"mississippi\"` and its count, like `i 4`. (i and s both appear 4 times; i comes first.)", "i 4", '''
            from collections import Counter
            letter, count = Counter("mississippi").most_common(1)[0]
            print(letter, count)
        ''', "most_common(1)[0] is a (letter, count) pair.", topic="collections"),
        arrange("Arrange the lines so the program prints `Ana v Ben` then `Ana v Cy` then `Ben v Cy`.", ["from itertools import combinations", 'players = ["Ana", "Ben", "Cy"]', "for a, b in combinations(players, 2):", '    print(a, "v", b)'],
                "Import, data, loop, print.", expect="Ana v Ben\nAna v Cy\nBen v Cy", topic="itertools"),
    ],
    tasks=[
        task("easy", "Word counter", "Use `Counter` to print the three most common words in STORY, one per line as `WORD: COUNT`:\n\n```\nthe: 4\nsat: 2\non: 2\n```",
             requirements=["Use Counter.most_common."], constraints=MOD, starter=f'STORY = "{STORY}"\n',
             solution=f'from collections import Counter\n\nSTORY = "{STORY}"\nfor word, count in Counter(STORY.split()).most_common(3):\n    print(f"{{word}}: {{count}}")', out="the: 4\nsat: 2\non: 2", tests=[T("Counter", "'Counter' in _SOURCE and _calls('most_common') >= 1", True, hidden=True)], hints=["Counter(STORY.split())", ".most_common(3) gives (word, count) pairs."]),
        task("easy", "Class average", "Use the `statistics` module to print the mean, median and highest-scoring mode of MARKS:\n\n```\nMean: 74\nMedian: 70.0\nMode: 65\n```",
             requirements=["Use statistics.mean, median and mode."], constraints=MOD, starter="MARKS = [65, 80, 72, 65, 90, 68, 65, 87]\n",
             solution='import statistics\n\nMARKS = [65, 80, 72, 65, 90, 68, 65, 87]\nprint("Mean:", statistics.mean(MARKS))\nprint("Median:", statistics.median(MARKS))\nprint("Mode:", statistics.mode(MARKS))', out="Mean: 74\nMedian: 70.0\nMode: 65", tests=[imports("statistics")], hints=["import statistics", "statistics.median(MARKS)"]),
        task("easy", "File name parts", "For each path in PATHS, use `Path` to print its name, stem and suffix separated by ` | `:\n\n```\nholiday.jpg | holiday | .jpg\nnotes.txt | notes | .txt\nREADME | README |\n```",
             requirements=["Use pathlib.Path."], constraints=MOD, starter='PATHS = ["photos/holiday.jpg", "school/notes.txt", "README"]\n',
             solution='from pathlib import Path\n\nPATHS = ["photos/holiday.jpg", "school/notes.txt", "README"]\nfor text in PATHS:\n    p = Path(text)\n    print(" | ".join([p.name, p.stem, p.suffix]).rstrip())', out="holiday.jpg | holiday | .jpg\nnotes.txt | notes | .txt\nREADME | README |", tests=[T("Path", "'Path' in _SOURCE", True, hidden=True)], hints=["p.name, p.stem, p.suffix", "README has no suffix, so strip the trailing space."]),
        task("easy", "All the matches", "Use `itertools.combinations` to print every match between the TEAMS, then the number of matches:\n\n```\nLions v Tigers\nLions v Bears\nTigers v Bears\n3 matches\n```",
             requirements=["Use combinations."], constraints=MOD, starter='TEAMS = ["Lions", "Tigers", "Bears"]\n',
             solution='from itertools import combinations\n\nTEAMS = ["Lions", "Tigers", "Bears"]\nmatches = list(combinations(TEAMS, 2))\nfor a, b in matches:\n    print(a, "v", b)\nprint(len(matches), "matches")', out="Lions v Tigers\nLions v Bears\nTigers v Bears\n3 matches", tests=[T("combinations", "_calls('combinations') >= 1", True, hidden=True)], hints=["combinations(TEAMS, 2)", "Turn it into a list to count it."]),
        task("easy", "Tidy paragraph", "Use `textwrap.fill` to print TEXT in lines of at most 20 characters:\n\n```\nThe standard library\nis full of useful\ntools that save you\ntime.\n```",
             requirements=["Use textwrap.fill."], constraints=MOD, starter='TEXT = "The standard library is full of useful tools that save you time."\n',
             solution='import textwrap\n\nTEXT = "The standard library is full of useful tools that save you time."\nprint(textwrap.fill(TEXT, width=20))', out="The standard library\nis full of useful\ntools that save you\ntime.", tests=[T("fill", "_calls('fill') >= 1", True, hidden=True)], hints=["import textwrap", "textwrap.fill(TEXT, width=20)"]),
        task("intermediate", "Group by first letter", "Use `defaultdict(list)` to group NAMES by first letter, then print the groups in alphabetical order:\n\n```\nA: Ana, Amir\nB: Ben\nC: Cleo, Cy, Cal\n```",
             requirements=["Use defaultdict."], constraints=MOD, starter='NAMES = ["Cleo", "Ana", "Ben", "Cy", "Amir", "Cal"]\n',
             solution='from collections import defaultdict\n\nNAMES = ["Cleo", "Ana", "Ben", "Cy", "Amir", "Cal"]\ngroups = defaultdict(list)\nfor name in NAMES:\n    groups[name[0]].append(name)\nfor letter in sorted(groups):\n    print(f"{letter}: {\', \'.join(groups[letter])}")', out="A: Ana, Amir\nB: Ben\nC: Cleo, Cy, Cal", tests=[T("defaultdict", "'defaultdict' in _SOURCE", True, hidden=True)], hints=["groups[name[0]].append(name)", "sorted(groups) gives the letters in order."]),
        task("intermediate", "Running balance", "Use `itertools.accumulate` to print the balance after each transaction in MOVES, starting from 0:\n\n```\n+20 -> 20\n-5 -> 15\n+12 -> 27\n-30 -> -3\n```",
             requirements=["Use accumulate."], constraints=MOD, starter="MOVES = [20, -5, 12, -30]\n",
             solution='from itertools import accumulate\n\nMOVES = [20, -5, 12, -30]\nfor move, balance in zip(MOVES, accumulate(MOVES)):\n    print(f"{move:+} -> {balance}")', out="+20 -> 20\n-5 -> 15\n+12 -> 27\n-30 -> -3", tests=[T("accumulate", "_calls('accumulate') >= 1", True, hidden=True)], hints=["zip the moves with their running totals.", "f\"{move:+}\" shows the sign."]),
        task("intermediate", "Menu deals", "Use `itertools.product` to print every main-and-drink deal with its total price:\n\n```\nPasta + Juice: £6.50\nPasta + Tea: £6.20\nSoup + Juice: £5.00\nSoup + Tea: £4.70\n```",
             requirements=["Use product."], constraints=MOD, starter='MAINS = {"Pasta": 5.0, "Soup": 3.5}\nDRINKS = {"Juice": 1.5, "Tea": 1.2}\n',
             solution='from itertools import product\n\nMAINS = {"Pasta": 5.0, "Soup": 3.5}\nDRINKS = {"Juice": 1.5, "Tea": 1.2}\nfor main, drink in product(MAINS, DRINKS):\n    print(f"{main} + {drink}: £{MAINS[main] + DRINKS[drink]:.2f}")', out="Pasta + Juice: £6.50\nPasta + Tea: £6.20\nSoup + Juice: £5.00\nSoup + Tea: £4.70", tests=[T("product", "_calls('product') >= 1", True, hidden=True)], hints=["product(MAINS, DRINKS) pairs every key with every key.", ":.2f for prices."]),
        task("intermediate", "Organise by type", "The `inbox` folder has mixed files. Use pathlib and shutil to move each file into a subfolder named after its extension (without the dot). Then print each subfolder and its files, sorted:\n\n```\njpg: cat.jpg, dog.jpg\npdf: essay.pdf\ntxt: list.txt, notes.txt\n```",
             requirements=["Use Path.iterdir (or glob) and shutil.move."], constraints=MOD,
             starter='# Setup: an inbox of mixed files\nimport shutil\nfrom pathlib import Path\nshutil.rmtree("inbox", ignore_errors=True)\nPath("inbox").mkdir()\nfor name in ["cat.jpg", "notes.txt", "essay.pdf", "dog.jpg", "list.txt"]:\n    (Path("inbox") / name).write_text("x")\n\n',
             solution='# Setup: an inbox of mixed files\nimport shutil\nfrom pathlib import Path\nshutil.rmtree("inbox", ignore_errors=True)\nPath("inbox").mkdir()\nfor name in ["cat.jpg", "notes.txt", "essay.pdf", "dog.jpg", "list.txt"]:\n    (Path("inbox") / name).write_text("x")\n\ninbox = Path("inbox")\nfor item in sorted(inbox.iterdir()):\n    if item.is_file():\n        folder = inbox / item.suffix[1:]\n        folder.mkdir(exist_ok=True)\n        shutil.move(str(item), str(folder / item.name))\nfor folder in sorted(inbox.iterdir()):\n    names = sorted(p.name for p in folder.iterdir())\n    print(f"{folder.name}: {\', \'.join(names)}")',
             out="jpg: cat.jpg, dog.jpg\npdf: essay.pdf\ntxt: list.txt, notes.txt", tests=[T("moved", "sorted(str(p.relative_to('inbox')) for p in Path('inbox').rglob('*') if p.is_file())", ["jpg/cat.jpg", "jpg/dog.jpg", "pdf/essay.pdf", "txt/list.txt", "txt/notes.txt"], hidden=True)], hints=["item.suffix[1:] drops the dot.", "Make the folder with mkdir(exist_ok=True) before moving."]),
        task("intermediate", "Points with names", "Use `namedtuple` to make a `City` with fields name, x and y. Build the CITIES, then print the one furthest right and the one furthest down (largest y):\n\n```\nFurthest right: Eastford (9, 2)\nFurthest down: Southby (4, 8)\n```",
             requirements=["Use collections.namedtuple and max with a key."], constraints=MOD, starter='CITIES = [("Westham", 1, 3), ("Eastford", 9, 2), ("Southby", 4, 8)]\n',
             solution='from collections import namedtuple\n\nCity = namedtuple("City", "name x y")\nCITIES = [("Westham", 1, 3), ("Eastford", 9, 2), ("Southby", 4, 8)]\ncities = [City(*c) for c in CITIES]\nright = max(cities, key=lambda c: c.x)\ndown = max(cities, key=lambda c: c.y)\nprint(f"Furthest right: {right.name} ({right.x}, {right.y})")\nprint(f"Furthest down: {down.name} ({down.x}, {down.y})")',
             out="Furthest right: Eastford (9, 2)\nFurthest down: Southby (4, 8)", tests=[T("fields", "City._fields", ["name", "x", "y"], hidden=True)], hints=["City = namedtuple(\"City\", \"name x y\")", "max(cities, key=lambda c: c.x)"]),
        task("advanced", "Backup with a date stamp", "Copy every `.txt` file in `work` into a new `backup` folder, adding `_v1` before the extension (`plan.txt` → `plan_v1.txt`). Skip other files. Print each copy and the total size copied in bytes:\n\n```\nplan.txt -> backup/plan_v1.txt\ntodo.txt -> backup/todo_v1.txt\nCopied 2 files, 24 bytes\n```",
             requirements=["Use Path.glob, shutil.copy and Path.stat().st_size."], constraints=MOD,
             starter='# Setup: a work folder\nimport shutil\nfrom pathlib import Path\nshutil.rmtree("work", ignore_errors=True)\nshutil.rmtree("backup", ignore_errors=True)\nPath("work").mkdir()\nPath("work/plan.txt").write_text("Finish Module 12\\n")\nPath("work/todo.txt").write_text("Revise\\n")\nPath("work/photo.png").write_text("not text")\n\n',
             solution='# Setup: a work folder\nimport shutil\nfrom pathlib import Path\nshutil.rmtree("work", ignore_errors=True)\nshutil.rmtree("backup", ignore_errors=True)\nPath("work").mkdir()\nPath("work/plan.txt").write_text("Finish Module 12\\n")\nPath("work/todo.txt").write_text("Revise\\n")\nPath("work/photo.png").write_text("not text")\n\nbackup = Path("backup")\nbackup.mkdir(exist_ok=True)\ntotal = 0\ncount = 0\nfor src in sorted(Path("work").glob("*.txt")):\n    dest = backup / f"{src.stem}_v1{src.suffix}"\n    shutil.copy(src, dest)\n    total += src.stat().st_size\n    count += 1\n    print(f"{src.name} -> {dest.as_posix()}")\nprint(f"Copied {count} files, {total} bytes")',
             out="plan.txt -> backup/plan_v1.txt\ntodo.txt -> backup/todo_v1.txt\nCopied 2 files, 24 bytes", tests=[T("backup", "sorted(p.name for p in Path('backup').iterdir())", ["plan_v1.txt", "todo_v1.txt"], hidden=True), T("kept", "Path('work/plan.txt').exists()", True, hidden=True)], hints=["sorted(Path(\"work\").glob(\"*.txt\"))", "f\"{src.stem}_v1{src.suffix}\""]),
        task("advanced", "Rota", "Use `itertools.cycle` to give out the JOBS to the PEOPLE in turn for 7 days (job 1 to person 1 on Monday, then everyone moves on one job each day). Print one line per day:\n\n```\nMon: Ana=dishes, Ben=bins, Cy=hoover\nTue: Ana=bins, Ben=hoover, Cy=dishes\nWed: Ana=hoover, Ben=dishes, Cy=bins\nThu: Ana=dishes, Ben=bins, Cy=hoover\nFri: Ana=bins, Ben=hoover, Cy=dishes\nSat: Ana=hoover, Ben=dishes, Cy=bins\nSun: Ana=dishes, Ben=bins, Cy=hoover\n```",
             requirements=["Use cycle and islice (or zip) so nothing runs forever."], constraints=MOD, starter='PEOPLE = ["Ana", "Ben", "Cy"]\nJOBS = ["dishes", "bins", "hoover"]\nDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]\n',
             solution='from itertools import cycle, islice\n\nPEOPLE = ["Ana", "Ben", "Cy"]\nJOBS = ["dishes", "bins", "hoover"]\nDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]\nfor n, day in enumerate(DAYS):\n    jobs = islice(cycle(JOBS), n, n + len(PEOPLE))\n    pairs = [f"{person}={job}" for person, job in zip(PEOPLE, jobs)]\n    print(f"{day}: {\', \'.join(pairs)}")',
             out="Mon: Ana=dishes, Ben=bins, Cy=hoover\nTue: Ana=bins, Ben=hoover, Cy=dishes\nWed: Ana=hoover, Ben=dishes, Cy=bins\nThu: Ana=dishes, Ben=bins, Cy=hoover\nFri: Ana=bins, Ben=hoover, Cy=dishes\nSat: Ana=hoover, Ben=dishes, Cy=bins\nSun: Ana=dishes, Ben=bins, Cy=hoover", tests=[T("cycle", "_calls('cycle') >= 1", True, hidden=True)], hints=["islice(cycle(JOBS), n, n + 3) starts n jobs along.", "zip pairs people with jobs."]),
        task("advanced", "Password checker", "Write `strength(pw)` returning a score from 0 to 4: one point each for a lower-case letter, an upper-case letter, a digit and a punctuation mark (use the `string` module's sets). Print each password's score, plus `weak` (0–2) or `strong` (3–4):\n\n```\nsunshine: 1 weak\nSunshine7: 3 strong\nSun!shine7: 4 strong\n1234: 1 weak\n```",
             requirements=["Use string.ascii_lowercase, ascii_uppercase, digits and punctuation."], constraints=MOD, starter='PASSWORDS = ["sunshine", "Sunshine7", "Sun!shine7", "1234"]\n',
             solution='import string\n\nPASSWORDS = ["sunshine", "Sunshine7", "Sun!shine7", "1234"]\n\n\ndef strength(pw):\n    sets = [string.ascii_lowercase, string.ascii_uppercase, string.digits, string.punctuation]\n    return sum(1 for chars in sets if any(ch in chars for ch in pw))\n\n\nfor pw in PASSWORDS:\n    score = strength(pw)\n    print(pw + ":", score, "strong" if score >= 3 else "weak")',
             out="sunshine: 1 weak\nSunshine7: 3 strong\nSun!shine7: 4 strong\n1234: 1 weak", tests=[T("more", "[strength(''), strength('A#'), strength('aZ9?')]", [0, 2, 4], hidden=True), T("string", "'string.punctuation' in _SOURCE", True, hidden=True)], hints=["any(ch in chars for ch in pw) checks one set.", "Add one per set that matched."]),
        task("debugging", "Fix: missing import", "The program uses `Counter` without importing it. Add the import:\n\n```\n[('red', 2)]\n```",
             requirements=["Import Counter from collections."], constraints=MOD, starter='votes = ["red", "blue", "red"]\nprint(Counter(votes).most_common(1))\n',
             solution='from collections import Counter\n\nvotes = ["red", "blue", "red"]\nprint(Counter(votes).most_common(1))', out="[('red', 2)]", hints=["Counter lives in collections.", "from collections import Counter"]),
        task("debugging", "Fix: empty data", "The program crashes when a class has no marks. Print `No marks` for an empty list instead:\n\n```\nRed: 75\nBlue: No marks\nGreen: 62.5\n```",
             requirements=["Keep statistics.mean."], constraints=MOD, starter='import statistics\n\nCLASSES = {"Red": [70, 80], "Blue": [], "Green": [60, 65]}\nfor name, marks in CLASSES.items():\n    print(f"{name}: {statistics.mean(marks)}")\n',
             solution='import statistics\n\nCLASSES = {"Red": [70, 80], "Blue": [], "Green": [60, 65]}\nfor name, marks in CLASSES.items():\n    if marks:\n        print(f"{name}: {statistics.mean(marks)}")\n    else:\n        print(f"{name}: No marks")', out="Red: 75\nBlue: No marks\nGreen: 62.5", hints=["An empty list is False.", "Check before calling mean."]),
        task("real-world", "Survey report", "Read answers until `done` (each is a favourite subject). Then print the number of answers, the top 3 subjects with counts and a bar of `#` per vote, and the subjects nobody else chose (once only), sorted. Blank answers are ignored; answers are compared in lower case:\n\n```\nSubject: maths\nSubject: Art\nSubject: maths\nSubject:\nSubject: science\nSubject: art\nSubject: MATHS\nSubject: music\nSubject: done\n7 answers\nmaths  3 ###\nart    2 ##\nscience 1 #\nOnly once: music, science\n```",
             requirements=["Use Counter."], constraints=MOD + INP, stdin="maths\nArt\nmaths\n\nscience\nart\nMATHS\nmusic\ndone\n", starter="",
             solution='from collections import Counter\n\ncounts = Counter()\nwhile True:\n    answer = input("Subject: ").strip().lower()\n    if answer == "done":\n        break\n    if answer:\n        counts[answer] += 1\nprint(sum(counts.values()), "answers")\nfor subject, n in counts.most_common(3):\n    print(f"{subject:<6} {n} {\'#\' * n}")\nonce = sorted(s for s, n in counts.items() if n == 1)\nprint("Only once:", ", ".join(once))',
             out="Subject: maths\nSubject: Art\nSubject: maths\nSubject:\nSubject: science\nSubject: art\nSubject: MATHS\nSubject: music\nSubject: done\n7 answers\nmaths  3 ###\nart    2 ##\nscience 1 #\nOnly once: music, science", sample_lines=2,
             tests=[T("small", "run_program('pe\\npe\\ndone\\n').split(chr(10))[-3:-1]", ["2 answers", "pe     2 ##"], hidden=True)], hints=["counts[answer] += 1 works on a Counter even for new keys.", "most_common(3) gives the top three."]),
    ],
    challenge=challenge("Intermediate", "Letter frequency",
        "Count only the letters in TEXT (lower case, ignoring spaces and punctuation, using `string.ascii_lowercase`) and print the top 4 as a bar chart:\n\n```\ne #######\nt ######\nh ####\no ###\n```",
        requirements=["Use Counter and string.ascii_lowercase."], constraints=MOD, starter='TEXT = "The tortoise ate the hot cheese!"\n',
        solution='import string\nfrom collections import Counter\n\nTEXT = "The tortoise ate the hot cheese!"\ncounts = Counter(ch for ch in TEXT.lower() if ch in string.ascii_lowercase)\nfor letter, n in counts.most_common(4):\n    print(letter, "#" * n)',
        out="e #######\nt ######\nh ####\no ###", tests=[T("Counter", "'Counter' in _SOURCE", True, hidden=True)], hints=["Keep only characters in string.ascii_lowercase.", "most_common(4)"]),
)

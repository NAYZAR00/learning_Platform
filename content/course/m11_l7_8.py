"""Module 11, lessons 7-8: CSV files and JSON files."""
from lib import *
from m11_l1_2 import FILE, INP, mk
from m11_l3_4 import wrote

TOOLS = ["`import csv` and `import json` load Python's ready-made tools; Module 12 explains import fully."]
CSVC = FILE + TOOLS
USES_CSV = "'csv.' in _SOURCE"
USES_JSON = "'json.' in _SOURCE"

def jfile(name, value):
    return T(f"{name} data", f"__import__('json').loads(_file({name!r}))", value, hidden=True)

PEOPLE = "name,age,city\nAna,12,Leeds\nBen,14,York\nCy,13,Leeds\n"

L7 = lesson(
    title="CSV files",
    minutes=45,
    objectives=[
        "Describe the CSV format: rows of comma-separated values.",
        "Read rows with `csv.reader` and skip the header.",
        "Write rows with `csv.writer`.",
        "Use `DictReader` and `DictWriter` to work with column names.",
        "Convert text values to numbers.",
    ],
    intro=P("""
        Spreadsheets, bank statements, school registers, sports results: a huge amount of the world's data travels as **CSV** files.

        A CSV file is just text, so you could split each line on commas yourself. But values can contain commas, quotes and even newlines. Python's `csv` module handles all of that for you.
    """),
    definition=P("""
        **CSV** (comma-separated values) is a text format for tables. Each line is a **row**; commas separate the **columns**; the first row is usually a **header** naming them:

        ```
        name,age,city
        Ana,12,Leeds
        Ben,14,York
        ```

        `import csv` gives you `csv.reader`, `csv.writer`, `csv.DictReader` and `csv.DictWriter`.
    """),
    why=P("""
        - **Everywhere**: every spreadsheet app can open and save CSV.
        - **Simple**: plain text you can read in any editor.
        - **Safe parsing**: the csv module handles quotes and commas inside values correctly.
    """),
    how=P("""
        1. Open the file with `newline=""`, as the csv module asks: it handles line endings itself.
        2. `csv.reader(f)` gives each row as a **list of strings**.
        3. `csv.writer(f)` has `writerow(list)` and `writerows(list_of_lists)`.
        4. Everything read from a CSV is text: convert numbers with `int()` or `float()`.
        5. `DictReader` uses the header to give each row as a dictionary.
    """),
    syntax=dict(
        code=D('''
            import csv

            with open("team.csv", "w", encoding="utf-8", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["name", "goals"])
                writer.writerow(["Ana", 3])

            with open("team.csv", encoding="utf-8", newline="") as f:
                for row in csv.reader(f):
                    print(row)
        '''),
        notes=[
            "Load the csv tools.",
            "Open for writing, with newline=\"\".",
            "A writer for this file.",
            "The header row.",
            "A data row; the number becomes text.",
            "Open for reading.",
            "Each row...",
            "...is a list of strings.",
        ],
    ),
    explanation=[
        dict(heading="What a CSV file is", body=P("""
            ```
            item,price,qty
            pen,1.20,3
            "notebook, A4",2.50,1
            ```

            - One row per line, commas between values.
            - A value containing a comma is wrapped in quotes.
            - Usually a header row first.
        """)),
        dict(heading="csv.reader", body=P("""
            ```
            with open("shop.csv", encoding="utf-8", newline="") as f:
                reader = csv.reader(f)
                header = next(reader)       # skip the header
                for row in reader:
                    print(row[0], row[1])
            ```

            Each row is a list: `['pen', '1.20', '3']`. `next(reader)` takes one row, which is handy for the header.
        """)),
        dict(heading="csv.writer", body=P("""
            ```
            with open("out.csv", "w", encoding="utf-8", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["item", "price"])
                writer.writerows([["pen", 1.2], ["ink", 3]])
            ```

            Give `writerow()` a **list**. Values are turned into text, and quotes are added where needed.
        """)),
        dict(heading="DictReader and DictWriter", body=P("""
            ```
            for row in csv.DictReader(f):
                print(row["name"], row["age"])
            ```

            ```
            writer = csv.DictWriter(f, fieldnames=["name", "age"])
            writer.writeheader()
            writer.writerow({"name": "Ana", "age": 12})
            ```

            Column names are clearer than positions, and the header is handled for you.
        """)),
        dict(heading="Converting values", body=P("""
            ```
            total = 0
            for row in reader:
                total += float(row[1]) * int(row[2])
            ```

            CSV has no types: everything comes back as a string. Convert before doing maths, and catch `ValueError` for messy data.
        """)),
    ],
    examples=[
        example("Reading every row", '''
            import csv

            with open("pets.csv", "w", encoding="utf-8") as f:
                f.write("name,animal,age\\nRex,dog,4\\nTom,cat,2\\n")

            with open("pets.csv", encoding="utf-8", newline="") as f:
                for row in csv.reader(f):
                    print(row)
        ''', "['name', 'animal', 'age']\n['Rex', 'dog', '4']\n['Tom', 'cat', '2']", [
            "Load the csv tools.",
            "Setup: create a small CSV file...",
            "...with a header and two rows.",
            "Open it for reading.",
            "Each row...",
            "...is a list of strings.",
        ]),
        example("Skipping the header and adding up", '''
            import csv

            with open("pets.csv", "w", encoding="utf-8") as f:
                f.write("name,animal,age\\nRex,dog,4\\nTom,cat,2\\n")

            with open("pets.csv", encoding="utf-8", newline="") as f:
                reader = csv.reader(f)
                next(reader)
                total = 0
                for name, animal, age in reader:
                    total += int(age)
            print("Total age:", total)
        ''', "Total age: 6", [
            "Load the csv tools.",
            "Setup...",
            "...the same pets.",
            "Open for reading.",
            "A reader.",
            "Skip the header row.",
            "Start the total.",
            "Unpack each row into three names.",
            "Convert the text to a number.",
            "4 + 2.",
        ]),
        example("Writing rows", '''
            import csv

            with open("stock.csv", "w", encoding="utf-8", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["item", "qty"])
                writer.writerows([["apple", 3], ["pear", 5]])

            with open("stock.csv", encoding="utf-8") as f:
                print(f.read(), end="")
        ''', "item,qty\napple,3\npear,5", [
            "Load the csv tools.",
            "Open for writing.",
            "A writer.",
            "One row: the header.",
            "Several rows at once.",
            "Open the file as plain text...",
            "...to see what was written.",
        ]),
        example("Commas inside values", '''
            import csv

            with open("names.csv", "w", encoding="utf-8", newline="") as f:
                csv.writer(f).writerow(["Lee, Sam", 30])

            with open("names.csv", encoding="utf-8") as f:
                print(f.read(), end="")
            with open("names.csv", encoding="utf-8", newline="") as f:
                print(next(csv.reader(f)))
        ''', "\"Lee, Sam\",30\n['Lee, Sam', '30']", [
            "Load the csv tools.",
            "Open for writing.",
            "The name contains a comma.",
            "As plain text...",
            "...the writer added quotes.",
            "Read it with csv.reader...",
            "...and the name comes back whole.",
        ]),
        example("DictWriter and DictReader", '''
            import csv

            with open("club.csv", "w", encoding="utf-8", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=["name", "age"])
                writer.writeheader()
                writer.writerow({"name": "Ana", "age": 12})
                writer.writerow({"name": "Ben", "age": 14})

            with open("club.csv", encoding="utf-8", newline="") as f:
                for row in csv.DictReader(f):
                    print(row["name"], "is", row["age"])
        ''', "Ana is 12\nBen is 14", [
            "Load the csv tools.",
            "Open for writing.",
            "A writer that knows the column names.",
            "Write the header row.",
            "Rows are dictionaries...",
            "...keyed by column name.",
            "Open for reading.",
            "Each row is a dictionary...",
            "...so use the column names.",
        ]),
    ],
    applications=[
        dict(title="Spreadsheets", body="Read data exported from a spreadsheet, or make a file one can open."),
        dict(title="Reports", body="Summarise sales, marks or expenses by column."),
        dict(title="Data cleaning", body="Fix or remove bad rows before analysis."),
        dict(title="Data science", body="CSV is the usual starting format for pandas (Module 16)."),
    ],
    comparison=dict(
        title="Ways to read a CSV row",
        intro="The same row, three ways.",
        columns=["Approach", "Row looks like", "Handles quoted commas?"],
        rows=[
            ["`line.split(\",\")`", "['Ana', '12']", "no"],
            ["`csv.reader`", "['Ana', '12']", "yes"],
            ["`csv.DictReader`", "{'name': 'Ana', 'age': '12'}", "yes"],
        ],
    ),
    mistakes=[
        mistake("Treating the header as data", '''
            for row in reader:
                total += int(row[1])     # ValueError on 'age'
        ''', '''
            next(reader)
            for row in reader:
                total += int(row[1])
        ''', "Skip the header with next()."),
        mistake("Forgetting to convert", '''
            total += row[1]      # TypeError: int + str
        ''', '''
            total += int(row[1])
        ''', "CSV values are always strings."),
        mistake("Passing a string to writerow", '''
            writer.writerow("Ana")       # A,n,a
        ''', '''
            writer.writerow(["Ana"])
        ''', "writerow needs a list of values."),
        mistake("Splitting on commas yourself", '''
            name, age = line.split(",")    # breaks on "Lee, Sam",30
        ''', '''
            for name, age in csv.reader(f):
                ...
        ''', "The csv module understands quotes."),
    ],
    best=[
        "Open CSV files with newline=\"\".",
        "Skip or use the header row deliberately.",
        "Convert values before doing maths.",
        "Prefer DictReader when columns have names.",
        "Let the csv module handle commas and quotes.",
    ],
    summary=[
        "CSV stores a table as lines of comma-separated text.",
        "csv.reader gives each row as a list of strings.",
        "csv.writer writes lists as rows.",
        "DictReader and DictWriter use column names.",
        "Convert strings to numbers yourself.",
    ],
    quiz=[
        output('''
            import csv
            with open("q_csv1.csv", "w", encoding="utf-8") as f:
                f.write("a,b\\n1,2\\n")
            with open("q_csv1.csv", encoding="utf-8", newline="") as f:
                rows = list(csv.reader(f))
            print(rows[1])
        ''', ["['1', '2']", "[1, 2]", "['a', 'b']"], 0, "Row 1 is the second row, as strings.",
            whys={1: "CSV values are strings.", 2: "That's row 0, the header."}, topic="csv.reader"),
        output('''
            import csv
            with open("q_csv2.csv", "w", encoding="utf-8") as f:
                f.write("n\\n4\\n6\\n")
            with open("q_csv2.csv", encoding="utf-8", newline="") as f:
                reader = csv.reader(f)
                next(reader)
                print(sum(int(row[0]) for row in reader))
        ''', ["10", "46", "ValueError"], 0, "The header is skipped, then 4 + 6.",
            whys={1: "int() converts before adding.", 2: "next() skipped the header."}, topic="Converting values"),
        output('''
            import csv
            with open("q_csv3.csv", "w", encoding="utf-8", newline="") as f:
                csv.writer(f).writerow(["x, y", 5])
            with open("q_csv3.csv", encoding="utf-8") as f:
                print(f.read().strip())
        ''', ['"x, y",5', "x, y,5", "['x, y', 5]"], 0, "A value with a comma is quoted.",
            whys={1: "The writer adds quotes.", 2: "The file holds text, not a list."}, topic="What a CSV file is"),
        output('''
            import csv
            with open("q_csv4.csv", "w", encoding="utf-8") as f:
                f.write("name,age\\nAna,12\\n")
            with open("q_csv4.csv", encoding="utf-8", newline="") as f:
                for row in csv.DictReader(f):
                    print(row["age"])
        ''', ["12", "age", "Ana"], 0, "DictReader uses the header as keys.",
            whys={1: "The header isn't a data row.", 2: "That's the name column."}, topic="DictReader and DictWriter"),
        choice("What type is every value that `csv.reader` gives you?", ["str", "int", "It depends on the value", "list"], 0,
               "CSV has no types: everything is text.", whys={1: "Numbers come back as strings.", 2: "Always str.", 3: "Each row is a list; each value is a str."}, topic="Converting values"),
        choice("Which writes one row with two columns?", ['writer.writerow(["Ana", 12])', 'writer.writerow("Ana", 12)', 'writer.writerows(["Ana", 12])', 'writer.write("Ana,12")'], 0,
               "writerow takes one list.", whys={1: "It takes a single list.", 2: "writerows needs a list of rows.", 3: "Writers have no write()."}, topic="csv.writer"),
        error('''
            import csv
            with open("q_csv5.csv", "w", encoding="utf-8") as f:
                f.write("item,price\\npen,1.5\\n")
            with open("q_csv5.csv", encoding="utf-8", newline="") as f:
                total = 0
                for row in csv.reader(f):
                    total += float(row[1])
        ''', 6, "The header's \"price\" can't become a float.", raises="ValueError", topic="csv.reader"),
        blanks("Complete the code so it prints `Ana 12`.", '''
            import csv
            with open("q_csv6.csv", "w", encoding="utf-8", newline="") as f:
                w = csv.___(f, fieldnames=["name", "age"])
                w.writeheader()
                w.writerow({"name": "Ana", "age": 12})
            with open("q_csv6.csv", encoding="utf-8", newline="") as f:
                for row in csv.___(f):
                    print(row["name"], row["age"])
        ''', ["DictWriter", "DictReader", "writer", "reader"], ["DictWriter", "DictReader"], "Dictionary rows need the Dict versions.", expect="Ana 12", topic="DictReader and DictWriter"),
        match([["csv.reader", "Rows as lists"], ["csv.DictReader", "Rows as dictionaries"], ["writerow", "Writes one row"], ["writerows", "Writes many rows"]],
              prompt="Match each tool to what it does.", topic="csv.writer"),
        arrange("Arrange the lines so the program prints `['a', 'b']`.", ["import csv", 'with open("q_csv7.csv", "w", encoding="utf-8", newline="") as f:', '    csv.writer(f).writerow(["a", "b"])', 'with open("q_csv7.csv", encoding="utf-8", newline="") as f:', "    print(next(csv.reader(f)))"],
                "Import, write, then read the first row.", expect="['a', 'b']", topic="csv.writer"),
        write("Write the rows `[['x', 1], ['y', 2]]` to `q_csv8.csv` with csv.writer, then read it back and print the sum of the second column.", "3", '''
            import csv
            with open("q_csv8.csv", "w", encoding="utf-8", newline="") as f:
                csv.writer(f).writerows([["x", 1], ["y", 2]])
            with open("q_csv8.csv", encoding="utf-8", newline="") as f:
                print(sum(int(row[1]) for row in csv.reader(f)))
        ''', "writerows, then int(row[1]).", topic="Converting values"),
    ],
    tasks=[
        task("easy", "Print the rows", "Use `csv.reader` to print each row of `fruit.csv` as a list:\n\n```\n['fruit', 'colour']\n['apple', 'red']\n['banana', 'yellow']\n```",
             requirements=["Use csv.reader."], constraints=CSVC, starter=mk("fruit.csv", "fruit,colour\napple,red\nbanana,yellow\n") + "import csv\n",
             solution=mk("fruit.csv", "fruit,colour\napple,red\nbanana,yellow\n") + 'import csv\nwith open("fruit.csv", encoding="utf-8", newline="") as f:\n    for row in csv.reader(f):\n        print(row)',
             out="['fruit', 'colour']\n['apple', 'red']\n['banana', 'yellow']", tests=[T("reader", "_calls('reader') >= 1", True, hidden=True)], hints=["with open(..., newline=\"\") as f:", "for row in csv.reader(f):"]),
        task("easy", "Just the names", "Print the names (first column) from `people.csv`, skipping the header:\n\n```\nAna\nBen\nCy\n```",
             requirements=["Skip the header."], constraints=CSVC, starter=mk("people.csv", PEOPLE) + "import csv\n",
             solution=mk("people.csv", PEOPLE) + 'import csv\nwith open("people.csv", encoding="utf-8", newline="") as f:\n    reader = csv.reader(f)\n    next(reader)\n    for row in reader:\n        print(row[0])',
             out="Ana\nBen\nCy", tests=[T("csv", USES_CSV, True, hidden=True)], hints=["next(reader) skips one row.", "row[0] is the first column."]),
        task("easy", "Write a table", "Use `csv.writer` to write HEADER and ROWS to `animals.csv`, then print `Wrote 3 rows`:\n\n```\nWrote 3 rows\n```",
             requirements=["writerow for the header, writerows for the rest."], constraints=CSVC, starter='import csv\nHEADER = ["animal", "legs"]\nROWS = [["cat", 4], ["bird", 2], ["snake", 0]]\n',
             solution='import csv\nHEADER = ["animal", "legs"]\nROWS = [["cat", 4], ["bird", 2], ["snake", 0]]\nwith open("animals.csv", "w", encoding="utf-8", newline="") as f:\n    writer = csv.writer(f)\n    writer.writerow(HEADER)\n    writer.writerows(ROWS)\nprint("Wrote", len(ROWS), "rows")',
             out="Wrote 3 rows", tests=[wrote("animals.csv", "animal,legs\ncat,4\nbird,2\nsnake,0\n")], hints=["writer = csv.writer(f)", "writer.writerows(ROWS)"]),
        task("easy", "Add up a column", "Print the total of the `price` column in `prices.csv` (2 decimals):\n\n```\nTotal: £7.25\n```",
             requirements=["Convert with float()."], constraints=CSVC, starter=mk("prices.csv", "item,price\nbread,1.10\ncheese,3.40\njuice,2.75\n") + "import csv\n",
             solution=mk("prices.csv", "item,price\nbread,1.10\ncheese,3.40\njuice,2.75\n") + 'import csv\ntotal = 0\nwith open("prices.csv", encoding="utf-8", newline="") as f:\n    reader = csv.reader(f)\n    next(reader)\n    for item, price in reader:\n        total += float(price)\nprint(f"Total: £{total:.2f}")',
             out="Total: £7.25", tests=[T("csv", USES_CSV, True, hidden=True)], hints=["Skip the header first.", "float(price)"]),
        task("easy", "DictReader", "Use `csv.DictReader` to print `NAME lives in CITY` for each person in `people.csv`:\n\n```\nAna lives in Leeds\nBen lives in York\nCy lives in Leeds\n```",
             requirements=["Use column names."], constraints=CSVC, starter=mk("people.csv", PEOPLE) + "import csv\n",
             solution=mk("people.csv", PEOPLE) + 'import csv\nwith open("people.csv", encoding="utf-8", newline="") as f:\n    for row in csv.DictReader(f):\n        print(row["name"], "lives in", row["city"])',
             out="Ana lives in Leeds\nBen lives in York\nCy lives in Leeds", tests=[T("DictReader", "_calls('DictReader') >= 1", True, hidden=True)], hints=["for row in csv.DictReader(f):", "row[\"city\"]"]),
        task("intermediate", "Class results", "Read `scores.csv` (name,score) and print the average (1 decimal) and the top scorer:\n\n```\nAverage: 74.8\nTop: Cy (91)\n```",
             requirements=["Convert the scores."], constraints=CSVC, starter=mk("scores.csv", "name,score\nAna,82\nBen,59\nCy,91\nDee,67\n") + "import csv\n",
             solution=mk("scores.csv", "name,score\nAna,82\nBen,59\nCy,91\nDee,67\n") + 'import csv\nscores = {}\nwith open("scores.csv", encoding="utf-8", newline="") as f:\n    for row in csv.DictReader(f):\n        scores[row["name"]] = int(row["score"])\nprint(f"Average: {sum(scores.values()) / len(scores):.1f}")\ntop = max(scores, key=scores.get)\nprint(f"Top: {top} ({scores[top]})")',
             out="Average: 74.8\nTop: Cy (91)", tests=[T("csv", USES_CSV, True, hidden=True)], hints=["Build a dictionary of name to score.", "max(scores, key=scores.get)"]),
        task("intermediate", "Filter by city", "Copy the header and the rows where city is `Leeds` from `people.csv` to `leeds.csv`. Print how many people were copied:\n\n```\nCopied 2 people\n```",
             requirements=["Use csv.reader and csv.writer."], constraints=CSVC, starter=mk("people.csv", PEOPLE) + "import csv\n",
             solution=mk("people.csv", PEOPLE) + 'import csv\ncount = 0\nwith open("people.csv", encoding="utf-8", newline="") as src, open("leeds.csv", "w", encoding="utf-8", newline="") as dst:\n    reader = csv.reader(src)\n    writer = csv.writer(dst)\n    writer.writerow(next(reader))\n    for row in reader:\n        if row[2] == "Leeds":\n            writer.writerow(row)\n            count += 1\nprint("Copied", count, "people")',
             out="Copied 2 people", tests=[wrote("leeds.csv", "name,age,city\nAna,12,Leeds\nCy,13,Leeds\n")], hints=["Write the header from next(reader).", "row[2] is the city."]),
        task("intermediate", "Members list", "Ask for names and ages until the name is `done`, then save them to `members.csv` with a `name,age` header using DictWriter. Print the count:\n\n```\nName: Ana\nAge: 12\nName: Ben\nAge: 14\nName: done\nSaved 2 members\n```",
             requirements=["Use DictWriter and writeheader()."], constraints=CSVC + INP, stdin="Ana\n12\nBen\n14\ndone\n", starter="import csv\n",
             solution='import csv\nmembers = []\nwhile True:\n    name = input("Name: ")\n    if name == "done":\n        break\n    age = int(input("Age: "))\n    members.append({"name": name, "age": age})\nwith open("members.csv", "w", encoding="utf-8", newline="") as f:\n    writer = csv.DictWriter(f, fieldnames=["name", "age"])\n    writer.writeheader()\n    writer.writerows(members)\nprint("Saved", len(members), "members")',
             out="Name: Ana\nAge: 12\nName: Ben\nAge: 14\nName: done\nSaved 2 members", sample_lines=2,
             tests=[wrote("members.csv", "name,age\nAna,12\nBen,14\n"), T("none", "(run_program('done\\n'), _file('members.csv'))[1]", "name,age\n", hidden=True)], hints=["Collect dictionaries in a list.", "writer.writeheader(), then writer.writerows(members)."]),
        task("intermediate", "Count by category", "Count how many items in `sales.csv` belong to each category, in the order categories first appear:\n\n```\nfruit: 3\ndairy: 2\nbakery: 1\n```",
             requirements=["Use a dictionary."], constraints=CSVC, starter=mk("sales.csv", "item,category\napple,fruit\nmilk,dairy\npear,fruit\nbread,bakery\ncheese,dairy\nplum,fruit\n") + "import csv\n",
             solution=mk("sales.csv", "item,category\napple,fruit\nmilk,dairy\npear,fruit\nbread,bakery\ncheese,dairy\nplum,fruit\n") + 'import csv\ncounts = {}\nwith open("sales.csv", encoding="utf-8", newline="") as f:\n    for row in csv.DictReader(f):\n        counts[row["category"]] = counts.get(row["category"], 0) + 1\nfor category, n in counts.items():\n    print(f"{category}: {n}")',
             out="fruit: 3\ndairy: 2\nbakery: 1", tests=[T("csv", USES_CSV, True, hidden=True)], hints=["counts.get(key, 0) + 1", "Dictionaries keep insertion order."]),
        task("intermediate", "Commas in names", "Write NAMES (each with a comma) and their ages to `full.csv` with csv.writer, then read it back with csv.reader and print each name and how many fields the row has:\n\n```\nLee, Sam: 2 fields\nKhan, Aisha: 2 fields\n```",
             requirements=["Let csv handle the quoting."], constraints=CSVC, starter='import csv\nNAMES = [("Lee, Sam", 30), ("Khan, Aisha", 25)]\n',
             solution='import csv\nNAMES = [("Lee, Sam", 30), ("Khan, Aisha", 25)]\nwith open("full.csv", "w", encoding="utf-8", newline="") as f:\n    csv.writer(f).writerows(NAMES)\nwith open("full.csv", encoding="utf-8", newline="") as f:\n    for row in csv.reader(f):\n        print(f"{row[0]}: {len(row)} fields")',
             out="Lee, Sam: 2 fields\nKhan, Aisha: 2 fields", tests=[wrote("full.csv", '"Lee, Sam",30\n"Khan, Aisha",25\n')], hints=["writerows accepts a list of tuples.", "len(row) counts the fields."]),
        task("advanced", "Gradebook", "Read `marks.csv` (name,maths,science,english) and write `results.csv` with columns `name,total,average` (average to 1 decimal). Print the best student:\n\n```\nBest: Ben (average 84.3)\n```",
             requirements=["Read with DictReader, write with csv.writer or DictWriter."], constraints=CSVC, starter=mk("marks.csv", "name,maths,science,english\nAna,70,82,75\nBen,88,79,86\nCy,64,71,90\n") + "import csv\n",
             solution=mk("marks.csv", "name,maths,science,english\nAna,70,82,75\nBen,88,79,86\nCy,64,71,90\n") + 'import csv\nresults = []\nwith open("marks.csv", encoding="utf-8", newline="") as f:\n    for row in csv.DictReader(f):\n        marks = [int(row["maths"]), int(row["science"]), int(row["english"])]\n        total = sum(marks)\n        results.append([row["name"], total, f"{total / 3:.1f}"])\nwith open("results.csv", "w", encoding="utf-8", newline="") as f:\n    writer = csv.writer(f)\n    writer.writerow(["name", "total", "average"])\n    writer.writerows(results)\nbest = max(results, key=lambda r: r[1])\nprint(f"Best: {best[0]} (average {best[2]})")',
             out="Best: Ben (average 84.3)", tests=[wrote("results.csv", "name,total,average\nAna,227,75.7\nBen,253,84.3\nCy,225,75.0\n")], hints=["Format the average as text with :.1f.", "max with key=lambda r: r[1]."]),
        task("advanced", "Clean the data", "`raw.csv` has blank rows, extra spaces and bad numbers. Write `clean.csv` with the header and only rows that have a name and a whole-number age, stripped of spaces. Print the counts:\n\n```\nKept 3, skipped 3\n```",
             requirements=["Skip blank rows and bad ages."], constraints=CSVC, starter=mk("raw.csv", "name,age\n Ana , 12\n\nBen,abc\n Cy ,13\n,15\nDee, 11 \n") + "import csv\n",
             solution=mk("raw.csv", "name,age\n Ana , 12\n\nBen,abc\n Cy ,13\n,15\nDee, 11 \n") + 'import csv\nkept = skipped = 0\nwith open("raw.csv", encoding="utf-8", newline="") as src, open("clean.csv", "w", encoding="utf-8", newline="") as dst:\n    reader = csv.reader(src)\n    writer = csv.writer(dst)\n    writer.writerow(next(reader))\n    for row in reader:\n        if len(row) != 2 or not row[0].strip():\n            skipped += 1\n            continue\n        try:\n            age = int(row[1])\n        except ValueError:\n            skipped += 1\n            continue\n        writer.writerow([row[0].strip(), age])\n        kept += 1\nprint(f"Kept {kept}, skipped {skipped}")',
             out="Kept 3, skipped 3", tests=[wrote("clean.csv", "name,age\nAna,12\nCy,13\nDee,11\n")], hints=["A blank line gives an empty row [].", "int(\" 12\") ignores the spaces."]),
        task("advanced", "Join two files", "`students.csv` has id,name and `grades.csv` has id,grade. Print each grade row as `NAME: GRADE`, using `unknown` for an id with no student:\n\n```\nAna: A\nCy: B\nunknown: C\nBen: A\n```",
             requirements=["Load students into a dictionary first."], constraints=CSVC, starter=mk("students.csv", "id,name\n1,Ana\n2,Ben\n3,Cy\n") + mk("grades.csv", "id,grade\n1,A\n3,B\n9,C\n2,A\n") + "import csv\n",
             solution=mk("students.csv", "id,name\n1,Ana\n2,Ben\n3,Cy\n") + mk("grades.csv", "id,grade\n1,A\n3,B\n9,C\n2,A\n") + 'import csv\nwith open("students.csv", encoding="utf-8", newline="") as f:\n    names = {row["id"]: row["name"] for row in csv.DictReader(f)}\nwith open("grades.csv", encoding="utf-8", newline="") as f:\n    for row in csv.DictReader(f):\n        print(f"{names.get(row[\'id\'], \'unknown\')}: {row[\'grade\']}")',
             out="Ana: A\nCy: B\nunknown: C\nBen: A", tests=[T("csv", USES_CSV, True, hidden=True)], hints=["A dictionary from id to name.", "names.get(id, \"unknown\")"]),
        task("debugging", "Fix: header as data", "The program crashes because it tries to convert the header. Skip it:\n\n```\nTotal: 15\n```",
             requirements=["Keep csv.reader."], constraints=CSVC, starter=mk("goals.csv", "player,goals\nAna,7\nBen,8\n") + 'import csv\ntotal = 0\nwith open("goals.csv", encoding="utf-8", newline="") as f:\n    reader = csv.reader(f)\n    for row in reader:\n        total += int(row[1])\nprint("Total:", total)\n',
             solution=mk("goals.csv", "player,goals\nAna,7\nBen,8\n") + 'import csv\ntotal = 0\nwith open("goals.csv", encoding="utf-8", newline="") as f:\n    reader = csv.reader(f)\n    next(reader)\n    for row in reader:\n        total += int(row[1])\nprint("Total:", total)', out="Total: 15", hints=["The first row is the header.", "next(reader) before the loop."]),
        task("debugging", "Fix: one letter per column", "Each name is split into letters because writerow gets a string. Fix it so each row holds one name:\n\n```\nAna\nBen\n```",
             requirements=["Pass a list to writerow."], constraints=CSVC, starter='import csv\nwith open("list.csv", "w", encoding="utf-8", newline="") as f:\n    writer = csv.writer(f)\n    for name in ["Ana", "Ben"]:\n        writer.writerow(name)\nwith open("list.csv", encoding="utf-8") as f:\n    print(f.read(), end="")\n',
             solution='import csv\nwith open("list.csv", "w", encoding="utf-8", newline="") as f:\n    writer = csv.writer(f)\n    for name in ["Ana", "Ben"]:\n        writer.writerow([name])\nwith open("list.csv", encoding="utf-8") as f:\n    print(f.read(), end="")', out="Ana\nBen", tests=[wrote("list.csv", "Ana\nBen\n")], hints=["A string is a sequence of letters.", "writerow([name])"]),
        task("real-world", "Expense report", "Read `expenses.csv` (date,category,amount). Print each category's total, biggest first, then the grand total, and write the category totals to `summary.csv` with a `category,total` header:\n\n```\nfood: £46.50\ntravel: £30.00\nfun: £12.00\nTotal: £88.50\n```",
             requirements=["Sort by total, highest first."], constraints=CSVC, starter=mk("expenses.csv", "date,category,amount\n01-03,food,12.50\n02-03,travel,30.00\n03-03,food,20.00\n04-03,fun,12.00\n05-03,food,14.00\n") + "import csv\n",
             solution=mk("expenses.csv", "date,category,amount\n01-03,food,12.50\n02-03,travel,30.00\n03-03,food,20.00\n04-03,fun,12.00\n05-03,food,14.00\n") + 'import csv\ntotals = {}\nwith open("expenses.csv", encoding="utf-8", newline="") as f:\n    for row in csv.DictReader(f):\n        totals[row["category"]] = totals.get(row["category"], 0) + float(row["amount"])\nranked = sorted(totals.items(), key=lambda item: -item[1])\nwith open("summary.csv", "w", encoding="utf-8", newline="") as f:\n    writer = csv.writer(f)\n    writer.writerow(["category", "total"])\n    for category, total in ranked:\n        print(f"{category}: £{total:.2f}")\n        writer.writerow([category, f"{total:.2f}"])\nprint(f"Total: £{sum(totals.values()):.2f}")',
             out="food: £46.50\ntravel: £30.00\nfun: £12.00\nTotal: £88.50", tests=[wrote("summary.csv", "category,total\nfood,46.50\ntravel,30.00\nfun,12.00\n")], hints=["Add up a dictionary of totals.", "sorted(totals.items(), key=lambda item: -item[1])"]),
    ],
    challenge=challenge("Intermediate", "Celsius to Fahrenheit",
        "Read `temps.csv` (city,celsius) and write `temps_f.csv` with columns `city,celsius,fahrenheit` (F = C × 9 / 5 + 32, 1 decimal). Print the hottest city:\n\n```\nHottest: Rome (84.2F)\n```",
        requirements=["Read and write with the csv module."], constraints=CSVC, starter=mk("temps.csv", "city,celsius\nOslo,12\nRome,29\nLeeds,16.5\n") + "import csv\n",
        solution=mk("temps.csv", "city,celsius\nOslo,12\nRome,29\nLeeds,16.5\n") + 'import csv\nrows = []\nwith open("temps.csv", encoding="utf-8", newline="") as f:\n    for row in csv.DictReader(f):\n        c = float(row["celsius"])\n        rows.append([row["city"], row["celsius"], f"{c * 9 / 5 + 32:.1f}"])\nwith open("temps_f.csv", "w", encoding="utf-8", newline="") as f:\n    writer = csv.writer(f)\n    writer.writerow(["city", "celsius", "fahrenheit"])\n    writer.writerows(rows)\nhot = max(rows, key=lambda r: float(r[2]))\nprint(f"Hottest: {hot[0]} ({hot[2]}F)")',
        out="Hottest: Rome (84.2F)", tests=[wrote("temps_f.csv", "city,celsius,fahrenheit\nOslo,12,53.6\nRome,29,84.2\nLeeds,16.5,61.7\n")],
        hints=["F = C * 9 / 5 + 32", "Compare the Fahrenheit values as numbers."]),
)

L8 = lesson(
    title="JSON files",
    minutes=45,
    objectives=[
        "Describe JSON and how it maps to Python types.",
        "Save data with `json.dump` and load it with `json.load`.",
        "Convert between strings and data with `dumps` and `loads`.",
        "Make readable JSON with `indent`.",
        "Handle missing or broken JSON files.",
    ],
    intro=P("""
        CSV is great for tables, but much data isn't a table: a game save with a player, an inventory and settings, or a list of contacts with several phone numbers each.

        **JSON** stores nested dictionaries and lists as text. It's the language of web APIs and app settings, and Python reads and writes it in one line.
    """),
    definition=P("""
        **JSON** (JavaScript Object Notation) is a text format for structured data. It looks almost exactly like Python dictionaries and lists:

        ```
        {"name": "Ana", "level": 4, "items": ["sword", "map"], "online": true}
        ```

        `import json` gives you `json.dump` / `json.load` for files and `json.dumps` / `json.loads` for strings.
    """),
    why=P("""
        - **Keeps structure**: nested dictionaries and lists survive the round trip.
        - **Keeps types**: numbers stay numbers, unlike CSV.
        - **Universal**: almost every language and web service speaks JSON.
    """),
    how=P("""
        1. `json.dump(data, f)` turns Python data into JSON text and writes it to a file.
        2. `json.load(f)` reads JSON text from a file and gives back Python data.
        3. `json.dumps(data)` and `json.loads(text)` do the same with strings (the **s** is for string).
        4. `indent=2` spreads the JSON over lines so people can read it.
        5. Broken JSON raises `json.JSONDecodeError`, a kind of `ValueError`.
    """),
    syntax=dict(
        code=D('''
            import json

            player = {"name": "Ana", "level": 4, "items": ["sword", "map"]}
            with open("save.json", "w", encoding="utf-8") as f:
                json.dump(player, f)

            with open("save.json", encoding="utf-8") as f:
                loaded = json.load(f)
            print(loaded["items"][1])
        '''),
        notes=[
            "Load the json tools.",
            "Nested Python data.",
            "Open for writing.",
            "Save it as JSON.",
            "Open for reading.",
            "Load it back as Python data.",
            "Lists and dictionaries are back.",
        ],
    ),
    explanation=[
        dict(heading="What JSON is", body=P("""
            ```
            {
              "name": "Ana",
              "scores": [12, 30],
              "member": true,
              "nickname": null
            }
            ```

            Objects `{}` hold key–value pairs, arrays `[]` hold lists. Strings always use **double quotes**.
        """)),
        dict(heading="json.dump and json.load", body=P("""
            ```
            with open("data.json", "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)

            with open("data.json", encoding="utf-8") as f:
                data = json.load(f)
            ```

            Data first, then the file: `dump(data, f)`.
        """)),
        dict(heading="dumps and loads", body=P("""
            ```
            text = json.dumps({"a": 1})      # '{"a": 1}'
            data = json.loads('[1, 2, 3]')   # [1, 2, 3]
            ```

            Useful for printing JSON, sending it over a network, or testing.
        """)),
        dict(heading="Python and JSON types", body=P("""
            | Python | JSON |
            |---|---|
            | dict | object |
            | list, tuple | array |
            | str | string |
            | int, float | number |
            | True / False | true / false |
            | None | null |

            Keys are always strings in JSON: `{1: "a"}` comes back as `{"1": "a"}`. Tuples come back as lists.
        """)),
        dict(heading="Bad or missing JSON", body=P("""
            ```
            try:
                with open("save.json", encoding="utf-8") as f:
                    data = json.load(f)
            except FileNotFoundError:
                data = {}
            except json.JSONDecodeError:
                print("The save file is damaged")
            ```

            Programs that load JSON at startup should cope with both: the first run has no file yet.
        """)),
    ],
    examples=[
        example("Save and load", '''
            import json

            scores = {"Ana": 82, "Ben": 67}
            with open("scores.json", "w", encoding="utf-8") as f:
                json.dump(scores, f)

            with open("scores.json", encoding="utf-8") as f:
                print(f.read())
            with open("scores.json", encoding="utf-8") as f:
                data = json.load(f)
            print(data["Ana"] + 1)
        ''', "{\"Ana\": 82, \"Ben\": 67}\n83", [
            "Load the json tools.",
            "Some data.",
            "Open for writing.",
            "Save as JSON.",
            "Open as plain text...",
            "...to see the JSON.",
            "Open again...",
            "...and load it as Python data.",
            "The numbers are still numbers.",
        ]),
        example("Readable JSON with indent", '''
            import json

            settings = {"theme": "dark", "volume": 7}
            print(json.dumps(settings, indent=2))
        ''', "{\n  \"theme\": \"dark\",\n  \"volume\": 7\n}", [
            "Load the json tools.",
            "Some settings.",
            "indent=2 puts each pair on its own line.",
        ]),
        example("Strings with loads", '''
            import json

            text = '{"items": ["pen", "ink"], "paid": true}'
            order = json.loads(text)
            print(order["items"], order["paid"])
        ''', "['pen', 'ink'] True", [
            "Load the json tools.",
            "JSON text, as you might get from a website.",
            "Turn it into Python data.",
            "A list, and true became True.",
        ]),
        example("Types change on the way", '''
            import json

            data = {1: "one", "pair": (2, 3), "none": None}
            text = json.dumps(data)
            print(text)
            print(json.loads(text))
        ''', "{\"1\": \"one\", \"pair\": [2, 3], \"none\": null}\n{'1': 'one', 'pair': [2, 3], 'none': None}", [
            "Load the json tools.",
            "An int key, a tuple and None.",
            "Convert to JSON text.",
            "The key is a string, the tuple an array, None is null.",
            "Back in Python: string key, list, None.",
        ]),
        example("Missing and broken files", '''
            import json

            def load(name):
                try:
                    with open(name, encoding="utf-8") as f:
                        return json.load(f)
                except FileNotFoundError:
                    return "no file"
                except json.JSONDecodeError:
                    return "broken"

            with open("bad.json", "w", encoding="utf-8") as f:
                f.write("{'single': 'quotes'}")
            print(load("bad.json"))
            print(load("nowhere_ex.json"))
        ''', "broken\nno file", [
            "Load the json tools.",
            "Load a file safely.",
            "Try...",
            "...opening it...",
            "...and loading it.",
            "No file at all...",
            "...say so.",
            "Not valid JSON...",
            "...say so.",
            "Setup: create a broken file...",
            "...JSON needs double quotes.",
            "The broken file.",
            "A file that doesn't exist.",
        ]),
    ],
    applications=[
        dict(title="Game saves", body="Store a player, inventory and settings in one file."),
        dict(title="App settings", body="Load preferences when a program starts."),
        dict(title="Web APIs", body="Websites send and receive JSON (Module 15)."),
        dict(title="Data exchange", body="Share data with programs written in other languages."),
    ],
    comparison=dict(
        title="CSV versus JSON",
        intro="Pick the format that fits the data.",
        columns=["", "CSV", "JSON"],
        rows=[
            ["Shape", "flat table", "nested dicts and lists"],
            ["Types", "everything is text", "numbers, booleans, null"],
            ["Opens in a spreadsheet", "yes", "no"],
            ["Python tools", "csv.reader / writer", "json.load / dump"],
        ],
    ),
    mistakes=[
        mistake("Arguments the wrong way round", '''
            json.dump(f, data)        # error
        ''', '''
            json.dump(data, f)
        ''', "Data first, then the file."),
        mistake("load versus loads", '''
            data = json.load('{"a": 1}')     # needs a file
        ''', '''
            data = json.loads('{"a": 1}')
        ''', "The s versions work with strings."),
        mistake("Expecting int keys back", '''
            data = json.loads(json.dumps({1: "a"}))
            print(data[1])     # KeyError
        ''', '''
            print(data["1"])
        ''', "JSON keys are always strings."),
        mistake("Single quotes in JSON", '''
            {'name': 'Ana'}
        ''', '''
            {"name": "Ana"}
        ''', "JSON strings need double quotes."),
    ],
    best=[
        "Use JSON for nested data, CSV for tables.",
        "Write with indent=2 when people will read the file.",
        "Remember dump(data, f): data first.",
        "Handle FileNotFoundError and JSONDecodeError when loading.",
        "Convert string keys back to numbers if you need them.",
    ],
    summary=[
        "JSON stores dictionaries, lists, numbers, strings, booleans and null.",
        "json.dump / json.load work with files.",
        "json.dumps / json.loads work with strings.",
        "Keys become strings and tuples become lists.",
        "Broken JSON raises json.JSONDecodeError.",
    ],
    quiz=[
        output('''
            import json
            print(json.dumps({"ok": True, "x": None}))
        ''', ['{"ok": true, "x": null}', "{'ok': True, 'x': None}", '{"ok": True, "x": None}'], 0, "JSON uses true and null.",
            whys={1: "That's Python, not JSON.", 2: "JSON spells them true and null."}, topic="Python and JSON types"),
        output('''
            import json
            data = json.loads('{"a": [1, 2, 3]}')
            print(sum(data["a"]))
        ''', ["6", "[1, 2, 3]", "TypeError"], 0, "loads gives a real list of ints.",
            whys={1: "sum() adds them.", 2: "The numbers are ints."}, topic="dumps and loads"),
        output('''
            import json
            with open("q_j1.json", "w", encoding="utf-8") as f:
                json.dump({"n": 5}, f)
            with open("q_j1.json", encoding="utf-8") as f:
                print(json.load(f)["n"] * 2)
        ''', ["10", "55", "n"], 0, "Numbers stay numbers in JSON.",
            whys={1: "It's an int, not text.", 2: "The value is used."}, topic="json.dump and json.load"),
        output('''
            import json
            back = json.loads(json.dumps({2: "two"}))
            print(list(back))
        ''', ["['2']", "[2]", "['two']"], 0, "JSON keys are strings.",
            whys={1: "The key became \"2\".", 2: "list() of a dict gives its keys."}, topic="Python and JSON types"),
        choice("Which saves `data` to an open file `f` as JSON?", ["json.dump(data, f)", "json.dump(f, data)", "json.dumps(data, f)", "f.write(data)"], 0,
               "Data first, then the file.", whys={1: "The order is wrong.", 2: "dumps returns a string; it doesn't take a file.", 3: "write() needs a string."}, topic="json.dump and json.load"),
        choice("What does `json.loads` take?", ["A string of JSON", "A file", "A file name", "A dictionary"], 0,
               "The s means string.", whys={1: "That's json.load.", 2: "Open the file first.", 3: "That's what it returns."}, topic="dumps and loads"),
        error('''
            import json
            with open("q_j2.json", "w", encoding="utf-8") as f:
                f.write("{'a': 1}")
            with open("q_j2.json", encoding="utf-8") as f:
                data = json.load(f)
        ''', 4, "Single quotes aren't valid JSON.", raises="json.decoder.JSONDecodeError", topic="Bad or missing JSON"),
        blanks("Complete the code so it prints `dark`.", '''
            import json
            with open("q_j3.json", "w", encoding="utf-8") as f:
                json.___({"theme": "dark"}, f)
            with open("q_j3.json", encoding="utf-8") as f:
                print(json.___(f)["theme"])
        ''', ["dump", "load", "dumps", "loads"], ["dump", "load"], "Files use dump and load.", expect="dark", topic="json.dump and json.load"),
        match([["json.dump", "Data to a file"], ["json.load", "File to data"], ["json.dumps", "Data to a string"], ["json.loads", "String to data"]],
              prompt="Match each function to what it does.", topic="dumps and loads"),
        arrange("Arrange the lines so the program prints `2`.", ["import json", 'with open("q_j4.json", "w", encoding="utf-8") as f:', '    json.dump(["a", "b"], f)', 'with open("q_j4.json", encoding="utf-8") as f:', "    print(len(json.load(f)))"],
                "Import, dump, then load and count.", expect="2", topic="What JSON is"),
        write("Save `{\"count\": 1}` to `q_j5.json`, load it, add 1 to count, save it again, then load it once more and print the count.", "2", '''
            import json
            with open("q_j5.json", "w", encoding="utf-8") as f:
                json.dump({"count": 1}, f)
            with open("q_j5.json", encoding="utf-8") as f:
                data = json.load(f)
            data["count"] += 1
            with open("q_j5.json", "w", encoding="utf-8") as f:
                json.dump(data, f)
            with open("q_j5.json", encoding="utf-8") as f:
                print(json.load(f)["count"])
        ''', "Load, change, dump.", topic="json.dump and json.load"),
    ],
    tasks=[
        task("easy", "Save a profile", "Save PROFILE to `profile.json` with `json.dump`, then print `Saved`:\n\n```\nSaved\n```",
             requirements=["Use json.dump."], constraints=CSVC, starter='import json\nPROFILE = {"name": "Sam", "age": 13, "hobbies": ["chess", "football"]}\n',
             solution='import json\nPROFILE = {"name": "Sam", "age": 13, "hobbies": ["chess", "football"]}\nwith open("profile.json", "w", encoding="utf-8") as f:\n    json.dump(PROFILE, f)\nprint("Saved")',
             out="Saved", tests=[jfile("profile.json", {"name": "Sam", "age": 13, "hobbies": ["chess", "football"]})], hints=["with open(\"profile.json\", \"w\", ...) as f:", "json.dump(PROFILE, f)"]),
        task("easy", "Load settings", "Load `settings.json` and print the theme and volume:\n\n```\nTheme: dark\nVolume: 7\n```",
             requirements=["Use json.load."], constraints=CSVC, starter=mk("settings.json", '{"theme": "dark", "volume": 7}') + "import json\n",
             solution=mk("settings.json", '{"theme": "dark", "volume": 7}') + 'import json\nwith open("settings.json", encoding="utf-8") as f:\n    settings = json.load(f)\nprint("Theme:", settings["theme"])\nprint("Volume:", settings["volume"])',
             out="Theme: dark\nVolume: 7", tests=[T("json", "_calls('load') >= 1", True, hidden=True)], hints=["settings = json.load(f)", "settings[\"theme\"]"]),
        task("easy", "To a string", "Print DATA as JSON text with its keys sorted (`sort_keys=True`):\n\n```\n{\"age\": 12, \"name\": \"Ana\", \"pet\": null}\n```",
             requirements=["Use json.dumps."], constraints=CSVC, starter='import json\nDATA = {"name": "Ana", "pet": None, "age": 12}\n',
             solution='import json\nDATA = {"name": "Ana", "pet": None, "age": 12}\nprint(json.dumps(DATA, sort_keys=True))', out='{"age": 12, "name": "Ana", "pet": null}', tests=[T("json", USES_JSON, True, hidden=True)], hints=["json.dumps(DATA, sort_keys=True)", "None becomes null."]),
        task("easy", "From a string", "TEXT holds JSON. Turn it into Python data and print the number of scores and their total:\n\n```\n4 scores, total 230\n```",
             requirements=["Use json.loads."], constraints=CSVC, starter="import json\nTEXT = '{\"player\": \"Cy\", \"scores\": [50, 70, 45, 65]}'\n",
             solution="import json\nTEXT = '{\"player\": \"Cy\", \"scores\": [50, 70, 45, 65]}'\ndata = json.loads(TEXT)\nprint(f\"{len(data['scores'])} scores, total {sum(data['scores'])}\")", out="4 scores, total 230", tests=[T("loads", "_calls('loads') >= 1", True, hidden=True)], hints=["data = json.loads(TEXT)", "data[\"scores\"] is a list."]),
        task("easy", "Pretty JSON", "Save MENU to `menu.json` with `indent=2`, then print the file:\n\n```\n{\n  \"starter\": \"soup\",\n  \"main\": \"pasta\"\n}\n```",
             requirements=["Use indent=2."], constraints=CSVC, starter='import json\nMENU = {"starter": "soup", "main": "pasta"}\n',
             solution='import json\nMENU = {"starter": "soup", "main": "pasta"}\nwith open("menu.json", "w", encoding="utf-8") as f:\n    json.dump(MENU, f, indent=2)\nwith open("menu.json", encoding="utf-8") as f:\n    print(f.read())',
             out='{\n  "starter": "soup",\n  "main": "pasta"\n}', tests=[wrote("menu.json", '{\n  "starter": "soup",\n  "main": "pasta"\n}')], hints=["json.dump(MENU, f, indent=2)", "json.dump adds no newline at the end."]),
        task("intermediate", "Visit counter", "`stats.json` holds `{\"visits\": 41}`. Load it, add 1, save it back, and print the new count:\n\n```\nVisit number 42\n```",
             requirements=["Load, change, save."], constraints=CSVC, starter=mk("stats.json", '{"visits": 41}') + "import json\n",
             solution=mk("stats.json", '{"visits": 41}') + 'import json\nwith open("stats.json", encoding="utf-8") as f:\n    stats = json.load(f)\nstats["visits"] += 1\nwith open("stats.json", "w", encoding="utf-8") as f:\n    json.dump(stats, f)\nprint("Visit number", stats["visits"])',
             out="Visit number 42", tests=[jfile("stats.json", {"visits": 42})], hints=["Load into a dictionary.", "Open with \"w\" to save it back."]),
        task("intermediate", "Modern books", "`books.json` holds a list of books. Print the titles of books from after 2000, oldest first:\n\n```\nCoraline (2002)\nWonder (2012)\n```",
             requirements=["Filter and sort the list."], constraints=CSVC, starter=mk("books.json", '[{"title": "Wonder", "year": 2012}, {"title": "Matilda", "year": 1988}, {"title": "Coraline", "year": 2002}, {"title": "Holes", "year": 2000}]') + "import json\n",
             solution=mk("books.json", '[{"title": "Wonder", "year": 2012}, {"title": "Matilda", "year": 1988}, {"title": "Coraline", "year": 2002}, {"title": "Holes", "year": 2000}]') + 'import json\nwith open("books.json", encoding="utf-8") as f:\n    books = json.load(f)\nmodern = [b for b in books if b["year"] > 2000]\nfor b in sorted(modern, key=lambda b: b["year"]):\n    print(f"{b[\'title\']} ({b[\'year\']})")',
             out="Coraline (2002)\nWonder (2012)", tests=[T("json", USES_JSON, True, hidden=True)], hints=["After 2000 means year > 2000.", "sorted(..., key=lambda b: b[\"year\"])"]),
        task("intermediate", "Load or start fresh", "Write `load_scores(name)` that returns the dictionary in a JSON file, or `{}` if the file doesn't exist. Print it for `scores.json` and for a missing file:\n\n```\n{'Ana': 82, 'Ben': 67}\n{}\n```",
             requirements=["Catch FileNotFoundError."], constraints=CSVC, starter=mk("scores.json", '{"Ana": 82, "Ben": 67}') + "import json\n",
             solution=mk("scores.json", '{"Ana": 82, "Ben": 67}') + 'import json\n\ndef load_scores(name):\n    try:\n        with open(name, encoding="utf-8") as f:\n            return json.load(f)\n    except FileNotFoundError:\n        return {}\n\nprint(load_scores("scores.json"))\nprint(load_scores("missing_scores.json"))',
             out="{'Ana': 82, 'Ben': 67}\n{}", tests=[T("missing", "load_scores('nope_at_all.json')", {}, hidden=True)], hints=["try: with open(...) as f: return json.load(f)", "except FileNotFoundError: return {}"]),
        task("intermediate", "What JSON looks like", "Print DATA as JSON text, then load that text back and print the Python value:\n\n```\n{\"ok\": true, \"nothing\": null, \"pair\": [1, 2]}\n{'ok': True, 'nothing': None, 'pair': [1, 2]}\n```",
             requirements=["Use dumps and loads."], constraints=CSVC, starter='import json\nDATA = {"ok": True, "nothing": None, "pair": (1, 2)}\n',
             solution='import json\nDATA = {"ok": True, "nothing": None, "pair": (1, 2)}\ntext = json.dumps(DATA)\nprint(text)\nprint(json.loads(text))', out='{"ok": true, "nothing": null, "pair": [1, 2]}\n{\'ok\': True, \'nothing\': None, \'pair\': [1, 2]}', tests=[T("json", USES_JSON, True, hidden=True)], hints=["text = json.dumps(DATA)", "The tuple comes back as a list."]),
        task("intermediate", "Number keys", "Save SEATS (int keys) to `seats.json`, load it back, and convert the keys back to ints. Print who sits in seat 2:\n\n```\nKeys after loading: ['1', '2']\nSeat 2: Ben\n```",
             requirements=["Rebuild the dictionary with int keys."], constraints=CSVC, starter='import json\nSEATS = {1: "Ana", 2: "Ben"}\n',
             solution='import json\nSEATS = {1: "Ana", 2: "Ben"}\nwith open("seats.json", "w", encoding="utf-8") as f:\n    json.dump(SEATS, f)\nwith open("seats.json", encoding="utf-8") as f:\n    loaded = json.load(f)\nprint("Keys after loading:", list(loaded))\nseats = {int(k): v for k, v in loaded.items()}\nprint("Seat 2:", seats[2])',
             out="Keys after loading: ['1', '2']\nSeat 2: Ben", tests=[jfile("seats.json", {"1": "Ana", "2": "Ben"})], hints=["JSON keys are strings.", "{int(k): v for k, v in loaded.items()}"]),
        task("advanced", "Safe loader", "Write `safe_load(name)` that returns the data in a JSON file, `None` if the file is missing, and `None` if the JSON is broken. Print the result for the three files:\n\n```\n[1, 2, 3]\nNone\nNone\n```",
             requirements=["Catch FileNotFoundError and json.JSONDecodeError."], constraints=CSVC, starter=mk("good.json", "[1, 2, 3]") + mk("broken.json", "[1, 2,") + "import json\n",
             solution=mk("good.json", "[1, 2, 3]") + mk("broken.json", "[1, 2,") + 'import json\n\ndef safe_load(name):\n    try:\n        with open(name, encoding="utf-8") as f:\n            return json.load(f)\n    except (FileNotFoundError, json.JSONDecodeError):\n        return None\n\nfor name in ["good.json", "broken.json", "absent.json"]:\n    print(safe_load(name))',
             out="[1, 2, 3]\nNone\nNone", tests=[T("empty file", "(open('empty.json', 'w').close(), safe_load('empty.json'))[1]", None, hidden=True), T("dict", "(open('d.json', 'w').write('{\"a\": 1}'), safe_load('d.json'))[1]", {"a": 1}, hidden=True)], hints=["Catch both in one except with a tuple.", "json.JSONDecodeError"]),
        task("advanced", "Shop stock", "`stock.json` maps items to quantities. Apply ORDERS (item, qty): sell if there's enough, otherwise print `Not enough ITEM`. Save the stock and print items with fewer than 5 left:\n\n```\nNot enough pears\nLow: apples (3)\nLow: pears (4)\nLow: plums (0)\n```",
             requirements=["Load, update, save."], constraints=CSVC, starter=mk("stock.json", '{"apples": 10, "pears": 4, "plums": 6}') + 'import json\nORDERS = [("apples", 7), ("pears", 5), ("plums", 6)]\n',
             solution=mk("stock.json", '{"apples": 10, "pears": 4, "plums": 6}') + 'import json\nORDERS = [("apples", 7), ("pears", 5), ("plums", 6)]\nwith open("stock.json", encoding="utf-8") as f:\n    stock = json.load(f)\nfor item, qty in ORDERS:\n    if stock.get(item, 0) >= qty:\n        stock[item] -= qty\n    else:\n        print("Not enough", item)\nwith open("stock.json", "w", encoding="utf-8") as f:\n    json.dump(stock, f)\nfor item, qty in stock.items():\n    if qty < 5:\n        print(f"Low: {item} ({qty})")',
             out="Not enough pears\nLow: apples (3)\nLow: pears (4)\nLow: plums (0)", tests=[jfile("stock.json", {"apples": 3, "pears": 4, "plums": 0})], hints=["stock.get(item, 0) >= qty", "Save after applying all orders."]),
        task("advanced", "CSV to JSON", "Convert `people.csv` into `people.json`: a list of dictionaries with `age` as an int. Print how many people were converted and the oldest:\n\n```\nConverted 3 people\nOldest: Ben\n```",
             requirements=["Read with csv.DictReader, write with json.dump."], constraints=CSVC, starter=mk("people.csv", PEOPLE) + "import csv\nimport json\n",
             solution=mk("people.csv", PEOPLE) + 'import csv\nimport json\npeople = []\nwith open("people.csv", encoding="utf-8", newline="") as f:\n    for row in csv.DictReader(f):\n        row["age"] = int(row["age"])\n        people.append(row)\nwith open("people.json", "w", encoding="utf-8") as f:\n    json.dump(people, f, indent=2)\nprint("Converted", len(people), "people")\nprint("Oldest:", max(people, key=lambda p: p["age"])["name"])',
             out="Converted 3 people\nOldest: Ben", tests=[jfile("people.json", [{"name": "Ana", "age": 12, "city": "Leeds"}, {"name": "Ben", "age": 14, "city": "York"}, {"name": "Cy", "age": 13, "city": "Leeds"}])], hints=["DictReader rows are dictionaries already.", "Convert the age before saving."]),
        task("debugging", "Fix: dump order", "The arguments to `json.dump` are the wrong way round. Fix it:\n\n```\nSaved\n```",
             requirements=["Data first, then the file."], constraints=CSVC, starter='import json\ndata = {"level": 3}\nwith open("game.json", "w", encoding="utf-8") as f:\n    json.dump(f, data)\nprint("Saved")\n',
             solution='import json\ndata = {"level": 3}\nwith open("game.json", "w", encoding="utf-8") as f:\n    json.dump(data, f)\nprint("Saved")', out="Saved", tests=[jfile("game.json", {"level": 3})], hints=["json.dump(data, file)", "Swap the two arguments."]),
        task("debugging", "Fix: load or loads", "The program uses `json.load` on a string. Use the string version:\n\n```\nAna\n```",
             requirements=["Keep TEXT as it is."], constraints=CSVC, starter='import json\nTEXT = \'{"name": "Ana"}\'\ndata = json.load(TEXT)\nprint(data["name"])\n',
             solution='import json\nTEXT = \'{"name": "Ana"}\'\ndata = json.loads(TEXT)\nprint(data["name"])', out="Ana", hints=["load reads from a file.", "loads reads from a string."]),
        task("real-world", "To-do list app", "A to-do list saved in `todo.json` (a list of `{\"task\": ..., \"done\": ...}`). Commands until `quit`: `add TEXT`, `done N` (mark task N done), `list` (show `N. [x] TEXT` or `N. [ ] TEXT`, or `Nothing to do`). Save after every change. The setup starts with an empty list:\n\n```\n> add feed the cat\n> add do homework\n> done 1\n> list\n1. [x] feed the cat\n2. [ ] do homework\n> done 5\nNo task 5\n> quit\n```",
             requirements=["Load at the start; save after add and done."], constraints=CSVC + INP, stdin="add feed the cat\nadd do homework\ndone 1\nlist\ndone 5\nquit\n", starter=mk("todo.json", "[]") + "import json\n",
             solution=mk("todo.json", "[]") + 'import json\n\ndef save(tasks):\n    with open("todo.json", "w", encoding="utf-8") as f:\n        json.dump(tasks, f)\n\nwith open("todo.json", encoding="utf-8") as f:\n    tasks = json.load(f)\nwhile True:\n    line = input("> ")\n    if line == "quit":\n        break\n    if line.startswith("add "):\n        tasks.append({"task": line[4:], "done": False})\n        save(tasks)\n    elif line.startswith("done "):\n        n = int(line[5:])\n        if 1 <= n <= len(tasks):\n            tasks[n - 1]["done"] = True\n            save(tasks)\n        else:\n            print("No task", n)\n    elif line == "list":\n        if not tasks:\n            print("Nothing to do")\n        for i, t in enumerate(tasks, start=1):\n            mark = "x" if t["done"] else " "\n            print(f"{i}. [{mark}] {t[\'task\']}")',
             out="> add feed the cat\n> add do homework\n> done 1\n> list\n1. [x] feed the cat\n2. [ ] do homework\n> done 5\nNo task 5\n> quit", sample_lines=2,
             tests=[jfile("todo.json", [{"task": "feed the cat", "done": True}, {"task": "do homework", "done": False}]), T("empty", "run_program('list\\nquit\\n')", "> list\nNothing to do\n> quit", hidden=True)],
             hints=["A small save() function avoids repeating code.", "Task N is tasks[N - 1]."]),
    ],
    challenge=challenge("Intermediate", "Top three",
        "`highscores.json` holds a list of `[name, score]` pairs. Add NEW, keep only the top three by score, save, and print them:\n\n```\n1. Cy 950\n2. Zoe 900\n3. Ana 800\n```",
        requirements=["Sort, slice, save."], constraints=CSVC, starter=mk("highscores.json", '[["Ana", 800], ["Ben", 650], ["Cy", 950]]') + 'import json\nNEW = ["Zoe", 900]\n',
        solution=mk("highscores.json", '[["Ana", 800], ["Ben", 650], ["Cy", 950]]') + 'import json\nNEW = ["Zoe", 900]\nwith open("highscores.json", encoding="utf-8") as f:\n    scores = json.load(f)\nscores.append(NEW)\nscores = sorted(scores, key=lambda s: -s[1])[:3]\nwith open("highscores.json", "w", encoding="utf-8") as f:\n    json.dump(scores, f)\nfor i, (name, score) in enumerate(scores, start=1):\n    print(f"{i}. {name} {score}")',
        out="1. Cy 950\n2. Zoe 900\n3. Ana 800", tests=[jfile("highscores.json", [["Cy", 950], ["Zoe", 900], ["Ana", 800]])],
        hints=["sorted(..., key=lambda s: -s[1])", "[:3] keeps the first three."]),
)

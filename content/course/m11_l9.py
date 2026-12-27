"""Module 11, lesson 9: File management with os."""
from lib import *
from m11_l1_2 import FILE, INP, mk
from m11_l3_4 import wrote

OSC = FILE + ["`import os` loads Python's ready-made file tools; Module 12 explains import fully."]
USES_OS = "'os.' in _SOURCE"

def folder(name, files):
    """Setup code that makes a fresh folder holding these files."""
    code = f"# Setup: this creates a fresh {name} folder for the exercise\nimport os\nimport shutil\nshutil.rmtree({name!r}, ignore_errors=True)\nos.makedirs({name!r})\n"
    for fname, text in files.items():
        code += f"with open(os.path.join({name!r}, {fname!r}), 'w', encoding='utf-8') as setup:\n    setup.write({text!r})\n"
    return code + "\n"

def gone(name):
    return f"# Setup: start without {name}\nimport os\nif os.path.exists({name!r}):\n    os.remove({name!r})\n\n"

def exists(path, value=True):
    return T(f"{path} exists", f"__import__('os').path.exists({path!r})", value, hidden=True)

L9 = lesson(
    title="File management",
    minutes=40,
    objectives=[
        "Check whether a file or folder exists.",
        "Rename and delete files.",
        "Create folders and list what's in them.",
        "Build paths with `os.path.join`.",
        "Find a file's size and extension.",
    ],
    intro=P("""
        So far your programs have worked **inside** files. Real programs also manage the files themselves: make a folder for reports, rename a draft, tidy up old logs, or check that a save file exists before loading it.

        Python's `os` module does what you'd normally do in a file manager, from code.
    """),
    definition=P("""
        The **os** module (operating system) has functions for files and folders:

        ```
        import os
        os.path.exists("save.json")      # True or False
        os.rename("draft.txt", "final.txt")
        os.remove("old.txt")
        os.makedirs("reports", exist_ok=True)
        os.listdir("reports")             # list of names
        ```
    """),
    why=P("""
        - **Avoid crashes**: check a file exists before opening it.
        - **Organise**: create folders and keep files tidy.
        - **Automate**: rename or clean up hundreds of files in a second.
    """),
    how=P("""
        1. `os.path` functions **ask questions**: does it exist? Is it a folder? How big is it?
        2. `os.rename`, `os.remove`, `os.mkdir` and `os.makedirs` **change** things on disk, and can't be undone.
        3. `os.listdir(folder)` returns names in no particular order, so sort them.
        4. Paths are built with `os.path.join`, which uses the right separator for the computer.
        5. Missing files raise `FileNotFoundError`; creating a folder that exists raises `FileExistsError` (unless `exist_ok=True`).
    """),
    syntax=dict(
        code=D('''
            import os

            os.makedirs("notes", exist_ok=True)
            path = os.path.join("notes", "todo.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write("buy milk\\n")
            print(os.path.exists(path), os.path.getsize(path))
        '''),
        notes=[
            "Load the os tools.",
            "Make a folder (no error if it's already there).",
            "Build the path notes/todo.txt.",
            "Open the file inside the folder.",
            "Write a line.",
            "It exists, and holds 9 bytes.",
        ],
    ),
    explanation=[
        dict(heading="The os module", body=P("""
            `import os` gives you two groups of tools:

            - `os.path.…` answers questions about paths.
            - `os.rename`, `os.remove`, `os.listdir`, `os.makedirs` and friends act on files and folders.
        """)),
        dict(heading="Checking files exist", body=P("""
            ```
            os.path.exists("save.json")    # file or folder there?
            os.path.isfile("save.json")    # a file?
            os.path.isdir("reports")       # a folder?
            ```

            Checking first lets you choose what to do, such as start a new save instead of crashing.
        """)),
        dict(heading="Renaming and deleting", body=P("""
            ```
            os.rename("draft.txt", "final.txt")   # also moves: os.rename("a.txt", "old/a.txt")
            os.remove("final.txt")                # deleted for good, no recycle bin
            ```

            Both raise `FileNotFoundError` if the file isn't there.
        """)),
        dict(heading="Folders", body=P("""
            ```
            os.mkdir("photos")                       # FileExistsError if it exists
            os.makedirs("photos/2026", exist_ok=True)  # makes parents too
            names = sorted(os.listdir("photos"))
            os.rmdir("empty_folder")                 # only empty folders
            ```
        """)),
        dict(heading="Paths and sizes", body=P("""
            ```
            path = os.path.join("photos", "cat.jpg")     # photos/cat.jpg
            os.path.basename(path)                       # cat.jpg
            os.path.splitext("cat.jpg")                  # ('cat', '.jpg')
            os.path.getsize(path)                        # size in bytes
            ```
        """)),
    ],
    examples=[
        example("Does it exist?", '''
            import os

            with open("real.txt", "w", encoding="utf-8") as f:
                f.write("here")
            os.makedirs("stuff", exist_ok=True)

            print(os.path.exists("real.txt"), os.path.exists("imaginary_ex.txt"))
            print(os.path.isfile("real.txt"), os.path.isdir("real.txt"))
            print(os.path.isdir("stuff"))
        ''', "True False\nTrue False\nTrue", [
            "Load the os tools.",
            "Setup: create a file...",
            "...with some text.",
            "...and a folder.",
            "One file exists, the other doesn't.",
            "It's a file, not a folder.",
            "stuff is a folder.",
        ]),
        example("Rename, then delete", '''
            import os

            with open("draft.txt", "w", encoding="utf-8") as f:
                f.write("my essay")

            os.rename("draft.txt", "essay.txt")
            print(os.path.exists("draft.txt"), os.path.exists("essay.txt"))
            os.remove("essay.txt")
            print(os.path.exists("essay.txt"))
        ''', "False True\nFalse", [
            "Load the os tools.",
            "Setup: create a draft...",
            "...with some text.",
            "Give it a new name.",
            "The old name is gone; the new one exists.",
            "Delete it for good.",
            "It's gone.",
        ]),
        example("Folders and listing", '''
            import os
            import shutil

            shutil.rmtree("club", ignore_errors=True)
            os.makedirs("club")
            for name in ["zoe.txt", "ana.txt", "ben.txt"]:
                with open(os.path.join("club", name), "w", encoding="utf-8") as f:
                    f.write(name)
            print(sorted(os.listdir("club")))
        ''', "['ana.txt', 'ben.txt', 'zoe.txt']", [
            "Load the os tools.",
            "(shutil can delete a whole folder.)",
            "Setup: remove any old club folder...",
            "...and make a new one.",
            "Three file names.",
            "Build each path inside club...",
            "...and write the file.",
            "listdir order varies, so sort it.",
        ]),
        example("Sizes and extensions", '''
            import os

            with open("poem.txt", "w", encoding="utf-8") as f:
                f.write("Roses are red\\n")

            name, ext = os.path.splitext("poem.txt")
            print(name, ext)
            print(os.path.getsize("poem.txt"), "bytes")
            print(os.path.basename(os.path.join("docs", "poem.txt")))
        ''', "poem .txt\n14 bytes\npoem.txt", [
            "Load the os tools.",
            "Setup: create a file...",
            "...of 14 characters.",
            "Split the name from the extension.",
            "The two parts.",
            "Size on disk: one byte per plain letter.",
            "basename keeps just the last part.",
        ]),
        example("Deleting safely", '''
            import os

            def delete(name):
                try:
                    os.remove(name)
                    return "deleted"
                except FileNotFoundError:
                    return "not found"

            with open("temp.txt", "w", encoding="utf-8") as f:
                f.write("x")
            print(delete("temp.txt"))
            print(delete("temp.txt"))
        ''', "deleted\nnot found", [
            "Load the os tools.",
            "Delete a file without crashing.",
            "Try...",
            "...removing it.",
            "It worked.",
            "It wasn't there...",
            "...so say so.",
            "Setup: create a file...",
            "...with one letter.",
            "The first time it's deleted.",
            "The second time it's already gone.",
        ]),
    ],
    applications=[
        dict(title="Save files", body="Check a save exists before loading it."),
        dict(title="Organising downloads", body="Sort files into folders by type."),
        dict(title="Reports", body="Create a folder per month and write reports into it."),
        dict(title="Clean-up", body="Delete temporary or empty files automatically."),
    ],
    comparison=dict(
        title="os tools at a glance",
        intro="Ask, change, or build.",
        columns=["Tool", "Does", "Can fail with"],
        rows=[
            ["`os.path.exists(p)`", "asks: is it there?", "never fails"],
            ["`os.rename(a, b)`", "renames or moves", "FileNotFoundError"],
            ["`os.remove(p)`", "deletes a file", "FileNotFoundError"],
            ["`os.mkdir(p)`", "makes one folder", "FileExistsError"],
            ["`os.listdir(p)`", "lists a folder", "FileNotFoundError"],
            ["`os.path.join(a, b)`", "builds a path", "never fails"],
        ],
    ),
    mistakes=[
        mistake("Joining paths with +", '''
            path = "data" + "notes.txt"        # datanotes.txt
        ''', '''
            path = os.path.join("data", "notes.txt")
        ''', "join adds the separator for you."),
        mistake("Trusting listdir order", '''
            for name in os.listdir("docs"):
                ...
        ''', '''
            for name in sorted(os.listdir("docs")):
                ...
        ''', "The order isn't guaranteed: sort it."),
        mistake("Deleting without checking", '''
            os.remove("cache.txt")     # crashes if missing
        ''', '''
            if os.path.exists("cache.txt"):
                os.remove("cache.txt")
        ''', "Check first, or catch FileNotFoundError."),
        mistake("mkdir on an existing folder", '''
            os.mkdir("reports")        # FileExistsError the second time
        ''', '''
            os.makedirs("reports", exist_ok=True)
        ''', "exist_ok=True makes it safe to run again."),
    ],
    best=[
        "Check with os.path.exists before risky steps.",
        "Build paths with os.path.join.",
        "Sort os.listdir results.",
        "Use makedirs(..., exist_ok=True) for folders.",
        "Be careful: os.remove can't be undone.",
    ],
    summary=[
        "os.path.exists, isfile and isdir ask about paths.",
        "os.rename renames or moves; os.remove deletes.",
        "os.makedirs creates folders; os.listdir lists them.",
        "os.path.join builds paths safely.",
        "getsize and splitext give size and extension.",
    ],
    quiz=[
        output('''
            import os
            with open("q_m1.txt", "w", encoding="utf-8") as f:
                f.write("hi")
            os.rename("q_m1.txt", "q_m1b.txt")
            print(os.path.exists("q_m1.txt"), os.path.exists("q_m1b.txt"))
        ''', ["False True", "True True", "True False"], 0, "The old name no longer exists.",
            whys={1: "rename doesn't copy.", 2: "The new name exists."}, topic="Renaming and deleting"),
        output('''
            import os
            print(os.path.splitext("photo.jpeg")[1])
        ''', [".jpeg", "jpeg", "photo"], 0, "The extension includes the dot.",
            whys={1: "The dot is kept.", 2: "That's index 0."}, topic="Paths and sizes"),
        output('''
            import os
            with open("q_m2.txt", "w", encoding="utf-8") as f:
                f.write("abcde")
            print(os.path.getsize("q_m2.txt"))
        ''', ["5", "1", "6"], 0, "Five plain letters, five bytes.",
            whys={1: "Size counts bytes, not lines.", 2: "No newline was written."}, topic="Paths and sizes"),
        output('''
            import os
            import shutil
            shutil.rmtree("q_dir", ignore_errors=True)
            os.makedirs("q_dir")
            for n in ["b.txt", "a.txt"]:
                with open(os.path.join("q_dir", n), "w", encoding="utf-8") as f:
                    f.write(n)
            print(sorted(os.listdir("q_dir")))
        ''', ["['a.txt', 'b.txt']", "['b.txt', 'a.txt']", "2"], 0, "sorted() puts the names in order.",
            whys={1: "They were sorted.", 2: "listdir returns names, not a count."}, topic="Folders"),
        choice("Which checks whether `reports` is a folder?", ['os.path.isdir("reports")', 'os.path.isfile("reports")', 'os.listdir("reports")', 'os.mkdir("reports")'], 0,
               "isdir asks about folders.", whys={1: "That checks for a file.", 2: "That lists it (and fails if missing).", 3: "That creates it."}, topic="Checking files exist"),
        choice("What does `os.path.join(\"data\", \"a.txt\")` give on Linux or macOS?", ['"data/a.txt"', '"dataa.txt"', '"data a.txt"', '["data", "a.txt"]'], 0,
               "join adds the separator.", whys={1: "That's what + would do.", 2: "No space is added.", 3: "It returns a string."}, topic="Paths and sizes"),
        error('''
            import os
            print("cleaning up")
            os.remove("never_made_q9.txt")
        ''', 2, "There's no such file to delete.", raises="FileNotFoundError", topic="Renaming and deleting"),
        blanks("Complete the code so it prints `True` even when run twice.", '''
            import os
            os.___("q_box", exist_ok=___)
            print(os.path.isdir("q_box"))
        ''', ["makedirs", "True", "mkdir", "False"], ["makedirs", "True"], "makedirs with exist_ok=True.", expect="True", topic="Folders"),
        match([["os.path.exists", "Is anything at this path?"], ["os.remove", "Delete a file"], ["os.listdir", "Names in a folder"], ["os.rename", "Give a file a new name"]],
              prompt="Match each tool to its job.", topic="The os module"),
        arrange("Arrange the lines so the program prints `False`.", ["import os", 'with open("q_m3.txt", "w", encoding="utf-8") as f:', '    f.write("x")', 'os.remove("q_m3.txt")', 'print(os.path.exists("q_m3.txt"))'],
                "Create, delete, then check.", expect="False", topic="Checking files exist"),
        write("Write `safe_remove(name)` that deletes a file and returns `True`, or returns `False` if it doesn't exist. Create `q_m4.txt`, then print the result of calling it twice.", "True\nFalse", '''
            import os

            def safe_remove(name):
                if os.path.exists(name):
                    os.remove(name)
                    return True
                return False

            with open("q_m4.txt", "w", encoding="utf-8") as f:
                f.write("x")
            print(safe_remove("q_m4.txt"))
            print(safe_remove("q_m4.txt"))
        ''', "Check with os.path.exists first.", topic="Renaming and deleting"),
    ],
    tasks=[
        task("easy", "Which files exist?", "For each name in NAMES, print `NAME: yes` or `NAME: no`:\n\n```\nscores.txt: yes\nmissing_one.txt: no\nnotes.txt: yes\n```",
             requirements=["Use os.path.exists."], constraints=OSC, starter=mk("scores.txt", "1\n") + mk("notes.txt", "hi\n") + gone("missing_one.txt") + 'NAMES = ["scores.txt", "missing_one.txt", "notes.txt"]\n',
             solution=mk("scores.txt", "1\n") + mk("notes.txt", "hi\n") + gone("missing_one.txt") + 'NAMES = ["scores.txt", "missing_one.txt", "notes.txt"]\nfor name in NAMES:\n    print(f"{name}: {\'yes\' if os.path.exists(name) else \'no\'}")',
             out="scores.txt: yes\nmissing_one.txt: no\nnotes.txt: yes", tests=[T("os", "_calls('exists') >= 1", True, hidden=True)], hints=["os.path.exists(name)", "\"yes\" if ... else \"no\""]),
        task("easy", "Rename a draft", "Rename `draft.txt` to `final.txt`, then print whether each name exists:\n\n```\ndraft.txt: False\nfinal.txt: True\n```",
             requirements=["Use os.rename."], constraints=OSC, starter=mk("draft.txt", "The end.\n") + gone("final.txt"),
             solution=mk("draft.txt", "The end.\n") + gone("final.txt") + 'os.rename("draft.txt", "final.txt")\nprint("draft.txt:", os.path.exists("draft.txt"))\nprint("final.txt:", os.path.exists("final.txt"))',
             out="draft.txt: False\nfinal.txt: True", tests=[wrote("final.txt", "The end.\n")], hints=["os.rename(old, new)", "os.path.exists(...)"]),
        task("easy", "Delete if there", "Delete `old.txt` if it exists and print `Deleted`, otherwise print `Nothing to delete`:\n\n```\nDeleted\n```",
             requirements=["Check before deleting."], constraints=OSC, starter=mk("old.txt", "old stuff\n") + "import os\n",
             solution=mk("old.txt", "old stuff\n") + 'import os\nif os.path.exists("old.txt"):\n    os.remove("old.txt")\n    print("Deleted")\nelse:\n    print("Nothing to delete")',
             out="Deleted", tests=[exists("old.txt", False), T("branch", "'Nothing to delete' in _SOURCE", True, hidden=True)], hints=["if os.path.exists(\"old.txt\"):", "os.remove(\"old.txt\")"]),
        task("easy", "A folder for reports", "Make a `reports` folder (safe to run twice), write `Sales: 120` and a newline to `jan.txt` inside it using `os.path.join`, and print the path:\n\n```\nreports/jan.txt\n```",
             requirements=["Use makedirs and os.path.join."], constraints=OSC, starter="import os\n",
             solution='import os\nos.makedirs("reports", exist_ok=True)\npath = os.path.join("reports", "jan.txt")\nwith open(path, "w", encoding="utf-8") as f:\n    f.write("Sales: 120\\n")\nprint(path)',
             out="reports/jan.txt", tests=[wrote("reports/jan.txt", "Sales: 120\n"), T("join", "_calls('join') >= 1", True, hidden=True), T("twice", "run_program() == 'reports/jan.txt'", True, hidden=True)], hints=["os.makedirs(\"reports\", exist_ok=True)", "os.path.join(\"reports\", \"jan.txt\")"]),
        task("easy", "How big?", "Print the size of `essay.txt` in bytes and whether it's bigger than 20 bytes:\n\n```\n26 bytes\nBig: True\n```",
             requirements=["Use os.path.getsize."], constraints=OSC, starter=mk("essay.txt", "Python files are useful.\n\n") + "import os\n",
             solution=mk("essay.txt", "Python files are useful.\n\n") + 'import os\nsize = os.path.getsize("essay.txt")\nprint(size, "bytes")\nprint("Big:", size > 20)',
             out="26 bytes\nBig: True", tests=[T("getsize", "_calls('getsize') >= 1", True, hidden=True)], hints=["os.path.getsize(name)", "Compare with > 20."]),
        task("intermediate", "List the text files", "Print the `.txt` files in the `docs` folder, sorted:\n\n```\nanswers.txt\nnotes.txt\n```",
             requirements=["Use listdir and splitext (or endswith)."], constraints=OSC, starter=folder("docs", {"notes.txt": "n", "data.csv": "a,b", "answers.txt": "42", "pic.png": "?"}),
             solution=folder("docs", {"notes.txt": "n", "data.csv": "a,b", "answers.txt": "42", "pic.png": "?"}) + 'for name in sorted(os.listdir("docs")):\n    if os.path.splitext(name)[1] == ".txt":\n        print(name)',
             out="answers.txt\nnotes.txt", tests=[T("listdir", "_calls('listdir') >= 1", True, hidden=True)], hints=["sorted(os.listdir(\"docs\"))", "os.path.splitext(name)[1] == \".txt\""]),
        task("intermediate", "Safe delete", "Write `delete(name)` that removes a file and returns `deleted`, or returns `not found` (catch FileNotFoundError). Try it on `tmp.txt` twice:\n\n```\ndeleted\nnot found\n```",
             requirements=["Use try-except."], constraints=OSC, starter=mk("tmp.txt", "x") + "import os\n",
             solution=mk("tmp.txt", "x") + 'import os\n\ndef delete(name):\n    try:\n        os.remove(name)\n        return "deleted"\n    except FileNotFoundError:\n        return "not found"\n\nprint(delete("tmp.txt"))\nprint(delete("tmp.txt"))',
             out="deleted\nnot found", tests=[T("other", "list((open('t2.txt', 'w').close(), delete('t2.txt'), delete('t2.txt'))[1:])", ["deleted", "not found"], hidden=True), T("try", "'FileNotFoundError' in _SOURCE", True, hidden=True)], hints=["os.remove inside try.", "except FileNotFoundError:"]),
        task("intermediate", "Back it up", "Copy `diary.txt` into a `backup` folder (create it, safe to rerun) by reading and writing. Print both sizes:\n\n```\nOriginal: 29 bytes\nBackup: 29 bytes\n```",
             requirements=["Use makedirs, os.path.join and getsize."], constraints=OSC, starter=mk("diary.txt", "Mon: rain\nTue: sun\nWed: wind\n") + "import os\n",
             solution=mk("diary.txt", "Mon: rain\nTue: sun\nWed: wind\n") + 'import os\nos.makedirs("backup", exist_ok=True)\ncopy = os.path.join("backup", "diary.txt")\nwith open("diary.txt", encoding="utf-8") as src, open(copy, "w", encoding="utf-8") as dst:\n    dst.write(src.read())\nprint("Original:", os.path.getsize("diary.txt"), "bytes")\nprint("Backup:", os.path.getsize(copy), "bytes")',
             out="Original: 29 bytes\nBackup: 29 bytes", tests=[wrote("backup/diary.txt", "Mon: rain\nTue: sun\nWed: wind\n")], hints=["Read the original, write the copy.", "os.path.getsize on both."]),
        task("intermediate", "Folder size", "Print each file in `photos` with its size (sorted by name), then the total:\n\n```\na.jpg: 10 bytes\nb.jpg: 25 bytes\nc.jpg: 5 bytes\nTotal: 40 bytes\n```",
             requirements=["Use listdir, join and getsize."], constraints=OSC, starter=folder("photos", {"b.jpg": "x" * 25, "a.jpg": "y" * 10, "c.jpg": "z" * 5}),
             solution=folder("photos", {"b.jpg": "x" * 25, "a.jpg": "y" * 10, "c.jpg": "z" * 5}) + 'total = 0\nfor name in sorted(os.listdir("photos")):\n    size = os.path.getsize(os.path.join("photos", name))\n    total += size\n    print(f"{name}: {size} bytes")\nprint(f"Total: {total} bytes")',
             out="a.jpg: 10 bytes\nb.jpg: 25 bytes\nc.jpg: 5 bytes\nTotal: 40 bytes", tests=[T("join", "_calls('join') >= 1", True, hidden=True)], hints=["getsize needs the full path.", "os.path.join(\"photos\", name)"]),
        task("intermediate", "Mark as done", "Rename every `.txt` file in `inbox` to start with `done_`. Print the folder's sorted contents afterwards:\n\n```\n['done_a.txt', 'done_b.txt', 'keep.csv']\n```",
             requirements=["Use os.rename with joined paths."], constraints=OSC, starter=folder("inbox", {"a.txt": "1", "b.txt": "2", "keep.csv": "3"}),
             solution=folder("inbox", {"a.txt": "1", "b.txt": "2", "keep.csv": "3"}) + 'for name in os.listdir("inbox"):\n    if name.endswith(".txt"):\n        os.rename(os.path.join("inbox", name), os.path.join("inbox", "done_" + name))\nprint(sorted(os.listdir("inbox")))',
             out="['done_a.txt', 'done_b.txt', 'keep.csv']", tests=[wrote("inbox/done_b.txt", "2")], hints=["Both paths need the folder name.", "\"done_\" + name"]),
        task("advanced", "Sort the downloads", "Move each file in `downloads` into a subfolder named after its extension (without the dot), e.g. `downloads/txt/notes.txt`. Then print each subfolder and its sorted files:\n\n```\ncsv: ['data.csv']\npng: ['cat.png', 'dog.png']\ntxt: ['notes.txt', 'todo.txt']\n```",
             requirements=["Use splitext, makedirs and rename."], constraints=OSC, starter=folder("downloads", {"notes.txt": "n", "cat.png": "c", "data.csv": "d", "todo.txt": "t", "dog.png": "g"}),
             solution=folder("downloads", {"notes.txt": "n", "cat.png": "c", "data.csv": "d", "todo.txt": "t", "dog.png": "g"}) + 'for name in os.listdir("downloads"):\n    path = os.path.join("downloads", name)\n    if os.path.isfile(path):\n        ext = os.path.splitext(name)[1][1:]\n        os.makedirs(os.path.join("downloads", ext), exist_ok=True)\n        os.rename(path, os.path.join("downloads", ext, name))\nfor sub in sorted(os.listdir("downloads")):\n    print(f"{sub}: {sorted(os.listdir(os.path.join(\'downloads\', sub)))}")',
             out="csv: ['data.csv']\npng: ['cat.png', 'dog.png']\ntxt: ['notes.txt', 'todo.txt']", tests=[exists("downloads/png/dog.png"), exists("downloads/notes.txt", False)], hints=["splitext(name)[1][1:] drops the dot.", "Skip anything that isn't a file."]),
        task("advanced", "Next free name", "Write `next_name(folder, base)` that returns the first path `folder/base1.txt`, `folder/base2.txt`, … that doesn't exist. Use it to create three reports in `out_reports` (the setup empties it), writing `Report N` in each. Print the sorted folder:\n\n```\n['report1.txt', 'report2.txt', 'report3.txt']\n```",
             requirements=["Use a while loop and os.path.exists."], constraints=OSC, starter=folder("out_reports", {}),
             solution=folder("out_reports", {}) + 'def next_name(folder, base):\n    n = 1\n    while os.path.exists(os.path.join(folder, f"{base}{n}.txt")):\n        n += 1\n    return os.path.join(folder, f"{base}{n}.txt")\n\nfor i in range(1, 4):\n    with open(next_name("out_reports", "report"), "w", encoding="utf-8") as f:\n        f.write(f"Report {i}\\n")\nprint(sorted(os.listdir("out_reports")))',
             out="['report1.txt', 'report2.txt', 'report3.txt']", tests=[wrote("out_reports/report2.txt", "Report 2\n"), T("next", "next_name('out_reports', 'report')", "out_reports/report4.txt", hidden=True)], hints=["Start at 1 and count up while the name exists.", "os.path.join(folder, f\"{base}{n}.txt\")"]),
        task("advanced", "Tidy the logs", "Delete every empty file in `logs`. Print the names removed (sorted), then what's left:\n\n```\nRemoved: ['b.log', 'd.log']\nLeft: ['a.log', 'c.log']\n```",
             requirements=["Use getsize and remove."], constraints=OSC, starter=folder("logs", {"a.log": "start\n", "b.log": "", "c.log": "error\n", "d.log": ""}),
             solution=folder("logs", {"a.log": "start\n", "b.log": "", "c.log": "error\n", "d.log": ""}) + 'removed = []\nfor name in sorted(os.listdir("logs")):\n    path = os.path.join("logs", name)\n    if os.path.getsize(path) == 0:\n        os.remove(path)\n        removed.append(name)\nprint("Removed:", removed)\nprint("Left:", sorted(os.listdir("logs")))',
             out="Removed: ['b.log', 'd.log']\nLeft: ['a.log', 'c.log']", tests=[exists("logs/b.log", False), exists("logs/a.log")], hints=["os.path.getsize(path) == 0", "Remove using the full path."]),
        task("debugging", "Fix: crash on a missing file", "The program crashes because `cache.txt` doesn't exist. Only delete it if it's there:\n\n```\nCache cleared\n```",
             requirements=["Keep the message."], constraints=OSC, starter=gone("cache.txt") + 'os.remove("cache.txt")\nprint("Cache cleared")\n',
             solution=gone("cache.txt") + 'if os.path.exists("cache.txt"):\n    os.remove("cache.txt")\nprint("Cache cleared")', out="Cache cleared", hints=["os.remove fails on a missing file.", "if os.path.exists(\"cache.txt\"):"]),
        task("debugging", "Fix: broken path", "The path is built with `+`, giving `datanotes.txt`. Build it properly:\n\n```\nRemember the milk\n```",
             requirements=["Use os.path.join."], constraints=OSC, starter=folder("data", {"notes.txt": "Remember the milk\n"}) + 'path = "data" + "notes.txt"\nwith open(path, encoding="utf-8") as f:\n    print(f.read(), end="")\n',
             solution=folder("data", {"notes.txt": "Remember the milk\n"}) + 'path = os.path.join("data", "notes.txt")\nwith open(path, encoding="utf-8") as f:\n    print(f.read(), end="")', out="Remember the milk", hints=["+ doesn't add a separator.", "os.path.join(\"data\", \"notes.txt\")"]),
        task("real-world", "Mini file manager", "Commands until `quit`, all working inside the `fm` folder (the setup empties it): `list` (sorted names or `Empty`), `new NAME` (create an empty file), `del NAME`, `ren OLD NEW`, `size NAME`. A missing file prints `No such file`:\n\n```\n> new a.txt\n> new b.txt\n> ren a.txt c.txt\n> list\nb.txt\nc.txt\n> size c.txt\n0 bytes\n> del zz.txt\nNo such file\n> quit\n```",
             requirements=["Use os functions with joined paths."], constraints=OSC + INP, stdin="new a.txt\nnew b.txt\nren a.txt c.txt\nlist\nsize c.txt\ndel zz.txt\nquit\n", starter=folder("fm", {}),
             solution=folder("fm", {}) + 'def p(name):\n    return os.path.join("fm", name)\n\nwhile True:\n    parts = input("> ").split()\n    if parts == ["quit"]:\n        break\n    try:\n        if parts == ["list"]:\n            names = sorted(os.listdir("fm"))\n            print("\\n".join(names) if names else "Empty")\n        elif parts[0] == "new":\n            open(p(parts[1]), "w").close()\n        elif parts[0] == "del":\n            os.remove(p(parts[1]))\n        elif parts[0] == "ren":\n            if not os.path.exists(p(parts[1])):\n                raise FileNotFoundError\n            os.rename(p(parts[1]), p(parts[2]))\n        elif parts[0] == "size":\n            print(os.path.getsize(p(parts[1])), "bytes")\n    except FileNotFoundError:\n        print("No such file")',
             out="> new a.txt\n> new b.txt\n> ren a.txt c.txt\n> list\nb.txt\nc.txt\n> size c.txt\n0 bytes\n> del zz.txt\nNo such file\n> quit", sample_lines=2,
             tests=[exists("fm/c.txt"), exists("fm/a.txt", False), T("empty", "run_program('list\\nquit\\n')", "> list\nEmpty\n> quit", hidden=True)],
             hints=["A tiny helper p(name) joins \"fm\" and the name.", "Catch FileNotFoundError around the commands."]),
    ],
    challenge=challenge("Intermediate", "Count by type",
        "Count the files in `mixed` by extension and print them sorted by extension:\n\n```\n.csv: 1\n.jpg: 3\n.txt: 2\n```",
        requirements=["Use listdir and splitext."], constraints=OSC, starter=folder("mixed", {"a.jpg": "1", "b.txt": "2", "c.jpg": "3", "d.csv": "4", "e.txt": "5", "f.jpg": "6"}),
        solution=folder("mixed", {"a.jpg": "1", "b.txt": "2", "c.jpg": "3", "d.csv": "4", "e.txt": "5", "f.jpg": "6"}) + 'counts = {}\nfor name in os.listdir("mixed"):\n    ext = os.path.splitext(name)[1]\n    counts[ext] = counts.get(ext, 0) + 1\nfor ext in sorted(counts):\n    print(f"{ext}: {counts[ext]}")',
        out=".csv: 1\n.jpg: 3\n.txt: 2", tests=[T("os", USES_OS, True, hidden=True)],
        hints=["os.path.splitext(name)[1]", "counts.get(ext, 0) + 1"]),
)

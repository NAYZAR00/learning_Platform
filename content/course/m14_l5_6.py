"""Module 14, lessons 5-6: Context managers and Regular expressions."""
from lib import *
from m11_l1_2 import INP, mk
from m12_l1_2 import MOD


def R(s):
    """Dedented solution code with no final newline (for regex code written as raw strings)."""
    return D(s).rstrip("\n")


L5 = lesson(
    title="Context managers",
    minutes=40,
    objectives=[
        "Use the with statement for files and other resources.",
        "Explain the setup and clean-up that with does for you.",
        "Write a context manager class with `__enter__` and `__exit__`.",
        "Write a context manager quickly with `contextlib.contextmanager`.",
        "Decide in `__exit__` whether to handle an exception.",
    ],
    intro=P("""
        You've written `with open("notes.txt") as f:` since Module 11. The file closes itself at the end of the block, even if an error happens inside. That reliable "set up, then always clean up" pattern is a **context manager**.

        Files aren't the only things that need cleaning up: timers need stopping, temporary changes need undoing, locks need releasing. In this lesson you'll write context managers of your own.
    """),
    definition=P("""
        A **context manager** is an object that sets something up when a `with` block starts and cleans it up when the block ends, however it ends:

        ```
        with manager as value:   # manager.__enter__() runs; its result goes in value
            ...                  # the block
                                 # manager.__exit__(...) runs, even after an error
        ```
    """),
    why=P("""
        - **Clean-up you can't forget**: closing, saving and restoring happen automatically.
        - **Safe with errors**: `__exit__` runs even when the block raises an exception.
        - **Readable**: the block shows exactly where a resource is in use.
    """),
    how=P("""
        1. Use `with something as name:` for anything that needs clean-up.
        2. To write one as a class, give it `__enter__(self)` (setup; return the value for `as`) and `__exit__(self, exc_type, exc, tb)` (clean-up).
        3. Return True from `__exit__` only if you want to swallow an exception.
        4. For a quick one, write a generator with `@contextmanager`: code before `yield` is setup, code after it (in `finally`) is clean-up.
    """),
    syntax=dict(
        code=D('''
            class Section:
                def __init__(self, title):
                    self.title = title
                def __enter__(self):
                    print(f"<{self.title}>")
                    return self
                def __exit__(self, exc_type, exc, tb):
                    print(f"</{self.title}>")

            with Section("main"):
                print("content")
        '''),
        notes=[
            "A context manager class.",
            "Constructor.",
            "Store the title.",
            "Runs when the with block starts.",
            "The setup.",
            "This becomes the as value.",
            "Runs when the block ends, however it ends.",
            "The clean-up.",
            "Use it.",
            "<main>, content, </main>.",
        ],
    ),
    explanation=[
        dict(heading="The with statement", body=P("""
            ```
            with open("log.txt", "a", encoding="utf-8") as f:
                f.write("started\\n")
            # f is closed here
            ```

            Several managers can share one `with`: `with open("a.txt") as a, open("b.txt", "w") as b:`.
        """)),
        dict(heading="What with does for you", body=P("""
            The with statement is roughly:

            ```
            value = manager.__enter__()
            try:
                ...block...
            finally:
                manager.__exit__(...)
            ```

            So clean-up always happens, even after `return`, `break` or an error.
        """)),
        dict(heading="Writing a context manager class", body=P("""
            ```
            class Timer:
                def __enter__(self):
                    self.start = time.perf_counter()
                    return self
                def __exit__(self, exc_type, exc, tb):
                    self.seconds = time.perf_counter() - self.start
            ```

            `__exit__` receives the exception's type, the exception and its traceback, or three `None`s if the block finished normally.
        """)),
        dict(heading="contextlib.contextmanager", body=P("""
            ```
            from contextlib import contextmanager

            @contextmanager
            def tag(name):
                print(f"<{name}>")
                try:
                    yield            # the with block runs here
                finally:
                    print(f"</{name}>")
            ```

            `yield value` gives the `as` value. The `try/finally` makes sure the clean-up runs after an error.
        """)),
        dict(heading="Handling exceptions in __exit__", body=P("""
            If the block raises, `__exit__` gets the details. Returning True **swallows** the exception; returning None or False lets it carry on:

            ```
            def __exit__(self, exc_type, exc, tb):
                if exc_type is ValueError:
                    print("Ignored:", exc)
                    return True      # handled
            ```

            Only swallow errors you really mean to handle.
        """)),
    ],
    examples=[
        example("Files close themselves", '''
            with open("note.txt", "w", encoding="utf-8") as f:
                f.write("hello\\n")
            print(f.closed)
            with open("note.txt", encoding="utf-8") as f:
                print(f.read().strip(), f.closed)
        ''', "True\nhello False", [
            "Open for writing.",
            "Write a line.",
            "Closed once the block ended.",
            "Open again for reading.",
            "Still open inside the block.",
        ]),
        example("Clean-up even after an error", '''
            class Door:
                def __enter__(self):
                    print("door opened")
                    return self

                def __exit__(self, exc_type, exc, tb):
                    print("door closed")

            try:
                with Door():
                    print("inside")
                    raise ValueError("fire alarm")
            except ValueError as e:
                print("Error:", e)
        ''', "door opened\ninside\ndoor closed\nError: fire alarm", [
            "A context manager.",
            "Setup...",
            "...says what it did.",
            "Return the object.",
            "Clean-up...",
            "...always runs.",
            "Catch the error outside.",
            "Start the block.",
            "Some work.",
            "Something goes wrong.",
            "The door still closed first.",
            "Then the error is handled.",
        ]),
        example("Values from __enter__", '''
            class Basket:
                def __enter__(self):
                    self.items = []
                    return self.items

                def __exit__(self, exc_type, exc, tb):
                    print("Checked out:", ", ".join(self.items))

            with Basket() as items:
                items.append("tea")
                items.append("cake")
        ''', "Checked out: tea, cake", [
            "A context manager.",
            "Setup.",
            "Make an empty list.",
            "This list goes into as.",
            "Clean-up.",
            "Report what was collected.",
            "items is the list.",
            "Fill it...",
            "...inside the block.",
        ]),
        example("A generator-based manager", '''
            from contextlib import contextmanager

            @contextmanager
            def tag(name):
                print(f"<{name}>")
                try:
                    yield
                finally:
                    print(f"</{name}>")

            with tag("ul"):
                with tag("li"):
                    print("Apples")
        ''', "<ul>\n<li>\nApples\n</li>\n</ul>", [
            "The decorator.",
            "Turns the generator into a context manager.",
            "A generator function.",
            "Setup.",
            "Protect the clean-up.",
            "The with block runs here.",
            "Always...",
            "...clean up.",
            "Nested managers...",
            "...clean up in reverse order.",
            "The innermost block.",
        ]),
        example("Swallowing one kind of error", '''
            class Ignore:
                def __init__(self, kind):
                    self.kind = kind

                def __enter__(self):
                    return self

                def __exit__(self, exc_type, exc, tb):
                    if exc_type is self.kind:
                        print("Ignored:", exc)
                        return True

            with Ignore(ZeroDivisionError):
                print(10 / 0)
            print("Still running")
        ''', "Ignored: division by zero\nStill running", [
            "A context manager.",
            "Constructor.",
            "Which error to ignore.",
            "Setup.",
            "Nothing to set up.",
            "Clean-up with error details.",
            "Only the chosen kind...",
            "...is reported...",
            "...and swallowed.",
            "Use it.",
            "This raises.",
            "The program carries on.",
        ]),
    ],
    applications=[
        dict(title="Files and connections", body="Files, network connections and databases close automatically."),
        dict(title="Timing", body="with Timer() as t: measures how long a block takes."),
        dict(title="Temporary changes", body="Change a setting or folder, then put it back afterwards."),
        dict(title="Tests", body="Check that a block raises an error, or capture what it prints."),
    ],
    comparison=dict(
        title="Two ways to write a context manager",
        intro="Both work with with.",
        columns=["", "Class", "@contextmanager"],
        rows=[
            ["Setup", "__enter__", "code before yield"],
            ["as value", "return from __enter__", "yield value"],
            ["Clean-up", "__exit__", "finally after yield"],
            ["Handle errors", "inspect exc_type, return True", "except around yield"],
            ["Best for", "reusable objects with state", "quick, one-off managers"],
        ],
    ),
    mistakes=[
        mistake("Forgetting to return from __enter__", '''
            def __enter__(self):
                self.items = []      # as gets None
        ''', '''
            def __enter__(self):
                self.items = []
                return self
        ''', "Whatever __enter__ returns goes into the as name."),
        mistake("No finally in a generator manager", '''
            @contextmanager
            def tag(name):
                print("<b>")
                yield
                print("</b>")        # skipped if the block raises
        ''', '''
            @contextmanager
            def tag(name):
                print("<b>")
                try:
                    yield
                finally:
                    print("</b>")
        ''', "Use try/finally so clean-up always runs."),
        mistake("Swallowing every error", '''
            def __exit__(self, exc_type, exc, tb):
                return True          # hides all bugs
        ''', '''
            def __exit__(self, exc_type, exc, tb):
                self.close()         # returns None: errors carry on
        ''', "Return True only for errors you truly handle."),
        mistake("Using the resource after the block", '''
            with open("a.txt") as f:
                pass
            f.read()                 # ValueError: I/O operation on closed file
        ''', '''
            with open("a.txt") as f:
                text = f.read()
        ''', "Do the work inside the block."),
    ],
    best=[
        "Use with for every file and resource that needs closing.",
        "Return a useful object from __enter__.",
        "Make clean-up safe to run even after an error.",
        "Use @contextmanager with try/finally for quick managers.",
        "Let exceptions carry on unless you really handle them.",
    ],
    summary=[
        "with sets something up and always cleans it up.",
        "It calls __enter__ at the start and __exit__ at the end.",
        "A class needs __enter__ and __exit__.",
        "@contextmanager turns a generator into a context manager.",
        "Returning True from __exit__ swallows the exception.",
    ],
    quiz=[
        output('''
            class M:
                def __enter__(self):
                    print("in")
                    return 5
                def __exit__(self, *args):
                    print("out")
            with M() as x:
                print(x * 2)
        ''', ["in\n10\nout", "10\nin\nout", "in\nout\n10"], 0, "enter, the block, then exit.",
            whys={1: "__enter__ runs first.", 2: "__exit__ runs after the block."}, topic="Writing a context manager class"),
        output('''
            from contextlib import contextmanager
            @contextmanager
            def box():
                print("[")
                try:
                    yield "x"
                finally:
                    print("]")
            with box() as v:
                print(v)
        ''', ["[\nx\n]", "x\n[\n]", "[\n]\nx"], 0, "Code before yield, the block, then the finally.",
            whys={1: "The setup runs first.", 2: "The block runs at the yield."}, topic="contextlib.contextmanager"),
        output('''
            class Quiet:
                def __enter__(self):
                    return self
                def __exit__(self, exc_type, exc, tb):
                    return exc_type is KeyError
            with Quiet():
                {}["missing"]
            print("after")
        ''', ["after", "KeyError", "Nothing"], 0, "__exit__ returns True for KeyError, swallowing it.",
            whys={1: "The KeyError is swallowed.", 2: "The program carries on."}, topic="Handling exceptions in __exit__"),
        output('''
            with open("t.txt", "w", encoding="utf-8") as f:
                f.write("abc")
            print(f.closed)
        ''', ["True", "False", "abc"], 0, "with closes the file at the end of the block.",
            whys={1: "The block has ended.", 2: "f.closed is a True/False value."}, topic="The with statement"),
        choice("When does `__exit__` run?", ["When the with block ends, whether normally or because of an error", "Only if there is no error", "Only if there is an error", "When the program ends"], 0,
               "That's what makes clean-up reliable.", whys={1: "It also runs after errors.", 2: "It also runs normally.", 3: "It runs at the end of the block."}, topic="What with does for you"),
        choice("What goes into `x` in `with manager as x:`?", ["What manager.__enter__() returns", "The manager itself, always", "What __exit__ returns", "None"], 0,
               "Often __enter__ returns self, but it can return anything.", whys={1: "Only if __enter__ returns self.", 2: "That's for swallowing errors.", 3: "Only if __enter__ returns nothing."}, topic="Writing a context manager class"),
        error('''
            with open("data.txt", "w", encoding="utf-8") as f:
                f.write("1 2 3")
            f.write("4")
        ''', 2, "The file is already closed after the with block.", raises="ValueError", topic="The with statement"),
        blanks("Complete the class so the program prints `start`, `work`, `stop`.", '''
            class Job:
                def ___(self):
                    print("start")
                    return self
                def ___(self, exc_type, exc, tb):
                    print("stop")
            with Job():
                print("work")
        ''', ["__enter__", "__exit__", "__init__", "__del__"], ["__enter__", "__exit__"], "Setup in __enter__, clean-up in __exit__.", expect="start\nwork\nstop", topic="Writing a context manager class"),
        match([["__enter__", "Runs when the block starts"], ["__exit__", "Runs when the block ends"], ["return True in __exit__", "Swallows the exception"], ["@contextmanager", "Turns a generator into a manager"]],
              prompt="Match each piece to what it does.", topic="Handling exceptions in __exit__"),
        arrange("Arrange the lines so the program prints `<p>`, `Hi`, `</p>`.", ["from contextlib import contextmanager", "@contextmanager", "def para():", '    print("<p>")', "    try:", "        yield", "    finally:", '        print("</p>")', "with para():", '    print("Hi")'],
                "Setup, yield inside try, clean-up in finally.", expect="<p>\nHi\n</p>", topic="contextlib.contextmanager"),
        write("Write a class `Loud` whose `__enter__` prints `ON` and `__exit__` prints `OFF`, and use it around `print(\"music\")`.", "ON\nmusic\nOFF", '''
            class Loud:
                def __enter__(self):
                    print("ON")
                    return self

                def __exit__(self, exc_type, exc, tb):
                    print("OFF")

            with Loud():
                print("music")
        ''', "__exit__ needs three extra parameters.", topic="Writing a context manager class"),
    ],
    tasks=[
        task("easy", "Write with with", "Use a with block to write the three lines to `todo.txt`, then another to read the file and print it:\n\n```\nbuy milk\nwalk dog\nhomework\nClosed: True\n```",
             requirements=["Two with blocks; no close() calls."], constraints=MOD, starter='TASKS = ["buy milk", "walk dog", "homework"]\n',
             solution='TASKS = ["buy milk", "walk dog", "homework"]\nwith open("todo.txt", "w", encoding="utf-8") as f:\n    for t in TASKS:\n        f.write(t + "\\n")\nwith open("todo.txt", encoding="utf-8") as f:\n    print(f.read(), end="")\nprint("Closed:", f.closed)',
             out="buy milk\nwalk dog\nhomework\nClosed: True", tests=[T("file", "_file('todo.txt')", "buy milk\nwalk dog\nhomework\n", hidden=True), T("no close", "'.close()' not in _SOURCE and _SOURCE.count('with ') >= 2", True, hidden=True)], hints=["with open(...) as f:", "f.closed is True after the block."]),
        task("easy", "Two files at once", "Copy `in.txt` to `out.txt` in upper case, opening both files in one with statement:\n\n```\nCopied 2 lines\n```",
             requirements=["One with statement opens both files."], constraints=MOD, starter=mk("in.txt", "hello\nworld\n"),
             solution=mk("in.txt", "hello\nworld\n") + 'count = 0\nwith open("in.txt", encoding="utf-8") as src, open("out.txt", "w", encoding="utf-8") as dst:\n    for line in src:\n        dst.write(line.upper())\n        count += 1\nprint("Copied", count, "lines")',
             out="Copied 2 lines", tests=[T("out.txt", "_file('out.txt')", "HELLO\nWORLD\n", hidden=True)], hints=["with open(a) as src, open(b, \"w\") as dst:", "Write line.upper() for each line."]),
        task("easy", "Section printer", "Write a class `Section(title)` whose `__enter__` prints `== TITLE ==` (upper case) and whose `__exit__` prints `-- end --`:\n\n```\n== FRUIT ==\napples\npears\n-- end --\n```",
             requirements=["Upper-case the title."], constraints=MOD, starter="",
             solution='class Section:\n    def __init__(self, title):\n        self.title = title\n\n    def __enter__(self):\n        print(f"== {self.title.upper()} ==")\n        return self\n\n    def __exit__(self, exc_type, exc, tb):\n        print("-- end --")\n\n\nwith Section("Fruit"):\n    print("apples")\n    print("pears")',
             out="== FRUIT ==\napples\npears\n-- end --", tests=[T("class", "output_of(lambda: Section('x').__enter__())", "== X ==", hidden=True)], hints=["__enter__ prints and returns self.", "__exit__(self, exc_type, exc, tb)"]),
        task("easy", "A value for as", "Write a class `Tally` whose `__enter__` returns a new empty list and whose `__exit__` prints how many items were added and their total:\n\n```\n3 items, total 17\n```",
             requirements=["Keep the list on self too."], constraints=MOD, starter="",
             solution='class Tally:\n    def __enter__(self):\n        self.items = []\n        return self.items\n\n    def __exit__(self, exc_type, exc, tb):\n        print(f"{len(self.items)} items, total {sum(self.items)}")\n\n\nwith Tally() as items:\n    items.append(5)\n    items.append(8)\n    items.append(4)',
             out="3 items, total 17", tests=[T("empty", "(lambda t: (t.__enter__().extend([1, 2]), output_of(lambda: t.__exit__(None, None, None)))[1])(Tally())", "2 items, total 3", hidden=True)], hints=["return self.items from __enter__.", "Print in __exit__."]),
        task("easy", "Generator manager", "Use `@contextmanager` to write `stars()` which prints `****` before and after the block (in a finally):\n\n```\n****\nWell done!\n****\n```",
             requirements=["Use try/finally around yield."], constraints=MOD, starter="from contextlib import contextmanager\n",
             solution='from contextlib import contextmanager\n\n\n@contextmanager\ndef stars():\n    print("****")\n    try:\n        yield\n    finally:\n        print("****")\n\n\nwith stars():\n    print("Well done!")', out="****\nWell done!\n****",
             tests=[T("finally", "'finally' in _SOURCE and '@contextmanager' in _SOURCE", True, hidden=True)], hints=["Setup, then try: yield, then finally:.", "Decorate with @contextmanager."]),
        task("intermediate", "Always closed", "Write a class `Door` that prints `opened` on enter and `closed` on exit. Show the door closes even when the block raises:\n\n```\nopened\nchecking\nclosed\nProblem: lock jammed\n```",
             requirements=["Catch the error outside the with."], constraints=MOD, starter="",
             solution='class Door:\n    def __enter__(self):\n        print("opened")\n        return self\n\n    def __exit__(self, exc_type, exc, tb):\n        print("closed")\n\n\ntry:\n    with Door():\n        print("checking")\n        raise RuntimeError("lock jammed")\nexcept RuntimeError as e:\n    print("Problem:", e)',
             out="opened\nchecking\nclosed\nProblem: lock jammed", tests=[T("doesn't swallow", "output_of(lambda: print(bool(Door().__exit__(KeyError, KeyError('x'), None))))", "closed\nFalse", hidden=True)], hints=["__exit__ returns nothing, so the error carries on.", "Wrap the with in try/except."]),
        task("intermediate", "Indenter", "Write a class `Indent` that keeps a level (class attribute starting at 0): entering adds 1, leaving takes 1 away. A helper `say(text)` prints text indented by two spaces per level:\n\n```\nMenu\n  Drinks\n    Tea\n    Coffee\n  Food\n    Soup\n```",
             requirements=["Nesting with blocks changes the level."], constraints=MOD, starter="",
             solution='class Indent:\n    level = 0\n\n    def __enter__(self):\n        Indent.level += 1\n        return self\n\n    def __exit__(self, exc_type, exc, tb):\n        Indent.level -= 1\n\n\ndef say(text):\n    print("  " * Indent.level + text)\n\n\nsay("Menu")\nwith Indent():\n    say("Drinks")\n    with Indent():\n        say("Tea")\n        say("Coffee")\n    say("Food")\n    with Indent():\n        say("Soup")',
             out="Menu\n  Drinks\n    Tea\n    Coffee\n  Food\n    Soup", tests=[T("back to 0", "Indent.level", 0, hidden=True)], hints=["Change Indent.level in __enter__ and __exit__.", "\"  \" * Indent.level"]),
        task("intermediate", "Ignore one error", "Write `Ignore(kind)`, a context manager that swallows exceptions of that kind (printing `Ignored: MESSAGE`) and lets others through:\n\n```\nIgnored: no such key\nStill running\nNot ignored: bad value\n```",
             requirements=["Return True only for the chosen kind."], constraints=MOD, starter="",
             solution='class Ignore:\n    def __init__(self, kind):\n        self.kind = kind\n\n    def __enter__(self):\n        return self\n\n    def __exit__(self, exc_type, exc, tb):\n        if exc_type is not None and issubclass(exc_type, self.kind):\n            print("Ignored:", exc.args[0])\n            return True\n        return False\n\n\nwith Ignore(KeyError):\n    raise KeyError("no such key")\nprint("Still running")\ntry:\n    with Ignore(KeyError):\n        raise ValueError("bad value")\nexcept ValueError as e:\n    print("Not ignored:", e)',
             out="Ignored: no such key\nStill running\nNot ignored: bad value", tests=[T("no error", "Ignore(KeyError).__exit__(None, None, None)", False, hidden=True)], hints=["exc_type is None when the block finished normally.", "exc.args[0] is the message (str() of a KeyError adds quotes)."]),
        task("intermediate", "Temporary setting", "SETTINGS holds the current settings. Write a generator manager `temporary(key, value)` that changes a setting for the block and always puts the old value back:\n\n```\ntheme: light\ntheme: dark\ntheme: light\n```",
             requirements=["Restore in a finally."], constraints=MOD, starter='from contextlib import contextmanager\n\nSETTINGS = {"theme": "light"}\n',
             solution='from contextlib import contextmanager\n\nSETTINGS = {"theme": "light"}\n\n\n@contextmanager\ndef temporary(key, value):\n    old = SETTINGS[key]\n    SETTINGS[key] = value\n    try:\n        yield\n    finally:\n        SETTINGS[key] = old\n\n\nprint("theme:", SETTINGS["theme"])\nwith temporary("theme", "dark"):\n    print("theme:", SETTINGS["theme"])\nprint("theme:", SETTINGS["theme"])',
             out="theme: light\ntheme: dark\ntheme: light", tests=[T("after error", "(lambda cm: (cm.__enter__(), SETTINGS['theme'], cm.__exit__(None, None, None), SETTINGS['theme'])[1::2])(temporary('theme', 'blue'))", ["blue", "light"], hidden=True)], hints=["Save the old value before changing it.", "Put it back in finally."]),
        task("intermediate", "Log writer", "Write a class `Logger(filename)` whose `__enter__` opens the file for appending and returns self, with a method `log(text)` writing `[N] TEXT` lines (N counting from 1), and whose `__exit__` writes `closed` and closes the file. Log in two separate blocks, then print the file:\n\n```\n[1] start\n[2] working\nclosed\n[1] again\nclosed\n```",
             requirements=["The file is opened in __enter__ and closed in __exit__."], constraints=MOD, starter="",
             solution='class Logger:\n    def __init__(self, filename):\n        self.filename = filename\n\n    def __enter__(self):\n        self.file = open(self.filename, "a", encoding="utf-8")\n        self.count = 0\n        return self\n\n    def log(self, text):\n        self.count += 1\n        self.file.write(f"[{self.count}] {text}\\n")\n\n    def __exit__(self, exc_type, exc, tb):\n        self.file.write("closed\\n")\n        self.file.close()\n\n\nwith Logger("app.log") as log:\n    log.log("start")\n    log.log("working")\nwith Logger("app.log") as log:\n    log.log("again")\nwith open("app.log", encoding="utf-8") as f:\n    print(f.read(), end="")',
             out="[1] start\n[2] working\nclosed\n[1] again\nclosed", tests=[T("closed", "log.file.closed", True, hidden=True)], hints=["Open with mode \"a\" in __enter__.", "Close in __exit__ after writing closed."]),
        task("advanced", "Transaction", "Write a class `Transaction(account)` for a dictionary account: `__enter__` saves a copy of the balance; if the block raises, `__exit__` puts the old balance back, prints `Rolled back: MESSAGE` and swallows the error. Run two transfers:\n\n```\nBalance: 70\nRolled back: not enough money\nBalance: 70\n```",
             requirements=["Restore only when there was an error."], constraints=MOD, starter='ACCOUNT = {"balance": 100}\n\n\ndef withdraw(account, amount):\n    account["balance"] -= amount\n    if account["balance"] < 0:\n        raise ValueError("not enough money")\n',
             solution='ACCOUNT = {"balance": 100}\n\n\ndef withdraw(account, amount):\n    account["balance"] -= amount\n    if account["balance"] < 0:\n        raise ValueError("not enough money")\n\n\nclass Transaction:\n    def __init__(self, account):\n        self.account = account\n\n    def __enter__(self):\n        self.saved = self.account["balance"]\n        return self.account\n\n    def __exit__(self, exc_type, exc, tb):\n        if exc_type is not None:\n            self.account["balance"] = self.saved\n            print("Rolled back:", exc)\n            return True\n\n\nwith Transaction(ACCOUNT) as acc:\n    withdraw(acc, 30)\nprint("Balance:", ACCOUNT["balance"])\nwith Transaction(ACCOUNT) as acc:\n    withdraw(acc, 20)\n    withdraw(acc, 60)\nprint("Balance:", ACCOUNT["balance"])',
             out="Balance: 70\nRolled back: not enough money\nBalance: 70", tests=[T("rollback", "(lambda a, t: (t.__enter__(), a.update(balance=-3), output_of(lambda: t.__exit__(ValueError, ValueError('x'), None)), a['balance'])[2:])(*(lambda a: (a, Transaction(a)))({'balance': 5}))", ["Rolled back: x", 5], hidden=True)], hints=["Save the balance in __enter__.", "In __exit__, only restore when exc_type isn't None."]),
        task("advanced", "Capture output", "Write a generator manager `captured()` that yields a list and, while the block runs, replaces the built-in print with one that adds each message to the list instead. Restore print afterwards (in finally):\n\n```\nCaptured: ['hello', 'world']\nprint works again\n```",
             requirements=["Use the builtins module."], constraints=MOD, starter="import builtins\nfrom contextlib import contextmanager\n",
             solution='import builtins\nfrom contextlib import contextmanager\n\n\n@contextmanager\ndef captured():\n    lines = []\n    real_print = builtins.print\n    builtins.print = lambda *args: lines.append(" ".join(str(a) for a in args))\n    try:\n        yield lines\n    finally:\n        builtins.print = real_print\n\n\nwith captured() as out:\n    print("hello")\n    print("world")\nprint("Captured:", out)\nprint("print works again")',
             out="Captured: ['hello', 'world']\nprint works again", tests=[T("restored", "builtins.print is __import__('builtins').print and output_of(print, 'x') == 'x'", True, hidden=True)], hints=["Save builtins.print, replace it, then restore it.", "yield the list so as gets it."]),
        task("advanced", "Stopwatch", "Write a class `Stopwatch(name)` that records `time.perf_counter()` in `__enter__` and the elapsed time in `self.seconds` in `__exit__`, printing `NAME took under a second` or `NAME took N seconds` (whole seconds). Time a sum:\n\n```\nsum took under a second\nResult: 499999500000\n```",
             requirements=["Use time.perf_counter()."], constraints=MOD, starter="import time\n",
             solution='import time\n\n\nclass Stopwatch:\n    def __init__(self, name):\n        self.name = name\n\n    def __enter__(self):\n        self.start = time.perf_counter()\n        return self\n\n    def __exit__(self, exc_type, exc, tb):\n        self.seconds = time.perf_counter() - self.start\n        if self.seconds < 1:\n            print(f"{self.name} took under a second")\n        else:\n            print(f"{self.name} took {int(self.seconds)} seconds")\n\n\nwith Stopwatch("sum"):\n    result = sum(range(1000000))\nprint("Result:", result)',
             out="sum took under a second\nResult: 499999500000", tests=[T("seconds", "(lambda s: (s.__enter__(), s.__exit__(None, None, None), isinstance(s.seconds, float))[2])(Stopwatch('x'))", True, hidden=True)], hints=["Store the start time on self.", "seconds = now - start."]),
        task("debugging", "Fix: as gets None", "`__enter__` forgets to return anything, so `cart` is None. Fix it:\n\n```\nCart: tea, jam\n```",
             requirements=["Keep the class."], constraints=MOD, starter='class Cart:\n    def __enter__(self):\n        self.items = []\n\n    def __exit__(self, exc_type, exc, tb):\n        print("Cart:", ", ".join(self.items))\n\n\nwith Cart() as cart:\n    cart.append("tea")\n    cart.append("jam")\n',
             solution='class Cart:\n    def __enter__(self):\n        self.items = []\n        return self.items\n\n    def __exit__(self, exc_type, exc, tb):\n        print("Cart:", ", ".join(self.items))\n\n\nwith Cart() as cart:\n    cart.append("tea")\n    cart.append("jam")', out="Cart: tea, jam", hints=["as receives what __enter__ returns.", "return self.items"]),
        task("debugging", "Fix: clean-up skipped", "When the block raises, the closing tag is never printed. Add try/finally around the yield:\n\n```\n<div>\n</div>\nError: oops\n```",
             requirements=["Keep @contextmanager."], constraints=MOD, starter='from contextlib import contextmanager\n\n\n@contextmanager\ndef div():\n    print("<div>")\n    yield\n    print("</div>")\n\n\ntry:\n    with div():\n        raise ValueError("oops")\nexcept ValueError as e:\n    print("Error:", e)\n',
             solution='from contextlib import contextmanager\n\n\n@contextmanager\ndef div():\n    print("<div>")\n    try:\n        yield\n    finally:\n        print("</div>")\n\n\ntry:\n    with div():\n        raise ValueError("oops")\nexcept ValueError as e:\n    print("Error:", e)', out="<div>\n</div>\nError: oops", hints=["The error is raised at the yield.", "try: yield finally: print(\"</div>\")"]),
        task("real-world", "Safe save", "Write a generator manager `safe_write(filename)` that yields a list of lines; when the block finishes **without** an error it writes them to the file, but if the block raises it writes nothing and prints `Not saved: MESSAGE` (swallowing the error). Read names until `done` (a name with digits raises ValueError `bad name: NAME`) and save them to `names.txt`:\n\n```\nName: Ana\nName: Bo\nName: done\nSaved 2 names\n```",
             requirements=["Use except around the yield, then write the file only if there was no error."], constraints=MOD + INP, stdin="Ana\nBo\ndone\n", starter="from contextlib import contextmanager\n",
             solution='from contextlib import contextmanager\n\n\n@contextmanager\ndef safe_write(filename):\n    lines = []\n    try:\n        yield lines\n    except ValueError as e:\n        print("Not saved:", e)\n    else:\n        with open(filename, "w", encoding="utf-8") as f:\n            for line in lines:\n                f.write(line + "\\n")\n        print("Saved", len(lines), "names")\n\n\nwith safe_write("names.txt") as names:\n    while True:\n        name = input("Name: ").strip()\n        if name == "done":\n            break\n        if any(ch.isdigit() for ch in name):\n            raise ValueError(f"bad name: {name}")\n        names.append(name)',
             out="Name: Ana\nName: Bo\nName: done\nSaved 2 names", sample_lines=2,
             tests=[T("names.txt", "(run_program('Cy\\nDee\\ndone\\n'), _file('names.txt'))[1]", "Cy\nDee\n", hidden=True),
                    T("bad name", "(__import__('os').remove('names.txt') if __import__('os').path.exists('names.txt') else None, run_program('Ana\\nB0b\\n').split(chr(10))[-1], __import__('os').path.exists('names.txt'))[1:]", ["Not saved: bad name: B0b", False], hidden=True)],
             hints=["try: yield lines / except ValueError / else: write.", "Raise ValueError inside the with block for a bad name."]),
    ],
    challenge=challenge("Intermediate", "Counting blocks",
        "Write a class `Counter` used as `with Counter(\"name\") as c:` where `c.add()` counts events; on exit it prints `NAME: N events`. Use it twice:\n\n```\nclicks: 3 events\nerrors: 0 events\n```",
        requirements=["__enter__ returns self."], constraints=MOD, starter="",
        solution='class Counter:\n    def __init__(self, name):\n        self.name = name\n\n    def __enter__(self):\n        self.count = 0\n        return self\n\n    def add(self):\n        self.count += 1\n\n    def __exit__(self, exc_type, exc, tb):\n        print(f"{self.name}: {self.count} events")\n\n\nwith Counter("clicks") as c:\n    for _ in range(3):\n        c.add()\nwith Counter("errors") as c:\n    pass',
        out="clicks: 3 events\nerrors: 0 events", tests=[T("counter", "(lambda c: (c.__enter__(), c.add(), c.add(), output_of(lambda: c.__exit__(None, None, None)))[3])(Counter('y'))", "y: 2 events", hidden=True)],
        hints=["Reset count in __enter__.", "Print in __exit__."]),
)


L6 = lesson(
    title="Regular expressions",
    minutes=50,
    objectives=[
        "Explain what a regular expression is and when to use one.",
        "Find matches with `re.search` and `re.findall`.",
        "Build patterns from character classes and quantifiers.",
        "Pull parts out of a match with groups.",
        "Replace and split text with `re.sub` and `re.split`.",
    ],
    intro=P("""
        How would you find every phone number in a page of text, check that a postcode looks right, or pull the dates out of a log file? With string methods alone it takes a lot of loops and ifs.

        A **regular expression** (regex) is a tiny language for describing patterns in text: "a capital letter, then two digits", "one or more letters followed by @". Python's `re` module searches, checks, extracts and replaces with them.
    """),
    definition=P("""
        A **regular expression** is a pattern that matches text. Most characters match themselves; special ones describe kinds of character and repetition:

        ```
        import re
        re.findall(r"\\d+", "3 cats and 12 dogs")    # ['3', '12']
        ```

        `\\d` means "a digit" and `+` means "one or more". Write patterns as **raw strings** (`r"..."`) so backslashes stay as they are.
    """),
    why=P("""
        - **Powerful searching**: find things by shape, not exact text.
        - **Validation**: check emails, postcodes and dates in one line.
        - **Extraction and cleaning**: pull out numbers, fix spacing, split messy data.
    """),
    how=P("""
        1. `import re` and write the pattern as a raw string.
        2. `re.search(pattern, text)` finds the first match (or None); `re.fullmatch` checks the whole text.
        3. `re.findall(pattern, text)` lists every match.
        4. Put brackets round parts you want back: groups.
        5. `re.sub(pattern, replacement, text)` replaces; `re.split(pattern, text)` splits.
    """),
    syntax=dict(
        code=D(r'''
            import re
            text = "Order 42 shipped on 2026-05-17"
            match = re.search(r"(\d{4})-(\d{2})-(\d{2})", text)
            print(match.group(), match.group(1))
            print(re.findall(r"\d+", text))
        '''),
        notes=[
            "The re module.",
            "Some text.",
            "A date pattern with three groups.",
            "The whole match and the first group: 2026-05-17 2026",
            "Every run of digits: ['42', '2026', '05', '17']",
        ],
    ),
    explanation=[
        dict(heading="What a regex is", body=P(r"""
            A pattern is a description of text. Ordinary characters match themselves: `cat` matches "cat". Special characters have meanings:

            | Pattern | Matches |
            |---|---|
            | `.` | any character except a newline |
            | `^` / `$` | the start / end of the text |
            | `\.` | a real full stop (backslash removes the special meaning) |

            Always use raw strings, `r"\d"`, so Python doesn't change the backslashes.
        """)),
        dict(heading="re.search and re.findall", body=P(r"""
            ```
            m = re.search(r"\d+", "Room 101, floor 3")
            m.group()          # '101' (first match only)
            m.start()          # 5
            re.search(r"z", "abc")       # None
            re.findall(r"\d+", "Room 101, floor 3")    # ['101', '3']
            re.fullmatch(r"\d{3}", "101")             # a match: the whole text fits
            ```

            Always check a search result isn't None before using it.
        """)),
        dict(heading="Character classes and quantifiers", body=P(r"""
            | Class | Matches | Quantifier | Means |
            |---|---|---|---|
            | `\d` | a digit | `+` | one or more |
            | `\w` | a letter, digit or _ | `*` | zero or more |
            | `\s` | a space, tab or newline | `?` | optional (zero or one) |
            | `[aeiou]` | one of these | `{3}` | exactly 3 |
            | `[A-Z]` | a range | `{2,4}` | 2 to 4 |
            | `[^0-9]` | anything but these | | |

            `\D`, `\W` and `\S` are the opposites of `\d`, `\w` and `\s`. Add `re.IGNORECASE` to ignore case.
        """)),
        dict(heading="Groups", body=P(r"""
            Brackets capture parts of a match:

            ```
            m = re.search(r"(\w+)@(\w+)\.com", "mail ana@site.com now")
            m.group(1), m.group(2)       # ('ana', 'site')
            m.groups()                   # ('ana', 'site')
            re.findall(r"(\w+)=(\d+)", "a=1 b=22")    # [('a', '1'), ('b', '22')]
            ```

            Named groups make long patterns readable: `(?P<year>\d{4})` and `m.group("year")`.
        """)),
        dict(heading="re.sub and re.split", body=P(r"""
            ```
            re.sub(r"\s+", " ", "too    many   spaces")      # 'too many spaces'
            re.sub(r"\d", "#", "PIN 1234")                   # 'PIN ####'
            re.split(r"[,;]\s*", "a, b;c ; d")               # ['a', 'b', 'c ', 'd']
            ```

            In a replacement, `\1` puts back group 1: `re.sub(r"(\w+) (\w+)", r"\2 \1", "Ada Lovelace")` gives `'Lovelace Ada'`.
        """)),
    ],
    examples=[
        example("Searching", r'''
            import re
            text = "Call 0161 496 0000 before 5pm"
            m = re.search(r"\d{4}", text)
            print(m.group(), m.start())
            print(re.search(r"\d{5}", text))
        ''', "0161 5\nNone", [
            "The module.",
            "Some text.",
            "The first run of four digits.",
            "What matched and where.",
            "No five digits in a row: None.",
        ]),
        example("Finding them all", r'''
            import re
            text = "Tickets: 3 adults at £12, 2 children at £6"
            print(re.findall(r"\d+", text))
            print(re.findall(r"£\d+", text))
            print(sum(int(n) for n in re.findall(r"£(\d+)", text)))
        ''', "['3', '12', '2', '6']\n['£12', '£6']\n18", [
            "The module.",
            "Some text.",
            "Every number.",
            "Only prices.",
            "With a group, findall returns just the group.",
        ]),
        example("Validating with fullmatch", r'''
            import re
            pattern = r"[A-Z]{2}\d{2} ?\d[A-Z]{2}"
            for code in ["SW1A 1AA", "AB12 3CD", "ab12 3cd", "AB123CD"]:
                ok = re.fullmatch(pattern, code)
                print(code, "valid" if ok else "invalid")
        ''', "SW1A 1AA invalid\nAB12 3CD valid\nab12 3cd invalid\nAB123CD valid", [
            "The module.",
            "Two capitals, two digits, an optional space, a digit, two capitals.",
            "Some codes to test.",
            "Does the whole code fit?",
            "Report it.",
        ]),
        example("Groups", r'''
            import re
            log = "2026-05-17 ERROR disk full"
            m = re.search(r"(\d{4})-(\d{2})-(\d{2}) (\w+) (.*)", log)
            year, month, day, level, message = m.groups()
            print(level, "on", f"{day}/{month}/{year}:", message)
            print(re.findall(r"(\w+)=(\d+)", "w=3 h=14 d=2"))
        ''', "ERROR on 17/05/2026: disk full\n[('w', '3'), ('h', '14'), ('d', '2')]", [
            "The module.",
            "A log line.",
            "Five groups: date parts, level, the rest.",
            "Unpack them.",
            "Rearrange them.",
            "findall with groups gives tuples.",
        ]),
        example("Replacing and splitting", r'''
            import re
            messy = "  too   many    spaces  "
            print(re.sub(r"\s+", " ", messy).strip())
            print(re.sub(r"\d", "*", "Card 4929 1234"))
            print(re.split(r"\s*[,;]\s*", "red , green;blue ;  pink"))
            print(re.sub(r"(\w+), (\w+)", r"\2 \1", "Lovelace, Ada"))
        ''', "too many spaces\nCard **** ****\n['red', 'green', 'blue', 'pink']\nAda Lovelace", [
            "The module.",
            "Messy text.",
            "Squash runs of spaces, then trim.",
            "Hide every digit.",
            "Split on commas or semicolons with any spaces.",
            "Swap two groups with \\2 \\1.",
        ]),
    ],
    applications=[
        dict(title="Validation", body="Postcodes, phone numbers, emails and passwords in forms."),
        dict(title="Log analysis", body="Pull dates, levels and messages out of log lines."),
        dict(title="Data cleaning", body="Fix spacing, remove symbols and standardise formats."),
        dict(title="Search tools", body="Editors and grep use regular expressions to find text."),
    ],
    comparison=dict(
        title="The main re functions",
        intro="Pick the one that matches the job.",
        columns=["Function", "Returns", "Use for"],
        rows=[
            ["re.search(p, s)", "the first match or None", "is it in there? where?"],
            ["re.fullmatch(p, s)", "a match or None", "does the whole text fit?"],
            ["re.findall(p, s)", "a list of strings (or tuples)", "every match"],
            ["re.sub(p, r, s)", "new text", "replacing"],
            ["re.split(p, s)", "a list", "splitting on a pattern"],
        ],
    ),
    mistakes=[
        mistake("Forgetting the raw string", '''
            re.findall("\\bcat\\b", text)     # written as "\\b": a backspace character!
        ''', r'''
            re.findall(r"\bcat\b", text)
        ''', "Raw strings keep backslashes for the regex."),
        mistake("Using a None result", '''
            m = re.search(r"\\d+", "none here")
            print(m.group())                 # AttributeError: 'NoneType'...
        ''', '''
            if m:
                print(m.group())
        ''', "search returns None when nothing matches."),
        mistake("search when you mean fullmatch", '''
            re.search(r"\\d{4}", "12345")      # matches: '1234' is inside
        ''', '''
            re.fullmatch(r"\\d{4}", "12345")   # None: the whole text must fit
        ''', "Validation needs the whole text to match."),
        mistake("Forgetting to escape a dot", '''
            re.findall(r"\\w+.com", "acom bcom")   # '.' matches any character
        ''', '''
            re.findall(r"\\w+\\.com", "a.com")
        ''', "Use \\. for a real full stop."),
    ],
    best=[
        "Write every pattern as a raw string.",
        "Use fullmatch for validation, search for finding.",
        "Check for None before using a match.",
        "Use groups to extract parts; name them in long patterns.",
        "Prefer plain string methods when they're enough.",
    ],
    summary=[
        "A regular expression describes a pattern in text.",
        "search finds the first match; findall finds them all.",
        "Classes like \\d and [A-Z] and quantifiers like + and {3} build patterns.",
        "Brackets make groups you can pull out.",
        "sub replaces and split splits on patterns.",
    ],
    quiz=[
        output(r'''
            import re
            print(re.findall(r"\d+", "a1b22c333"))
        ''', ["['1', '22', '333']", "['1', '2', '2', '3', '3', '3']", "[1, 22, 333]"], 0, "\\d+ grabs each run of digits as text.",
            whys={1: "+ takes as many digits as it can.", 2: "findall returns strings."}, topic="re.search and re.findall"),
        output(r'''
            import re
            m = re.search(r"(\w+)@(\w+)", "write to ana@mail now")
            print(m.group(2), m.group(1))
        ''', ["mail ana", "ana mail", "ana@mail"], 0, "Groups are numbered from 1, left to right.",
            whys={1: "The order is swapped in the print.", 2: "group(0) or group() would be the whole match."}, topic="Groups"),
        output(r'''
            import re
            print(re.sub(r"[aeiou]", "", "regular expression"))
        ''', ["rglr xprssn", "regular expression", "aeiou"], 0, "Every vowel is replaced with nothing.",
            whys={1: "sub replaces every match.", 2: "The vowels are removed, not kept."}, topic="re.sub and re.split"),
        output(r'''
            import re
            for t in ["AB12", "AB123", "ab12"]:
                print(bool(re.fullmatch(r"[A-Z]{2}\d{2}", t)))
        ''', ["True\nFalse\nFalse", "True\nTrue\nFalse", "True\nTrue\nTrue"], 0, "fullmatch needs the whole text to fit, capitals included.",
            whys={1: "AB123 has three digits.", 2: "[A-Z] only matches capitals."}, topic="Character classes and quantifiers"),
        choice("Why are patterns written as raw strings, like `r\"\\d+\"`?", ["So Python leaves the backslashes for the regex", "Raw strings run faster", "re only accepts raw strings", "To ignore upper and lower case"], 0,
               "Without r, some backslash sequences change meaning.", whys={1: "Speed isn't the reason.", 2: "It accepts any string.", 3: "That's re.IGNORECASE."}, topic="What a regex is"),
        choice("Which pattern matches exactly three letters or digits, like `a1B`?", ["\\w{3}", "\\d{3}", "\\s{3}", ".+"], 0,
               "\\w is a letter, digit or underscore.", whys={1: "Only digits.", 2: "Only whitespace.", 3: "Any length."}, topic="Character classes and quantifiers"),
        error(r'''
            import re
            m = re.search(r"\d+", "no numbers here")
            print(m.group())
        ''', 2, "search returned None because nothing matched.", raises="AttributeError", topic="re.search and re.findall"),
        blanks("Complete the code so it prints `['cat', 'cot', 'cut']`.", r'''
            import re
            print(re.___(r"c[aou]___", "cat cot cut cit"))
        ''', ["findall", "t", "search", "+"], ["findall", "t"], "findall lists every match of c, a vowel from the set, then t.", expect="['cat', 'cot', 'cut']", topic="Character classes and quantifiers"),
        match([["\\d", "A digit"], ["\\s", "A space, tab or newline"], ["+", "One or more"], ["?", "Optional"]],
              prompt="Match each piece of pattern to its meaning.", topic="Character classes and quantifiers"),
        arrange("Arrange the lines so the program prints `2026`.", ["import re", 'text = "Due 2026-06-01"', 'm = re.search(r"(\\d{4})-", text)', "if m:", "    print(m.group(1))"],
                "Search, check for None, then use the group.", expect="2026", topic="Groups"),
        write("Use re.findall to print every word that starts with a capital letter in `\"Ana met Bo in Leeds\"`: `['Ana', 'Bo', 'Leeds']`.", "['Ana', 'Bo', 'Leeds']", r'''
            import re
            print(re.findall(r"[A-Z]\w*", "Ana met Bo in Leeds"))
        ''', "[A-Z] then \\w* for the rest of the word.", topic="re.search and re.findall"),
    ],
    tasks=[
        task("easy", "All the numbers", "Use re.findall to print every number in TEXT and their total:\n\n```\n['3', '12', '40']\nTotal: 55\n```",
             requirements=["Use \\d+."], constraints=MOD, starter='import re\n\nTEXT = "We need 3 boxes, 12 bags and 40 labels."\n',
             solution=R(r'''
                 import re

                 TEXT = "We need 3 boxes, 12 bags and 40 labels."
                 numbers = re.findall(r"\d+", TEXT)
                 print(numbers)
                 print("Total:", sum(int(n) for n in numbers))
             '''), out="['3', '12', '40']\nTotal: 55",
             tests=[T("findall", "_calls('findall') >= 1", True, hidden=True)], hints=["re.findall(r\"\\d+\", TEXT)", "Convert each with int() before adding."]),
        task("easy", "First match", "Use re.search to find the first word ending in `ing`, and print where it starts:\n\n```\nrunning at 4\nNo match for xyz\n```",
             requirements=["Check for None before using the match."], constraints=MOD, starter='import re\n\nTEXT = "Tom running and jumping"\n',
             solution=R(r'''
                 import re

                 TEXT = "Tom running and jumping"
                 m = re.search(r"\w+ing", TEXT)
                 if m:
                     print(m.group(), "at", m.start())
                 m = re.search(r"xyz", TEXT)
                 if m is None:
                     print("No match for xyz")
             '''), out="running at 4\nNo match for xyz",
             tests=[T("search", "_calls('search') >= 2", True, hidden=True)], hints=["\\w+ing", "m.start() gives the position."]),
        task("easy", "Hide the digits", "Use re.sub to hide each group of four digits that is followed by a space, keeping the last four digits:\n\n```\nCard: **** **** **** 1234\n```",
             requirements=["Use re.sub."], constraints=MOD, starter='import re\n\nCARD = "Card: 4929 1111 2222 1234"\n',
             solution=R(r'''
                 import re

                 CARD = "Card: 4929 1111 2222 1234"
                 print(re.sub(r"\d{4} ", "**** ", CARD))
             '''), out="Card: **** **** **** 1234",
             tests=[T("sub", "_calls('sub') >= 1", True, hidden=True)], hints=["re.sub(pattern, replacement, text)", "The pattern includes the space after the digits."]),
        task("easy", "Tidy spaces", "Use re.sub to turn every run of whitespace into one space, then strip the ends:\n\n```\n[Hello there, how are you?]\n```",
             requirements=["Use \\s+."], constraints=MOD, starter='import re\n\nMESSY = "  Hello   there,\\n how   are\\tyou?  "\n',
             solution='import re\n\nMESSY = "  Hello   there,\\n how   are\\tyou?  "\ntidy = re.sub(r"\\s+", " ", MESSY).strip()\nprint(f"[{tidy}]")', out="[Hello there, how are you?]",
             tests=[T("sub", "_calls('sub') >= 1", True, hidden=True)], hints=["\\s matches spaces, tabs and newlines.", "strip() the result."]),
        task("easy", "Split the list", "Use re.split to split SHOPPING on commas, semicolons or the word `and`, with any spaces around them:\n\n```\n['eggs', 'milk', 'bread', 'jam']\n```",
             requirements=["One re.split call."], constraints=MOD, starter='import re\n\nSHOPPING = "eggs, milk;bread and jam"\n',
             solution=R(r'''
                 import re

                 SHOPPING = "eggs, milk;bread and jam"
                 print(re.split(r"\s*(?:,|;|\band\b)\s*", SHOPPING))
             '''), out="['eggs', 'milk', 'bread', 'jam']",
             tests=[T("split", "_calls('split') >= 1", True, hidden=True)], hints=["Alternatives go between | inside a group.", "(?:...) groups without capturing; \\b marks a word edge."]),
        task("intermediate", "Valid postcodes", "Use re.fullmatch to check each code against the pattern: one or two capitals, a digit, an optional capital or digit, a space, a digit and two capitals:\n\n```\nM1 1AE: valid\nSW1A 1AA: valid\nB33 8TH: valid\n12AB 3CD: invalid\nm1 1ae: invalid\n```",
             requirements=["Use fullmatch, not search."], constraints=MOD, starter='import re\n\nCODES = ["M1 1AE", "SW1A 1AA", "B33 8TH", "12AB 3CD", "m1 1ae"]\n',
             solution=R(r'''
                 import re

                 CODES = ["M1 1AE", "SW1A 1AA", "B33 8TH", "12AB 3CD", "m1 1ae"]
                 PATTERN = r"[A-Z]{1,2}\d[A-Z\d]? \d[A-Z]{2}"
                 for code in CODES:
                     print(f"{code}: {'valid' if re.fullmatch(PATTERN, code) else 'invalid'}")
             '''), out="M1 1AE: valid\nSW1A 1AA: valid\nB33 8TH: valid\n12AB 3CD: invalid\nm1 1ae: invalid",
             tests=[T("fullmatch", "_calls('fullmatch') >= 1 and bool(re.fullmatch(PATTERN, 'EC1A 1BB')) and not re.fullmatch(PATTERN, 'EC1A 1BBX')", True, hidden=True)], hints=["{1,2} means one or two.", "[A-Z\\d]? is an optional capital or digit."]),
        task("intermediate", "Dates from a log", "Use one pattern with groups to turn each `YYYY-MM-DD` date in LOG into `DD/MM/YYYY`:\n\n```\n17/05/2026\n03/06/2026\n```",
             requirements=["Use re.findall with three groups."], constraints=MOD, starter='import re\n\nLOG = "Start 2026-05-17, review 2026-06-03, version 2.1"\n',
             solution=R(r'''
                 import re

                 LOG = "Start 2026-05-17, review 2026-06-03, version 2.1"
                 for year, month, day in re.findall(r"(\d{4})-(\d{2})-(\d{2})", LOG):
                     print(f"{day}/{month}/{year}")
             '''), out="17/05/2026\n03/06/2026",
             tests=[T("findall", "_calls('findall') >= 1", True, hidden=True)], hints=["findall with groups returns tuples.", "Unpack year, month, day in the loop."]),
        task("intermediate", "Email addresses", "Use re.findall with two groups to list each email's user and domain:\n\n```\nana at mail.com\nbo.li at school.org.uk\n2 addresses\n```",
             requirements=["Users may contain dots; domains contain at least one dot."], constraints=MOD, starter='import re\n\nTEXT = "Contact ana@mail.com or bo.li@school.org.uk, not @nobody."\n',
             solution=R(r'''
                 import re

                 TEXT = "Contact ana@mail.com or bo.li@school.org.uk, not @nobody."
                 found = re.findall(r"([\w.]+)@(\w+(?:\.\w+)+)", TEXT)
                 for user, domain in found:
                     print(user, "at", domain)
                 print(len(found), "addresses")
             '''), out="ana at mail.com\nbo.li at school.org.uk\n2 addresses",
             tests=[T("findall", "_calls('findall') >= 1", True, hidden=True)], hints=["[\\w.]+ allows letters, digits, _ and dots.", "(?:\\.\\w+)+ is one or more .part endings."]),
        task("intermediate", "Swap names", "Use re.sub with group references to turn `Surname, First` into `First Surname` for each line:\n\n```\nAda Lovelace\nAlan Turing\nGrace Hopper\n```",
             requirements=["One re.sub call on the whole text."], constraints=MOD, starter='import re\n\nNAMES = "Lovelace, Ada\\nTuring, Alan\\nHopper, Grace"\n',
             solution=R(r'''
                 import re

                 NAMES = "Lovelace, Ada\nTuring, Alan\nHopper, Grace"
                 print(re.sub(r"(\w+), (\w+)", r"\2 \1", NAMES))
             ''').replace('NAMES = "Lovelace, Ada\nTuring, Alan\nHopper, Grace"', 'NAMES = "Lovelace, Ada\\nTuring, Alan\\nHopper, Grace"'), out="Ada Lovelace\nAlan Turing\nGrace Hopper",
             tests=[T("one sub", "_calls('sub') == 1", True, hidden=True)], hints=["Two groups: (\\w+), (\\w+)", "The replacement r\"\\2 \\1\" swaps them."]),
        task("intermediate", "Hashtags", "Use re.findall to collect the hashtags (# then letters, digits or _), case-insensitively counted, most common first:\n\n```\n#python: 3\n#code: 2\n#fun: 1\n```",
             requirements=["Lower-case the tags before counting; ties in alphabetical order."], constraints=MOD, starter='import re\n\nPOSTS = "Learning #Python today #code #fun. #python is great! More #CODE and #python"\n',
             solution=R(r'''
                 import re

                 POSTS = "Learning #Python today #code #fun. #python is great! More #CODE and #python"
                 counts = {}
                 for tag in re.findall(r"#\w+", POSTS):
                     tag = tag.lower()
                     counts[tag] = counts.get(tag, 0) + 1
                 for tag, n in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0])):
                     print(f"{tag}: {n}")
             '''), out="#python: 3\n#code: 2\n#fun: 1",
             tests=[T("findall", "_calls('findall') >= 1", True, hidden=True)], hints=["#\\w+", "Sort by (-count, tag)."]),
        task("advanced", "Log parser", "Write `parse(line)` that uses a pattern with **named groups** to return a dictionary with `time`, `level` and `message` from lines like `[09:15] ERROR: disk full`, or None if the line doesn't fit. Print a report:\n\n```\nERROR at 09:15: disk full\nERROR at 11:02: timeout\nSkipped 1 bad line\nLevels: {'INFO': 1, 'ERROR': 2, 'WARN': 1}\n```",
             requirements=["Use (?P<name>...) groups and m.groupdict()."], constraints=MOD, starter='import re\n\nLINES = ["[08:00] INFO: started", "[09:15] ERROR: disk full", "garbage", "[10:30] WARN: low memory", "[11:02] ERROR: timeout"]\n',
             solution=R(r'''
                 import re

                 LINES = ["[08:00] INFO: started", "[09:15] ERROR: disk full", "garbage", "[10:30] WARN: low memory", "[11:02] ERROR: timeout"]
                 PATTERN = r"\[(?P<time>\d{2}:\d{2})\] (?P<level>[A-Z]+): (?P<message>.+)"


                 def parse(line):
                     m = re.fullmatch(PATTERN, line)
                     return m.groupdict() if m else None


                 levels = {}
                 bad = 0
                 for line in LINES:
                     record = parse(line)
                     if record is None:
                         bad += 1
                         continue
                     levels[record["level"]] = levels.get(record["level"], 0) + 1
                     if record["level"] == "ERROR":
                         print(f"ERROR at {record['time']}: {record['message']}")
                 print(f"Skipped {bad} bad line" + ("s" if bad != 1 else ""))
                 print("Levels:", levels)
             '''), out="ERROR at 09:15: disk full\nERROR at 11:02: timeout\nSkipped 1 bad line\nLevels: {'INFO': 1, 'ERROR': 2, 'WARN': 1}",
             tests=[T("parse", "[parse('[23:59] DEBUG: x y'), parse('[1:00] INFO: x')]", [{"time": "23:59", "level": "DEBUG", "message": "x y"}, None], hidden=True)], hints=["\\[ matches a real square bracket.", "m.groupdict() gives a dictionary of named groups."]),
        task("advanced", "Password checker", "Write `problems(password)` that returns a list of the rules it breaks, checked with regular expressions: `at least 8 characters`, `a capital letter`, `a digit`, `a symbol` (anything not a letter, digit or space). Print each verdict:\n\n```\nhello: needs at least 8 characters, a capital letter, a digit, a symbol\nHello2024: needs a symbol\nGood#Pass9: strong\n```",
             requirements=["Use re.search for each rule."], constraints=MOD, starter='import re\n\nPASSWORDS = ["hello", "Hello2024", "Good#Pass9"]\n',
             solution=R(r'''
                 import re

                 PASSWORDS = ["hello", "Hello2024", "Good#Pass9"]
                 RULES = [(r".{8,}", "at least 8 characters"), (r"[A-Z]", "a capital letter"), (r"\d", "a digit"), (r"[^\w\s]", "a symbol")]


                 def problems(password):
                     return [name for pattern, name in RULES if not re.search(pattern, password)]


                 for pw in PASSWORDS:
                     missing = problems(pw)
                     print(f"{pw}: " + ("needs " + ", ".join(missing) if missing else "strong"))
             '''), out="hello: needs at least 8 characters, a capital letter, a digit, a symbol\nHello2024: needs a symbol\nGood#Pass9: strong",
             tests=[T("problems", "[problems('ABCDEFG1!'), problems('a b c d 1A')]", [[], ["a symbol"]], hidden=True)], hints=["[^\\w\\s] is anything that isn't a letter, digit, _ or space.", "Keep the rules in a list of (pattern, name) pairs."]),
        task("advanced", "Template filler", "Write `fill(template, values)` that replaces each `{name}` in the template with the value from the dictionary, leaving unknown names as they are. Use re.sub with a **function** as the replacement:\n\n```\nDear Ana, your order 1042 ships on Monday. {unknown} stays.\n```",
             requirements=["The replacement function receives a match object."], constraints=MOD, starter='import re\n\nTEMPLATE = "Dear {name}, your order {order} ships on {day}. {unknown} stays."\nVALUES = {"name": "Ana", "order": 1042, "day": "Monday"}\n',
             solution=R(r'''
                 import re

                 TEMPLATE = "Dear {name}, your order {order} ships on {day}. {unknown} stays."
                 VALUES = {"name": "Ana", "order": 1042, "day": "Monday"}


                 def fill(template, values):
                     def replace(m):
                         key = m.group(1)
                         return str(values[key]) if key in values else m.group()
                     return re.sub(r"\{(\w+)\}", replace, template)


                 print(fill(TEMPLATE, VALUES))
             '''), out="Dear Ana, your order 1042 ships on Monday. {unknown} stays.",
             tests=[T("fill", "fill('{a}{a}-{b}', {'a': 1})", "11-{b}", hidden=True)], hints=["\\{(\\w+)\\} matches {name} with the name in group 1.", "re.sub calls the function for each match and uses what it returns."]),
        task("debugging", "Fix: None crash", "The program crashes on the line without a price because it uses the search result without checking it. Fix it:\n\n```\ntea: 1.50\ncake: no price\nsoup: 3.20\n```",
             requirements=["Check for None."], constraints=MOD, starter=R(r'''
                 import re

                 ITEMS = ["tea £1.50", "cake", "soup £3.20"]
                 for item in ITEMS:
                     m = re.search(r"£(\d+\.\d{2})", item)
                     print(f"{item.split()[0]}: {m.group(1)}")
             ''') + "\n",
             solution=R(r'''
                 import re

                 ITEMS = ["tea £1.50", "cake", "soup £3.20"]
                 for item in ITEMS:
                     m = re.search(r"£(\d+\.\d{2})", item)
                     print(f"{item.split()[0]}: {m.group(1) if m else 'no price'}")
             '''), out="tea: 1.50\ncake: no price\nsoup: 3.20", hints=["re.search returns None when there's no match.", "Use m.group(1) only if m."]),
        task("debugging", "Fix: the dot", "The pattern should only match `.com` web addresses, but the unescaped dot matches any character, and search should be fullmatch. Fix both:\n\n```\nshop.com: yes\nshopxcom: no\nshop.com.fake: no\n```",
             requirements=["Keep the loop."], constraints=MOD, starter=R(r'''
                 import re

                 for site in ["shop.com", "shopxcom", "shop.com.fake"]:
                     ok = re.search(r"\w+.com", site)
                     print(f"{site}: {'yes' if ok else 'no'}")
             ''') + "\n",
             solution=R(r'''
                 import re

                 for site in ["shop.com", "shopxcom", "shop.com.fake"]:
                     ok = re.fullmatch(r"\w+\.com", site)
                     print(f"{site}: {'yes' if ok else 'no'}")
             '''), out="shop.com: yes\nshopxcom: no\nshop.com.fake: no", hints=["\\. matches a real dot.", "fullmatch needs the whole text to fit."]),
        task("real-world", "Phone number cleaner", "Read UK mobile numbers until `done`. Remove spaces, dashes and brackets with re.sub, change a leading `+44` to `0`, then check the result is `07` followed by 9 digits. Print `07XXX XXXXXX` for valid numbers or `Invalid: ORIGINAL`:\n\n```\nNumber: 07700 900123\n07700 900123\nNumber: +44 (7700) 900-456\n07700 900456\nNumber: 0161 496 0000\nInvalid: 0161 496 0000\nNumber: done\n```",
             requirements=["Use re.sub and re.fullmatch."], constraints=MOD + INP, stdin="07700 900123\n+44 (7700) 900-456\n0161 496 0000\ndone\n", starter="import re\n",
             solution=R(r'''
                 import re

                 while True:
                     raw = input("Number: ")
                     if raw == "done":
                         break
                     digits = re.sub(r"[\s()\-]", "", raw)
                     digits = re.sub(r"^\+44", "0", digits)
                     if re.fullmatch(r"07\d{9}", digits):
                         print(f"{digits[:5]} {digits[5:]}")
                     else:
                         print("Invalid:", raw)
             '''), out="Number: 07700 900123\n07700 900123\nNumber: +44 (7700) 900-456\n07700 900456\nNumber: 0161 496 0000\nInvalid: 0161 496 0000\nNumber: done", sample_lines=2,
             tests=[T("more", "run_program('+447700900789\\n0770090012\\ndone\\n').split(chr(10))[1:4:2]", ["07700 900789", "Invalid: 0770090012"], hidden=True)], hints=["[\\s()\\-] matches the characters to remove.", "^\\+44 only matches at the start."]),
    ],
    challenge=challenge("Intermediate", "Word counter",
        "Lower-case TEXT and use re.findall to count the words (letters and apostrophes). Print the three most common, ties in alphabetical order:\n\n```\nthe: 3\nit's: 2\nbest: 1\n```",
        requirements=["Pattern: [a-z']+ on the lower-cased text."], constraints=MOD, starter='import re\n\nTEXT = "The cat? It\'s the best. It\'s THE end, dog!"\n',
        solution=R(r'''
            import re

            TEXT = "The cat? It's the best. It's THE end, dog!"
            counts = {}
            for word in re.findall(r"[a-z']+", TEXT.lower()):
                counts[word] = counts.get(word, 0) + 1
            for word, n in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:3]:
                print(f"{word}: {n}")
        '''), out="the: 3\nit's: 2\nbest: 1", tests=[T("findall", "_calls('findall') >= 1", True, hidden=True)],
        hints=["re.findall(r\"[a-z']+\", TEXT.lower())", "Sort by (-count, word) and take [:3]."]),
)

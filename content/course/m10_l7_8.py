"""Module 10, lessons 7-8: finally and raise."""
from lib import *
from m10_l1_2 import ERR, INP, defines
from m10_l3_4 import HAS_TRY, NO_BARE

HAS_FINALLY = "any(type(n).__name__ == 'Try' and n.finalbody for n in __import__('ast').walk(_tree()))"
HAS_RAISE = "_has('Raise')"

L7 = lesson(
    title="finally",
    minutes=30,
    objectives=[
        "Add a `finally` block to a try statement.",
        "Explain that finally runs whether or not an exception happened.",
        "Use finally for clean-up work.",
        "Combine try, except, else and finally in the right order.",
        "Predict the order of output when finally is involved.",
    ],
    intro=P("""
        Some jobs must happen **no matter what**: closing a file, saving a log line, putting a shared resource back, saying "goodbye".

        If an exception jumps out of your code half-way, that clean-up line could be skipped. The `finally` block guarantees it runs.
    """),
    definition=P("""
        A `finally` block runs **after** the try statement, **every time**: when the try worked, when an exception was handled, and even when an exception wasn't handled (it runs, then the exception carries on).

        ```
        try:
            print(10 / n)
        except ZeroDivisionError:
            print("Can't divide by zero")
        finally:
            print("Calculation finished")
        ```
    """),
    why=P("""
        - **Clean-up is guaranteed**: files closed, connections released, timers stopped.
        - **Even on return**: finally runs when the try block returns from a function.
        - **Even on crashes**: it runs before an unhandled exception leaves the block.
    """),
    how=P("""
        The full shape is `try` → `except` (any number) → `else` (optional) → `finally` (optional). You can also write `try` + `finally` with no except at all.

        | What happens | except | else | finally |
        |---|---|---|---|
        | no exception | skipped | runs | **runs** |
        | caught exception | runs | skipped | **runs** |
        | uncaught exception | skipped | skipped | **runs**, then the error continues |
        | `return` inside try | skipped | skipped | **runs** before returning |
    """),
    syntax=dict(
        code=D('''
            n = 0
            try:
                print(10 / n)
            except ZeroDivisionError:
                print("Can't divide by zero")
            finally:
                print("Done")
        '''),
        notes=[
            "A value that will cause a problem.",
            "Start the risky part.",
            "This raises ZeroDivisionError.",
            "Caught here...",
            "...and handled.",
            "Always runs, last.",
            "Printed either way.",
        ],
    ),
    explanation=[
        dict(heading="The finally block", body=P("""
            ```
            try:
                risky()
            finally:
                clean_up()
            ```

            `finally` is the last part of the statement. It's indented like `try`.
        """)),
        dict(heading="finally always runs", body=P("""
            Success, handled error, unhandled error or `return`: the finally block runs in every case.

            ```
            def test():
                try:
                    return "from try"
                finally:
                    print("finally first")

            print(test())       # finally first, then from try
            ```
        """)),
        dict(heading="Clean-up jobs", body=P("""
            Typical finally work:

            - closing files (Module 11)
            - releasing a lock or a borrowed item
            - writing "finished" to a log
            - resetting a flag such as `busy = False`

            Keep finally short and safe: an error **inside** finally replaces the original one.
        """)),
        dict(heading="The full try statement", body=P("""
            ```
            try:
                value = int(text)
            except ValueError:
                print("bad")
            else:
                print("good:", value)
            finally:
                print("checked", text)
            ```

            Order: try, except, else, finally. Any other order is a SyntaxError.
        """)),
        dict(heading="Order of execution", body=P("""
            Read finally as "on the way out". Whatever path the code takes through try, except or else, it passes through finally before leaving, then continues after the statement (or returns, or carries the exception outward).
        """)),
    ],
    examples=[
        example("Always printed", '''
            for n in [5, 0]:
                try:
                    print(10 / n)
                except ZeroDivisionError:
                    print("zero!")
                finally:
                    print("checked", n)
        ''', "2.0\nchecked 5\nzero!\nchecked 0", [
            "Two values.",
            "Try...",
            "...dividing.",
            "If zero...",
            "...handle it.",
            "Either way...",
            "...report it.",
        ]),
        example("All four parts", '''
            def check(text):
                try:
                    value = int(text)
                except ValueError:
                    print("bad:", text)
                else:
                    print("good:", value)
                finally:
                    print("---")

            check("12")
            check("x")
        ''', "good: 12\n---\nbad: x\n---", [
            "A function using every part.",
            "Try...",
            "...converting.",
            "Failure...",
            "...message.",
            "Success...",
            "...message.",
            "Always...",
            "...a divider.",
            "Success path.",
            "Failure path.",
        ]),
        example("finally before return", '''
            def get(items, i):
                try:
                    return items[i]
                except IndexError:
                    return None
                finally:
                    print("lookup", i)

            print(get(["a", "b"], 1))
            print(get(["a", "b"], 5))
        ''', "lookup 1\nb\nlookup 5\nNone", [
            "Return an item or None.",
            "Try...",
            "...returning it.",
            "Missing...",
            "...return None.",
            "Before either return...",
            "...this runs.",
            "finally prints first, then the result.",
            "Same for the missing item.",
        ]),
        example("Resetting a flag", '''
            busy = False

            def process(data):
                global busy
                busy = True
                try:
                    return sum(data) / len(data)
                except ZeroDivisionError:
                    return 0
                finally:
                    busy = False

            print(process([4, 6]), busy)
            print(process([]), busy)
        ''', "5.0 False\n0 False", [
            "A shared flag.",
            "Process some data.",
            "We change the global flag.",
            "Mark as busy.",
            "Try...",
            "...the average.",
            "Empty data...",
            "...gives 0.",
            "Always...",
            "...clear the flag.",
            "busy is False afterwards.",
            "Even after the error.",
        ]),
        example("An unhandled error still runs finally", '''
            def risky():
                try:
                    return int("oops")
                finally:
                    print("cleaning up")

            try:
                risky()
            except ValueError:
                print("caught outside")
        ''', "cleaning up\ncaught outside", [
            "No except here.",
            "Try...",
            "...this raises ValueError.",
            "finally still runs...",
            "...before the error leaves.",
            "The caller...",
            "...calls it...",
            "...and catches the error...",
            "...after the clean-up.",
        ]),
    ],
    applications=[
        dict(title="Files", body="Close a file even if reading it fails (Module 11)."),
        dict(title="Games", body="Save the high score whether the round ends normally or not."),
        dict(title="Logging", body="Write \"finished\" for every job."),
        dict(title="Shared resources", body="Release a lock or reset a busy flag."),
    ],
    comparison=dict(
        title="except, else or finally?",
        intro="Which block for which job.",
        columns=["Block", "Runs when", "Use for"],
        rows=[
            ["except", "a matching exception happened", "recovering from the problem"],
            ["else", "no exception happened", "using the result"],
            ["finally", "always", "clean-up"],
            ["after the statement", "unless an error or return left early", "the next step"],
        ],
    ),
    mistakes=[
        mistake("finally in the wrong place", '''
            try:
                x = int(t)
            finally:
                print("done")
            except ValueError:
                print("bad")
        ''', '''
            try:
                x = int(t)
            except ValueError:
                print("bad")
            finally:
                print("done")
        ''', "finally always comes last."),
        mistake("Thinking finally catches errors", '''
            try:
                x = int("bad")
            finally:
                print("done")       # the ValueError still crashes
        ''', '''
            try:
                x = int("bad")
            except ValueError:
                x = 0
            finally:
                print("done")
        ''', "finally doesn't handle anything; add an except to recover."),
        mistake("Clean-up after the statement instead of in finally", '''
            busy = True
            try:
                result = work()
            except ValueError:
                return None
            busy = False          # skipped by the return
        ''', '''
            busy = True
            try:
                result = work()
            except ValueError:
                return None
            finally:
                busy = False
        ''', "Code after the statement can be skipped by return or errors."),
        mistake("Risky code inside finally", '''
            finally:
                print(10 / count)
        ''', '''
            finally:
                print("count was", count)
        ''', "An error in finally hides the original problem."),
    ],
    best=[
        "Use finally for clean-up that must always happen.",
        "Keep finally short and unable to fail.",
        "Remember finally doesn't handle errors by itself.",
        "Order: try, except, else, finally.",
        "Prefer finally to repeating clean-up in every branch.",
    ],
    summary=[
        "finally runs after try, every time.",
        "It runs even after return or an unhandled exception.",
        "It's for clean-up, not for handling errors.",
        "The full order is try, except, else, finally.",
        "An unhandled exception continues after finally runs.",
    ],
    quiz=[
        output('''
            try:
                print("A")
            except ValueError:
                print("B")
            finally:
                print("C")
        ''', ["A\nC", "A\nB\nC", "C"], 0, "No error: except is skipped, finally runs.",
            whys={1: "Nothing raised ValueError.", 2: "try runs first."}, topic="finally always runs"),
        output('''
            try:
                x = 1 / 0
            except ZeroDivisionError:
                print("zero")
            else:
                print("fine")
            finally:
                print("end")
        ''', ["zero\nend", "fine\nend", "zero\nfine\nend"], 0, "Caught error: except, then finally; else skipped.",
            whys={1: "The division fails.", 2: "else is skipped after an exception."}, topic="The full try statement"),
        output('''
            def f():
                try:
                    return 1
                finally:
                    print("bye")

            print(f())
        ''', ["bye\n1", "1\nbye", "1"], 0, "finally runs before the function actually returns.",
            whys={1: "finally runs first.", 2: "finally still runs."}, topic="Order of execution"),
        output('''
            count = 0
            for t in ["1", "x", "2"]:
                try:
                    int(t)
                except ValueError:
                    pass
                finally:
                    count += 1
            print(count)
        ''', ["3", "2", "1"], 0, "finally runs for every item.",
            whys={1: "It also runs after the error.", 2: "It runs every time."}, topic="finally always runs"),
        choice("When does a finally block run?", ["Always", "Only after an error", "Only when there's no error", "Only when there's no except"], 0,
               "Success, handled error, unhandled error or return.",
               whys={1: "It runs on success too.", 2: "It runs after errors too.", 3: "It works with or without except."}, topic="finally always runs"),
        choice("What is finally mainly for?", ["Clean-up that must always happen", "Handling a ValueError", "Running code only on success", "Making errors silent"], 0,
               "Closing, resetting and logging.",
               whys={1: "That's except.", 2: "That's else.", 3: "finally doesn't stop errors."}, topic="Clean-up jobs"),
        error('''
            try:
                n = int("ten")
            finally:
                print("done")
            print(n)
        ''', 1, "finally runs, but nothing catches the ValueError, so it continues.", raises="ValueError", topic="The finally block"),
        blanks("Complete the code so it prints `bad` then `end`.", '''
            try:
                int("x")
            ___ ValueError:
                print("bad")
            ___:
                print("end")
        ''', ["except", "finally", "else", "elif"], ["except", "finally"], "except handles it; finally always runs.", expect="bad\nend", topic="The full try statement"),
        match([["try", "The risky code"], ["except", "Runs for a matching error"], ["else", "Runs when there was no error"], ["finally", "Runs every time"]],
              prompt="Match each block to when it runs.", topic="The full try statement"),
        arrange("Arrange the lines so the program prints `2.0` then `done`.", ["try:", "    print(4 / 2)", "except ZeroDivisionError:", '    print("zero")', "finally:", '    print("done")'],
                "try, except, finally.", expect="2.0\ndone", topic="Order of execution"),
        write('Write a try-finally that prints `working` in try and `finished` in finally.', "working\nfinished", '''
            try:
                print("working")
            finally:
                print("finished")
        ''', "finally comes straight after try here.", topic="The finally block"),
    ],
    tasks=[
        task("easy", "Add a finally", "Divide 100 by the number typed, catching ZeroDivisionError (`Cannot divide by zero`), and always print `Goodbye` in finally:\n\n```\nNumber: 0\nCannot divide by zero\nGoodbye\n```",
             requirements=["Use finally."], constraints=ERR + INP, starter="", stdin="0\n",
             solution='n = float(input("Number: "))\ntry:\n    print(100 / n)\nexcept ZeroDivisionError:\n    print("Cannot divide by zero")\nfinally:\n    print("Goodbye")', out="Number: 0\nCannot divide by zero\nGoodbye",
             tests=[T("good", "run_program('4\\n')", "Number: 4\n25.0\nGoodbye", hidden=True), T("finally", HAS_FINALLY, True, hidden=True)], hints=["finally: comes after except.", "print(\"Goodbye\") in finally."]),
        task("easy", "Count every attempt", "Count how many items were checked (in finally) and how many were whole numbers (in else):\n\n```\nChecked: 4\nWhole numbers: 2\n```",
             requirements=["Use else and finally."], constraints=ERR, starter='ITEMS = ["3", "x", "2.5", "8"]\n',
             solution='ITEMS = ["3", "x", "2.5", "8"]\nchecked = 0\nwhole = 0\nfor item in ITEMS:\n    try:\n        int(item)\n    except ValueError:\n        pass\n    else:\n        whole += 1\n    finally:\n        checked += 1\nprint("Checked:", checked)\nprint("Whole numbers:", whole)', out="Checked: 4\nWhole numbers: 2",
             tests=[T("finally", HAS_FINALLY, True, hidden=True)], hints=["else counts successes.", "finally counts every item."]),
        task("easy", "try-finally", "Write `shout(text)` that prints the text in upper case inside try, and `[end]` in finally. Call it with `hi`:\n\n```\nHI\n[end]\n```",
             requirements=["Use try and finally."], constraints=ERR, starter="",
             solution='def shout(text):\n    try:\n        print(text.upper())\n    finally:\n        print("[end]")\n\nshout("hi")', out="HI\n[end]",
             tests=[T("other", "output_of(shout, 'ok')", "OK\n[end]", hidden=True), T("finally", HAS_FINALLY, True, hidden=True)], hints=["try: print(text.upper())", "finally: print(\"[end]\")"]),
        task("easy", "All four blocks", "Read a number. Print `bad input` (except), `square: N` (else) and always `checked` (finally):\n\n```\nNumber: 6\nsquare: 36\nchecked\n```",
             requirements=["Use try, except, else and finally."], constraints=ERR + INP, starter="", stdin="6\n",
             solution='try:\n    n = int(input("Number: "))\nexcept ValueError:\n    print("bad input")\nelse:\n    print("square:", n * n)\nfinally:\n    print("checked")', out="Number: 6\nsquare: 36\nchecked",
             tests=[T("bad", "run_program('x\\n')", "Number: x\nbad input\nchecked", hidden=True), T("finally", HAS_FINALLY, True, hidden=True)], hints=["The order is try, except, else, finally.", "Only int(input(...)) in try."]),
        task("easy", "finally and return", "Write `first(items)` that returns `items[0]`, or `None` on IndexError, and prints `looked` in finally:\n\n```\nlooked\napple\nlooked\nNone\n```",
             requirements=["Return in try and except; print in finally."], constraints=ERR, starter="",
             solution='def first(items):\n    try:\n        return items[0]\n    except IndexError:\n        return None\n    finally:\n        print("looked")\n\nprint(first(["apple", "pear"]))\nprint(first([]))', out="looked\napple\nlooked\nNone",
             tests=[T("finally", HAS_FINALLY, True, hidden=True), T("value", "first([5])", 5, hidden=True)], hints=["finally runs before the return finishes.", "So \"looked\" appears before the value."]),
        task("intermediate", "Reset the flag", "Write `run(job)` that sets the global `busy` to True, calls `job()`, and returns its result or `failed` on any ValueError. It must set busy back to False in finally:\n\n```\n42 False\nfailed False\n```",
             requirements=["Reset busy in finally."], constraints=ERR, starter='busy = False\n',
             solution='busy = False\n\ndef run(job):\n    global busy\n    busy = True\n    try:\n        return job()\n    except ValueError:\n        return "failed"\n    finally:\n        busy = False\n\nprint(run(lambda: 42), busy)\nprint(run(lambda: int("x")), busy)', out="42 False\nfailed False",
             tests=[T("finally", HAS_FINALLY, True, hidden=True)], hints=["global busy inside the function.", "busy = False in finally."]),
        task("intermediate", "Timed attempts", "Ask for the answer to `7 x 8` up to 3 times. Bad numbers print `Numbers only`, wrong answers `Wrong`. After each attempt print `Attempts left: N` in finally. Stop when correct:\n\n```\n7 x 8 = 54\nWrong\nAttempts left: 2\n7 x 8 = lots\nNumbers only\nAttempts left: 1\n7 x 8 = 56\nCorrect!\nAttempts left: 0\n```",
             requirements=["Use finally to show the attempts left."], constraints=ERR + INP, starter="", stdin="54\nlots\n56\n",
             solution='left = 3\nwhile left > 0:\n    try:\n        answer = int(input("7 x 8 = "))\n    except ValueError:\n        print("Numbers only")\n    else:\n        if answer == 56:\n            print("Correct!")\n            break\n        print("Wrong")\n    finally:\n        left -= 1\n        print("Attempts left:", left)',
             out="7 x 8 = 54\nWrong\nAttempts left: 2\n7 x 8 = lots\nNumbers only\nAttempts left: 1\n7 x 8 = 56\nCorrect!\nAttempts left: 0", sample_lines=2,
             tests=[T("first try", "run_program('56\\n')", "7 x 8 = 56\nCorrect!\nAttempts left: 2", hidden=True), T("finally", HAS_FINALLY, True, hidden=True)], hints=["finally runs even when break leaves the loop.", "Decrease left inside finally."]),
        task("intermediate", "Log every job", "Write `do(name, job)` that runs job() and appends `NAME ok` or `NAME error` to LOG, then always appends `NAME end` in finally. Exceptions are ValueError or ZeroDivisionError:\n\n```\n['a ok', 'a end', 'b error', 'b end']\n```",
             requirements=["Append the end line in finally."], constraints=ERR, starter='LOG = []\n',
             solution='LOG = []\n\ndef do(name, job):\n    try:\n        job()\n        LOG.append(f"{name} ok")\n    except (ValueError, ZeroDivisionError):\n        LOG.append(f"{name} error")\n    finally:\n        LOG.append(f"{name} end")\n\ndo("a", lambda: 1 + 1)\ndo("b", lambda: 1 / 0)\nprint(LOG)', out="['a ok', 'a end', 'b error', 'b end']",
             tests=[T("finally", HAS_FINALLY, True, hidden=True)], hints=["LOG.append in try, except and finally.", "except (ValueError, ZeroDivisionError):"]),
        task("intermediate", "Borrow and return", "Write `borrow(item, job)` that removes item from SHELF, runs job(item), and puts it back in finally, even if job fails with ValueError (return `failed`). Print the result and the shelf:\n\n```\nBOOK ['pen', 'book']\nfailed ['pen', 'book']\n```",
             requirements=["Put the item back in finally."], constraints=ERR, starter='SHELF = ["book", "pen"]\n',
             solution='SHELF = ["book", "pen"]\n\ndef borrow(item, job):\n    SHELF.remove(item)\n    try:\n        return job(item)\n    except ValueError:\n        return "failed"\n    finally:\n        SHELF.append(item)\n\nprint(borrow("book", lambda s: s.upper()), SHELF)\nprint(borrow("book", lambda s: int(s)), SHELF)',
             out="BOOK ['pen', 'book']\nfailed ['pen', 'book']", tests=[T("finally", HAS_FINALLY, True, hidden=True)], hints=["remove before try; append in finally.", "The item goes to the end of the list."]),
        task("intermediate", "Unhandled but cleaned up", "Write `parse(text)` with try-finally only (no except): return int(text), printing `parsed TEXT` in finally. The caller catches ValueError and prints `invalid`:\n\n```\nparsed 12\n12\nparsed x\ninvalid\n```",
             requirements=["No except inside parse."], constraints=ERR, starter="",
             solution='def parse(text):\n    try:\n        return int(text)\n    finally:\n        print("parsed", text)\n\nfor t in ["12", "x"]:\n    try:\n        print(parse(t))\n    except ValueError:\n        print("invalid")', out="parsed 12\n12\nparsed x\ninvalid",
             tests=[T("finally", HAS_FINALLY, True, hidden=True)], hints=["finally runs before the error leaves parse.", "Catch the error in the loop."]),
        task("advanced", "Checkout session", "Read prices until `pay`. Bad prices print `Bad price`. In a function `checkout()`, use finally to always print `Receipt: N items, £T` even when the customer types `cancel` (which returns `Cancelled` early). Print the function's result:\n\n```\nPrice: 2.50\nPrice: abc\nBad price\nPrice: 1.25\nPrice: pay\nReceipt: 2 items, £3.75\nPaid\n```",
             requirements=["Print the receipt in finally."], constraints=ERR + INP, starter="", stdin="2.50\nabc\n1.25\npay\n",
             solution='def checkout():\n    items = []\n    try:\n        while True:\n            text = input("Price: ")\n            if text == "pay":\n                return "Paid"\n            if text == "cancel":\n                return "Cancelled"\n            try:\n                items.append(float(text))\n            except ValueError:\n                print("Bad price")\n    finally:\n        print(f"Receipt: {len(items)} items, £{sum(items):.2f}")\n\nprint(checkout())',
             out="Price: 2.50\nPrice: abc\nBad price\nPrice: 1.25\nPrice: pay\nReceipt: 2 items, £3.75\nPaid", sample_lines=2,
             tests=[T("cancel", "run_program('4\\ncancel\\n').split(chr(10))[-2:]", ["Receipt: 1 items, £4.00", "Cancelled"], hidden=True), T("finally", HAS_FINALLY, True, hidden=True)], hints=["Wrap the whole loop in try-finally.", "An inner try handles bad prices."]),
        task("advanced", "Batch with a summary", "Write `run_batch(values)` that converts each value with int(), counting `ok` and `bad`. Use finally inside the loop to count `seen`, and an outer try-finally to always print a summary, even though a ZeroDivisionError (from `100 // n`) is not caught and stops the batch:\n\n```\n50\n25\nSummary: seen 4, ok 2, bad 1\nstopped: integer division or modulo by zero\n```",
             requirements=["Two finally blocks."], constraints=ERR, starter='VALUES = ["2", "x", "4", "0", "5"]\n',
             solution='VALUES = ["2", "x", "4", "0", "5"]\n\ndef run_batch(values):\n    seen = ok = bad = 0\n    try:\n        for v in values:\n            try:\n                n = int(v)\n            except ValueError:\n                bad += 1\n            else:\n                print(100 // n)\n                ok += 1\n            finally:\n                seen += 1\n    finally:\n        print(f"Summary: seen {seen}, ok {ok}, bad {bad}")\n\ntry:\n    run_batch(VALUES)\nexcept ZeroDivisionError as e:\n    print("stopped:", e)',
             out="50\n25\nSummary: seen 4, ok 2, bad 1\nstopped: integer division or modulo by zero", tests=[T("clean", "output_of(run_batch, ['1'])", "100\nSummary: seen 1, ok 1, bad 0", hidden=True)], hints=["The inner finally counts every value.", "The outer finally prints the summary on the way out."]),
        task("advanced", "Retry with a limit", "Write `ask(prompt, tries)` that asks for a whole number up to `tries` times, printing `Try again` after bad input and `(N tries left)` in finally after every attempt. Return the number, or `None` when out of tries:\n\n```\nAge: x\nTry again\n(2 tries left)\nAge: y\nTry again\n(1 tries left)\nAge: 15\n(0 tries left)\nResult: 15\n```",
             requirements=["Use finally for the tries left."], constraints=ERR + INP, starter="", stdin="x\ny\n15\n",
             solution='def ask(prompt, tries):\n    while tries > 0:\n        try:\n            return int(input(prompt))\n        except ValueError:\n            print("Try again")\n        finally:\n            tries -= 1\n            print(f"({tries} tries left)")\n    return None\n\nprint("Result:", ask("Age: ", 3))',
             out="Age: x\nTry again\n(2 tries left)\nAge: y\nTry again\n(1 tries left)\nAge: 15\n(0 tries left)\nResult: 15", sample_lines=2,
             tests=[T("out of tries", "run_program('a\\nb\\nc\\n').split(chr(10))[-1]", "Result: None", hidden=True), T("finally", HAS_FINALLY, True, hidden=True)],
             hints=["return inside try still runs finally.", "tries -= 1 in finally."]),
        task("debugging", "Fix: block order", "This is a SyntaxError. Put the blocks in the right order:\n\n```\ngood\ndone\n```",
             requirements=["Keep all four blocks."], constraints=ERR, starter='try:\n    n = int("4")\nfinally:\n    print("done")\nexcept ValueError:\n    print("bad")\nelse:\n    print("good")\n',
             solution='try:\n    n = int("4")\nexcept ValueError:\n    print("bad")\nelse:\n    print("good")\nfinally:\n    print("done")', out="good\ndone", tests=[T("finally", HAS_FINALLY, True, hidden=True)], hints=["try, except, else, finally.", "finally goes last."]),
        task("debugging", "Fix: skipped clean-up", "When the job fails, `Closing` is never printed because of the early return. Move it into a finally block:\n\n```\nOpening\nFailed\nClosing\n```",
             requirements=["Use finally."], constraints=ERR, starter='def job():\n    print("Opening")\n    try:\n        int("x")\n    except ValueError:\n        print("Failed")\n        return\n    print("Closing")\n\njob()\n',
             solution='def job():\n    print("Opening")\n    try:\n        int("x")\n    except ValueError:\n        print("Failed")\n        return\n    finally:\n        print("Closing")\n\njob()', out="Opening\nFailed\nClosing", tests=[T("finally", HAS_FINALLY, True, hidden=True)], hints=["return skips the code after the statement.", "finally runs even after return."]),
        task("real-world", "Parking meter", "Read coin values (in pence) until `done`. Accept 10, 20, 50 and 100. Bad text prints `Not a coin`; other numbers print `Coin rejected`. After every entry, finally prints the credit as `Credit: £X.XX`. Finish with the minutes bought (1 minute per 2p):\n\n```\nCoin: 50\nCredit: £0.50\nCoin: 3\nCoin rejected\nCredit: £0.50\nCoin: button\nNot a coin\nCredit: £0.50\nCoin: 100\nCredit: £1.50\nCoin: done\nMinutes: 75\n```",
             requirements=["Print the credit in finally."], constraints=ERR + INP, starter="", stdin="50\n3\nbutton\n100\ndone\n",
             solution='COINS = [10, 20, 50, 100]\ncredit = 0\nwhile True:\n    text = input("Coin: ")\n    if text == "done":\n        break\n    try:\n        coin = int(text)\n    except ValueError:\n        print("Not a coin")\n    else:\n        if coin in COINS:\n            credit += coin\n        else:\n            print("Coin rejected")\n    finally:\n        print(f"Credit: £{credit / 100:.2f}")\nprint("Minutes:", credit // 2)',
             out="Coin: 50\nCredit: £0.50\nCoin: 3\nCoin rejected\nCredit: £0.50\nCoin: button\nNot a coin\nCredit: £0.50\nCoin: 100\nCredit: £1.50\nCoin: done\nMinutes: 75", sample_lines=2,
             tests=[T("none", "run_program('done\\n')", "Coin: done\nMinutes: 0", hidden=True), T("finally", HAS_FINALLY, True, hidden=True)], hints=["Convert in try; check the coin in else.", "Print the credit in finally."]),
    ],
    challenge=challenge("Intermediate", "Safe average with a report",
        "Write `report(nums)` that returns the average rounded to 1 decimal, or `no data` on ZeroDivisionError, and prints `report for N values` in finally (N is len(nums)):\n\n```\nreport for 3 values\n4.0\nreport for 0 values\nno data\n```",
        requirements=["Use finally."], constraints=ERR, starter="",
        solution='def report(nums):\n    try:\n        return round(sum(nums) / len(nums), 1)\n    except ZeroDivisionError:\n        return "no data"\n    finally:\n        print(f"report for {len(nums)} values")\n\nprint(report([2, 4, 6]))\nprint(report([]))',
        out="report for 3 values\n4.0\nreport for 0 values\nno data",
        tests=[T("one", "report([5])", 5.0, hidden=True), T("finally", HAS_FINALLY, True, hidden=True)],
        hints=["Return inside try and except.", "finally prints before the value is printed."]),
)

L8 = lesson(
    title="raise",
    minutes=40,
    objectives=[
        "Raise an exception with `raise`.",
        "Choose a suitable built-in exception type.",
        "Write a clear error message.",
        "Validate function arguments by raising errors.",
        "Re-raise an exception after handling part of it.",
    ],
    intro=P("""
        So far Python has raised the exceptions. But your own functions have rules too: an age can't be negative, a quantity must be at least 1, a username can't be empty.

        With `raise`, **your** code can say "this is wrong" in exactly the same way Python does. Callers can then catch it with try-except.
    """),
    definition=P("""
        The `raise` statement creates an exception and stops the current code, just like a built-in error:

        ```
        def set_age(age):
            if age < 0:
                raise ValueError("age can't be negative")
            return age
        ```

        `set_age(-3)` now raises `ValueError: age can't be negative`.
    """),
    why=P("""
        - **Fail early**: stop bad data at the door instead of getting a confusing error later.
        - **Clear messages**: say exactly what's wrong.
        - **Separation**: the function detects the problem; the caller decides what to do about it.
    """),
    how=P("""
        `raise ExceptionType("message")`:

        1. Python creates the exception object.
        2. The rest of the function is skipped.
        3. Python looks for a matching `except` in the caller, then the caller's caller, and so on.
        4. If nothing catches it, the program stops with a traceback showing your message.

        Common types to raise: `ValueError` (right type, bad value), `TypeError` (wrong type), `KeyError`/`IndexError` (missing item).

        Inside an except block, a bare `raise` **re-raises** the current exception after you've logged it.
    """),
    syntax=dict(
        code=D('''
            def withdraw(balance, amount):
                if amount <= 0:
                    raise ValueError("amount must be positive")
                if amount > balance:
                    raise ValueError("not enough money")
                return balance - amount

            print(withdraw(100, 30))
        '''),
        notes=[
            "A function with rules.",
            "Rule 1...",
            "...broken: raise with a message.",
            "Rule 2...",
            "...broken: raise.",
            "Rules passed: do the work.",
            "70 is printed.",
        ],
    ),
    explanation=[
        dict(heading="The raise statement", body=P("""
            ```
            raise ValueError("quantity must be at least 1")
            ```

            `raise`, then an exception **with** a message. The current function stops immediately.
        """)),
        dict(heading="Choosing an exception type", body=P("""
            | Problem | Raise |
            |---|---|
            | a value is out of range or invalid | `ValueError` |
            | the wrong type was passed | `TypeError` |
            | a key or name isn't there | `KeyError` |
            | a position isn't there | `IndexError` |

            Pick the type a caller would expect to catch.
        """)),
        dict(heading="Writing good messages", body=P("""
            A good message says **what** is wrong and, ideally, **what was received**:

            ```
            raise ValueError(f"mark must be 0-100, got {mark}")
            ```

            Callers can show it with `except ValueError as e: print(e)`.
        """)),
        dict(heading="Validating arguments", body=P("""
            Check inputs at the start of a function ("guard clauses"):

            ```
            def make_user(name, age):
                if not name:
                    raise ValueError("name is required")
                if not isinstance(age, int):
                    raise TypeError("age must be an int")
                ...
            ```

            The rest of the function can then trust its data.
        """)),
        dict(heading="Re-raising", body=P("""
            ```
            try:
                value = int(text)
            except ValueError:
                print("logging the bad value:", text)
                raise
            ```

            A bare `raise` inside except passes the same exception on to the caller after you've done something with it.
        """)),
    ],
    examples=[
        example("Raising and catching", '''
            def set_quantity(q):
                if q < 1:
                    raise ValueError("quantity must be at least 1")
                return q

            try:
                set_quantity(0)
            except ValueError as e:
                print("Error:", e)
        ''', "Error: quantity must be at least 1", [
            "A function with a rule.",
            "Check the rule.",
            "Broken: raise.",
            "Otherwise return it.",
            "The caller...",
            "...passes a bad value...",
            "...catches the error...",
            "...and shows its message.",
        ]),
        example("Messages with details", '''
            def check_mark(mark):
                if not 0 <= mark <= 100:
                    raise ValueError(f"mark must be 0-100, got {mark}")
                return mark

            for m in [55, 120]:
                try:
                    print(check_mark(m))
                except ValueError as e:
                    print(e)
        ''', "55\nmark must be 0-100, got 120", [
            "Validate a mark.",
            "Out of range?",
            "Say what was received.",
            "Fine.",
            "Two marks.",
            "Try...",
            "...printing it.",
            "Bad one...",
            "...shows the message.",
        ]),
        example("TypeError for the wrong type", '''
            def double(n):
                if not isinstance(n, (int, float)):
                    raise TypeError("double() needs a number")
                return n * 2

            print(double(4))
            try:
                double("4")
            except TypeError as e:
                print(e)
        ''', "8\ndouble() needs a number", [
            "Only numbers allowed.",
            "isinstance checks the type.",
            "Wrong type: TypeError.",
            "The work.",
            "Fine.",
            "Try...",
            "...a string.",
            "Caught...",
            "...message.",
        ]),
        example("Several guards", '''
            def make_username(name):
                if not name:
                    raise ValueError("name is empty")
                if " " in name:
                    raise ValueError("no spaces allowed")
                return name.lower()

            for n in ["Ana", "", "Big Ben"]:
                try:
                    print(make_username(n))
                except ValueError as e:
                    print("rejected:", e)
        ''', "ana\nrejected: name is empty\nrejected: no spaces allowed", [
            "Rules for usernames.",
            "Rule 1.",
            "Raise.",
            "Rule 2.",
            "Raise.",
            "All good.",
            "Three names.",
            "Try...",
            "...each.",
            "Rejected ones...",
            "...say why.",
        ]),
        example("Re-raising after logging", '''
            def parse(text):
                try:
                    return int(text)
                except ValueError:
                    print("log: could not parse", repr(text))
                    raise

            try:
                parse("4x")
            except ValueError:
                print("caller handled it")
        ''', "log: could not parse '4x'\ncaller handled it", [
            "Parse and log.",
            "Try...",
            "...converting.",
            "On failure...",
            "...log it...",
            "...then pass it on.",
            "The caller...",
            "...gets the same error...",
            "...handles it...",
            "...with its own message.",
        ]),
    ],
    applications=[
        dict(title="Banking", body="Refuse negative or too-large withdrawals."),
        dict(title="Sign-up forms", body="Reject empty or badly formed usernames."),
        dict(title="Libraries", body="Functions others use report misuse clearly."),
        dict(title="Games", body="Refuse illegal moves instead of breaking the board."),
    ],
    comparison=dict(
        title="Reporting a problem from a function",
        intro="Raise, return a special value, or print?",
        columns=["Approach", "Example", "Downside"],
        rows=[
            ["print a message", "`print(\"bad age\")`", "the caller can't tell anything went wrong"],
            ["return None or -1", "`return None`", "easy to ignore; may cause errors later"],
            ["raise an exception", "`raise ValueError(\"bad age\")`", "the caller must handle it (that's the point)"],
        ],
    ),
    mistakes=[
        mistake("Raising without a message", '''
            raise ValueError
        ''', '''
            raise ValueError("price must be positive")
        ''', "A message tells the reader what went wrong."),
        mistake("Printing instead of raising", '''
            def set_age(age):
                if age < 0:
                    print("bad age")
                return age          # still returns -5!
        ''', '''
            def set_age(age):
                if age < 0:
                    raise ValueError("age can't be negative")
                return age
        ''', "Printing doesn't stop the function."),
        mistake("Raising a string", '''
            raise "bad input"
        ''', '''
            raise ValueError("bad input")
        ''', "You must raise an exception, not text (TypeError otherwise)."),
        mistake("The wrong type", '''
            if quantity < 1:
                raise TypeError("too small")
        ''', '''
            if quantity < 1:
                raise ValueError("quantity must be at least 1")
        ''', "The type is right; the value is the problem: ValueError."),
    ],
    best=[
        "Validate arguments at the start of the function.",
        "Raise the most fitting built-in type.",
        "Include what was received in the message.",
        "Let the caller decide how to handle it.",
        "Use bare `raise` to pass an error on after logging it.",
    ],
    summary=[
        "`raise Type(\"message\")` signals an error from your code.",
        "The function stops immediately.",
        "Callers catch it with try-except like any exception.",
        "ValueError for bad values, TypeError for wrong types.",
        "A bare `raise` in except re-raises the current error.",
    ],
    quiz=[
        output('''
            def check(n):
                if n < 0:
                    raise ValueError("negative")
                return n

            try:
                print(check(-1))
            except ValueError as e:
                print("Error:", e)
        ''', ["Error: negative", "-1", "negative"], 0, "check raises, so print never runs; the handler shows the message.",
            whys={1: "The function raises before returning.", 2: "The handler adds \"Error:\"."}, topic="The raise statement"),
        output('''
            def f(x):
                if x == 0:
                    raise ZeroDivisionError("x is zero")
                print("after check")
                return 10 / x

            try:
                f(0)
            except ZeroDivisionError:
                print("caught")
        ''', ["caught", "after check\ncaught", "after check"], 0, "raise stops the function immediately.",
            whys={1: "The print after raise is skipped.", 2: "The error is caught."}, topic="The raise statement"),
        output('''
            try:
                try:
                    int("z")
                except ValueError:
                    print("inner")
                    raise
            except ValueError:
                print("outer")
        ''', ["inner\nouter", "inner", "outer"], 0, "The bare raise passes the error to the outer handler.",
            whys={1: "raise passes it on.", 2: "The inner handler runs first."}, topic="Re-raising"),
        output('''
            def age(n):
                if not isinstance(n, int):
                    raise TypeError("need an int")
                return n

            try:
                age("12")
            except (TypeError, ValueError) as e:
                print(type(e).__name__)
        ''', ["TypeError", "ValueError", "need an int"], 0, "A string isn't an int, so TypeError is raised.",
            whys={1: "The check raises TypeError.", 2: "The type's name is printed."}, topic="Choosing an exception type"),
        choice("A function gets `quantity = -2` (an int). Which exception fits best?", ["ValueError", "TypeError", "KeyError", "IndexError"], 0,
               "It's the right type with a bad value.",
               whys={1: "The type (int) is fine.", 2: "Nothing is being looked up.", 3: "Nothing is being indexed."}, topic="Choosing an exception type"),
        choice("Which message is most helpful?", ['"mark must be 0-100, got 140"', '"error"', '"bad"', '"something went wrong"'], 0,
               "It says what's wrong and what was received.",
               whys={1: "Too vague.", 2: "Too vague.", 3: "Too vague."}, topic="Writing good messages"),
        error('''
            def set_price(p):
                if p <= 0:
                    raise ValueError("price must be positive")
                return p

            set_price(0)
        ''', 2, "0 breaks the rule, so the function raises ValueError (nothing catches it).", raises="ValueError", topic="Validating arguments"),
        blanks("Complete the guard so it prints `name is empty`.", '''
            def greet(name):
                if not name:
                    ___ ValueError("name is empty")
                return "Hi " + name

            try:
                greet("")
            except ValueError ___ e:
                print(e)
        ''', ["raise", "as", "return", "in"], ["raise", "as"], "raise the error; catch it as e.", expect="name is empty", topic="Validating arguments"),
        match([["raise ValueError(...)", "Signals a bad value"], ["raise TypeError(...)", "Signals the wrong type"], ["raise (alone, in except)", "Passes the current error on"], ["except ValueError as e", "Catches it and names it"]],
              prompt="Match each statement to its meaning.", topic="Re-raising"),
        arrange("Arrange the lines so the program prints `too big`.", ["def check(n):", "    if n > 10:", '        raise ValueError("too big")', "try:", "    check(50)", "except ValueError as e:", "    print(e)"],
                "Define the function, then call it inside try.", expect="too big", topic="Writing good messages"),
        write('Write `positive(n)` that raises `ValueError("must be positive")` when n <= 0, else returns n. Then catch it for `positive(-5)` and print the message.', "must be positive", '''
            def positive(n):
                if n <= 0:
                    raise ValueError("must be positive")
                return n

            try:
                positive(-5)
            except ValueError as e:
                print(e)
        ''', "Raise inside an if; catch with as e.", topic="The raise statement"),
    ],
    tasks=[
        task("easy", "Raise for negatives", "Write `square_root(n)` that raises `ValueError(\"n must not be negative\")` for negative n, otherwise returns `n ** 0.5`:\n\n```\n3.0\nn must not be negative\n```",
             requirements=["Use raise."], constraints=ERR, starter="",
             solution='def square_root(n):\n    if n < 0:\n        raise ValueError("n must not be negative")\n    return n ** 0.5\n\nprint(square_root(9))\ntry:\n    square_root(-4)\nexcept ValueError as e:\n    print(e)', out="3.0\nn must not be negative",
             tests=[T("raises", "_raises(square_root, -1)", "ValueError", hidden=True), T("message", "_message(square_root, -1)", "n must not be negative", hidden=True), T("zero", "square_root(0)", 0.0, hidden=True)], hints=["if n < 0: raise ValueError(...)", "Catch it with as e to print the message."]),
        task("easy", "Quantity check", "Write `set_quantity(q)` that raises `ValueError(\"quantity must be at least 1\")` when q is less than 1, otherwise returns q:\n\n```\n3\nquantity must be at least 1\n```",
             requirements=["Use raise."], constraints=ERR, starter="",
             solution='def set_quantity(q):\n    if q < 1:\n        raise ValueError("quantity must be at least 1")\n    return q\n\nprint(set_quantity(3))\ntry:\n    set_quantity(0)\nexcept ValueError as e:\n    print(e)', out="3\nquantity must be at least 1",
             tests=[T("raises", "[_raises(set_quantity, 0), _raises(set_quantity, -5), _raises(set_quantity, 1)]", ["ValueError", "ValueError", None], hidden=True)], hints=["Check q < 1.", "raise ValueError(\"quantity must be at least 1\")"]),
        task("easy", "Type check", "Write `shout(text)` that raises `TypeError(\"shout() needs text\")` if text isn't a string, else returns it in upper case with `!`:\n\n```\nHELLO!\nshout() needs text\n```",
             requirements=["Use isinstance and raise TypeError."], constraints=ERR, starter="",
             solution='def shout(text):\n    if not isinstance(text, str):\n        raise TypeError("shout() needs text")\n    return text.upper() + "!"\n\nprint(shout("hello"))\ntry:\n    shout(42)\nexcept TypeError as e:\n    print(e)', out="HELLO!\nshout() needs text",
             tests=[T("raises", "[_raises(shout, 5), _raises(shout, None), _raises(shout, 'a')]", ["TypeError", "TypeError", None], hidden=True)], hints=["isinstance(text, str)", "raise TypeError(...)"]),
        task("easy", "Message with the value", "Write `check_mark(mark)` that raises `ValueError` with the message `mark must be 0-100, got M` when out of range, else returns the mark:\n\n```\n75\nmark must be 0-100, got 105\n```",
             requirements=["Include the value in the message."], constraints=ERR, starter="",
             solution='def check_mark(mark):\n    if not 0 <= mark <= 100:\n        raise ValueError(f"mark must be 0-100, got {mark}")\n    return mark\n\nprint(check_mark(75))\ntry:\n    check_mark(105)\nexcept ValueError as e:\n    print(e)', out="75\nmark must be 0-100, got 105",
             tests=[T("message", "_message(check_mark, -1)", "mark must be 0-100, got -1", hidden=True), T("edges", "[check_mark(0), check_mark(100)]", [0, 100], hidden=True)], hints=["Use an f-string.", "0 <= mark <= 100"]),
        task("easy", "Catch your own error", "WITHDRAW is given. Call it with 50 then 500 and print the new balance or `Refused: MESSAGE`:\n\n```\n50\nRefused: not enough money\n```",
             requirements=["Use try-except around each call."], constraints=ERR,
             starter='def withdraw(balance, amount):\n    if amount > balance:\n        raise ValueError("not enough money")\n    return balance - amount\n\nbalance = 100\n',
             solution='def withdraw(balance, amount):\n    if amount > balance:\n        raise ValueError("not enough money")\n    return balance - amount\n\nbalance = 100\nfor amount in [50, 500]:\n    try:\n        print(withdraw(balance, amount))\n    except ValueError as e:\n        print("Refused:", e)', out="50\nRefused: not enough money",
             tests=[T("try", HAS_TRY, True, hidden=True)], hints=["Loop over the two amounts.", "except ValueError as e:"]),
        task("intermediate", "Username rules", "Write `make_username(name)` that raises ValueError for: empty (`name is empty`), spaces (`no spaces allowed`), more than 12 characters (`too long`). Otherwise return it in lower case:\n\n```\nana_b\nrejected: name is empty\nrejected: no spaces allowed\nrejected: too long\n```",
             requirements=["Three guard clauses."], constraints=ERR, starter='NAMES = ["Ana_B", "", "Big Ben", "averyveryverylongname"]\n',
             solution='NAMES = ["Ana_B", "", "Big Ben", "averyveryverylongname"]\n\ndef make_username(name):\n    if not name:\n        raise ValueError("name is empty")\n    if " " in name:\n        raise ValueError("no spaces allowed")\n    if len(name) > 12:\n        raise ValueError("too long")\n    return name.lower()\n\nfor n in NAMES:\n    try:\n        print(make_username(n))\n    except ValueError as e:\n        print("rejected:", e)',
             out="ana_b\nrejected: name is empty\nrejected: no spaces allowed\nrejected: too long",
             tests=[T("12 ok", "make_username('A' * 12)", "a" * 12, hidden=True), T("13", "_message(make_username, 'a' * 13)", "too long", hidden=True)], hints=["One if per rule.", "Return only after every check passes."]),
        task("intermediate", "Bank account", "Write `withdraw(balance, amount)` that raises ValueError for `amount must be positive` (0 or less) and `insufficient funds: balance B, requested A`. Return the new balance:\n\n```\n70\namount must be positive\ninsufficient funds: balance 70, requested 100\n```",
             requirements=["Two raises."], constraints=ERR, starter="",
             solution='def withdraw(balance, amount):\n    if amount <= 0:\n        raise ValueError("amount must be positive")\n    if amount > balance:\n        raise ValueError(f"insufficient funds: balance {balance}, requested {amount}")\n    return balance - amount\n\nbalance = withdraw(100, 30)\nprint(balance)\nfor amount in [0, 100]:\n    try:\n        balance = withdraw(balance, amount)\n    except ValueError as e:\n        print(e)',
             out="70\namount must be positive\ninsufficient funds: balance 70, requested 100", tests=[T("exact", "withdraw(50, 50)", 0, hidden=True), T("neg", "_raises(withdraw, 50, -1)", "ValueError", hidden=True)], hints=["Check amount <= 0 first.", "Put both values in the message."]),
        task("intermediate", "Parse a time", "Write `parse_time(text)` for `HH:MM`. Raise ValueError with `use HH:MM` if there's no single colon or the parts aren't numbers (re-raise int's error as your own message), and `hour must be 0-23` / `minute must be 0-59`. Return minutes since midnight:\n\n```\n570\nuse HH:MM\nhour must be 0-23\nminute must be 0-59\n```",
             requirements=["Raise ValueError with your own messages."], constraints=ERR, starter='TIMES = ["09:30", "nine", "25:00", "10:75"]\n',
             solution='TIMES = ["09:30", "nine", "25:00", "10:75"]\n\ndef parse_time(text):\n    parts = text.split(":")\n    if len(parts) != 2:\n        raise ValueError("use HH:MM")\n    try:\n        hour = int(parts[0])\n        minute = int(parts[1])\n    except ValueError:\n        raise ValueError("use HH:MM")\n    if not 0 <= hour <= 23:\n        raise ValueError("hour must be 0-23")\n    if not 0 <= minute <= 59:\n        raise ValueError("minute must be 0-59")\n    return hour * 60 + minute\n\nfor t in TIMES:\n    try:\n        print(parse_time(t))\n    except ValueError as e:\n        print(e)',
             out="570\nuse HH:MM\nhour must be 0-23\nminute must be 0-59", tests=[T("midnight", "parse_time('00:00')", 0, hidden=True), T("bad", "_message(parse_time, 'a:b')", "use HH:MM", hidden=True), T("late", "parse_time('23:59')", 1439, hidden=True)], hints=["Check the number of parts first.", "Catch int's ValueError and raise your own."]),
        task("intermediate", "Log and re-raise", "Write `to_int(text)` that converts text, but on ValueError prints `log: bad value 'TEXT'` and re-raises. The caller counts failures:\n\n```\nlog: bad value 'x'\nlog: bad value '1.5'\nGood: 2, failed: 2\n```",
             requirements=["Use a bare raise."], constraints=ERR, starter='VALUES = ["4", "x", "1.5", "9"]\n',
             solution='VALUES = ["4", "x", "1.5", "9"]\n\ndef to_int(text):\n    try:\n        return int(text)\n    except ValueError:\n        print(f"log: bad value {text!r}")\n        raise\n\ngood = 0\nfailed = 0\nfor v in VALUES:\n    try:\n        to_int(v)\n        good += 1\n    except ValueError:\n        failed += 1\nprint(f"Good: {good}, failed: {failed}")',
             out="log: bad value 'x'\nlog: bad value '1.5'\nGood: 2, failed: 2", tests=[T("reraises", "_raises(to_int, 'q')", "ValueError", hidden=True)], hints=["{text!r} adds the quotes.", "A bare raise in except."]),
        task("intermediate", "Safe ticket booking", "Write `book(seats_left, wanted)` that raises TypeError if wanted isn't an int (`seats must be a whole number`), ValueError if it's below 1 (`book at least 1 seat`) or above seats_left (`only N seats left`). Return seats left:\n\n```\n6\nseats must be a whole number\nbook at least 1 seat\nonly 6 seats left\n```",
             requirements=["Raise both TypeError and ValueError."], constraints=ERR, starter="",
             solution='def book(seats_left, wanted):\n    if not isinstance(wanted, int):\n        raise TypeError("seats must be a whole number")\n    if wanted < 1:\n        raise ValueError("book at least 1 seat")\n    if wanted > seats_left:\n        raise ValueError(f"only {seats_left} seats left")\n    return seats_left - wanted\n\nleft = book(10, 4)\nprint(left)\nfor wanted in [2.5, 0, 7]:\n    try:\n        left = book(left, wanted)\n    except (TypeError, ValueError) as e:\n        print(e)',
             out="6\nseats must be a whole number\nbook at least 1 seat\nonly 6 seats left", tests=[T("types", "[_raises(book, 5, '2'), _raises(book, 5, 6), _raises(book, 5, 5)]", ["TypeError", "ValueError", None], hidden=True)], hints=["Check the type first.", "except (TypeError, ValueError) as e:"]),
        task("advanced", "Recipe scaler", "Write `scale(recipe, servings, wanted)` that returns a new dictionary with every amount multiplied by wanted / servings, rounded to 1 decimal. Raise ValueError if servings or wanted is less than 1 (`servings must be at least 1`), and TypeError if any amount isn't a number (`amount for ITEM is not a number`):\n\n```\n{'flour': 300.0, 'eggs': 3.0}\nservings must be at least 1\namount for salt is not a number\n```",
             requirements=["Use raise for both problems."], constraints=ERR, starter='CAKE = {"flour": 200, "eggs": 2}\nBAD = {"flour": 100, "salt": "a pinch"}\n',
             solution='CAKE = {"flour": 200, "eggs": 2}\nBAD = {"flour": 100, "salt": "a pinch"}\n\ndef scale(recipe, servings, wanted):\n    if servings < 1 or wanted < 1:\n        raise ValueError("servings must be at least 1")\n    result = {}\n    for item, amount in recipe.items():\n        if not isinstance(amount, (int, float)):\n            raise TypeError(f"amount for {item} is not a number")\n        result[item] = round(amount * wanted / servings, 1)\n    return result\n\nprint(scale(CAKE, 4, 6))\nfor args in [(CAKE, 4, 0), (BAD, 2, 4)]:\n    try:\n        scale(*args)\n    except (ValueError, TypeError) as e:\n        print(e)',
             out="{'flour': 300.0, 'eggs': 3.0}\nservings must be at least 1\namount for salt is not a number", tests=[T("half", "scale({'milk': 3}, 2, 1)", {"milk": 1.5}, hidden=True), T("zero servings", "_raises(scale, CAKE, 0, 2)", "ValueError", hidden=True)], hints=["Check servings before the loop.", "Check each amount's type in the loop."]),
        task("advanced", "Validate an order line", "Write `parse_line(line)` for `item,qty,price`. Raise ValueError with: `expected 3 fields, got N`, `bad quantity: Q` / `bad price: P` (when int/float fail), `quantity must be positive`. Return `(item, qty, price)`. Then total the valid lines and print errors with line numbers:\n\n```\nline 2: bad quantity: two\nline 3: expected 3 fields, got 2\nline 4: quantity must be positive\nTotal: £8.50\n```",
             requirements=["Raise your own ValueError messages."], constraints=ERR, starter='LINES = ["pen,3,1.50", "pad,two,2.00", "ink,4", "cap,0,1.00", "bag,1,4.00"]\n',
             solution='LINES = ["pen,3,1.50", "pad,two,2.00", "ink,4", "cap,0,1.00", "bag,1,4.00"]\n\ndef parse_line(line):\n    parts = line.split(",")\n    if len(parts) != 3:\n        raise ValueError(f"expected 3 fields, got {len(parts)}")\n    item, qty_text, price_text = parts\n    try:\n        qty = int(qty_text)\n    except ValueError:\n        raise ValueError(f"bad quantity: {qty_text}")\n    try:\n        price = float(price_text)\n    except ValueError:\n        raise ValueError(f"bad price: {price_text}")\n    if qty < 1:\n        raise ValueError("quantity must be positive")\n    return item, qty, price\n\ntotal = 0\nfor number, line in enumerate(LINES, start=1):\n    try:\n        item, qty, price = parse_line(line)\n    except ValueError as e:\n        print(f"line {number}: {e}")\n    else:\n        total += qty * price\nprint(f"Total: £{total:.2f}")',
             out="line 2: bad quantity: two\nline 3: expected 3 fields, got 2\nline 4: quantity must be positive\nTotal: £8.50", tests=[T("price", "_message(parse_line, 'a,1,x')", "bad price: x", hidden=True), T("ok", "parse_line('a,2,0.5')", ("a", 2, 0.5), hidden=True)], hints=["Turn int/float errors into your own messages.", "enumerate(LINES, start=1) gives line numbers."]),
        task("advanced", "Grid move", "Write `move(pos, direction, size)` for a size x size grid. pos is `(row, col)`. Raise ValueError for an unknown direction (`unknown direction: D`) and for leaving the grid (`can't move D from (R, C)`). Return the new position. Start at (0, 0) on a 3 x 3 grid and apply MOVES, printing each new position or error:\n\n```\n(0, 1)\n(1, 1)\nunknown direction: jump\n(0, 1)\ncan't move up from (0, 1)\n```",
             requirements=["Use a dictionary of steps and raise."], constraints=ERR, starter='MOVES = ["right", "down", "jump", "up", "up"]\n',
             solution='MOVES = ["right", "down", "jump", "up", "up"]\nSTEPS = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}\n\ndef move(pos, direction, size):\n    if direction not in STEPS:\n        raise ValueError(f"unknown direction: {direction}")\n    dr, dc = STEPS[direction]\n    row, col = pos[0] + dr, pos[1] + dc\n    if not (0 <= row < size and 0 <= col < size):\n        raise ValueError(f"can\'t move {direction} from {pos}")\n    return (row, col)\n\npos = (0, 0)\nfor d in MOVES:\n    try:\n        pos = move(pos, d, 3)\n        print(pos)\n    except ValueError as e:\n        print(e)',
             out="(0, 1)\n(1, 1)\nunknown direction: jump\n(0, 1)\ncan't move up from (0, 1)", tests=[T("edge", "_message(move, (2, 2), 'right', 3)", "can't move right from (2, 2)", hidden=True), T("ok", "move((1, 1), 'left', 3)", (1, 0), hidden=True)], hints=["Look up the step for the direction.", "Check the new row and column are inside the grid."]),
        task("debugging", "Fix: printing instead of raising", "`set_age(-5)` should raise ValueError, but it prints and returns -5. Fix it:\n\n```\n14\nage can't be negative\n```",
             requirements=["Raise ValueError."], constraints=ERR, starter='def set_age(age):\n    if age < 0:\n        print("age can\'t be negative")\n    return age\n\nprint(set_age(14))\ntry:\n    set_age(-5)\nexcept ValueError as e:\n    print(e)\n',
             solution='def set_age(age):\n    if age < 0:\n        raise ValueError("age can\'t be negative")\n    return age\n\nprint(set_age(14))\ntry:\n    set_age(-5)\nexcept ValueError as e:\n    print(e)', out="14\nage can't be negative",
             tests=[T("raises", "_raises(set_age, -1)", "ValueError", hidden=True), T("raise", HAS_RAISE, True, hidden=True)], hints=["print doesn't stop the function.", "Replace print with raise ValueError(...)."]),
        task("debugging", "Fix: raising a string", "`raise \"too cold\"` gives a TypeError. Raise a proper ValueError instead:\n\n```\nToo cold: -300 is below absolute zero\n```",
             requirements=["Raise ValueError with the message."], constraints=ERR, starter='def check_temp(c):\n    if c < -273.15:\n        raise f"{c} is below absolute zero"\n    return c\n\ntry:\n    check_temp(-300)\nexcept ValueError as e:\n    print("Too cold:", e)\n',
             solution='def check_temp(c):\n    if c < -273.15:\n        raise ValueError(f"{c} is below absolute zero")\n    return c\n\ntry:\n    check_temp(-300)\nexcept ValueError as e:\n    print("Too cold:", e)', out="Too cold: -300 is below absolute zero",
             tests=[T("raises", "_raises(check_temp, -274)", "ValueError", hidden=True), T("fine", "check_temp(-273)", -273, hidden=True)], hints=["You can only raise exceptions.", "Wrap the message in ValueError(...)."]),
        task("real-world", "Password rules", "Write `check_password(pw)` that raises ValueError for the first broken rule: `at least 8 characters`, `needs a digit`, `needs a capital letter`. Return `OK` when all pass. Read passwords until one is accepted:\n\n```\nPassword: cat\nRejected: at least 8 characters\nPassword: longpassword\nRejected: needs a digit\nPassword: longpass1\nRejected: needs a capital letter\nPassword: Longpass1\nAccepted\n```",
             requirements=["Raise in check_password; catch in the loop."], constraints=ERR + INP, starter="", stdin="cat\nlongpassword\nlongpass1\nLongpass1\n",
             solution='def check_password(pw):\n    if len(pw) < 8:\n        raise ValueError("at least 8 characters")\n    if not any(ch.isdigit() for ch in pw):\n        raise ValueError("needs a digit")\n    if not any(ch.isupper() for ch in pw):\n        raise ValueError("needs a capital letter")\n    return "OK"\n\nwhile True:\n    pw = input("Password: ")\n    try:\n        check_password(pw)\n    except ValueError as e:\n        print("Rejected:", e)\n    else:\n        print("Accepted")\n        break',
             out="Password: cat\nRejected: at least 8 characters\nPassword: longpassword\nRejected: needs a digit\nPassword: longpass1\nRejected: needs a capital letter\nPassword: Longpass1\nAccepted", sample_lines=2,
             tests=[T("ok", "check_password('Abcdefg1')", "OK", hidden=True), T("digit", "_message(check_password, 'ABCDEFGH')", "needs a digit", hidden=True)], hints=["any(ch.isdigit() for ch in pw)", "Raise one error per rule, in order."]),
    ],
    challenge=challenge("Intermediate", "Safe percentage",
        "Write `percent(part, whole)` that raises ValueError for `whole must be positive` (0 or less) and `part can't be bigger than whole`, otherwise returns the percentage rounded to 1 decimal. Print the results and errors:\n\n```\n25.0\nwhole must be positive\npart can't be bigger than whole\n```",
        requirements=["Use raise."], constraints=ERR, starter="",
        solution='def percent(part, whole):\n    if whole <= 0:\n        raise ValueError("whole must be positive")\n    if part > whole:\n        raise ValueError("part can\'t be bigger than whole")\n    return round(part / whole * 100, 1)\n\nfor p, w in [(5, 20), (1, 0), (9, 3)]:\n    try:\n        print(percent(p, w))\n    except ValueError as e:\n        print(e)',
        out="25.0\nwhole must be positive\npart can't be bigger than whole",
        tests=[T("third", "percent(1, 3)", 33.3, hidden=True), T("raises", "_raises(percent, 1, -1)", "ValueError", hidden=True)],
        hints=["Check whole first.", "round(part / whole * 100, 1)"]),
)

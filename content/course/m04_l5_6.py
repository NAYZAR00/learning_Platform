"""Module 04, lessons 5-6: Identity operators and Membership operators."""
from lib import *

IDT = ["Use what you know so far plus `is`, `is not`, `id()`, simple lists in square brackets, `list()` to copy one, and `+=` on lists.",
       "Spelling, spaces and capital letters in the output must match exactly."]
MEM = ["Use what you know so far plus `in`, `not in`, simple lists in square brackets, and `.lower()` / `.strip()` on text.",
       "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]

L5 = lesson(
    title="Identity operators",
    minutes=40,
    objectives=[
        "Explain the difference between a value and an object.",
        "Use `is` and `is not` to check whether two names refer to the same object.",
        "Explain why `==` and `is` can give different answers.",
        "See how a change through one name shows through another name for the same list.",
        "Know when to use `is` (with `None`) and when not to (numbers and text).",
    ],
    intro=P("""
        Two friends can own identical bikes, or share one bike. If someone paints the shared bike red, both friends now have a red bike. If one of the identical bikes is painted, the other stays as it was.

        Python has the same distinction. `==` asks "are these **equal**?" (identical bikes). The **identity operators** `is` and `is not` ask "are these the **same object**?" (one shared bike). The difference matters as soon as values can change, as lists can.
    """),
    definition=P("""
        Every value in a running program is an **object** stored somewhere in memory, with its own identity. A variable is a **name** that refers to an object; several names can refer to the same one.

        - `a is b` is `True` when a and b refer to the **same object**.
        - `a is not b` is `True` when they refer to different objects.
        - `id(x)` gives a number that identifies x's object while it exists. `a is b` is the same as `id(a) == id(b)`.

        In this lesson you'll use **lists** to see identity in action. A list holds several values in square brackets, `[1, 2, 3]`, and can be changed after it's made. You'll study lists fully in Module 8.
    """),
    why=P("""
        - **Checking for None.** `x is None` is the standard test (Module 3).
        - **Avoiding surprise changes.** Two names for one list means a change through either name changes "both". Many beginner bugs come from this.
        - **Copying correctly.** Knowing when you have a copy and when you have a second name for the same object.
        - **Reading other people's code.** `is` appears in professional code mainly with `None`, `True` and `False` and with types.
    """),
    how=P("""
        `b = a` does **not** copy anything: it makes `b` another name for the object `a` refers to. For numbers and strings this never matters, because they can't be changed (they're **immutable**); "changing" one makes a new object.

        Lists are **mutable**: they can change in place. `b += [3]` changes the list itself, so the change shows through every name for it. To get an independent list, make a copy: `list(a)` (or `a.copy()` and `a[:]`, which you'll meet later).

        `==` compares values: two separate lists with the same items are equal. `is` compares identity: they're still two objects.

        Don't use `is` to compare numbers or text. Python sometimes reuses objects for small numbers and short strings and sometimes doesn't, so `is` can give different answers on different computers. Python 3.8+ even warns: `SyntaxWarning: "is" with a literal`.
    """),
    syntax=dict(
        code=D('''
            a = [1, 2]
            b = a              # another name, same list
            c = [1, 2]         # a different list, equal items

            print(a is b)      # True
            print(a is c)      # False
            print(a == c)      # True: equal values
            print(a is not c)  # True

            b += [3]           # changes the shared list
            print(a)           # [1, 2, 3]

            reply = None
            print(reply is None)   # True: the right way to test for None
        '''),
        notes=[
            "`is` checks identity; `==` checks equality.",
            "`b = a` shares; `b = list(a)` copies a list.",
            "Use `is` with `None` (and `True`/`False`, types), not with numbers or text.",
            "`is not` is one operator: write `a is not b`, not `not a is b`.",
        ],
    ),
    explanation=[
        dict(heading="Names and objects", body=P("""
            Think of variables as labels tied to objects. `a = [1, 2]` creates a list and ties the label `a` to it. `b = a` ties a second label to the **same** list. There is still only one list.

            `id(a)` gives the object's identity number. Two names with the same id refer to one object.
        """)),
        dict(heading="is versus ==", body=P("""
            ```
            a = [1, 2]
            c = [1, 2]
            a == c    # True: same items
            a is c    # False: two separate lists
            ```

            If `a is b` is True, then `a == b` is (almost always) True too. The reverse isn't so: equal values can live in different objects.
        """)),
        dict(heading="Shared changes", body=P("""
            Because `b = a` shares the list, changing it through `b` is visible through `a`:

            ```
            a = [1, 2]
            b = a
            b += [3]
            print(a)    # [1, 2, 3]
            ```

            But **rebinding** a name doesn't affect the other: `a = [9]` ties `a` to a new list, and `b` still refers to the old one. With immutable values like numbers, `x += 1` always rebinds, which is why `a = b = 0` followed by `a += 1` leaves b at 0.
        """)),
        dict(heading="Making copies", body=P("""
            To get a separate list with the same items, build a new one: `copy = list(original)`. Now `copy == original` but `copy is not original`, and changing one leaves the other alone.

            (This is a *shallow* copy; Module 8 explains what that means for lists inside lists.)
        """)),
        dict(heading="When to use is", body=P("""
            Use `is` for objects that exist only once:

            - `x is None` / `x is not None`
            - `type(x) is int` for an exact type check

            Use `==` for everything else, especially numbers and text. `x is True` works but `if x:` (Module 6) is usually better.
        """)),
    ],
    examples=[
        example("Two names, one object", '''
            a = [1, 2]
            b = a
            print(a is b, id(a) == id(b))
        ''', "True True", [
            "A list.",
            "b is another name for the same list.",
            "Same object, so the same id.",
        ]),
        example("Equal but not identical", '''
            a = [1, 2]
            c = [1, 2]
            print(a == c, a is c)
        ''', "True False", [
            "One list.",
            "A second list with the same items.",
            "Equal values, different objects.",
        ]),
        example("Changes show through every name", '''
            a = [1, 2]
            b = a
            b += [3]
            print(a)
        ''', "[1, 2, 3]", [
            "A list.",
            "Share it.",
            "+= changes the list itself.",
            "a sees the change: it's the same list.",
        ]),
        example("A copy is a new object", '''
            a = [1, 2]
            d = list(a)
            d += [9]
            print(a, d, a is d)
        ''', "[1, 2] [1, 2, 9] False", [
            "A list.",
            "list() builds a new list with the same items.",
            "Change only the copy.",
            "The original is untouched; they're different objects.",
        ]),
        example("Where is belongs", '''
            reply = None
            print(reply is None, reply is not None)
            x = 5
            print(x == 5.0, type(x) is float)
        ''', "True False\nTrue False", [
            "No reply yet.",
            "Test None with is and is not.",
            "An int.",
            "Equal in value, but its exact type isn't float.",
        ]),
    ],
    applications=[
        dict(title="Missing values", body="`if result is None:` is the standard test in libraries and APIs."),
        dict(title="Shared data", body="Apps deliberately share one list between parts of a program, such as a shopping basket used by several screens."),
        dict(title="Templates", body="Copying a template list before changing it prevents every user getting the same edits."),
        dict(title="Debugging", body="Printing `id()` or `a is b` reveals when two variables accidentally share an object."),
    ],
    comparison=dict(
        title="is and ==",
        intro="Two different questions about two values.",
        columns=["Situation", "`a == b`", "`a is b`"],
        rows=[
            ["`b = a` (lists)", "True", "True"],
            ["Two lists with equal items", "True", "False"],
            ["`b = list(a)`", "True", "False"],
            ["`a = None; b = None`", "True", "True"],
            ["`5` and `5.0`", "True", "False"],
        ],
    ),
    mistakes=[
        mistake("Using is to compare values", '''
            a = [1, 2]
            b = [1, 2]
            print(a is b)   # False
        ''', '''
            a = [1, 2]
            b = [1, 2]
            print(a == b)   # True
        ''', "`is` checks for the same object. Compare contents with `==`."),
        mistake("Thinking = copies a list", '''
            backup = scores
            scores += [99]   # backup changed too!
        ''', '''
            backup = list(scores)
            scores += [99]   # backup unchanged
        ''', "Assignment shares the object. Make a copy with `list()`."),
        mistake("is with numbers or text", '''
            print(count is 1000)
        ''', '''
            print(count == 1000)
        ''', "Whether Python reuses number and text objects isn't guaranteed; `is` with a literal also gives a SyntaxWarning."),
        mistake("not a is b", '''
            print(not a is b)
        ''', '''
            print(a is not b)
        ''', "Both work, but `is not` is the clear, recommended form."),
    ],
    best=[
        "Use `is` / `is not` for `None`.",
        "Use `==` for numbers, text and list contents.",
        "Copy a list with `list()` before changing it, if the original must stay.",
        "Remember `b = a` gives one object two names.",
        "Use `id()` or `is` when debugging surprising changes.",
    ],
    summary=[
        "`is` asks whether two names refer to the same object; `==` asks whether values are equal.",
        "`a is b` means `id(a) == id(b)`.",
        "Assignment shares objects; changes to a shared list show through every name.",
        "`list(a)` makes a separate copy.",
        "Use `is` with `None`, not with numbers or text.",
    ],
    quiz=[
        choice("What does `a is b` check?", ["Whether a and b refer to the same object", "Whether a and b have equal values", "Whether a and b have the same type", "Whether a contains b"], 0,
               "is checks identity: one object, two names.",
               whys={1: "That's ==.", 2: "That's type(a) is type(b).", 3: "That's in."}, topic="is versus =="),
        output('''
            a = [1]
            b = a
            print(a is b)
        ''', ["True", "False", "[1]"], 0, "b = a makes b another name for the same list.",
            whys={1: "Assignment doesn't copy.", 2: "is gives a boolean."}, topic="Names and objects"),
        output('''
            a = [1]
            b = [1]
            print(a == b, a is b)
        ''', ["True False", "True True", "False False"], 0, "Equal items, but two separate lists.",
            whys={1: "Two list literals make two objects.", 2: "The items are equal, so == is True."}, topic="is versus =="),
        output('''
            a = [1]
            b = a
            b += [2]
            print(a)
        ''', ["[1, 2]", "[1]", "[2]"], 0, "+= changes the shared list, so a sees it.",
            whys={1: "a and b are the same list.", 2: "+= adds to the list."}, topic="Shared changes"),
        output('''
            print(None is None, type(3) is int)
        ''', ["True True", "True False", "False True"], 0, "There is only one None; 3's exact type is int.",
            whys={1: "type(3) is exactly int.", 2: "None is always the same object."}, topic="When to use is"),
        error('''
            reply = None
            print(reply isnot None)
        ''', 1, "The operator is two words: is not.", raises="SyntaxError", topic="When to use is"),
        blanks("Complete the code so it prints `False`.", '''
            reply = None
            print(reply ___ None)
        ''', ["is not", "is", "==", ">="], ["is not"], "reply is None, so `is not None` is False.", expect="False", topic="When to use is"),
        match([["is", "Same object"], ["==", "Equal values"], ["is not", "Different objects"], ["id()", "An object's identity number"]],
              prompt="Match each operator or function to what it checks or gives.", topic="is versus =="),
        arrange("Arrange the lines so the program prints `True`.", ["a = [1, 2]", "b = a", "print(a is b)"],
                "Make the list, share it, then check identity.", expect="True", topic="Names and objects"),
        write("Make `a = [1, 2]` and `b = [1, 2]`, then print whether a is b.", "False", '''
            a = [1, 2]
            b = [1, 2]
            print(a is b)
        ''', "print(a is b)", topic="is versus =="),
    ],
    tasks=[
        task("easy", "Same object", "With `a = [10, 20]` and `b = a`, print `a is b` and `a == b`:\n\n```\nTrue True\n```",
             requirements=["Use `is` and `==`."], constraints=IDT, starter="a = [10, 20]\nb = a\n",
             solution='a = [10, 20]\nb = a\nprint(a is b, a == b)', out="True True", hints=["a is b", "a == b"]),
        task("easy", "Twins", "With `a = [10, 20]` and `c = [10, 20]`, print `a is c` and `a == c`:\n\n```\nFalse True\n```",
             requirements=["Use `is` and `==`."], constraints=IDT, starter="a = [10, 20]\nc = [10, 20]\n",
             solution='a = [10, 20]\nc = [10, 20]\nprint(a is c, a == c)', out="False True", hints=["Two lists, equal items.", "is checks the object."]),
        task("easy", "Testing None", "Set `value = None` and print `value is None`. Then set `value = 0` and print `value is None` and `value is not None`:\n\n```\nTrue\nFalse True\n```",
             requirements=["Use `is None` and `is not None`."], constraints=IDT, starter="",
             solution='value = None\nprint(value is None)\nvalue = 0\nprint(value is None, value is not None)', out="True\nFalse True",
             tests=[T("uses is not", "'is not None' in _SOURCE", True, hidden=True)], hints=["0 is a value, not None.", "value is not None"]),
        task("easy", "Exact types", "With `x = 7` and `y = True`, print `type(x) is int`, `type(y) is int` and `type(y) is bool`:\n\n```\nTrue False True\n```",
             requirements=["Use `type(...) is ...`."], constraints=IDT, starter="x = 7\ny = True\n",
             solution='x = 7\ny = True\nprint(type(x) is int, type(y) is int, type(y) is bool)', out="True False True", hints=["type(y) is bool, not int.", "type(x) is int"]),
        task("easy", "Same id", "With `a = [1]`, `b = a` and `c = [1]`, print whether `a` and `b` have the same `id()`, then `a` and `c`:\n\n```\nTrue False\n```",
             requirements=["Use `id()`."], constraints=IDT, starter="a = [1]\nb = a\nc = [1]\n",
             solution='a = [1]\nb = a\nc = [1]\nprint(id(a) == id(b), id(a) == id(c))', out="True False", tests=[T("uses id", "_calls('id')", 4, hidden=True)], hints=["id(a) == id(b)", "c is a different list."]),
        task("intermediate", "Shared shopping list", "With `basket = [\"tea\"]` and `other = basket`, add `\"milk\"` through `other` with `+=`. Print both names and whether they're the same list:\n\n```\n['tea', 'milk']\n['tea', 'milk']\nSame list: True\n```",
             requirements=["Change the list through `other`."], constraints=IDT, starter='basket = ["tea"]\nother = basket\n',
             solution='basket = ["tea"]\nother = basket\nother += ["milk"]\nprint(basket)\nprint(other)\nprint("Same list:", basket is other)', out="['tea', 'milk']\n['tea', 'milk']\nSame list: True",
             tests=[T("changes through other", "'other +=' in _SOURCE", True, hidden=True)], hints=["other += [\"milk\"]", "basket is other"]),
        task("intermediate", "A real copy", "With `basket = [\"tea\"]`, make a copy with `list()`, add `\"jam\"` to the copy, and print both and whether they're the same list:\n\n```\n['tea'] ['tea', 'jam'] False\n```",
             requirements=["Copy with `list()`."], constraints=IDT, starter='basket = ["tea"]\n',
             solution='basket = ["tea"]\ncopy = list(basket)\ncopy += ["jam"]\nprint(basket, copy, basket is copy)', out="['tea'] ['tea', 'jam'] False", tests=[T("uses list()", "_calls('list')", 1, hidden=True)],
             hints=["copy = list(basket)", "copy += [\"jam\"]"]),
        task("intermediate", "Optional middle name", "Ask for a middle name; an empty answer means none, stored as `None`. Print whether there is one and the stored value:\n\n```\nMiddle name: Rose\nHas middle name: True\nStored: Rose\n```",
             requirements=["Store an empty answer as `None` with `or None`.", "Use `is not None`."], constraints=IDT + INP, starter="", stdin="Rose\n",
             solution='middle = input("Middle name: ") or None\nprint("Has middle name:", middle is not None)\nprint("Stored:", middle)', out="Middle name: Rose\nHas middle name: True\nStored: Rose",
             tests=[T("works with no middle name", "run_program('\\n')", "Middle name: \nHas middle name: False\nStored: None", hidden=True)], hints=["input(...) or None", "middle is not None"]),
        task("intermediate", "Equal but different types", "Ask for a whole number and a decimal. Print whether they're equal and whether their types are the same object (`type(a) is type(b)`):\n\n```\nWhole: 3\nDecimal: 3.0\nEqual: True\nSame type: False\n```",
             requirements=["Cast with `int()` and `float()`.", "Compare types with `is`."], constraints=IDT + INP, starter="", stdin="3\n3.0\n",
             solution='a = int(input("Whole: "))\nb = float(input("Decimal: "))\nprint("Equal:", a == b)\nprint("Same type:", type(a) is type(b))', out="Whole: 3\nDecimal: 3.0\nEqual: True\nSame type: False", sample_lines=2,
             tests=[T("works for 2 and 2.5", "run_program('2\\n2.5\\n')", "Whole: 2\nDecimal: 2.5\nEqual: False\nSame type: False", hidden=True)], hints=["a == b", "type(a) is type(b)"]),
        task("intermediate", "Rebinding", "With `a = [1, 2]` and `b = a`, give `a` a brand-new list `[3, 4]` with `=`. Print both and whether they're the same:\n\n```\n[3, 4] [1, 2] False\n```",
             requirements=["Rebind `a` with `=`."], constraints=IDT, starter="a = [1, 2]\nb = a\n",
             solution='a = [1, 2]\nb = a\na = [3, 4]\nprint(a, b, a is b)', out="[3, 4] [1, 2] False", hints=["a = [3, 4] makes a new list.", "b still refers to the old one."]),
        task("advanced", "Copy or share?", "With `original = [1, 2, 3]`, make `shared = original` and `copied = list(original)`. Add `[4]` to `shared` and `[5]` to `copied` with `+=`. Print all three and the two identity checks:\n\n```\n[1, 2, 3, 4]\n[1, 2, 3, 4]\n[1, 2, 3, 5]\nshared is original: True\ncopied is original: False\n```",
             requirements=["Use `+=` on both."], constraints=IDT, starter="original = [1, 2, 3]\n",
             solution='original = [1, 2, 3]\nshared = original\ncopied = list(original)\nshared += [4]\ncopied += [5]\nprint(original)\nprint(shared)\nprint(copied)\nprint("shared is original:", shared is original)\nprint("copied is original:", copied is original)',
             out="[1, 2, 3, 4]\n[1, 2, 3, 4]\n[1, 2, 3, 5]\nshared is original: True\ncopied is original: False", hints=["shared += [4] changes original too.", "copied is separate."]),
        task("advanced", "+ versus += on lists", "With `a = [1]` and `b = a`, do `b = b + [2]` and print `a, b, a is b`. Then with `c = a`, do `c += [3]` and print `a, c, a is c`:\n\n```\n[1] [1, 2] False\n[1, 3] [1, 3] True\n```",
             requirements=["Use `b = b + [2]` and `c += [3]`."], constraints=IDT, starter="a = [1]\nb = a\n",
             solution='a = [1]\nb = a\nb = b + [2]\nprint(a, b, a is b)\nc = a\nc += [3]\nprint(a, c, a is c)', out="[1] [1, 2] False\n[1, 3] [1, 3] True",
             hints=["b + [2] builds a new list, then b is rebound to it.", "c += [3] changes the list in place."]),
        task("advanced", "Optional time limit", "Ask for a time limit in seconds; empty means no limit (`None`). Print the stored value, whether there's no limit, and whether there's a positive limit, guarding `int()` with short-circuit `is not None and ...`:\n\n```\nTime limit: 30\nStored: 30\nNo limit: False\nPositive limit: True\n```",
             requirements=["Use `or None`.", "Guard the `int()` call."], constraints=IDT + INP, starter="", stdin="30\n",
             solution='limit = input("Time limit: ") or None\nprint("Stored:", limit)\nprint("No limit:", limit is None)\nprint("Positive limit:", limit is not None and int(limit) > 0)', out="Time limit: 30\nStored: 30\nNo limit: False\nPositive limit: True",
             tests=[T("works with no limit", "run_program('\\n')", "Time limit: \nStored: None\nNo limit: True\nPositive limit: False", hidden=True), T("works for 0", "run_program('0\\n')", "Time limit: 0\nStored: 0\nNo limit: False\nPositive limit: False", hidden=True)],
             hints=["limit is not None and int(limit) > 0", "int(None) would crash, so the check comes first."]),
        task("debugging", "Fix: is for equal contents", "This says two lists with the same items aren't the same, because it checks identity. Fix it to compare contents:\n\n```\nSame contents: True\n```",
             requirements=["Keep both lists."], constraints=IDT, starter='a = [1, 2]\nb = [1, 2]\nprint("Same contents:", a is b)\n',
             solution='a = [1, 2]\nb = [1, 2]\nprint("Same contents:", a == b)', out="Same contents: True", hints=["is checks the object.", "== checks the items."]),
        task("debugging", "Fix: == None", "This works, but tests for `None` the wrong way. Change it to the recommended form:\n\n```\nNo answer: True\n```",
             requirements=["Use `is None`."], constraints=IDT, starter='answer = None\nprint("No answer:", answer == None)\n',
             solution='answer = None\nprint("No answer:", answer is None)', out="No answer: True",
             tests=[T("uses is None", "'is None' in _SOURCE and '== None' not in _SOURCE", True, hidden=True)], hints=["There's only one None.", "answer is None"]),
        task("real-world", "Team template", "A coach keeps a starter list `starter = [\"Ana\", \"Bo\"]`. Team A gets a copy with `list()`; team B uses the starter list directly (`team_b = starter`). Ask for a new player and add them to team B with `+=`. Print everything:\n\n```\nNew player: Cy\nStarter: ['Ana', 'Bo', 'Cy']\nTeam A: ['Ana', 'Bo']\nTeam B: ['Ana', 'Bo', 'Cy']\nTeam B shares the starter list: True\n```",
             requirements=["Copy for team A, share for team B."], constraints=IDT + INP, starter='starter = ["Ana", "Bo"]\n', stdin="Cy\n",
             solution='starter = ["Ana", "Bo"]\nteam_a = list(starter)\nteam_b = starter\nteam_b += [input("New player: ")]\nprint("Starter:", starter)\nprint("Team A:", team_a)\nprint("Team B:", team_b)\nprint("Team B shares the starter list:", team_b is starter)',
             out="New player: Cy\nStarter: ['Ana', 'Bo', 'Cy']\nTeam A: ['Ana', 'Bo']\nTeam B: ['Ana', 'Bo', 'Cy']\nTeam B shares the starter list: True",
             tests=[T("works for Dee", "run_program('Dee\\n')", "New player: Dee\nStarter: ['Ana', 'Bo', 'Dee']\nTeam A: ['Ana', 'Bo']\nTeam B: ['Ana', 'Bo', 'Dee']\nTeam B shares the starter list: True", hidden=True)],
             hints=["team_a = list(starter)", "team_b += [input(\"New player: \")]"]),
    ],
    challenge=challenge("Easy", "Identity detective",
        "With `a = [1, 2]`, `b = a`, `c = [1, 2]` and `d = list(c)`, print for the pairs (a, b), (a, c) and (c, d) whether they're equal and whether they're identical. Then add `[3]` to `b` with `+=` and print `a`:\n\n```\na, b: True True\na, c: True False\nc, d: True False\n[1, 2, 3]\n```",
        requirements=["Use `==` and `is`."], constraints=IDT, starter="a = [1, 2]\nb = a\nc = [1, 2]\nd = list(c)\n",
        solution='a = [1, 2]\nb = a\nc = [1, 2]\nd = list(c)\nprint("a, b:", a == b, a is b)\nprint("a, c:", a == c, a is c)\nprint("c, d:", c == d, c is d)\nb += [3]\nprint(a)',
        out="a, b: True True\na, c: True False\nc, d: True False\n[1, 2, 3]",
        tests=[T("uses is", "_SOURCE.count(' is ')", 3, hidden=True)], hints=["print(\"a, b:\", a == b, a is b)", "b and a share a list."]),
)

L6 = lesson(
    title="Membership operators",
    minutes=40,
    objectives=[
        "Use `in` and `not in` to check whether a value is inside another.",
        "Search text for characters and substrings.",
        "Check whether an item is in a list.",
        "Make searches case-insensitive with `.lower()`.",
        "Know which values can be searched and which raise `TypeError`.",
    ],
    intro=P("""
        Is "milk" on the shopping list? Does the email address contain "@"? Is the username one of the reserved names? Is this letter a vowel?

        These are all **membership** questions: is this value inside that collection? Python answers them with two short operators, `in` and `not in`.
    """),
    definition=P("""
        The **membership operators** check whether a value is found inside a **container** (a value that holds other values, such as a string or a list):

        - `x in y` is `True` if x is found in y.
        - `x not in y` is `True` if x is **not** found in y.

        For **strings**, `in` looks for a **substring**: `"py" in "python"` is `True`. For **lists**, `in` looks for a whole **item**: `"pear" in ["apple", "pear"]` is `True`.
    """),
    why=P("""
        - **Validation.** Does an email contain "@"? Is an answer one of the allowed choices?
        - **Search.** Finding a word in a message, a name in a guest list.
        - **Filtering.** Blocking reserved usernames or banned words.
        - **Readable code.** `answer in ["yes", "y"]` is clearer than a chain of `==` and `or`.
    """),
    how=P("""
        Python checks each piece of the container in turn, comparing with `==`, and stops at the first match.

        - In a **string**, `x` must be a string, and Python looks for it anywhere as a run of characters. The empty string `""` is in every string.
        - In a **list**, Python compares `x` with each whole item. `"app" in ["apple"]` is `False`: no item equals `"app"`.
        - Matching is **exact**, so it's case-sensitive: `"Py" in "python"` is `False`. Lower-case both sides with `.lower()` to ignore case.
        - Numbers aren't containers: `5 in 12345` raises `TypeError: argument of type 'int' is not iterable`. Search the digits as text instead: `"5" in str(12345)`.

        `in` also works on tuples, sets, dictionaries (it checks keys) and ranges, which you'll meet in Modules 7 and 8.
    """),
    syntax=dict(
        code=D('''
            print("py" in "python")              # True: substring
            print("Py" in "python")              # False: case matters
            print("z" not in "python")           # True

            fruits = ["apple", "pear"]
            print("pear" in fruits)              # True: whole item
            print("app" in fruits)               # False: not a whole item

            text = "Hello World"
            print("world" in text.lower())       # True: ignore case
            print("5" in str(2026))              # False: digits as text
        '''),
        notes=[
            "`in` gives `True` or `False`.",
            "Write `x not in y`, not `not x in y`.",
            "Text searches find substrings; list searches find whole items.",
            "Use `.lower()` on both sides to ignore case.",
        ],
    ),
    explanation=[
        dict(heading="in and not in", body=P("""
            `x in y` asks "can I find x in y?" and `x not in y` asks the opposite. They're comparisons, so they combine with `and`, `or` and `not`:

            ```
            "@" in email and " " not in email
            ```
        """)),
        dict(heading="Searching text", body=P("""
            For strings, `in` finds substrings: any run of characters in the right order.

            ```
            "cat" in "concatenate"   # True
            "nate" in "concatenate"  # True
            "tac" in "concatenate"   # False
            ```

            A single character is a substring too, so `ch in "aeiou"` checks for a vowel (but note `"ae" in "aeiou"` is also True).
        """)),
        dict(heading="Searching a list", body=P("""
            For lists, `in` compares with each item using `==`:

            ```
            menu = ["tea", "coffee"]
            "tea" in menu     # True
            "te" in menu      # False: no item equals "te"
            3 in [1, 2, 3]    # True
            "3" in [1, 2, 3]  # False: text is never equal to a number
            ```
        """)),
        dict(heading="Ignoring case and spaces", body=P("""
            `in` is exact. To find a word whatever its capitals, lower-case the text first: `"spam" in message.lower()`. To ignore spaces around a typed answer, use `.strip()`: `answer.strip().lower() in ["yes", "y"]`.

            You'll learn many more string methods in Module 5.
        """)),
        dict(heading="What can be searched", body=P("""
            The right-hand side must be a container. Strings, lists, tuples, sets, dictionaries and ranges all work. Numbers, booleans and `None` don't: `3 in 123` raises `TypeError`.

            For text, the left side must be text too: `5 in "12345"` raises `TypeError: 'in <string>' requires string as left operand, not int`.
        """)),
    ],
    examples=[
        example("Searching text", '''
            print("py" in "python")
            print("Py" in "python")
        ''', "True\nFalse", [
            "\"py\" appears at the start.",
            "Capital P doesn't match: in is case-sensitive.",
        ]),
        example("In a list", '''
            fruits = ["apple", "pear"]
            print("pear" in fruits, "grape" not in fruits)
        ''', "True True", [
            "A list of two strings.",
            "pear is an item; grape isn't, so not in is True.",
        ]),
        example("Whole items only", '''
            print("app" in ["apple"])
            print("app" in "apple")
        ''', "False\nTrue", [
            "No item in the list equals \"app\".",
            "In a string, \"app\" is a substring.",
        ]),
        example("Ignoring case", '''
            text = "Hello World"
            print("world" in text)
            print("world" in text.lower())
        ''', "False\nTrue", [
            "Mixed case.",
            "\"world\" doesn't match \"World\".",
            "lower() gives \"hello world\", which contains it.",
        ]),
        example("Is it a vowel?", '''
            ch = input("Letter: ")
            print("Vowel:", ch in "aeiou")
        ''', "Letter: e\nVowel: True", [
            "Read one letter.",
            "Look for it in the string of vowels.",
        ], stdin="e\n", note="Try a consonant, or a capital E, in the Typed input box."),
    ],
    applications=[
        dict(title="Input checks", body="Accepting \"y\", \"yes\" or \"sure\" as agreement with `answer in [...]`."),
        dict(title="Content filters", body="Chat apps and email filters look for banned words with `in`."),
        dict(title="Access lists", body="Checking whether a username is on an allowed or reserved list."),
        dict(title="Data cleaning", body="Spotting values that contain unwanted characters, like spaces in an ID."),
    ],
    comparison=dict(
        title="in with strings and lists",
        intro="The same operator, two kinds of search.",
        columns=["Expression", "Result", "Why"],
        rows=[
            ["`\"an\" in \"banana\"`", "True", "Substring of the text"],
            ["`\"an\" in [\"banana\"]`", "False", "No item equals \"an\""],
            ["`\"banana\" in [\"banana\"]`", "True", "A whole item matches"],
            ["`\"\" in \"abc\"`", "True", "The empty string is in every string"],
            ["`5 in 12345`", "TypeError", "An int isn't a container"],
        ],
    ),
    mistakes=[
        mistake("Searching inside a number", '''
            year = 2026
            print(0 in year)
        ''', '''
            year = 2026
            print("0" in str(year))
        ''', "Numbers aren't containers: TypeError. Search the text form."),
        mistake("Forgetting case", '''
            print("python" in "I love Python")   # False
        ''', '''
            print("python" in "I love Python".lower())   # True
        ''', "`in` is exact. Lower-case the text to ignore case."),
        mistake("Expecting partial matches in a list", '''
            print("app" in ["apple", "pear"])   # False
        ''', '''
            print("app" in "apple")   # True
        ''', "List membership compares whole items."),
        mistake("not x in y", '''
            print(not "a" in word)
        ''', '''
            print("a" not in word)
        ''', "Both work, but `not in` reads naturally and is the recommended form."),
    ],
    best=[
        "Use `in` with a list instead of long `==` / `or` chains.",
        "Use `not in` rather than `not ... in`.",
        "Lower-case and strip text before searching when case and spaces don't matter.",
        "Convert numbers to text before searching their digits.",
        "Remember the empty string is always found.",
    ],
    summary=[
        "`in` and `not in` check whether a value is inside a container.",
        "In strings they find substrings; in lists they find whole items.",
        "Matching is exact and case-sensitive.",
        "Numbers aren't containers: searching them raises TypeError.",
        "`in` returns `True` or `False`, so it combines with `and`/`or`/`not`.",
    ],
    quiz=[
        choice("What does `x not in y` check?", ["That x is not found in y", "That x is not equal to y", "That x and y are different objects", "That y is empty"], 0,
               "not in is the opposite of in.",
               whys={1: "That's !=.", 2: "That's is not.", 3: "Emptiness isn't what not in checks."}, topic="in and not in"),
        output('''
            print("cat" in "concatenate")
        ''', ["True", "False", "An error"], 0, "\"cat\" appears inside \"concatenate\".",
            whys={1: "in finds substrings anywhere.", 2: "Searching a string for a string is fine."}, topic="Searching text"),
        output('''
            print(3 in [1, 2, 3], "3" in [1, 2, 3])
        ''', ["True False", "True True", "False False"], 0, "3 is an item; the text \"3\" isn't equal to any item.",
            whys={1: "Text is never equal to a number.", 2: "3 is in the list."}, topic="Searching a list"),
        output('''
            print("" in "abc")
        ''', ["True", "False", "An error"], 0, "The empty string is found in every string.",
            whys={1: "An empty substring is always there.", 2: "This is allowed."}, topic="Searching text"),
        output('''
            print("a" not in "Apple")
        ''', ["True", "False", "An error"], 0, "\"Apple\" has a capital A but no lower-case a.",
            whys={1: "in is case-sensitive.", 2: "not in works on strings."}, topic="Ignoring case and spaces"),
        error('''
            number = 12345
            print(5 in number)
        ''', 1, "An int isn't a container, so in can't search it.", raises="TypeError", topic="What can be searched"),
        blanks("Complete the code so it prints `True`.", '''
            print("z" ___ "pizza")
        ''', ["in", "not in", "is", "=="], ["in"], "\"z\" appears in \"pizza\".", expect="True", topic="Searching text"),
        match([["in", "Found inside"], ["not in", "Not found inside"], ['"ab" in "cab"', "True"], ['"x" in []', "False"]],
              prompt="Match each item to its meaning or result.", topic="in and not in"),
        arrange("Arrange the lines so the program prints `True`.", ['colours = ["red", "blue"]', 'found = "blue" in colours', "print(found)"],
                "Make the list, search it, then print.", expect="True", topic="Searching a list"),
        write("Print whether `\"@\"` is in `\"ana@example.com\"`.", "True", '''
            print("@" in "ana@example.com")
        ''', "print(\"@\" in \"ana@example.com\")", topic="Searching text"),
    ],
    tasks=[
        task("easy", "Find the word", "With `sentence = \"Python is fun\"`, print whether it contains `\"fun\"`, `\"Fun\"` and `\"is\"`:\n\n```\nTrue False True\n```",
             requirements=["Three `in` checks."], constraints=MEM, starter='sentence = "Python is fun"\n',
             solution='sentence = "Python is fun"\nprint("fun" in sentence, "Fun" in sentence, "is" in sentence)', out="True False True", hints=["\"fun\" in sentence", "Case matters."]),
        task("easy", "Guest list", "With `guests = [\"Ana\", \"Bo\", \"Cy\"]`, print whether `\"Bo\"` is in it and whether `\"Dee\"` is not in it:\n\n```\nTrue True\n```",
             requirements=["Use `in` and `not in`."], constraints=MEM, starter='guests = ["Ana", "Bo", "Cy"]\n',
             solution='guests = ["Ana", "Bo", "Cy"]\nprint("Bo" in guests, "Dee" not in guests)', out="True True", tests=[T("uses not in", "' not in ' in _SOURCE", True, hidden=True)], hints=["\"Bo\" in guests", "\"Dee\" not in guests"]),
        task("easy", "Pieces versus items", "Print whether `\"an\"` is in the string `\"banana\"` and whether it's in the list `[\"banana\"]`:\n\n```\nTrue False\n```",
             requirements=["Two checks."], constraints=MEM, starter="",
             solution='print("an" in "banana", "an" in ["banana"])', out="True False", hints=["Strings find substrings.", "Lists compare whole items."]),
        task("easy", "Code characters", "With `code = \"A7X\"`, print whether it contains `\"7\"` and whether it contains `\"x\"`:\n\n```\nTrue False\n```",
             requirements=["Two checks."], constraints=MEM, starter='code = "A7X"\n',
             solution='code = "A7X"\nprint("7" in code, "x" in code)', out="True False", hints=["\"7\" in code", "Lower-case x isn't there."]),
        task("easy", "Empty search", "Print whether `\"\"` is in `\"abc\"` and whether `\"\"` is in `\"\"`:\n\n```\nTrue True\n```",
             requirements=["Two checks."], constraints=MEM, starter="",
             solution='print("" in "abc", "" in "")', out="True True", hints=["The empty string is in every string.", "Even in another empty string."]),
        task("intermediate", "Vowel?", "Ask for a lower-case letter and print whether it's a vowel:\n\n```\nLetter: e\nVowel: True\n```",
             requirements=["Use `in` with `\"aeiou\"`."], constraints=MEM + INP, starter="", stdin="e\n",
             solution='ch = input("Letter: ")\nprint("Vowel:", ch in "aeiou")', out="Letter: e\nVowel: True",
             tests=[T("works for x", "run_program('x\\n')", "Letter: x\nVowel: False", hidden=True), T("works for u", "run_program('u\\n')", "Letter: u\nVowel: True", hidden=True)], hints=["ch in \"aeiou\"", "A string of vowels works as the container."]),
        task("intermediate", "Email check", "Ask for an email address. It looks valid if it contains `@` and `.` and no spaces:\n\n```\nEmail: ana@example.com\nLooks valid: True\n```",
             requirements=["Use `in`, `not in` and `and`."], constraints=MEM + INP, starter="", stdin="ana@example.com\n",
             solution='email = input("Email: ")\nprint("Looks valid:", "@" in email and "." in email and " " not in email)', out="Email: ana@example.com\nLooks valid: True",
             tests=[T("no @", "run_program('ana.example.com\\n')", "Email: ana.example.com\nLooks valid: False", hidden=True), T("has a space", "run_program('ana @example.com\\n')", "Email: ana @example.com\nLooks valid: False", hidden=True)],
             hints=["\"@\" in email", "\" \" not in email"]),
        task("intermediate", "Spam word", "Ask for a message and print whether it contains `spam` in any capitals:\n\n```\nMessage: Buy SPAM now\nContains spam: True\n```",
             requirements=["Use `.lower()`."], constraints=MEM + INP, starter="", stdin="Buy SPAM now\n",
             solution='message = input("Message: ")\nprint("Contains spam:", "spam" in message.lower())', out="Message: Buy SPAM now\nContains spam: True",
             tests=[T("works for hello", "run_program('hello\\n')", "Message: hello\nContains spam: False", hidden=True)], hints=["message.lower()", "\"spam\" in ..."]),
        task("intermediate", "On the menu", "With `MENU = [\"tea\", \"coffee\", \"juice\"]`, ask for an order and print whether it's on the menu (exact match):\n\n```\nOrder: coffee\nOn the menu: True\n```",
             requirements=["Use `in` with the list."], constraints=MEM + INP, starter='MENU = ["tea", "coffee", "juice"]\n', stdin="coffee\n",
             solution='MENU = ["tea", "coffee", "juice"]\norder = input("Order: ")\nprint("On the menu:", order in MENU)', out="Order: coffee\nOn the menu: True",
             tests=[T("works for cake", "run_program('cake\\n')", "Order: cake\nOn the menu: False", hidden=True), T("exact match only", "run_program('Tea\\n')", "Order: Tea\nOn the menu: False", hidden=True)], hints=["order in MENU", "Matching is exact."]),
        task("intermediate", "Reserved names", "With `RESERVED = [\"admin\", \"root\", \"system\"]`, ask for a username and print whether it's allowed, ignoring case:\n\n```\nUsername: Admin\nAllowed: False\n```",
             requirements=["Use `not in` and `.lower()`."], constraints=MEM + INP, starter='RESERVED = ["admin", "root", "system"]\n', stdin="Admin\n",
             solution='RESERVED = ["admin", "root", "system"]\nname = input("Username: ")\nprint("Allowed:", name.lower() not in RESERVED)', out="Username: Admin\nAllowed: False",
             tests=[T("works for ana", "run_program('ana\\n')", "Username: ana\nAllowed: True", hidden=True), T("works for ROOT", "run_program('ROOT\\n')", "Username: ROOT\nAllowed: False", hidden=True)],
             hints=["name.lower()", "... not in RESERVED"]),
        task("advanced", "Many ways to say yes", "With `YES = [\"yes\", \"y\", \"yeah\", \"sure\"]`, ask `Do you agree? ` and print whether the answer means yes, ignoring case and surrounding spaces:\n\n```\nDo you agree? Y\nAgreed: True\n```",
             requirements=["Use `.strip()`, `.lower()` and `in`."], constraints=MEM + INP, starter='YES = ["yes", "y", "yeah", "sure"]\n', stdin="Y\n",
             solution='YES = ["yes", "y", "yeah", "sure"]\nanswer = input("Do you agree? ")\nprint("Agreed:", answer.strip().lower() in YES)', out="Do you agree? Y\nAgreed: True",
             tests=[T("works for nope", "run_program('nope\\n')", "Do you agree? nope\nAgreed: False", hidden=True), T("works with spaces", "run_program('  Sure \\n')", "Do you agree?   Sure \nAgreed: True", hidden=True)],
             hints=["answer.strip().lower()", "... in YES"]),
        task("advanced", "Chess square", "A chess square is a letter `a`-`h` followed by a digit `1`-`8`, like `e4`. Ask for one and print whether it's valid. Check the length first so short answers don't crash (and remember `\"\"` is in every string):\n\n```\nSquare: e4\nValid: True\n```",
             requirements=["Use `len()`, `in` and `and`."], constraints=MEM + INP, starter="", stdin="e4\n",
             solution='square = input("Square: ")\nprint("Valid:", len(square) == 2 and square[0] in "abcdefgh" and square[1] in "12345678")', out="Square: e4\nValid: True",
             tests=[T("works for z9", "run_program('z9\\n')", "Square: z9\nValid: False", hidden=True), T("works for e", "run_program('e\\n')", "Square: e\nValid: False", hidden=True),
                    T("works for e44", "run_program('e44\\n')", "Square: e44\nValid: False", hidden=True), T("works for h8", "run_program('h8\\n')", "Square: h8\nValid: True", hidden=True)],
             hints=["len(square) == 2 and ...", "square[0] in \"abcdefgh\""]),
        task("advanced", "Hidden word", "Ask for a sentence and a word. Print whether the word is hidden in the sentence once spaces are removed (`.replace(\" \", \"\")`) and case is ignored:\n\n```\nSentence: I love Python\nWord: ePy\nHidden: True\n```",
             requirements=["Use `.replace()`, `.lower()` and `in`."], constraints=MEM + INP + ["`.replace(old, new)` swaps every `old` for `new`."], starter="", stdin="I love Python\nePy\n",
             solution='sentence = input("Sentence: ")\nword = input("Word: ")\nprint("Hidden:", word.lower() in sentence.replace(" ", "").lower())', out="Sentence: I love Python\nWord: ePy\nHidden: True", sample_lines=2,
             tests=[T("works for big rat", "run_program('big rat\\ngrat\\n')", "Sentence: big rat\nWord: grat\nHidden: True", hidden=True), T("works for cat", "run_program('big rat\\ncat\\n')", "Sentence: big rat\nWord: cat\nHidden: False", hidden=True)],
             hints=["sentence.replace(\" \", \"\")", "Lower-case both."]),
        task("debugging", "Fix: searching a number", "This crashes with `TypeError`. Fix it so it checks the digits:\n\n```\nHas a 0: True\n```",
             requirements=["Keep `number = 2026`."], constraints=MEM, starter='number = 2026\nprint("Has a 0:", 0 in number)\n',
             solution='number = 2026\nprint("Has a 0:", "0" in str(number))', out="Has a 0: True", hints=["An int isn't a container.", "\"0\" in str(number)"]),
        task("debugging", "Fix: wrong case", "This says `Red` isn't a known colour. Fix it so case doesn't matter:\n\n```\nKnown: True\n```",
             requirements=["Keep the list and `choice`."], constraints=MEM, starter='colours = ["red", "green"]\nchoice = "Red"\nprint("Known:", choice in colours)\n',
             solution='colours = ["red", "green"]\nchoice = "Red"\nprint("Known:", choice.lower() in colours)', out="Known: True", tests=[T("uses lower", "_calls('lower')", 1, hidden=True)], hints=["in is exact.", "choice.lower()"]),
        task("real-world", "Allergy check", "With `ALLERGENS = [\"nuts\", \"milk\", \"egg\"]`, ask for three ingredients and print whether any is an allergen (ignore case and spaces):\n\n```\nIngredient 1: flour\nIngredient 2: Milk\nIngredient 3: sugar\nContains an allergen: True\n```",
             requirements=["Use `in`, `or`, `.strip()` and `.lower()`."], constraints=MEM + INP, starter='ALLERGENS = ["nuts", "milk", "egg"]\n', stdin="flour\nMilk\nsugar\n",
             solution='ALLERGENS = ["nuts", "milk", "egg"]\na = input("Ingredient 1: ").strip().lower()\nb = input("Ingredient 2: ").strip().lower()\nc = input("Ingredient 3: ").strip().lower()\nprint("Contains an allergen:", a in ALLERGENS or b in ALLERGENS or c in ALLERGENS)',
             out="Ingredient 1: flour\nIngredient 2: Milk\nIngredient 3: sugar\nContains an allergen: True", sample_lines=2,
             tests=[T("works for no allergens", "run_program('flour\\nsugar\\nwater\\n')", "Ingredient 1: flour\nIngredient 2: sugar\nIngredient 3: water\nContains an allergen: False", hidden=True),
                    T("works for Egg", "run_program(' Egg\\nwater\\nsalt\\n')", "Ingredient 1:  Egg\nIngredient 2: water\nIngredient 3: salt\nContains an allergen: True", hidden=True)],
             hints=["input(...).strip().lower()", "a in ALLERGENS or ..."]),
    ],
    challenge=challenge("Intermediate", "Spam score",
        "Ask for a message. Its spam score is how many of the words `free`, `winner` and `prize` it contains (any capitals): add the three `in` checks. Print the score and whether it's spam (score 2 or more):\n\n```\nMessage: You are a WINNER of a free prize\nSpam score: 3\nSpam: True\n```",
        requirements=["Add three `in` checks.", "Lower-case once and reuse it."], constraints=MEM + INP, starter="", stdin="You are a WINNER of a free prize\n",
        solution='message = input("Message: ").lower()\nscore = ("free" in message) + ("winner" in message) + ("prize" in message)\nprint("Spam score:", score)\nprint("Spam:", score >= 2)',
        out="Message: You are a WINNER of a free prize\nSpam score: 3\nSpam: True",
        tests=[T("works for one word", "run_program('Free coffee on Friday\\n')", "Message: Free coffee on Friday\nSpam score: 1\nSpam: False", hidden=True),
               T("works for none", "run_program('hello\\n')", "Message: hello\nSpam score: 0\nSpam: False", hidden=True)],
        hints=["(\"free\" in message) is True or False.", "True adds as 1."]),
)

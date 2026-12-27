"""Module 08, lessons 3-4: Sets and Dictionaries."""
from lib import *

SET = ["Use what you know so far plus sets.",
       "Sets have no fixed order: print `sorted(...)` when the order matters.",
       "Spelling, spaces and capital letters in the output must match exactly."]
DCT = ["Use what you know so far plus dictionaries.",
       "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]
HAS_SET = "_has('Set') or _calls('set') >= 1"
HAS_DICT = "_has('Dict') or _calls('dict') >= 1"

L3 = lesson(
    title="Sets",
    minutes=40,
    objectives=[
        "Create sets with braces and `set()`.",
        "Use a set to remove duplicates.",
        "Test membership quickly with `in`.",
        "Combine sets with union, intersection and difference.",
        "Add and remove items with `add()`, `remove()` and `discard()`.",
    ],
    intro=P("""
        How many **different** words are in a book? Which students are in both the chess club and the football team? Which tags has this post got that that one hasn't?

        These questions are about **membership**, not order. Python's **set** is built for them.
    """),
    definition=P("""
        A **set** is an unordered collection of **unique** items, written in curly braces:

        ```
        colours = {"red", "green", "blue"}
        numbers = set([3, 1, 3, 2])     # {1, 2, 3}
        empty = set()                   # not {} (that's a dictionary)
        ```

        A set never contains the same item twice and has no positions, so there's no indexing.
    """),
    why=P("""
        - **Removing duplicates**: `set(names)` keeps one of each.
        - **Fast membership**: `x in big_set` stays quick even with millions of items.
        - **Comparing groups**: what's common, what's different, what's combined.
    """),
    how=P("""
        Sets store items by their hash, which is why they're fast but have no order. Printing a set may show its items in any order (and for strings the order can change between runs), so use `sorted(s)` when you need a predictable display.

        Items must be **immutable**: numbers, strings and tuples are fine; lists are not (`TypeError: unhashable type: 'list'`).

        | Operation | Operator | Method |
        |---|---|---|
        | union (in either) | `a \\| b` | `a.union(b)` |
        | intersection (in both) | `a & b` | `a.intersection(b)` |
        | difference (in a, not b) | `a - b` | `a.difference(b)` |
        | symmetric difference (in one only) | `a ^ b` | `a.symmetric_difference(b)` |
    """),
    syntax=dict(
        code=D('''
            chess = {"Ana", "Ben", "Cy"}
            football = {"Ben", "Dee"}
            print(sorted(chess | football))   # ['Ana', 'Ben', 'Cy', 'Dee']
            print(sorted(chess & football))   # ['Ben']
            print(sorted(chess - football))   # ['Ana', 'Cy']
            chess.add("Eli")
            print("Eli" in chess)             # True
        '''),
        notes=[
            "Curly braces with items make a set.",
            "`|` union, `&` intersection, `-` difference.",
            "`sorted()` gives a predictable list for printing.",
            "`add()` puts in one item; `in` tests membership.",
        ],
    ),
    explanation=[
        dict(heading="Creating sets", body=P("""
            ```
            vowels = {"a", "e", "i", "o", "u"}
            letters = set("banana")      # {'a', 'b', 'n'}
            nums = set(range(5))         # {0, 1, 2, 3, 4}
            empty = set()
            ```

            `{}` on its own is an empty **dictionary** (next lesson), so empty sets need `set()`.
        """)),
        dict(heading="No duplicates", body=P("""
            Adding an item that's already there does nothing. So `len(set(items))` counts the **distinct** items:

            ```
            votes = ["red", "blue", "red", "red", "green"]
            print(len(set(votes)))       # 3 different colours
            ```

            To keep the first-seen order, build a list and check a set as you go.
        """)),
        dict(heading="Membership", body=P("""
            `in` and `not in` work on lists too, but a list checks item by item; a set jumps straight to the answer. For checking many words against a big word list, convert the list to a set first.
        """)),
        dict(heading="Set operations", body=P("""
            With `a = {1, 2, 3}` and `b = {3, 4}`:

            - `a | b` is `{1, 2, 3, 4}`
            - `a & b` is `{3}`
            - `a - b` is `{1, 2}`
            - `a ^ b` is `{1, 2, 4}`

            `a <= b` tests whether a is a **subset** of b.
        """)),
        dict(heading="Adding and removing", body=P("""
            | Method | Effect |
            |---|---|
            | `s.add(x)` | adds x (no change if present) |
            | `s.remove(x)` | removes x; `KeyError` if missing |
            | `s.discard(x)` | removes x if present; no error |
            | `s.clear()` | empties the set |

            Sets are mutable; a `frozenset` is an immutable version.
        """)),
    ],
    examples=[
        example("Removing duplicates", '''
            votes = ["red", "blue", "red", "green", "blue"]
            unique = set(votes)
            print(len(votes), "votes for", len(unique), "colours")
            print(sorted(unique))
        ''', "5 votes for 3 colours\n['blue', 'green', 'red']", [
            "A list with repeats.",
            "One of each.",
            "Count both.",
            "Sorted for a stable display.",
        ]),
        example("Clubs", '''
            chess = {"Ana", "Ben", "Cy"}
            football = {"Ben", "Dee", "Cy"}
            print("Both:", sorted(chess & football))
            print("Either:", sorted(chess | football))
            print("Chess only:", sorted(chess - football))
        ''', "Both: ['Ben', 'Cy']\nEither: ['Ana', 'Ben', 'Cy', 'Dee']\nChess only: ['Ana']", [
            "One club.",
            "Another.",
            "Intersection.",
            "Union.",
            "Difference.",
        ]),
        example("Unique letters", '''
            word = input("Word: ")
            letters = set(word.lower())
            print(len(letters), "different letters")
            print("".join(sorted(letters)))
        ''', "Word: Mississippi\n4 different letters\nimps", [
            "Read a word.",
            "A set of its letters.",
            "How many different.",
            "Joined in alphabetical order.",
        ], stdin="Mississippi\n"),
        example("Add and discard", '''
            tags = {"python", "code"}
            tags.add("loops")
            tags.add("python")
            tags.discard("java")
            tags.remove("code")
            print(sorted(tags))
        ''', "['loops', 'python']", [
            "Two tags.",
            "A new one.",
            "Already there: no change.",
            "Not there: no error with discard.",
            "remove works because it's there.",
            "What's left.",
        ]),
        example("Seen before?", '''
            seen = set()
            for word in "the cat saw the dog and the cat".split():
                if word in seen:
                    print("repeat:", word)
                seen.add(word)
        ''', "repeat: the\nrepeat: the\nrepeat: cat", [
            "Nothing seen yet.",
            "Each word.",
            "Already met?",
            "Report it.",
            "Remember it.",
        ]),
    ],
    applications=[
        dict(title="Unique visitors", body="Count distinct users from a log."),
        dict(title="Tags", body="Common and missing tags between posts."),
        dict(title="Spell checking", body="Is each word in the dictionary set?"),
        dict(title="Permissions", body="Required permissions minus granted ones."),
    ],
    comparison=dict(
        title="Lists, tuples and sets",
        intro="Three collections so far.",
        columns=["", "List", "Tuple", "Set"],
        rows=[
            ["Brackets", "`[ ]`", "`( )`", "`{ }`"],
            ["Ordered / indexing", "yes", "yes", "no"],
            ["Duplicates", "allowed", "allowed", "removed"],
            ["Changeable", "yes", "no", "yes"],
        ],
    ),
    mistakes=[
        mistake("{} for an empty set", '''
            seen = {}
            seen.add("x")      # AttributeError
        ''', '''
            seen = set()
            seen.add("x")
        ''', "{} is an empty dictionary."),
        mistake("Indexing a set", '''
            colours = {"red", "blue"}
            print(colours[0])
        ''', '''
            colours = {"red", "blue"}
            print(sorted(colours)[0])
        ''', "Sets have no positions: TypeError."),
        mistake("Relying on print order", '''
            print({"pear", "apple", "kiwi"})   # order varies
        ''', '''
            print(sorted({"pear", "apple", "kiwi"}))
        ''', "Sort before printing when order matters."),
        mistake("remove of a missing item", '''
            tags.remove("java")      # KeyError if absent
        ''', '''
            tags.discard("java")
        ''', "discard is safe when the item may be missing."),
    ],
    best=[
        "Use a set when you care about uniqueness or membership, not order.",
        "Write `set()` for an empty set.",
        "Print `sorted(s)` for a stable display.",
        "Use `discard` when the item might be missing.",
        "Convert big lists to sets before many `in` checks.",
    ],
    summary=[
        "A set is an unordered collection of unique items: `{a, b}`.",
        "`set(x)` removes duplicates.",
        "`in` is fast on sets.",
        "`|`, `&`, `-` and `^` combine sets.",
        "`add`, `remove`, `discard` change a set.",
    ],
    quiz=[
        output('''
            s = set([3, 1, 3, 2, 1])
            print(len(s))
        ''', ["3", "5", "2"], 0, "Duplicates are removed: 1, 2, 3.",
            whys={1: "Repeats count once.", 2: "There are three distinct values."}, topic="No duplicates"),
        output('''
            a = {1, 2, 3}
            b = {2, 3, 4}
            print(sorted(a & b), sorted(a - b))
        ''', ["[2, 3] [1]", "[1, 2, 3, 4] [1]", "[2, 3] [4]"], 0, "In both: 2, 3. In a only: 1.",
            whys={1: "& is intersection.", 2: "a - b keeps a's own items."}, topic="Set operations"),
        output('''
            s = {"x"}
            s.add("x")
            s.add("y")
            print(len(s))
        ''', ["2", "3", "1"], 0, "Adding x again does nothing.",
            whys={1: "x is only stored once.", 2: "y was added."}, topic="Adding and removing"),
        output('''
            print(sorted(set("hello")))
        ''', ["['e', 'h', 'l', 'o']", "['h', 'e', 'l', 'l', 'o']", "['hello']"], 0, "Unique letters, sorted.",
            whys={1: "The set drops the second l.", 2: "set() of a string gives characters."}, topic="Creating sets"),
        choice("How do you create an empty set?", ["set()", "{}", "[]", "()"], 0,
               "{} is an empty dictionary.",
               whys={1: "That's a dict.", 2: "That's a list.", 3: "That's a tuple."}, topic="Creating sets"),
        error('''
            colours = {"red", "blue"}
            first = colours[0]
            print(first)
        ''', 1, "Sets can't be indexed.", raises="TypeError", topic="Membership"),
        blanks("Complete the code so it prints the items in either set, sorted.", '''
            a = {1, 2}
            b = {2, 3}
            print(___(a ___ b))
        ''', ["sorted", "|", "&", "len"], ["sorted", "|"], "Union, then sort.", expect="[1, 2, 3]", topic="Set operations"),
        match([["a | b", "In either"], ["a & b", "In both"], ["a - b", "In a but not b"], ["a ^ b", "In exactly one"]],
              prompt="Match each operator to its meaning.", topic="Set operations"),
        arrange("Arrange the lines so the program prints `3`.", ['words = ["a", "b", "a", "c"]', "unique = set(words)", "print(len(unique))"],
                "Make the list, make a set, count.", expect="3", topic="No duplicates"),
        write("Make a set from the list `[4, 4, 2, 7, 2]` and print it sorted.", "[2, 4, 7]", '''
            nums = set([4, 4, 2, 7, 2])
            print(sorted(nums))
        ''', "nums = set([4, 4, 2, 7, 2])\nprint(sorted(nums))", topic="No duplicates"),
    ],
    tasks=[
        task("easy", "Distinct count", "Count how many different animals were seen:\n\n```\nSightings: 6\nDifferent animals: 3\n```",
             requirements=["Use a set."], constraints=SET, starter='SEEN = ["fox", "owl", "fox", "deer", "owl", "fox"]\n',
             solution='SEEN = ["fox", "owl", "fox", "deer", "owl", "fox"]\nprint("Sightings:", len(SEEN))\nprint("Different animals:", len(set(SEEN)))', out="Sightings: 6\nDifferent animals: 3", tests=[T("set", HAS_SET, True, hidden=True)], hints=["set(SEEN)", "len() of the set."]),
        task("easy", "Sorted unique", "Print the unique numbers in ascending order:\n\n```\n[1, 3, 5, 8]\n```",
             requirements=["Use set and sorted."], constraints=SET, starter="nums = [5, 3, 8, 3, 1, 5]\n",
             solution="nums = [5, 3, 8, 3, 1, 5]\nprint(sorted(set(nums)))", out="[1, 3, 5, 8]", tests=[T("set", HAS_SET, True, hidden=True)], hints=["set(nums)", "sorted(...)"]),
        task("easy", "Common friends", "Print the friends Ana and Ben have in common, sorted:\n\n```\n['Cy', 'Eli']\n```",
             requirements=["Use &."], constraints=SET, starter='ana = {"Cy", "Dee", "Eli"}\nben = {"Eli", "Fay", "Cy"}\n',
             solution='ana = {"Cy", "Dee", "Eli"}\nben = {"Eli", "Fay", "Cy"}\nprint(sorted(ana & ben))', out="['Cy', 'Eli']", tests=[T("and", "'&' in _SOURCE or _calls('intersection') >= 1", True, hidden=True)], hints=["ana & ben", "sorted()"]),
        task("easy", "Add a tag", "Add `loops` and `python` (already there) to the tags and print them sorted with the count:\n\n```\n['code', 'loops', 'python']\nTags: 3\n```",
             requirements=["Use add."], constraints=SET, starter='tags = {"python", "code"}\n',
             solution='tags = {"python", "code"}\ntags.add("loops")\ntags.add("python")\nprint(sorted(tags))\nprint("Tags:", len(tags))', out="['code', 'loops', 'python']\nTags: 3", tests=[T("add", "_calls('add')", 2, hidden=True)], hints=["tags.add(...)", "Adding a duplicate does nothing."]),
        task("easy", "Vowel check", "Ask for a letter and say whether it's a vowel using a set:\n\n```\nLetter: E\nE is a vowel\n```",
             requirements=["Use a set and in."], constraints=SET + INP, starter='VOWELS = {"a", "e", "i", "o", "u"}\n', stdin="E\n",
             solution='VOWELS = {"a", "e", "i", "o", "u"}\nletter = input("Letter: ")\nif letter.lower() in VOWELS:\n    print(letter, "is a vowel")\nelse:\n    print(letter, "is not a vowel")', out="Letter: E\nE is a vowel",
             tests=[T("consonant", "run_program('k\\n')", "Letter: k\nk is not a vowel", hidden=True)], hints=["letter.lower() in VOWELS", "if-else."]),
        task("intermediate", "Unique words", "Ask for a sentence and print the number of words, the number of different words (ignoring case) and the different words sorted:\n\n```\nSentence: The cat and the hat\nWords: 5\nDifferent: 4\n['and', 'cat', 'hat', 'the']\n```",
             requirements=["Use a set."], constraints=SET + INP, starter="", stdin="The cat and the hat\n",
             solution='words = input("Sentence: ").lower().split()\nunique = set(words)\nprint("Words:", len(words))\nprint("Different:", len(unique))\nprint(sorted(unique))', out="Sentence: The cat and the hat\nWords: 5\nDifferent: 4\n['and', 'cat', 'hat', 'the']",
             tests=[T("all same", "run_program('go GO go\\n')", "Sentence: go GO go\nWords: 3\nDifferent: 1\n['go']", hidden=True)], hints=["Lower before splitting.", "set(words)"]),
        task("intermediate", "Club report", "Print who is in both clubs, who is only in art, and everyone, all sorted:\n\n```\nBoth: ['Ben', 'Dee']\nArt only: ['Ana']\nEveryone: ['Ana', 'Ben', 'Cy', 'Dee', 'Eli']\n```",
             requirements=["Use &, - and |."], constraints=SET, starter='art = {"Ana", "Ben", "Dee"}\nmusic = {"Ben", "Cy", "Dee", "Eli"}\n',
             solution='art = {"Ana", "Ben", "Dee"}\nmusic = {"Ben", "Cy", "Dee", "Eli"}\nprint("Both:", sorted(art & music))\nprint("Art only:", sorted(art - music))\nprint("Everyone:", sorted(art | music))', out="Both: ['Ben', 'Dee']\nArt only: ['Ana']\nEveryone: ['Ana', 'Ben', 'Cy', 'Dee', 'Eli']", hints=["&, - and |.", "Sort each."]),
        task("intermediate", "Missing letters", "Ask for a sentence and print the letters of the alphabet it doesn't use, as one string:\n\n```\nSentence: the quick brown fox\nMissing: adgjlmpsvyz\n```",
             requirements=["Use set difference."], constraints=SET + INP, starter='ALPHABET = set("abcdefghijklmnopqrstuvwxyz")\n', stdin="the quick brown fox\n",
             solution='ALPHABET = set("abcdefghijklmnopqrstuvwxyz")\nused = set(input("Sentence: ").lower())\nmissing = ALPHABET - used\nprint("Missing:", "".join(sorted(missing)))', out="Sentence: the quick brown fox\nMissing: adgjlmpsvyz",
             tests=[T("pangram", "run_program('the quick brown fox jumps over the lazy dog\\n')", "Sentence: the quick brown fox jumps over the lazy dog\nMissing: ", hidden=True)], hints=["ALPHABET - used", "\"\".join(sorted(...))"]),
        task("intermediate", "First repeat", "Find the first number that appears a second time, using a set of numbers seen so far:\n\n```\nNumbers: 4 7 2 7 4\nFirst repeat: 7\n```\n\nPrint `No repeats` if there are none.",
             requirements=["Use a set and break."], constraints=SET + INP, starter="", stdin="4 7 2 7 4\n",
             solution='seen = set()\nfor n in input("Numbers: ").split():\n    if n in seen:\n        print("First repeat:", n)\n        break\n    seen.add(n)\nelse:\n    print("No repeats")', out="Numbers: 4 7 2 7 4\nFirst repeat: 7",
             tests=[T("none", "run_program('1 2 3\\n')", "Numbers: 1 2 3\nNo repeats", hidden=True)], hints=["seen = set()", "Check before adding."]),
        task("intermediate", "Remove safely", "Remove each name in `LEAVING` from the members with `discard` (some aren't members), then print the members sorted:\n\n```\n['Ana', 'Dee']\n```",
             requirements=["Use discard in a loop."], constraints=SET, starter='members = {"Ana", "Ben", "Cy", "Dee"}\nLEAVING = ["Ben", "Zed", "Cy"]\n',
             solution='members = {"Ana", "Ben", "Cy", "Dee"}\nLEAVING = ["Ben", "Zed", "Cy"]\nfor name in LEAVING:\n    members.discard(name)\nprint(sorted(members))', out="['Ana', 'Dee']", tests=[T("discard", "_calls('discard') >= 1", True, hidden=True)], hints=["for name in LEAVING:", "members.discard(name)"]),
        task("advanced", "Keep first order", "Remove duplicate words but keep the order they first appear, using a set to remember what you've seen:\n\n```\nWords: red blue red green blue\nred blue green\n```",
             requirements=["A list for the order, a set for the check."], constraints=SET + INP, starter="", stdin="red blue red green blue\n",
             solution='seen = set()\nresult = []\nfor word in input("Words: ").split():\n    if word not in seen:\n        seen.add(word)\n        result.append(word)\nprint(" ".join(result))', out="Words: red blue red green blue\nred blue green",
             tests=[T("one", "run_program('x x x\\n')", "Words: x x x\nx", hidden=True)], hints=["if word not in seen:", "Append and add."]),
        task("advanced", "Anagram check", "Two words are anagrams if they use the same letters the same number of times. Check that the sets match first, then the lengths and letter counts:\n\n```\nFirst: listen\nSecond: silent\nAnagrams\n```",
             requirements=["Compare letter sets, then counts with .count()."], constraints=SET + INP, starter="", stdin="listen\nsilent\n",
             solution='a = input("First: ").lower()\nb = input("Second: ").lower()\nsame = set(a) == set(b) and len(a) == len(b)\nif same:\n    for ch in set(a):\n        if a.count(ch) != b.count(ch):\n            same = False\n            break\nif same:\n    print("Anagrams")\nelse:\n    print("Not anagrams")', out="First: listen\nSecond: silent\nAnagrams", sample_lines=2,
             tests=[T("counts differ", "run_program('aab\\nabb\\n')", "First: aab\nSecond: abb\nNot anagrams", hidden=True), T("different", "run_program('cat\\ndog\\n')", "First: cat\nSecond: dog\nNot anagrams", hidden=True)],
             hints=["set(a) == set(b)", "Then compare each letter's count."]),
        task("advanced", "Required skills", "A job needs certain skills. Ask for the applicant's skills (comma-separated) and print the skills they're missing and any extra ones, sorted, then whether they qualify:\n\n```\nSkills: python, sql, excel\nMissing: ['git']\nExtra: ['excel']\nNot qualified\n```",
             requirements=["Use set difference both ways."], constraints=SET + INP, starter='REQUIRED = {"python", "sql", "git"}\n', stdin="python, sql, excel\n",
             solution='REQUIRED = {"python", "sql", "git"}\nhave = set()\nfor skill in input("Skills: ").split(","):\n    have.add(skill.strip().lower())\nmissing = REQUIRED - have\nprint("Missing:", sorted(missing))\nprint("Extra:", sorted(have - REQUIRED))\nif missing:\n    print("Not qualified")\nelse:\n    print("Qualified")', out="Skills: python, sql, excel\nMissing: ['git']\nExtra: ['excel']\nNot qualified",
             tests=[T("qualified", "run_program('Git,SQL,Python\\n')", "Skills: Git,SQL,Python\nMissing: []\nExtra: []\nQualified", hidden=True)], hints=["strip() and lower() each skill.", "REQUIRED - have"]),
        task("debugging", "Fix: the empty set", "This crashes with an AttributeError. Fix it:\n\n```\n['a', 'b']\n```",
             requirements=["Keep add."], constraints=SET, starter='letters = {}\nletters.add("a")\nletters.add("b")\nprint(sorted(letters))\n',
             solution='letters = set()\nletters.add("a")\nletters.add("b")\nprint(sorted(letters))', out="['a', 'b']", hints=["{} is a dictionary.", "Use set()."]),
        task("debugging", "Fix: indexing a set", "This raises a TypeError. Fix it so it prints the alphabetically first colour:\n\n```\nFirst: blue\n```",
             requirements=["Keep the set."], constraints=SET, starter='colours = {"red", "blue", "green"}\nprint("First:", colours[0])\n',
             solution='colours = {"red", "blue", "green"}\nprint("First:", sorted(colours)[0])', out="First: blue", hints=["Sets have no index.", "sorted() gives a list."]),
        task("real-world", "Event check-in", "Read the names of people checking in until `done` (any case). Repeated names print `Already checked in`. At the end print how many checked in and who on the guest list didn't come, sorted:\n\n```\nName: Ana\nName: Ben\nName: Ana\nAlready checked in\nName: done\nChecked in: 2\nNo-shows: ['Cy', 'Dee']\n```",
             requirements=["Use sets for checked-in names and the guest list."], constraints=SET + INP, starter='GUESTS = {"Ana", "Ben", "Cy", "Dee"}\n', stdin="Ana\nBen\nAna\ndone\n",
             solution='GUESTS = {"Ana", "Ben", "Cy", "Dee"}\nchecked = set()\nwhile True:\n    name = input("Name: ").strip()\n    if name.lower() == "done":\n        break\n    if name in checked:\n        print("Already checked in")\n    else:\n        checked.add(name)\nprint("Checked in:", len(checked))\nprint("No-shows:", sorted(GUESTS - checked))',
             out="Name: Ana\nName: Ben\nName: Ana\nAlready checked in\nName: done\nChecked in: 2\nNo-shows: ['Cy', 'Dee']", sample_lines=2,
             tests=[T("nobody", "run_program('DONE\\n')", "Name: DONE\nChecked in: 0\nNo-shows: ['Ana', 'Ben', 'Cy', 'Dee']", hidden=True)], hints=["checked = set()", "GUESTS - checked"]),
    ],
    challenge=challenge("Intermediate", "Shared letters",
        "Ask for two words and print the letters they share, the letters only in the first, and whether the first word's letters are all in the second (`<=`):\n\n```\nFirst: stone\nSecond: notes\nShared: enost\nOnly first: \nAll in second: True\n```",
        requirements=["Use &, - and <=."], constraints=SET + INP, starter="", stdin="stone\nnotes\n",
        solution='a = set(input("First: ").lower())\nb = set(input("Second: ").lower())\nprint("Shared:", "".join(sorted(a & b)))\nprint("Only first:", "".join(sorted(a - b)))\nprint("All in second:", a <= b)',
        out="First: stone\nSecond: notes\nShared: enost\nOnly first:\nAll in second: True", sample_lines=2,
        tests=[T("different", "run_program('cat\\ncar\\n')", "First: cat\nSecond: car\nShared: ac\nOnly first: t\nAll in second: False", hidden=True)],
        hints=["\"\".join(sorted(a & b))", "a <= b"]),
)

L4 = lesson(
    title="Dictionaries",
    minutes=50,
    objectives=[
        "Store key-value pairs in a dictionary.",
        "Read values by key, safely with `get()`.",
        "Add, change and delete entries.",
        "Loop over keys, values and items.",
        "Count things with a dictionary.",
    ],
    intro=P("""
        A phone book links names to numbers. A price list links products to prices. A dictionary links words to meanings. In each case you look something up **by a key**, not by position.

        Python's **dictionary** (`dict`) does exactly that, and it's one of the most useful tools in the language.
    """),
    definition=P("""
        A **dictionary** is a collection of **key: value** pairs in curly braces:

        ```
        prices = {"tea": 1.50, "coffee": 2.20}
        ages = {"Ana": 14, "Ben": 15}
        empty = {}
        ```

        Keys are unique and must be immutable (strings, numbers, tuples). Values can be anything. Dictionaries keep the order in which keys were added.
    """),
    why=P("""
        - **Look-ups by name**: `prices["tea"]` instead of searching a list.
        - **Counting**: how many times each word or vote appears.
        - **Records**: `{"name": "Ana", "age": 14}` labels every field.
        - **Fast**: finding a key is quick however big the dictionary is.
    """),
    how=P("""
        `d[key]` reads a value; a missing key raises `KeyError`. `d.get(key)` returns `None` instead, and `d.get(key, default)` returns the default.

        `d[key] = value` adds a new pair or replaces the value of an existing key. `del d[key]` removes a pair; `d.pop(key)` removes it and returns its value.

        `key in d` tests for a **key** (not a value). `len(d)` counts the pairs.

        Looping: `for key in d:` gives keys; `d.values()` the values; `d.items()` gives `(key, value)` tuples, which unpack nicely: `for name, age in ages.items():`.
    """),
    syntax=dict(
        code=D('''
            prices = {"tea": 1.50, "coffee": 2.20}
            print(prices["tea"])               # 1.5
            prices["cake"] = 2.75              # add
            prices["tea"] = 1.60               # change
            print(prices.get("juice", 0))      # 0
            for item, price in prices.items():
                print(item, price)
        '''),
        notes=[
            "`key: value` pairs in braces.",
            "Square brackets with a key read or set a value.",
            "`get()` avoids a KeyError for missing keys.",
            "`items()` gives key-value pairs to unpack.",
        ],
    ),
    explanation=[
        dict(heading="Keys and values", body=P("""
            ```
            capitals = {"France": "Paris", "Japan": "Tokyo"}
            print(capitals["Japan"])     # Tokyo
            print(capitals)              # {'France': 'Paris', 'Japan': 'Tokyo'}
            ```

            Look-ups go from key to value only. To find a key from a value you'd have to loop.
        """)),
        dict(heading="Reading safely with get()", body=P("""
            ```
            stock = {"pens": 40}
            print(stock["ink"])          # KeyError
            print(stock.get("ink"))      # None
            print(stock.get("ink", 0))   # 0
            ```

            Or check first: `if "ink" in stock:`.
        """)),
        dict(heading="Adding, changing and deleting", body=P("""
            ```
            ages = {"Ana": 14}
            ages["Ben"] = 15        # new key: added
            ages["Ana"] = 15        # existing key: replaced
            del ages["Ben"]         # removed
            ```

            A dictionary can't hold the same key twice; assigning again overwrites.
        """)),
        dict(heading="Looping over a dictionary", body=P("""
            ```
            for name in ages:                 # keys
            for age in ages.values():         # values
            for name, age in ages.items():    # both
            ```

            `sorted(d)` gives the keys in order; `sum(d.values())` adds the values.
        """)),
        dict(heading="Counting with a dictionary", body=P("""
            The classic pattern:

            ```
            counts = {}
            for word in words:
                counts[word] = counts.get(word, 0) + 1
            ```

            `get(word, 0)` gives 0 the first time a word appears, so it starts at 1.
        """)),
    ],
    examples=[
        example("Price look-up", '''
            prices = {"tea": 1.50, "coffee": 2.20, "cake": 2.75}
            item = input("Item: ")
            if item in prices:
                print(f"{item}: £{prices[item]:.2f}")
            else:
                print("Not on the menu")
        ''', "Item: coffee\ncoffee: £2.20", [
            "Products and prices.",
            "What to look up.",
            "Is it a key?",
            "Read its value.",
            "",
            "Missing keys handled.",
        ], stdin="coffee\n"),
        example("Changing entries", '''
            ages = {"Ana": 14, "Ben": 15}
            ages["Cy"] = 13
            ages["Ana"] = 15
            del ages["Ben"]
            print(ages)
        ''', "{'Ana': 15, 'Cy': 13}", [
            "Two pairs.",
            "Add a new key.",
            "Replace a value.",
            "Remove a pair.",
            "Insertion order is kept.",
        ]),
        example("Looping over items", '''
            stock = {"pens": 40, "pads": 12, "ink": 0}
            for item, count in stock.items():
                if count == 0:
                    print(item, "is out of stock")
            print("Total items:", sum(stock.values()))
        ''', "ink is out of stock\nTotal items: 52", [
            "Item counts.",
            "Each key and value.",
            "None left?",
            "Report it.",
            "Add up all the values.",
        ]),
        example("Counting words", '''
            counts = {}
            for word in "the cat and the dog and the bird".split():
                counts[word] = counts.get(word, 0) + 1
            print(counts)
        ''', "{'the': 3, 'cat': 1, 'and': 2, 'dog': 1, 'bird': 1}", [
            "Start empty.",
            "Each word.",
            "0 the first time, then add 1.",
            "Keys in first-seen order.",
        ]),
        example("A record", '''
            student = {"name": "Ana", "age": 14, "form": "9B"}
            print(student["name"], "is in", student["form"])
            print(student.get("email", "no email"))
            print(len(student), "fields")
        ''', "Ana is in 9B\nno email\n3 fields", [
            "Labelled fields.",
            "Read by name.",
            "A default for a missing field.",
            "Three pairs.",
        ]),
    ],
    applications=[
        dict(title="Menus and price lists", body="Item → price."),
        dict(title="Word counts", body="Word → how many times."),
        dict(title="User profiles", body="Field → value, like JSON from the web."),
        dict(title="Settings", body="Option → chosen value."),
    ],
    comparison=dict(
        title="List or dictionary?",
        intro="Storing ages for three people.",
        columns=["", "Two lists", "One dictionary"],
        rows=[
            ["Code", "`names = [...]`, `ages = [...]`", "`ages = {\"Ana\": 14, ...}`"],
            ["Find Ben's age", "find Ben's index, then use it", "`ages[\"Ben\"]`"],
            ["Risk", "lists getting out of step", "none"],
            ["Order by position", "yes", "insertion order only"],
        ],
    ),
    mistakes=[
        mistake("Missing key with []", '''
            stock = {"pens": 40}
            print(stock["ink"])
        ''', '''
            stock = {"pens": 40}
            print(stock.get("ink", 0))
        ''', "[] raises KeyError for a missing key."),
        mistake("in checks keys, not values", '''
            ages = {"Ana": 14}
            print(14 in ages)        # False
        ''', '''
            ages = {"Ana": 14}
            print(14 in ages.values())
        ''', "Use .values() to search values."),
        mistake("A list as a key", '''
            d = {[1, 2]: "point"}
        ''', '''
            d = {(1, 2): "point"}
        ''', "Keys must be immutable: TypeError. Use a tuple."),
        mistake("Counting without a start value", '''
            counts = {}
            counts[word] += 1      # KeyError the first time
        ''', '''
            counts = {}
            counts[word] = counts.get(word, 0) + 1
        ''', "The key doesn't exist until you set it."),
    ],
    best=[
        "Use a dictionary when you look things up by name.",
        "Use `get()` with a default for keys that may be missing.",
        "Loop with `.items()` and unpack.",
        "Count with `counts.get(key, 0) + 1`.",
        "Use descriptive keys for records.",
    ],
    summary=[
        "A dictionary maps unique keys to values: `{key: value}`.",
        "`d[key]` reads (KeyError if missing); `d.get(key, default)` is safe.",
        "`d[key] = value` adds or replaces; `del d[key]` removes.",
        "`in` tests keys; `.keys()`, `.values()`, `.items()` give views for looping.",
        "Dictionaries keep insertion order.",
    ],
    quiz=[
        output('''
            d = {"a": 1, "b": 2}
            d["c"] = 3
            d["a"] = 10
            print(d)
        ''', ["{'a': 10, 'b': 2, 'c': 3}", "{'b': 2, 'c': 3, 'a': 10}", "{'a': 1, 'b': 2, 'c': 3, 'a': 10}"], 0, "a is replaced in place; c is added at the end.",
            whys={1: "Replacing a value keeps the key's position.", 2: "Keys are unique."}, topic="Adding, changing and deleting"),
        output('''
            stock = {"pens": 5}
            print(stock.get("ink", 0) + stock.get("pens", 0))
        ''', ["5", "An error", "None"], 0, "ink defaults to 0; pens is 5.",
            whys={1: "get never raises KeyError.", 2: "The default 0 is used."}, topic="Reading safely with get()"),
        output('''
            ages = {"Ana": 14, "Ben": 15}
            print("Ana" in ages, 15 in ages)
        ''', ["True False", "True True", "False True"], 0, "in checks keys only.",
            whys={1: "15 is a value, not a key.", 2: "Ana is a key."}, topic="Keys and values"),
        output('''
            counts = {}
            for ch in "abca":
                counts[ch] = counts.get(ch, 0) + 1
            print(counts["a"], len(counts))
        ''', ["2 3", "1 4", "2 4"], 0, "a appears twice; three different keys.",
            whys={1: "a is counted twice.", 2: "Keys are unique: a, b, c."}, topic="Counting with a dictionary"),
        choice("Which loop gives both keys and values?", ["for k, v in d.items():", "for k, v in d:", "for k, v in d.keys():", "for k, v in d.values():"], 0,
               "items() gives (key, value) pairs.",
               whys={1: "Looping over d gives keys only.", 2: "keys() gives keys only.", 3: "values() gives values only."}, topic="Looping over a dictionary"),
        error('''
            prices = {"tea": 1.5}
            print(prices["tea"])
            print(prices["juice"])
        ''', 2, "juice isn't a key.", raises="KeyError", topic="Reading safely with get()"),
        blanks("Complete the code so it prints each name and age.", '''
            ages = {"Ana": 14, "Ben": 15}
            for name, age in ages.___():
                print(name, ___)
        ''', ["items", "age", "values", "keys"], ["items", "age"], "items() pairs, unpacked.", expect="Ana 14\nBen 15", topic="Looping over a dictionary"),
        match([["d[k]", "Value for k, KeyError if missing"], ["d.get(k, 0)", "Value for k, or 0"], ["d[k] = v", "Adds or replaces"], ["del d[k]", "Removes the pair"]],
              prompt="Match each piece to what it does.", topic="Adding, changing and deleting"),
        arrange("Arrange the lines so the program prints `2.2`.", ['prices = {"tea": 1.5}', 'prices["coffee"] = 2.2', 'print(prices["coffee"])'],
                "Create, add, read.", expect="2.2", topic="Adding, changing and deleting"),
        write('Create a dictionary with `"x"` mapped to 1 and `"y"` to 2, then print the sum of its values.', "3", '''
            d = {"x": 1, "y": 2}
            print(sum(d.values()))
        ''', 'd = {"x": 1, "y": 2}\nprint(sum(d.values()))', topic="Looping over a dictionary"),
    ],
    tasks=[
        task("easy", "Capital city", "Print the capital of Japan by key:\n\n```\nTokyo\n```",
             requirements=["Use the key."], constraints=DCT, starter='CAPITALS = {"France": "Paris", "Japan": "Tokyo", "Peru": "Lima"}\n',
             solution='CAPITALS = {"France": "Paris", "Japan": "Tokyo", "Peru": "Lima"}\nprint(CAPITALS["Japan"])', out="Tokyo", tests=[T("no typing", "_SOURCE.count('Tokyo') == 1", True, hidden=True)], hints=["CAPITALS[\"Japan\"]", "Don't type Tokyo again."]),
        task("easy", "Make a dictionary", "Create a dictionary of three fruits and their prices and print it and its size:\n\n```\n{'apple': 0.4, 'pear': 0.5, 'kiwi': 0.3}\nItems: 3\n```",
             requirements=["Use a dictionary literal."], constraints=DCT, starter="",
             solution='prices = {"apple": 0.4, "pear": 0.5, "kiwi": 0.3}\nprint(prices)\nprint("Items:", len(prices))', out="{'apple': 0.4, 'pear': 0.5, 'kiwi': 0.3}\nItems: 3", tests=[T("dict", HAS_DICT, True, hidden=True)], hints=["{\"apple\": 0.4, ...}", "len()"]),
        task("easy", "Update the stock", "Add 10 to the pens, add a new entry `glue: 6`, delete `ink` and print the dictionary:\n\n```\n{'pens': 50, 'pads': 12, 'glue': 6}\n```",
             requirements=["Use [] assignment and del."], constraints=DCT, starter='stock = {"pens": 40, "pads": 12, "ink": 0}\n',
             solution='stock = {"pens": 40, "pads": 12, "ink": 0}\nstock["pens"] += 10\nstock["glue"] = 6\ndel stock["ink"]\nprint(stock)', out="{'pens': 50, 'pads': 12, 'glue': 6}", tests=[T("del", "_has('Delete')", True, hidden=True)], hints=["stock[\"pens\"] += 10", "del stock[\"ink\"]"]),
        task("easy", "Safe look-up", "Print the stock of `pens` and `paper` with `get()`, using 0 for missing items:\n\n```\npens: 40\npaper: 0\n```",
             requirements=["Use get with a default."], constraints=DCT, starter='stock = {"pens": 40, "pads": 12}\n',
             solution='stock = {"pens": 40, "pads": 12}\nprint("pens:", stock.get("pens", 0))\nprint("paper:", stock.get("paper", 0))', out="pens: 40\npaper: 0", tests=[T("get", "_calls('get')", 2, hidden=True)], hints=["get takes a second value to use when the key is missing.", "stock.get(\"paper\", 0)"]),
        task("easy", "Print the menu", "Print each item and price on its own line with two decimals:\n\n```\ntea: £1.50\ncoffee: £2.20\ncake: £2.75\n```",
             requirements=["Loop with items()."], constraints=DCT, starter='MENU = {"tea": 1.5, "coffee": 2.2, "cake": 2.75}\n',
             solution='MENU = {"tea": 1.5, "coffee": 2.2, "cake": 2.75}\nfor item, price in MENU.items():\n    print(f"{item}: £{price:.2f}")', out="tea: £1.50\ncoffee: £2.20\ncake: £2.75", tests=[T("items", "_calls('items') >= 1", True, hidden=True)], hints=["for item, price in MENU.items():", ":.2f"]),
        task("intermediate", "Menu order", "Ask for an item; print its price or `Sorry, no ITEM` if it isn't on the menu (any case):\n\n```\nOrder: Coffee\ncoffee costs £2.20\n```",
             requirements=["Check with in."], constraints=DCT + INP, starter='MENU = {"tea": 1.5, "coffee": 2.2, "cake": 2.75}\n', stdin="Coffee\n",
             solution='MENU = {"tea": 1.5, "coffee": 2.2, "cake": 2.75}\nitem = input("Order: ").strip().lower()\nif item in MENU:\n    print(f"{item} costs £{MENU[item]:.2f}")\nelse:\n    print("Sorry, no", item)', out="Order: Coffee\ncoffee costs £2.20",
             tests=[T("missing", "run_program('juice\\n')", "Order: juice\nSorry, no juice", hidden=True)], hints=["Lower the item.", "if item in MENU:"]),
        task("intermediate", "Letter counts", "Count each letter (ignoring spaces) in a word or phrase and print the dictionary:\n\n```\nText: hello world\n{'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}\n```",
             requirements=["Use get(ch, 0) + 1; no .count()."], constraints=DCT + INP, starter="", stdin="hello world\n",
             solution='counts = {}\nfor ch in input("Text: "):\n    if ch == " ":\n        continue\n    counts[ch] = counts.get(ch, 0) + 1\nprint(counts)', out="Text: hello world\n{'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}",
             tests=[T("short", "run_program('aa b\\n')", "Text: aa b\n{'a': 2, 'b': 1}", hidden=True), T("no count", "_calls('count')", 0, hidden=True)], hints=["Skip spaces.", "counts.get(ch, 0) + 1"]),
        task("intermediate", "Basket total", "Ask for items separated by spaces and total them using the price list. Unknown items print `Unknown: ITEM` and are skipped:\n\n```\nBasket: tea cake soup tea\nUnknown: soup\nTotal: £5.75\n```",
             requirements=["Use the dictionary for prices."], constraints=DCT + INP, starter='PRICES = {"tea": 1.5, "coffee": 2.2, "cake": 2.75}\n', stdin="tea cake soup tea\n",
             solution='PRICES = {"tea": 1.5, "coffee": 2.2, "cake": 2.75}\ntotal = 0\nfor item in input("Basket: ").split():\n    if item not in PRICES:\n        print("Unknown:", item)\n        continue\n    total += PRICES[item]\nprint(f"Total: £{total:.2f}")', out="Basket: tea cake soup tea\nUnknown: soup\nTotal: £5.75",
             tests=[T("all good", "run_program('coffee\\n')", "Basket: coffee\nTotal: £2.20", hidden=True)], hints=["if item not in PRICES:", "Add PRICES[item]."]),
        task("intermediate", "Phone book", "Read `name number` pairs until `done` into a dictionary, then ask for a name to look up:\n\n```\nEntry: Ana 0123\nEntry: Ben 0456\nEntry: done\nLook up: Ben\nBen: 0456\n```\n\nIf the name is missing print `No number for NAME`.",
             requirements=["Build a dictionary."], constraints=DCT + INP, starter="", stdin="Ana 0123\nBen 0456\ndone\nBen\n",
             solution='book = {}\nwhile True:\n    line = input("Entry: ")\n    if line == "done":\n        break\n    name, number = line.split()\n    book[name] = number\nname = input("Look up: ")\nprint(f"{name}: {book[name]}" if name in book else f"No number for {name}")', out="Entry: Ana 0123\nEntry: Ben 0456\nEntry: done\nLook up: Ben\nBen: 0456", sample_lines=2,
             tests=[T("missing", "run_program('Ana 1\\ndone\\nZed\\n')", "Entry: Ana 1\nEntry: done\nLook up: Zed\nNo number for Zed", hidden=True), T("overwrite", "run_program('Ana 1\\nAna 2\\ndone\\nAna\\n')", "Entry: Ana 1\nEntry: Ana 2\nEntry: done\nLook up: Ana\nAna: 2", hidden=True)],
             hints=["name, number = line.split()", "book[name] = number"]),
        task("intermediate", "Highest value", "Find the student with the highest mark by looping over items (first wins ties):\n\n```\nTop: Ben (91)\n```",
             requirements=["No max()."], constraints=DCT, starter='MARKS = {"Ana": 85, "Ben": 91, "Cy": 78, "Dee": 91}\n',
             solution='MARKS = {"Ana": 85, "Ben": 91, "Cy": 78, "Dee": 91}\nbest = None\nfor name, mark in MARKS.items():\n    if best is None or mark > MARKS[best]:\n        best = name\nprint(f"Top: {best} ({MARKS[best]})")', out="Top: Ben (91)", tests=[T("no max", "_calls('max')", 0, hidden=True)], hints=["Keep the best name.", "Compare with MARKS[best]."]),
        task("advanced", "Word frequency", "Count the words in a sentence (ignoring case and full stops/commas) and print each word with its count, most common first (ties in first-seen order):\n\n```\nSentence: The cat saw the dog. The dog ran.\nthe: 3\ndog: 2\ncat: 1\nsaw: 1\nran: 1\n```",
             requirements=["Count with a dictionary; sort by repeatedly picking the largest."], constraints=DCT + INP, starter="", stdin="The cat saw the dog. The dog ran.\n",
             solution='text = input("Sentence: ").lower().replace(".", "").replace(",", "")\ncounts = {}\nfor word in text.split():\n    counts[word] = counts.get(word, 0) + 1\nwhile counts:\n    best = None\n    for word in counts:\n        if best is None or counts[word] > counts[best]:\n            best = word\n    print(f"{best}: {counts[best]}")\n    del counts[best]',
             out="Sentence: The cat saw the dog. The dog ran.\nthe: 3\ndog: 2\ncat: 1\nsaw: 1\nran: 1",
             tests=[T("one", "run_program('Hi, hi.\\n')", "Sentence: Hi, hi.\nhi: 2", hidden=True)], hints=["Remove . and , first.", "Pick the biggest, print it, delete it, repeat."]),
        task("advanced", "Invert a dictionary", "Swap keys and values: map each colour to the list of fruits of that colour:\n\n```\n{'red': ['apple', 'cherry'], 'yellow': ['banana', 'lemon'], 'green': ['lime']}\n```",
             requirements=["Build the new dictionary in a loop."], constraints=DCT, starter='FRUIT = {"apple": "red", "banana": "yellow", "cherry": "red", "lemon": "yellow", "lime": "green"}\n',
             solution='FRUIT = {"apple": "red", "banana": "yellow", "cherry": "red", "lemon": "yellow", "lime": "green"}\nby_colour = {}\nfor fruit, colour in FRUIT.items():\n    if colour not in by_colour:\n        by_colour[colour] = []\n    by_colour[colour].append(fruit)\nprint(by_colour)', out="{'red': ['apple', 'cherry'], 'yellow': ['banana', 'lemon'], 'green': ['lime']}", hints=["Start a list the first time a colour appears.", "Append the fruit."]),
        task("advanced", "Voting", "Read votes until `done` (any case), counting them in a dictionary. Print each candidate's votes in the order first voted for, then the winner (on a tie, the one voted for first wins):\n\n```\nVote: Ana\nVote: Ben\nVote: ana\nVote: done\nAna: 2\nBen: 1\nWinner: Ana\n```",
             requirements=["Title-case the names."], constraints=DCT + INP, starter="", stdin="Ana\nBen\nana\ndone\n",
             solution='votes = {}\nwhile True:\n    name = input("Vote: ").strip()\n    if name.lower() == "done":\n        break\n    name = name.title()\n    votes[name] = votes.get(name, 0) + 1\nwinner = None\nfor name, count in votes.items():\n    print(f"{name}: {count}")\n    if winner is None or count > votes[winner]:\n        winner = name\nif winner:\n    print("Winner:", winner)\nelse:\n    print("No votes")',
             out="Vote: Ana\nVote: Ben\nVote: ana\nVote: done\nAna: 2\nBen: 1\nWinner: Ana", sample_lines=2,
             tests=[T("none", "run_program('DONE\\n')", "Vote: DONE\nNo votes", hidden=True), T("tie", "run_program('Cy\\nDee\\ndone\\n').split(chr(10))[-1]", "Winner: Cy", hidden=True)], hints=["votes.get(name, 0) + 1", "Find the winner while printing."]),
        task("debugging", "Fix: KeyError", "This crashes for items not in stock. Fix it so they show 0:\n\n```\npens: 40\nglue: 0\n```",
             requirements=["Keep the loop."], constraints=DCT, starter='stock = {"pens": 40}\nfor item in ["pens", "glue"]:\n    print(f"{item}: {stock[item]}")\n',
             solution='stock = {"pens": 40}\nfor item in ["pens", "glue"]:\n    print(f"{item}: {stock.get(item, 0)}")', out="pens: 40\nglue: 0", hints=["[] fails for missing keys.", "get(item, 0)"]),
        task("debugging", "Fix: counting from nothing", "This counter crashes on the first word. Fix it:\n\n```\n{'a': 2, 'b': 1}\n```",
             requirements=["Keep the dictionary."], constraints=DCT, starter='counts = {}\nfor w in ["a", "b", "a"]:\n    counts[w] += 1\nprint(counts)\n',
             solution='counts = {}\nfor w in ["a", "b", "a"]:\n    counts[w] = counts.get(w, 0) + 1\nprint(counts)', out="{'a': 2, 'b': 1}", hints=["The key doesn't exist yet.", "counts.get(w, 0) + 1"]),
        task("real-world", "Stock manager", "Process commands until `quit`: `add ITEM N`, `sell ITEM N` (refuse with `Not enough ITEM` if there isn't enough) and `show` (each item and count, in the order added). Unknown items start at 0:\n\n```\n> add pens 10\n> add pads 4\n> sell pens 3\n> sell pads 9\nNot enough pads\n> show\npens: 7\npads: 4\n> quit\n```",
             requirements=["Use a dictionary and match or if/elif."], constraints=DCT + INP, starter="", stdin="add pens 10\nadd pads 4\nsell pens 3\nsell pads 9\nshow\nquit\n",
             solution='stock = {}\nwhile True:\n    parts = input("> ").split()\n    if parts == ["quit"]:\n        break\n    if parts == ["show"]:\n        for item, count in stock.items():\n            print(f"{item}: {count}")\n    elif len(parts) == 3 and parts[0] == "add":\n        stock[parts[1]] = stock.get(parts[1], 0) + int(parts[2])\n    elif len(parts) == 3 and parts[0] == "sell":\n        item, n = parts[1], int(parts[2])\n        if stock.get(item, 0) < n:\n            print("Not enough", item)\n        else:\n            stock[item] -= n\n    else:\n        print("Unknown command")',
             out="> add pens 10\n> add pads 4\n> sell pens 3\n> sell pads 9\nNot enough pads\n> show\npens: 7\npads: 4\n> quit", sample_lines=2,
             tests=[T("unknown item", "run_program('sell ink 1\\nquit\\n')", "> sell ink 1\nNot enough ink\n> quit", hidden=True), T("bad", "run_program('fly\\nquit\\n')", "> fly\nUnknown command\n> quit", hidden=True)],
             hints=["Split each command.", "stock.get(item, 0)"]),
    ],
    challenge=challenge("Intermediate", "Translate",
        "Translate a sentence word by word with the dictionary. Words not in it stay as they are, in square brackets:\n\n```\nEnglish: the cat eats fish\nle chat mange [fish]\n```",
        requirements=["Use get or in."], constraints=DCT + INP, starter='FRENCH = {"the": "le", "cat": "chat", "eats": "mange", "dog": "chien"}\n', stdin="the cat eats fish\n",
        solution='FRENCH = {"the": "le", "cat": "chat", "eats": "mange", "dog": "chien"}\nwords = []\nfor word in input("English: ").lower().split():\n    words.append(FRENCH.get(word, f"[{word}]"))\nprint(" ".join(words))',
        out="English: the cat eats fish\nle chat mange [fish]",
        tests=[T("all known", "run_program('The Dog\\n')", "English: The Dog\nle chien", hidden=True)],
        hints=["FRENCH.get(word, ...)", "\" \".join(words)"]),
)

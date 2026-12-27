"""Module 08, lessons 7-8: Data structure methods and Nested data structures."""
from lib import *

MTH = ["Use what you know so far plus list, dictionary and set methods.",
       "Spelling, spaces and capital letters in the output must match exactly."]
NST = ["Use what you know so far plus nested lists and dictionaries.",
       "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]

L7 = lesson(
    title="Data structure methods",
    minutes=45,
    objectives=[
        "Add items with `append`, `insert` and `extend`.",
        "Remove items with `remove`, `pop` and `clear`.",
        "Sort and reverse lists in place, and count items.",
        "Use dictionary methods: `keys`, `values`, `items`, `get`, `pop`, `update`, `setdefault`.",
        "Tell methods that change data from ones that return new data.",
    ],
    intro=P("""
        Each data structure comes with **methods**, built-in actions you call with a dot: `names.sort()`, `prices.update(...)`.

        Knowing a handful of them saves you writing loops, and knowing which ones **change** the data and which **return** something new saves you from the most common bugs.
    """),
    definition=P("""
        A **method** is a function that belongs to an object, called as `object.method(arguments)`.

        Most list methods change the list **in place** and return `None` (`append`, `sort`, `reverse`, `remove`...). Others return a value without changing anything (`count`, `index`, `copy`). `pop` does both: it removes an item **and** returns it.
    """),
    why=P("""
        - **Less code**: `nums.sort()` instead of writing a sorting loop.
        - **Clear intent**: `queue.pop(0)` says what it does.
        - **Fewer bugs**: knowing `sort()` returns `None` stops `x = x.sort()`.
    """),
    how=P("""
        **Lists**

        | Method | Effect | Returns |
        |---|---|---|
        | `append(x)` | add x at the end | None |
        | `insert(i, x)` | add x before index i | None |
        | `extend(seq)` | add every item of seq | None |
        | `remove(x)` | delete the first x (ValueError if none) | None |
        | `pop()` / `pop(i)` | delete the last / item i | the item |
        | `sort()` / `reverse()` | reorder in place | None |
        | `count(x)` / `index(x)` | look | a number |

        **Dictionaries**: `get(k, d)`, `keys()`, `values()`, `items()`, `pop(k, d)`, `update(other)`, `setdefault(k, d)`.

        **Sets**: `add`, `remove`, `discard`, `union`, `intersection`, `difference` (lesson 3).
    """),
    syntax=dict(
        code=D('''
            nums = [3, 1, 2]
            nums.append(5)          # [3, 1, 2, 5]
            nums.insert(0, 9)       # [9, 3, 1, 2, 5]
            last = nums.pop()       # last = 5
            nums.sort()             # [1, 2, 3, 9]
            ages = {"Ana": 14}
            ages.update({"Ben": 15})
        '''),
        notes=[
            "Methods are called with a dot.",
            "`insert` takes the position first.",
            "`pop` removes and returns.",
            "`sort` changes the list and returns None.",
        ],
    ),
    explanation=[
        dict(heading="Adding to lists", body=P("""
            ```
            x = [1, 2]
            x.append([3, 4])    # [1, 2, [3, 4]]  one item: a list
            x = [1, 2]
            x.extend([3, 4])    # [1, 2, 3, 4]    each item added
            x.insert(1, 99)     # [1, 99, 2, 3, 4]
            ```

            `append` adds one thing, whatever it is; `extend` unpacks a sequence.
        """)),
        dict(heading="Removing from lists", body=P("""
            ```
            x = ["a", "b", "c", "b"]
            x.remove("b")       # by value, the first one: ['a', 'c', 'b']
            item = x.pop(0)     # by index: item = 'a'
            x.clear()           # []
            ```

            `del x[i]` also removes by index, without returning the item.
        """)),
        dict(heading="Sorting and counting", body=P("""
            ```
            words = ["pear", "Apple", "fig"]
            words.sort()                    # ['Apple', 'fig', 'pear'] capitals first
            words.sort(key=str.lower)       # ignore case
            words.sort(key=len)             # by length
            words.sort(reverse=True)
            print(words.count("fig"))       # 1
            ```

            `sorted(x)` returns a new list and works on any iterable; `x.sort()` changes x.
        """)),
        dict(heading="Dictionary methods", body=P("""
            ```
            stock = {"pens": 4}
            stock.update({"pads": 2, "pens": 9})   # add or overwrite several
            n = stock.pop("pads", 0)               # remove, with a default
            stock.setdefault("ink", 0)             # add only if missing
            print(list(stock.keys()))              # ['pens', 'ink']
            ```
        """)),
        dict(heading="In place or new?", body=P("""
            | Changes the object, returns None | Returns something new |
            |---|---|
            | `x.sort()` | `sorted(x)` |
            | `x.reverse()` | `x[::-1]`, `reversed(x)` |
            | `x.append(v)` | `x + [v]` |
            | `d.update(e)` | `{**d, **e}` |

            Strings are immutable, so string methods (`upper`, `replace`...) always return a new string.
        """)),
    ],
    examples=[
        example("Building a queue", '''
            queue = ["Ana", "Ben"]
            queue.append("Cy")
            queue.insert(0, "VIP")
            served = queue.pop(0)
            print("Served:", served)
            print("Waiting:", queue)
        ''', "Served: VIP\nWaiting: ['Ana', 'Ben', 'Cy']", [
            "Two waiting.",
            "Join at the back.",
            "Jump to the front.",
            "Take from the front.",
            "Who was served.",
            "Who's left.",
        ]),
        example("append versus extend", '''
            a = [1, 2]
            b = [1, 2]
            a.append([3, 4])
            b.extend([3, 4])
            print(a, len(a))
            print(b, len(b))
        ''', "[1, 2, [3, 4]] 3\n[1, 2, 3, 4] 4", [
            "Two lists...",
            "...the same.",
            "One item added: a list.",
            "Two items added.",
            "Three items.",
            "Four items.",
        ]),
        example("Sorting keys", '''
            words = ["banana", "Fig", "apple", "kiwi"]
            words.sort()
            print(words)
            words.sort(key=str.lower)
            print(words)
            words.sort(key=len, reverse=True)
            print(words)
        ''', "['Fig', 'apple', 'banana', 'kiwi']\n['apple', 'banana', 'Fig', 'kiwi']\n['banana', 'apple', 'kiwi', 'Fig']", [
            "Mixed case.",
            "Capitals sort first.",
            "",
            "Ignore case.",
            "",
            "Longest first; equal lengths keep their order.",
            "",
        ]),
        example("Removing", '''
            tasks = ["email", "lunch", "call", "lunch"]
            tasks.remove("lunch")
            print(tasks, tasks.count("lunch"))
            done = tasks.pop()
            print(done, tasks)
        ''', "['email', 'call', 'lunch'] 1\nlunch ['email', 'call']", [
            "A repeated item.",
            "Removes the first only.",
            "One lunch left.",
            "Remove the last and keep it.",
            "What was popped and what's left.",
        ]),
        example("Dictionary methods", '''
            prices = {"tea": 1.5}
            prices.update({"coffee": 2.2, "tea": 1.6})
            prices.setdefault("cake", 2.75)
            prices.setdefault("tea", 0)
            removed = prices.pop("coffee")
            print(prices, removed)
        ''', "{'tea': 1.6, 'cake': 2.75} 2.2", [
            "One price.",
            "Add coffee, change tea.",
            "cake is missing, so added.",
            "tea exists, so unchanged.",
            "Remove coffee and keep its price.",
            "The result.",
        ]),
    ],
    applications=[
        dict(title="Queues", body="`append` to join, `pop(0)` to serve."),
        dict(title="Undo", body="`append` actions, `pop()` the last."),
        dict(title="Leaderboards", body="`sort(reverse=True)` after each game."),
        dict(title="Settings", body="`update` defaults with the user's choices."),
    ],
    comparison=dict(
        title="Ways to remove from a list",
        intro="With `x = ['a', 'b', 'c']`.",
        columns=["Code", "Removes", "Returns", "If missing"],
        rows=[
            ["`x.remove('b')`", "by value", "None", "ValueError"],
            ["`x.pop(1)`", "by index", "the item", "IndexError"],
            ["`del x[1]`", "by index", "(a statement)", "IndexError"],
            ["`x.clear()`", "everything", "None", "-"],
        ],
    ),
    mistakes=[
        mistake("Assigning sort's result", '''
            nums = nums.sort()      # nums is None
        ''', '''
            nums.sort()             # or: nums = sorted(nums)
        ''', "In-place methods return None."),
        mistake("append for many items", '''
            x.append([4, 5])        # adds one list
        ''', '''
            x.extend([4, 5])
        ''', "extend adds each item."),
        mistake("insert arguments the wrong way round", '''
            x.insert("new", 0)      # TypeError
        ''', '''
            x.insert(0, "new")
        ''', "Position first, then the item."),
        mistake("Removing while looping", '''
            for n in nums:
                if n < 0:
                    nums.remove(n)  # skips items
        ''', '''
            kept = []
            for n in nums:
                if n >= 0:
                    kept.append(n)
            nums = kept
        ''', "Changing a list while looping over it skips items. Build a new list."),
    ],
    best=[
        "Know which methods change the object and return None.",
        "Use `pop()` when you need the removed item.",
        "Use `sorted()` when you need to keep the original.",
        "Use `key=` to sort by something other than the item itself.",
        "Don't change a list while looping over it.",
    ],
    summary=[
        "Adding: `append`, `insert`, `extend`.",
        "Removing: `remove`, `pop`, `clear`, `del`.",
        "Ordering: `sort`, `reverse`; looking: `count`, `index`.",
        "Dictionaries: `get`, `items`, `pop`, `update`, `setdefault`.",
        "In-place methods return None.",
    ],
    quiz=[
        output('''
            x = [1, 2]
            x.extend([3])
            x.insert(0, 0)
            print(x)
        ''', ["[0, 1, 2, 3]", "[1, 2, 3, 0]", "[0, 1, 2, [3]]"], 0, "3 added at the end, 0 at the front.",
            whys={1: "insert(0, ...) puts it first.", 2: "extend adds the item, not the list."}, topic="Adding to lists"),
        output('''
            x = ["a", "b", "a"]
            x.remove("a")
            last = x.pop()
            print(x, last)
        ''', ["['b'] a", "['b', 'a'] a", "['a', 'b'] a"], 0, "remove deletes the first a; pop removes and returns the last a.",
            whys={1: "pop has removed the last a.", 2: "remove deletes the first a, not the last."}, topic="Removing from lists"),
        output('''
            x = [3, 1, 2]
            y = x.sort()
            print(y, x)
        ''', ["None [1, 2, 3]", "[1, 2, 3] [1, 2, 3]", "[1, 2, 3] [3, 1, 2]"], 0, "sort changes x and returns None.",
            whys={1: "sort returns None.", 2: "sort changes x itself."}, topic="In place or new?"),
        output('''
            d = {"a": 1}
            d.setdefault("a", 5)
            d.setdefault("b", 5)
            print(d)
        ''', ["{'a': 1, 'b': 5}", "{'a': 5, 'b': 5}", "{'b': 5}"], 0, "setdefault only adds missing keys.",
            whys={1: "a already exists, so it stays 1.", 2: "Nothing is removed."}, topic="Dictionary methods"),
        choice("Which removes the item at index 2 and gives it back?", ["x.pop(2)", "x.remove(2)", "del x[2]", "x.clear(2)"], 0,
               "pop removes by index and returns.",
               whys={1: "remove searches for the value 2.", 2: "del returns nothing.", 3: "clear takes no argument."}, topic="Removing from lists"),
        error('''
            nums = [1, 2, 3]
            nums.remove(2)
            nums.remove(5)
        ''', 2, "5 isn't in the list.", raises="ValueError", topic="Removing from lists"),
        blanks("Complete the code so it prints `['kiwi', 'fig']` (longest first).", '''
            words = ["fig", "kiwi"]
            words.sort(key=___, reverse=___)
            print(words)
        ''', ["len", "True", "str", "False"], ["len", "True"], "Sort by length, descending.", expect="['kiwi', 'fig']", topic="Sorting and counting"),
        match([["x.append(v)", "Adds one item at the end"], ["x.extend(s)", "Adds each item of s"], ["x.insert(i, v)", "Adds before index i"], ["x.pop()", "Removes and returns the last"]],
              prompt="Match each method to what it does.", topic="Adding to lists"),
        arrange("Arrange the lines so the program prints `[1, 2, 3]`.", ["nums = [3, 1]", "nums.append(2)", "nums.sort()", "print(nums)"],
                "Make, add, sort, print.", expect="[1, 2, 3]", topic="Sorting and counting"),
        write('Count how many times `"a"` appears in the list `["a", "b", "a", "c", "a"]` with a method and print it.', "3", '''
            letters = ["a", "b", "a", "c", "a"]
            print(letters.count("a"))
        ''', 'letters = ["a", "b", "a", "c", "a"]\nprint(letters.count("a"))', topic="Sorting and counting"),
    ],
    tasks=[
        task("easy", "Queue", "Add `Dee` to the back, `Zed` to the front, then serve (pop) the first person:\n\n```\nServed: Zed\n['Ana', 'Ben', 'Dee']\n```",
             requirements=["Use append, insert and pop."], constraints=MTH, starter='queue = ["Ana", "Ben"]\n',
             solution='queue = ["Ana", "Ben"]\nqueue.append("Dee")\nqueue.insert(0, "Zed")\nprint("Served:", queue.pop(0))\nprint(queue)', out="Served: Zed\n['Ana', 'Ben', 'Dee']", tests=[T("methods", "_calls('append') >= 1 and _calls('insert') >= 1 and _calls('pop') >= 1", True, hidden=True)], hints=["insert(0, ...)", "pop(0)"]),
        task("easy", "Extend", "Add all the new items to the basket with one method call:\n\n```\n['milk', 'eggs', 'jam', 'tea']\n```",
             requirements=["Use extend."], constraints=MTH, starter='basket = ["milk", "eggs"]\nNEW = ["jam", "tea"]\n',
             solution='basket = ["milk", "eggs"]\nNEW = ["jam", "tea"]\nbasket.extend(NEW)\nprint(basket)', out="['milk', 'eggs', 'jam', 'tea']", tests=[T("extend", "_calls('extend')", 1, hidden=True)], hints=["basket.extend(NEW)", "append would add a list inside."]),
        task("easy", "Sort in place", "Sort the scores highest first in place and print them:\n\n```\n[97, 88, 72, 64]\n```",
             requirements=["Use sort(reverse=True)."], constraints=MTH, starter="scores = [72, 97, 64, 88]\n",
             solution="scores = [72, 97, 64, 88]\nscores.sort(reverse=True)\nprint(scores)", out="[97, 88, 72, 64]", tests=[T("sort", "_calls('sort')", 1, hidden=True)], hints=["scores.sort(...)", "reverse=True"]),
        task("easy", "Count votes", "Print how many votes each option got using `count`:\n\n```\nyes: 3\nno: 2\n```",
             requirements=["Use count."], constraints=MTH, starter='VOTES = ["yes", "no", "yes", "yes", "no"]\n',
             solution='VOTES = ["yes", "no", "yes", "yes", "no"]\nprint("yes:", VOTES.count("yes"))\nprint("no:", VOTES.count("no"))', out="yes: 3\nno: 2", tests=[T("count", "_calls('count')", 2, hidden=True)], hints=["count returns how many times a value appears.", "VOTES.count(\"yes\")"]),
        task("easy", "Update prices", "Use `update` to change tea to 1.6 and add juice at 1.9, then print the dictionary:\n\n```\n{'tea': 1.6, 'coffee': 2.2, 'juice': 1.9}\n```",
             requirements=["One update call."], constraints=MTH, starter='prices = {"tea": 1.5, "coffee": 2.2}\n',
             solution='prices = {"tea": 1.5, "coffee": 2.2}\nprices.update({"tea": 1.6, "juice": 1.9})\nprint(prices)', out="{'tea': 1.6, 'coffee': 2.2, 'juice': 1.9}", tests=[T("update", "_calls('update')", 1, hidden=True)], hints=["prices.update({...})", "Existing keys are overwritten."]),
        task("intermediate", "To-do list", "Process commands until `quit`: `add TASK`, `done TASK` (remove it, or print `No such task`), `list` (numbered from 1):\n\n```\n> add shop\n> add cook\n> done shop\n> done swim\nNo such task\n> list\n1. cook\n> quit\n```",
             requirements=["Use append, remove and enumerate."], constraints=MTH + INP, starter="", stdin="add shop\nadd cook\ndone shop\ndone swim\nlist\nquit\n",
             solution='tasks = []\nwhile True:\n    command = input("> ")\n    if command == "quit":\n        break\n    if command == "list":\n        for n, t in enumerate(tasks, start=1):\n            print(f"{n}. {t}")\n    elif command.startswith("add "):\n        tasks.append(command[4:])\n    elif command.startswith("done "):\n        t = command[5:]\n        if t in tasks:\n            tasks.remove(t)\n        else:\n            print("No such task")',
             out="> add shop\n> add cook\n> done shop\n> done swim\nNo such task\n> list\n1. cook\n> quit", sample_lines=2,
             tests=[T("empty list", "run_program('list\\nquit\\n')", "> list\n> quit", hidden=True), T("spaces", "run_program('add walk dog\\nlist\\nquit\\n')", "> add walk dog\n> list\n1. walk dog\n> quit", hidden=True)], hints=["command[4:] is the task.", "Check in before remove."]),
        task("intermediate", "Undo stack", "Read words until `done`; the word `undo` removes the last word added (or prints `Nothing to undo`). Print the final sentence:\n\n```\nWord: I\nWord: like\nWord: cheese\nWord: undo\nWord: tea\nWord: done\nI like tea\n```",
             requirements=["Use append and pop()."], constraints=MTH + INP, starter="", stdin="I\nlike\ncheese\nundo\ntea\ndone\n",
             solution='words = []\nwhile True:\n    w = input("Word: ")\n    if w == "done":\n        break\n    if w == "undo":\n        if words:\n            words.pop()\n        else:\n            print("Nothing to undo")\n    else:\n        words.append(w)\nprint(" ".join(words))',
             out="Word: I\nWord: like\nWord: cheese\nWord: undo\nWord: tea\nWord: done\nI like tea", sample_lines=2,
             tests=[T("empty undo", "run_program('undo\\ndone\\n')", "Word: undo\nNothing to undo\nWord: done\n", hidden=True)], hints=["pop() removes the last.", "Check the list isn't empty."]),
        task("intermediate", "Sort names properly", "Sort the names ignoring case, then by length (shortest first, ties keep alphabetical order):\n\n```\n['amy', 'Ben', 'carla', 'Dan']\n['amy', 'Ben', 'Dan', 'carla']\n```",
             requirements=["Use sort with key=str.lower, then key=len."], constraints=MTH, starter='names = ["carla", "Ben", "amy", "Dan"]\n',
             solution='names = ["carla", "Ben", "amy", "Dan"]\nnames.sort(key=str.lower)\nprint(names)\nnames.sort(key=len)\nprint(names)', out="['amy', 'Ben', 'carla', 'Dan']\n['amy', 'Ben', 'Dan', 'carla']", hints=["key=str.lower", "Sorting is stable, so the second sort keeps ties in order."]),
        task("intermediate", "Group by first letter", "Use `setdefault` to group words by their first letter:\n\n```\n{'a': ['apple', 'avocado'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}\n```",
             requirements=["Use setdefault(...).append(...)."], constraints=MTH, starter='WORDS = ["apple", "banana", "avocado", "cherry", "blueberry"]\n',
             solution='WORDS = ["apple", "banana", "avocado", "cherry", "blueberry"]\ngroups = {}\nfor w in WORDS:\n    groups.setdefault(w[0], []).append(w)\nprint(groups)', out="{'a': ['apple', 'avocado'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}", tests=[T("setdefault", "_calls('setdefault') >= 1", True, hidden=True)], hints=["setdefault returns the list.", "groups.setdefault(w[0], []).append(w)"]),
        task("intermediate", "Remove all copies", "Remove every `0` from the list without changing it while you loop over it: use `count` and `remove` in a while loop:\n\n```\n[3, 5, 2]\n```",
             requirements=["while x.count(0) > 0 or while 0 in x."], constraints=MTH, starter="nums = [0, 3, 0, 5, 0, 2]\n",
             solution="nums = [0, 3, 0, 5, 0, 2]\nwhile 0 in nums:\n    nums.remove(0)\nprint(nums)", out="[3, 5, 2]", tests=[T("while", "_has('While')", True, hidden=True)], hints=["while 0 in nums:", "nums.remove(0)"]),
        task("advanced", "Merge settings", "Start from the defaults, apply the user's settings read as `key=value` until `done`, then print each setting sorted by key. Unknown keys print `Unknown setting KEY` and are ignored:\n\n```\nSetting: theme=dark\nSetting: size=12\nSetting: done\nlanguage: en\nsize: 12\ntheme: dark\n```",
             requirements=["Copy the defaults first; use update or assignment."], constraints=MTH + INP, starter='DEFAULTS = {"theme": "light", "size": "14", "language": "en"}\n', stdin="theme=dark\nsize=12\ndone\n",
             solution='DEFAULTS = {"theme": "light", "size": "14", "language": "en"}\nsettings = DEFAULTS.copy()\nwhile True:\n    line = input("Setting: ")\n    if line == "done":\n        break\n    key, value = line.split("=")\n    if key in settings:\n        settings[key] = value\n    else:\n        print("Unknown setting", key)\nfor key in sorted(settings):\n    print(f"{key}: {settings[key]}")',
             out="Setting: theme=dark\nSetting: size=12\nSetting: done\nlanguage: en\nsize: 12\ntheme: dark", sample_lines=2,
             tests=[T("unknown", "run_program('font=arial\\ndone\\n')", "Setting: font=arial\nUnknown setting font\nSetting: done\nlanguage: en\nsize: 14\ntheme: light", hidden=True)], hints=["settings = DEFAULTS.copy()", "sorted(settings) gives keys in order."]),
        task("advanced", "Pop the extremes", "Repeatedly remove the largest and smallest numbers (with `max`, `min` and `remove`) until one or none is left, printing each pair:\n\n```\nNumbers: 5 1 9 3 7\n9 1\n7 3\nMiddle: 5\n```\n\nIf none is left print `No middle`.",
             requirements=["Use remove."], constraints=MTH + INP, starter="", stdin="5 1 9 3 7\n",
             solution='nums = []\nfor part in input("Numbers: ").split():\n    nums.append(int(part))\nwhile len(nums) > 1:\n    hi = max(nums)\n    nums.remove(hi)\n    lo = min(nums)\n    nums.remove(lo)\n    print(hi, lo)\nif nums:\n    print("Middle:", nums[0])\nelse:\n    print("No middle")',
             out="Numbers: 5 1 9 3 7\n9 1\n7 3\nMiddle: 5",
             tests=[T("even", "run_program('1 2 3 4\\n')", "Numbers: 1 2 3 4\n4 1\n3 2\nNo middle", hidden=True)], hints=["while len(nums) > 1:", "remove the max, then the min."]),
        task("advanced", "Inventory pop", "Process `sell ITEM` commands until `done`. Selling removes the item from the dictionary with `pop(item, None)` and prints its price, or `ITEM not in stock`. Print the remaining items at the end:\n\n```\n> sell lamp\nSold lamp for £25\n> sell lamp\nlamp not in stock\n> done\nLeft: ['chair', 'rug']\n```",
             requirements=["Use pop with a default."], constraints=MTH + INP, starter='stock = {"lamp": 25, "chair": 40, "rug": 60}\n', stdin="sell lamp\nsell lamp\ndone\n",
             solution='stock = {"lamp": 25, "chair": 40, "rug": 60}\nwhile True:\n    command = input("> ")\n    if command == "done":\n        break\n    item = command[5:]\n    price = stock.pop(item, None)\n    if price is None:\n        print(item, "not in stock")\n    else:\n        print(f"Sold {item} for £{price}")\nprint("Left:", list(stock.keys()))',
             out="> sell lamp\nSold lamp for £25\n> sell lamp\nlamp not in stock\n> done\nLeft: ['chair', 'rug']", sample_lines=2,
             tests=[T("all", "run_program('sell rug\\nsell chair\\nsell lamp\\ndone\\n').split(chr(10))[-1]", "Left: []", hidden=True), T("pop", "_calls('pop') >= 1", True, hidden=True)], hints=["stock.pop(item, None)", "list(stock.keys())"]),
        task("debugging", "Fix: sort returns None", "This prints `None`. Fix it:\n\n```\n[1, 2, 3]\n```",
             requirements=["Keep sort()."], constraints=MTH, starter="nums = [3, 1, 2]\nnums = nums.sort()\nprint(nums)\n",
             solution="nums = [3, 1, 2]\nnums.sort()\nprint(nums)", out="[1, 2, 3]", hints=["sort() returns None.", "Don't assign its result."]),
        task("debugging", "Fix: a list inside a list", "The basket ends up with a list inside it. Fix it so the items are added one by one:\n\n```\n['bread', 'jam', 'butter']\n```",
             requirements=["Keep one method call."], constraints=MTH, starter='basket = ["bread"]\nbasket.append(["jam", "butter"])\nprint(basket)\n',
             solution='basket = ["bread"]\nbasket.extend(["jam", "butter"])\nprint(basket)', out="['bread', 'jam', 'butter']", hints=["append adds one item.", "Use extend."]),
        task("real-world", "Playlist manager", "Process commands until `quit`: `add SONG`, `next` (play and remove the first song, or `Playlist empty`), `top SONG` (move or add it to the front), `show`:\n\n```\n> add Rain\n> add Sun\n> top Wind\n> show\nWind, Rain, Sun\n> next\nPlaying Wind\n> top Sun\n> show\nSun, Rain\n> quit\n```",
             requirements=["Use append, insert, remove and pop."], constraints=MTH + INP, starter="", stdin="add Rain\nadd Sun\ntop Wind\nshow\nnext\ntop Sun\nshow\nquit\n",
             solution='songs = []\nwhile True:\n    command = input("> ")\n    if command == "quit":\n        break\n    if command == "show":\n        print(", ".join(songs))\n    elif command == "next":\n        if songs:\n            print("Playing", songs.pop(0))\n        else:\n            print("Playlist empty")\n    elif command.startswith("add "):\n        songs.append(command[4:])\n    elif command.startswith("top "):\n        song = command[4:]\n        if song in songs:\n            songs.remove(song)\n        songs.insert(0, song)',
             out="> add Rain\n> add Sun\n> top Wind\n> show\nWind, Rain, Sun\n> next\nPlaying Wind\n> top Sun\n> show\nSun, Rain\n> quit", sample_lines=2,
             tests=[T("empty", "run_program('next\\nquit\\n')", "> next\nPlaylist empty\n> quit", hidden=True)], hints=["pop(0) plays the first.", "remove, then insert(0, ...)."]),
    ],
    challenge=challenge("Intermediate", "Leaderboard",
        "Read `name score` lines until `done`. A name can appear many times; keep each player's best score. Print the top three as `1. Name score`, highest first (ties alphabetical):\n\n```\nResult: Ana 40\nResult: Ben 55\nResult: Ana 70\nResult: Cy 55\nResult: done\n1. Ana 70\n2. Ben 55\n3. Cy 55\n```",
        requirements=["Use a dictionary and sort with a key."], constraints=MTH + INP, starter="", stdin="Ana 40\nBen 55\nAna 70\nCy 55\ndone\n",
        solution='best = {}\nwhile True:\n    line = input("Result: ")\n    if line == "done":\n        break\n    name, score = line.split()\n    score = int(score)\n    if score > best.get(name, -1):\n        best[name] = score\nnames = sorted(best)\nnames.sort(key=best.get, reverse=True)\nfor n, name in enumerate(names[:3], start=1):\n    print(f"{n}. {name} {best[name]}")',
        out="Result: Ana 40\nResult: Ben 55\nResult: Ana 70\nResult: Cy 55\nResult: done\n1. Ana 70\n2. Ben 55\n3. Cy 55", sample_lines=2,
        tests=[T("one", "run_program('Zed 1\\ndone\\n').split(chr(10))[-1]", "1. Zed 1", hidden=True)],
        hints=["Keep the best per name.", "Sort alphabetically, then by score (stable)."]),
)

L8 = lesson(
    title="Nested data structures",
    minutes=45,
    objectives=[
        "Build lists of lists, lists of dictionaries and dictionaries of lists.",
        "Read nested values with chained indexes like `grid[1][2]`.",
        "Loop over nested structures with nested loops.",
        "Change values deep inside a structure.",
        "Choose a nested shape that fits the data.",
    ],
    intro=P("""
        Real data has layers. A class has students; each student has a name and several marks. A game board has rows; each row has squares.

        Because lists and dictionaries can hold **any** value, they can hold other lists and dictionaries. That's how you model almost anything.
    """),
    definition=P("""
        A **nested data structure** is a collection whose items are themselves collections:

        ```
        grid = [[1, 2, 3], [4, 5, 6]]                 # list of lists
        students = [{"name": "Ana", "age": 14},
                    {"name": "Ben", "age": 15}]       # list of dicts
        marks = {"Ana": [72, 85], "Ben": [64, 90]}    # dict of lists
        ```

        You reach inside by chaining indexes and keys, one layer at a time: `grid[1][2]`, `students[0]["name"]`, `marks["Ben"][-1]`.
    """),
    why=P("""
        - **Tables**: rows and columns as a list of lists.
        - **Records**: a list of dictionaries is like a spreadsheet with named columns.
        - **Groups**: a dictionary of lists groups items under a key.
        - **Real formats**: JSON from websites is exactly this: nested dicts and lists.
    """),
    how=P("""
        Read chained indexes left to right. In `students[1]["age"]`, `students[1]` is a dictionary, and `["age"]` looks inside it.

        A nested loop visits every inner item:

        ```
        for row in grid:
            for value in row:
                print(value)
        ```

        **Copying warning**: `[[0] * 3] * 2` makes two references to the **same** inner list, so changing one row changes both. Build rows in a loop instead (or with a comprehension, next lesson).
    """),
    syntax=dict(
        code=D('''
            grid = [[1, 2, 3], [4, 5, 6]]
            print(grid[1][2])             # 6
            grid[0][0] = 9
            students = [{"name": "Ana", "marks": [72, 85]}]
            print(students[0]["marks"][1])  # 85
            students[0]["marks"].append(90)
        '''),
        notes=[
            "A list whose items are lists.",
            "Row first, then column.",
            "Assign deep inside.",
            "Chain keys and indexes in order.",
        ],
    ),
    explanation=[
        dict(heading="Lists of lists", body=P("""
            ```
            board = [
                ["X", "O", "X"],
                [" ", "X", "O"],
                ["O", " ", "X"],
            ]
            print(board[0])       # ['X', 'O', 'X'], the first row
            print(board[2][0])    # O, row 2, column 0
            ```

            `len(board)` is the number of rows; `len(board[0])` the number of columns.
        """)),
        dict(heading="Lists of dictionaries", body=P("""
            ```
            books = [
                {"title": "Dune", "year": 1965},
                {"title": "Emma", "year": 1815},
            ]
            for book in books:
                print(book["title"], book["year"])
            ```

            Each dictionary is one record; the keys are the column names.
        """)),
        dict(heading="Dictionaries of lists and dictionaries", body=P("""
            ```
            marks = {"Ana": [72, 85], "Ben": [64]}
            marks["Ben"].append(90)
            school = {"9A": {"tutor": "Mr Lee", "size": 28}}
            print(school["9A"]["tutor"])
            ```
        """)),
        dict(heading="Looping through layers", body=P("""
            ```
            for name, scores in marks.items():
                total = 0
                for s in scores:
                    total += s
                print(name, total)
            ```

            One loop per layer. Use `enumerate` when you need row and column numbers.
        """)),
        dict(heading="Shared inner lists", body=P("""
            ```
            bad = [[0] * 3] * 2
            bad[0][0] = 1
            print(bad)            # [[1, 0, 0], [1, 0, 0]]  both rows changed!

            good = []
            for _ in range(2):
                good.append([0] * 3)
            ```

            `.copy()` only copies the outer layer; inner lists are still shared.
        """)),
    ],
    examples=[
        example("A grid", '''
            grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
            print(grid[1])
            print(grid[2][0], grid[0][-1])
            for row in grid:
                print(row[0], row[1], row[2])
        ''', "[4, 5, 6]\n7 3\n1 2 3\n4 5 6\n7 8 9", [
            "Three rows of three.",
            "The middle row.",
            "Bottom-left and top-right.",
            "Each row...",
            "...printed with spaces.",
        ]),
        example("Records", '''
            pets = [
                {"name": "Rex", "type": "dog", "age": 4},
                {"name": "Tom", "type": "cat", "age": 7},
            ]
            for pet in pets:
                print(f"{pet['name']} the {pet['type']} is {pet['age']}")
            pets[1]["age"] += 1
            print(pets[1])
        ''', "Rex the dog is 4\nTom the cat is 7\n{'name': 'Tom', 'type': 'cat', 'age': 8}", [
            "A list...",
            "...of dictionaries.",
            "",
            "",
            "Each record.",
            "Read fields by key.",
            "Change a value deep inside.",
            "The updated record.",
        ]),
        example("Marks per student", '''
            marks = {"Ana": [72, 85], "Ben": [64, 90, 70]}
            marks["Ana"].append(91)
            for name, scores in marks.items():
                print(name, scores, "average", sum(scores) / len(scores))
        ''', "Ana [72, 85, 91] average 82.66666666666667\nBen [64, 90, 70] average 74.66666666666667", [
            "A dictionary of lists.",
            "Add to Ana's list.",
            "Each student and their list.",
            "Work out the average.",
        ]),
        example("Row and column numbers", '''
            seats = [["A", "-"], ["-", "B"]]
            for r, row in enumerate(seats):
                for c, seat in enumerate(row):
                    if seat != "-":
                        print(seat, "at row", r, "column", c)
        ''', "A at row 0 column 0\nB at row 1 column 1", [
            "A 2 by 2 plan.",
            "Each row with its number.",
            "Each seat with its number.",
            "Taken?",
            "Where.",
        ]),
        example("The shared-row trap", '''
            bad = [[0] * 2] * 2
            bad[0][0] = 5
            good = []
            for _ in range(2):
                good.append([0] * 2)
            good[0][0] = 5
            print(bad, good)
        ''', "[[5, 0], [5, 0]] [[5, 0], [0, 0]]", [
            "Two references to one row.",
            "Changes 'both' rows.",
            "Build rows separately.",
            "",
            "A new row each time.",
            "Only one row changes.",
            "Compare.",
        ]),
    ],
    applications=[
        dict(title="Games", body="Boards and maps as grids."),
        dict(title="Spreadsheets", body="Rows of records with named fields."),
        dict(title="JSON", body="Web APIs send nested dicts and lists."),
        dict(title="School systems", body="Classes → students → marks."),
    ],
    comparison=dict(
        title="Choosing a nested shape",
        intro="Store the same marks three ways.",
        columns=["Shape", "Example", "Good for"],
        rows=[
            ["list of lists", "`[[\"Ana\", 72], [\"Ben\", 64]]`", "grids, simple tables"],
            ["list of dicts", "`[{\"name\": \"Ana\", \"mark\": 72}]`", "records with named fields"],
            ["dict of lists", "`{\"Ana\": [72, 85]}`", "looking up by name"],
            ["dict of dicts", "`{\"Ana\": {\"form\": \"9B\"}}`", "look-up plus named fields"],
        ],
    ),
    mistakes=[
        mistake("Column before row", '''
            grid = [[1, 2, 3], [4, 5, 6]]
            print(grid[2][1])      # IndexError: only 2 rows
        ''', '''
            grid = [[1, 2, 3], [4, 5, 6]]
            print(grid[1][2])      # row 1, column 2
        ''', "The first index picks the row."),
        mistake("Repeating a row with *", '''
            board = [[" "] * 3] * 3
        ''', '''
            board = []
            for _ in range(3):
                board.append([" "] * 3)
        ''', "* repeats a reference to the same row."),
        mistake("Indexing a dict by position", '''
            students = [{"name": "Ana"}]
            print(students[0][0])     # KeyError: 0
        ''', '''
            students = [{"name": "Ana"}]
            print(students[0]["name"])
        ''', "Dictionaries use keys, not positions."),
        mistake("Forgetting a layer", '''
            marks = {"Ana": [72, 85]}
            print(sum(marks))          # TypeError
        ''', '''
            marks = {"Ana": [72, 85]}
            print(sum(marks["Ana"]))
        ''', "Reach the list before using it."),
    ],
    best=[
        "Pick the shape that matches how you'll look data up.",
        "Use descriptive keys in records.",
        "Use one loop per layer, with clear names (`row`, `cell`).",
        "Build grids row by row, never with `[[...] * n] * m`.",
        "Print intermediate layers when you get lost.",
    ],
    summary=[
        "Collections can contain collections.",
        "Chain indexes and keys: `grid[r][c]`, `records[i][\"key\"]`.",
        "Use nested loops to visit every item.",
        "You can change values deep inside mutable structures.",
        "Beware shared inner lists.",
    ],
    quiz=[
        output('''
            grid = [[1, 2], [3, 4], [5, 6]]
            print(grid[2][0], len(grid), len(grid[0]))
        ''', ["5 3 2", "2 3 2", "5 2 3"], 0, "Row 2, column 0 is 5; three rows of two.",
            whys={1: "grid[2][0] is the start of the last row.", 2: "There are 3 rows and 2 columns."}, topic="Lists of lists"),
        output('''
            people = [{"name": "Ana", "age": 14}, {"name": "Ben", "age": 15}]
            print(people[1]["name"], people[0]["age"])
        ''', ["Ben 14", "Ana 15", "Ben 15"], 0, "Second record's name, first record's age.",
            whys={1: "Index 1 is Ben.", 2: "people[0] is Ana, aged 14."}, topic="Lists of dictionaries"),
        output('''
            marks = {"Ana": [70, 80]}
            marks["Ana"].append(90)
            print(len(marks), len(marks["Ana"]))
        ''', ["1 3", "3 3", "1 2"], 0, "One key; its list has three items.",
            whys={1: "The dictionary still has one key.", 2: "90 was appended."}, topic="Dictionaries of lists and dictionaries"),
        output('''
            rows = [[0] * 2] * 2
            rows[0][1] = 7
            print(rows)
        ''', ["[[0, 7], [0, 7]]", "[[0, 7], [0, 0]]", "[[7, 7], [0, 0]]"], 0, "Both rows are the same list.",
            whys={1: "* repeated one row reference.", 2: "Column 1 changed, in the shared row."}, topic="Shared inner lists"),
        choice('How do you read 85 from `s = {"Ana": {"marks": [72, 85]}}`?', ['s["Ana"]["marks"][1]', 's["marks"]["Ana"][1]', 's["Ana"][1]', 's[0]["marks"][1]'], 0,
               "Key, key, index, in that order.",
               whys={1: "The outer key is the name.", 2: "s['Ana'] is a dict, not a list.", 3: "s has no key 0."}, topic="Dictionaries of lists and dictionaries"),
        error('''
            grid = [[1, 2, 3], [4, 5, 6]]
            print(grid[1][2])
            print(grid[2][1])
        ''', 2, "There is no row 2.", raises="IndexError", topic="Lists of lists"),
        blanks("Complete the code so it prints the total of every number.", '''
            grid = [[1, 2], [3, 4]]
            total = 0
            for row in ___:
                for n in ___:
                    total += n
            print(total)
        ''', ["grid", "row", "n", "total"], ["grid", "row"], "Outer loop over rows, inner over each row.", expect="10", topic="Looping through layers"),
        match([['g[0]', "The first row"], ['g[0][1]', "Row 0, column 1"], ['len(g)', "The number of rows"], ['len(g[0])', "The number of columns"]],
              prompt="For a grid g, match each expression to its meaning.", topic="Lists of lists"),
        arrange("Arrange the lines so the program prints `Ana 14`.", ['people = [{"name": "Ana", "age": 14}]', "for p in people:", '    print(p["name"], p["age"])'],
                "List of records, loop, print fields.", expect="Ana 14", topic="Lists of dictionaries"),
        write('Create `marks = {"Ben": [60, 70]}`, append 80 to Ben\'s marks, and print the list.', "[60, 70, 80]", '''
            marks = {"Ben": [60, 70]}
            marks["Ben"].append(80)
            print(marks["Ben"])
        ''', 'marks = {"Ben": [60, 70]}\nmarks["Ben"].append(80)\nprint(marks["Ben"])', topic="Dictionaries of lists and dictionaries"),
    ],
    tasks=[
        task("easy", "Read the grid", "Print the centre value and the bottom-right value:\n\n```\nCentre: 5\nBottom right: 9\n```",
             requirements=["Use two indexes."], constraints=NST, starter="GRID = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]\n",
             solution='GRID = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]\nprint("Centre:", GRID[1][1])\nprint("Bottom right:", GRID[-1][-1])', out="Centre: 5\nBottom right: 9", hints=["GRID[1][1]", "GRID[-1][-1]"]),
        task("easy", "Record fields", "Print each book's title and year:\n\n```\nDune (1965)\nEmma (1815)\n```",
             requirements=["Loop over the list of dictionaries."], constraints=NST, starter='BOOKS = [{"title": "Dune", "year": 1965}, {"title": "Emma", "year": 1815}]\n',
             solution='BOOKS = [{"title": "Dune", "year": 1965}, {"title": "Emma", "year": 1815}]\nfor book in BOOKS:\n    print(f"{book[\'title\']} ({book[\'year\']})")', out="Dune (1965)\nEmma (1815)", hints=["for book in BOOKS:", "book[\"title\"]"]),
        task("easy", "Add a mark", "Append 88 to Ben's marks and print his list and the number of students:\n\n```\n[64, 90, 88]\nStudents: 2\n```",
             requirements=["Append through the key."], constraints=NST, starter='marks = {"Ana": [72, 85], "Ben": [64, 90]}\n',
             solution='marks = {"Ana": [72, 85], "Ben": [64, 90]}\nmarks["Ben"].append(88)\nprint(marks["Ben"])\nprint("Students:", len(marks))', out="[64, 90, 88]\nStudents: 2", hints=["marks[\"Ben\"].append(88)", "len(marks) counts keys."]),
        task("easy", "Change a cell", "Put an `X` in the middle of the board and print each row joined with `|`:\n\n```\nO|.|.\n.|X|.\n.|.|O\n```",
             requirements=["Assign board[1][1]."], constraints=NST, starter='board = [["O", ".", "."], [".", ".", "."], [".", ".", "O"]]\n',
             solution='board = [["O", ".", "."], [".", ".", "."], [".", ".", "O"]]\nboard[1][1] = "X"\nfor row in board:\n    print("|".join(row))', out="O|.|.\n.|X|.\n.|.|O", hints=["board[1][1] = \"X\"", "\"|\".join(row)"]),
        task("easy", "Row totals", "Print the total of each row:\n\n```\n6\n15\n24\n```",
             requirements=["Loop over rows."], constraints=NST, starter="GRID = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]\n",
             solution="GRID = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]\nfor row in GRID:\n    print(sum(row))", out="6\n15\n24", hints=["for row in GRID:", "sum(row)"]),
        task("intermediate", "Column totals", "Print the total of each column using nested loops over indexes:\n\n```\n12\n15\n18\n```",
             requirements=["Outer loop over columns."], constraints=NST, starter="GRID = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]\n",
             solution="GRID = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]\nfor c in range(len(GRID[0])):\n    total = 0\n    for r in range(len(GRID)):\n        total += GRID[r][c]\n    print(total)", out="12\n15\n18", hints=["for c in range(len(GRID[0])):", "GRID[r][c]"]),
        task("intermediate", "Averages", "Print each student's average (1 decimal) and the best student:\n\n```\nAna: 78.5\nBen: 81.3\nCy: 60.0\nBest: Ben\n```",
             requirements=["Loop over items()."], constraints=NST, starter='MARKS = {"Ana": [72, 85], "Ben": [64, 90, 90], "Cy": [60]}\n',
             solution='MARKS = {"Ana": [72, 85], "Ben": [64, 90, 90], "Cy": [60]}\nbest = None\nbest_avg = 0\nfor name, scores in MARKS.items():\n    avg = sum(scores) / len(scores)\n    print(f"{name}: {avg:.1f}")\n    if best is None or avg > best_avg:\n        best, best_avg = name, avg\nprint("Best:", best)', out="Ana: 78.5\nBen: 81.3\nCy: 60.0\nBest: Ben", hints=["sum(scores) / len(scores)", "Track the best."]),
        task("intermediate", "Filter records", "Ask for a type and print the names of matching pets, or `None found`:\n\n```\nType: cat\nTom\nMia\n```",
             requirements=["Loop over the list of dictionaries."], constraints=NST + INP, starter='PETS = [{"name": "Rex", "type": "dog"}, {"name": "Tom", "type": "cat"}, {"name": "Mia", "type": "cat"}]\n', stdin="cat\n",
             solution='PETS = [{"name": "Rex", "type": "dog"}, {"name": "Tom", "type": "cat"}, {"name": "Mia", "type": "cat"}]\nkind = input("Type: ").lower()\nfound = False\nfor pet in PETS:\n    if pet["type"] == kind:\n        print(pet["name"])\n        found = True\nif not found:\n    print("None found")', out="Type: cat\nTom\nMia",
             tests=[T("none", "run_program('fish\\n')", "Type: fish\nNone found", hidden=True)], hints=["pet[\"type\"] == kind", "A found flag."]),
        task("intermediate", "Make a grid", "Ask for rows and columns and build a grid of zeros row by row, then set the top-left to 1 and print each row:\n\n```\nRows: 2\nColumns: 3\n[1, 0, 0]\n[0, 0, 0]\n```",
             requirements=["Don't use [[0] * c] * r."], constraints=NST + INP, starter="", stdin="2\n3\n",
             solution='r = int(input("Rows: "))\nc = int(input("Columns: "))\ngrid = []\nfor _ in range(r):\n    grid.append([0] * c)\ngrid[0][0] = 1\nfor row in grid:\n    print(row)', out="Rows: 2\nColumns: 3\n[1, 0, 0]\n[0, 0, 0]", sample_lines=2,
             tests=[T("three rows", "run_program('3\\n1\\n')", "Rows: 3\nColumns: 1\n[1]\n[0]\n[0]", hidden=True)], hints=["Append a new row each time.", "grid[0][0] = 1"]),
        task("intermediate", "Count in a grid", "Count how many times each symbol appears on the board, in a dictionary:\n\n```\n{'X': 4, 'O': 3, ' ': 2}\n```",
             requirements=["Nested loops and get()."], constraints=NST, starter='BOARD = [["X", "O", "X"], [" ", "X", "O"], ["O", " ", "X"]]\n',
             solution='BOARD = [["X", "O", "X"], [" ", "X", "O"], ["O", " ", "X"]]\ncounts = {}\nfor row in BOARD:\n    for cell in row:\n        counts[cell] = counts.get(cell, 0) + 1\nprint(counts)', out="{'X': 4, 'O': 3, ' ': 2}", hints=["for row in BOARD: for cell in row:", "counts.get(cell, 0) + 1"]),
        task("advanced", "Winner check", "Check rows, columns and both diagonals of the tic-tac-toe board for three in a row and print the winner, or `No winner`:\n\n```\nWinner: X\n```",
             requirements=["Check all 8 lines."], constraints=NST, starter='BOARD = [["X", "O", "O"], [" ", "X", "O"], ["O", " ", "X"]]\n',
             solution='BOARD = [["X", "O", "O"], [" ", "X", "O"], ["O", " ", "X"]]\nlines = []\nfor i in range(3):\n    lines.append(BOARD[i])\n    lines.append([BOARD[0][i], BOARD[1][i], BOARD[2][i]])\nlines.append([BOARD[0][0], BOARD[1][1], BOARD[2][2]])\nlines.append([BOARD[0][2], BOARD[1][1], BOARD[2][0]])\nwinner = None\nfor line in lines:\n    if line[0] != " " and line[0] == line[1] == line[2]:\n        winner = line[0]\n        break\nif winner:\n    print("Winner:", winner)\nelse:\n    print("No winner")', out="Winner: X", hints=["Collect rows, columns and diagonals as lists.", "line[0] == line[1] == line[2]"]),
        task("advanced", "Class report", "Read students as `name mark mark ...` until `done` into a list of dictionaries with keys `name` and `marks`, then print a report with each average (1 decimal) and whether they passed (average 50+):\n\n```\nStudent: Ana 72 85\nStudent: Ben 40 52\nStudent: done\nAna: 78.5 pass\nBen: 46.0 fail\nClass average: 62.2\n```\n\n(The class average is of all marks together.)",
             requirements=["A list of dicts with a marks list."], constraints=NST + INP, starter="", stdin="Ana 72 85\nBen 40 52\ndone\n",
             solution='students = []\nwhile True:\n    line = input("Student: ")\n    if line == "done":\n        break\n    parts = line.split()\n    marks = []\n    for p in parts[1:]:\n        marks.append(int(p))\n    students.append({"name": parts[0], "marks": marks})\nall_marks = []\nfor s in students:\n    avg = sum(s["marks"]) / len(s["marks"])\n    result = "pass" if avg >= 50 else "fail"\n    print(f"{s[\'name\']}: {avg:.1f} {result}")\n    all_marks.extend(s["marks"])\nif all_marks:\n    print(f"Class average: {sum(all_marks) / len(all_marks):.1f}")',
             out="Student: Ana 72 85\nStudent: Ben 40 52\nStudent: done\nAna: 78.5 pass\nBen: 46.0 fail\nClass average: 62.2", sample_lines=2,
             tests=[T("none", "run_program('done\\n')", "Student: done", hidden=True), T("boundary", "run_program('Cy 50\\ndone\\n')", "Student: Cy 50\nStudent: done\nCy: 50.0 pass\nClass average: 50.0", hidden=True)], hints=["parts[0] is the name; parts[1:] the marks.", "extend collects every mark."]),
        task("advanced", "Neighbour count", "For the cell at a row and column the user gives, count how many of its up-to-8 neighbours are `#` (stay inside the grid):\n\n```\nRow: 1\nColumn: 1\nNeighbours: 3\n```",
             requirements=["Loop over dr and dc from -1 to 1."], constraints=NST + INP, starter='GRID = [["#", ".", "."], [".", ".", "#"], ["#", ".", "."]]\n', stdin="1\n1\n",
             solution='GRID = [["#", ".", "."], [".", ".", "#"], ["#", ".", "."]]\nr = int(input("Row: "))\nc = int(input("Column: "))\ncount = 0\nfor dr in (-1, 0, 1):\n    for dc in (-1, 0, 1):\n        if dr == 0 and dc == 0:\n            continue\n        nr, nc = r + dr, c + dc\n        if 0 <= nr < len(GRID) and 0 <= nc < len(GRID[0]) and GRID[nr][nc] == "#":\n            count += 1\nprint("Neighbours:", count)', out="Row: 1\nColumn: 1\nNeighbours: 3", sample_lines=2,
             tests=[T("corner", "run_program('0\\n0\\n')", "Row: 0\nColumn: 0\nNeighbours: 0", hidden=True), T("edge", "run_program('0\\n1\\n')", "Row: 0\nColumn: 1\nNeighbours: 2", hidden=True)], hints=["Skip dr == dc == 0.", "Check the bounds before indexing."]),
        task("debugging", "Fix: shared rows", "Setting one cell changes every row. Fix how the grid is built:\n\n```\n[1, 0]\n[0, 0]\n[0, 0]\n```",
             requirements=["Keep 3 rows of 2."], constraints=NST, starter="grid = [[0] * 2] * 3\ngrid[0][0] = 1\nfor row in grid:\n    print(row)\n",
             solution="grid = []\nfor _ in range(3):\n    grid.append([0] * 2)\ngrid[0][0] = 1\nfor row in grid:\n    print(row)", out="[1, 0]\n[0, 0]\n[0, 0]", tests=[T("not shared", "'] * 3' not in _SOURCE", True, hidden=True)], hints=["* shares one row.", "Append a new row in a loop."]),
        task("debugging", "Fix: wrong layer", "This raises a KeyError. Fix it to print Ana's form:\n\n```\n9B\n```",
             requirements=["Keep the dictionary."], constraints=NST, starter='school = {"Ana": {"form": "9B", "age": 14}}\nprint(school["form"]["Ana"])\n',
             solution='school = {"Ana": {"form": "9B", "age": 14}}\nprint(school["Ana"]["form"])', out="9B", hints=["The outer key is the name.", "school[\"Ana\"][\"form\"]"]),
        task("real-world", "Cinema seat map", "Seats are a grid of `.` (free) and `X` (taken). Read bookings as `row col` (from 1) until `done`, then print the map with row numbers and the number of free seats. Taken seats print `Taken`, outside the grid `No such seat`:\n\n```\nSeat: 1 2\nSeat: 1 2\nTaken\nSeat: 5 1\nNo such seat\nSeat: done\n1 .X..\n2 ..X.\nFree: 6\n```",
             requirements=["Change the nested list in place."], constraints=NST + INP, starter='seats = [[".", ".", ".", "."], [".", ".", "X", "."]]\n', stdin="1 2\n1 2\n5 1\ndone\n",
             solution='seats = [[".", ".", ".", "."], [".", ".", "X", "."]]\nwhile True:\n    text = input("Seat: ")\n    if text == "done":\n        break\n    r, c = text.split()\n    r, c = int(r) - 1, int(c) - 1\n    if not (0 <= r < len(seats) and 0 <= c < len(seats[0])):\n        print("No such seat")\n    elif seats[r][c] == "X":\n        print("Taken")\n    else:\n        seats[r][c] = "X"\nfree = 0\nfor n, row in enumerate(seats, start=1):\n    print(n, "".join(row))\n    free += row.count(".")\nprint("Free:", free)',
             out="Seat: 1 2\nSeat: 1 2\nTaken\nSeat: 5 1\nNo such seat\nSeat: done\n1 .X..\n2 ..X.\nFree: 6", sample_lines=2,
             tests=[T("nothing", "run_program('done\\n')", "Seat: done\n1 ....\n2 ..X.\nFree: 7", hidden=True)], hints=["Subtract 1 from row and column.", "row.count(\".\")"]),
    ],
    challenge=challenge("Intermediate", "Transpose",
        "Read a grid of numbers line by line until a line `done`, then print it transposed (rows become columns):\n\n```\nRow: 1 2 3\nRow: 4 5 6\nRow: done\n1 4\n2 5\n3 6\n```",
        requirements=["Build a new nested list."], constraints=NST + INP, starter="", stdin="1 2 3\n4 5 6\ndone\n",
        solution='grid = []\nwhile True:\n    line = input("Row: ")\n    if line == "done":\n        break\n    grid.append(line.split())\nresult = []\nfor c in range(len(grid[0])):\n    col = []\n    for row in grid:\n        col.append(row[c])\n    result.append(col)\nfor row in result:\n    print(" ".join(row))',
        out="Row: 1 2 3\nRow: 4 5 6\nRow: done\n1 4\n2 5\n3 6", sample_lines=2,
        tests=[T("single", "run_program('7 8\\ndone\\n')", "Row: 7 8\nRow: done\n7\n8", hidden=True)],
        hints=["Column c of the old grid is row c of the new one.", "for c in range(len(grid[0])):"]),
)

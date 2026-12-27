"""Module 14, lessons 1-2: Iterators and Generators."""
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD

ISGEN = "__import__('inspect').isgeneratorfunction"

L1 = lesson(
    title="Iterators",
    minutes=40,
    objectives=[
        "Tell an iterable from an iterator.",
        "Step through values by hand with `iter()` and `next()`.",
        "Recognise `StopIteration` and what it means.",
        "Explain how a for loop works underneath.",
        "Write an iterator class with `__iter__` and `__next__`.",
    ],
    intro=P("""
        You've looped over lists, strings, dictionaries, files and ranges with the same `for` loop. How can one loop work with so many different things?

        The answer is the **iterator protocol**: a tiny agreement between `for` and the object it loops over. Once you understand it, you can make your own objects loopable, and you're ready for generators in the next lesson.
    """),
    definition=P("""
        - An **iterable** is anything you can loop over: lists, strings, ranges, files. `iter(x)` gives you an iterator for it.
        - An **iterator** hands out values one at a time. `next(it)` gives the next value; when there are none left it raises `StopIteration`.

        ```
        it = iter([10, 20])
        next(it)    # 10
        next(it)    # 20
        next(it)    # StopIteration
        ```
    """),
    why=P("""
        - **One loop for everything**: every iterable works with `for`, `sum`, `list`, `max` and more.
        - **Memory**: an iterator produces values as needed, instead of holding them all at once.
        - **Your own types**: a Playlist or a Countdown can be looped over like a list.
    """),
    how=P("""
        1. Call `iter(iterable)` to get an iterator.
        2. Call `next(iterator)` to get each value.
        3. Stop when `StopIteration` is raised (a for loop does this for you).
        4. To make your own iterator, write a class with `__iter__` (returning self) and `__next__` (returning the next value or raising StopIteration).
    """),
    syntax=dict(
        code=D('''
            letters = iter("hi")
            print(next(letters))
            print(next(letters))
            print(next(letters, "done"))
        '''),
        notes=[
            "Get an iterator from a string.",
            "h",
            "i",
            "A default instead of StopIteration: done",
        ],
    ),
    explanation=[
        dict(heading="Iterables and iterators", body=P("""
            A list is **iterable**: it can give out iterators. An **iterator** remembers where it's up to.

            ```
            nums = [1, 2, 3]
            it = iter(nums)      # an iterator over nums
            ```

            You can make many iterators from one list, each with its own position. An iterator itself can only be used once.
        """)),
        dict(heading="iter() and next()", body=P("""
            ```
            it = iter(["a", "b"])
            next(it)             # 'a'
            next(it)             # 'b'
            next(it, None)       # None: the default stops the error
            ```

            Iterators also work in any place that takes an iterable: `list(it)` collects what's left.
        """)),
        dict(heading="StopIteration", body=P("""
            When an iterator runs out, `next()` raises `StopIteration`. It isn't really an error: it's the signal "no more values". After that, the iterator stays empty:

            ```
            it = iter([1])
            list(it)    # [1]
            list(it)    # []: already used up
            ```
        """)),
        dict(heading="How for loops work", body=P("""
            ```
            for x in items:
                print(x)
            ```

            is really:

            ```
            it = iter(items)
            while True:
                try:
                    x = next(it)
                except StopIteration:
                    break
                print(x)
            ```
        """)),
        dict(heading="Writing an iterator class", body=P("""
            ```
            class Countdown:
                def __init__(self, start):
                    self.current = start
                def __iter__(self):
                    return self
                def __next__(self):
                    if self.current <= 0:
                        raise StopIteration
                    self.current -= 1
                    return self.current + 1
            ```

            `for n in Countdown(3)` gives 3, 2, 1.
        """)),
    ],
    examples=[
        example("Stepping by hand", '''
            colours = ["red", "green", "blue"]
            it = iter(colours)
            print(next(it))
            print(next(it))
            print(list(it))
        ''', "red\ngreen\n['blue']", [
            "A list: an iterable.",
            "An iterator over it.",
            "The first value.",
            "The second.",
            "list() collects what's left.",
        ]),
        example("Catching StopIteration", '''
            it = iter([7])
            print(next(it))
            try:
                next(it)
            except StopIteration:
                print("No more values")
        ''', "7\nNo more values", [
            "An iterator with one value.",
            "Take it.",
            "Try for another...",
            "...there isn't one.",
            "The signal is caught.",
            "Say so.",
        ]),
        example("A for loop written out", '''
            it = iter("abc")
            letters = []
            while True:
                try:
                    ch = next(it)
                except StopIteration:
                    break
                letters.append(ch.upper())
            print(" ".join(letters))
        ''', "A B C", [
            "What for does first.",
            "Collect results here.",
            "Repeat...",
            "...try to get a value...",
            "...the next one.",
            "When they run out...",
            "...stop.",
            "The loop body.",
            "Join them up.",
        ]),
        example("Iterators are used once", '''
            nums = [1, 2, 3]
            it = iter(nums)
            print(sum(it), sum(it), sum(nums))
        ''', "6 0 6", [
            "A list.",
            "One iterator.",
            "The first sum uses it up; the list can be looped again.",
        ]),
        example("An iterator class", '''
            class Countdown:
                def __init__(self, start):
                    self.current = start

                def __iter__(self):
                    return self

                def __next__(self):
                    if self.current <= 0:
                        raise StopIteration
                    self.current -= 1
                    return self.current + 1

            for n in Countdown(3):
                print(n)
            print(list(Countdown(2)))
        ''', "3\n2\n1\n[2, 1]", [
            "The class.",
            "Constructor.",
            "Where to start.",
            "iter() calls this...",
            "...the object is its own iterator.",
            "next() calls this.",
            "Out of values?",
            "Signal the end.",
            "Move down.",
            "Hand out the value before the step.",
            "A for loop works on it.",
            "Each value.",
            "So does list().",
        ]),
    ],
    applications=[
        dict(title="Files", body="A file is an iterator over its lines: huge files are read one line at a time."),
        dict(title="Data streams", body="Sensor readings or log lines arrive one by one."),
        dict(title="Your own collections", body="A Playlist class that works with for, list() and sum()."),
        dict(title="Built-in tools", body="enumerate, zip, map and reversed all return iterators."),
    ],
    comparison=dict(
        title="Iterable versus iterator",
        intro="Related, but not the same.",
        columns=["", "Iterable (e.g. a list)", "Iterator"],
        rows=[
            ["Get values with", "a for loop or iter()", "next()"],
            ["Remembers its position", "no", "yes"],
            ["Loop over it twice", "yes", "no: it's used up"],
            ["Needs", "__iter__", "__iter__ and __next__"],
        ],
    ),
    mistakes=[
        mistake("Calling next() on a list", '''
            next([1, 2, 3])          # TypeError: 'list' object is not an iterator
        ''', '''
            next(iter([1, 2, 3]))
        ''', "A list is iterable, not an iterator: call iter() first."),
        mistake("Reusing a used-up iterator", '''
            it = iter(data)
            total = sum(it)
            count = len(list(it))    # 0!
        ''', '''
            total = sum(data)
            count = len(data)
        ''', "An iterator can only be gone through once."),
        mistake("Forgetting StopIteration in __next__", '''
            def __next__(self):
                self.n -= 1
                return self.n        # never ends
        ''', '''
            def __next__(self):
                if self.n <= 0:
                    raise StopIteration
                self.n -= 1
                return self.n
        ''', "Without StopIteration, a for loop runs forever."),
        mistake("__iter__ that doesn't return anything", '''
            def __iter__(self):
                pass                 # TypeError: iter() returned non-iterator
        ''', '''
            def __iter__(self):
                return self
        ''', "An iterator class returns itself from __iter__."),
    ],
    best=[
        "Use for loops: they handle iter, next and StopIteration for you.",
        "Use next(it, default) when running out is normal.",
        "Remember that iterators are used up; keep the list if you need it again.",
        "Make classes iterable when looping over them is natural.",
        "Reach for generators (next lesson) for simpler iterators.",
    ],
    summary=[
        "Iterables can be looped over; iterators hand out values one at a time.",
        "iter() makes an iterator; next() takes the next value.",
        "StopIteration means there are no more values.",
        "A for loop calls iter() once, then next() until StopIteration.",
        "An iterator class needs __iter__ and __next__.",
    ],
    quiz=[
        output('''
            it = iter([5, 6, 7])
            next(it)
            print(next(it), list(it))
        ''', ["6 [7]", "5 [6, 7]", "6 [5, 6, 7]"], 0, "Each next() moves on; list() takes what's left.",
            whys={1: "The first next() already took 5.", 2: "list() starts where the iterator is up to."}, topic="iter() and next()"),
        output('''
            it = iter("ab")
            print(next(it), next(it), next(it, "-"))
        ''', ["a b -", "a b None", "StopIteration"], 0, "The default is returned when nothing is left.",
            whys={1: "The default given is '-'.", 2: "A default stops the error."}, topic="iter() and next()"),
        output('''
            nums = [1, 2]
            it = iter(nums)
            print(list(it), list(it), list(nums))
        ''', ["[1, 2] [] [1, 2]", "[1, 2] [1, 2] [1, 2]", "[] [] [1, 2]"], 0, "An iterator is used up; the list isn't.",
            whys={1: "The second list(it) finds nothing left.", 2: "The first list(it) gets both values."}, topic="StopIteration"),
        output('''
            class Two:
                def __init__(self):
                    self.n = 0
                def __iter__(self):
                    return self
                def __next__(self):
                    if self.n == 2:
                        raise StopIteration
                    self.n += 1
                    return self.n * 10
            print(list(Two()))
        ''', ["[10, 20]", "[0, 10]", "[10, 20, 30]"], 0, "Two values, then StopIteration.",
            whys={1: "n goes up before it's used.", 2: "It stops when n reaches 2."}, topic="Writing an iterator class"),
        choice("What does a for loop do first with the thing it loops over?", ["Calls iter() on it", "Calls next() on it", "Calls len() on it", "Copies it"], 0,
               "Then it calls next() until StopIteration.", whys={1: "That comes after iter().", 2: "Many iterables have no length.", 3: "Nothing is copied."}, topic="How for loops work"),
        choice("Which is true of an iterator?", ["It remembers its position and is used up once", "It can be looped over any number of times", "It always holds every value in memory", "It must be a list"], 0,
               "An iterator goes forward only.", whys={1: "That's a list.", 2: "It produces values as needed.", 3: "Many kinds of object are iterators."}, topic="Iterables and iterators"),
        error('''
            scores = [4, 8, 6]
            first = next(scores)
            print(first)
        ''', 1, "A list isn't an iterator: call iter(scores) first.", raises="TypeError", topic="Iterables and iterators"),
        blanks("Complete the code so it prints `x` then `y`.", '''
            it = ___(["x", "y"])
            print(___(it))
            print(next(it))
        ''', ["iter", "next", "list", "len"], ["iter", "next"], "iter() makes the iterator; next() takes values.", expect="x\ny", topic="iter() and next()"),
        match([["iter(x)", "Gets an iterator"], ["next(it)", "Takes the next value"], ["StopIteration", "Signals the end"], ["__next__", "The method next() calls"]],
              prompt="Match each piece to what it does.", topic="StopIteration"),
        arrange("Arrange the lines so they print `a` and `b`, like a for loop does.", ["it = iter(\"ab\")", "while True:", "    try:", "        ch = next(it)", "    except StopIteration:", "        break", "    print(ch)"],
                "iter once, then next until StopIteration.", expect="a\nb", topic="How for loops work"),
        write("Make an iterator over `[3, 1, 4]`, take one value with next(), and print the sum of the values that are left: `5`.", "5", '''
            it = iter([3, 1, 4])
            next(it)
            print(sum(it))
        ''', "sum() takes what's left in the iterator.", topic="iter() and next()"),
    ],
    tasks=[
        task("easy", "Step through", "Make an iterator over DAYS and use next() three times to print:\n\n```\nMon\nTue\nWed\n```",
             requirements=["Use iter() and next(); no loops."], constraints=MOD, starter='DAYS = ["Mon", "Tue", "Wed", "Thu"]\n',
             solution='DAYS = ["Mon", "Tue", "Wed", "Thu"]\nit = iter(DAYS)\nprint(next(it))\nprint(next(it))\nprint(next(it))', out="Mon\nTue\nWed",
             tests=[T("no loops", "not _has('For') and not _has('While') and _calls('next') >= 3", True, hidden=True)], hints=["it = iter(DAYS)", "print(next(it)) three times."]),
        task("easy", "First and the rest", "Use an iterator to separate the header from the data rows:\n\n```\nHeader: name,score\nRows: ['Ana,9', 'Bo,7']\n```",
             requirements=["Take the header with next(), the rest with list()."], constraints=MOD, starter='LINES = ["name,score", "Ana,9", "Bo,7"]\n',
             solution='LINES = ["name,score", "Ana,9", "Bo,7"]\nit = iter(LINES)\nprint("Header:", next(it))\nprint("Rows:", list(it))', out="Header: name,score\nRows: ['Ana,9', 'Bo,7']",
             tests=[T("next", "_calls('next') >= 1 and _calls('iter') >= 1", True, hidden=True)], hints=["next(it) takes the first line.", "list(it) takes the rest."]),
        task("easy", "A safe default", "Use next() with a default so the program prints `none left` instead of crashing:\n\n```\n1\nnone left\n```",
             requirements=["No try/except."], constraints=MOD, starter="it = iter([1])\n",
             solution='it = iter([1])\nprint(next(it, "none left"))\nprint(next(it, "none left"))', out="1\nnone left",
             tests=[T("no try", "not _has('Try')", True, hidden=True)], hints=["next(it, default)", "The default is returned when nothing is left."]),
        task("easy", "Catch the end", "Take values from the iterator with next() inside a while loop, adding them up, and stop on StopIteration:\n\n```\nTotal: 15\n```",
             requirements=["Use try/except StopIteration; no for loop."], constraints=MOD, starter="it = iter([4, 5, 6])\n",
             solution='it = iter([4, 5, 6])\ntotal = 0\nwhile True:\n    try:\n        total += next(it)\n    except StopIteration:\n        break\nprint("Total:", total)', out="Total: 15",
             tests=[T("structure", "not _has('For') and 'StopIteration' in _SOURCE", True, hidden=True)], hints=["while True: with try/except inside.", "break when StopIteration is raised."]),
        task("easy", "Used up", "Show that an iterator can only be used once:\n\n```\nFirst pass: [1, 2, 3]\nSecond pass: []\nThe list still has 3 items\n```",
             requirements=["Use one iterator twice."], constraints=MOD, starter="NUMS = [1, 2, 3]\n",
             solution='NUMS = [1, 2, 3]\nit = iter(NUMS)\nprint("First pass:", list(it))\nprint("Second pass:", list(it))\nprint("The list still has", len(NUMS), "items")', out="First pass: [1, 2, 3]\nSecond pass: []\nThe list still has 3 items",
             tests=[T("iter", "_calls('iter') == 1", True, hidden=True)], hints=["list(it) twice.", "The list itself is unchanged."]),
        task("intermediate", "Countdown class", "Write an iterator class `Countdown(start)` that gives start, start−1, … 1. Print each, then `Lift off!`:\n\n```\n3\n2\n1\nLift off!\n```",
             requirements=["Write __iter__ and __next__."], constraints=MOD, starter="",
             solution='class Countdown:\n    def __init__(self, start):\n        self.current = start\n\n    def __iter__(self):\n        return self\n\n    def __next__(self):\n        if self.current <= 0:\n            raise StopIteration\n        self.current -= 1\n        return self.current + 1\n\n\nfor n in Countdown(3):\n    print(n)\nprint("Lift off!")', out="3\n2\n1\nLift off!",
             tests=[T("values", "[list(Countdown(4)), list(Countdown(0))]", [[4, 3, 2, 1], []], hidden=True)], hints=["__iter__ returns self.", "Raise StopIteration when current reaches 0."]),
        task("intermediate", "Even numbers", "Write `Evens(limit)`, an iterator giving the even numbers from 0 up to and including limit:\n\n```\n[0, 2, 4, 6, 8, 10]\nSum: 30\n```",
             requirements=["Write __iter__ and __next__."], constraints=MOD, starter="",
             solution='class Evens:\n    def __init__(self, limit):\n        self.limit = limit\n        self.n = 0\n\n    def __iter__(self):\n        return self\n\n    def __next__(self):\n        if self.n > self.limit:\n            raise StopIteration\n        value = self.n\n        self.n += 2\n        return value\n\n\nprint(list(Evens(10)))\nprint("Sum:", sum(Evens(10)))', out="[0, 2, 4, 6, 8, 10]\nSum: 30",
             tests=[T("odd limit", "list(Evens(5))", [0, 2, 4], hidden=True)], hints=["Keep the next value in self.n.", "Stop when it's over the limit."]),
        task("intermediate", "Pairs of lines", "Use one iterator and next() to read LINES two at a time (a name, then a score), printing each pair:\n\n```\nAna scored 9\nBo scored 7\nCy scored 8\n```",
             requirements=["Loop over the iterator and call next() inside the loop for the score."], constraints=MOD, starter='LINES = ["Ana", "9", "Bo", "7", "Cy", "8"]\n',
             solution='LINES = ["Ana", "9", "Bo", "7", "Cy", "8"]\nit = iter(LINES)\nfor name in it:\n    score = next(it)\n    print(name, "scored", score)', out="Ana scored 9\nBo scored 7\nCy scored 8",
             tests=[T("next in loop", "_calls('next') >= 1 and _calls('iter') >= 1", True, hidden=True)], hints=["for name in it: takes one value...", "...and next(it) takes the following one."]),
        task("intermediate", "Cycle through", "Write `Cycle(items, times)`, an iterator that goes through items again and again until it has given `times` values:\n\n```\nred green blue red green blue red\n```",
             requirements=["Use % to wrap around."], constraints=MOD, starter="",
             solution='class Cycle:\n    def __init__(self, items, times):\n        self.items = items\n        self.times = times\n        self.count = 0\n\n    def __iter__(self):\n        return self\n\n    def __next__(self):\n        if self.count >= self.times:\n            raise StopIteration\n        value = self.items[self.count % len(self.items)]\n        self.count += 1\n        return value\n\n\nprint(" ".join(Cycle(["red", "green", "blue"], 7)))', out="red green blue red green blue red",
             tests=[T("cycle", "list(Cycle([1, 2], 3))", [1, 2, 1], hidden=True)], hints=["self.items[self.count % len(self.items)]", "Count how many values you've given."]),
        task("intermediate", "A loopable playlist", "Make `Playlist` iterable by giving it an `__iter__` that returns `iter(self.songs)`. Then loop over it and use `list()` and `\"Song B\" in`:\n\n```\n1. Song A\n2. Song B\n3. Song C\nSongs: ['Song A', 'Song B', 'Song C']\nHas Song B: True\n```",
             requirements=["Playlist doesn't need __next__."], constraints=MOD, starter="class Playlist:\n    def __init__(self, songs):\n        self.songs = list(songs)\n\n\np = Playlist([\"Song A\", \"Song B\", \"Song C\"])\n",
             solution='class Playlist:\n    def __init__(self, songs):\n        self.songs = list(songs)\n\n    def __iter__(self):\n        return iter(self.songs)\n\n\np = Playlist(["Song A", "Song B", "Song C"])\nfor n, song in enumerate(p, start=1):\n    print(f"{n}. {song}")\nprint("Songs:", list(p))\nprint("Has Song B:", "Song B" in p)',
             out="1. Song A\n2. Song B\n3. Song C\nSongs: ['Song A', 'Song B', 'Song C']\nHas Song B: True", tests=[T("twice", "(lambda p: [list(p), list(p)])(Playlist('ab'))", [["a", "b"], ["a", "b"]], hidden=True)], hints=["return iter(self.songs)", "A new iterator each time means it can be looped again."]),
        task("advanced", "Range of my own", "Write `MyRange(start, stop, step=1)`, an iterator class that works like range() for positive and negative steps (ValueError `step can't be 0` for 0):\n\n```\n[0, 1, 2, 3]\n[10, 7, 4, 1]\n[]\nError: step can't be 0\n```",
             requirements=["Don't use range()."], constraints=MOD, starter="",
             solution='class MyRange:\n    def __init__(self, start, stop, step=1):\n        if step == 0:\n            raise ValueError("step can\'t be 0")\n        self.current = start\n        self.stop = stop\n        self.step = step\n\n    def __iter__(self):\n        return self\n\n    def __next__(self):\n        if (self.step > 0 and self.current >= self.stop) or (self.step < 0 and self.current <= self.stop):\n            raise StopIteration\n        value = self.current\n        self.current += self.step\n        return value\n\n\nprint(list(MyRange(0, 4)))\nprint(list(MyRange(10, 0, -3)))\nprint(list(MyRange(5, 1)))\ntry:\n    MyRange(1, 5, 0)\nexcept ValueError as e:\n    print("Error:", e)',
             out="[0, 1, 2, 3]\n[10, 7, 4, 1]\n[]\nError: step can't be 0", tests=[T("like range", "all(list(MyRange(a, b, c)) == list(range(a, b, c)) for a, b, c in [(0, 10, 3), (5, -5, -2), (3, 3, 1), (-4, 4, 4)])", True, hidden=True), T("no range", "_calls('range') == 0", True, hidden=True)], hints=["The stop test depends on the sign of step.", "Hand out the value before stepping."]),
        task("advanced", "Words from lines", "Write `WordIterator(lines)` that gives every word from a list of lines, one at a time, skipping empty lines. Print the words and how many there were:\n\n```\nthe cat sat on the mat\n6 words\n```",
             requirements=["Keep track of the line and the word position."], constraints=MOD, starter='LINES = ["the cat", "", "sat on", "the mat"]\n',
             solution='class WordIterator:\n    def __init__(self, lines):\n        self.lines = lines\n        self.line = 0\n        self.words = []\n\n    def __iter__(self):\n        return self\n\n    def __next__(self):\n        while not self.words:\n            if self.line >= len(self.lines):\n                raise StopIteration\n            self.words = self.lines[self.line].split()\n            self.line += 1\n        return self.words.pop(0)\n\n\nLINES = ["the cat", "", "sat on", "the mat"]\nwords = list(WordIterator(LINES))\nprint(" ".join(words))\nprint(len(words), "words")',
             out="the cat sat on the mat\n6 words", tests=[T("edges", "[list(WordIterator([])), list(WordIterator(['', '  ', 'a b', ''])), list(WordIterator(['x']))]", [[], ["a", "b"], ["x"]], hidden=True)], hints=["Keep a list of the current line's words.", "When it's empty, move on to the next line."]),
        task("advanced", "Fibonacci iterator", "Write `Fibonacci(limit)` giving Fibonacci numbers (1, 1, 2, 3, 5, …) that are at most limit. Print them and how many are even:\n\n```\n1 1 2 3 5 8 13 21 34 55 89\nEven: 3\n```",
             requirements=["Keep the last two numbers as attributes."], constraints=MOD, starter="",
             solution='class Fibonacci:\n    def __init__(self, limit):\n        self.limit = limit\n        self.a, self.b = 1, 1\n\n    def __iter__(self):\n        return self\n\n    def __next__(self):\n        if self.a > self.limit:\n            raise StopIteration\n        value = self.a\n        self.a, self.b = self.b, self.a + self.b\n        return value\n\n\nnums = list(Fibonacci(100))\nprint(" ".join(str(n) for n in nums))\nprint("Even:", sum(1 for n in nums if n % 2 == 0))',
             out="1 1 2 3 5 8 13 21 34 55 89\nEven: 3", tests=[T("small", "[list(Fibonacci(0)), list(Fibonacci(2))]", [[], [1, 1, 2]], hidden=True)], hints=["self.a, self.b = self.b, self.a + self.b", "Stop when the next value is over the limit."]),
        task("debugging", "Fix: list is not an iterator", "The program calls next() on a list. Make an iterator first:\n\n```\nFirst: apple\nSecond: banana\n```",
             requirements=["Keep the next() calls."], constraints=MOD, starter='FRUIT = ["apple", "banana", "cherry"]\nprint("First:", next(FRUIT))\nprint("Second:", next(FRUIT))\n',
             solution='FRUIT = ["apple", "banana", "cherry"]\nit = iter(FRUIT)\nprint("First:", next(it))\nprint("Second:", next(it))', out="First: apple\nSecond: banana", hints=["next() needs an iterator.", "it = iter(FRUIT)"]),
        task("debugging", "Fix: never-ending iterator", "`Steps.__next__` never raises StopIteration, so the loop never ends, and `__iter__` returns nothing. Fix both:\n\n```\n1\n2\n3\n```",
             requirements=["Keep the class."], constraints=MOD, starter='class Steps:\n    def __init__(self, n):\n        self.n = n\n        self.i = 0\n\n    def __iter__(self):\n        pass\n\n    def __next__(self):\n        self.i += 1\n        return self.i\n\n\nfor s in Steps(3):\n    print(s)\n',
             solution='class Steps:\n    def __init__(self, n):\n        self.n = n\n        self.i = 0\n\n    def __iter__(self):\n        return self\n\n    def __next__(self):\n        if self.i >= self.n:\n            raise StopIteration\n        self.i += 1\n        return self.i\n\n\nfor s in Steps(3):\n    print(s)', out="1\n2\n3", hints=["__iter__ must return self.", "Raise StopIteration once i reaches n."]),
        task("real-world", "Paged results", "Write `Pager(items, size)`, an iterator that gives one **page** (a list of up to size items) at a time. Ask for a page size and print each page:\n\n```\nItems per page: 3\nPage 1: Ana, Bo, Cy\nPage 2: Dee, Eli, Fay\nPage 3: Gus\n```",
             requirements=["Use slicing in __next__."], constraints=MOD + INP, stdin="3\n", starter='NAMES = ["Ana", "Bo", "Cy", "Dee", "Eli", "Fay", "Gus"]\n',
             solution='class Pager:\n    def __init__(self, items, size):\n        self.items = items\n        self.size = size\n        self.start = 0\n\n    def __iter__(self):\n        return self\n\n    def __next__(self):\n        if self.start >= len(self.items):\n            raise StopIteration\n        page = self.items[self.start:self.start + self.size]\n        self.start += self.size\n        return page\n\n\nNAMES = ["Ana", "Bo", "Cy", "Dee", "Eli", "Fay", "Gus"]\nsize = int(input("Items per page: "))\nfor n, page in enumerate(Pager(NAMES, size), start=1):\n    print(f"Page {n}: {\', \'.join(page)}")',
             out="Items per page: 3\nPage 1: Ana, Bo, Cy\nPage 2: Dee, Eli, Fay\nPage 3: Gus", sample_lines=2,
             tests=[T("size 5", "run_program('5\\n').split(chr(10))[1:]", ["Page 1: Ana, Bo, Cy, Dee, Eli", "Page 2: Fay, Gus"], hidden=True), T("pager", "list(Pager([1, 2, 3, 4], 2))", [[1, 2], [3, 4]], hidden=True)], hints=["self.items[self.start:self.start + self.size]", "enumerate numbers the pages."]),
    ],
    challenge=challenge("Intermediate", "Letter by letter",
        "Write `Letters(text)`, an iterator that gives only the letters of text, in upper case, skipping everything else. Print them joined with dashes:\n\n```\nH-I-T-H-E-R-E\n```",
        requirements=["Skip non-letters inside __next__."], constraints=MOD, starter="",
        solution='class Letters:\n    def __init__(self, text):\n        self.text = text\n        self.i = 0\n\n    def __iter__(self):\n        return self\n\n    def __next__(self):\n        while self.i < len(self.text):\n            ch = self.text[self.i]\n            self.i += 1\n            if ch.isalpha():\n                return ch.upper()\n        raise StopIteration\n\n\nprint("-".join(Letters("Hi, there!")))',
        out="H-I-T-H-E-R-E", tests=[T("letters", "[list(Letters('a1 b')), list(Letters('42!'))]", [["A", "B"], []], hidden=True)],
        hints=["Loop inside __next__ until you find a letter.", "Raise StopIteration when the text runs out."]),
)


L2 = lesson(
    title="Generators",
    minutes=45,
    objectives=[
        "Write generator functions with `yield`.",
        "Explain how a generator pauses and resumes.",
        "Write generator expressions.",
        "Use generators to work lazily, one value at a time.",
        "Write infinite generators and take just what you need.",
    ],
    intro=P("""
        The Countdown iterator in the last lesson needed a class, `__iter__`, `__next__` and StopIteration. A **generator** does the same job in four lines:

        ```
        def countdown(n):
            while n > 0:
                yield n
                n -= 1
        ```

        Generators are the simplest way to make iterators, and they let programs handle huge or endless streams of data without running out of memory.
    """),
    definition=P("""
        A **generator function** is a function that contains `yield`. Calling it doesn't run the body: it returns a **generator**, an iterator. Each `next()` runs the body until the next `yield`, hands out that value and pauses there.

        ```
        def two():
            yield "a"
            yield "b"

        list(two())     # ['a', 'b']
        ```
    """),
    why=P("""
        - **Short**: no class, no StopIteration to raise by hand.
        - **Lazy**: values are made only when asked for, so memory stays small.
        - **Pipelines**: generators can feed each other, like stages on a production line.
    """),
    how=P("""
        1. Write a function that uses `yield value` instead of building and returning a list.
        2. Call it to get a generator.
        3. Loop over it, or use `next()`, `list()`, `sum()` and friends.
        4. For quick cases, write a generator expression: `(x * x for x in nums)`.
        5. When the function ends, the generator stops (StopIteration is raised for you).
    """),
    syntax=dict(
        code=D('''
            def squares(n):
                for i in range(1, n + 1):
                    yield i * i

            print(list(squares(4)))
            print(sum(x for x in squares(4) if x > 5))
        '''),
        notes=[
            "A generator function.",
            "Each turn of the loop...",
            "...hands out one value and pauses.",
            "[1, 4, 9, 16]",
            "A generator expression filtering it: 25",
        ],
    ),
    explanation=[
        dict(heading="yield", body=P("""
            `yield` hands a value to whoever asked, then **pauses** the function. The next `next()` carries on from the line after the yield, with every local variable just as it was.

            `return` ends a generator; any code after the last yield runs before StopIteration.
        """)),
        dict(heading="Generator functions", body=P("""
            ```
            def evens(limit):
                n = 0
                while n <= limit:
                    yield n
                    n += 2
            ```

            Calling `evens(10)` runs **none** of the body yet. It returns a generator object that you loop over. Each call makes a fresh generator.
        """)),
        dict(heading="Generator expressions", body=P("""
            Like a list comprehension, but with round brackets:

            ```
            squares = (n * n for n in range(5))      # a generator
            total = sum(n * n for n in range(5))     # brackets of the call are enough
            ```

            Use them when you only loop over the values once.
        """)),
        dict(heading="Lazy evaluation", body=P("""
            A list comprehension builds every value at once. A generator builds each value only when asked:

            ```
            big = [n * n for n in range(10_000_000)]     # millions of values in memory
            lazy = (n * n for n in range(10_000_000))    # almost no memory
            ```

            Laziness also means work stops early: `next(x for x in data if x > 100)` stops at the first match.
        """)),
        dict(heading="Infinite generators", body=P("""
            ```
            def count_up(start=1):
                while True:
                    yield start
                    start += 1
            ```

            An endless generator is fine as long as you only take what you need: `next()`, a loop with `break`, or `zip` with a finite list.
        """)),
    ],
    examples=[
        example("A first generator", '''
            def greetings():
                yield "Hello"
                yield "Hi"
                yield "Hey"

            for g in greetings():
                print(g)
        ''', "Hello\nHi\nHey", [
            "A generator function.",
            "First value.",
            "Second.",
            "Third.",
            "Loop over a fresh generator.",
            "Each yielded value.",
        ]),
        example("Pausing and resuming", '''
            def steps():
                print("start")
                yield 1
                print("middle")
                yield 2
                print("end")

            g = steps()
            print(next(g))
            print(next(g))
            print(next(g, "finished"))
        ''', "start\n1\nmiddle\n2\nend\nfinished", [
            "A generator function.",
            "Runs on the first next().",
            "Pause here with 1.",
            "Runs on the second next().",
            "Pause with 2.",
            "Runs on the third next()...",
            "Nothing runs yet.",
            "start, then 1.",
            "middle, then 2.",
            "end, then the default.",
        ]),
        example("Countdown as a generator", '''
            def countdown(n):
                while n > 0:
                    yield n
                    n -= 1

            print(list(countdown(5)))
            print(sum(countdown(100)))
        ''', "[5, 4, 3, 2, 1]\n5050", [
            "Compare with the class from lesson 1.",
            "While there are values...",
            "...hand one out.",
            "Next time, carry on here.",
            "Collect them.",
            "Add up 100 values without storing them.",
        ]),
        example("Generator expressions", '''
            words = ["apple", "kiwi", "banana", "fig"]
            lengths = (len(w) for w in words)
            print(max(lengths))
            print(sum(1 for w in words if len(w) <= 4))
            print(next(w for w in words if w.startswith("b")))
        ''', "6\n2\nbanana", [
            "Some words.",
            "Round brackets: a generator.",
            "max() pulls every value.",
            "Count the short words.",
            "Stop at the first match.",
        ]),
        example("Infinite and lazy", '''
            def count_up(start):
                while True:
                    yield start
                    start += 1

            for n in count_up(10):
                if n * n > 150:
                    print("First square over 150:", n)
                    break
            print(list(zip(["a", "b", "c"], count_up(1))))
        ''', "First square over 150: 13\n[('a', 1), ('b', 2), ('c', 3)]", [
            "An endless generator.",
            "Never stops on its own...",
            "...yields...",
            "...and moves on.",
            "Loop over it...",
            "...until a condition is met...",
            "...report it...",
            "...and stop.",
            "zip stops at the shortest input.",
        ]),
    ],
    applications=[
        dict(title="Big files", body="Yield one cleaned line at a time from a file too large for memory."),
        dict(title="Data pipelines", body="read → filter → transform, each step a generator."),
        dict(title="IDs and counters", body="An endless generator of order numbers or ticket IDs."),
        dict(title="Simulations", body="Yield each step of a game or a model as it happens."),
    ],
    comparison=dict(
        title="List versus generator",
        intro="The same values, made differently.",
        columns=["", "List / list comprehension", "Generator"],
        rows=[
            ["Values made", "all at once", "one at a time, when asked"],
            ["Memory", "holds every value", "holds one value"],
            ["Use again", "yes", "no: make a new one"],
            ["len(), indexing", "yes", "no"],
            ["Written as", "[x for x in ...] or return list", "(x for x in ...) or yield"],
        ],
    ),
    mistakes=[
        mistake("Expecting the body to run on the call", '''
            def setup():
                print("Ready")
                yield 1
            setup()                  # prints nothing
        ''', '''
            for value in setup():
                ...
        ''', "The body only runs when values are asked for."),
        mistake("Using a generator twice", '''
            squares = (n * n for n in range(4))
            print(sum(squares), max(squares))   # ValueError: max() arg is an empty sequence
        ''', '''
            squares = [n * n for n in range(4)]
        ''', "Use a list when you need the values more than once."),
        mistake("Indexing a generator", '''
            gen = (n for n in range(5))
            gen[0]                   # TypeError
        ''', '''
            next(gen)
        ''', "Generators have no positions; take values with next()."),
        mistake("list() on an infinite generator", '''
            list(count_up(1))        # never finishes
        ''', '''
            next(count_up(1))        # or a loop with break, or zip
        ''', "Only take a limited number of values from an endless generator."),
    ],
    best=[
        "Prefer a generator to an iterator class for simple sequences.",
        "Use generator expressions inside sum(), max(), any() and all().",
        "Use lists when you need indexing, len() or several passes.",
        "Give endless generators a clear way to stop the caller (break, zip, next).",
        "Chain small generators into pipelines.",
    ],
    summary=[
        "yield hands out a value and pauses the function.",
        "Calling a generator function returns a generator, an iterator.",
        "Generator expressions use round brackets.",
        "Generators are lazy: values are made only when needed.",
        "Infinite generators are fine if you take only what you need.",
    ],
    quiz=[
        output('''
            def g():
                yield 1
                yield 2
                yield 3
            print(list(g()), sum(g()))
        ''', ["[1, 2, 3] 6", "[1, 2, 3] 0", "Error"], 0, "Each call makes a new generator.",
            whys={1: "sum() gets a fresh generator.", 2: "Generators work with list() and sum()."}, topic="Generator functions"),
        output('''
            def g():
                print("A")
                yield 1
                print("B")
                yield 2
            it = g()
            print(next(it))
        ''', ["A\n1", "A\n1\nB", "1"], 0, "The body runs only as far as the first yield.",
            whys={1: "It pauses at the first yield.", 2: "A prints before the yield."}, topic="yield"),
        output('''
            nums = (n * 2 for n in range(4))
            print(sum(nums), sum(nums))
        ''', ["12 0", "12 12", "0 12"], 0, "A generator is used up after one pass.",
            whys={1: "The second sum finds nothing left.", 2: "The first sum gets every value."}, topic="Generator expressions"),
        output('''
            def forever():
                n = 0
                while True:
                    n += 5
                    yield n
            print(list(zip("ab", forever())))
        ''', ["[('a', 5), ('b', 10)]", "[('a', 0), ('b', 5)]", "It never ends"], 0, "zip stops when the string runs out.",
            whys={1: "n goes up before the yield.", 2: "zip stops at the shortest input."}, topic="Infinite generators"),
        choice("What does calling a generator function return?", ["A generator object, without running the body yet", "A list of every yielded value", "The first yielded value", "None"], 0,
               "The body runs when values are requested.", whys={1: "Nothing is collected.", 2: "Use next() for that.", 3: "It returns a generator."}, topic="Generator functions"),
        choice("Why use `sum(x * x for x in data)` instead of `sum([x * x for x in data])`?", ["The generator doesn't build a whole list in memory", "It gives a different answer", "Lists can't be summed", "Generators are always faster to write out by hand"], 0,
               "Lazy evaluation saves memory.", whys={1: "The answer is the same.", 2: "They can.", 3: "Not the reason."}, topic="Lazy evaluation"),
        error('''
            squares = (n * n for n in range(5))
            print(squares[2])
        ''', 1, "Generators can't be indexed.", raises="TypeError", topic="Lazy evaluation"),
        blanks("Complete the generator so the program prints `[1, 3, 5]`.", '''
            def odds(limit):
                n = 1
                while n <= limit:
                    ___ n
                    n += 2
            print(___(odds(5)))
        ''', ["yield", "list", "return", "print"], ["yield", "list"], "yield each value; list() collects them.", expect="[1, 3, 5]", topic="yield"),
        match([["yield n", "Hands out a value and pauses"], ["(x for x in xs)", "A generator expression"], ["while True: yield ...", "An infinite generator"], ["next(gen)", "Asks for one value"]],
              prompt="Match each piece to what it does.", topic="Generator functions"),
        arrange("Arrange the lines so the program prints `[3, 2, 1]`.", ["def countdown(n):", "    while n > 0:", "        yield n", "        n -= 1", "print(list(countdown(3)))"],
                "yield before stepping down.", expect="[3, 2, 1]", topic="Generator functions"),
        write("Write a generator function `doubles(nums)` that yields each number times 2, and print `list(doubles([1, 2, 3]))`: `[2, 4, 6]`.", "[2, 4, 6]", '''
            def doubles(nums):
                for n in nums:
                    yield n * 2

            print(list(doubles([1, 2, 3])))
        ''', "for n in nums: yield n * 2", topic="yield"),
    ],
    tasks=[
        task("easy", "First generator", "Write a generator function `seasons()` that yields the four seasons. Print them:\n\n```\nspring\nsummer\nautumn\nwinter\n```",
             requirements=["Use four yield statements."], constraints=MOD, starter="",
             solution='def seasons():\n    yield "spring"\n    yield "summer"\n    yield "autumn"\n    yield "winter"\n\n\nfor s in seasons():\n    print(s)', out="spring\nsummer\nautumn\nwinter",
             tests=[T("generator", f"{ISGEN}(seasons) and len(list(seasons())) == 4", True, hidden=True)], hints=["yield \"spring\"", "Loop over seasons()."]),
        task("easy", "Countdown generator", "Write a generator `countdown(n)` and print the values, then `Go!`:\n\n```\n5 4 3 2 1 Go!\n```",
             requirements=["Use yield in a while loop."], constraints=MOD, starter="",
             solution='def countdown(n):\n    while n > 0:\n        yield n\n        n -= 1\n\n\nprint(*countdown(5), "Go!")', out="5 4 3 2 1 Go!",
             tests=[T("countdown", f"{ISGEN}(countdown) and list(countdown(2)) == [2, 1] and list(countdown(0)) == []", True, hidden=True)], hints=["yield n, then n -= 1.", "print(*countdown(5), \"Go!\")"]),
        task("easy", "Squares with an expression", "Use generator expressions (round brackets) to print the total of the squares 1² to 10² and the biggest odd square:\n\n```\nTotal: 385\nBiggest odd square: 81\n```",
             requirements=["No list comprehensions."], constraints=MOD, starter="",
             solution='print("Total:", sum(n * n for n in range(1, 11)))\nprint("Biggest odd square:", max(n * n for n in range(1, 11) if n % 2 == 1))', out="Total: 385\nBiggest odd square: 81",
             tests=[T("expressions", "_has('GeneratorExp') and not _has('ListComp')", True, hidden=True)], hints=["sum(n * n for n in range(1, 11))", "Add an if to filter."]),
        task("easy", "Even numbers", "Write a generator `evens(limit)` yielding the even numbers from 0 to limit. Print the list and the sum:\n\n```\n[0, 2, 4, 6, 8]\n20\n```",
             requirements=["Use yield."], constraints=MOD, starter="",
             solution='def evens(limit):\n    for n in range(0, limit + 1, 2):\n        yield n\n\n\nprint(list(evens(8)))\nprint(sum(evens(8)))', out="[0, 2, 4, 6, 8]\n20",
             tests=[T("evens", f"{ISGEN}(evens) and list(evens(5)) == [0, 2, 4]", True, hidden=True)], hints=["range(0, limit + 1, 2)", "yield n in the loop."]),
        task("easy", "First match", "Use next() with a generator expression to find the first word longer than 5 letters, and the first one starting with `z` (or `none`):\n\n```\nbanana\nnone\n```",
             requirements=["Use next() with a default for the second."], constraints=MOD, starter='WORDS = ["fig", "kiwi", "banana", "cherry"]\n',
             solution='WORDS = ["fig", "kiwi", "banana", "cherry"]\nprint(next(w for w in WORDS if len(w) > 5))\nprint(next((w for w in WORDS if w.startswith("z")), "none"))', out="banana\nnone",
             tests=[T("next", "_calls('next') >= 2 and _has('GeneratorExp')", True, hidden=True)], hints=["next(w for w in WORDS if ...)", "With a default, the generator needs its own brackets."]),
        task("intermediate", "Pause and resume", "Write a generator `chores()` that prints `Starting` before its first yield and `All done` after its last. Use next() to show where it pauses:\n\n```\nStarting\nGot: wash up\nGot: hoover\nAll done\nGot: nothing\n```",
             requirements=["Three next() calls, the last with a default."], constraints=MOD, starter="",
             solution='def chores():\n    print("Starting")\n    yield "wash up"\n    yield "hoover"\n    print("All done")\n\n\ng = chores()\nprint("Got:", next(g))\nprint("Got:", next(g))\nprint("Got:", next(g, "nothing"))', out="Starting\nGot: wash up\nGot: hoover\nAll done\nGot: nothing",
             tests=[T("generator", f"{ISGEN}(chores)", True, hidden=True)], hints=["Code after the last yield runs on the next next().", "next(g, \"nothing\")"]),
        task("intermediate", "Read clean lines", "Write a generator `clean(lines)` that yields each line stripped and lower-cased, skipping blank lines and lines starting with `#`:\n\n```\n['apples', 'pears', 'plums']\n```",
             requirements=["Use yield; don't build a list inside clean."], constraints=MOD, starter='LINES = ["  Apples ", "", "# fruit list", "PEARS", "   ", "Plums"]\n',
             solution='def clean(lines):\n    for line in lines:\n        line = line.strip()\n        if line and not line.startswith("#"):\n            yield line.lower()\n\n\nLINES = ["  Apples ", "", "# fruit list", "PEARS", "   ", "Plums"]\nprint(list(clean(LINES)))', out="['apples', 'pears', 'plums']",
             tests=[T("generator", f"{ISGEN}(clean) and list(clean(['#x', ' A '])) == ['a']", True, hidden=True)], hints=["Strip first, then test.", "yield line.lower()"]),
        task("intermediate", "A pipeline", "Chain three generators: `numbers(n)` yields 1 to n, `only_odd(nums)` keeps the odd ones and `squared(nums)` squares them. Print the pipeline's results and their sum:\n\n```\n[1, 9, 25, 49, 81]\nSum: 165\n```",
             requirements=["Each stage is a generator function taking the stage before."], constraints=MOD, starter="",
             solution='def numbers(n):\n    for i in range(1, n + 1):\n        yield i\n\n\ndef only_odd(nums):\n    for n in nums:\n        if n % 2 == 1:\n            yield n\n\n\ndef squared(nums):\n    for n in nums:\n        yield n * n\n\n\nprint(list(squared(only_odd(numbers(10)))))\nprint("Sum:", sum(squared(only_odd(numbers(10)))))',
             out="[1, 9, 25, 49, 81]\nSum: 165", tests=[T("stages", f"all({ISGEN}(f) for f in [numbers, only_odd, squared]) and list(squared([2, 3])) == [4, 9]", True, hidden=True)], hints=["Each stage loops over the one before.", "squared(only_odd(numbers(10)))"]),
        task("intermediate", "Ticket numbers", "Write an infinite generator `tickets(prefix)` yielding `PREFIX-001`, `PREFIX-002`, … Use it with zip to give each visitor a ticket:\n\n```\nAna: A-001\nBo: A-002\nCy: A-003\n```",
             requirements=["The generator never stops on its own."], constraints=MOD, starter='VISITORS = ["Ana", "Bo", "Cy"]\n',
             solution='def tickets(prefix):\n    n = 1\n    while True:\n        yield f"{prefix}-{n:03}"\n        n += 1\n\n\nVISITORS = ["Ana", "Bo", "Cy"]\nfor name, ticket in zip(VISITORS, tickets("A")):\n    print(f"{name}: {ticket}")',
             out="Ana: A-001\nBo: A-002\nCy: A-003", tests=[T("endless", "(lambda g: [next(g) for _ in range(12)][-1])(tickets('Z'))", "Z-012", hidden=True)], hints=["while True: yield ...", "zip stops at the end of VISITORS."]),
        task("intermediate", "Running totals", "Write a generator `running_total(nums)` that yields the total so far after each number:\n\n```\n[3, 8, 10, 17]\nFirst over 9: 10\n```",
             requirements=["Use next() with a generator expression for the second line."], constraints=MOD, starter="NUMS = [3, 5, 2, 7]\n",
             solution='def running_total(nums):\n    total = 0\n    for n in nums:\n        total += n\n        yield total\n\n\nNUMS = [3, 5, 2, 7]\nprint(list(running_total(NUMS)))\nprint("First over 9:", next(t for t in running_total(NUMS) if t > 9))', out="[3, 8, 10, 17]\nFirst over 9: 10",
             tests=[T("totals", f"{ISGEN}(running_total) and list(running_total([1, 1, 1])) == [1, 2, 3]", True, hidden=True)], hints=["Keep a total variable in the generator.", "yield it after each addition."]),
        task("advanced", "Fibonacci forever", "Write an infinite generator `fibonacci()` (1, 1, 2, 3, …). Without lists of the whole sequence, print the first 10, the first one over 1000, and the sum of the even ones below 4000000:\n\n```\n1 1 2 3 5 8 13 21 34 55\nFirst over 1000: 1597\nEven sum: 4613732\n```",
             requirements=["Use zip or a counted loop for the first 10, next() for the second, and a loop with break for the third."], constraints=MOD, starter="",
             solution='def fibonacci():\n    a, b = 1, 1\n    while True:\n        yield a\n        a, b = b, a + b\n\n\nfirst = [n for _, n in zip(range(10), fibonacci())]\nprint(*first)\nprint("First over 1000:", next(n for n in fibonacci() if n > 1000))\ntotal = 0\nfor n in fibonacci():\n    if n >= 4000000:\n        break\n    if n % 2 == 0:\n        total += n\nprint("Even sum:", total)',
             out="1 1 2 3 5 8 13 21 34 55\nFirst over 1000: 1597\nEven sum: 4613732", tests=[T("generator", f"{ISGEN}(fibonacci) and (lambda g: [next(g) for _ in range(6)])(fibonacci()) == [1, 1, 2, 3, 5, 8]", True, hidden=True)], hints=["zip(range(10), fibonacci()) takes 10 values.", "break when the number reaches the limit."]),
        task("advanced", "Chunks", "Write a generator `chunks(items, size)` that yields lists of size items (the last may be shorter), and use it to print a sum for each chunk:\n\n```\n[4, 8, 15] -> 27\n[16, 23, 42] -> 81\n[7] -> 7\n```",
             requirements=["Works with any iterable, not only lists: don't use len() or slicing."], constraints=MOD, starter="DATA = [4, 8, 15, 16, 23, 42, 7]\n",
             solution='def chunks(items, size):\n    chunk = []\n    for item in items:\n        chunk.append(item)\n        if len(chunk) == size:\n            yield chunk\n            chunk = []\n    if chunk:\n        yield chunk\n\n\nDATA = [4, 8, 15, 16, 23, 42, 7]\nfor c in chunks(DATA, 3):\n    print(c, "->", sum(c))',
             out="[4, 8, 15] -> 27\n[16, 23, 42] -> 81\n[7] -> 7", tests=[T("any iterable", "[list(chunks(range(5), 2)), list(chunks(iter('abcd'), 2)), list(chunks([], 3))]", [[[0, 1], [2, 3], [4]], [["a", "b"], ["c", "d"]], []], hidden=True)], hints=["Build up a chunk list; yield it when it's full.", "Yield the leftover chunk at the end."]),
        task("advanced", "Log analyser", "Write a pipeline of generators: `parse(lines)` yields `(level, message)` pairs from lines like `ERROR disk full` (skipping blank lines), `only(level, records)` keeps one level, and `numbered(records)` yields `N. MESSAGE`. Print the error report:\n\n```\n1. disk full\n2. timeout\n3. bad password\nErrors: 3 of 6\n```",
             requirements=["All three are generator functions."], constraints=MOD, starter='LOG = ["INFO started", "ERROR disk full", "", "WARN low memory", "ERROR timeout", "INFO saved", "ERROR bad password"]\n',
             solution='def parse(lines):\n    for line in lines:\n        if line.strip():\n            level, message = line.split(" ", 1)\n            yield level, message\n\n\ndef only(level, records):\n    for lvl, message in records:\n        if lvl == level:\n            yield lvl, message\n\n\ndef numbered(records):\n    n = 0\n    for _, message in records:\n        n += 1\n        yield f"{n}. {message}"\n\n\nLOG = ["INFO started", "ERROR disk full", "", "WARN low memory", "ERROR timeout", "INFO saved", "ERROR bad password"]\nfor line in numbered(only("ERROR", parse(LOG))):\n    print(line)\nerrors = sum(1 for _ in only("ERROR", parse(LOG)))\nprint(f"Errors: {errors} of {sum(1 for _ in parse(LOG))}")',
             out="1. disk full\n2. timeout\n3. bad password\nErrors: 3 of 6", tests=[T("stages", f"all({ISGEN}(f) for f in [parse, only, numbered]) and list(numbered(only('WARN', parse(LOG)))) == ['1. low memory']", True, hidden=True)], hints=["line.split(\" \", 1) splits off the first word.", "sum(1 for _ in gen) counts a generator."]),
        task("debugging", "Fix: return instead of yield", "`evens` returns on the first value instead of yielding each one. Fix it:\n\n```\n[0, 2, 4, 6]\n```",
             requirements=["Keep the loop."], constraints=MOD, starter='def evens(limit):\n    for n in range(limit + 1):\n        if n % 2 == 0:\n            return n\n\n\nprint(list(evens(6)))\n',
             solution='def evens(limit):\n    for n in range(limit + 1):\n        if n % 2 == 0:\n            yield n\n\n\nprint(list(evens(6)))', out="[0, 2, 4, 6]", hints=["return ends the function.", "yield hands out a value and carries on."]),
        task("debugging", "Fix: used twice", "The generator is used up by the first sum, so the average is wrong (or crashes). Use a list so the values can be used twice:\n\n```\nTotal: 30\nAverage: 7.5\n```",
             requirements=["Keep the squares idea."], constraints=MOD, starter='nums = (n * 2 for n in [3, 5, 1, 6])\ntotal = sum(nums)\nprint("Total:", total)\nprint("Average:", total / len(list(nums)))\n',
             solution='nums = [n * 2 for n in [3, 5, 1, 6]]\ntotal = sum(nums)\nprint("Total:", total)\nprint("Average:", total / len(nums))', out="Total: 30\nAverage: 7.5", hints=["A generator can only be used once.", "Square brackets make a list."]),
        task("real-world", "Sensor stream", "Write a generator `readings(lines)` that yields each valid reading as a float (skipping lines that aren't numbers) and `alerts(values, limit)` that yields `ALERT: VALUE` for readings over limit. Read lines until `end`, then print the alerts and the average of the valid readings:\n\n```\nReading: 21.5\nReading: 22\nReading: oops\nReading: 30.5\nReading: 19\nReading: 35\nReading: end\nALERT: 30.5\nALERT: 35.0\nAverage of 5 readings: 25.6\n```",
             requirements=["readings and alerts are generators; the alert limit is 30."], constraints=MOD + INP, stdin="21.5\n22\noops\n30.5\n19\n35\nend\n", starter="",
             solution='def readings(lines):\n    for line in lines:\n        try:\n            yield float(line)\n        except ValueError:\n            pass\n\n\ndef alerts(values, limit):\n    for v in values:\n        if v > limit:\n            yield f"ALERT: {v}"\n\n\nlines = []\nwhile True:\n    line = input("Reading: ")\n    if line == "end":\n        break\n    lines.append(line)\nfor alert in alerts(readings(lines), 30):\n    print(alert)\nvalues = list(readings(lines))\nprint(f"Average of {len(values)} readings: {sum(values) / len(values):.1f}")',
             out="Reading: 21.5\nReading: 22\nReading: oops\nReading: 30.5\nReading: 19\nReading: 35\nReading: end\nALERT: 30.5\nALERT: 35.0\nAverage of 5 readings: 25.6", sample_lines=2,
             tests=[T("generators", f"{ISGEN}(readings) and {ISGEN}(alerts) and list(alerts(readings(['1', 'x', '50']), 30)) == ['ALERT: 50.0']", True, hidden=True)], hints=["try: yield float(line) except ValueError: pass", "alerts loops over the readings generator."]),
    ],
    challenge=challenge("Intermediate", "Word lengths",
        "Write a generator `long_words(text, n)` that yields the words (lower case, punctuation stripped) with at least n letters. Print them and the longest:\n\n```\ngenerators, values, lazily, memory\nLongest: generators\n```",
        requirements=["Strip punctuation with strip(\".,!?\")."], constraints=MOD, starter='TEXT = "Generators make values lazily, so memory stays small!"\n',
        solution='def long_words(text, n):\n    for word in text.split():\n        word = word.strip(".,!?").lower()\n        if len(word) >= n:\n            yield word\n\n\nTEXT = "Generators make values lazily, so memory stays small!"\nprint(", ".join(long_words(TEXT, 6)))\nprint("Longest:", max(long_words(TEXT, 6), key=len))',
        out="generators, values, lazily, memory\nLongest: generators", tests=[T("generator", f"{ISGEN}(long_words) and list(long_words('A big, bigger!', 3)) == ['big', 'bigger']", True, hidden=True)],
        hints=["word.strip(\".,!?\").lower()", "max(..., key=len)"]),
)

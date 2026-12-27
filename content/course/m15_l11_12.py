"""Module 15, lessons 11-12: Hash tables and Graph fundamentals."""
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD

L11 = lesson(
    title="Hash tables",
    minutes=50,
    objectives=[
        "Explain what a hash function does.",
        "Describe buckets and how collisions are handled.",
        "Explain why dict and set lookups are O(1) on average.",
        "Know which values can be used as keys.",
        "Use dictionaries to count and group data efficiently.",
    ],
    intro=P("""
        How does a dictionary find `"apple"` among a million keys instantly, without searching? It doesn't search at all. It turns the key into a number, and that number says exactly where to look.

        That idea is a **hash table**, and it powers Python's `dict` and `set`. In this lesson you'll build a small one yourself, see what happens when two keys land in the same place, and learn why lists can't be dictionary keys.
    """),
    definition=P("""
        A **hash table** stores key-value pairs in an array of **buckets**. A **hash function** turns each key into a number, which picks the bucket:

        ```
        bucket = hash(key) % number_of_buckets
        ```

        Finding a key means hashing it and looking in one bucket, so lookups, inserts and deletes take **O(1)** time on average.
    """),
    why=P("""
        - **Speed**: `key in my_dict` is O(1); `item in my_list` is O(n).
        - **Everywhere**: Python's dicts, sets, object attributes and modules all use hash tables.
        - **Counting and grouping**: the go-to tool for "how many of each?" questions.
    """),
    how=P("""
        1. Hash the key to a whole number with `hash(key)`.
        2. Use `% size` to pick a bucket.
        3. Store `(key, value)` in that bucket; if other keys are there already (a **collision**), keep them all in a small list.
        4. To look up, hash again, go to the bucket and check the keys there.
        5. When the table gets too full, make it bigger and re-insert everything.
    """),
    syntax=dict(
        code=D('''
            SIZE = 8
            buckets = [[] for _ in range(SIZE)]

            def put(key, value):
                bucket = buckets[hash(key) % SIZE]
                for pair in bucket:
                    if pair[0] == key:
                        pair[1] = value
                        return
                bucket.append([key, value])

            put(1, "one")
            put(9, "nine")
            print(buckets[1])
        '''),
        notes=[
            "Eight buckets.",
            "Each bucket is a list of pairs.",
            "Store a pair...",
            "...in the bucket the hash picks.",
            "If the key is already there...",
            "...",
            "...replace its value...",
            "...and stop.",
            "Otherwise add a new pair.",
            "hash(1) is 1: bucket 1.",
            "hash(9) % 8 is also 1: a collision.",
            "[[1, 'one'], [9, 'nine']]: both share the bucket.",
        ],
    ),
    explanation=[
        dict(heading="What hashing is", body=P("""
            A **hash function** turns a value into a whole number, always the same number for equal values:

            ```
            hash(42)          # 42
            hash("apple")     # a big number (changes each time Python starts)
            hash((1, 2))      # tuples can be hashed too
            ```

            A good hash function spreads keys evenly so few of them share a bucket. Python's string hashes are randomised per run for security, so never store them.
        """)),
        dict(heading="Buckets and collisions", body=P("""
            With more keys than buckets, some keys **collide** (share a bucket). One common fix is **chaining**: each bucket holds a small list of pairs.

            ```
            bucket 0: []
            bucket 1: [(1, "one"), (9, "nine")]     ← collision
            bucket 2: [(2, "two")]
            ```

            If buckets stay short, lookups are O(1). The **load factor** (items ÷ buckets) is kept low by growing the table and re-inserting (rehashing) when it fills up. In the worst case, when every key collides, lookups become O(n).
        """)),
        dict(heading="Python dicts and sets", body=P("""
            | Operation | dict | set | list |
            |---|---|---|---|
            | `x in ...` | O(1) | O(1) | O(n) |
            | add / set | O(1) | O(1) | O(1) at end |
            | delete | O(1) | O(1) | O(n) |

            Since Python 3.7, dicts also remember the order keys were inserted. A set is a hash table with keys and no values.
        """)),
        dict(heading="Hashable keys", body=P("""
            Keys must be **hashable**: their hash must never change. Immutable values are hashable; mutable ones aren't:

            | Hashable (can be keys) | Unhashable |
            |---|---|
            | int, float, str, bool | list |
            | tuple of hashable values | dict |
            | frozenset | set |

            Using a list as a key raises `TypeError: unhashable type: 'list'`. Convert it with `tuple(...)` first.
        """)),
        dict(heading="Counting and grouping", body=P("""
            Hash tables make one-pass counting and grouping easy:

            ```
            counts = {}
            for word in words:
                counts[word] = counts.get(word, 0) + 1

            groups = {}
            for name in names:
                groups.setdefault(name[0], []).append(name)
            ```

            `collections.Counter` and `collections.defaultdict` do the same with less code.
        """)),
    ],
    examples=[
        example("Hashes of values", '''
            print(hash(7), hash(7) == hash(7))
            print(hash((1, 2)) == hash((1, 2)))
            print(hash("hi") == hash("hi"))
            print(hash(True), hash(1.0))
        ''', "7 True\nTrue\nTrue\n1 1", [
            "Small whole numbers hash to themselves.",
            "Equal tuples have equal hashes.",
            "The same within one run.",
            "True == 1 == 1.0, so they hash the same.",
        ]),
        example("A tiny hash table", '''
            class HashTable:
                def __init__(self, size=4):
                    self.buckets = [[] for _ in range(size)]

                def _bucket(self, key):
                    return self.buckets[hash(key) % len(self.buckets)]

                def put(self, key, value):
                    bucket = self._bucket(key)
                    for pair in bucket:
                        if pair[0] == key:
                            pair[1] = value
                            return
                    bucket.append([key, value])

                def get(self, key, default=None):
                    for k, v in self._bucket(key):
                        if k == key:
                            return v
                    return default

            t = HashTable()
            t.put(3, "c")
            t.put(7, "g")
            t.put(3, "C")
            print(t.get(3), t.get(7), t.get(5, "?"))
            print(t.buckets)
        ''', "C g ?\n[[], [], [], [[3, 'C'], [7, 'g']]]", [
            "A hash table class.",
            "Start with some buckets...",
            "...each an empty list.",
            "Find a key's bucket...",
            "...from its hash.",
            "Store a value.",
            "The right bucket.",
            "Look through it.",
            "Key already there?",
            "Update it.",
            "Done.",
            "New key.",
            "Look a key up.",
            "Check its bucket only.",
            "Found?",
            "Return the value.",
            "Missing.",
            "Make one.",
            "3 goes to bucket 3.",
            "7 % 4 is 3: a collision.",
            "Update key 3.",
            "Found, found, missing.",
            "Both keys share bucket 3.",
        ]),
        example("Lists versus sets", '''
            import time

            items = list(range(200_000))
            as_set = set(items)
            start = time.perf_counter()
            for _ in range(200):
                199_999 in items
            list_time = time.perf_counter() - start
            start = time.perf_counter()
            for _ in range(200):
                199_999 in as_set
            set_time = time.perf_counter() - start
            print(set_time < list_time)
        ''', "True", [
            "For timing.",
            "200 000 numbers.",
            "The same numbers in a set.",
            "Time the list...",
            "...200 searches...",
            "...each scanning the whole list.",
            "Total time.",
            "Time the set...",
            "...200 searches...",
            "...each one hash lookup.",
            "Total time.",
            "The set is far faster.",
        ]),
        example("Unhashable keys", '''
            places = {}
            try:
                places[[51.5, -0.1]] = "London"
            except TypeError as e:
                print(e)
            places[(51.5, -0.1)] = "London"
            print(places)
        ''', "unhashable type: 'list'\n{(51.5, -0.1): 'London'}", [
            "An empty dict.",
            "Try...",
            "...a list as a key.",
            "It fails.",
            "Show why.",
            "A tuple works.",
            "Stored.",
        ]),
        example("Counting and grouping", '''
            words = "the cat and the hat and the bat".split()
            counts = {}
            for w in words:
                counts[w] = counts.get(w, 0) + 1
            print(counts)

            groups = {}
            for w in sorted(set(words)):
                groups.setdefault(len(w), []).append(w)
            print(groups)
        ''', "{'the': 3, 'cat': 1, 'and': 2, 'hat': 1, 'bat': 1}\n{3: ['and', 'bat', 'cat', 'hat', 'the']}", [
            "Some words.",
            "An empty count.",
            "Each word...",
            "...adds one.",
            "In first-seen order.",
            "Group by length.",
            "Each different word, sorted...",
            "...joins its group.",
            "All are three letters long.",
        ]),
    ],
    applications=[
        dict(title="Caches", body="Store results by their inputs for instant reuse."),
        dict(title="De-duplication", body="A set removes repeats in one pass."),
        dict(title="Indexes", body="Look up a user by ID or email in O(1)."),
        dict(title="Counting", body="Word frequencies, votes, page views."),
    ],
    comparison=dict(
        title="Finding things: list, sorted list, hash table",
        intro="Average costs.",
        columns=["", "List", "Sorted list + bisect", "dict / set"],
        rows=[
            ["Is x present?", "O(n)", "O(log n)", "O(1)"],
            ["Add x", "O(1)", "O(n)", "O(1)"],
            ["Remove x", "O(n)", "O(n)", "O(1)"],
            ["Keeps order?", "yes", "sorted", "insertion order (dict)"],
        ],
    ),
    mistakes=[
        mistake("Searching a list inside a loop", '''
            for order in orders:
                if order.customer in vip_list:   # O(n) each time
        ''', '''
            vips = set(vip_list)
            for order in orders:
                if order.customer in vips:       # O(1)
        ''', "Turn a list you search often into a set."),
        mistake("Using a list as a key", '''
            seen[[x, y]] = True       # TypeError
        ''', '''
            seen[(x, y)] = True
        ''', "Keys must be immutable: use a tuple."),
        mistake("Reading a missing key", '''
            counts[word] += 1         # KeyError the first time
        ''', '''
            counts[word] = counts.get(word, 0) + 1
        ''', "Use get with a default, or defaultdict."),
        mistake("Saving hash() values", '''
            save({"id": hash(name)})  # different next run!
        ''', '''
            save({"id": name})
        ''', "String hashes change each time Python starts."),
    ],
    best=[
        "Use a set or dict for repeated membership tests.",
        "Use tuples, not lists, as compound keys.",
        "Count with get(key, 0) or collections.Counter.",
        "Group with setdefault or defaultdict(list).",
        "Never store hash() values between runs.",
    ],
    summary=[
        "A hash function turns a key into a number that picks a bucket.",
        "Collisions share a bucket; chaining keeps a small list in each.",
        "dict and set lookups are O(1) on average.",
        "Keys must be hashable: immutable values like str, int and tuple.",
        "Hash tables make counting and grouping one-pass jobs.",
    ],
    quiz=[
        output('''
            buckets = [[] for _ in range(4)]
            for key in [2, 6, 3]:
                buckets[key % 4].append(key)
            print(buckets)
        ''', ["[[], [], [2, 6], [3]]", "[[2], [6], [3], []]", "[[], [], [2], [3, 6]]"], 0, "2 and 6 both give 2 % 4 = 2: a collision.",
            whys={1: "The bucket is key % 4, not the order of arrival.", 2: "6 % 4 is 2."}, topic="Buckets and collisions"),
        output('''
            print(hash(5) == hash(5), hash((1, "a")) == hash((1, "a")))
        ''', ["True True", "True False", "False False"], 0, "Equal values always have equal hashes.",
            whys={1: "Equal tuples hash the same.", 2: "Hashing is consistent within a run."}, topic="What hashing is"),
        output('''
            counts = {}
            for ch in "banana":
                counts[ch] = counts.get(ch, 0) + 1
            print(counts)
        ''', ["{'b': 1, 'a': 3, 'n': 2}", "{'a': 3, 'n': 2, 'b': 1}", "{'b': 1, 'a': 1, 'n': 1}"], 0, "get with a default counts each letter in first-seen order.",
            whys={1: "Dicts keep insertion order: b came first.", 2: "Repeats add to the count."}, topic="Counting and grouping"),
        output('''
            s = {3, 1, 3, 2, 1}
            print(len(s), 2 in s)
        ''', ["3 True", "5 True", "3 False"], 0, "A set keeps one copy of each value.",
            whys={1: "Duplicates are dropped.", 2: "2 is in the set."}, topic="Python dicts and sets"),
        choice("Why is `x in my_set` usually O(1)?", ["It hashes x and checks one bucket", "The set is sorted", "It checks every item quickly", "Sets are always small"], 0,
               "Hashing jumps straight to the right place.", whys={1: "Sets aren't sorted.", 2: "That would be O(n).", 3: "Size doesn't matter on average."}, topic="Python dicts and sets"),
        choice("Which of these can be a dictionary key?", ["(1, 2)", "[1, 2]", "{1: 2}", "{1, 2}"], 0,
               "Tuples of hashable values are hashable.", whys={1: "Lists are mutable.", 2: "Dicts are mutable.", 3: "Sets are mutable; use frozenset."}, topic="Hashable keys"),
        error('''
            visits = {}
            spot = [3, 4]
            visits[spot] = 1
        ''', 2, "A list can't be a dictionary key.", raises="TypeError", topic="Hashable keys"),
        blanks("Complete the code to group names by first letter, printing `{'A': ['Ana', 'Al'], 'B': ['Bo']}`.", '''
            groups = {}
            for name in ["Ana", "Bo", "Al"]:
                groups.___(name[0], []).___(name)
            print(groups)
        ''', ["setdefault", "append", "get", "add"], ["setdefault", "append"], "setdefault creates the list the first time.", expect="{'A': ['Ana', 'Al'], 'B': ['Bo']}", topic="Counting and grouping"),
        match([["hash(key)", "Turns a key into a number"], ["hash(key) % size", "Picks a bucket"], ["Two keys in one bucket", "A collision"], ["Growing and re-inserting", "Rehashing"]],
              prompt="Match each term to its meaning.", topic="Buckets and collisions"),
        arrange("Arrange the lines so the program finds the first repeated letter and prints `l`.", ["seen = set()", 'for ch in "hello":', "    if ch in seen:", "        print(ch)", "        break", "    seen.add(ch)"],
                "Check before adding.", expect="l", topic="Python dicts and sets"),
        write("Count the votes `[\"red\", \"blue\", \"red\", \"red\", \"blue\"]` with a dictionary and print the result: `{'red': 3, 'blue': 2}`.", "{'red': 3, 'blue': 2}", '''
            votes = ["red", "blue", "red", "red", "blue"]
            counts = {}
            for v in votes:
                counts[v] = counts.get(v, 0) + 1
            print(counts)
        ''', "counts.get(v, 0) + 1", topic="Counting and grouping"),
    ],
    tasks=[
        task("easy", "Pick the bucket", "Write `bucket_for(key, size)` returning `hash(key) % size`, and print the buckets for some numbers with 5 buckets:\n\n```\n12 -> 2\n7 -> 2\n20 -> 0\n4 -> 4\n```",
             requirements=["Use hash()."], constraints=MOD, starter="KEYS = [12, 7, 20, 4]\n",
             solution='KEYS = [12, 7, 20, 4]\n\n\ndef bucket_for(key, size):\n    return hash(key) % size\n\n\nfor k in KEYS:\n    print(f"{k} -> {bucket_for(k, 5)}")', out="12 -> 2\n7 -> 2\n20 -> 0\n4 -> 4",
             tests=[T("range", "all(0 <= bucket_for('word' * i, 7) < 7 for i in range(20))", True, hidden=True)], hints=["hash(key) % size", "Small ints hash to themselves."]),
        task("easy", "Find the collisions", "Put the keys into 4 buckets (lists) by `key % 4` and print the buckets and how many keys share a bucket with another key:\n\n```\n[[8, 4], [1, 13], [], [7]]\nKeys in shared buckets: 4\n```",
             requirements=["Build a list of 4 lists."], constraints=MOD, starter="KEYS = [8, 1, 7, 13, 4]\n",
             solution='KEYS = [8, 1, 7, 13, 4]\nbuckets = [[] for _ in range(4)]\nfor k in KEYS:\n    buckets[k % 4].append(k)\nprint(buckets)\nprint("Keys in shared buckets:", sum(len(b) for b in buckets if len(b) > 1))',
             out="[[8, 4], [1, 13], [], [7]]\nKeys in shared buckets: 4", tests=[T("buckets", "buckets", [[8, 4], [1, 13], [], [7]], hidden=True)], hints=["[[] for _ in range(4)] makes four separate lists.", "Add up the sizes of buckets with more than one key."]),
        task("easy", "Count letters", "Count the letters in WORD with a dictionary (no Counter) and print each count in order of first appearance:\n\n```\nm: 1\ni: 4\ns: 4\np: 2\n```",
             requirements=["Use get(key, 0)."], constraints=MOD, starter='WORD = "mississippi"\n',
             solution='WORD = "mississippi"\ncounts = {}\nfor ch in WORD:\n    counts[ch] = counts.get(ch, 0) + 1\nfor ch, n in counts.items():\n    print(f"{ch}: {n}")', out="m: 1\ni: 4\ns: 4\np: 2",
             tests=[T("counts", "counts", {"m": 1, "i": 4, "s": 4, "p": 2}, hidden=True), T("no counter", "'Counter' not in _SOURCE", True, hidden=True)], hints=["counts.get(ch, 0) + 1", "Dicts keep first-seen order."]),
        task("easy", "Remove duplicates in order", "Write `unique(items)` that keeps the first copy of each item in its original order, using a set to remember what you've seen:\n\n```\n[3, 1, 4, 5, 9, 2, 6]\n```",
             requirements=["O(n): a set, not `in` on a list."], constraints=MOD, starter="NUMS = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]\n",
             solution="NUMS = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]\n\n\ndef unique(items):\n    seen = set()\n    result = []\n    for x in items:\n        if x not in seen:\n            seen.add(x)\n            result.append(x)\n    return result\n\n\nprint(unique(NUMS))", out="[3, 1, 4, 5, 9, 2, 6]",
             tests=[T("words", "unique(list('abcabd'))", ["a", "b", "c", "d"], hidden=True), T("set", "_calls('set') >= 1", True, hidden=True)], hints=["seen = set()", "Only append items not seen yet."]),
        task("easy", "Tuple keys", "Store the treasures on a grid in a dictionary with `(row, col)` tuple keys, then look up each square in CHECKS:\n\n```\n(2, 3): gold\n(0, 0): nothing\n(5, 1): ruby\n```",
             requirements=["Use get with a default."], constraints=MOD, starter='TREASURE = [((2, 3), "gold"), ((5, 1), "ruby")]\nCHECKS = [(2, 3), (0, 0), (5, 1)]\n',
             solution='TREASURE = [((2, 3), "gold"), ((5, 1), "ruby")]\nCHECKS = [(2, 3), (0, 0), (5, 1)]\ngrid = dict(TREASURE)\nfor square in CHECKS:\n    print(f"{square}: {grid.get(square, \'nothing\')}")', out="(2, 3): gold\n(0, 0): nothing\n(5, 1): ruby",
             tests=[T("dict", "grid[(5, 1)]", "ruby", hidden=True)], hints=["dict(TREASURE) builds the dictionary.", "grid.get(square, \"nothing\")"]),
        task("intermediate", "Hash table class", "Write a `HashTable` class with chaining: `put(key, value)` (replacing existing keys), `get(key, default=None)`, `__contains__` and `__len__`. Use 8 buckets:\n\n```\n3\nBo 25\nTrue False\nNone\n```",
             requirements=["Don't use a dict inside the class."], constraints=MOD, starter="",
             solution='class HashTable:\n    def __init__(self, size=8):\n        self.buckets = [[] for _ in range(size)]\n        self.count = 0\n\n    def _bucket(self, key):\n        return self.buckets[hash(key) % len(self.buckets)]\n\n    def put(self, key, value):\n        bucket = self._bucket(key)\n        for pair in bucket:\n            if pair[0] == key:\n                pair[1] = value\n                return\n        bucket.append([key, value])\n        self.count += 1\n\n    def get(self, key, default=None):\n        for k, v in self._bucket(key):\n            if k == key:\n                return v\n        return default\n\n    def __contains__(self, key):\n        return any(k == key for k, _ in self._bucket(key))\n\n    def __len__(self):\n        return self.count\n\n\nages = HashTable()\nages.put("Ana", 31)\nages.put("Bo", 24)\nages.put("Cy", 40)\nages.put("Bo", 25)\nprint(len(ages))\nprint("Bo", ages.get("Bo"))\nprint("Cy" in ages, "Zed" in ages)\nprint(ages.get("Zed"))',
             out="3\nBo 25\nTrue False\nNone", tests=[T("many", "(lambda t: ([t.put(i, i * i) for i in range(50)], t.get(49), len(t))[1:])(HashTable())", [2401, 50], hidden=True), T("no dict", "'{}' not in _SOURCE and _calls('dict') == 0", True, hidden=True)], hints=["Each bucket is a list of [key, value] pairs.", "Only count genuinely new keys."]),
        task("intermediate", "Group anagrams", "Group the words that are anagrams of each other, using the sorted letters as the key. Print each group in the order it was first seen:\n\n```\n['listen', 'silent', 'enlist', 'inlets']\n['google']\n['cat', 'act']\n```",
             requirements=["One pass with a dictionary."], constraints=MOD, starter='WORDS = ["listen", "silent", "google", "enlist", "cat", "inlets", "act"]\n',
             solution='WORDS = ["listen", "silent", "google", "enlist", "cat", "inlets", "act"]\ngroups = {}\nfor w in WORDS:\n    key = "".join(sorted(w))\n    groups.setdefault(key, []).append(w)\nfor group in groups.values():\n    print(group)',
             out="['listen', 'silent', 'enlist', 'inlets']\n['google']\n['cat', 'act']", tests=[T("groups", "len(groups)", 3, hidden=True)], hints=["\"\".join(sorted(w)) is the same for anagrams.", "setdefault(key, []).append(w)"]),
        task("intermediate", "Two numbers that add up", "Write `pair_sum(nums, target)` that finds two different positions whose values add up to target in O(n): remember each value's position in a dictionary and, for each number, look up `target - number`:\n\n```\n(1, 3)\nNone\n(0, 1)\n```",
             requirements=["One pass, a dictionary."], constraints=MOD, starter="",
             solution="def pair_sum(nums, target):\n    seen = {}\n    for i, n in enumerate(nums):\n        if target - n in seen:\n            return seen[target - n], i\n        seen[n] = i\n    return None\n\n\nprint(pair_sum([8, 2, 11, 7], 9))\nprint(pair_sum([1, 2, 3], 10))\nprint(pair_sum([5, 5], 10))",
             out="(1, 3)\nNone\n(0, 1)", tests=[T("more", "list(pair_sum([3, 2, 4], 6))", [1, 2], hidden=True)], hints=["seen maps value → position.", "Check before storing, so a number doesn't pair with itself."]),
        task("intermediate", "First unique character", "Find the first character that appears exactly once, in two passes: count everything, then scan again:\n\n```\nl\nv\nNone\n```",
             requirements=["Use a dictionary of counts."], constraints=MOD, starter="",
             solution="def first_unique(text):\n    counts = {}\n    for ch in text:\n        counts[ch] = counts.get(ch, 0) + 1\n    for ch in text:\n        if counts[ch] == 1:\n            return ch\n    return None\n\n\nprint(first_unique('leetcode'))\nprint(first_unique('loveleetcode'))\nprint(first_unique('aabb'))",
             out="l\nv\nNone", tests=[T("edge", "[first_unique(''), first_unique('z')]", [None, "z"], hidden=True)], hints=["First pass: count.", "Second pass: return the first with count 1."]),
        task("intermediate", "Common friends", "Use sets to answer questions about two friend lists:\n\n```\nBoth: ['Cy', 'Dee']\nOnly Ana: ['Bo']\nEveryone: ['Bo', 'Cy', 'Dee', 'Eve', 'Fin']\n```",
             requirements=["Use &, - and |."], constraints=MOD, starter='ANA = ["Bo", "Cy", "Dee"]\nEVE = ["Cy", "Dee", "Fin", "Eve"]\n',
             solution='ANA = ["Bo", "Cy", "Dee"]\nEVE = ["Cy", "Dee", "Fin", "Eve"]\na, e = set(ANA), set(EVE)\nprint("Both:", sorted(a & e))\nprint("Only Ana:", sorted(a - e))\nprint("Everyone:", sorted(a | e))',
             out="Both: ['Cy', 'Dee']\nOnly Ana: ['Bo']\nEveryone: ['Bo', 'Cy', 'Dee', 'Eve', 'Fin']", tests=[T("ops", "'&' in _SOURCE and '|' in _SOURCE", True, hidden=True)], hints=["& is in both; - is in the first only; | is in either.", "sorted() gives a tidy list."]),
        task("advanced", "Growing hash table", "Extend a chaining hash table so that when `count / len(buckets)` would go above 0.75 it doubles the number of buckets and re-inserts every pair (rehashing). Start with 2 buckets, insert 0..9 and print the number of buckets after each resize:\n\n```\nresized to 4\nresized to 8\nresized to 16\n10 items, 16 buckets\n9\n```",
             requirements=["Print `resized to N` when growing."], constraints=MOD, starter="",
             solution='class GrowingTable:\n    def __init__(self):\n        self.buckets = [[], []]\n        self.count = 0\n\n    def _resize(self):\n        old = self.buckets\n        self.buckets = [[] for _ in range(len(old) * 2)]\n        for bucket in old:\n            for key, value in bucket:\n                self.buckets[hash(key) % len(self.buckets)].append([key, value])\n        print("resized to", len(self.buckets))\n\n    def put(self, key, value):\n        bucket = self.buckets[hash(key) % len(self.buckets)]\n        for pair in bucket:\n            if pair[0] == key:\n                pair[1] = value\n                return\n        if (self.count + 1) / len(self.buckets) > 0.75:\n            self._resize()\n            bucket = self.buckets[hash(key) % len(self.buckets)]\n        bucket.append([key, value])\n        self.count += 1\n\n    def get(self, key):\n        for k, v in self.buckets[hash(key) % len(self.buckets)]:\n            if k == key:\n                return v\n        return None\n\n\nt = GrowingTable()\nfor i in range(10):\n    t.put(i, i * i)\nprint(f"{t.count} items, {len(t.buckets)} buckets")\nprint(t.get(3))',
             out="resized to 4\nresized to 8\nresized to 16\n10 items, 16 buckets\n9", tests=[T("all found", "all(t.get(i) == i * i for i in range(10))", True, hidden=True)], hints=["Check the load factor before adding a new key.", "After resizing, find the key's bucket again."]),
        task("advanced", "Longest run of consecutive numbers", "Find the length of the longest run of consecutive numbers (in any order) in O(n): put the numbers in a set, and only start counting from numbers whose predecessor isn't in the set:\n\n```\n4\n9\n0\n```",
             requirements=["No sorting."], constraints=MOD, starter="",
             solution="def longest_run(nums):\n    values = set(nums)\n    best = 0\n    for n in values:\n        if n - 1 not in values:\n            length = 1\n            while n + length in values:\n                length += 1\n            best = max(best, length)\n    return best\n\n\nprint(longest_run([100, 4, 200, 1, 3, 2]))\nprint(longest_run([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]))\nprint(longest_run([]))",
             out="4\n9\n0", tests=[T("dupes", "longest_run([1, 2, 2, 3, 10])", 3, hidden=True), T("no sort", "_calls('sorted') == 0 and '.sort(' not in _SOURCE", True, hidden=True)], hints=["A run starts at n when n - 1 isn't there.", "Count upwards from each start."]),
        task("advanced", "LRU cache", "Write an `LRUCache(capacity)` with `get(key)` (-1 if missing) and `put(key, value)`. When full, it drops the **least recently used** key. Use a dict, which keeps insertion order: move a key to the end when it's used by popping and re-inserting it:\n\n```\n1\n-1\n3\n['a', 'c']\n```",
             requirements=["get and put are O(1)."], constraints=MOD, starter="",
             solution="class LRUCache:\n    def __init__(self, capacity):\n        self.capacity = capacity\n        self.data = {}\n\n    def get(self, key):\n        if key not in self.data:\n            return -1\n        value = self.data.pop(key)\n        self.data[key] = value\n        return value\n\n    def put(self, key, value):\n        if key in self.data:\n            self.data.pop(key)\n        elif len(self.data) >= self.capacity:\n            oldest = next(iter(self.data))\n            del self.data[oldest]\n        self.data[key] = value\n\n\ncache = LRUCache(2)\ncache.put('a', 1)\ncache.put('b', 2)\nprint(cache.get('a'))\ncache.put('c', 3)\nprint(cache.get('b'))\nprint(cache.get('c'))\nprint(list(cache.data))",
             out="1\n-1\n3\n['a', 'c']", tests=[T("update", "(lambda c: (c.put(1, 1), c.put(2, 2), c.put(1, 10), c.put(3, 3), c.get(1), c.get(2))[4:])(LRUCache(2))", [10, -1], hidden=True)], hints=["next(iter(self.data)) is the oldest key.", "Re-insert a key to make it the newest."]),
        task("debugging", "Fix: list as a key", "The program crashes because it uses a list as a dictionary key. Fix it with a tuple:\n\n```\n{(0, 0): 'start', (2, 1): 'goal'}\ngoal\n```",
             requirements=["Keep the dictionary."], constraints=MOD, starter='places = {}\nplaces[[0, 0]] = "start"\nplaces[[2, 1]] = "goal"\nprint(places)\nprint(places[[2, 1]])\n',
             solution='places = {}\nplaces[(0, 0)] = "start"\nplaces[(2, 1)] = "goal"\nprint(places)\nprint(places[(2, 1)])', out="{(0, 0): 'start', (2, 1): 'goal'}\ngoal", hints=["Lists are unhashable.", "Use (0, 0) instead of [0, 0]."]),
        task("debugging", "Fix: KeyError when counting", "The counter crashes the first time it sees each word. Fix it:\n\n```\n{'to': 2, 'be': 2, 'or': 1, 'not': 1}\n```",
             requirements=["No Counter."], constraints=MOD, starter='counts = {}\nfor w in "to be or not to be".split():\n    counts[w] += 1\nprint(counts)\n',
             solution='counts = {}\nfor w in "to be or not to be".split():\n    counts[w] = counts.get(w, 0) + 1\nprint(counts)', out="{'to': 2, 'be': 2, 'or': 1, 'not': 1}", hints=["The key doesn't exist the first time.", "counts.get(w, 0) + 1"]),
        task("real-world", "Phone book", "Read commands until `quit`: `add NAME NUMBER`, `find NAME` (any case), `delete NAME` and `count`. Store the entries in a dictionary keyed by lower-case name:\n\n```\n> add Ana 0700111\n> add Bo 0700222\n> find ana\nAna: 0700111\n> delete Bo\nDeleted Bo\n> find Bo\nNo entry for Bo\n> count\n1 entries\n> quit\n```",
             requirements=["Keep the name as typed for display."], constraints=MOD + INP, stdin="add Ana 0700111\nadd Bo 0700222\nfind ana\ndelete Bo\nfind Bo\ncount\nquit\n", starter="",
             solution='book = {}\nwhile True:\n    parts = input("> ").split()\n    if parts == ["quit"]:\n        break\n    if len(parts) == 3 and parts[0] == "add":\n        book[parts[1].lower()] = (parts[1], parts[2])\n    elif len(parts) == 2 and parts[0] == "find":\n        entry = book.get(parts[1].lower())\n        print(f"{entry[0]}: {entry[1]}" if entry else f"No entry for {parts[1]}")\n    elif len(parts) == 2 and parts[0] == "delete":\n        entry = book.pop(parts[1].lower(), None)\n        print(f"Deleted {entry[0]}" if entry else f"No entry for {parts[1]}")\n    elif parts == ["count"]:\n        print(f"{len(book)} entries")\n    else:\n        print("Unknown command")',
             out="> add Ana 0700111\n> add Bo 0700222\n> find ana\nAna: 0700111\n> delete Bo\nDeleted Bo\n> find Bo\nNo entry for Bo\n> count\n1 entries\n> quit", sample_lines=4,
             tests=[T("missing delete", "run_program('delete Zed\\nquit\\n').split(chr(10))[1]", "No entry for Zed", hidden=True)], hints=["Key: name.lower(); value: (name, number).", "pop(key, None) deletes safely."]),
    ],
    challenge=challenge("Intermediate", "Isomorphic words",
        "Two words are isomorphic if the letters of one can be replaced to get the other, with each letter always mapping to the same letter and no two letters mapping to the same one (`egg` and `add`). Write `isomorphic(a, b)` with two dictionaries:\n\n```\nTrue\nFalse\nTrue\n```",
        requirements=["Check both directions."], constraints=MOD, starter="",
        solution="def isomorphic(a, b):\n    if len(a) != len(b):\n        return False\n    forward, backward = {}, {}\n    for x, y in zip(a, b):\n        if forward.get(x, y) != y or backward.get(y, x) != x:\n            return False\n        forward[x] = y\n        backward[y] = x\n    return True\n\n\nprint(isomorphic('egg', 'add'))\nprint(isomorphic('foo', 'bar'))\nprint(isomorphic('paper', 'title'))",
        out="True\nFalse\nTrue", tests=[T("both ways", "[isomorphic('ab', 'aa'), isomorphic('aa', 'ab'), isomorphic('a', 'bc')]", [False, False, False], hidden=True)],
        hints=["forward maps a's letters to b's; backward the other way.", "Any disagreement means False."]),
)


L12 = lesson(
    title="Graph fundamentals",
    minutes=55,
    objectives=[
        "Describe graphs using vertices and edges.",
        "Represent a graph with an adjacency list.",
        "Explore a graph with breadth-first search.",
        "Explore a graph with depth-first search.",
        "Find the shortest path in an unweighted graph.",
    ],
    intro=P("""
        A road map, a social network, the links between web pages, the dependencies between tasks: all of these are **graphs**. Places, people or pages are joined by roads, friendships or links.

        Trees are graphs with strict rules; general graphs can have loops and any number of connections. Two simple searches, **breadth-first** and **depth-first**, answer most everyday graph questions: can I get there, what can I reach, and what's the shortest route?
    """),
    definition=P("""
        A **graph** is a set of **vertices** (nodes) joined by **edges**. In Python, the usual way to store one is an **adjacency list**: a dictionary mapping each vertex to a list of its neighbours:

        ```
        graph = {
            "A": ["B", "C"],
            "B": ["A", "D"],
            "C": ["A", "D"],
            "D": ["B", "C"],
        }
        ```

        Edges can be **undirected** (two-way, like friendship) or **directed** (one-way, like following someone).
    """),
    why=P("""
        - **Routes**: maps and sat-navs find paths through graphs of roads.
        - **Networks**: friend suggestions and "people you may know" walk social graphs.
        - **Dependencies**: build systems and course prerequisites are directed graphs.
    """),
    how=P("""
        1. Store the graph as a dict of lists.
        2. Keep a **visited** set so you never process a vertex twice (graphs can loop).
        3. **BFS**: use a queue; you reach vertices in order of distance from the start.
        4. **DFS**: use a stack or recursion; you go as deep as possible before backing up.
        5. For shortest paths without weights, use BFS and remember each vertex's parent.
    """),
    syntax=dict(
        code=D('''
            from collections import deque

            graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}

            def bfs(start):
                visited = {start}
                queue = deque([start])
                order = []
                while queue:
                    v = queue.popleft()
                    order.append(v)
                    for n in graph[v]:
                        if n not in visited:
                            visited.add(n)
                            queue.append(n)
                return order

            print(bfs("A"))
        '''),
        notes=[
            "A queue for BFS.",
            "A directed graph as an adjacency list.",
            "Breadth-first search...",
            "...the start is visited...",
            "...and waiting in the queue.",
            "The visiting order.",
            "While vertices are waiting...",
            "...take the oldest...",
            "...visit it...",
            "...and look at its neighbours.",
            "Not seen yet?",
            "Mark it...",
            "...and queue it.",
            "Every reachable vertex, nearest first.",
            "['A', 'B', 'C', 'D']",
        ],
    ),
    explanation=[
        dict(heading="Vertices and edges", body=P("""
            ```
            A --- B
            |     |
            C --- D --- E
            ```

            | Word | Meaning |
            |---|---|
            | vertex | a point (A, B, ...) |
            | edge | a connection between two vertices |
            | neighbours | vertices joined by an edge |
            | degree | how many edges a vertex has (D has 3) |
            | path | a sequence of edges (A-C-D-E) |
            | cycle | a path back to its start (A-B-D-C-A) |
        """)),
        dict(heading="Adjacency lists", body=P("""
            Build a graph from a list of edges:

            ```
            edges = [("A", "B"), ("A", "C"), ("B", "D")]
            graph = {}
            for a, b in edges:
                graph.setdefault(a, []).append(b)
                graph.setdefault(b, []).append(a)     # leave out for a directed graph
            ```

            An adjacency list uses O(V + E) space and makes "who are my neighbours?" fast. (An **adjacency matrix**, a V × V grid of True/False, uses O(V²) space.)
        """)),
        dict(heading="Breadth-first search", body=P("""
            BFS explores in rings: first the start's neighbours, then their neighbours, and so on. It uses a **queue**:

            ```
            visited = {start}
            queue = deque([start])
            while queue:
                v = queue.popleft()
                for n in graph[v]:
                    if n not in visited:
                        visited.add(n)
                        queue.append(n)
            ```

            Mark vertices as visited **when you queue them**, so none is queued twice. BFS takes O(V + E) time.
        """)),
        dict(heading="Depth-first search", body=P("""
            DFS follows one path as far as it can, then backs up. Recursion makes it short:

            ```
            def dfs(v, visited):
                visited.add(v)
                for n in graph[v]:
                    if n not in visited:
                        dfs(n, visited)
            ```

            It also takes O(V + E). DFS is handy for "can I reach it?", finding connected groups and detecting cycles; very deep graphs may need an explicit stack instead of recursion.
        """)),
        dict(heading="Shortest paths in unweighted graphs", body=P("""
            Because BFS reaches vertices in order of distance, the first time it finds the target is via a shortest route. Remember how you reached each vertex:

            ```
            parent = {start: None}
            ...
            if n not in parent:
                parent[n] = v
                queue.append(n)
            ```

            Then walk back from the target through `parent` and reverse the list. (With weighted edges, like road lengths, you need Dijkstra's algorithm instead.)
        """)),
    ],
    examples=[
        example("An adjacency list", '''
            edges = [("A", "B"), ("A", "C"), ("B", "D"), ("C", "D"), ("D", "E")]
            graph = {}
            for a, b in edges:
                graph.setdefault(a, []).append(b)
                graph.setdefault(b, []).append(a)
            print(graph["D"], len(graph["D"]))
            print(sorted(graph))
        ''', "['B', 'C', 'E'] 3\n['A', 'B', 'C', 'D', 'E']", [
            "Undirected edges.",
            "An empty graph.",
            "Each edge...",
            "...goes one way...",
            "...and back.",
            "D's neighbours and degree.",
            "All the vertices.",
        ]),
        example("Breadth-first search", '''
            from collections import deque

            graph = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D"], "D": ["B", "C", "E"], "E": ["D"]}

            def bfs(start):
                visited = {start}
                queue = deque([start])
                order = []
                while queue:
                    v = queue.popleft()
                    order.append(v)
                    for n in graph[v]:
                        if n not in visited:
                            visited.add(n)
                            queue.append(n)
                return order

            print(bfs("A"), bfs("E"))
        ''', "['A', 'B', 'C', 'D', 'E'] ['E', 'D', 'B', 'C', 'A']", [
            "A queue.",
            "The graph from the explanation.",
            "Breadth-first search.",
            "Seen so far.",
            "Waiting to be visited.",
            "The order of visits.",
            "While there's work...",
            "...take the oldest...",
            "...visit it...",
            "...check its neighbours...",
            "...new?",
            "Mark it...",
            "...and queue it.",
            "Done.",
            "Nearest vertices come first.",
        ]),
        example("Depth-first search", '''
            graph = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D"], "D": ["B", "C", "E"], "E": ["D"]}

            def dfs(v, visited, order):
                visited.add(v)
                order.append(v)
                for n in graph[v]:
                    if n not in visited:
                        dfs(n, visited, order)
                return order

            print(dfs("A", set(), []))
        ''', "['A', 'B', 'D', 'C', 'E']", [
            "The same graph.",
            "Depth-first search.",
            "Mark this vertex...",
            "...and record it.",
            "For each neighbour...",
            "...not seen yet...",
            "...go deeper straight away.",
            "The order.",
            "Goes A-B-D-C, backs up to D, then E.",
        ]),
        example("Shortest path with BFS", '''
            from collections import deque

            graph = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D"], "D": ["B", "C", "E"], "E": ["D"]}

            def shortest_path(start, goal):
                parent = {start: None}
                queue = deque([start])
                while queue:
                    v = queue.popleft()
                    if v == goal:
                        path = []
                        while v is not None:
                            path.append(v)
                            v = parent[v]
                        return path[::-1]
                    for n in graph[v]:
                        if n not in parent:
                            parent[n] = v
                            queue.append(n)
                return None

            print(shortest_path("A", "E"), shortest_path("C", "B"))
        ''', "['A', 'B', 'D', 'E'] ['C', 'A', 'B']", [
            "A queue.",
            "The graph.",
            "Find the fewest-edges route.",
            "How each vertex was reached (also the visited set).",
            "Start the queue.",
            "BFS loop.",
            "Next vertex.",
            "Reached the goal?",
            "Walk back...",
            "...through the parents...",
            "...collecting vertices...",
            "...to the start.",
            "Reverse into start-to-goal order.",
            "Otherwise check neighbours.",
            "New?",
            "Remember where we came from.",
            "Queue it.",
            "No route.",
            "Three edges; two edges.",
        ]),
        example("Connected groups", '''
            graph = {1: [2], 2: [1, 3], 3: [2], 4: [5], 5: [4], 6: []}

            def explore(v, seen, group):
                seen.add(v)
                group.append(v)
                for n in graph[v]:
                    if n not in seen:
                        explore(n, seen, group)

            seen = set()
            groups = []
            for v in graph:
                if v not in seen:
                    group = []
                    explore(v, seen, group)
                    groups.append(group)
            print(groups)
        ''', "[[1, 2, 3], [4, 5], [6]]", [
            "Three separate pieces.",
            "DFS that collects a group.",
            "Mark it.",
            "Add it.",
            "Each neighbour...",
            "...not seen...",
            "...joins the same group.",
            "Seen across all searches.",
            "The groups.",
            "Try every vertex...",
            "...that isn't in a group yet...",
            "...start a new group...",
            "...fill it with DFS...",
            "...and keep it.",
            "Three connected groups.",
        ]),
    ],
    applications=[
        dict(title="Maps", body="Shortest routes between places."),
        dict(title="Social networks", body="Friends of friends are two edges away."),
        dict(title="Build systems", body="Tasks run after their dependencies: a directed graph."),
        dict(title="Games and puzzles", body="Grids and mazes are graphs of squares."),
    ],
    comparison=dict(
        title="Breadth-first versus depth-first search",
        intro="Both visit every reachable vertex in O(V + E).",
        columns=["", "BFS", "DFS"],
        rows=[
            ["Uses", "a queue", "a stack or recursion"],
            ["Explores", "ring by ring", "one path deep, then backs up"],
            ["Shortest path (unweighted)", "yes", "no"],
            ["Good for", "distances, nearest things", "reachability, groups, cycles"],
        ],
    ),
    mistakes=[
        mistake("No visited set", '''
            def dfs(v):
                for n in graph[v]:
                    dfs(n)            # loops forever on a cycle
        ''', '''
            def dfs(v, visited):
                visited.add(v)
                for n in graph[v]:
                    if n not in visited:
                        dfs(n, visited)
        ''', "Graphs can loop; remember where you've been."),
        mistake("Marking visited too late in BFS", '''
            v = queue.popleft()
            visited.add(v)            # the same vertex may be queued many times
        ''', '''
            if n not in visited:
                visited.add(n)
                queue.append(n)
        ''', "Mark when you queue."),
        mistake("Forgetting the reverse edge", '''
            graph[a].append(b)        # only a → b
        ''', '''
            graph[a].append(b)
            graph[b].append(a)        # undirected
        ''', "Undirected edges go both ways."),
        mistake("Using DFS for shortest paths", '''
            dfs_path(start, goal)     # finds a path, not the shortest
        ''', '''
            bfs_path(start, goal)
        ''', "Only BFS guarantees the fewest edges."),
    ],
    best=[
        "Store graphs as a dict of neighbour lists.",
        "Always keep a visited set.",
        "Use BFS for distances and shortest paths.",
        "Use DFS for reachability and connected groups.",
        "Mark vertices as visited when you add them to the queue.",
    ],
    summary=[
        "A graph is vertices joined by edges, directed or undirected.",
        "An adjacency list maps each vertex to its neighbours.",
        "BFS uses a queue and explores ring by ring.",
        "DFS uses recursion or a stack and goes deep first.",
        "BFS with parent links finds shortest paths in unweighted graphs.",
    ],
    quiz=[
        output('''
            graph = {}
            for a, b in [("A", "B"), ("B", "C")]:
                graph.setdefault(a, []).append(b)
                graph.setdefault(b, []).append(a)
            print(graph["B"])
        ''', ["['A', 'C']", "['C']", "['A']"], 0, "B is joined to both A and C because each edge is added both ways.",
            whys={1: "The edge A-B is stored at B too.", 2: "The edge B-C adds C."}, topic="Adjacency lists"),
        output('''
            from collections import deque
            g = {1: [2, 3], 2: [4], 3: [4], 4: []}
            seen, q, order = {1}, deque([1]), []
            while q:
                v = q.popleft()
                order.append(v)
                for n in g[v]:
                    if n not in seen:
                        seen.add(n)
                        q.append(n)
            print(order)
        ''', ["[1, 2, 3, 4]", "[1, 2, 4, 3]", "[1, 3, 4, 2]"], 0, "BFS visits 1, then its neighbours 2 and 3, then 4.",
            whys={1: "That's depth-first order.", 2: "Neighbours are visited in list order."}, topic="Breadth-first search"),
        output('''
            g = {1: [2, 3], 2: [4], 3: [4], 4: []}
            def dfs(v, seen):
                seen.append(v)
                for n in g[v]:
                    if n not in seen:
                        dfs(n, seen)
                return seen
            print(dfs(1, []))
        ''', ["[1, 2, 4, 3]", "[1, 2, 3, 4]", "[1, 3, 4, 2]"], 0, "DFS goes 1 → 2 → 4 before backing up to visit 3.",
            whys={1: "That's breadth-first order.", 2: "2 comes before 3 in the list."}, topic="Depth-first search"),
        output('''
            g = {"A": ["B"], "B": ["C"], "C": []}
            print(len(g), sum(len(v) for v in g.values()))
        ''', ["3 2", "2 3", "3 3"], 0, "Three vertices and two directed edges.",
            whys={1: "len(g) counts the vertices.", 2: "C has no outgoing edges."}, topic="Vertices and edges"),
        choice("Which search finds the path with the fewest edges in an unweighted graph?", ["Breadth-first search", "Depth-first search", "Binary search", "Linear search"], 0,
               "BFS reaches vertices in order of distance.", whys={1: "DFS can find a long path first.", 2: "That's for sorted lists.", 3: "That's for lists."}, topic="Shortest paths in unweighted graphs"),
        choice("Why do graph searches need a visited set?", ["Graphs can contain cycles", "To sort the vertices", "To save the edges", "Python requires it"], 0,
               "Without it, a cycle would be followed forever.", whys={1: "It doesn't sort.", 2: "The edges are in the adjacency list.", 3: "It's about correctness."}, topic="Depth-first search"),
        error('''
            graph = {"A": ["B"], "B": ["A"]}
            def dfs(v):
                for n in graph[v]:
                    dfs(n)
            dfs("A")
        ''', 3, "With no visited set, A and B call each other forever.", raises="RecursionError", topic="Depth-first search"),
        blanks("Complete the BFS so it prints `['S', 'A', 'B']`.", '''
            from collections import deque
            g = {"S": ["A", "B"], "A": [], "B": []}
            seen, q, order = {"S"}, deque(["S"]), []
            while q:
                v = q.___()
                order.append(v)
                for n in g[v]:
                    if n not in seen:
                        seen.___(n)
                        q.append(n)
            print(order)
        ''', ["popleft", "add", "pop", "append"], ["popleft", "add"], "BFS takes from the front and marks vertices when queued.", expect="['S', 'A', 'B']", topic="Breadth-first search"),
        match([["Vertex", "A point in the graph"], ["Edge", "A connection between two vertices"], ["Degree", "How many edges a vertex has"], ["Cycle", "A path that returns to its start"]],
              prompt="Match each word to its meaning.", topic="Vertices and edges"),
        arrange("Arrange the lines so the program builds a directed graph and prints `{'A': ['B', 'C']}`.", ["graph = {}", 'for a, b in [("A", "B"), ("A", "C")]:', "    graph.setdefault(a, []).append(b)", "print(graph)"],
                "Empty dict, loop over edges, add each, print.", expect="{'A': ['B', 'C']}", topic="Adjacency lists"),
        write("Write `reachable(graph, start)` with DFS and print `sorted(reachable({1: [2], 2: [3], 3: [], 4: [1]}, 1))`: `[1, 2, 3]`.", "[1, 2, 3]", '''
            def reachable(graph, start):
                seen = set()
                def visit(v):
                    seen.add(v)
                    for n in graph[v]:
                        if n not in seen:
                            visit(n)
                visit(start)
                return seen

            print(sorted(reachable({1: [2], 2: [3], 3: [], 4: [1]}, 1)))
        ''', "Visit each unseen neighbour recursively.", topic="Depth-first search"),
    ],
    tasks=[
        task("easy", "Build an adjacency list", "Build an undirected graph from EDGES with setdefault, then print each vertex (sorted) with its neighbours:\n\n```\nA: ['B', 'C']\nB: ['A', 'D']\nC: ['A']\nD: ['B']\n```",
             requirements=["Add each edge both ways."], constraints=MOD, starter='EDGES = [("A", "B"), ("A", "C"), ("B", "D")]\n',
             solution='EDGES = [("A", "B"), ("A", "C"), ("B", "D")]\ngraph = {}\nfor a, b in EDGES:\n    graph.setdefault(a, []).append(b)\n    graph.setdefault(b, []).append(a)\nfor v in sorted(graph):\n    print(f"{v}: {graph[v]}")',
             out="A: ['B', 'C']\nB: ['A', 'D']\nC: ['A']\nD: ['B']", tests=[T("graph", "graph['D']", ["B"], hidden=True)], hints=["setdefault(a, []).append(b)", "Then the same for b."]),
        task("easy", "Degrees", "Print the degree (number of neighbours) of each vertex and the most connected vertex:\n\n```\nAna: 3\nBo: 1\nCy: 2\nDee: 2\nMost connected: Ana\n```",
             requirements=["Use len() on the lists."], constraints=MOD, starter='FRIENDS = {"Ana": ["Bo", "Cy", "Dee"], "Bo": ["Ana"], "Cy": ["Ana", "Dee"], "Dee": ["Ana", "Cy"]}\n',
             solution='FRIENDS = {"Ana": ["Bo", "Cy", "Dee"], "Bo": ["Ana"], "Cy": ["Ana", "Dee"], "Dee": ["Ana", "Cy"]}\nfor person, friends in FRIENDS.items():\n    print(f"{person}: {len(friends)}")\nprint("Most connected:", max(FRIENDS, key=lambda p: len(FRIENDS[p])))',
             out="Ana: 3\nBo: 1\nCy: 2\nDee: 2\nMost connected: Ana", tests=[T("max", "_calls('max') >= 1", True, hidden=True)], hints=["len(friends) is the degree.", "max(FRIENDS, key=...)"]),
        task("easy", "Edge count", "Count the edges of the undirected graph (each edge appears twice in the lists) and check whether two vertices are joined:\n\n```\nEdges: 4\nA-D joined: False\nC-D joined: True\n```",
             requirements=["Write joined(graph, a, b)."], constraints=MOD, starter='GRAPH = {"A": ["B", "C"], "B": ["A", "C"], "C": ["A", "B", "D"], "D": ["C"]}\n',
             solution='GRAPH = {"A": ["B", "C"], "B": ["A", "C"], "C": ["A", "B", "D"], "D": ["C"]}\n\n\ndef joined(graph, a, b):\n    return b in graph[a]\n\n\nprint("Edges:", sum(len(n) for n in GRAPH.values()) // 2)\nprint("A-D joined:", joined(GRAPH, "A", "D"))\nprint("C-D joined:", joined(GRAPH, "C", "D"))',
             out="Edges: 4\nA-D joined: False\nC-D joined: True", tests=[T("joined", "joined(GRAPH, 'B', 'A')", True, hidden=True)], hints=["Add up the list lengths and halve.", "b in graph[a]"]),
        task("easy", "Breadth-first order", "Write `bfs(graph, start)` returning the visiting order:\n\n```\n['home', 'park', 'shop', 'school', 'library']\n```",
             requirements=["Use a deque and a visited set."], constraints=MOD, starter='from collections import deque\n\nTOWN = {"home": ["park", "shop"], "park": ["home", "school"], "shop": ["home", "library"], "school": ["park"], "library": ["shop"]}\n',
             solution='from collections import deque\n\nTOWN = {"home": ["park", "shop"], "park": ["home", "school"], "shop": ["home", "library"], "school": ["park"], "library": ["shop"]}\n\n\ndef bfs(graph, start):\n    visited = {start}\n    queue = deque([start])\n    order = []\n    while queue:\n        v = queue.popleft()\n        order.append(v)\n        for n in graph[v]:\n            if n not in visited:\n                visited.add(n)\n                queue.append(n)\n    return order\n\n\nprint(bfs(TOWN, "home"))',
             out="['home', 'park', 'shop', 'school', 'library']", tests=[T("other", "bfs(TOWN, 'school')", ["school", "park", "home", "shop", "library"], hidden=True)], hints=["Mark when you queue.", "popleft takes the oldest."]),
        task("easy", "Depth-first order", "Write a recursive `dfs(graph, v, visited=None)` returning the visiting order:\n\n```\n['home', 'park', 'school', 'shop', 'library']\n```",
             requirements=["Recursive."], constraints=MOD, starter='TOWN = {"home": ["park", "shop"], "park": ["home", "school"], "shop": ["home", "library"], "school": ["park"], "library": ["shop"]}\n',
             solution='TOWN = {"home": ["park", "shop"], "park": ["home", "school"], "shop": ["home", "library"], "school": ["park"], "library": ["shop"]}\n\n\ndef dfs(graph, v, visited=None):\n    if visited is None:\n        visited = []\n    visited.append(v)\n    for n in graph[v]:\n        if n not in visited:\n            dfs(graph, n, visited)\n    return visited\n\n\nprint(dfs(TOWN, "home"))',
             out="['home', 'park', 'school', 'shop', 'library']", tests=[T("fresh", "[dfs(TOWN, 'library')[0], len(dfs(TOWN, 'library'))]", ["library", 5], hidden=True)], hints=["Use None as the default, not [].", "Go deeper before trying the next neighbour."]),
        task("intermediate", "Can I get there?", "In a directed graph of one-way streets, write `can_reach(graph, start, goal)` with BFS or DFS:\n\n```\nA -> E: True\nE -> A: False\nC -> C: True\n```",
             requirements=["Directed edges."], constraints=MOD, starter='STREETS = {"A": ["B"], "B": ["C", "D"], "C": [], "D": ["E"], "E": []}\nTRIPS = [("A", "E"), ("E", "A"), ("C", "C")]\n',
             solution='STREETS = {"A": ["B"], "B": ["C", "D"], "C": [], "D": ["E"], "E": []}\nTRIPS = [("A", "E"), ("E", "A"), ("C", "C")]\n\n\ndef can_reach(graph, start, goal):\n    stack = [start]\n    seen = set()\n    while stack:\n        v = stack.pop()\n        if v == goal:\n            return True\n        if v in seen:\n            continue\n        seen.add(v)\n        stack.extend(graph[v])\n    return False\n\n\nfor a, b in TRIPS:\n    print(f"{a} -> {b}: {can_reach(STREETS, a, b)}")',
             out="A -> E: True\nE -> A: False\nC -> C: True", tests=[T("cycle", "can_reach({1: [2], 2: [1], 3: []}, 1, 3)", False, hidden=True)], hints=["A start equal to the goal is reachable.", "A seen set stops cycles."]),
        task("intermediate", "Distances from home", "Use BFS to find how many edges each place is from `home`, returning a dict:\n\n```\nhome: 0\npark: 1\nshop: 1\nschool: 2\nlibrary: 2\npool: 3\n```",
             requirements=["Distance of a neighbour = distance of v + 1."], constraints=MOD, starter='from collections import deque\n\nTOWN = {"home": ["park", "shop"], "park": ["home", "school"], "shop": ["home", "library"], "school": ["park", "pool"], "library": ["shop"], "pool": ["school"]}\n',
             solution='from collections import deque\n\nTOWN = {"home": ["park", "shop"], "park": ["home", "school"], "shop": ["home", "library"], "school": ["park", "pool"], "library": ["shop"], "pool": ["school"]}\n\n\ndef distances(graph, start):\n    dist = {start: 0}\n    queue = deque([start])\n    while queue:\n        v = queue.popleft()\n        for n in graph[v]:\n            if n not in dist:\n                dist[n] = dist[v] + 1\n                queue.append(n)\n    return dist\n\n\nfor place, d in distances(TOWN, "home").items():\n    print(f"{place}: {d}")',
             out="home: 0\npark: 1\nshop: 1\nschool: 2\nlibrary: 2\npool: 3", tests=[T("from pool", "distances(TOWN, 'pool')['library']", 5, hidden=True)], hints=["The dist dict doubles as the visited set.", "dist[n] = dist[v] + 1"]),
        task("intermediate", "Shortest route", "Write `shortest_path(graph, start, goal)` using BFS with parent links, returning a list of vertices or None:\n\n```\nhome -> park -> school -> pool\nlibrary -> shop -> home\nNo route\n```",
             requirements=["Walk back through the parents."], constraints=MOD, starter='from collections import deque\n\nTOWN = {"home": ["park", "shop"], "park": ["home", "school"], "shop": ["home", "library"], "school": ["park", "pool"], "library": ["shop"], "pool": ["school"], "island": []}\n',
             solution='from collections import deque\n\nTOWN = {"home": ["park", "shop"], "park": ["home", "school"], "shop": ["home", "library"], "school": ["park", "pool"], "library": ["shop"], "pool": ["school"], "island": []}\n\n\ndef shortest_path(graph, start, goal):\n    parent = {start: None}\n    queue = deque([start])\n    while queue:\n        v = queue.popleft()\n        if v == goal:\n            path = []\n            while v is not None:\n                path.append(v)\n                v = parent[v]\n            return path[::-1]\n        for n in graph[v]:\n            if n not in parent:\n                parent[n] = v\n                queue.append(n)\n    return None\n\n\nfor a, b in [("home", "pool"), ("library", "home"), ("home", "island")]:\n    path = shortest_path(TOWN, a, b)\n    print(" -> ".join(path) if path else "No route")',
             out="home -> park -> school -> pool\nlibrary -> shop -> home\nNo route", tests=[T("same", "shortest_path(TOWN, 'park', 'park')", ["park"], hidden=True)], hints=["parent[n] = v when you first see n.", "Reverse the path you collect walking back."]),
        task("intermediate", "Friends of friends", "Suggest friends for a person: people exactly two steps away who aren't already friends, sorted, with how many mutual friends each has:\n\n```\nCy (2 mutual)\nEve (1 mutual)\n```",
             requirements=["Use sets."], constraints=MOD, starter='FRIENDS = {"Ana": ["Bo", "Dee"], "Bo": ["Ana", "Cy"], "Cy": ["Bo", "Dee"], "Dee": ["Ana", "Cy", "Eve"], "Eve": ["Dee"]}\n',
             solution='FRIENDS = {"Ana": ["Bo", "Dee"], "Bo": ["Ana", "Cy"], "Cy": ["Bo", "Dee"], "Dee": ["Ana", "Cy", "Eve"], "Eve": ["Dee"]}\n\n\ndef suggestions(person):\n    mine = set(FRIENDS[person])\n    counts = {}\n    for friend in mine:\n        for other in FRIENDS[friend]:\n            if other != person and other not in mine:\n                counts[other] = counts.get(other, 0) + 1\n    return sorted(counts.items())\n\n\nfor name, mutual in suggestions("Ana"):\n    print(f"{name} ({mutual} mutual)")',
             out="Cy (2 mutual)\nEve (1 mutual)", tests=[T("eve", "suggestions('Eve')", [["Ana", 1], ["Cy", 1]], hidden=True)], hints=["Look at each friend's friends.", "Skip the person and existing friends."]),
        task("intermediate", "Count the islands", "In the grid, `#` is land. Land squares touching up, down, left or right form one island. Count the islands with DFS from each unvisited land square:\n\n```\nIslands: 3\n```",
             requirements=["Treat the grid as a graph."], constraints=MOD, starter='GRID = ["##..#", "#...#", "..#..", "....."]\n',
             solution='GRID = ["##..#", "#...#", "..#..", "....."]\n\n\ndef count_islands(grid):\n    seen = set()\n    islands = 0\n    for r in range(len(grid)):\n        for c in range(len(grid[0])):\n            if grid[r][c] == "#" and (r, c) not in seen:\n                islands += 1\n                stack = [(r, c)]\n                while stack:\n                    y, x = stack.pop()\n                    if (y, x) in seen:\n                        continue\n                    seen.add((y, x))\n                    for dy, dx in [(1, 0), (-1, 0), (0, 1), (0, -1)]:\n                        ny, nx = y + dy, x + dx\n                        if 0 <= ny < len(grid) and 0 <= nx < len(grid[0]) and grid[ny][nx] == "#":\n                            stack.append((ny, nx))\n    return islands\n\n\nprint("Islands:", count_islands(GRID))',
             out="Islands: 3", tests=[T("more", "[count_islands(['...']), count_islands(['#.#', '.#.']), count_islands(['##', '##'])]", [0, 3, 1], hidden=True)], hints=["Start a new island at each unseen land square.", "Explore its whole island so its squares are marked."]),
        task("advanced", "Task order", "Tasks depend on others: `DEPS[t]` lists what must be done before t. Find an order that respects every dependency with **Kahn's algorithm**: count each task's unmet dependencies, start with those at zero (in alphabetical order), and as each task finishes reduce the counts of the tasks that depend on it. Report a cycle if tasks remain:\n\n```\n['buy', 'cook', 'invite', 'eat']\nCycle!\n```",
             requirements=["Use a deque or a sorted list as the ready queue."], constraints=MOD, starter='DEPS = {"buy": [], "cook": ["buy"], "invite": [], "eat": ["cook", "invite"]}\nLOOP = {"a": ["b"], "b": ["a"]}\n',
             solution='DEPS = {"buy": [], "cook": ["buy"], "invite": [], "eat": ["cook", "invite"]}\nLOOP = {"a": ["b"], "b": ["a"]}\n\n\ndef task_order(deps):\n    waiting = {t: len(d) for t, d in deps.items()}\n    users = {t: [] for t in deps}\n    for t, d in deps.items():\n        for before in d:\n            users[before].append(t)\n    ready = sorted(t for t, n in waiting.items() if n == 0)\n    order = []\n    while ready:\n        t = ready.pop(0)\n        order.append(t)\n        for u in users[t]:\n            waiting[u] -= 1\n            if waiting[u] == 0:\n                ready.append(u)\n                ready.sort()\n    return order if len(order) == len(deps) else None\n\n\nprint(task_order(DEPS))\nprint(task_order(LOOP) or "Cycle!")',
             out="['buy', 'cook', 'invite', 'eat']\nCycle!", tests=[T("chain", "task_order({'c': ['b'], 'b': ['a'], 'a': []})", ["a", "b", "c"], hidden=True)], hints=["waiting[t] is how many dependencies t still needs.", "users[x] lists tasks that need x."]),
        task("advanced", "Detect a cycle", "Write `has_cycle(graph)` for a **directed** graph using DFS with three colours: unvisited, in progress (on the current path) and done. Meeting an in-progress vertex means a cycle:\n\n```\nFalse\nTrue\nTrue\n```",
             requirements=["Recursive DFS."], constraints=MOD, starter='A = {"x": ["y"], "y": ["z"], "z": []}\nB = {"x": ["y"], "y": ["z"], "z": ["x"]}\nC = {"s": ["s"]}\n',
             solution='A = {"x": ["y"], "y": ["z"], "z": []}\nB = {"x": ["y"], "y": ["z"], "z": ["x"]}\nC = {"s": ["s"]}\n\n\ndef has_cycle(graph):\n    state = {v: "new" for v in graph}\n\n    def visit(v):\n        state[v] = "active"\n        for n in graph[v]:\n            if state[n] == "active":\n                return True\n            if state[n] == "new" and visit(n):\n                return True\n        state[v] = "done"\n        return False\n\n    return any(state[v] == "new" and visit(v) for v in graph)\n\n\nprint(has_cycle(A))\nprint(has_cycle(B))\nprint(has_cycle(C))',
             out="False\nTrue\nTrue", tests=[T("diamond", "has_cycle({'a': ['b', 'c'], 'b': ['d'], 'c': ['d'], 'd': []})", False, hidden=True)], hints=["\"active\" means on the current DFS path.", "Two paths reaching the same done vertex is not a cycle."]),
        task("advanced", "Word ladder", "Change one letter at a time to turn one word into another, using only words in WORDS. Use BFS where two words are neighbours if they differ in exactly one letter:\n\n```\ncold -> cord -> card -> ward -> warm\nNo ladder\n```",
             requirements=["Return the shortest ladder or None."], constraints=MOD, starter='from collections import deque\n\nWORDS = ["cold", "cord", "card", "ward", "warm", "worm", "word", "wore", "core"]\n',
             solution='from collections import deque\n\nWORDS = ["cold", "cord", "card", "ward", "warm", "worm", "word", "wore", "core"]\n\n\ndef one_apart(a, b):\n    return sum(x != y for x, y in zip(a, b)) == 1\n\n\ndef ladder(start, goal, words):\n    parent = {start: None}\n    queue = deque([start])\n    while queue:\n        w = queue.popleft()\n        if w == goal:\n            path = []\n            while w:\n                path.append(w)\n                w = parent[w]\n            return path[::-1]\n        for n in words:\n            if n not in parent and one_apart(w, n):\n                parent[n] = w\n                queue.append(n)\n    return None\n\n\nfor a, b in [("cold", "warm"), ("cold", "fish")]:\n    path = ladder(a, b, WORDS)\n    print(" -> ".join(path) if path else "No ladder")',
             out="cold -> cord -> card -> ward -> warm\nNo ladder", tests=[T("short", "ladder('cord', 'word', WORDS)", ["cord", "word"], hidden=True)], hints=["Neighbours are words one letter apart.", "Same BFS-with-parents as a shortest path."]),
        task("debugging", "Fix: endless search", "The DFS never stops because it has no visited set. Add one:\n\n```\n['A', 'B', 'C']\n```",
             requirements=["Keep it recursive."], constraints=MOD, starter='GRAPH = {"A": ["B"], "B": ["A", "C"], "C": ["B"]}\n\n\ndef dfs(v, order):\n    order.append(v)\n    for n in GRAPH[v]:\n        dfs(n, order)\n    return order\n\n\nprint(dfs("A", []))\n',
             solution='GRAPH = {"A": ["B"], "B": ["A", "C"], "C": ["B"]}\n\n\ndef dfs(v, order):\n    order.append(v)\n    for n in GRAPH[v]:\n        if n not in order:\n            dfs(n, order)\n    return order\n\n\nprint(dfs("A", []))', out="['A', 'B', 'C']", hints=["A and B keep calling each other.", "Only visit neighbours not in order yet."]),
        task("debugging", "Fix: one-way friendships", "Friendships are two-way, but the graph only stores one direction, so Bo appears to have no friends. Fix the graph building:\n\n```\nAna: ['Bo', 'Cy']\nBo: ['Ana']\nCy: ['Ana']\n```",
             requirements=["Keep setdefault."], constraints=MOD, starter='PAIRS = [("Ana", "Bo"), ("Ana", "Cy")]\ngraph = {}\nfor a, b in PAIRS:\n    graph.setdefault(a, []).append(b)\nfor person in ["Ana", "Bo", "Cy"]:\n    print(f"{person}: {graph.get(person, [])}")\n',
             solution='PAIRS = [("Ana", "Bo"), ("Ana", "Cy")]\ngraph = {}\nfor a, b in PAIRS:\n    graph.setdefault(a, []).append(b)\n    graph.setdefault(b, []).append(a)\nfor person in ["Ana", "Bo", "Cy"]:\n    print(f"{person}: {graph.get(person, [])}")', out="Ana: ['Bo', 'Cy']\nBo: ['Ana']\nCy: ['Ana']", hints=["Each edge must be stored at both ends.", "Add graph.setdefault(b, []).append(a)."]),
        task("real-world", "Train journey planner", "Stations and direct lines are given. Read `FROM TO` journeys until `done` and print the route with the fewest stops (using BFS) and the number of stops, or `No route` / `Unknown station`:\n\n```\nJourney: Leeds Hull\nLeeds -> York -> Hull (2 stops)\nJourney: hull leeds\nHull -> York -> Leeds (2 stops)\nJourney: Leeds Paris\nUnknown station\nJourney: done\n```",
             requirements=["Match station names in any case."], constraints=MOD + INP, stdin="Leeds Hull\nhull leeds\nLeeds Paris\ndone\n",
             starter='from collections import deque\n\nLINES = [("Leeds", "York"), ("York", "Hull"), ("Leeds", "Bradford"), ("York", "Scarborough")]\n',
             solution='from collections import deque\n\nLINES = [("Leeds", "York"), ("York", "Hull"), ("Leeds", "Bradford"), ("York", "Scarborough")]\ngraph = {}\nfor a, b in LINES:\n    graph.setdefault(a, []).append(b)\n    graph.setdefault(b, []).append(a)\nNAMES = {name.lower(): name for name in graph}\n\n\ndef route(start, goal):\n    parent = {start: None}\n    queue = deque([start])\n    while queue:\n        v = queue.popleft()\n        if v == goal:\n            path = []\n            while v:\n                path.append(v)\n                v = parent[v]\n            return path[::-1]\n        for n in graph[v]:\n            if n not in parent:\n                parent[n] = v\n                queue.append(n)\n    return None\n\n\nwhile True:\n    line = input("Journey: ").strip()\n    if line == "done":\n        break\n    parts = line.lower().split()\n    if len(parts) != 2 or parts[0] not in NAMES or parts[1] not in NAMES:\n        print("Unknown station")\n        continue\n    path = route(NAMES[parts[0]], NAMES[parts[1]])\n    if path:\n        print(f"{\' -> \'.join(path)} ({len(path) - 1} stops)")\n    else:\n        print("No route")',
             out="Journey: Leeds Hull\nLeeds -> York -> Hull (2 stops)\nJourney: hull leeds\nHull -> York -> Leeds (2 stops)\nJourney: Leeds Paris\nUnknown station\nJourney: done", sample_lines=2,
             tests=[T("long", "run_program('Bradford Scarborough\\ndone\\n').split(chr(10))[1]", "Bradford -> Leeds -> York -> Scarborough (3 stops)", hidden=True)], hints=["Map lower-case names to the proper names.", "Stops = len(path) - 1."]),
    ],
    challenge=challenge("Intermediate", "Is it a tree?",
        "An undirected graph is a tree if it is connected and has exactly one fewer edge than vertices. Write `is_tree(graph)`:\n\n```\nTrue\nFalse\nFalse\n```",
        requirements=["Check the edge count and connectivity."], constraints=MOD, starter="",
        solution="def is_tree(graph):\n    if not graph:\n        return True\n    edges = sum(len(n) for n in graph.values()) // 2\n    if edges != len(graph) - 1:\n        return False\n    start = next(iter(graph))\n    seen = {start}\n    stack = [start]\n    while stack:\n        v = stack.pop()\n        for n in graph[v]:\n            if n not in seen:\n                seen.add(n)\n                stack.append(n)\n    return len(seen) == len(graph)\n\n\nprint(is_tree({1: [2, 3], 2: [1], 3: [1]}))\nprint(is_tree({1: [2, 3], 2: [1, 3], 3: [2, 1]}))\nprint(is_tree({1: [2], 2: [1], 3: [4], 4: [3]}))",
        out="True\nFalse\nFalse", tests=[T("single", "is_tree({'a': []})", True, hidden=True)],
        hints=["Each undirected edge is listed twice.", "Then check every vertex is reachable from one start."]),
)

# Python Academy lesson content, units 4-6. Checked by verify_lessons.py.
from lessons_u1_3 import arrange, blanks, choice, error, match, output, write

L = {}

# ============================== Unit 4: Loops ==============================

L["u4-l1"] = dict(
    objective="Repeat code once for every item in a sequence with a for loop.",
    explain=[
        "A `for` loop runs its indented block once for every item. In `for letter in \"abc\":` the variable `letter` is `\"a\"`, then `\"b\"`, then `\"c\"`.",
        "The variable after `for` is an ordinary variable that holds the current item. Name it after what the items are: `for price in prices:`.",
        "A common pattern is the running total: set `total = 0` before the loop, add to it inside the loop, and use it after the loop, on a line that isn't indented.",
    ],
    example='for letter in "hey":\n    print(letter)\n\ntotal = 0\nfor n in [4, 5, 6]:\n    total = total + n\nprint("Total:", total)',
    exercises=[
        output('for c in "abc":\n    print(c)', ["a\nb\nc", "abc", "c\nb\na"], explain="The block runs once per character, in order, and each `print` starts a new line."),
        output("total = 0\nfor n in [1, 2, 3]:\n    total = total + n\nprint(total)", ["6", "3", "1\n3\n6"],
               explain="The `print` isn't indented, so it runs once, after the loop has added 1, 2 and 3."),
        output('for n in [1, 2, 3]:\n    print(n * 10)\nprint("done")', ["10\n20\n30\ndone", "10\ndone\n20\ndone\n30\ndone", "10\n20\n30"],
               explain="Only the indented line repeats. `print(\"done\")` runs once at the end."),
        blanks("Fill the gap so the loop prints each fruit.", 'for fruit ___ ["apple", "kiwi"]:\n    print(fruit)', ["in", "of", "from"], ["in"],
               explain="A for loop is written `for item in items:`.", expect="apple\nkiwi"),
        error('names = ["Ana", "Bo"]\nfor name in names\n    print(name)', 1, "The `for` line must end with a colon.", raises="SyntaxError"),
        arrange("Order the lines so the program counts the words and prints 3.",
                ["count = 0", 'for word in ["hi", "yo", "hey"]:', "    count = count + 1", "print(count)"],
                explain="Start the count before the loop, add one inside it, print after it.", expect="3"),
        match([["for x in items:", "Repeats for each item"], ["x", "Holds the current item"], ["Indented block", "Runs once per item"], ["Line after the loop", "Runs once, at the end"]]),
        write("Use a `for` loop to set `total` to the sum of `prices`, then print it.",
              "prices = [3, 8, 5]\n",
              'check("total", lambda: total, 16)\ncheck("prints 16", lambda: _OUTPUT.strip(), "16")\ncheck("uses a for loop", lambda: "for " in _CODE, True)\n'
              'check("works for other prices", lambda: rerun(prices=[1, 1, 1, 1])["total"], 4, hidden=True)\n'
              'check("works for an empty list", lambda: rerun(prices=[])["total"], 0, hidden=True)\n',
              "prices = [3, 8, 5]\ntotal = 0\nfor p in prices:\n    total = total + p\nprint(total)\n",
              "Start with `total = 0`, then `for p in prices:` and add `p` to `total` inside the loop."),
    ],
)

L["u4-l2"] = dict(
    objective="Count with range() to repeat something a set number of times.",
    explain=[
        "`range(5)` gives the numbers 0, 1, 2, 3, 4: it starts at 0 and stops **before** 5. So `for i in range(5):` runs 5 times.",
        "With two numbers you choose the start: `range(2, 6)` is 2, 3, 4, 5. A third number is the step: `range(0, 10, 3)` is 0, 3, 6, 9, and a negative step counts down.",
        "`range` doesn't build a list by itself. Wrap it in `list()` to see the numbers: `list(range(3))` is `[0, 1, 2]`.",
    ],
    example='for i in range(3):\n    print("Hello", i)\nprint(list(range(2, 6)))\nprint(list(range(0, 10, 3)))',
    exercises=[
        output("print(list(range(4)))", ["[0, 1, 2, 3]", "[1, 2, 3, 4]", "[0, 1, 2, 3, 4]"], explain="It starts at 0 and stops before 4."),
        output("print(list(range(2, 5)))", ["[2, 3, 4]", "[2, 3, 4, 5]", "[3, 4, 5]"], explain="It starts at 2 and stops before 5."),
        output("for i in range(0, 10, 4):\n    print(i)", ["0\n4\n8", "0\n4\n8\n12", "4\n8"], explain="It counts in steps of 4 and stops before 10."),
        choice("How many times does `for i in range(5):` run its block?", ["5", "4", "6", "It depends on i"], explain="`range(5)` has five numbers: 0 to 4."),
        blanks("Fill the gap so it prints the numbers 1 to 5.", "for i in range(1, ___):\n    print(i)", ["5", "6", "4"], ["6"],
               explain="The stop number isn't included, so to reach 5 you stop at 6.", expect="1\n2\n3\n4\n5"),
        error('for i in range(3):\n    print("Row " + i)', 1, "`i` is a number, and text can't be joined to a number with `+`. Use `str(i)` or a comma.", raises="TypeError"),
        match([["range(3)", "0, 1, 2"], ["range(1, 4)", "1, 2, 3"], ["range(0, 6, 2)", "0, 2, 4"], ["range(3, 0, -1)", "3, 2, 1"]]),
        write("Use `range()` to set `squares` to the sum of the squares of 1 to `n`. For n = 5 that is 1 + 4 + 9 + 16 + 25 = 55.",
              "n = 5\n",
              'check("n = 5", lambda: squares, 55)\ncheck("uses range", lambda: "range(" in _CODE, True)\n'
              'check("n = 3", lambda: rerun(n=3)["squares"], 14, hidden=True)\ncheck("n = 1", lambda: rerun(n=1)["squares"], 1, hidden=True)\n',
              "n = 5\nsquares = 0\nfor i in range(1, n + 1):\n    squares = squares + i * i\n",
              "Loop `for i in range(1, n + 1):` so `n` itself is included, and add `i * i` each time."),
    ],
)

L["u4-l3"] = dict(
    objective="Repeat code for as long as a condition stays true with a while loop.",
    explain=[
        "A `while` loop checks its condition, runs its block if it is `True`, then checks again. It stops as soon as the condition is `False`.",
        "Something inside the loop must move it towards stopping, usually by changing a variable. If nothing changes, the condition stays `True` and the loop never ends.",
        "Use `while` when you don't know in advance how many times to repeat, like doubling money until it reaches 100. When you loop over items or a known count, `for` is simpler.",
    ],
    example='count = 3\nwhile count > 0:\n    print(count)\n    count = count - 1\nprint("Lift off!")\n\nmoney = 1\ndays = 0\nwhile money < 100:\n    money = money * 2\n    days = days + 1\nprint(days, "days")',
    exercises=[
        output("n = 1\nwhile n < 20:\n    n = n * 3\nprint(n)", ["27", "9", "20"], explain="n becomes 3, 9, then 27. At 27 the condition is False and the loop stops."),
        output("x = 3\nwhile x > 0:\n    print(x)\n    x = x - 1", ["3\n2\n1", "3\n2\n1\n0", "2\n1\n0"], explain="When x reaches 0, `x > 0` is False, so 0 is never printed."),
        choice("What is wrong with this loop?", ["It never stops: n never changes", "It never runs", "It runs only once", "Nothing"],
               code="n = 1\nwhile n > 0:\n    print(n)", explain="Nothing inside the loop changes `n`, so `n > 0` stays True for ever."),
        choice("When is a while loop a better fit than a for loop?", ["When you don't know how many times it must repeat", "When you loop over a list", "When you need range()", "Never"],
               explain="`while` repeats until a condition changes. For a known list or count, `for` is clearer."),
        blanks("Fill the gap so it keeps adding until the total reaches 10.", "total = 0\nn = 1\n___ total < 10:\n    total = total + n\n    n = n + 1\nprint(total)",
               ["while", "for", "if"], ["while"], explain="It must repeat while the total is under 10: 1, 3, 6, 10.", expect="10"),
        arrange("Order the lines so the program prints 10, 6 and 2.", ["n = 10", "while n > 0:", "    print(n)", "    n = n - 4"],
                explain="Print first, then subtract 4, so the values printed are 10, 6, 2.", expect="10\n6\n2"),
        error('count = 0\nwhile count < 3:\n    print(count)\n    count = count + "1"', 3, "`\"1\"` is text, so it can't be added to the number `count`.", raises="TypeError"),
        write("The balance grows by 10% each year. Use a `while` loop to set `years` to the number of years until `balance` is at least 200.",
              "balance = 100\n",
              'check("from 100", lambda: years, 8)\ncheck("uses while", lambda: "while" in _CODE, True)\n'
              'check("from 150", lambda: rerun(balance=150)["years"], 4, hidden=True)\ncheck("already 200", lambda: rerun(balance=200)["years"], 0, hidden=True)\n',
              "balance = 100\nyears = 0\nwhile balance < 200:\n    balance = balance * 1.1\n    years = years + 1\n",
              "Start `years = 0`. While `balance < 200`, multiply the balance by 1.1 and add 1 to `years`."),
    ],
)

L["u4-l4"] = dict(
    objective="Stop a loop early with break, or skip ahead with continue.",
    explain=[
        "`break` leaves the loop straight away, even if there are items left. It's handy when searching: stop as soon as you find what you want.",
        "`continue` skips the rest of the block for this item and goes on to the next one.",
        "`while True:` loops for ever on its own, so it is always paired with a `break` inside an `if`.",
    ],
    example='for n in [3, 8, -1, 5]:\n    if n < 0:\n        print("Negative found, stopping")\n        break\n    print(n)\n\nfor n in range(6):\n    if n % 2 == 0:\n        continue\n    print("odd:", n)',
    exercises=[
        output("for n in [1, 2, 3, 4]:\n    if n == 3:\n        break\n    print(n)", ["1\n2", "1\n2\n3", "1\n2\n4"], explain="At 3 the loop stops completely, before printing."),
        output("for n in [1, 2, 3, 4]:\n    if n == 3:\n        continue\n    print(n)", ["1\n2\n4", "1\n2", "1\n2\n3\n4"], explain="At 3 the print is skipped, then the loop carries on with 4."),
        match([["break", "Leaves the loop now"], ["continue", "Skips to the next item"], ["while True:", "Loops until a break"], ["Searching a list", "A good use for break"]]),
        blanks("Fill the gap so the loop stops at the first word longer than 3 letters.",
               'for word in ["hi", "cat", "zebra", "ox"]:\n    if len(word) > 3:\n        print(word)\n        ___', ["break", "continue", "stop"], ["break"],
               explain="`break` ends the loop once the first long word is found.", expect="zebra"),
        output("n = 0\nwhile True:\n    n = n + 5\n    if n > 12:\n        break\nprint(n)", ["15", "12", "10"], explain="n goes 5, 10, 15. 15 is the first value over 12, so the loop breaks there."),
        error("for n in range(5):\n    if n == 2:\n    continue\n    print(n)", 2, "The line inside the `if` must be indented further than the `if`.", raises="IndentationError"),
        choice("What does `continue` do inside a loop?", ["Skips the rest of this round and starts the next", "Ends the loop", "Restarts from the first item", "Pauses the program"],
               explain="`continue` moves on to the next item. `break` is the one that ends the loop."),
        write("Set `first_big` to the first number in `numbers` greater than 10. Use a loop with `break`. If there is none, leave it as `None`.",
              "numbers = [4, 7, 12, 9, 20]\nfirst_big = None\n",
              'check("finds 12", lambda: first_big, 12)\ncheck("uses break", lambda: "break" in _CODE, True)\n'
              'check("none found", lambda: rerun(numbers=[1, 2, 3])["first_big"], None, hidden=True)\n'
              'check("first item", lambda: rerun(numbers=[50, 60])["first_big"], 50, hidden=True)\n',
              "numbers = [4, 7, 12, 9, 20]\nfirst_big = None\nfor n in numbers:\n    if n > 10:\n        first_big = n\n        break\n",
              "Loop over `numbers`. When `n > 10`, store it in `first_big` and `break`."),
    ],
)

L["u4-c"] = dict(
    objective="Combine a loop and an if / elif chain in the classic FizzBuzz puzzle.",
    explain=[
        "Go through the numbers 1 to `n`. For multiples of 3 print `Fizz`, for multiples of 5 print `Buzz`, for multiples of both print `FizzBuzz`, and otherwise print the number.",
        "Order matters: check \"both\" first, or 15 will stop at `Fizz`. The tests change `n`.",
    ],
    example="for i in range(1, 4):\n    print(i, i % 3 == 0)",
    exercises=[
        write("Print FizzBuzz from 1 to `n`, one value per line.",
              "n = 15\n",
              'check("1 to 15", lambda: _OUTPUT.split(), ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz", "11", "Fizz", "13", "14", "FizzBuzz"])\n'
              'check("1 to 5", lambda: run_with(n=5).split(), ["1", "2", "Fizz", "4", "Buzz"])\n'
              'check("30 ends with FizzBuzz", lambda: run_with(n=30).split()[-1], "FizzBuzz", hidden=True)\n'
              'check("n = 0 prints nothing", lambda: run_with(n=0), "", hidden=True)\n',
              'n = 15\nfor i in range(1, n + 1):\n    if i % 15 == 0:\n        print("FizzBuzz")\n    elif i % 3 == 0:\n        print("Fizz")\n    elif i % 5 == 0:\n        print("Buzz")\n    else:\n        print(i)\n',
              "Loop with `range(1, n + 1)`. Check `i % 15 == 0` first, then 3, then 5, and `else:` prints `i`."),
    ],
)

# ======================= Unit 5: Lists and Dictionaries =======================

L["u5-l1"] = dict(
    objective="Keep several values in order in a list, and read, change and add items.",
    explain=[
        "A list holds items in order inside square brackets: `colors = [\"red\", \"green\"]`. Items can be of any type.",
        "Each item has an index starting at 0: `colors[0]` is the first item. Negative indexes count from the end, so `colors[-1]` is the last. You can change an item with `colors[0] = \"pink\"`.",
        "`colors.append(\"blue\")` adds an item at the end, `len(colors)` counts the items, and `\"red\" in colors` checks whether an item is there.",
    ],
    example='colors = ["red", "green"]\ncolors.append("blue")\nprint(colors)\nprint(colors[0], colors[-1])\nprint(len(colors))\nprint("green" in colors)',
    exercises=[
        output("nums = [10, 20, 30]\nprint(nums[1])", ["20", "10", "30"], explain="Indexes start at 0, so index 1 is the second item."),
        output("nums = [10, 20, 30]\nprint(nums[-1])", ["30", "10", "Error"], explain="`-1` means the last item."),
        output('pets = ["cat"]\npets.append("dog")\nprint(pets)', ["['cat', 'dog']", "['dog', 'cat']", "['cat']"], explain="`append` adds to the end."),
        blanks("Fill the gap to add 5 to the list, so it has 3 items.", "scores = [7, 9]\nscores.___(5)\nprint(len(scores))", ["append", "add", "push"], ["append"],
               explain="Lists grow with `append`.", expect="3"),
        error('items = ["a", "b", "c"]\nprint(items[3])', 1, "A list of 3 items has indexes 0, 1 and 2. Index 3 doesn't exist.", raises="IndexError"),
        match([["nums[0]", "First item"], ["nums[-1]", "Last item"], ["len(nums)", "How many items"], ["x in nums", "Is x in the list?"]]),
        output('letters = ["a", "b", "c"]\nletters[1] = "z"\nprint(letters)', ["['a', 'z', 'c']", "['z', 'b', 'c']", "['a', 'b', 'z']"], explain="Index 1 is the second item, and it is replaced."),
        write("Without using `max()`, set `warmest` to the highest value in `temps` (use a loop), and `count` to the number of readings.",
              "temps = [12, 18, 9, 21]\n",
              'check("warmest", lambda: warmest, 21)\ncheck("count", lambda: count, 4)\ncheck("no max()", lambda: "max(" not in _CODE, True)\n'
              'check("all below zero", lambda: rerun(temps=[-5, -2, -9])["warmest"], -2, hidden=True)\n'
              'check("one reading", lambda: rerun(temps=[7])["warmest"], 7, hidden=True)\n',
              "temps = [12, 18, 9, 21]\nwarmest = temps[0]\nfor t in temps:\n    if t > warmest:\n        warmest = t\ncount = len(temps)\n",
              "Start with `warmest = temps[0]` (not 0: temperatures can be negative), then replace it whenever you find a bigger one."),
    ],
)

L["u5-l2"] = dict(
    objective="Take parts of lists and strings with slices.",
    explain=[
        "A slice `items[start:stop]` gives the items from `start` up to, but not including, `stop`. `nums[1:4]` is items 1, 2 and 3.",
        "Leave out a number to go from the beginning or to the end: `nums[:2]` is the first two, `nums[3:]` is everything from index 3. Negative numbers count from the end: `nums[-2:]` is the last two.",
        "A third number is the step: `nums[::2]` takes every second item, and `word[::-1]` reverses. Slices work on strings too, and always give a new list or string.",
    ],
    example='nums = [0, 1, 2, 3, 4, 5]\nprint(nums[1:4])\nprint(nums[:2])\nprint(nums[3:])\nprint(nums[-2:])\nprint(nums[::2])\nprint("python"[::-1])',
    exercises=[
        output("nums = [0, 1, 2, 3, 4, 5]\nprint(nums[2:5])", ["[2, 3, 4]", "[2, 3, 4, 5]", "[3, 4, 5]"], explain="From index 2 up to, but not including, index 5."),
        output('print("hello"[:3])', ["hel", "hell", "llo"], explain="The first three characters: indexes 0, 1 and 2."),
        output("nums = [1, 2, 3, 4, 5]\nprint(nums[-2:])", ["[4, 5]", "[5]", "[1, 2, 3]"], explain="From the second-to-last item to the end."),
        output('print("abcdef"[::2])', ["ace", "bdf", "abc"], explain="Every second character, starting with the first."),
        blanks("Fill the gap so it prints the word backwards: nohtyp", 'word = "python"\nprint(word[___])', ["::-1", ":-1", "-1"], ["::-1"],
               explain="A step of -1 walks from the end to the start.", expect="nohtyp"),
        match([["s[:3]", "First 3 items"], ["s[-3:]", "Last 3 items"], ["s[::-1]", "Reversed"], ["s[1:-1]", "All but the first and last"]]),
        choice("What does `nums[2:2]` give when `nums = [1, 2, 3]`?", ["[]", "[3]", "[2]", "An error"], explain="It starts and stops at the same place, so it's empty. Slices never raise an error for this."),
        write("Using a slice, set `is_palindrome` to `True` if `word` reads the same backwards.",
              'word = "racecar"\n',
              'check("racecar", lambda: is_palindrome, True)\ncheck("python", lambda: rerun(word="python")["is_palindrome"], False)\n'
              'check("uses a slice", lambda: "[::-1]" in _CODE, True)\ncheck("noon", lambda: rerun(word="noon")["is_palindrome"], True, hidden=True)\n',
              'word = "racecar"\nis_palindrome = word == word[::-1]\n',
              "`word[::-1]` is the word reversed. Compare it with `word` using `==`."),
    ],
)

L["u5-l3"] = dict(
    objective="Look things up by name with dictionaries.",
    explain=[
        "A dictionary maps keys to values: `stock = {\"apple\": 3, \"pear\": 0}`. You look a value up by its key, `stock[\"apple\"]`, instead of by position.",
        "`stock[\"kiwi\"] = 5` adds a new key or changes an existing one. Asking for a key that isn't there raises a `KeyError`; `stock.get(\"plum\", 0)` returns 0 instead.",
        "`for fruit, n in stock.items():` loops over every key and value together. `\"apple\" in stock` checks whether a key exists.",
    ],
    example='stock = {"apple": 3, "pear": 0}\nprint(stock["apple"])\nstock["kiwi"] = 5\nstock["apple"] = stock["apple"] + 1\nprint(stock)\nprint(stock.get("plum", 0))\nfor fruit, n in stock.items():\n    print(fruit, n)',
    exercises=[
        output('ages = {"Ana": 30, "Bo": 25}\nprint(ages["Bo"])', ["25", "30", "Bo"], explain="The key `\"Bo\"` maps to 25."),
        output('d = {"a": 1}\nd["b"] = 2\nd["a"] = 5\nprint(d)', ["{'a': 5, 'b': 2}", "{'a': 1, 'b': 2}", "{'b': 2, 'a': 5}"],
               explain="`b` is added, and `a` gets a new value. Keys keep the order they were first added in."),
        error('prices = {"tea": 2, "cake": 4}\nprint(prices["coffee"])', 1, "There's no `\"coffee\"` key. Use `prices.get(\"coffee\")` when a key might be missing.", raises="KeyError"),
        output('d = {"x": 1}\nprint(d.get("y", 0))', ["0", "None", "Error"], explain="`get` returns the default you give when the key is missing."),
        blanks("Fill the gap so the loop prints each name with its score.", 'scores = {"Ana": 9, "Bo": 7}\nfor name, score in scores.___():\n    print(name, score)',
               ["items", "keys", "values"], ["items"], explain="`.items()` gives each key together with its value.", expect="Ana 9\nBo 7"),
        match([["d[key]", "Looks up a value"], ["d[key] = v", "Adds or changes a value"], ["d.get(key, 0)", "Looks up, with a default"], ["key in d", "Is the key there?"]]),
        arrange("Order the lines so the program prints {'a': 2}.", ["counts = {}", 'counts["a"] = 1', 'counts["a"] = counts["a"] + 1', "print(counts)"],
                explain="Make the dictionary, add the key, increase it, then print.", expect="{'a': 2}"),
        write("Set `total` to the sum of all the values in `stock`, and `out_of_stock` to a list of the keys whose value is 0.",
              'stock = {"apple": 3, "pear": 0, "kiwi": 7}\n',
              'check("total", lambda: total, 10)\ncheck("out_of_stock", lambda: out_of_stock, ["pear"])\n'
              'check("two empty", lambda: rerun(stock={"a": 0, "b": 0, "c": 1})["out_of_stock"], ["a", "b"], hidden=True)\n'
              'check("empty stock", lambda: rerun(stock={})["total"], 0, hidden=True)\n',
              'stock = {"apple": 3, "pear": 0, "kiwi": 7}\ntotal = 0\nout_of_stock = []\nfor item, n in stock.items():\n    total = total + n\n    if n == 0:\n        out_of_stock.append(item)\n',
              "Loop with `for item, n in stock.items():`. Add `n` to the total, and `append` the item when `n == 0`."),
    ],
)

L["u5-l4"] = dict(
    objective="Build lists and dictionaries in one line with comprehensions.",
    explain=[
        "A list comprehension makes a new list from another: `[n * n for n in nums]` squares every number. Read it as \"n times n, for each n in nums\".",
        "Add an `if` at the end to keep only some items: `[n for n in nums if n > 0]` keeps the positive numbers.",
        "Curly brackets with `key: value` make a dictionary: `{w: len(w) for w in words}`. Comprehensions are best for short, clear rules; for anything longer, a normal loop is easier to read.",
    ],
    example='nums = [1, 2, 3, 4, 5]\nsquares = [n * n for n in nums]\nprint(squares)\nevens = [n for n in nums if n % 2 == 0]\nprint(evens)\nwords = ["hi", "hello"]\nprint({w: len(w) for w in words})',
    exercises=[
        output("print([n * 2 for n in [1, 2, 3]])", ["[2, 4, 6]", "[1, 2, 3, 1, 2, 3]", "[1, 4, 9]"], explain="Each number is doubled."),
        output("print([n for n in range(6) if n % 3 == 0])", ["[0, 3]", "[3]", "[0, 3, 6]"], explain="From 0 to 5, only 0 and 3 divide by 3. 6 isn't in `range(6)`."),
        output('words = ["sun", "moon"]\nprint([w.upper() for w in words])', ["['SUN', 'MOON']", "['Sun', 'Moon']", "SUN MOON"], explain="The result is a new list with every word in capitals."),
        blanks("Fill the gaps to keep only the positive numbers.", "nums = [3, -1, 4, -5]\npositive = [n ___ n in nums ___ n > 0]\nprint(positive)",
               ["for", "if", "in", "while"], ["for", "if"], explain="The shape is `[item for item in items if condition]`.", expect="[3, 4]"),
        match([["[x * 2 for x in xs]", "Doubles every item"], ["[x for x in xs if x > 0]", "Keeps the positive items"], ["{w: len(w) for w in ws}", "Maps words to lengths"], ["[]", "An empty list"]]),
        arrange("Order the lines so the program prints [5, 6].",
                ['words = ["hi", "hello", "python"]', "long = [w for w in words if len(w) > 2]", "print([len(w) for w in long])"],
                explain="Make the list, filter it, then print the lengths of what's left.", expect="[5, 6]"),
        error("nums = [1, 2, 3]\nbigger = [n + 1 for n in nums]\nprint(bigger + 1)", 2, "`bigger` is a list, and you can't add the number 1 to a list.", raises="TypeError"),
        write("Use one list comprehension to set `caps` to the names longer than 2 letters, each with a capital first letter. For the starter list that is `['Ana', 'Carmen']`.",
              'names = ["ana", "bo", "carmen"]\n',
              'check("caps", lambda: caps, ["Ana", "Carmen"])\ncheck("uses a comprehension", lambda: "for" in _CODE and "[" in _CODE.split("caps", 1)[-1], True)\n'
              'check("other names", lambda: rerun(names=["al", "eve", "max"])["caps"], ["Eve", "Max"], hidden=True)\n',
              'names = ["ana", "bo", "carmen"]\ncaps = [n.capitalize() for n in names if len(n) > 2]\n',
              "`name.capitalize()` gives the name with a capital first letter. Shape: `[... for n in names if ...]`."),
    ],
)

L["u5-c"] = dict(
    objective="Count words with a dictionary.",
    explain=[
        "`text.split()` turns a sentence into a list of words: `\"the cat\".split()` is `[\"the\", \"cat\"]`.",
        "For each word, add 1 to its count. `counts.get(word, 0)` gives the count so far, or 0 for a new word.",
    ],
    example='words = "a b a".split()\nprint(words)',
    exercises=[
        write("Set `counts` to a dictionary of how many times each word appears in `text`.",
              'text = "the cat and the hat"\n',
              'check("counts", lambda: counts, {"the": 2, "cat": 1, "and": 1, "hat": 1})\n'
              'check("one word repeated", lambda: rerun(text="a a a")["counts"], {"a": 3})\n'
              'check("empty text", lambda: rerun(text="")["counts"], {}, hidden=True)\n'
              'check("capitals count separately", lambda: rerun(text="Go go")["counts"], {"Go": 1, "go": 1}, hidden=True)\n',
              'text = "the cat and the hat"\ncounts = {}\nfor word in text.split():\n    counts[word] = counts.get(word, 0) + 1\n',
              "Start with `counts = {}`. For each word in `text.split()`, set `counts[word] = counts.get(word, 0) + 1`."),
    ],
)

# ============================== Unit 6: Functions ==============================

L["u6-l1"] = dict(
    objective="Name a block of code with def, then run it whenever you need it.",
    explain=[
        "`def` defines a function: a named block of code. `def greet():` is followed by an indented body.",
        "Defining a function doesn't run it. You run it by calling it, with its name and brackets: `greet()`. You can call it as often as you like.",
        "A function must be defined before the line that calls it runs, so definitions usually go at the top of a program.",
    ],
    example='def greet():\n    print("Hello!")\n    print("Welcome to Python Academy.")\n\ngreet()\ngreet()',
    exercises=[
        output('def hi():\n    print("hi")\n\nhi()\nhi()', ["hi\nhi", "hi", "Nothing"], explain="The function is called twice, so its body runs twice."),
        output('def show():\n    print("A")\n\nprint("B")', ["B", "A\nB", "A"], explain="`show` is defined but never called, so `A` never prints."),
        blanks("Fill the gap to define the function.", '___ say_bye():\n    print("Bye!")\n\nsay_bye()', ["def", "function", "fun"], ["def"],
               explain="Python functions start with `def`.", expect="Bye!"),
        error('greet()\n\ndef greet():\n    print("Hello")', 0, "Line 1 calls `greet` before it has been defined.", raises="NameError"),
        match([["def", "Starts a function"], ["greet()", "Calls the function"], ["Indented block", "The function's body"], ["Function name", "Follows variable-name rules"]]),
        arrange("Order the lines so the program prints *** then SALE.", ["def banner():", '    print("***")', '    print("SALE")', "banner()"],
                explain="Define the function with its body, then call it.", expect="***\nSALE"),
        choice("Why write a function?", ["To reuse code without copying it", "To make code run faster", "Python needs all code in one", "To store numbers"],
               explain="Write it once, call it as often as you need, and fix it in one place."),
        write("Define a function `line()` that prints ten dashes: `----------`. Then call it twice.",
              "",
              'check("line is a function", lambda: callable(line), True)\ncheck("prints two lines of dashes", lambda: _OUTPUT.split(), ["----------", "----------"])\n',
              'def line():\n    print("-" * 10)\n\nline()\nline()\n',
              'Inside the function, `print("-" * 10)`. After it, call `line()` twice.'),
    ],
)

L["u6-l2"] = dict(
    objective="Pass values into functions and get results back with return.",
    explain=[
        "Parameters let a function work on different values: in `def area(width, height):` the names in brackets are parameters. When you call `area(3, 4)`, the values 3 and 4 are the arguments.",
        "`return` sends a result back to the caller and ends the function. The call then stands for that value: `big = area(10, 20)` stores 200.",
        "`print` only shows a value; `return` hands it back so other code can use it. A function without `return` gives back `None`.",
    ],
    example="def area(width, height):\n    return width * height\n\nprint(area(3, 4))\nbig = area(10, 20)\nprint(big + 1)",
    exercises=[
        output("def double(n):\n    return n * 2\n\nprint(double(7))", ["14", "7", "n * 2"], explain="7 goes in as `n`, and 14 comes back."),
        output('def add(a, b):\n    return a + b\n\nprint(add("4", "5"))', ["45", "9", "Error"], explain="The arguments are strings, so `+` joins them."),
        output('def f():\n    print("x")\n\nresult = f()\nprint(result)', ["x\nNone", "None", "x"], explain="Calling `f` prints x. It has no `return`, so `result` is `None`."),
        output('def check(n):\n    if n > 0:\n        return "positive"\n    return "not positive"\n\nprint(check(5))', ["positive", "not positive", "positive\nnot positive"],
               explain="`return` ends the function at once, so the second `return` never runs."),
        blanks("Fill the gap so `square` gives its result back.", "def square(n):\n    ___ n * n\n\nprint(square(6))", ["return", "print", "give"], ["return"],
               explain="`return` hands the value back to the caller, which prints it.", expect="36"),
        error('def greet(name):\n    return "Hi " + name\n\nprint(greet())', 3, "`greet` needs a name, but line 4 calls it with no argument.", raises="TypeError"),
        match([["Parameter", "The name in the def line"], ["Argument", "The value you pass in"], ["return", "Sends a value back"], ["None", "What you get without return"]]),
        write("Write `average(nums)` so it returns the average of a list of numbers.",
              "def average(nums):\n    pass\n",
              'check("[2, 4, 6]", lambda: average([2, 4, 6]), 4)\ncheck("[5]", lambda: average([5]), 5)\n'
              'check("[1, 2]", lambda: average([1, 2]), 1.5, hidden=True)\ncheck("returns, not prints", lambda: average([3, 3]) is not None, True, hidden=True)\n',
              "def average(nums):\n    return sum(nums) / len(nums)\n",
              "`sum(nums)` adds them up and `len(nums)` counts them. `return` the first divided by the second."),
    ],
)

L["u6-l3"] = dict(
    objective="Make parameters optional with default values, and name arguments when you call.",
    explain=[
        "A parameter can have a default: `def greet(name, greeting=\"Hello\"):`. If the caller leaves it out, the default is used.",
        "You can name an argument when you call: `greet(\"Ana\", greeting=\"Hi\")`. Named arguments make calls easier to read, especially for options.",
        "Parameters with defaults must come after the ones without: `def f(a, b=1)` is fine, `def f(a=1, b)` is a SyntaxError.",
    ],
    example='def greet(name, greeting="Hello"):\n    return f"{greeting}, {name}!"\n\nprint(greet("Ana"))\nprint(greet("Bo", "Hi"))\nprint(greet("Cy", greeting="Hey"))',
    exercises=[
        output("def power(x, n=2):\n    return x ** n\n\nprint(power(3))", ["9", "6", "3"], explain="`n` isn't given, so it is 2: 3 squared is 9."),
        output("def power(x, n=2):\n    return x ** n\n\nprint(power(2, 3))", ["8", "6", "4"], explain="The 3 replaces the default: 2 to the power 3 is 8."),
        output('def tag(text, sym="*"):\n    return sym + text + sym\n\nprint(tag("hi", sym="!"))', ["!hi!", "*hi*", "*hi!"], explain="`sym` is set by name to `\"!\"`."),
        error('def greet(greeting="Hi", name):\n    return greeting + " " + name', 0, "A parameter without a default can't come after one with a default.", raises="SyntaxError"),
        blanks('Fill the gap so `repeat("ab")` gives the text twice by default.', 'def repeat(text, times___2):\n    return text * times\n\nprint(repeat("ab"))',
               ["=", "==", ":"], ["="], explain="Defaults are written `name=value` in the def line.", expect="abab"),
        match([["n=2 in def", "A default value"], ["f(3)", "Uses the default"], ["f(3, 4)", "Replaces the default"], ["f(3, n=4)", "A named argument"]]),
        choice("Which def line is allowed?", ["def f(a, b=1):", "def f(a=1, b):", "def f(a=1, b, c=2):", "def f(=1):"], explain="Required parameters first, parameters with defaults after."),
        write("Change `price_with_tax` so it takes `price` and an optional `rate` (default `0.2`) and returns the price plus tax, rounded to 2 decimal places.",
              "def price_with_tax(price):\n    pass\n",
              'check("10 at 20%", lambda: price_with_tax(10), 12.0)\ncheck("10 at 5%", lambda: price_with_tax(10, 0.05), 10.5)\n'
              'check("named rate", lambda: price_with_tax(100, rate=0.1), 110.0, hidden=True)\ncheck("rounds", lambda: price_with_tax(19.99), 23.99, hidden=True)\n',
              "def price_with_tax(price, rate=0.2):\n    return round(price * (1 + rate), 2)\n",
              "`def price_with_tax(price, rate=0.2):` then `return round(price * (1 + rate), 2)`."),
    ],
)

L["u6-l4"] = dict(
    objective="Understand where variables live: inside a function or outside it.",
    explain=[
        "Variables created inside a function are local: they exist only while the function runs. After it returns, they are gone.",
        "A function can read a variable from outside it. But assigning to a name inside a function creates a new local variable, and the outside one doesn't change.",
        "The clean way to get a result out of a function is to `return` it, and the clean way to get a value in is a parameter.",
    ],
    example="rate = 2\n\ndef scale(n):\n    result = n * rate   # reads rate from outside\n    return result\n\nprint(scale(5))\n# print(result) would fail: result only exists inside scale",
    exercises=[
        error("def make():\n    secret = 42\n\nmake()\nprint(secret)", 4, "`secret` is local to `make`. It disappears when the function finishes.", raises="NameError"),
        output("x = 1\n\ndef change():\n    x = 99\n\nchange()\nprint(x)", ["1", "99", "Error"], explain="`x = 99` makes a new local `x` inside the function. The outer `x` stays 1."),
        output("x = 5\n\ndef show():\n    return x * 2\n\nprint(show())", ["10", "5", "Error"], explain="Reading an outer variable inside a function works."),
        output("count = 0\n\ndef bump(n):\n    return n + 1\n\ncount = bump(count)\ncount = bump(count)\nprint(count)", ["2", "0", "1"],
               explain="Each call returns one more, and the result is stored back in `count`."),
        match([["Local variable", "Made inside a function"], ["Global variable", "Made at the top level"], ["Parameter", "A local set by the caller"], ["return", "Gets a result out"]]),
        choice("A function needs to update a total kept outside it. What's the clearest way?", ["Pass the total in and return the new total", "Assign to a variable of the same name inside", "Print the new total", "It can't be done"],
               explain="Passing in and returning makes it obvious what the function uses and changes."),
        blanks("Fill the gap so `tally` ends at 3.", "def add_one(n):\n    return n + 1\n\ntally = 0\nfor i in range(3):\n    tally = ___(tally)\nprint(tally)",
               ["add_one", "print", "tally"], ["add_one"], explain="Call the function and store what it returns.", expect="3"),
        write("This function tries to change `total` from inside, which fails. Rewrite `add_to` to take `total` and `amount` and **return** the new total.",
              "total = 0\n\ndef add_to(amount):\n    total = total + amount\n",
              'check("add_to(10, 5)", lambda: add_to(10, 5), 15)\ncheck("add_to(0, 3)", lambda: add_to(0, 3), 3)\n'
              'check("returns a value", lambda: add_to(1, 1) is not None, True, hidden=True)\n',
              "def add_to(total, amount):\n    return total + amount\n",
              "Make `total` a parameter: `def add_to(total, amount):`, then `return total + amount`."),
    ],
)

L["u6-c"] = dict(
    objective="Write a function that checks a password and explains what's wrong.",
    explain=[
        "Return a list of problems, in this order: `\"too short\"` if it has fewer than 8 characters, `\"no digit\"` if it has no digit, `\"no capital\"` if it has no capital letter. A strong password gives an empty list.",
        "Each character has helpful methods: `c.isdigit()` and `c.isupper()`.",
    ],
    example='print("7".isdigit(), "a".isupper(), "A".isupper())',
    exercises=[
        write("Write `check_password(pw)` as described.",
              "def check_password(pw):\n    problems = []\n    return problems\n",
              'check("strong", lambda: check_password("Abcdefg1"), [])\ncheck("abc", lambda: check_password("abc"), ["too short", "no digit", "no capital"])\n'
              'check("no capital", lambda: check_password("abcdefgh1"), ["no capital"], hidden=True)\n'
              'check("no digit", lambda: check_password("ABCDEFGHI"), ["no digit"], hidden=True)\n'
              'check("only too short", lambda: check_password("Ab1"), ["too short"], hidden=True)\n'
              'check("exactly 8", lambda: check_password("Abcdef12"), [], hidden=True)\n',
              'def check_password(pw):\n    problems = []\n    if len(pw) < 8:\n        problems.append("too short")\n    if not any(c.isdigit() for c in pw):\n        problems.append("no digit")\n    if not any(c.isupper() for c in pw):\n        problems.append("no capital")\n    return problems\n',
              "Three separate `if`s (not elif: several problems can apply). For digits, loop over `pw` and check `c.isdigit()`."),
    ],
)

# Python Academy lesson content, units 1-3. Run verify_lessons.py to check
# every answer and write backend/data/lessons/u{n}.json.

def choice(prompt, options, answer=0, explain="", code=None, raises=None):
    d = {"type": "choice", "prompt": prompt, "options": options, "answer": answer, "explain": explain}
    if code: d["code"] = code
    if raises: d["raises"] = raises
    return d

def output(code, options, answer=0, explain="", prompt="What does this code print?"):
    return {"type": "output", "prompt": prompt, "code": code, "options": options, "answer": answer, "explain": explain}

def blanks(prompt, code, bank, answers, explain="", expect=None):
    d = {"type": "blanks", "prompt": prompt, "code": code, "bank": bank, "answers": answers, "explain": explain}
    if expect is not None: d["expect"] = expect
    return d

def arrange(prompt, lines, explain="", expect=None, distractors=()):
    d = {"type": "arrange", "prompt": prompt, "lines": lines, "explain": explain}
    if expect is not None: d["expect"] = expect
    if distractors: d["distractors"] = list(distractors)
    return d

def error(code, line, explain, raises=None, prompt="Tap the line with the mistake."):
    d = {"type": "error", "prompt": prompt, "code": code, "answer": line, "explain": explain}
    if raises: d["raises"] = raises
    return d

def match(pairs, prompt="Match each item to its meaning.", explain=""):
    return {"type": "match", "prompt": prompt, "pairs": pairs, "explain": explain}

def write(prompt, starter, tests, solution, hint, explain=""):
    return {"type": "write", "prompt": prompt, "starter": starter, "tests": tests, "solution": solution, "hint": hint, "explain": explain}

L = {}

# ======================= Unit 1: Python Fundamentals =======================

L["u1-l1"] = dict(
    objective="Run your first line of Python and show text and numbers on the screen.",
    explain=[
        "Python runs your code one line at a time, from top to bottom.",
        "`print()` shows whatever you put between its brackets. Text goes inside quotes, so Python knows it is text and not code: `\"Hello\"` and `'Hello'` both work.",
        "Numbers don't need quotes. `print(2 + 3)` works out the sum first and shows `5`, while `print(\"2 + 3\")` shows the text exactly as written.",
    ],
    example='print("Hello, Python!")\nprint(2 + 3)\nprint("2 + 3")',
    exercises=[
        output('print("Hi")\nprint("there")', ["Hi\nthere", "Hi there", "there\nHi"],
               explain="Each `print()` starts a new line, and lines run from top to bottom."),
        choice("Which line prints the text Good morning?",
               ['print("Good morning")', 'print(Good morning)', 'Print("Good morning")', 'print["Good morning"]'],
               explain="Text needs quotes, `print` is all lower case, and it uses round brackets."),
        output("print(4 + 6)", ["10", "4 + 6", "46"],
               explain="Without quotes, `4 + 6` is maths, so Python prints the answer."),
        blanks("Fill the gap so the program shows Welcome!", '___("Welcome!")', ["print", "show", "Print"], ["print"],
               explain="`print` is the built-in function that shows output. Python is case-sensitive, so `Print` doesn't exist.",
               expect="Welcome!"),
        error('print("Line one")\nprint("Line two)\nprint("Line three")', 1,
              "The text on line 2 opens a quote but never closes it, so Python can't tell where the text ends.", raises="SyntaxError"),
        arrange("Put the lines in order to print a countdown: 3, 2, 1, Go!", ["print(3)", "print(2)", "print(1)", 'print("Go!")'],
                explain="Python runs lines from top to bottom, so the order of the lines is the order of the output.",
                expect="3\n2\n1\nGo!"),
        match([["print()", "Shows a value on the screen"], ['"Hi"', "A piece of text"], ["2 + 3", "A sum Python works out"], ["7", "A number"]]),
        write("Print exactly this line: `Hello, Python!`", "# Write your code below\n",
              'check("prints Hello, Python!", lambda: _OUTPUT.strip(), "Hello, Python!")\n',
              'print("Hello, Python!")\n',
              "Use `print()` with the text inside quotes. Check the comma and the exclamation mark."),
    ],
)

L["u1-l2"] = dict(
    objective="Leave notes in your code with comments, and control how print() lays out its output.",
    explain=[
        "A `#` starts a comment. Python skips everything from `#` to the end of the line, so comments are notes for people reading the code.",
        "`print()` can show several values at once: separate them with commas and Python puts a space between them.",
        "Two optional settings change the layout: `sep=` is placed between the values instead of a space, and `end=` is placed after the last value instead of a new line. An empty `print()` prints a blank line.",
    ],
    example='# This whole line is a comment: Python skips it\nprint("Total:", 5 + 4)   # a comment can follow code\nprint("a", "b", "c", sep="-")\nprint("Same", end=" ")\nprint("line")',
    exercises=[
        output('print("Score:", 10)', ["Score: 10", "Score:10", "Score:, 10"],
               explain="Commas separate the values, and `print()` puts one space between them."),
        choice("What does Python do with a line that starts with `#`?", ["Skips it", "Prints it", "Raises an error", "Runs it twice"],
               explain="A comment is a note for people. Python ignores it completely."),
        output('print("x", "y", sep="+")', ["x+y", "x y", "x + y"],
               explain="`sep=\"+\"` replaces the usual space between values."),
        blanks("Fill the gap so the program prints 10/20/30.", 'print("10", "20", "30", ___="/")', ["sep", "end", "split"], ["sep"],
               explain="`sep` is what goes between the values.", expect="10/20/30"),
        output('print("Loading", end="...")\nprint("done")', ["Loading...done", "Loading...\ndone", "Loading\n...done"],
               explain="`end=\"...\"` replaces the new line, so the next print carries on the same line."),
        error('# Greet the user\nprint("Hi")\nAdd a second greeting\nprint("Bye")', 2,
              "Line 3 is meant to be a note but has no `#`, so Python tries to run it as code.", raises="SyntaxError"),
        match([["#", "Starts a comment"], ["sep=", "Goes between the values"], ["end=", "Goes after the last value"], ["print()", "Prints an empty line"]]),
        write("Use **one** `print()` call with `sep` to print the date `2026-12-16` from the three numbers 2026, 12 and 16.",
              "# One print() call, three numbers\n",
              'check("prints 2026-12-16", lambda: _OUTPUT.strip(), "2026-12-16")\ncheck("uses sep", lambda: "sep" in _CODE, True)\n',
              'print(2026, 12, 16, sep="-")\n',
              'Give `print()` the numbers separated by commas, then add `sep="-"` at the end.'),
    ],
)

L["u1-l3"] = dict(
    objective="Save Python code in a script file and run it from start to finish.",
    explain=[
        "A script is a text file of Python code whose name ends in `.py`, such as `hello.py`.",
        "You run it from a terminal with `python hello.py` (on some computers `python3 hello.py`). Python reads the file and runs every line in order, top to bottom.",
        "The interactive shell (its prompt is `>>>`) shows the value of each line you type. A script only shows what you `print()`, so a line like `5 + 5` in a script works out 10 and then throws it away.",
    ],
    example='print("Step 1: boil water")\nprint("Step 2: add pasta")\nprint("Step 3: wait 10 minutes")',
    exercises=[
        choice("Which of these is a Python script's file name?", ["game.py", "game.python", "game.txt", "py.game"],
               explain="Python files end in `.py`."),
        choice("You saved your code as `hello.py`. Which terminal command runs it?", ["python hello.py", "run hello", "hello.py python", "print hello.py"],
               explain="Type `python`, a space, then the file name."),
        output('5 + 5\nprint("done")', ["done", "10\ndone", "10"], prompt="This is a script file. What appears when you run it?",
               explain="A script only shows what you print. `5 + 5` is worked out, but nothing shows it."),
        arrange("Put the steps in order so the script prints the recipe from first step to last.",
                ['print("1. Crack the eggs")', 'print("2. Whisk them")', 'print("3. Cook for 2 minutes")'],
                explain="Lines run top to bottom, so step 1 must come first.",
                expect="1. Crack the eggs\n2. Whisk them\n3. Cook for 2 minutes"),
        match([["hello.py", "A Python script file"], ["python hello.py", "Runs the script from a terminal"], [">>>", "The interactive shell's prompt"], ["Top to bottom", "The order Python runs lines"]]),
        blanks("Complete the terminal command that runs greet.py.", "___ greet.py", ["python", "print", "open"], ["python"],
               explain="`python` followed by the file name runs the script."),
        error('print("Start")\nprint("Middle"\nprint("End")', 1,
              "Line 2 opens a bracket and never closes it. One error like this stops the whole script from running.", raises="SyntaxError"),
        write("Write a script that prints three lines: `Ready`, `Set` and `Go!`", "",
              'check("three lines", lambda: _OUTPUT.strip().splitlines(), ["Ready", "Set", "Go!"])\n',
              'print("Ready")\nprint("Set")\nprint("Go!")\n',
              "Use three `print()` lines, one for each word, in order."),
    ],
)

L["u1-l4"] = dict(
    objective="Read Python's error messages and use them to fix your code.",
    explain=[
        "When something goes wrong Python prints a traceback. Read its **last line** first: it names the kind of error and describes it. The line just above tells you which line of your code caused it.",
        "Three errors you will meet often: `SyntaxError` means Python couldn't read the code (a missing bracket, quote or colon). `NameError` means a name Python doesn't know, often a typo like `prnt`. `TypeError` means mixing types that don't go together, like `\"Age: \" + 5`.",
        "Lines before the error still run. Python stops at the line with the problem, so the output so far is a clue to where it broke.",
    ],
    example='print("This runs")\nprint("Age: " + 5)\nprint("This never runs")',
    exercises=[
        choice("Where should you look first in a traceback?", ["The last line", "The first line", "The middle", "Nowhere, just run it again"],
               explain="The last line names the error and says what went wrong."),
        match([["SyntaxError", "Python can't read the code"], ["NameError", "A name Python doesn't know"], ["TypeError", "Mixing types, like text + number"], ["Line number", "Where the problem was found"]]),
        choice("What error does this raise?", ["NameError", "SyntaxError", "TypeError", "No error"], code='prnt("hi")', raises="NameError",
               explain="`prnt` isn't a name Python knows. The spelling is `print`."),
        output('print("A")\nprint("B" + 1)\nprint("C")', ["A", "A\nB", "Nothing", "A\nC"], prompt="What is printed before the error stops the program?",
               explain="Line 1 runs, line 2 raises a TypeError, and Python stops there, so `C` never prints."),
        error('print("Total:")\nprint(10 + "5")\nprint("Thanks")', 1,
              "Line 2 adds a number to text, which raises a TypeError.", raises="TypeError"),
        blanks("Fill the gap so the code prints Age: 30 without an error.", 'print("Age: " + ___(30))', ["str", "int", "text"], ["str"],
               explain="`str(30)` turns the number into the text `\"30\"`, and text can be joined to text.", expect="Age: 30"),
        choice('Which line fixes `print("Score: " + 7)`?', ['print("Score: " + "7")', 'print("Score: " - 7)', 'print(Score: + 7)', 'print("Score: " + 7 + "")'],
               explain="Putting quotes around 7 makes it text, so the two pieces of text can be joined."),
        write("This code has **two** mistakes. Fix it so it prints `Python is fun`", 'prnt("Python is fun"\n',
              'check("prints Python is fun", lambda: _OUTPUT.strip(), "Python is fun")\n',
              'print("Python is fun")\n',
              "Check the spelling of the function name, then count the brackets."),
    ],
)

L["u1-c"] = dict(
    objective="Use print() to lay out a small receipt.",
    explain=[
        "A café needs its receipt printer to show each item with its price, then the total.",
        "Let Python add up the total for you: `print(\"Total\", 3 + 2)` shows `Total 5`.",
    ],
    example='print("Tea", 2)',
    exercises=[
        write("Print this receipt exactly, with Python working out the total:\n\n```\nCoffee 3\nMuffin 2\nTotal 5\n```",
              "# Print the receipt\n",
              'check("line 1", lambda: _OUTPUT.splitlines()[0], "Coffee 3")\n'
              'check("line 2", lambda: _OUTPUT.splitlines()[1], "Muffin 2")\n'
              'check("line 3", lambda: _OUTPUT.splitlines()[2], "Total 5")\n'
              'check("Python adds the total", lambda: "3 + 2" in _CODE or "3+2" in _CODE, True)\n'
              'check("exactly three lines", lambda: len(_OUTPUT.strip().splitlines()), 3, hidden=True)\n',
              'print("Coffee", 3)\nprint("Muffin", 2)\nprint("Total", 3 + 2)\n',
              'Three `print()` calls. For the last, write `print("Total", 3 + 2)` so Python does the sum.'),
    ],
)

# ===================== Unit 2: Variables and Data Types =====================

L["u2-l1"] = dict(
    objective="Store values in variables, use them, and change them.",
    explain=[
        "A variable is a name that points at a value. `age = 36` stores 36 under the name `age`. The `=` means \"store\", not \"is equal to\".",
        "Use the name anywhere you would use the value: `print(age)` shows 36. Giving the name a new value replaces the old one, and `age = age + 1` works out the right side first, then stores the result.",
        "Names can use letters, digits and `_`, but can't start with a digit or contain spaces or dashes. They are case-sensitive: `score` and `Score` are different names.",
    ],
    example='name = "Ada"\nage = 36\nprint(name, "is", age)\nage = age + 1\nprint(name, "is now", age)',
    exercises=[
        output("x = 5\nx = 8\nprint(x)", ["8", "5", "5\n8"], explain="The second line replaces 5 with 8."),
        choice("Which is a valid variable name?", ["total_score", "2nd_place", "my-score", "my score"],
               explain="Names can't start with a digit or contain dashes or spaces. Underscores are fine."),
        blanks("Fill the gap to store the text Lima in `city`.", 'city ___ "Lima"\nprint(city)', ["=", "==", ":"], ["="],
               explain="A single `=` stores a value.", expect="Lima"),
        output("a = 3\nb = a\na = 10\nprint(b)", ["3", "10", "a"],
               explain="`b = a` copies the value 3 into `b`. Changing `a` later doesn't change `b`."),
        error("score = 10\nprint(Score)", 1, "Names are case-sensitive: the variable is `score`, but line 2 asks for `Score`.", raises="NameError"),
        arrange("Order the lines so the program prints 16.", ["price = 5", "total = price * 3", "total = total + 1", "print(total)"],
                explain="A variable must be stored before it is used: price, then total, then add one, then print.", expect="16"),
        match([["=", "Stores a value in a variable"], ["x = x + 1", "Adds 1 to x"], ["Score and score", "Two different names"], ["2nd_place", "Not allowed as a name"]]),
        write("Make a variable `planet` holding the text `Mars` and a variable `moons` holding the number `2`. Then print `Mars has 2 moons` using both variables.",
              "",
              'check("planet", lambda: planet, "Mars")\ncheck("moons", lambda: moons, 2)\ncheck("prints the sentence", lambda: _OUTPUT.strip(), "Mars has 2 moons")\n'
              'check("uses the variables", lambda: run_with(planet="Venus", moons=0), "Venus has 0 moons", hidden=True)\n',
              'planet = "Mars"\nmoons = 2\nprint(planet, "has", moons, "moons")\n',
              'Store the two values, then `print(planet, "has", moons, "moons")`.'),
    ],
)

L["u2-l2"] = dict(
    objective="Do maths with whole numbers (int) and decimal numbers (float).",
    explain=[
        "Python has two kinds of number: `int` for whole numbers like `7`, and `float` for numbers with a decimal point like `2.5`.",
        "The operators are `+`, `-`, `*` and `/`. Division with `/` always gives a float: `6 / 3` is `2.0`. Use `//` for whole-number division (`7 // 2` is 3), `%` for the remainder (`7 % 2` is 1) and `**` for powers (`2 ** 3` is 8).",
        "Python follows the usual order: powers first, then `*` `/` `//` `%`, then `+` and `-`. Use brackets to change it: `(2 + 3) * 4` is 20.",
    ],
    example="print(7 / 2)\nprint(7 // 2)\nprint(7 % 2)\nprint(2 ** 3)\nprint(2 + 3 * 4)",
    exercises=[
        output("print(10 / 4)", ["2.5", "2", "2.0"], explain="`/` gives the exact answer as a float."),
        output("print(17 % 5)", ["2", "3", "3.4"], explain="17 is 3 fives (15) with 2 left over. `%` gives what is left over."),
        match([["//", "Whole-number division"], ["%", "Remainder"], ["**", "Power"], ["/", "Division that gives a float"]]),
        output("print(2 + 3 * 4)", ["14", "20", "9"], explain="Multiplication happens first: 3 * 4 is 12, plus 2 is 14."),
        blanks("135 minutes is how many hours and minutes? Fill both gaps so it prints 2 15.",
               "minutes = 135\nhours = minutes ___ 60\nleft = minutes ___ 60\nprint(hours, left)", ["//", "%", "/", "*"], ["//", "%"],
               explain="`//` gives the whole hours and `%` gives the minutes left over.", expect="2 15"),
        output("print(type(3.0))", ["<class 'float'>", "<class 'int'>", "<class 'str'>"],
               explain="A decimal point makes it a float, even when the part after the point is 0."),
        error("width = 4\nheight = 5\narea = width x height\nprint(area)", 2, "Python multiplies with `*`, not `x`.", raises="SyntaxError"),
        write("8 pizza slices are shared equally between 3 friends. Set `each` to the whole slices each friend gets and `spare` to the slices left over. Use `//` and `%`.",
              "slices = 8\nfriends = 3\n",
              'check("each", lambda: each, 2)\ncheck("spare", lambda: spare, 2)\n'
              'check("works for 10 slices and 4 friends", lambda: (lambda e: (e["each"], e["spare"]))(rerun(slices=10, friends=4)), (2, 2), hidden=True)\n',
              "slices = 8\nfriends = 3\neach = slices // friends\nspare = slices % friends\n",
              "Whole slices each: `slices // friends`. Left over: `slices % friends`."),
    ],
)

L["u2-l3"] = dict(
    objective="Work with text: join it, measure it, pick characters, and build it with f-strings.",
    explain=[
        "Text values are called strings (`str`). `+` joins strings and `*` repeats them: `\"ha\" * 3` is `\"hahaha\"`.",
        "`len(s)` counts the characters. `s[0]` is the first character, because Python counts from 0. Methods like `s.upper()` and `s.lower()` give a changed copy.",
        "An f-string puts values straight into text: put `f` before the quote and the value in curly brackets. `f\"Hi, {name}!\"` becomes `Hi, Ada!` when `name` is `\"Ada\"`.",
    ],
    example='word = "python"\nprint(word.upper())\nprint(len(word))\nprint(word[0])\nprint("ha" * 3)\nname = "Ada"\nprint(f"Hi, {name}!")',
    exercises=[
        output('print("ab" + "cd")', ["abcd", "ab cd", "ab+cd"], explain="`+` joins strings with nothing in between."),
        output('print(len("hello"))', ["5", "4", "6"], explain="h-e-l-l-o is 5 characters."),
        output('word = "code"\nprint(word[0])', ["c", "o", "e"], explain="Positions start at 0, so `[0]` is the first character."),
        blanks("Fill the gap so it prints Hello, Lin!", 'name = "Lin"\nprint(___"Hello, {name}!")', ["f", "s", "str"], ["f"],
               explain="The `f` before the quote turns `{name}` into the variable's value.", expect="Hello, Lin!"),
        match([["len(s)", "Number of characters"], ["s[0]", "First character"], ["s.upper()", "Text in capitals"], ['"-" * 3', "---"]]),
        error('first = "Ada"\nlast = "Lovelace"\nprint(first + " " + last\nprint("done")', 2,
              "Line 3 opens a bracket and never closes it.", raises="SyntaxError"),
        arrange("Order the lines so the program prints HELLO FROM OSLO.", ['city = "Oslo"', 'message = f"Hello from {city}"', "print(message.upper())"],
                explain="Store the city, build the message from it, then print it in capitals.", expect="HELLO FROM OSLO"),
        write("Use an f-string to set `badge` to the name in capitals, a dash, and the number of letters. For `Grace` that is `GRACE-5`.",
              'name = "Grace"\n',
              'check("badge", lambda: badge, "GRACE-5")\ncheck("works for Alan", lambda: rerun(name="Alan")["badge"], "ALAN-4", hidden=True)\n',
              'name = "Grace"\nbadge = f"{name.upper()}-{len(name)}"\n',
              'Inside the f-string you can call methods: `f"{name.upper()}-{len(name)}"`.'),
    ],
)

L["u2-l4"] = dict(
    objective="Turn values from one type into another with int(), float() and str().",
    explain=[
        "Every value has a type, and `type(x)` tells you which. `\"5\"` is a string, `5` is an int, and `5.0` is a float.",
        "Text that looks like a number is still text: `\"5\" + \"5\"` is `\"55\"`. Convert it first: `int(\"5\")` gives the number 5 and `float(\"2.5\")` gives 2.5. Going the other way, `str(7)` gives the text `\"7\"`.",
        "`int()` cuts off the decimal part (`int(7.9)` is 7) and fails on text like `\"3.14\"`, which needs `float()`. Text typed by a user with `input()` always arrives as a string.",
    ],
    example='age_text = "30"\nage = int(age_text)\nprint(age + 1)\nprint(str(7) + "7")\nprint(float("2.5") * 2)\nprint(type(age))',
    exercises=[
        output('print("5" + "5")', ["55", "10", "5 + 5"], explain="Both are strings, so `+` joins them."),
        output('print(int("5") + 5)', ["10", "55", "Error"], explain="`int(\"5\")` is the number 5, so this is 5 + 5."),
        choice('Which turns `"3.14"` into a number you can do maths with?', ['float("3.14")', 'int("3.14")', 'str("3.14")', '"3.14" + 0'],
               explain='`float()` reads decimals. `int("3.14")` raises a ValueError.'),
        match([["int()", "Whole number"], ["float()", "Number with a decimal point"], ["str()", "Text"], ["type()", "Tells you a value's type"]]),
        error('count = 3\nprint("Count: " + count)', 1, "Text and a number can't be joined with `+`. Use `str(count)` or a comma.", raises="TypeError"),
        blanks("Fill the gap so it prints 9.0", 'price = "4.5"\ntotal = ___(price) * 2\nprint(total)', ["float", "int", "str"], ["float"],
               explain="`\"4.5\"` has a decimal point, so it needs `float()`.", expect="9.0"),
        output("print(int(7.9))", ["7", "8", "7.9"], explain="`int()` drops the decimal part. It does not round."),
        write('Set `total` to the number you get by adding `a` and `b` (42), then set `label` to the text `Total: 42`.',
              'a = "12"\nb = "30"\n',
              'check("total", lambda: total, 42)\ncheck("label", lambda: label, "Total: 42")\n'
              'check("works for other values", lambda: rerun(a="1", b="2")["label"], "Total: 3", hidden=True)\n',
              'a = "12"\nb = "30"\ntotal = int(a) + int(b)\nlabel = "Total: " + str(total)\n',
              "Convert with `int()` before adding, then `str()` to join the number to text."),
    ],
)

L["u2-c"] = dict(
    objective="Combine variables, maths and f-strings in a small converter.",
    explain=[
        "To turn Celsius into Fahrenheit, multiply by 9, divide by 5 and add 32.",
        "Your code should work for any value of `celsius`, not just 25: the tests change it.",
    ],
    example='celsius = 100\nprint(celsius * 9 / 5 + 32)',
    exercises=[
        write("Set `fahrenheit` from `celsius`, then print a line like `25°C is 77.0°F` using an f-string.",
              "celsius = 25\n",
              'check("fahrenheit", lambda: fahrenheit, 77.0)\ncheck("prints the line", lambda: _OUTPUT.strip(), "25°C is 77.0°F")\n'
              'check("works for 0", lambda: run_with(celsius=0), "0°C is 32.0°F", hidden=True)\n'
              'check("works for -40", lambda: run_with(celsius=-40), "-40°C is -40.0°F", hidden=True)\n',
              'celsius = 25\nfahrenheit = celsius * 9 / 5 + 32\nprint(f"{celsius}°C is {fahrenheit}°F")\n',
              'Work out `celsius * 9 / 5 + 32`, then `print(f"{celsius}°C is {fahrenheit}°F")`.'),
    ],
)

# ===================== Unit 3: Conditional Statements =====================

L["u3-l1"] = dict(
    objective="Compare values and get True or False answers.",
    explain=[
        "Comparisons ask a yes-or-no question and give a `bool`: either `True` or `False`.",
        "The operators are `==` (equal), `!=` (not equal), `<`, `>`, `<=` and `>=`. Don't mix up `==`, which compares, with `=`, which stores.",
        "Strings can be compared too, but exactly: `\"cat\" == \"Cat\"` is `False` because capitals count.",
    ],
    example='print(5 > 3)\nprint(5 == 5.0)\nprint("cat" == "Cat")\nage = 17\nprint(age >= 18)',
    exercises=[
        output("print(3 > 7)", ["False", "True", "3 > 7"], explain="3 is not greater than 7."),
        output("print(10 != 10)", ["False", "True", "10"], explain="`!=` asks \"are they different?\" They're not."),
        match([["==", "Equal to"], ["!=", "Not equal to"], [">=", "Greater than or equal to"], ["=", "Stores a value"]]),
        output('print("apple" == "Apple")', ["False", "True"], explain="Capital and small letters are different characters."),
        blanks("Fill the gap so `is_adult` is True for anyone aged 18 or over.", "age = 20\nis_adult = age ___ 18\nprint(is_adult)", [">=", "=", "=>", ">"], [">="],
               explain="`>=` includes 18 itself. Python writes it `>=`, never `=>`.", expect="True"),
        error("x = 4\ny = 4\nsame = x === y\nprint(same)", 2, "Python compares with two equals signs, `==`. There is no `===`.", raises="SyntaxError"),
        choice("What type is the result of `4 < 9`?", ["bool", "int", "str", "float"], explain="Every comparison gives `True` or `False`, which are bools."),
        write("Set `passed` to a comparison that is `True` when `score` is at least `pass_mark`.",
              "score = 72\npass_mark = 50\n",
              'check("passed", lambda: passed, True)\ncheck("is a bool", lambda: type(passed).__name__, "bool")\n'
              'check("exactly the pass mark passes", lambda: rerun(score=50)["passed"], True, hidden=True)\n'
              'check("below fails", lambda: rerun(score=49)["passed"], False, hidden=True)\n',
              "score = 72\npass_mark = 50\npassed = score >= pass_mark\n",
              "\"At least\" means greater than or equal: `score >= pass_mark`."),
    ],
)

L["u3-l2"] = dict(
    objective="Run code only when a condition is true, with if and else.",
    explain=[
        "`if` runs a block of code only when its condition is `True`. The line ends with a colon `:`, and the lines that belong to it are indented, usually by 4 spaces.",
        "`else:` gives a block that runs when the condition is `False`. Exactly one of the two blocks runs.",
        "Code that is not indented runs afterwards either way. Indentation is how Python knows where a block ends, so it has to be consistent.",
    ],
    example='temp = 31\nif temp > 25:\n    print("Wear shorts")\nelse:\n    print("Bring a jacket")\nprint("Have a nice day")',
    exercises=[
        output('x = 3\nif x > 5:\n    print("big")\nelse:\n    print("small")', ["small", "big", "big\nsmall"], explain="3 > 5 is False, so the else block runs."),
        output('n = 10\nif n > 5:\n    print("A")\nprint("B")', ["A\nB", "A", "B"], explain="`print(\"B\")` isn't indented, so it runs whatever the condition."),
        arrange("Order the lines so the program prints Teen or older.", ["age = 15", "if age >= 13:", '    print("Teen or older")', "else:", '    print("Child")'],
                explain="The value comes first, then the `if`, its block, the `else`, and its block.", expect="Teen or older"),
        error('rain = True\nif rain\n    print("Take an umbrella")', 1, "An `if` line must end with a colon.", raises="SyntaxError"),
        blanks("Fill the gaps so it prints Top up when the balance is under 50, and All good otherwise.",
               'balance = 40\nif balance ___ 50:\n    print("Top up")\n___:\n    print("All good")', ["<", "else", "elif", ">"], ["<", "else"],
               explain="`balance < 50` checks for under 50, and `else:` covers everything else.", expect="Top up"),
        error('if 5 > 2:\nprint("yes")', 1, "The line inside the `if` must be indented.", raises="IndentationError"),
        match([[":", "Ends the if line"], ["Indentation", "Marks the lines inside the if"], ["else", "Runs when the condition is False"], ["4 spaces", "The usual indent"]]),
        write("Print `even` if `number` is even, otherwise print `odd`. Hint: an even number has remainder 0 when divided by 2.",
              "number = 7\n",
              'check("7 is odd", lambda: _OUTPUT.strip(), "odd")\ncheck("10 is even", lambda: run_with(number=10), "even")\n'
              'check("0 is even", lambda: run_with(number=0), "even", hidden=True)\n',
              'number = 7\nif number % 2 == 0:\n    print("even")\nelse:\n    print("odd")\n',
              'Check `number % 2 == 0`, then use `else:` for the odd case.'),
    ],
)

L["u3-l3"] = dict(
    objective="Choose between several options with elif.",
    explain=[
        "`elif` (short for \"else if\") adds another condition to check when the ones above were `False`. You can have as many as you need, and an optional `else` at the end.",
        "Python checks from the top and runs only the **first** block whose condition is `True`, then skips the rest of the chain.",
        "So order matters: put the most specific or highest test first. If `score >= 50` came before `score >= 90`, a score of 95 would never reach the second test.",
    ],
    example='score = 82\nif score >= 90:\n    print("A")\nelif score >= 80:\n    print("B")\nelif score >= 70:\n    print("C")\nelse:\n    print("Keep practising")',
    exercises=[
        output('t = 15\nif t > 30:\n    print("hot")\nelif t > 10:\n    print("mild")\nelse:\n    print("cold")', ["mild", "cold", "hot"],
               explain="15 > 30 is False, 15 > 10 is True, so `mild` prints and the rest is skipped."),
        output('s = 95\nif s >= 50:\n    print("pass")\nelif s >= 90:\n    print("excellent")', ["pass", "excellent", "pass\nexcellent"],
               explain="The first true test wins. 95 >= 50 is already True, so the `elif` is never checked."),
        choice("How many blocks in one if / elif / else chain can run?", ["At most one", "All the ones that are True", "Exactly two", "Always all of them"],
               explain="Python stops at the first true condition."),
        blanks("Fill the gap so it prints Fine.", 'speed = 45\nif speed > 60:\n    print("Too fast")\n___ speed > 30:\n    print("Fine")\nelse:\n    print("Too slow")',
               ["elif", "else if", "if", "elseif"], ["elif"], explain="Python spells it `elif`.", expect="Fine"),
        arrange("Order the lines so the program prints Medium.", ["level = 2", "if level == 1:", '    print("Easy")', "elif level == 2:", '    print("Medium")', "else:", '    print("Hard")'],
                explain="`if` first, then `elif`, then `else`, each followed by its indented line.", expect="Medium"),
        error('x = 5\nif x > 3:\n    print("big")\nelse x > 1:\n    print("medium")', 3, "`else` takes no condition. To test another condition, use `elif`.", raises="SyntaxError"),
        match([["if", "Checks the first condition"], ["elif", "Checks another if the ones above were False"], ["else", "Runs if nothing above was True"], ["Order", "Decides which true test wins"]]),
        write("Print `Calm` if `wind` is below 20, `Breezy` if it is below 50, and `Stormy` otherwise.",
              "wind = 45\n",
              'check("45 is Breezy", lambda: _OUTPUT.strip(), "Breezy")\ncheck("10 is Calm", lambda: run_with(wind=10), "Calm")\n'
              'check("80 is Stormy", lambda: run_with(wind=80), "Stormy", hidden=True)\ncheck("20 is Breezy", lambda: run_with(wind=20), "Breezy", hidden=True)\n'
              'check("50 is Stormy", lambda: run_with(wind=50), "Stormy", hidden=True)\n',
              'wind = 45\nif wind < 20:\n    print("Calm")\nelif wind < 50:\n    print("Breezy")\nelse:\n    print("Stormy")\n',
              "Start with `if wind < 20:`, then `elif wind < 50:`, then `else:`."),
    ],
)

L["u3-l4"] = dict(
    objective="Combine conditions with and, or and not.",
    explain=[
        "`a and b` is `True` only when both are `True`. `a or b` is `True` when at least one is. `not a` flips `True` to `False` and back.",
        "Use them to ask bigger questions in one `if`: `if age >= 18 and has_ticket:`.",
        "`not` is applied first, then `and`, then `or`. When it's not obvious, add brackets: `(a or b) and c`.",
    ],
    example='age = 25\nhas_ticket = True\nif age >= 18 and has_ticket:\n    print("Welcome in")\nis_weekend = False\nif not is_weekend:\n    print("Work day")\nprint(True or False)',
    exercises=[
        output("print(True and False)", ["False", "True"], explain="`and` needs both sides to be True."),
        output("print(False or True)", ["True", "False"], explain="`or` needs just one side to be True."),
        output("print(not (3 > 2))", ["False", "True"], explain="3 > 2 is True, and `not` flips it."),
        match([["and", "True only if both are True"], ["or", "True if at least one is True"], ["not", "Flips True and False"], ["( )", "Groups what to work out first"]]),
        blanks("We picnic only if it is warm **and** sunny. Fill the gap.", 'temp = 22\nsunny = True\nif temp > 20 ___ sunny:\n    print("Picnic!")', ["and", "or", "not", "&&"], ["and"],
               explain="Both things must be true, so use `and`. Python doesn't use `&&`.", expect="Picnic!"),
        choice("Which condition is True when `x` is from 1 to 10, including both?", ["x >= 1 and x <= 10", "x >= 1 or x <= 10", "not x >= 1", "x >= 1 and x >= 10"],
               explain="Both limits must hold, so `and`. With `or`, every number would pass."),
        error('a = 5\nif a > 1 && a < 10:\n    print("ok")', 1, "Python writes `and`, not `&&`.", raises="SyntaxError"),
        write("Set `leap` to `True` if `year` is a leap year: divisible by 4 and not by 100, or divisible by 400.",
              "year = 2024\n",
              'check("2024", lambda: leap, True)\ncheck("1900 is not", lambda: rerun(year=1900)["leap"], False)\n'
              'check("2000 is", lambda: rerun(year=2000)["leap"], True, hidden=True)\ncheck("2023 is not", lambda: rerun(year=2023)["leap"], False, hidden=True)\n',
              "year = 2024\nleap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0\n",
              "`year % 4 == 0 and year % 100 != 0`, then `or year % 400 == 0`. Brackets help."),
    ],
)

L["u3-c"] = dict(
    objective="Turn a score into a letter grade with an if / elif chain.",
    explain=[
        "Grades: 90 and above is `A`, 80 and above `B`, 70 and above `C`, 60 and above `D`, anything lower `F`.",
        "The tests change `score`, so make sure every boundary works.",
    ],
    example='score = 75\nprint(score >= 70)',
    exercises=[
        write("Print the letter grade for `score`.",
              "score = 83\n",
              'check("83 is B", lambda: _OUTPUT.strip(), "B")\ncheck("95 is A", lambda: run_with(score=95), "A")\ncheck("42 is F", lambda: run_with(score=42), "F")\n'
              'check("90 is A", lambda: run_with(score=90), "A", hidden=True)\ncheck("70 is C", lambda: run_with(score=70), "C", hidden=True)\n'
              'check("69 is D", lambda: run_with(score=69), "D", hidden=True)\ncheck("60 is D", lambda: run_with(score=60), "D", hidden=True)\n'
              'check("59 is F", lambda: run_with(score=59), "F", hidden=True)\n',
              'score = 83\nif score >= 90:\n    print("A")\nelif score >= 80:\n    print("B")\nelif score >= 70:\n    print("C")\nelif score >= 60:\n    print("D")\nelse:\n    print("F")\n',
              "Start with the highest grade: `if score >= 90:`, then an `elif` for each lower grade, and `else:` for F."),
    ],
)

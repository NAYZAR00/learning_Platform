"""Module 02, lessons 7-8: print() and input()."""
from lib import *

PR = ["Use variables, `print()` with `sep=`, `end=`, `str()`, text, numbers and maths.",
      "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["Use variables, `input()`, `int()`, `float()`, `str()`, `print()`, text, numbers and maths.",
       "The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]

L7 = lesson(
    title="print()",
    minutes=45,
    objectives=[
        "Print variables and expressions, alone or mixed with text.",
        "Choose between commas and `+` to join values, converting numbers with `str()`.",
        "Control the layout with `sep=` and `end=`, using variables.",
        "Print several lines with one call, using `\\n` or triple-quoted text.",
        "Explain that `print()` shows a value but gives back `None`.",
    ],
    intro=P("""
        You've used `print()` since your very first program. In Module 1 you printed fixed text and numbers and met `sep=` and `end=`.

        Now that your programs store values in variables, `print()` becomes the way you **report** them: a receipt, a score board, a message with the user's name in it. In this lesson you'll learn how to mix text and variables cleanly, how to lay output out exactly the way you want, and one surprise about what `print()` gives back.
    """),
    definition=P("""
        `print()` is a built-in **function** that shows values on the screen (the "standard output").

        - It takes any number of values, separated by commas: `print(name, age)`.
        - It converts each value to text, puts a **separator** between them (`sep`, a space by default) and an **ending** after the last one (`end`, a new line by default).
        - Its full form is `print(*values, sep=" ", end="\\n", file=sys.stdout, flush=False)`.
        - It shows values but **returns `None`**: it doesn't give a value back for you to store.
    """),
    why=P("""
        - **It's how programs talk.** Results, messages and reports reach the user through `print()`.
        - **It's how you debug.** Printing a variable is the quickest way to see what your program is doing.
        - **Layout matters.** Receipts, tables and progress bars need exact spacing, which `sep` and `end` give you.
        - **Avoiding errors.** Knowing when you need `str()` saves you from a common `TypeError`.
    """),
    how=P("""
        When Python runs `print("Total:", price * 2, sep=" ")`:

        - It evaluates each value first: the text, then the sum `price * 2`.
        - It converts each value to text with `str()`.
        - It writes them out with `sep` between them and `end` after the last one.

        Joining with `+` is different: `"Total: " + 10` asks Python to add text and a number **before** printing, which fails with `TypeError: can only concatenate str (not "int") to str`. With `+` you convert yourself: `"Total: " + str(10)`. Commas don't have this problem, because `print()` converts every value for you.
    """),
    syntax=dict(
        code=D('''
            name, score = "Ana", 42
            print(name, score)                     # Ana 42
            print("Score:", score * 2)             # expressions are fine
            print("Hi " + name + "!")              # + joins text only
            print("Score: " + str(score))          # str() turns a number into text
            print(name, score, sep=" | ")          # Ana | 42
            print("Loading", end="...")            # no new line at the end
            print("Line 1\\nLine 2")                # \\n starts a new line
        '''),
        notes=[
            "Commas: any types, a space between them by default.",
            "`+`: text only, no space added; convert numbers with `str()`.",
            "`sep` goes between values; `end` goes after the last one.",
            "`print()` with no values prints an empty line.",
        ],
    ),
    explanation=[
        dict(heading="Printing variables and expressions", body=P("""
            Any value can go inside `print()`: a variable, a sum, a function call. Python works it out first and prints the result: `print(price * quantity)` prints the total, not the words.

            Remember the quotes: `print(name)` prints the variable's value; `print("name")` prints the word *name*.
        """)),
        dict(heading="Commas or +?", body=P("""
            With commas, `print()` converts each value and adds a space: `print("Age:", 30)` shows `Age: 30`.

            With `+`, you build one piece of text yourself, so you control every space, but every part must already be text: `print("Age: " + str(30))`. A missing space is a common slip: `"Hi" + name` gives `HiAna`.

            Commas are simpler for quick output; `+` is useful when you need no space, such as `"$" + str(price)`. (Module 5 shows f-strings, the most popular way of all.)
        """)),
        dict(heading="sep and end with variables", body=P("""
            `sep` and `end` take any text, including variables:

            - `print(day, month, year, sep="/")` gives `17/12/2026`.
            - `print(a, b, sep="")` joins with nothing in between.
            - `print("Saving", end="... ")` followed by `print("done")` puts both on one line.
        """)),
        dict(heading="Several lines at once", body=P("""
            One `print()` can show several lines:

            - with `\\n` inside the text: `print("one\\ntwo")`;
            - with `sep="\\n"`: `print(a, b, c, sep="\\n")` puts each value on its own line;
            - with triple-quoted text, which keeps the line breaks you type.
        """)),
        dict(heading="print() returns None", body=P("""
            `print()` **shows** a value, but the value it gives back is `None`, Python's "nothing". So `result = print("Hi")` shows `Hi` and then stores `None` in `result`. To keep a value, assign it first and print it afterwards.

            `print()` can also write elsewhere with `file=` (for example error messages to `sys.stderr`), and `flush=True` forces output to appear immediately; you'll rarely need either as a beginner.
        """)),
    ],
    examples=[
        example("Text and variables with commas", '''
            item = "notebook"
            price = 3.5
            print("Item:", item)
            print("Price for 4:", price * 4)
        ''', "Item: notebook\nPrice for 4: 14.0", [
            "A text variable.",
            "A number variable.",
            "print() adds a space between the label and the value.",
            "The expression is worked out first: 3.5 × 4 = 14.0.",
        ]),
        example("Joining with + and str()", '''
            name = "Ana"
            points = 42
            print("Well done, " + name + "!")
            print("You scored " + str(points) + " points")
        ''', "Well done, Ana!\nYou scored 42 points", [
            "Text.",
            "A number.",
            "`+` joins text exactly as written: we add the space and the ! ourselves.",
            "`str(points)` turns 42 into \"42\" so it can be joined.",
        ]),
        example("A date with sep", '''
            day, month, year = 17, 12, 2026
            print(day, month, year, sep="/")
            print(year, month, day, sep="-")
        ''', "17/12/2026\n2026-12-17", [
            "Three numbers in one assignment.",
            "`sep=\"/\"` puts a slash between the values.",
            "The same values in another order with a dash.",
        ]),
        example("Building a line with end", '''
            print("Downloading", end="")
            print(".", end="")
            print(".", end="")
            print(" done")
        ''', "Downloading.. done", [
            "`end=\"\"` means no new line: the next print continues here.",
            "Adds a dot on the same line.",
            "Another dot.",
            "This print uses the normal end, so the line finishes.",
        ]),
        example("print() gives back None", '''
            result = print("Hello")
            print(result)
        ''', "Hello\nNone", [
            "print() shows Hello, then gives back None, which is stored in result.",
            "result holds None, so None is printed.",
        ]),
    ],
    applications=[
        dict(title="Receipts and reports", body="Shops and command-line tools print totals, aligned with `sep` and labels."),
        dict(title="Debugging", body="Programmers print variables at key points to see how values change."),
        dict(title="Progress messages", body="Long tasks print `Working...` with `end=\"\"` and finish the line with `done`."),
        dict(title="Data files", body="`sep=\",\"` prints values as comma-separated lines, a format spreadsheets can open."),
    ],
    comparison=dict(
        title="Ways to mix text and values",
        intro="Each way gives the same kind of result with different rules.",
        columns=["Way", "Example", "Spaces", "Numbers"],
        rows=[
            ["Commas", "`print(\"Age:\", age)`", "Added automatically (sep)", "Converted for you"],
            ["`+` (concatenation)", "`print(\"Age: \" + str(age))`", "You type them", "Need `str()`"],
            ["`sep=\"\"`", "`print(\"$\", price, sep=\"\")`", "None unless you add them", "Converted for you"],
            ["f-string (Module 5)", "`print(f\"Age: {age}\")`", "Exactly as written", "Converted for you"],
        ],
    ),
    mistakes=[
        mistake("Adding text and a number", '''
            age = 30
            print("Age: " + age)
        ''', '''
            age = 30
            print("Age: " + str(age))
        ''', "`+` can't join text and a number: `TypeError: can only concatenate str (not \"int\") to str`. Use `str()` or a comma."),
        mistake("Forgetting spaces with +", '''
            name = "Ana"
            print("Hello" + name)
        ''', '''
            name = "Ana"
            print("Hello " + name)
        ''', "`+` adds nothing between the parts, so this prints `HelloAna`."),
        mistake("Quoting a variable", '''
            total = 15
            print("total")
        ''', '''
            total = 15
            print(total)
        ''', "With quotes it's the word *total*, not the variable's value."),
        mistake("Keeping print()'s result", '''
            answer = print(6 * 7)
            print(answer + 1)
        ''', '''
            answer = 6 * 7
            print(answer)
            print(answer + 1)
        ''', "print() returns None, so `answer + 1` fails with TypeError. Store the value, then print it."),
    ],
    best=[
        "Use commas for quick output; they convert numbers for you.",
        "With `+`, convert numbers with `str()` and type the spaces yourself.",
        "Use `sep` and `end` instead of fiddling with spaces inside text.",
        "Give printed numbers a label so the reader knows what they are.",
        "Don't assign the result of `print()`; it's always `None`.",
    ],
    summary=[
        "`print()` shows any number of values, converted to text.",
        "Commas add a space (sep); `+` joins text only and needs `str()` for numbers.",
        "`sep` goes between values, `end` after the last one; both can be any text.",
        "`\\n`, `sep=\"\\n\"` or triple quotes print several lines in one call.",
        "`print()` returns `None`.",
    ],
    quiz=[
        output('''
            x = 5
            print("x =", x * 2)
        ''', ["x = 10", "x = x * 2", "x =10"], 0, "The expression is evaluated, and the comma adds one space.",
            whys={1: "x * 2 isn't in quotes, so it's calculated.", 2: "A comma puts a space between the values."}, topic="Printing variables"),
        output('''
            name = "Bo"
            print("Hi" + name + "!")
        ''', ["HiBo!", "Hi Bo!", "Hi Bo !"], 0, "`+` adds nothing between the parts.",
            whys={1: "There's no space in \"Hi\", and + doesn't add one.", 2: "+ never adds spaces."}, topic="Commas or +"),
        output('''
            print(1, 2, 3, sep="-", end="!")
        ''', ["1-2-3!", "1 2 3!", "1-2-3-!"], 0, "sep goes between the values; end comes once, after the last.",
            whys={1: "sep=\"-\" replaces the spaces.", 2: "sep is only placed between values, not after the last one."}, topic="sep and end"),
        output('''
            r = print("Hi")
            print(r)
        ''', ["Hi\nNone", "Hi\nHi", "None"], 0, "print() shows Hi and returns None, which is then printed.",
            whys={1: "print() doesn't give back the text it shows.", 2: "The first print still shows Hi."}, topic="print() returns None"),
        error('''
            score = 10
            print("Score: " + score)
            print("Done")
        ''', 1, "Line 2 adds text and a number with `+`: TypeError.", raises="TypeError", topic="Commas or +"),
        blanks("Complete the code so it prints `Price: 7`.", '''
            price = 7
            print("Price: " + ___(price))
        ''', ["str", "int", "print", "float"], ["str"], "`str()` turns the number into text so `+` can join it.", expect="Price: 7", topic="Commas or +"),
        choice("Which line prints `a,b,c`?", ['`print("a", "b", "c", sep=",")`', '`print("a", "b", "c", end=",")`', '`print("a" "b" "c")`', '`print("a", "b", "c")`'], 0,
               "sep sets what goes between the values.",
               whys={1: "end is added after the last value only.", 2: "That prints abc with no commas.", 3: "The default separator is a space."}, topic="sep and end"),
        match([["sep", "Goes between values"], ["end", "Goes after the last value"], ["str()", "Turns a number into text"], ["\\n", "Starts a new line"]],
              prompt="Match each piece to what it does.", topic="sep and end"),
        arrange("Arrange the lines so the program prints `Loading... done`.", ['print("Loading", end="... ")', 'print("done")'],
                "The first print must not end the line.", expect="Loading... done", topic="sep and end"),
        write("With `city = \"Rome\"` already in your code, print `I love Rome` using **+** to join the text and the variable.", "I love Rome", '''
            city = "Rome"
            print("I love " + city)
        ''', "print(\"I love \" + city)", starter='city = "Rome"\n', topic="Commas or +"),
    ],
    tasks=[
        task("easy", "Label and value", "With `language = \"Python\"` and `version = 3.12`, print:\n\n```\nLanguage: Python\nVersion: 3.12\n```",
             requirements=["Print the variables, not typed text."], constraints=PR, starter='language = "Python"\nversion = 3.12\n',
             solution='language = "Python"\nversion = 3.12\nprint("Language:", language)\nprint("Version:", version)', out="Language: Python\nVersion: 3.12",
             tests=[T("uses the variables", "_quoted('Language: Python')", False, hidden=True)], hints=["print(\"Language:\", language)", "A comma adds the space."]),
        task("easy", "Join with +", "With `first = \"Ada\"` and `last = \"Lovelace\"`, print the full name using `+` (don't forget the space):\n\n```\nAda Lovelace\n```",
             requirements=["Use `+`."], constraints=PR, starter='first = "Ada"\nlast = "Lovelace"\n',
             solution='first = "Ada"\nlast = "Lovelace"\nprint(first + " " + last)', out="Ada Lovelace",
             tests=[T("uses +", "'+' in _SOURCE", True), T("uses the variables", "_quoted('Ada Lovelace')", False, hidden=True)], hints=["Add \" \" between the names.", "first + \" \" + last"]),
        task("easy", "Score with str()", "With `points = 85`, print using `+` and `str()`:\n\n```\nYou scored 85 points\n```",
             requirements=["Use `+` and `str()`."], constraints=PR, starter="points = 85\n",
             solution='points = 85\nprint("You scored " + str(points) + " points")', out="You scored 85 points",
             tests=[T("uses str()", "_calls('str')", 1), T("no typed score", "_quoted('85')", False, hidden=True)], hints=["str(points) turns 85 into \"85\".", "Check the spaces inside the quotes."]),
        task("easy", "Today's date", "With `day, month, year = 17, 12, 2026`, print the date twice using `sep`:\n\n```\n17/12/2026\n2026-12-17\n```",
             requirements=["Use `sep=` in both prints."], constraints=PR, starter="day, month, year = 17, 12, 2026\n",
             solution='day, month, year = 17, 12, 2026\nprint(day, month, year, sep="/")\nprint(year, month, day, sep="-")', out="17/12/2026\n2026-12-17",
             tests=[T("uses sep twice", "_SOURCE.count('sep=')", 2)], hints=["print(day, month, year, sep=\"/\")", "Change the order for the second line."]),
        task("easy", "One print, three lines", "With `a, b, c = \"red\", \"green\", \"blue\"`, print each colour on its own line using **one** `print()` call:\n\n```\nred\ngreen\nblue\n```",
             requirements=["Exactly one `print()` call."], constraints=PR, starter='a, b, c = "red", "green", "blue"\n',
             solution='a, b, c = "red", "green", "blue"\nprint(a, b, c, sep="\\n")', out="red\ngreen\nblue", tests=[T("one print", "_calls('print')", 1)],
             hints=["sep can be a new line.", "sep=\"\\n\""]),
        task("intermediate", "Price tag", "With `price = 4.99`, print the price with no space after the euro sign, in two ways: with `+` and `str()`, then with commas and `sep=\"\"`:\n\n```\n€4.99\n€4.99\n```",
             requirements=["Line 1 uses `+` and `str()`.", "Line 2 uses `sep=\"\"`."], constraints=PR, starter="price = 4.99\n",
             solution='price = 4.99\nprint("€" + str(price))\nprint("€", price, sep="")', out="€4.99\n€4.99",
             tests=[T("uses str()", "_calls('str') >= 1", True), T("uses sep", "'sep=' in _SOURCE", True, hidden=True)], hints=["\"€\" + str(price)", "print(\"€\", price, sep=\"\")"]),
        task("intermediate", "Progress bar", "Print a progress line with four `print()` calls that all stay on one line until the last:\n\n```\nSaving... 25% 50% 100% done\n```",
             requirements=["Four `print()` calls.", "Use `end=` to stay on the line."], constraints=PR, starter="",
             solution='print("Saving...", end=" ")\nprint("25%", end=" ")\nprint("50%", end=" ")\nprint("100% done")', out="Saving... 25% 50% 100% done",
             tests=[T("four prints", "_calls('print')", 4), T("uses end", "_SOURCE.count('end=') >= 3", True, hidden=True)], hints=["end=\" \" ends with a space instead of a new line.", "The last print ends the line normally."]),
        task("intermediate", "A CSV row", "Spreadsheets read comma-separated values. With `name, age, city = \"Ana\", 30, \"Porto\"`, print a header row and a data row using `sep=\",\"`:\n\n```\nname,age,city\nAna,30,Porto\n```",
             requirements=["Use `sep=\",\"` for the data row."], constraints=PR, starter='name, age, city = "Ana", 30, "Porto"\n',
             solution='name, age, city = "Ana", 30, "Porto"\nprint("name", "age", "city", sep=",")\nprint(name, age, city, sep=",")', out="name,age,city\nAna,30,Porto",
             tests=[T("uses sep", "'sep=\",\"' in _SOURCE", True), T("uses the variables", "_quoted('Ana,30')", False, hidden=True)], hints=["print(name, age, city, sep=\",\")", "The header can use sep too."]),
        task("intermediate", "Multi-line message", "Store this message in **one** triple-quoted variable `message` and print it with one `print()`:\n\n```\nDear Ana,\nYour order has shipped.\nThanks!\n```",
             requirements=["One variable holding triple-quoted text.", "One `print()`."], constraints=PR, starter="",
             solution='message = """Dear Ana,\nYour order has shipped.\nThanks!"""\nprint(message)', out="Dear Ana,\nYour order has shipped.\nThanks!",
             tests=[T("one print", "_calls('print')", 1), T("uses triple quotes", "'\"\"\"' in _SOURCE or \"'''\" in _SOURCE", True, hidden=True)], hints=["\"\"\"...\"\"\" keeps line breaks.", "Start the text right after the opening quotes."]),
        task("intermediate", "Show the None", "Run `result = print(\"Checking\")`, then print the result's value and its type:\n\n```\nChecking\nNone\n<class 'NoneType'>\n```",
             requirements=["Store the result of `print()`."], constraints=PR, starter="",
             solution='result = print("Checking")\nprint(result)\nprint(type(result))', out="Checking\nNone\n<class 'NoneType'>",
             tests=[T("stores print's result", "'result' in _assigned()", True)], hints=["result = print(\"Checking\")", "print(type(result))"]),
        task("advanced", "Receipt", "Print a receipt. Use `sep` for the item lines and let Python calculate the total:\n\n```\n=== RECEIPT ===\nCoffee | 2 | 5.0\nCake | 1 | 3.5\nTotal: 8.5\n===============\n```\n\nCoffee costs 2.5 and cake 3.5.",
             requirements=["Item lines use `sep=\" | \"`.", "Python calculates each price and the total.", "Borders made with `*`."], constraints=PR, starter="",
             solution='coffee_price, cake_price = 2.5, 3.5\ncoffees, cakes = 2, 1\ncoffee_total = coffee_price * coffees\ncake_total = cake_price * cakes\nprint("=== RECEIPT ===")\nprint("Coffee", coffees, coffee_total, sep=" | ")\nprint("Cake", cakes, cake_total, sep=" | ")\nprint("Total:", coffee_total + cake_total)\nprint("=" * 15)',
             out="=== RECEIPT ===\nCoffee | 2 | 5.0\nCake | 1 | 3.5\nTotal: 8.5\n===============", sample_lines=2,
             tests=[T("uses sep", "_SOURCE.count('sep=') >= 2", True, hidden=True), T("Python calculates", "_typed(5.0, 8.5)", False, hidden=True), T("border by repetition", "_quoted('=====')", False, hidden=True)],
             hints=["print(\"Coffee\", coffees, coffee_total, sep=\" | \")", "\"=\" * 15"]),
        task("advanced", "Times table row", "With `n = 7`, print the first five multiples of `n` on one line, separated by commas and a space, using one `print()` call:\n\n```\n7, 14, 21, 28, 35\n```",
             requirements=["One `print()` with `sep=\", \"`.", "Python calculates the multiples from `n`."], constraints=PR, starter="n = 7\n",
             solution='n = 7\nprint(n, n * 2, n * 3, n * 4, n * 5, sep=", ")', out="7, 14, 21, 28, 35",
             tests=[T("one print", "_calls('print')", 1), T("Python calculates", "_typed(14, 21, 28, 35)", False, hidden=True)], hints=["n * 2, n * 3, ...", "sep=\", \""]),
        task("advanced", "Box around a name", "With `name = \"Ana\"`, print the name in a box whose width fits the name (use `len(name)`):\n\n```\n+-----+\n| Ana |\n+-----+\n```",
             requirements=["The border is calculated from `len(name)`.", "Use `+` to join the parts."], constraints=PR, starter='name = "Ana"\n',
             solution='name = "Ana"\nborder = "+" + "-" * (len(name) + 2) + "+"\nprint(border)\nprint("| " + name + " |")\nprint(border)', out="+-----+\n| Ana |\n+-----+",
             tests=[T("uses len()", "_calls('len') >= 1", True), T("border isn't typed", "_quoted('---')", False, hidden=True)],
             hints=["The border has len(name) + 2 dashes.", "\"+\" + \"-\" * (len(name) + 2) + \"+\""]),
        task("debugging", "Fix: text plus number", "This program stops with a `TypeError`. Fix it so it prints `Level 5`, keeping the `+`.",
             requirements=["Keep the `+`."], constraints=PR, starter='level = 5\nprint("Level " + level)\n',
             solution='level = 5\nprint("Level " + str(level))', out="Level 5", tests=[T("keeps +", "'+' in _SOURCE", True, hidden=True)],
             hints=["+ needs text on both sides.", "str(level)"]),
        task("debugging", "Fix: lines that stick together", "This should print two lines, but they're stuck together as `Line oneLine two`. Fix it so it prints:\n\n```\nLine one\nLine two\n```",
             requirements=["Keep two `print()` calls."], constraints=PR, starter='print("Line one", end="")\nprint("Line two")\n',
             solution='print("Line one")\nprint("Line two")', out="Line one\nLine two", hints=["end=\"\" stops the new line.", "Remove it."]),
        task("real-world", "Weather report", "A weather app prints a summary from its data. With `city = \"Lisbon\"`, `temp_c = 21` and `rain = 10` (percent chance), print, converting to Fahrenheit (`F = C × 9 / 5 + 32`):\n\n```\nWeather for Lisbon\nTemperature: 21°C / 69.8°F\nRain: 10%\n```",
             requirements=["Use the variables.", "Python calculates the Fahrenheit value.", "Use `sep=\"\"` or `+` where there's no space."], constraints=PR, starter='city = "Lisbon"\ntemp_c = 21\nrain = 10\n',
             solution='city = "Lisbon"\ntemp_c = 21\nrain = 10\ntemp_f = temp_c * 9 / 5 + 32\nprint("Weather for", city)\nprint("Temperature: ", temp_c, "°C / ", temp_f, "°F", sep="")\nprint("Rain: ", rain, "%", sep="")',
             out="Weather for Lisbon\nTemperature: 21°C / 69.8°F\nRain: 10%", sample_lines=2,
             tests=[T("Python calculates", "_typed(69.8)", False, hidden=True), T("uses the variables", "_quoted('Lisbon')", True, hidden=True)],
             hints=["temp_f = temp_c * 9 / 5 + 32", "print(\"Rain: \", rain, \"%\", sep=\"\")"]),
    ],
    challenge=challenge("Easy", "Player card",
        "With `player, level, hp, max_hp = \"Zara\", 7, 64, 80`, print this card. The health bar has one `#` per 10 HP and one `.` for each missing 10 (use `//`):\n\n```\n*** Zara ***\nLevel: 7\nHP: 64/80\n[######..]\n```",
        requirements=["Use the variables everywhere.", "Python builds the bar."], constraints=PR, starter='player, level, hp, max_hp = "Zara", 7, 64, 80\n',
        solution='player, level, hp, max_hp = "Zara", 7, 64, 80\nfull = hp // 10\nempty = max_hp // 10 - full\nprint("***", player, "***")\nprint("Level:", level)\nprint("HP: ", hp, "/", max_hp, sep="")\nprint("[" + "#" * full + "." * empty + "]")',
        out="*** Zara ***\nLevel: 7\nHP: 64/80\n[######..]", sample_lines=2,
        tests=[T("bar by repetition", "_quoted('######')", False, hidden=True), T("uses the variables", "_quoted('Zara ***')", False, hidden=True)],
        hints=["hp // 10 gives the number of #.", "max_hp // 10 - full gives the dots.", "\"#\" * full"]),
)

L8 = lesson(
    title="input()",
    minutes=50,
    objectives=[
        "Ask the user a question with `input()` and store the answer.",
        "Write clear prompts, ending with a space.",
        "Explain that `input()` always returns text, and convert it with `int()` and `float()`.",
        "Combine several inputs into a calculation and a message.",
        "Recognise the `TypeError` and `ValueError` that come from forgotten or failed conversions.",
    ],
    intro=P("""
        Until now, every program you've written does the same thing every time. Real programs **react**: they ask for your name, your age, how many tickets you want, and their answer depends on yours.

        `input()` is how a program asks. It shows a question, waits for the user to type something and press Enter, and hands the answer to your program.

        With `print()` and `input()` together, your programs can finally hold a conversation.
    """),
    definition=P("""
        `input()` is a built-in function that **reads a line of text** typed by the user.

        - `answer = input("Your name: ")` shows the **prompt** `Your name: `, waits for Enter, and stores what was typed in `answer`.
        - The result is **always a string** (`str`), even when the user types digits: typing `25` gives `"25"`.
        - To use the answer as a number, convert it: `int(input("Age: "))` for whole numbers, `float(input("Price: "))` for decimals.
        - The new line from pressing Enter isn't included in the result.
    """),
    why=P("""
        - **Interactive programs.** Quizzes, calculators and games need to ask the user things.
        - **One program, many answers.** The same code works for any name or number typed in.
        - **The basis of every interface.** Web forms and apps work the same way: read what the user entered, then convert and check it.
        - **Learning types.** Converting input is your first real meeting with Python's types, which Module 3 covers in depth.
    """),
    how=P("""
        When Python reaches `name = input("Name: ")`:

        - It prints the prompt `Name: ` **without** a new line, so the cursor waits right after it.
        - The program pauses until the user presses Enter.
        - It returns everything typed before Enter as a string, and that string is stored in `name`.

        On this site, the code runner can't pause to ask you, so you type the answers in advance in the **Typed input** box, one answer per line. The output shows each answer after its prompt, just as a terminal would.

        For numbers, `int("25")` gives the integer 25 and `float("4.5")` gives 4.5. If the text isn't a valid number, such as `int("twenty")` or `int("4.5")`, Python raises `ValueError`.
    """),
    syntax=dict(
        code=D('''
            name = input("What is your name? ")          # text
            age = int(input("How old are you? "))        # whole number
            height = float(input("Height in m: "))       # decimal number

            print("Hi", name)
            print("Next year you'll be", age + 1)
        '''),
        notes=[
            "End each prompt with a space so the answer doesn't touch the question.",
            "`input()` always returns a string.",
            "Wrap it in `int()` or `float()` to get a number.",
            "Each `input()` reads one line: one answer per line in the Typed input box.",
        ],
    ),
    explanation=[
        dict(heading="Asking and storing", body=P("""
            `input()` on its own reads an answer and throws it away. Almost always you store it: `city = input("City: ")`. Then you use the variable like any other.

            The prompt is optional, but a program that waits silently is confusing. Always tell the user what to type.
        """)),
        dict(heading="Good prompts", body=P("""
            The prompt is printed exactly as written, so a missing space gives `Name:Ana`. End prompts with `": "` or `"? "`.

            Say what you expect, and the units if they matter: `"Distance in km: "` is better than `"Enter: "`.
        """)),
        dict(heading="Text, not numbers", body=P("""
            Because `input()` returns text, `"5" + "3"` would give `"53"`, and `"5" + 3` is a `TypeError`. That surprises almost every beginner.

            Convert as soon as you read the value: `count = int(input("How many? "))`. From then on, `count` is a real number.
        """)),
        dict(heading="int() or float()?", body=P("""
            - `int()` for whole things: ages, counts, tickets. `int("4.5")` is an error.
            - `float()` for anything that can have decimals: prices, heights, temperatures. `float("4")` works and gives 4.0.

            If the user types something that isn't a number, both raise `ValueError`. In Module 10 you'll learn to catch that and ask again.
        """)),
        dict(heading="Several inputs", body=P("""
            Each `input()` reads one line, so a program that asks three questions needs three answers, in order. When the input runs out, Python raises `EOFError` ("end of file"): on this site, that means the Typed input box has fewer lines than your program asks for.
        """)),
    ],
    examples=[
        example("Asking for a name", '''
            name = input("What is your name? ")
            print("Nice to meet you,", name)
        ''', "What is your name? Ana\nNice to meet you, Ana", [
            "Shows the question, waits, and stores what was typed (Ana) in `name`.",
            "Uses the answer in a message.",
        ], stdin="Ana\n", note="Change the typed input and run again: the program greets whoever you type."),
        example("Input is always text", '''
            answer = input("Type a number: ")
            print(answer + answer)
            print(type(answer))
        ''', "Type a number: 21\n2121\n<class 'str'>", [
            "The user types 21, but `answer` holds the text \"21\".",
            "Adding two texts joins them: \"2121\", not 42.",
            "The type confirms it: str.",
        ], stdin="21\n"),
        example("Converting with int()", '''
            age = int(input("How old are you? "))
            print("Next year you will be", age + 1)
        ''', "How old are you? 29\nNext year you will be 30", [
            "input() gives \"29\" and int() turns it into the number 29.",
            "Now maths works: 29 + 1 = 30.",
        ], stdin="29\n"),
        example("Decimals with float()", '''
            price = float(input("Price: "))
            quantity = int(input("Quantity: "))
            print("Total:", price * quantity)
        ''', "Price: 2.5\nQuantity: 4\nTotal: 10.0", [
            "A price can have decimals, so float().",
            "A count is whole, so int(). The second line of typed input answers this.",
            "2.5 × 4 = 10.0.",
        ], stdin="2.5\n4\n"),
        example("A small conversation", '''
            name = input("Name: ")
            city = input("City: ")
            print(name, "lives in", city)
            print("Welcome,", name + "!")
        ''', "Name: Bo\nCity: Oslo\nBo lives in Oslo\nWelcome, Bo!", [
            "First answer: Bo.",
            "Second answer: Oslo.",
            "Both answers in one sentence.",
            "`name + \"!\"` joins the name and the ! with no space.",
        ], stdin="Bo\nOslo\n"),
    ],
    applications=[
        dict(title="Command-line tools", body="Installers and scripts ask questions like `Continue? (y/n) ` before doing something."),
        dict(title="Calculators", body="Unit converters, tip calculators and loan calculators read numbers from the user."),
        dict(title="Games", body="Text adventures and quizzes read the player's choices with `input()`."),
        dict(title="Web forms", body="A website form works the same way: everything arrives as text and is converted and checked by the server."),
    ],
    comparison=dict(
        title="input() with and without conversion",
        intro="What you get when the user types `7`.",
        columns=["Code", "Value", "Type", "`value + 1`"],
        rows=[
            ["`input()`", "`\"7\"`", "`str`", "TypeError"],
            ["`int(input())`", "`7`", "`int`", "`8`"],
            ["`float(input())`", "`7.0`", "`float`", "`8.0`"],
            ["`int(input())` with `7.5` typed", "-", "-", "ValueError when converting"],
        ],
    ),
    mistakes=[
        mistake("Doing maths with text", '''
            age = input("Age: ")
            print(age + 1)
        ''', '''
            age = int(input("Age: "))
            print(age + 1)
        ''', "`age` is text, and text + number is a `TypeError`. Convert with `int()`."),
        mistake("Joining numbers as text", '''
            a = input("First: ")
            b = input("Second: ")
            print(a + b)   # 2 and 3 give 23
        ''', '''
            a = int(input("First: "))
            b = int(input("Second: "))
            print(a + b)   # 2 and 3 give 5
        ''', "Two texts are joined, not added. Convert both."),
        mistake("No space at the end of the prompt", '''
            name = input("Name:")
        ''', '''
            name = input("Name: ")
        ''', "The answer appears right against the prompt: `Name:Ana`."),
        mistake("int() for decimals", '''
            price = int(input("Price: "))   # user types 4.5
        ''', '''
            price = float(input("Price: "))
        ''', "`int(\"4.5\")` raises `ValueError`. Use `float()` when decimals are possible."),
    ],
    best=[
        "Always give a prompt that says what to type, ending in a space.",
        "Convert numbers immediately: `int(input(...))` or `float(input(...))`.",
        "Use `int()` for counts and `float()` for amounts that can have decimals.",
        "Store each answer in a well-named variable.",
        "Test your program with several different answers, not just one.",
    ],
    summary=[
        "`input(prompt)` shows the prompt and returns the typed line as a string.",
        "The result is always text, even for digits.",
        "Convert with `int()` or `float()` before doing maths.",
        "Bad conversions raise `ValueError`; maths on unconverted text raises `TypeError`.",
        "Each `input()` reads one line; on this site you type answers in the Typed input box.",
    ],
    quiz=[
        choice("What type does `input()` always return?", ["str (text)", "int", "float", "It depends on what the user types"], 0,
               "input() always returns a string; you convert it yourself.",
               whys={1: "Even \"42\" comes back as text.", 2: "Decimals come back as text too.", 3: "The type never changes: always str."}, topic="Text, not numbers"),
        output('''
            name = input("Name: ")
            print("Hi", name)
        ''', ["Name: Ana\nHi Ana", "Hi Ana", "Name:\nHi Ana"], 0, "The prompt and the typed answer share a line, then the greeting.",
            whys={1: "The prompt is shown too.", 2: "The typed answer appears after the prompt on the same line."}, prompt="The user types `Ana`. What does the screen show?", topic="Asking and storing", stdin="Ana\n"),
        output('''
            a = input("A: ")
            b = input("B: ")
            print(a + b)
        ''', ["A: 4\nB: 5\n45", "A: 4\nB: 5\n9", "An error"], 0, "Both answers are text, so + joins them: \"45\".",
            whys={1: "They're not converted, so they're joined, not added.", 2: "Joining two texts is allowed."}, prompt="The user types `4` and then `5`. What does the screen show?", topic="Text, not numbers", stdin="4\n5\n"),
        output('''
            n = int(input("Number: "))
            print(n * 2)
        ''', ["Number: 6\n12", "Number: 6\n66", "Number: 6\n6 6"], 0, "int() makes 6 a number, so n * 2 is 12.",
            whys={1: "That would happen with text: \"6\" * 2 is \"66\".", 2: "n * 2 multiplies; it doesn't print twice."}, prompt="The user types `6`. What does the screen show?", topic="int() or float()", stdin="6\n"),
        error('''
            age = "30"
            print("Next year:", age + 1)
        ''', 1, "`age` is text (like any input() result), so `age + 1` is a TypeError.", raises="TypeError", topic="Text, not numbers"),
        error('''
            price = "4.5"
            amount = int(price)
            print(amount)
        ''', 1, "`int(\"4.5\")` can't convert a decimal: ValueError. Use float().", raises="ValueError", topic="int() or float()"),
        blanks("Complete the code so it prints `2.5`, converting the text like an input() answer.", '''
            text = "1.25"
            value = ___(text)
            print(value * 2)
        ''', ["float", "int", "str", "input"], ["float"], "float() converts text with decimals into a number.", expect="2.5", topic="int() or float()"),
        match([['input("Age: ")', 'Returns text such as "30"'], ["int(...)", "Converts text to a whole number"], ["float(...)", "Converts text to a decimal number"], ["ValueError", "The text isn't a valid number"]],
              prompt="Match each piece to what it does.", topic="int() or float()"),
        arrange("Arrange the lines so the program prints `Total: 10.0`. The text values stand in for typed answers.", ['price = float("2.5")', 'count = int("4")', 'print("Total:", price * count)'],
                "Convert both values, then calculate.", expect="Total: 10.0", topic="Several inputs"),
        write("The text `\"20\"` stands for a typed answer. Convert it with `int()` into a variable `age` and print `age + 1`.", "21", '''
            age = int("20")
            print(age + 1)
        ''', "age = int(\"20\")", topic="Text, not numbers"),
    ],
    tasks=[
        task("easy", "Say hello", "Ask for the user's name with the prompt `Name: ` and greet them:\n\n```\nName: Ana\nHello, Ana!\n```",
             requirements=["Use `input(\"Name: \")`.", "Greet whoever is typed."], constraints=INP, starter="", stdin="Ana\n",
             solution='name = input("Name: ")\nprint("Hello, " + name + "!")', out="Name: Ana\nHello, Ana!",
             tests=[T("works for Bo", "run_program('Bo\\n')", "Name: Bo\nHello, Bo!", hidden=True), T("uses input()", "_calls('input')", 1, hidden=True)],
             hints=["name = input(\"Name: \")", "print(\"Hello, \" + name + \"!\")"]),
        task("easy", "Favourite colour", "Ask `Favourite colour? ` and reply:\n\n```\nFavourite colour? blue\nblue is a great colour\n```",
             requirements=["Use the typed colour."], constraints=INP, starter="", stdin="blue\n",
             solution='colour = input("Favourite colour? ")\nprint(colour, "is a great colour")', out="Favourite colour? blue\nblue is a great colour",
             tests=[T("works for green", "run_program('green\\n')", "Favourite colour? green\ngreen is a great colour", hidden=True)],
             hints=["colour = input(\"Favourite colour? \")", "print(colour, \"is a great colour\")"]),
        task("easy", "Next year", "Ask `Age: `, convert the answer with `int()`, and print the age next year:\n\n```\nAge: 29\nNext year you will be 30\n```",
             requirements=["Convert with `int()`."], constraints=INP, starter="", stdin="29\n",
             solution='age = int(input("Age: "))\nprint("Next year you will be", age + 1)', out="Age: 29\nNext year you will be 30",
             tests=[T("works for 7", "run_program('7\\n')", "Age: 7\nNext year you will be 8", hidden=True), T("uses int()", "_calls('int')", 1, hidden=True)],
             hints=["int(input(\"Age: \"))", "age + 1"]),
        task("easy", "Double it", "Ask `Number: ` and print the number doubled:\n\n```\nNumber: 21\n42\n```",
             requirements=["Convert the answer to a number."], constraints=INP, starter="", stdin="21\n",
             solution='n = int(input("Number: "))\nprint(n * 2)', out="Number: 21\n42",
             tests=[T("works for 5", "run_program('5\\n')", "Number: 5\n10", hidden=True)], hints=["Without int(), \"21\" * 2 is \"2121\".", "n = int(input(\"Number: \"))"]),
        task("easy", "What type?", "Ask `Type anything: ` and print the type of the answer. Try typing a number: it's still text!\n\n```\nType anything: 42\n<class 'str'>\n```",
             requirements=["Print `type()` of the answer."], constraints=INP, starter="", stdin="42\n",
             solution='answer = input("Type anything: ")\nprint(type(answer))', out="Type anything: 42\n<class 'str'>",
             tests=[T("works for 3.5", "run_program('3.5\\n')", "Type anything: 3.5\n<class 'str'>", hidden=True), T("uses type()", "_calls('type')", 1, hidden=True)],
             hints=["answer = input(\"Type anything: \")", "print(type(answer))"]),
        task("intermediate", "Add two numbers", "Ask for two whole numbers and print their sum:\n\n```\nFirst number: 4\nSecond number: 5\n4 + 5 = 9\n```",
             requirements=["Two inputs, both converted with `int()`."], constraints=INP, starter="", stdin="4\n5\n",
             solution='a = int(input("First number: "))\nb = int(input("Second number: "))\nprint(a, "+", b, "=", a + b)', out="First number: 4\nSecond number: 5\n4 + 5 = 9", sample_lines=2,
             tests=[T("works for 10 and 32", "run_program('10\\n32\\n')", "First number: 10\nSecond number: 32\n10 + 32 = 42", hidden=True)],
             hints=["Convert both answers.", "print(a, \"+\", b, \"=\", a + b)"]),
        task("intermediate", "Shopping total", "Ask for a price (decimal) and a quantity (whole number) and print the total, rounded to 2 decimals:\n\n```\nPrice: 2.5\nQuantity: 4\nTotal: 10.0\n```",
             requirements=["Use `float()` for the price and `int()` for the quantity."], constraints=INP, starter="", stdin="2.5\n4\n",
             solution='price = float(input("Price: "))\nquantity = int(input("Quantity: "))\nprint("Total:", round(price * quantity, 2))', out="Price: 2.5\nQuantity: 4\nTotal: 10.0", sample_lines=2,
             tests=[T("works for 1.99 x 3", "run_program('1.99\\n3\\n')", "Price: 1.99\nQuantity: 3\nTotal: 5.97", hidden=True), T("uses float()", "_calls('float')", 1, hidden=True)],
             hints=["price = float(input(\"Price: \"))", "round(price * quantity, 2)"]),
        task("intermediate", "Introduce yourself", "Ask for a name and a city, then print one sentence:\n\n```\nName: Ana\nCity: Porto\nAna lives in Porto.\n```",
             requirements=["Two inputs.", "The full stop comes right after the city."], constraints=INP, starter="", stdin="Ana\nPorto\n",
             solution='name = input("Name: ")\ncity = input("City: ")\nprint(name, "lives in", city + ".")', out="Name: Ana\nCity: Porto\nAna lives in Porto.", sample_lines=2,
             tests=[T("works for Bo and Oslo", "run_program('Bo\\nOslo\\n')", "Name: Bo\nCity: Oslo\nBo lives in Oslo.", hidden=True)],
             hints=["city + \".\" adds the full stop with no space.", "print(name, \"lives in\", city + \".\")"]),
        task("intermediate", "Celsius to Fahrenheit", "Ask for a temperature in °C (it may have decimals) and convert it with `F = C × 9 / 5 + 32`, rounded to 1 decimal:\n\n```\nCelsius: 21\n21.0 C = 69.8 F\n```",
             requirements=["Use `float()`."], constraints=INP, starter="", stdin="21\n",
             solution='celsius = float(input("Celsius: "))\nprint(celsius, "C =", round(celsius * 9 / 5 + 32, 1), "F")', out="Celsius: 21\n21.0 C = 69.8 F",
             tests=[T("works for -5.5", "run_program('-5.5\\n')", "Celsius: -5.5\n-5.5 C = 22.1 F", hidden=True)],
             hints=["float(input(\"Celsius: \"))", "round(celsius * 9 / 5 + 32, 1)"]),
        task("intermediate", "Age in days", "Ask for an age in years and print roughly how many days that is (365 per year), using a constant:\n\n```\nAge in years: 12\nThat's about 4380 days\n```",
             requirements=["A constant `DAYS_PER_YEAR = 365`.", "Convert the answer with `int()`."], constraints=INP, starter="", stdin="12\n",
             solution='DAYS_PER_YEAR = 365\nyears = int(input("Age in years: "))\nprint("That\'s about", years * DAYS_PER_YEAR, "days")', out="Age in years: 12\nThat's about 4380 days",
             tests=[T("works for 30", "run_program('30\\n')", "Age in years: 30\nThat's about 10950 days", hidden=True), T("uses the constant", "'DAYS_PER_YEAR' in _assigned()", True, hidden=True)],
             hints=["DAYS_PER_YEAR = 365", "years * DAYS_PER_YEAR"]),
        task("advanced", "Split the bill", "Ask for the bill total, the tip percentage and the number of people. Print the total with tip and each person's share, rounded to 2 decimals:\n\n```\nBill: 80\nTip %: 15\nPeople: 4\nTotal with tip: 92.0\nEach pays: 23.0\n```",
             requirements=["Three inputs with the right conversions.", "Round money to 2 decimals."], constraints=INP, starter="", stdin="80\n15\n4\n",
             solution='bill = float(input("Bill: "))\ntip_percent = float(input("Tip %: "))\npeople = int(input("People: "))\ntotal = round(bill * (1 + tip_percent / 100), 2)\nprint("Total with tip:", total)\nprint("Each pays:", round(total / people, 2))',
             out="Bill: 80\nTip %: 15\nPeople: 4\nTotal with tip: 92.0\nEach pays: 23.0", sample_lines=2,
             tests=[T("works for 45.5, 10%, 3 people", "run_program('45.5\\n10\\n3\\n')", "Bill: 45.5\nTip %: 10\nPeople: 3\nTotal with tip: 50.05\nEach pays: 16.68", hidden=True)],
             hints=["bill * (1 + tip_percent / 100)", "People is a whole number: int()."]),
        task("advanced", "Seconds converter", "Ask for a number of seconds and split it into hours, minutes and seconds with `divmod()`:\n\n```\nSeconds: 7384\n2 h 3 min 4 s\n```",
             requirements=["Convert the answer with `int()`.", "Use `divmod()`."], constraints=INP, starter="", stdin="7384\n",
             solution='total = int(input("Seconds: "))\nhours, rest = divmod(total, 3600)\nminutes, seconds = divmod(rest, 60)\nprint(hours, "h", minutes, "min", seconds, "s")', out="Seconds: 7384\n2 h 3 min 4 s",
             tests=[T("works for 59", "run_program('59\\n')", "Seconds: 59\n0 h 0 min 59 s", hidden=True), T("works for 86399", "run_program('86399\\n')", "Seconds: 86399\n23 h 59 min 59 s", hidden=True)],
             hints=["hours, rest = divmod(total, 3600)", "minutes, seconds = divmod(rest, 60)"]),
        task("advanced", "Rectangle from input", "Ask for the width and height of a rectangle (decimals allowed) and print its area and perimeter, rounded to 2 decimals:\n\n```\nWidth: 4.5\nHeight: 2\nArea: 9.0\nPerimeter: 13.0\n```",
             requirements=["Two `float()` inputs."], constraints=INP, starter="", stdin="4.5\n2\n",
             solution='width = float(input("Width: "))\nheight = float(input("Height: "))\nprint("Area:", round(width * height, 2))\nprint("Perimeter:", round(2 * (width + height), 2))',
             out="Width: 4.5\nHeight: 2\nArea: 9.0\nPerimeter: 13.0", sample_lines=2,
             tests=[T("works for 3 by 3.25", "run_program('3\\n3.25\\n')", "Width: 3\nHeight: 3.25\nArea: 9.75\nPerimeter: 12.5", hidden=True)],
             hints=["float(input(\"Width: \"))", "Perimeter = 2 × (width + height)."]),
        task("debugging", "Fix: text plus one", "This program crashes with a `TypeError` when you type an age. Fix it:\n\n```\nAge: 15\nNext year: 16\n```",
             requirements=["Keep the prompt."], constraints=INP, starter='age = input("Age: ")\nprint("Next year:", age + 1)\n', stdin="15\n",
             solution='age = int(input("Age: "))\nprint("Next year:", age + 1)', out="Age: 15\nNext year: 16",
             tests=[T("works for 40", "run_program('40\\n')", "Age: 40\nNext year: 41", hidden=True)], hints=["input() gives text.", "Wrap it in int()."]),
        task("debugging", "Fix: 2 + 3 = 23", "This program joins the numbers instead of adding them, and its second prompt has no space. Fix both:\n\n```\nFirst: 2\nSecond: 3\nSum: 5\n```",
             requirements=["Both prompts end with a space.", "The numbers are added."], constraints=INP, starter='a = input("First: ")\nb = input("Second:")\nprint("Sum:", a + b)\n', stdin="2\n3\n",
             solution='a = int(input("First: "))\nb = int(input("Second: "))\nprint("Sum:", a + b)', out="First: 2\nSecond: 3\nSum: 5", sample_lines=2,
             tests=[T("works for 10 and 20", "run_program('10\\n20\\n')", "First: 10\nSecond: 20\nSum: 30", hidden=True)], hints=["Convert both answers with int().", "\"Second: \" needs a space."]),
        task("real-world", "Cinema tickets", "A cinema kiosk asks for the customer's name, the number of adult tickets (9.5 each) and child tickets (6.0 each). Use constants for the prices and print a booking summary:\n\n```\nName: Ana\nAdults: 2\nChildren: 1\nBooking for Ana\nTickets: 3\nTotal: 25.0\n```",
             requirements=["Constants for the two prices.", "Three inputs with the right conversions.", "Python calculates the totals."], constraints=INP, starter="", stdin="Ana\n2\n1\n",
             solution='ADULT_PRICE = 9.5\nCHILD_PRICE = 6.0\nname = input("Name: ")\nadults = int(input("Adults: "))\nchildren = int(input("Children: "))\nprint("Booking for", name)\nprint("Tickets:", adults + children)\nprint("Total:", round(adults * ADULT_PRICE + children * CHILD_PRICE, 2))',
             out="Name: Ana\nAdults: 2\nChildren: 1\nBooking for Ana\nTickets: 3\nTotal: 25.0", sample_lines=2,
             tests=[T("works for Bo, 1 adult, 3 children", "run_program('Bo\\n1\\n3\\n')", "Name: Bo\nAdults: 1\nChildren: 3\nBooking for Bo\nTickets: 4\nTotal: 27.5", hidden=True),
                    T("price constants", "len([n for n in _assigned() if n.isupper()]) >= 2", True, hidden=True)],
             hints=["ADULT_PRICE = 9.5 and CHILD_PRICE = 6.0 at the top.", "adults * ADULT_PRICE + children * CHILD_PRICE"]),
    ],
    challenge=challenge("Intermediate", "Fuel cost calculator",
        "Ask for the trip distance in km, the car's fuel use in litres per 100 km, and the fuel price per litre (all may have decimals). Print the litres needed and the cost, both rounded to 2 decimals:\n\n```\nDistance (km): 240\nLitres per 100 km: 7.5\nPrice per litre: 1.8\nFuel needed: 18.0 L\nCost: 32.4\n```",
        requirements=["Three `float()` inputs.", "Litres = distance × use / 100."], constraints=INP, starter="", stdin="240\n7.5\n1.8\n",
        solution='distance = float(input("Distance (km): "))\nuse = float(input("Litres per 100 km: "))\nprice = float(input("Price per litre: "))\nlitres = round(distance * use / 100, 2)\nprint("Fuel needed:", litres, "L")\nprint("Cost:", round(litres * price, 2))',
        out="Distance (km): 240\nLitres per 100 km: 7.5\nPrice per litre: 1.8\nFuel needed: 18.0 L\nCost: 32.4", sample_lines=2,
        tests=[T("works for another trip", "run_program('55.5\\n6\\n1.75\\n')", "Distance (km): 55.5\nLitres per 100 km: 6\nPrice per litre: 1.75\nFuel needed: 3.33 L\nCost: 5.83", hidden=True)],
        hints=["Convert all three answers with float().", "litres = distance * use / 100", "cost = litres * price"]),
)

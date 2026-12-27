"""Module 05, lessons 5-6: String formatting and f-strings."""
from lib import *

FMT = ["Use what you know so far plus `.format()` and format specs like `:>8`, `:.2f` and `:,`. No f-strings yet (next lesson).",
       "Spelling, spaces and capital letters in the output must match exactly."]
FST = ["Use what you know so far plus f-strings and format specs.",
       "Spelling, spaces and capital letters in the output must match exactly."]
INP = ["The prompts must match exactly, including the space after the colon.",
       "Your program is tested with other typed answers too, so use the input instead of typing the example values."]
NO_F = "not any(type(n).__name__ == 'JoinedStr' for n in __import__('ast').walk(_tree()))"
USES_F = "any(type(n).__name__ == 'JoinedStr' for n in __import__('ast').walk(_tree()))"

L5 = lesson(
    title="String formatting",
    minutes=45,
    objectives=[
        "Insert values into text with `.format()` and `{}` placeholders.",
        "Use numbered and named placeholders.",
        "Control decimals with `:.2f` and thousands separators with `:,`.",
        "Set width and alignment with `<`, `>` and `^`.",
        "Recognise the older `%` style in other people's code.",
    ],
    intro=P("""
        Joining text with `+` and `str()` gets messy fast: `"Total: " + str(round(total, 2)) + " for " + name`. And it can't line up columns or always show two decimal places.

        **String formatting** builds text from a template with gaps, and fills each gap with a value, formatted exactly how you want. This lesson covers `.format()` and the **format spec** language; the next lesson uses the same specs inside f-strings, the modern favourite.
    """),
    definition=P("""
        **String formatting** fills placeholders in a template string with values.

        - `"{} is {}".format("Ana", 12)` gives `"Ana is 12"`.
        - A placeholder can hold a **format spec** after a colon: `{:.2f}` shows 2 decimal places, `{:>8}` right-aligns in 8 characters, `{:,}` adds thousands commas.
        - The older `%` style, `"%s is %d" % ("Ana", 12)`, still appears in older code.
    """),
    why=P("""
        - **Money and measurements** need fixed decimals: `£3.50`, not `£3.5`.
        - **Tables and receipts** need columns that line up.
        - **Readable code**: one template is easier to read than many `+` signs.
        - **Templates** can be stored and filled in later with different values.
    """),
    how=P("""
        `.format()` is a string method. It scans the template for `{...}` placeholders and replaces each with the next argument, converted with `str()` unless a format spec says otherwise. Values of any type work, so no `str()` is needed.

        Inside the braces: an optional **field** (a number like `0` or a name like `name`), then an optional `:` and **spec**.

        The spec mini-language, in order: `[fill][align][width][,][.precision][type]`:

        | Part | Example | Meaning |
        |---|---|---|
        | align | `<` `>` `^` | left, right, centre |
        | fill | `*^10` | pad with `*` |
        | width | `8` | at least 8 characters |
        | `,` | `{:,}` | thousands separator |
        | precision | `.2f` | 2 decimal places |
        | type | `f` `%` `d` | float, percentage, integer |

        To print a literal brace, double it: `{{` and `}}`.
    """),
    syntax=dict(
        code=D('''
            "{} scored {}".format("Ana", 9)          # "Ana scored 9"
            "{1} before {0}".format("a", "b")        # "b before a"
            "{name}!".format(name="Bo")              # "Bo!"
            "{:.2f}".format(3.14159)                 # "3.14"
            "{:,}".format(1250000)                   # "1,250,000"
            "{:>6}|".format("hi")                    # "    hi|"
            "{:*^9}".format("mid")                   # "***mid***"
            "{:.0%}".format(0.25)                    # "25%"
            "%s is %d" % ("Ana", 12)                 # "Ana is 12"   old style
        '''),
        notes=[
            "Placeholders fill left to right unless numbered or named.",
            "The spec comes after a colon.",
            "Numbers are right-aligned by default; text is left-aligned.",
            "`{{` and `}}` print literal braces.",
        ],
    ),
    explanation=[
        dict(heading="Placeholders", body=P("""
            Empty `{}` take the arguments in order. Numbers pick by position and can repeat: `"{0}{0}{1}".format("a", "b")` is `"aab"`. Names make long templates clearer: `"{city}, {country}".format(city="Oslo", country="Norway")`.

            Too few arguments raises `IndexError`; a missing name raises `KeyError`.
        """)),
        dict(heading="Decimal places", body=P("""
            `{:.2f}` rounds to 2 decimal places and always shows them: `"{:.2f}".format(3.5)` is `"3.50"`. This is the right way to show money; `round()` gives `3.5`.

            `{:.0f}` rounds to a whole number; `{:.1%}` shows a fraction as a percentage with one decimal.
        """)),
        dict(heading="Width and alignment", body=P("""
            A width pads the value with spaces to at least that many characters. `<` left, `>` right, `^` centre. Put a fill character before the arrow: `{:-^20}`.

            Combine with precision for neat money columns: `{:>8.2f}`.
        """)),
        dict(heading="Thousands and zeros", body=P("""
            `{:,}` inserts commas: `1,250,000`. `{:,.2f}` does both. `{:05}` pads a number with zeros to 5 digits: `00042`.
        """)),
        dict(heading="The old % style", body=P("""
            Before `.format()`, Python used `%`: `"%s has %d points" % ("Ana", 9)`. `%s` is any value, `%d` an integer, `%.2f` a float. You'll meet it in older tutorials and in logging code; new code uses `.format()` or f-strings.
        """)),
    ],
    examples=[
        example("Filling placeholders", '''
            print("{} is {} years old".format("Ana", 12))
            print("{1}, {0}".format("Ada", "Lovelace"))
        ''', "Ana is 12 years old\nLovelace, Ada", [
            "Arguments fill the gaps in order; no str() needed.",
            "Numbers choose which argument goes where.",
        ]),
        example("Money", '''
            price = 3.5
            print("£{:.2f}".format(price))
            print("£{:,.2f}".format(1234567.891))
        ''', "£3.50\n£1,234,567.89", [
            "A float with one decimal.",
            "Always two decimal places.",
            "Commas and two decimals together.",
        ]),
        example("Columns", '''
            print("{:<8}{:>6}".format("Item", "Price"))
            print("{:<8}{:>6.2f}".format("Tea", 2.5))
            print("{:<8}{:>6.2f}".format("Cake", 12))
        ''', "Item     Price\nTea       2.50\nCake     12.00", [
            "8 characters left-aligned, then 6 right-aligned.",
            "The price is right-aligned with 2 decimals.",
            "An int works with .2f too.",
        ]),
        example("Fill, centre and percent", '''
            print("{:=^20}".format(" MENU "))
            print("{:.0%} done".format(0.75))
            print("{:03}".format(7))
        ''', "======= MENU =======\n75% done\n007", [
            "Centre in 20 characters, filling with =.",
            "A fraction as a whole percentage.",
            "Pad with zeros to 3 digits.",
        ]),
        example("Named fields and the old style", '''
            card = "{name} ({age})".format(name="Bo", age=9)
            print(card)
            print("%s has %d points" % ("Bo", 12))
        ''', "Bo (9)\nBo has 12 points", [
            "Names make the template self-explaining.",
            "Print the filled template.",
            "The older % style does the same job.",
        ]),
    ],
    applications=[
        dict(title="Receipts and invoices", body="Aligned columns and two-decimal prices."),
        dict(title="Reports", body="Thousands separators and percentages for figures."),
        dict(title="Templates", body="Emails and messages stored as templates with named fields."),
        dict(title="IDs", body="Zero-padded numbers like order `00042`."),
    ],
    comparison=dict(
        title="Three ways to build the same line",
        intro="All print `Ana has £3.50`.",
        columns=["Style", "Code", "Notes"],
        rows=[
            ["Concatenation", "`name + \" has £\" + str(...)`", "Messy, can't fix decimals easily"],
            ["`.format()`", "`\"{} has £{:.2f}\".format(name, m)`", "Clear template"],
            ["`%`", "`\"%s has £%.2f\" % (name, m)`", "Old style"],
            ["f-string", "`f\"{name} has £{m:.2f}\"`", "Next lesson: shortest"],
        ],
    ),
    mistakes=[
        mistake("Rounding instead of formatting money", '''
            print("£" + str(round(3.5, 2)))   # £3.5
        ''', '''
            print("£{:.2f}".format(3.5))      # £3.50
        ''', "`round()` drops trailing zeros; `:.2f` always shows two."),
        mistake("Too few arguments", '''
            print("{} and {}".format("a"))
        ''', '''
            print("{} and {}".format("a", "b"))
        ''', "Each `{}` needs a value: IndexError."),
        mistake("A float spec on text", '''
            print("{:.2f}".format("3.5"))
        ''', '''
            print("{:.2f}".format(float("3.5")))
        ''', "`f` needs a number: ValueError."),
        mistake("Forgetting the colon", '''
            print("{.2f}".format(3.14159))
        ''', '''
            print("{:.2f}".format(3.14159))
        ''', "The spec must come after a colon."),
    ],
    best=[
        "Use `:.2f` for money, not `round()`.",
        "Use named fields in long templates.",
        "Line up columns with widths, not by counting spaces.",
        "Prefer `.format()` or f-strings over `+` and `str()`.",
        "Read `%` style, but don't write it in new code.",
    ],
    summary=[
        "`.format()` fills `{}` placeholders with values of any type.",
        "Fields can be positional, numbered or named.",
        "Specs after `:` control decimals, width, alignment, fill and commas.",
        "`{{` and `}}` are literal braces.",
        "`%` formatting is the older style.",
    ],
    quiz=[
        output('''
            print("{:.2f}".format(2.5))
        ''', ["2.50", "2.5", "3"], 0, ".2f always shows two decimal places.",
            whys={1: "The spec adds the trailing zero.", 2: ".2f doesn't round to a whole number."}, topic="Decimal places"),
        output('''
            print("{1}{0}{1}".format("a", "b"))
        ''', ["bab", "aba", "abb"], 0, "Field 1 is \"b\", field 0 is \"a\".",
            whys={1: "Numbers pick the argument, not the order.", 2: "Field 1 appears first and last."}, topic="Placeholders"),
        output('''
            print("{:,}".format(1000000))
        ''', ["1,000,000", "1000000", "1.000.000"], 0, "The comma spec groups thousands.",
            whys={1: "The , adds separators.", 2: "Python uses commas here."}, topic="Thousands and zeros"),
        output('''
            print("[{:>5}]".format("ab"))
        ''', ["[   ab]", "[ab   ]", "[ ab  ]"], 0, "> right-aligns in 5 characters.",
            whys={1: "That's <.", 2: "That's ^."}, topic="Width and alignment"),
        choice("Which shows `0.25` as `25%`?", ['"{:.0%}".format(0.25)', '"{:.2f}".format(0.25)', '"{:%}".format(25)', '"{}%".format(0.25)'], 0,
               "The % type multiplies by 100 and adds the sign.",
               whys={1: "That gives 0.25.", 2: "That gives 2500.000000%.", 3: "That gives 0.25%."}, topic="Decimal places"),
        error('''
            name = "Ana"
            print("{} is {}".format(name))
        ''', 1, "Two placeholders, one value.", raises="IndexError", topic="Placeholders"),
        blanks("Complete the code so it prints `£4.00`.", '''
            print("£{___}".format(4))
        ''', [":.2f", ".2f", ":2", ":,"], [":.2f"], "Colon, then .2f.", expect="£4.00", topic="Decimal places"),
        match([["{:<6}", "Left-align in 6"], ["{:>6}", "Right-align in 6"], ["{:^6}", "Centre in 6"], ["{:06}", "Pad with zeros to 6"]],
              prompt="Match each spec to what it does.", topic="Width and alignment"),
        arrange("Arrange the lines so the program prints `Tea: £2.50`.", ['item = "Tea"', "price = 2.5", 'print("{}: £{:.2f}".format(item, price))'],
                "Set the values, then format them.", expect="Tea: £2.50", topic="Placeholders"),
        write("Print `3.14159` rounded to 3 decimal places with `.format()`.", "3.142", '''
            print("{:.3f}".format(3.14159))
        ''', 'print("{:.3f}".format(3.14159))', topic="Decimal places"),
    ],
    tasks=[
        task("easy", "Fill the gaps", "With `name = \"Ana\"` and `age = 12`, print using `.format()`:\n\n```\nAna is 12 years old.\n```",
             requirements=["Use `.format()`."], constraints=FMT, starter='name = "Ana"\nage = 12\n',
             solution='name = "Ana"\nage = 12\nprint("{} is {} years old.".format(name, age))', out="Ana is 12 years old.", tests=[T("uses format", "_calls('format') >= 1", True, hidden=True), T("no f-string", NO_F, True, hidden=True)], hints=["Two {} placeholders.", ".format(name, age)"]),
        task("easy", "Two decimals", "With `price = 4.5`, print it as money:\n\n```\nPrice: £4.50\n```",
             requirements=["Use `:.2f`."], constraints=FMT, starter="price = 4.5\n",
             solution='price = 4.5\nprint("Price: £{:.2f}".format(price))', out="Price: £4.50", tests=[T("no f-string", NO_F, True, hidden=True)], hints=["{:.2f}", "Put £ before the braces."]),
        task("easy", "Big number", "With `population = 8100000000`, print it with commas:\n\n```\nWorld: 8,100,000,000\n```",
             requirements=["Use `:,`."], constraints=FMT, starter="population = 8100000000\n",
             solution='population = 8100000000\nprint("World: {:,}".format(population))', out="World: 8,100,000,000", tests=[T("no f-string", NO_F, True, hidden=True)], hints=["{:,}", "No str() needed."]),
        task("easy", "Banner", "Print `GAME OVER` centred in 21 characters filled with `*`:\n\n```\n******GAME OVER******\n```",
             requirements=["Use a fill and `^`."], constraints=FMT, starter="",
             solution='print("{:*^21}".format("GAME OVER"))', out="******GAME OVER******", tests=[T("no f-string", NO_F, True, hidden=True)], hints=["{:*^21}", "Fill, align, width."]),
        task("easy", "Order number", "With `order = 42`, print it padded with zeros to 6 digits:\n\n```\nOrder #000042\n```",
             requirements=["Use a zero-padded spec."], constraints=FMT, starter="order = 42\n",
             solution='order = 42\nprint("Order #{:06}".format(order))', out="Order #000042", tests=[T("no f-string", NO_F, True, hidden=True)], hints=["{:06}", "0 then the width."]),
        task("intermediate", "Bill share", "Ask for a bill and the number of people, and print each share with 2 decimals:\n\n```\nBill: 47.5\nPeople: 4\nEach pays £11.88\n```",
             requirements=["Use `.format()` with `:.2f`."], constraints=FMT + INP, starter="", stdin="47.5\n4\n",
             solution='bill = float(input("Bill: "))\npeople = int(input("People: "))\nprint("Each pays £{:.2f}".format(bill / people))', out="Bill: 47.5\nPeople: 4\nEach pays £11.88", sample_lines=2,
             tests=[T("works for 30 and 3", "run_program('30\\n3\\n')", "Bill: 30\nPeople: 3\nEach pays £10.00", hidden=True), T("no f-string", NO_F, True, hidden=True)], hints=["bill / people", "{:.2f}"]),
        task("intermediate", "Test score", "Ask for marks and the total, and print the percentage with one decimal using the `%` spec type:\n\n```\nMarks: 37\nOut of: 40\nScore: 92.5%\n```",
             requirements=["Use `:.1%`."], constraints=FMT + INP, starter="", stdin="37\n40\n",
             solution='marks = int(input("Marks: "))\ntotal = int(input("Out of: "))\nprint("Score: {:.1%}".format(marks / total))', out="Marks: 37\nOut of: 40\nScore: 92.5%", sample_lines=2,
             tests=[T("works for 1 of 3", "run_program('1\\n3\\n')", "Marks: 1\nOut of: 3\nScore: 33.3%", hidden=True), T("no f-string", NO_F, True, hidden=True)], hints=["marks / total is a fraction.", "{:.1%}"]),
        task("intermediate", "Name card", "Ask for a first and last name and print `Last, First` and `First Last` using numbered placeholders in one template each:\n\n```\nFirst: Ada\nLast: Lovelace\nLovelace, Ada\nAda Lovelace\n```",
             requirements=["Use `{0}` and `{1}`; pass the names in the same order both times."], constraints=FMT + INP, starter="", stdin="Ada\nLovelace\n",
             solution='first = input("First: ")\nlast = input("Last: ")\nprint("{1}, {0}".format(first, last))\nprint("{0} {1}".format(first, last))', out="First: Ada\nLast: Lovelace\nLovelace, Ada\nAda Lovelace", sample_lines=2,
             tests=[T("works for Alan Turing", "run_program('Alan\\nTuring\\n')", "First: Alan\nLast: Turing\nTuring, Alan\nAlan Turing", hidden=True), T("numbered", "'{1}' in _SOURCE", True, hidden=True)], hints=["{1}, {0}", ".format(first, last)"]),
        task("intermediate", "Price line", "Ask for an item and a price, and print a 20-character line: the item left-aligned in 12, the price right-aligned in 8 with 2 decimals:\n\n```\nItem: Coffee\nPrice: 3.2\nCoffee          3.20\n```",
             requirements=["Use widths and alignment."], constraints=FMT + INP, starter="", stdin="Coffee\n3.2\n",
             solution='item = input("Item: ")\nprice = float(input("Price: "))\nprint("{:<12}{:>8.2f}".format(item, price))', out="Item: Coffee\nPrice: 3.2\nCoffee          3.20", sample_lines=2,
             tests=[T("works for a big price", "run_program('Bike\\n249.99\\n')", "Item: Bike\nPrice: 249.99\nBike          249.99", hidden=True), T("no f-string", NO_F, True, hidden=True)], hints=["{:<12}", "{:>8.2f}"]),
        task("intermediate", "Old style", "Read this older code style and write the same output with `%`: ask for a name and a score, and print:\n\n```\nName: Bo\nScore: 7\nBo scored 7 points\n```",
             requirements=["Use `%s` and `%d`."], constraints=FMT + INP, starter="", stdin="Bo\n7\n",
             solution='name = input("Name: ")\nscore = int(input("Score: "))\nprint("%s scored %d points" % (name, score))', out="Name: Bo\nScore: 7\nBo scored 7 points", sample_lines=2,
             tests=[T("works for Ana", "run_program('Ana\\n12\\n')", "Name: Ana\nScore: 12\nAna scored 12 points", hidden=True), T("uses %", "'%s' in _SOURCE and '%d' in _SOURCE", True, hidden=True)], hints=["\"%s scored %d points\" % (...)", "A tuple of two values."]),
        task("advanced", "Receipt", "Ask for three item prices and print a receipt, each line 20 characters wide (label left in 12, money right in 8 with 2 decimals), with a dashed line before the total:\n\n```\nItem 1: 2.5\nItem 2: 10\nItem 3: 0.99\nItem 1          2.50\nItem 2         10.00\nItem 3          0.99\n--------------------\nTotal          13.49\n```",
             requirements=["One template for every money line."], constraints=FMT + INP, starter="", stdin="2.5\n10\n0.99\n",
             solution='a = float(input("Item 1: "))\nb = float(input("Item 2: "))\nc = float(input("Item 3: "))\nLINE = "{:<12}{:>8.2f}"\nprint(LINE.format("Item 1", a))\nprint(LINE.format("Item 2", b))\nprint(LINE.format("Item 3", c))\nprint("-" * 20)\nprint(LINE.format("Total", a + b + c))',
             out="Item 1: 2.5\nItem 2: 10\nItem 3: 0.99\nItem 1          2.50\nItem 2         10.00\nItem 3          0.99\n--------------------\nTotal          13.49", sample_lines=2,
             tests=[T("works for whole prices", "run_program('1\\n2\\n3\\n')", "Item 1: 1\nItem 2: 2\nItem 3: 3\nItem 1          1.00\nItem 2          2.00\nItem 3          3.00\n--------------------\nTotal           6.00", hidden=True), T("no f-string", NO_F, True, hidden=True)],
             hints=["Store the template in a variable.", "LINE.format(label, amount)"]),
        task("advanced", "Template with braces", "Print a JSON-like line using `.format()` with named fields. Literal braces must be doubled:\n\n```\nName: Ana\nAge: 12\n{\"name\": \"Ana\", \"age\": 12}\n```",
             requirements=["Use `{{`, `}}` and named fields."], constraints=FMT + INP, starter="", stdin="Ana\n12\n",
             solution='name = input("Name: ")\nage = int(input("Age: "))\nprint(\'{{"name": "{n}", "age": {a}}}\'.format(n=name, a=age))', out='Name: Ana\nAge: 12\n{"name": "Ana", "age": 12}', sample_lines=2,
             tests=[T("works for Bo", "run_program('Bo\\n9\\n')", 'Name: Bo\nAge: 9\n{"name": "Bo", "age": 9}', hidden=True), T("no f-string", NO_F, True, hidden=True)],
             hints=["{{ prints {.", "Use single quotes around the template."]),
        task("advanced", "Progress bar", "Ask for a percentage (0-100) and draw a 20-character bar: `#` for each 5%, `.` for the rest, and the percentage right-aligned in 4 characters:\n\n```\nPercent: 45\n[#########...........]  45%\n```",
             requirements=["Use `*` and a width spec."], constraints=FMT + INP, starter="", stdin="45\n",
             solution='p = int(input("Percent: "))\nfilled = p // 5\nprint("[{}{}] {:>4}".format("#" * filled, "." * (20 - filled), str(p) + "%"))', out="Percent: 45\n[#########...........]  45%",
             tests=[T("works for 100", "run_program('100\\n')", "Percent: 100\n[####################] 100%", hidden=True), T("works for 0", "run_program('0\\n')", "Percent: 0\n[....................]   0%", hidden=True), T("no f-string", NO_F, True, hidden=True)],
             hints=["p // 5 hashes.", "{:>4} on the text \"45%\"."]),
        task("debugging", "Fix: missing colon", "This crashes. Fix it:\n\n```\nPi is about 3.14\n```",
             requirements=["Keep `.format()`."], constraints=FMT, starter='print("Pi is about {.2f}".format(3.14159))\n',
             solution='print("Pi is about {:.2f}".format(3.14159))', out="Pi is about 3.14", hints=["The spec needs a colon.", "{:.2f}"]),
        task("debugging", "Fix: text with a number spec", "This raises `ValueError`. Fix it so it works for typed input:\n\n```\nCost: 2.5\nCost: £2.50\n```",
             requirements=["Keep `:.2f`."], constraints=FMT + INP, starter='cost = input("Cost: ")\nprint("Cost: £{:.2f}".format(cost))\n', stdin="2.5\n",
             solution='cost = float(input("Cost: "))\nprint("Cost: £{:.2f}".format(cost))', out="Cost: 2.5\nCost: £2.50",
             tests=[T("works for 10", "run_program('10\\n')", "Cost: 10\nCost: £10.00", hidden=True)], hints=["input() gives text.", "float(input(...))"]),
        task("real-world", "Savings report", "Ask for monthly savings and print a small report with commas and 2 decimals for 1 month, 1 year and 10 years (no interest):\n\n```\nMonthly savings: 1250\nMonth:    £1,250.00\nYear:     £15,000.00\n10 years: £150,000.00\n```",
             requirements=["Use `:,.2f` and widths so the first two lines line up as shown (`{:<9}` for labels)."], constraints=FMT + INP, starter="", stdin="1250\n",
             solution='m = float(input("Monthly savings: "))\nprint("{:<9} £{:,.2f}".format("Month:", m))\nprint("{:<9} £{:,.2f}".format("Year:", m * 12))\nprint("{:<9} £{:,.2f}".format("10 years:", m * 120))',
             out="Monthly savings: 1250\nMonth:    £1,250.00\nYear:     £15,000.00\n10 years: £150,000.00",
             tests=[T("works for 20.5", "run_program('20.5\\n')", "Monthly savings: 20.5\nMonth:    £20.50\nYear:     £246.00\n10 years: £2,460.00", hidden=True), T("no f-string", NO_F, True, hidden=True)],
             hints=["{:<9} pads the label.", "{:,.2f}"]),
    ],
    challenge=challenge("Intermediate", "Unit converter table",
        "Ask for a distance in km and print it in metres, miles and feet: label left-aligned in 8, value right-aligned in 12 with commas and 2 decimals. 1 km = 1000 m = 0.621371 miles = 3280.84 feet:\n\n```\nKilometres: 5\nMetres      5,000.00\nMiles           3.11\nFeet       16,404.20\n```",
        requirements=["One template."], constraints=FMT + INP, starter="", stdin="5\n",
        solution='km = float(input("Kilometres: "))\nROW = "{:<8}{:>12,.2f}"\nprint(ROW.format("Metres", km * 1000))\nprint(ROW.format("Miles", km * 0.621371))\nprint(ROW.format("Feet", km * 3280.84))',
        out="Kilometres: 5\nMetres      5,000.00\nMiles           3.11\nFeet       16,404.20",
        tests=[T("works for 42.195", "run_program('42.195\\n')", "Kilometres: 42.195\nMetres     42,195.00\nMiles          26.22\nFeet      138,435.04", hidden=True), T("no f-string", NO_F, True, hidden=True)],
        hints=["{:>12,.2f}", "Store the template once."]),
)

L6 = lesson(
    title="f-strings",
    minutes=45,
    objectives=[
        "Write f-strings that put variables and expressions straight into text.",
        "Use format specs inside f-strings.",
        "Use `{x=}` to print a variable's name and value while debugging.",
        "Mix quotes correctly inside f-strings.",
        "Choose f-strings for new code, and know when `.format()` is still useful.",
    ],
    intro=P("""
        An **f-string** is a string with an `f` in front. Anything in `{curly braces}` inside it is run as Python and its value is inserted. It's `.format()` without the `.format()`: shorter, and the values sit right where they appear.

        f-strings arrived in Python 3.6 and are now the usual way to build text. Every format spec from the last lesson works inside them.
    """),
    definition=P("""
        An **f-string** (formatted string literal) starts with `f` or `F` before the quote. Each `{expression}` is evaluated and replaced by its value:

        ```
        name = "Ana"
        print(f"Hello, {name}!")          # Hello, Ana!
        print(f"{2 + 3 = }")              # 2 + 3 = 5
        print(f"£{4.5:.2f}")              # £4.50
        ```

        Format specs come after a colon; `=` shows the expression text too.
    """),
    why=P("""
        - **Readable**: the values are written where they appear.
        - **Short**: no `str()`, no `+`, no `.format()` at the end.
        - **Powerful**: any expression works, from `{a + b}` to `{name.upper()}`.
        - **Debugging**: `{x=}` prints `x=...` in one step.
    """),
    how=P("""
        Python evaluates each `{...}` **when the line runs**, using the current variables, then formats the result with `format(value, spec)`. So an f-string is built fresh every time; it can't be stored as a template to fill later (use `.format()` for that).

        Inside the braces you can call functions and methods, do arithmetic and index: `f"{name[0]}. {surname.upper()}"`.

        Quotes inside the braces must differ from the outer ones in Python before 3.12: `f"{d['key']}"`. Literal braces are doubled, as with `.format()`: `f"{{x}}"` prints `{x}`.

        After the expression: `!r` shows the `repr()` (with quotes for strings), `=` shows the expression's text, and `:spec` formats it. `f"{price=:.2f}"` gives `price=3.50`.
    """),
    syntax=dict(
        code=D('''
            name, age, price = "Ana", 12, 3.5
            f"{name} is {age}"            # "Ana is 12"
            f"{age + 1} next year"        # "13 next year"
            f"{name.upper()}"             # "ANA"
            f"£{price:.2f}"               # "£3.50"
            f"{name:>6}|"                 # "   Ana|"
            f"{age=}"                     # "age=12"
            f"{name!r}"                   # "'Ana'"
            f"{{braces}}"                 # "{braces}"
        '''),
        notes=[
            "Put `f` before the opening quote.",
            "Any expression can go in the braces.",
            "Specs work just as in `.format()`.",
            "`=` shows the expression and its value.",
        ],
    ),
    explanation=[
        dict(heading="Variables and expressions", body=P("""
            ```
            w, h = 4, 3
            print(f"Area: {w * h}")              # Area: 12
            print(f"Even: {w % 2 == 0}")         # Even: True
            print(f"Initial: {'Ana'[0]}")        # Initial: A
            ```

            Keep expressions short; if one gets long, compute it on the line before.
        """)),
        dict(heading="Format specs", body=P("""
            Everything from the last lesson works after a colon:

            | f-string | Result |
            |---|---|
            | `f"{3.14159:.2f}"` | `3.14` |
            | `f"{1234567:,}"` | `1,234,567` |
            | `f"{'hi':^6}"` | `  hi  ` |
            | `f"{0.5:.0%}"` | `50%` |
            | `f"{7:03}"` | `007` |

            The width can itself come from a variable: `f"{text:>{width}}"`.
        """)),
        dict(heading="Debugging with =", body=P("""
            `f"{x=}"` prints the expression, an equals sign and the value: `x=5`. It also works with expressions and specs: `f"{total / n = :.1f}"` gives `total / n = 2.5`. It's a quick way to check values while finding bugs.
        """)),
        dict(heading="Quotes and braces", body=P("""
            Use different quotes inside and outside: `f"{name.replace('a', 'o')}"`. Double braces for literal ones: `f"{{{x}}}"` prints `{5}` when x is 5.
        """)),
        dict(heading="f-strings or format()?", body=P("""
            Use f-strings for everyday printing. Use `.format()` when the template is created **before** the values exist, for example a template stored in a constant and filled many times.
        """)),
    ],
    examples=[
        example("Hello, f-string", '''
            name = "Ana"
            age = 12
            print(f"{name} is {age}; next year {age + 1}.")
        ''', "Ana is 12; next year 13.", [
            "A string variable.",
            "An int: no str() needed.",
            "Variables and an expression go straight in.",
        ]),
        example("Methods inside", '''
            first, last = "ada", "lovelace"
            print(f"{first.title()} {last.upper()}")
            print(f"Initials: {first[0]}{last[0]}".upper())
        ''', "Ada LOVELACE\nINITIALS: AL", [
            "Two names in one line.",
            "Method calls inside the braces.",
            ".upper() on the whole finished string.",
        ]),
        example("Specs", '''
            price = 1234.5
            print(f"£{price:,.2f}")
            print(f"[{'mid':*^9}]")
            print(f"{0.875:.1%}")
        ''', "£1,234.50\n[***mid***]\n87.5%", [
            "A price.",
            "Commas and 2 decimals.",
            "Centre with a fill.",
            "A percentage with one decimal.",
        ]),
        example("Debugging with =", '''
            total = 17
            count = 4
            print(f"{total=}, {count=}")
            print(f"{total / count = :.2f}")
        ''', "total=17, count=4\ntotal / count = 4.25", [
            "Two values to check.",
            "",
            "Each shows its name and value.",
            "Expressions and specs work too.",
        ]),
        example("Width from a variable", '''
            width = int(input("Width: "))
            print(f"|{'Python':^{width}}|")
        ''', "Width: 10\n|  Python  |", [
            "Read a width.",
            "Nested braces put the width into the spec.",
        ], stdin="10\n"),
    ],
    applications=[
        dict(title="Everyday output", body="Messages, labels and results in almost every modern Python program."),
        dict(title="Logging and debugging", body="`print(f\"{x=}\")` shows what a variable holds."),
        dict(title="Reports and receipts", body="Specs line up figures without extra code."),
        dict(title="Building file names", body="`f\"report_{year}_{month:02}.csv\"`."),
    ],
    comparison=dict(
        title="Concatenation, format() and f-strings",
        intro="The same output three ways.",
        columns=["Feature", "`+` and `str()`", "`.format()`", "f-string"],
        rows=[
            ["Code", "`\"Hi \" + n + \"!\"`", "`\"Hi {}!\".format(n)`", "`f\"Hi {n}!\"`"],
            ["Numbers", "Need `str()`", "Automatic", "Automatic"],
            ["Specs", "No", "Yes", "Yes"],
            ["Template before values", "No", "Yes", "No"],
            ["Debug `=`", "No", "No", "Yes"],
        ],
    ),
    mistakes=[
        mistake("Forgetting the f", '''
            print("Hello, {name}")   # Hello, {name}
        ''', '''
            print(f"Hello, {name}")
        ''', "Without `f`, the braces are just text."),
        mistake("Same quotes inside and out", '''
            print(f"{"Ana".upper()}")   # error before Python 3.12
        ''', '''
            print(f"{'Ana'.upper()}")
        ''', "Use the other kind of quote inside the braces."),
        mistake("Using a variable before it exists", '''
            msg = f"Total: {total}"
            total = 10
        ''', '''
            total = 10
            msg = f"Total: {total}"
        ''', "f-strings are evaluated immediately: NameError."),
        mistake("A spec without a colon", '''
            print(f"{price.2f}")
        ''', '''
            print(f"{price:.2f}")
        ''', "The colon separates the value from its spec."),
    ],
    best=[
        "Use f-strings for new code.",
        "Keep expressions in braces short and simple.",
        "Use `:.2f` for money and `:,` for big numbers.",
        "Use `{x=}` while debugging, then remove it.",
        "Use `.format()` for templates made before the values.",
    ],
    summary=[
        "`f\"...{expr}...\"` inserts the value of any expression.",
        "Format specs follow a colon, as in `.format()`.",
        "`{x=}` shows the expression and its value.",
        "Use different quotes inside the braces; double braces for literal ones.",
        "f-strings are evaluated when the line runs.",
    ],
    quiz=[
        output('''
            x = 4
            print(f"{x} squared is {x ** 2}")
        ''', ["4 squared is 16", "x squared is x ** 2", "{x} squared is {x ** 2}"], 0, "The expressions are evaluated.",
            whys={1: "The braces hold code, not text.", 2: "The f makes the braces work."}, topic="Variables and expressions"),
        output('''
            x = 4
            print("{x}")
        ''', ["{x}", "4", "An error"], 0, "No f, so the braces are plain text.",
            whys={1: "Without f nothing is replaced.", 2: "It's a normal string."}, topic="Variables and expressions"),
        output('''
            n = 7
            print(f"{n:03}")
        ''', ["007", "7", "700"], 0, "Zero-padded to 3 digits.",
            whys={1: "The spec pads it.", 2: "Padding goes on the left."}, topic="Format specs"),
        output('''
            score = 9
            print(f"{score=}")
        ''', ["score=9", "9", "score = 9"], 0, "= shows the name and value with no spaces added.",
            whys={1: "= adds the expression's text.", 2: "Spaces only appear if you write them in the braces."}, topic="Debugging with ="),
        choice("Why use `.format()` instead of an f-string?", ["The template is written before the values exist", "It's faster to type", "f-strings can't show decimals", "f-strings only work with strings"], 0,
               "f-strings run immediately, so they need the values already.",
               whys={1: "f-strings are shorter.", 2: "f-strings support every spec.", 3: "f-strings work with any value."}, topic="f-strings or format()?"),
        error('''
            msg = f"Hi {name}"
            name = "Ana"
            print(msg)
        ''', 0, "name doesn't exist yet when the f-string runs.", raises="NameError", topic="f-strings or format()?"),
        blanks("Complete the code so it prints `£2.50`.", '''
            price = 2.5
            print(f"£{price___}")
        ''', [":.2f", ".2f", ":2", "=.2f"], [":.2f"], "A colon, then .2f.", expect="£2.50", topic="Format specs"),
        match([['f"{x}"', "The value of x"], ['f"{x=}"', "x= and the value"], ['f"{{x}}"', "The text {x}"], ['"{x}"', "The text {x}, no f"]],
              prompt="Match each string to what it prints.", topic="Quotes and braces"),
        arrange("Arrange the lines so the program prints `Area: 12`.", ["w = 4", "h = 3", 'print(f"Area: {w * h}")'],
                "Set both sides, then print the product.", expect="Area: 12", topic="Variables and expressions"),
        write("With `name = \"Bo\"`, print `Hi, Bo!` using an f-string.", "Hi, Bo!", '''
            name = "Bo"
            print(f"Hi, {name}!")
        ''', 'name = "Bo"\nprint(f"Hi, {name}!")', topic="Variables and expressions"),
    ],
    tasks=[
        task("easy", "Introduce yourself", "With `name = \"Kai\"` and `age = 11`, print with an f-string:\n\n```\nI'm Kai and I'm 11.\n```",
             requirements=["Use an f-string."], constraints=FST, starter='name = "Kai"\nage = 11\n',
             solution='name = "Kai"\nage = 11\nprint(f"I\'m {name} and I\'m {age}.")', out="I'm Kai and I'm 11.", tests=[T("uses an f-string", USES_F, True, hidden=True)], hints=["f\"...{name}...\"", "Double quotes outside for the apostrophe."]),
        task("easy", "Rectangle", "With `w = 7` and `h = 4`, print the area and perimeter with expressions inside the f-string:\n\n```\nArea: 28, perimeter: 22\n```",
             requirements=["Calculate inside the braces."], constraints=FST, starter="w = 7\nh = 4\n",
             solution='w = 7\nh = 4\nprint(f"Area: {w * h}, perimeter: {2 * (w + h)}")', out="Area: 28, perimeter: 22", tests=[T("uses an f-string", USES_F, True, hidden=True)], hints=["{w * h}", "{2 * (w + h)}"]),
        task("easy", "Money", "With `price = 19.9` and `qty = 3`, print the total with 2 decimals:\n\n```\nTotal: £59.70\n```",
             requirements=["Use `:.2f` in an f-string."], constraints=FST, starter="price = 19.9\nqty = 3\n",
             solution='price = 19.9\nqty = 3\nprint(f"Total: £{price * qty:.2f}")', out="Total: £59.70", tests=[T("uses an f-string", USES_F, True, hidden=True)], hints=["{price * qty:.2f}", "The spec goes after the expression."]),
        task("easy", "Debug print", "With `x = 12` and `y = 5`, print both and their remainder with the `=` feature:\n\n```\nx=12 y=5\nx % y=2\n```",
             requirements=["Use `{...=}`."], constraints=FST, starter="x = 12\ny = 5\n",
             solution='x = 12\ny = 5\nprint(f"{x=} {y=}")\nprint(f"{x % y=}")', out="x=12 y=5\nx % y=2", hints=["{x=}", "{x % y=}"]),
        task("easy", "Shout", "With `word = \"hello\"`, print it in capitals with its length using methods inside the braces:\n\n```\nHELLO has 5 letters\n```",
             requirements=["Call `.upper()` and `len()` inside the braces."], constraints=FST, starter='word = "hello"\n',
             solution='word = "hello"\nprint(f"{word.upper()} has {len(word)} letters")', out="HELLO has 5 letters", tests=[T("uses an f-string", USES_F, True, hidden=True)], hints=["{word.upper()}", "{len(word)}"]),
        task("intermediate", "Birthday", "Ask for a name and an age, and print a message with the age next year:\n\n```\nName: Mia\nAge: 9\nHappy birthday, Mia! Next year you'll be 10.\n```",
             requirements=["Use an f-string."], constraints=FST + INP, starter="", stdin="Mia\n9\n",
             solution='name = input("Name: ")\nage = int(input("Age: "))\nprint(f"Happy birthday, {name}! Next year you\'ll be {age + 1}.")', out="Name: Mia\nAge: 9\nHappy birthday, Mia! Next year you'll be 10.", sample_lines=2,
             tests=[T("works for Tom", "run_program('Tom\\n40\\n')", "Name: Tom\nAge: 40\nHappy birthday, Tom! Next year you'll be 41.", hidden=True), T("uses an f-string", USES_F, True, hidden=True)], hints=["{age + 1}", "int() the age."]),
        task("intermediate", "Temperature", "Ask for degrees Celsius and print Fahrenheit with one decimal:\n\n```\nCelsius: 21.5\n21.5°C is 70.7°F\n```",
             requirements=["Use `:.1f`."], constraints=FST + INP, starter="", stdin="21.5\n",
             solution='c = float(input("Celsius: "))\nprint(f"{c}°C is {c * 9 / 5 + 32:.1f}°F")', out="Celsius: 21.5\n21.5°C is 70.7°F",
             tests=[T("works for 100", "run_program('100\\n')", "Celsius: 100\n100.0°C is 212.0°F", hidden=True), T("uses an f-string", USES_F, True, hidden=True)], hints=["c * 9 / 5 + 32", ":.1f"]),
        task("intermediate", "File name", "Ask for a year, month and report number, and print a file name with the month and report padded with zeros:\n\n```\nYear: 2026\nMonth: 3\nReport: 7\nreport_2026-03_007.csv\n```",
             requirements=["Use `:02` and `:03`."], constraints=FST + INP, starter="", stdin="2026\n3\n7\n",
             solution='year = int(input("Year: "))\nmonth = int(input("Month: "))\nnum = int(input("Report: "))\nprint(f"report_{year}-{month:02}_{num:03}.csv")', out="Year: 2026\nMonth: 3\nReport: 7\nreport_2026-03_007.csv", sample_lines=2,
             tests=[T("works for December", "run_program('2025\\n12\\n120\\n')", "Year: 2025\nMonth: 12\nReport: 120\nreport_2025-12_120.csv", hidden=True), T("uses an f-string", USES_F, True, hidden=True)], hints=["{month:02}", "int() first."]),
        task("intermediate", "Score card", "Ask for a name and marks out of 50, and print a card with the name centred in 20 `-` characters and the percentage with no decimals:\n\n```\nName: Ana\nMarks: 43\n--------Ana---------\nScore: 86%\n```",
             requirements=["Use `:-^20` and `:.0%`."], constraints=FST + INP, starter="", stdin="Ana\n43\n",
             solution='name = input("Name: ")\nmarks = int(input("Marks: "))\nprint(f"{name:-^20}")\nprint(f"Score: {marks / 50:.0%}")', out="Name: Ana\nMarks: 43\n--------Ana---------\nScore: 86%", sample_lines=2,
             tests=[T("works for Bo", "run_program('Bo\\n50\\n')", "Name: Bo\nMarks: 50\n---------Bo---------\nScore: 100%", hidden=True), T("uses an f-string", USES_F, True, hidden=True)], hints=["{name:-^20}", "{marks / 50:.0%}"]),
        task("intermediate", "Quoted value", "Ask for some text and print it with `!r`, so its quotes and any spaces show, plus its length:\n\n```\nText:  hi \nYou typed ' hi ' (4 characters)\n```",
             requirements=["Use `!r`."], constraints=FST + INP, starter="", stdin=" hi \n",
             solution='text = input("Text: ")\nprint(f"You typed {text!r} ({len(text)} characters)")', out="Text:  hi\nYou typed ' hi ' (4 characters)",
             tests=[T("works for abc", "run_program('abc\\n')", "Text: abc\nYou typed 'abc' (3 characters)", hidden=True)], hints=["{text!r}", "{len(text)}"]),
        task("advanced", "Box of any width", "Ask for a word and a width, and print it centred in a box of that inner width (assume the width is at least the word's length):\n\n```\nWord: Hi\nWidth: 8\n+--------+\n|   Hi   |\n+--------+\n```",
             requirements=["Use a nested width spec `{word:^{width}}`."], constraints=FST + INP, starter="", stdin="Hi\n8\n",
             solution='word = input("Word: ")\nwidth = int(input("Width: "))\nprint(f"+{\'-\' * width}+")\nprint(f"|{word:^{width}}|")\nprint(f"+{\'-\' * width}+")', out="Word: Hi\nWidth: 8\n+--------+\n|   Hi   |\n+--------+", sample_lines=2,
             tests=[T("works for Python 10", "run_program('Python\\n10\\n')", "Word: Python\nWidth: 10\n+----------+\n|  Python  |\n+----------+", hidden=True)], hints=["{word:^{width}}", "'-' * width inside the braces."]),
        task("advanced", "Loan summary", "Ask for an amount, a yearly interest rate in percent and a number of years. Print the simple interest total and the monthly payment (total / months), with commas and 2 decimals:\n\n```\nAmount: 12000\nRate (%): 5\nYears: 3\nTotal to pay: £13,800.00\nMonthly: £383.33\n```",
             requirements=["Simple interest: amount * rate / 100 * years."], constraints=FST + INP, starter="", stdin="12000\n5\n3\n",
             solution='amount = float(input("Amount: "))\nrate = float(input("Rate (%): "))\nyears = int(input("Years: "))\ntotal = amount + amount * rate / 100 * years\nprint(f"Total to pay: £{total:,.2f}")\nprint(f"Monthly: £{total / (years * 12):,.2f}")',
             out="Amount: 12000\nRate (%): 5\nYears: 3\nTotal to pay: £13,800.00\nMonthly: £383.33", sample_lines=2,
             tests=[T("works for 500 at 0%", "run_program('500\\n0\\n1\\n')", "Amount: 500\nRate (%): 0\nYears: 1\nTotal to pay: £500.00\nMonthly: £41.67", hidden=True), T("uses an f-string", USES_F, True, hidden=True)],
             hints=["total = amount + interest", "{total / (years * 12):,.2f}"]),
        task("advanced", "Template vs f-string", "Store `TEMPLATE = \"{item}: {qty} x £{price:.2f}\"` and fill it with `.format()` for two items typed by the user. Then print the grand total with an f-string:\n\n```\nItem 1: Pen\nPrice 1: 1.2\nItem 2: Pad\nPrice 2: 3\nPen: 2 x £1.20\nPad: 1 x £3.00\nTotal: £5.40\n```\n\nThe quantities are fixed: 2 of the first item and 1 of the second.",
             requirements=["Use both `.format()` and an f-string."], constraints=FST + INP, starter='TEMPLATE = "{item}: {qty} x £{price:.2f}"\n', stdin="Pen\n1.2\nPad\n3\n",
             solution='TEMPLATE = "{item}: {qty} x £{price:.2f}"\na = input("Item 1: ")\npa = float(input("Price 1: "))\nb = input("Item 2: ")\npb = float(input("Price 2: "))\nprint(TEMPLATE.format(item=a, qty=2, price=pa))\nprint(TEMPLATE.format(item=b, qty=1, price=pb))\nprint(f"Total: £{2 * pa + pb:.2f}")',
             out="Item 1: Pen\nPrice 1: 1.2\nItem 2: Pad\nPrice 2: 3\nPen: 2 x £1.20\nPad: 1 x £3.00\nTotal: £5.40", sample_lines=2,
             tests=[T("works for other items", "run_program('Mug\\n4.5\\nTea\\n2.25\\n')", "Item 1: Mug\nPrice 1: 4.5\nItem 2: Tea\nPrice 2: 2.25\nMug: 2 x £4.50\nTea: 1 x £2.25\nTotal: £11.25", hidden=True),
                    T("uses format", "_calls('format') >= 2", True, hidden=True), T("uses an f-string", USES_F, True, hidden=True)],
             hints=["TEMPLATE.format(item=a, qty=2, price=pa)", "f\"Total: £{...:.2f}\""]),
        task("debugging", "Fix: missing f", "This prints the braces instead of the values. Fix it:\n\n```\nAna has 3 cats\n```",
             requirements=["Keep the template."], constraints=FST, starter='name = "Ana"\ncats = 3\nprint("{name} has {cats} cats")\n',
             solution='name = "Ana"\ncats = 3\nprint(f"{name} has {cats} cats")', out="Ana has 3 cats", hints=["Add f before the quote.", "f\"...\""]),
        task("debugging", "Fix: too early", "This crashes with `NameError`. Fix it without changing the text:\n\n```\nTotal: 15\n```",
             requirements=["Keep both variables."], constraints=FST, starter='message = f"Total: {total}"\ntotal = 15\nprint(message)\n',
             solution='total = 15\nmessage = f"Total: {total}"\nprint(message)', out="Total: 15", hints=["f-strings run immediately.", "Set total first."]),
        task("real-world", "Fuel cost", "Ask for a trip distance in km, the car's fuel use in litres per 100 km and the price per litre. Print the litres needed (1 decimal) and the cost (2 decimals):\n\n```\nDistance (km): 340\nLitres per 100 km: 6.5\nPrice per litre: 1.48\nFuel needed: 22.1 litres\nCost: £32.71\n```",
             requirements=["Use f-strings with specs."], constraints=FST + INP, starter="", stdin="340\n6.5\n1.48\n",
             solution='km = float(input("Distance (km): "))\nuse = float(input("Litres per 100 km: "))\nprice = float(input("Price per litre: "))\nlitres = km * use / 100\nprint(f"Fuel needed: {litres:.1f} litres")\nprint(f"Cost: £{litres * price:.2f}")',
             out="Distance (km): 340\nLitres per 100 km: 6.5\nPrice per litre: 1.48\nFuel needed: 22.1 litres\nCost: £32.71", sample_lines=2,
             tests=[T("works for 100 km", "run_program('100\\n5\\n2\\n')", "Distance (km): 100\nLitres per 100 km: 5\nPrice per litre: 2\nFuel needed: 5.0 litres\nCost: £10.00", hidden=True), T("uses an f-string", USES_F, True, hidden=True)],
             hints=["litres = km * use / 100", "{litres * price:.2f}"]),
    ],
    challenge=challenge("Intermediate", "Time formatter",
        "Ask for a number of seconds and print it as `H:MM:SS`, as minutes with one decimal, and with the `=` debug feature for the hours:\n\n```\nSeconds: 3725\nTime: 1:02:05\nMinutes: 62.1\nh=1\n```",
        requirements=["Use `//`, `%` and zero-padded specs."], constraints=FST + INP, starter="", stdin="3725\n",
        solution='s = int(input("Seconds: "))\nh = s // 3600\nm = s % 3600 // 60\nsec = s % 60\nprint(f"Time: {h}:{m:02}:{sec:02}")\nprint(f"Minutes: {s / 60:.1f}")\nprint(f"{h=}")',
        out="Seconds: 3725\nTime: 1:02:05\nMinutes: 62.1\nh=1",
        tests=[T("works for 59", "run_program('59\\n')", "Seconds: 59\nTime: 0:00:59\nMinutes: 1.0\nh=0", hidden=True), T("works for a day", "run_program('86399\\n')", "Seconds: 86399\nTime: 23:59:59\nMinutes: 1440.0\nh=23", hidden=True)],
        hints=["m = s % 3600 // 60", "{m:02}"]),
)

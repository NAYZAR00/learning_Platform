"""Module 01, lessons 1-2: What is Python? and History of Python."""
from lib import *

PRINT_ONLY = ["Use only `print()`, text in quotes and numbers.", "Spelling, spaces, capital letters and punctuation must match exactly."]
PRINT_MATHS = ["Use only `print()`, text, numbers and the maths signs `+ - * /`.", "Let Python do the maths: don't type the answers yourself."]

L1 = lesson(
    title="What is Python?",
    minutes=35,
    objectives=[
        "Explain in your own words what a programming language is.",
        "Describe what Python is and what makes it popular.",
        "Know the difference between source code, a program and the Python interpreter.",
        "Use `print()` to show text and the results of simple sums.",
    ],
    intro=P("""
        Every app on your phone, every website and every AI chatbot started as text that a person typed: **code**. Code is a list of instructions for a computer, written in a language the computer can follow.

        Python is one of those languages, and today it is the most popular one in the world. In this course you will learn it from the very first line, all the way to the Python used by AI and machine learning engineers.

        In this lesson you will find out what Python actually is, what happens when Python "runs" your code, and you will write your first instructions.
    """),
    definition=P("""
        **Python** is a high-level, general-purpose programming language. You write instructions as plain text, and a program called the **Python interpreter** reads them and carries them out one by one.

        - **Programming language**: a set of words and rules for writing instructions a computer can follow.
        - **High-level**: it looks close to English and hides machine details such as memory addresses.
        - **General-purpose**: it is not built for one job. The same language builds websites, analyses data, automates boring tasks and trains AI models.
    """),
    why=P("""
        - **It is easy to read.** Python code often reads almost like English, so beginners can focus on solving problems instead of fighting symbols.
        - **It is used everywhere.** Google, NASA, Netflix, Instagram and Spotify all use Python.
        - **It is the language of AI.** Nearly every AI and machine learning tool (NumPy, pandas, scikit-learn, PyTorch, TensorFlow) is used from Python. That is why this course exists.
        - **It is free.** Anyone can download it, use it and share programs written in it.
        - **It has a huge community.** Millions of people write tutorials, answer questions and share ready-made code called libraries.
    """),
    how=P("""
        A computer's processor only understands very simple instructions written as numbers, called **machine code**. People find machine code almost impossible to write, so we write in a language like Python instead and let a program translate it.

        Python's translator is the **interpreter**. When you run a Python program:

        - You write **source code**: lines of Python saved as text (usually in a file ending in `.py`).
        - The interpreter reads your code **from top to bottom**.
        - It checks each line follows Python's rules (its **syntax**). If not, it stops and shows an error message.
        - It turns the code into simpler instructions and carries them out, one after another.
        - Anything your program shows appears as **output**, usually as text on the screen.

        Because the interpreter runs your code straight away, you can try an idea, see the result in a second, change one line and try again. This quick loop is one reason Python is so good for learning.
    """),
    syntax=dict(
        code=D('''
            print("some text")
            print(a sum)
        '''),
        notes=[
            "`print` is a built-in **function**: a named action Python already knows.",
            "The round brackets `( )` hold what you want to show.",
            "Text goes inside quotes, `\"like this\"` or `'like this'`, so Python knows it is text and not code.",
            "Numbers and sums need no quotes: Python works the sum out first, then shows the answer.",
            "Each `print()` shows its value on a new line.",
        ],
    ),
    explanation=[
        dict(heading="Code is a list of instructions", body=P("""
            A Python program is a list of instructions. Python carries them out in order, from the first line to the last. If you swap two lines, you change what the program does.
        """)),
        dict(heading="Showing output with print()", body=P("""
            To see anything from your program, you must ask Python to show it. `print()` does that. Whatever you put in the brackets is displayed, and the next `print()` starts on a new line.

            Text must be in quotes. `print("Hello")` shows the word Hello. Without quotes, `print(Hello)` makes Python look for something *named* Hello, which doesn't exist, so it stops with an error.
        """)),
        dict(heading="Python as a calculator", body=P("""
            Python can do maths. `print(7 + 5)` shows `12`. Python works out the sum first and then prints the answer.

            The maths signs are `+` (add), `-` (subtract), `*` (multiply) and `/` (divide). Dividing with `/` always gives a number with a decimal point, so `print(10 / 2)` shows `5.0`.
        """)),
        dict(heading="Text and numbers together", body=P("""
            You can give `print()` several things separated by commas. Python shows them on one line with a space between them:

            ```
            print("Days in a year:", 365)
            ```

            shows `Days in a year: 365`.
        """)),
        dict(heading="Interpreted, high-level, general-purpose", body=P("""
            These three words describe Python's personality. **Interpreted** means a program (the interpreter) runs your code directly, line by line, without a separate build step. **High-level** means you think about your problem, not about the computer's memory. **General-purpose** means Python is useful for almost any kind of software.
        """)),
    ],
    examples=[
        example("Your first instruction", '''
            print("Hello, World!")
        ''', "Hello, World!", [
            "`print` shows a value. The text `Hello, World!` is in quotes, so Python shows it exactly as written.",
        ], note="Programmers have started with \"Hello, World!\" for over 50 years. It proves your setup works."),
        example("Python as a calculator", '''
            print(7 + 5)
            print(10 * 3)
            print(100 / 4)
            print(9 - 12)
        ''', "12\n30\n25.0\n-3", [
            "Adds 7 and 5, then prints the answer, 12.",
            "`*` means multiply: 10 times 3 is 30.",
            "`/` means divide. Division always gives a decimal number, so the answer shows as 25.0.",
            "Subtraction can go below zero: 9 minus 12 is -3.",
        ]),
        example("Text or maths? Quotes decide", '''
            print("7 + 5")
            print(7 + 5)
        ''', "7 + 5\n12", [
            "With quotes, `7 + 5` is just text, so Python shows the characters exactly as typed.",
            "Without quotes it is a sum, so Python works it out and shows 12.",
        ]),
        example("Labels make output clear", '''
            print("Hours in a day:", 24)
            print("Hours in a week:", 7 * 24)
            print("Minutes in a day:", 24 * 60)
        ''', "Hours in a day: 24\nHours in a week: 168\nMinutes in a day: 1440", [
            "Two values separated by a comma: the label text and the number 24. Python puts a space between them.",
            "Python calculates 7 * 24 = 168 before printing it after the label.",
            "24 * 60 = 1440, the minutes in one day.",
        ]),
        example("A tiny program, top to bottom", '''
            print("Welcome to Python Academy")
            print("Lesson 1: What is Python?")
            print()
            print("Python reads your code from top to bottom.")
            print("This line runs last.")
        ''', "Welcome to Python Academy\nLesson 1: What is Python?\n\nPython reads your code from top to bottom.\nThis line runs last.", [
            "The first instruction: shows the welcome line.",
            "The second instruction runs next and shows the lesson title.",
            "An empty `print()` shows an empty line, which makes output easier to read.",
            "Python keeps going, line after line.",
            "The last line of code produces the last line of output.",
        ]),
    ],
    applications=[
        dict(title="Artificial intelligence", body="Chatbots, image recognition and recommendation systems are built and trained with Python libraries such as PyTorch and TensorFlow."),
        dict(title="Data analysis", body="Analysts use Python with pandas and Matplotlib to clean data, find patterns and draw charts."),
        dict(title="Websites and apps", body="Instagram's and Spotify's servers run Python, using frameworks such as Django and Flask."),
        dict(title="Automation", body="Office workers write short Python scripts to rename hundreds of files, fill spreadsheets or send reports automatically."),
        dict(title="Science and space", body="Scientists use Python to process telescope images, model the climate and analyse DNA."),
    ],
    comparison=dict(
        title="Python compared with other languages",
        intro="There are hundreds of programming languages. Here is how Python compares with three you will often hear about.",
        columns=["", "Python", "JavaScript", "Java", "C"],
        rows=[
            ["Main use", "AI, data, automation, web servers", "Websites in the browser", "Big business systems, Android", "Operating systems, devices"],
            ["How it runs", "Interpreter", "Interpreter in the browser", "Compiled to bytecode, then a virtual machine", "Compiled to machine code"],
            ["Hello, World!", "`print(\"Hello, World!\")`", "`console.log(\"Hello, World!\");`", "Several lines inside a class", "Several lines with `#include` and `main`"],
            ["Ease for beginners", "Very easy", "Medium", "Harder", "Hard"],
            ["Speed", "Slower, but fast libraries help", "Fast", "Fast", "Very fast"],
        ],
    ),
    mistakes=[
        mistake("Forgetting the quotes around text", '''
            print(Hello)
        ''', '''
            print("Hello")
        ''', "Without quotes Python thinks `Hello` is the name of something and stops with `NameError: name 'Hello' is not defined`."),
        mistake("Writing Print with a capital P", '''
            Print("Hello")
        ''', '''
            print("Hello")
        ''', "Python is **case-sensitive**: `print` and `Print` are different names, and only `print` exists."),
        mistake("Mixing up the quote marks", '''
            print("Hello')
        ''', '''
            print("Hello")
        ''', "Text must start and end with the same kind of quote. A missing or mismatched quote causes a `SyntaxError`."),
        mistake("Expecting maths inside quotes to be worked out", '''
            print("2 + 2")
        ''', '''
            print(2 + 2)
        ''', "Anything in quotes is text, so Python prints `2 + 2` instead of `4`."),
    ],
    best=[
        "Type the code yourself instead of copying and pasting: your fingers learn the patterns.",
        "Run your code often. Change one small thing, run it, and look at the result.",
        "Read error messages calmly. They tell you the line and the kind of problem.",
        "Use labels in your output (`print(\"Total:\", 12)`) so the reader knows what each number means.",
        "Be precise: in programming a missing quote or bracket matters.",
    ],
    summary=[
        "Python is a free, high-level, general-purpose, interpreted programming language.",
        "Source code is the text you write; the Python interpreter reads it and runs it from top to bottom.",
        "`print()` shows output. Text goes in quotes; numbers and sums don't.",
        "Python can calculate with `+ - * /`; `/` always gives a decimal number.",
        "Python is the main language of AI and data science, which is why this course starts here.",
    ],
    quiz=[
        choice("What is Python?", [
            "A programming language for writing instructions a computer can follow",
            "A computer made by a company called Python",
            "An app for drawing pictures",
            "A part of the computer's processor",
        ], 0, "Python is a programming language: words and rules for writing instructions that the Python interpreter carries out.",
            whys={1: "Python is software (a language), not hardware.", 2: "You can make drawing programs with Python, but Python itself is a language.", 3: "The processor runs machine code; Python is translated before the processor runs it."},
            topic="What Python is"),
        choice("What does the Python interpreter do?", [
            "Reads your code and carries out the instructions, line by line",
            "Translates Python into English",
            "Checks your spelling in emails",
            "Stores your files on the internet",
        ], 0, "The interpreter is the program that reads Python source code and runs it, from top to bottom.",
            whys={1: "It translates Python into instructions the computer runs, not into English.", 2: "That is a spell checker, not an interpreter.", 3: "That is cloud storage."},
            topic="Interpreter"),
        output('''
            print("4 * 5")
        ''', ["4 * 5", "20", "\"4 * 5\""], 0, "The quotes make `4 * 5` text, so Python prints the characters exactly as typed. The quote marks themselves are not printed.",
            whys={1: "That would need `print(4 * 5)` without quotes.", 2: "Quotes only mark where text starts and ends; they are not shown."},
            topic="Text vs numbers"),
        output('''
            print(4 * 5)
            print(20 / 4)
        ''', ["20\n5.0", "20\n5", "4 * 5\n20 / 4"], 0, "Without quotes Python calculates. `/` always gives a decimal number, so 20 / 4 shows as 5.0.",
            whys={1: "Division with `/` always shows a decimal point: 5.0.", 2: "Without quotes these are sums, not text."},
            topic="Python as a calculator"),
        blanks("Complete the code so it shows: Python is fun", '''
            ___("Python is fun")
        ''', ["print", "Print", "show", "echo"], ["print"], "`print` (all lower case) is Python's built-in function for showing output.", expect="Python is fun", topic="print()"),
        error('''
            print("Line one")
            print(Line two)
            print("Line three")
        ''', 1, "Line 2 has no quotes, so Python looks for something named `Line` and stops with an error. Text always needs quotes.", topic="Text vs numbers"),
        match([["Source code", "The text of a program that a person writes"], ["Interpreter", "Runs Python code line by line"],
               ["Output", "What the program shows"], ["Syntax", "The rules for writing valid code"]], topic="Key words"),
        arrange("Put the lines in order so the program prints 1, 2, 3 and then Go!", ["print(1)", "print(2)", "print(3)", 'print("Go!")'],
                "Python runs lines from top to bottom, so the order of the lines is the order of the output.", expect="1\n2\n3\nGo!", topic="Top to bottom"),
        write("Write a program that prints exactly: `I am learning Python!`", "I am learning Python!", '''
            print("I am learning Python!")
        ''', "Use `print()` with the text in quotes. Check the exclamation mark.", topic="print()"),
    ],
    tasks=[
        task("easy", "Hello, Python!", "Write a program that prints the line `Hello, Python!`.",
             requirements=["Print exactly `Hello, Python!`."], constraints=PRINT_ONLY,
             starter="# Write your code below\n", solution='print("Hello, Python!")',
             out="Hello, Python!", hints=["Use `print()` with the text inside quotes.", "Check the comma and the exclamation mark."]),
        task("easy", "Two facts", "Print these two lines, in this order:\n\n```\nPython is a programming language.\nIt is easy to read.\n```",
             requirements=["Print the two lines exactly.", "Use one `print()` for each line."], constraints=PRINT_ONLY,
             starter="", solution='print("Python is a programming language.")\nprint("It is easy to read.")',
             out="Python is a programming language.\nIt is easy to read.",
             tests=[T("two print() calls", "_calls('print')", 2, hidden=True)],
             hints=["Each `print()` starts a new line.", "Don't forget the full stop at the end of each sentence."]),
        task("easy", "A number, not text", "Print the number `42` as a **number**: no quotes around it.",
             requirements=["Print `42`.", "Write 42 without quotes so Python treats it as a number."], constraints=PRINT_ONLY,
             starter='print("42")\n', solution="print(42)",
             out="42", tests=[T("42 is a number", "_number(42)", True, hidden=True), T("no quotes around 42", "_quoted('42')", False, hidden=True)],
             hints=["The starter prints text that looks like a number.", "Remove the quotes: `print(42)`."]),
        task("easy", "Who made Python?", "Print `Python was created by Guido van Rossum.`",
             requirements=["Print the sentence exactly, with capital letters and the full stop."], constraints=PRINT_ONLY,
             starter="", solution='print("Python was created by Guido van Rossum.")',
             out="Python was created by Guido van Rossum.", hints=["One `print()` with the sentence in quotes.", "The name has capitals: Guido van Rossum."]),
        task("easy", "Three reasons", "Print three lines, one reason per line:\n\n```\nPython is free.\nPython is easy to read.\nPython is used for AI.\n```",
             requirements=["Three `print()` lines, in this order."], constraints=PRINT_ONLY,
             starter="", solution='print("Python is free.")\nprint("Python is easy to read.")\nprint("Python is used for AI.")',
             out="Python is free.\nPython is easy to read.\nPython is used for AI.", hints=["Python runs lines top to bottom.", "Check each full stop."]),
        task("intermediate", "Hours in a year", "Use Python as a calculator: print how many hours there are in a year of 365 days.\n\nPython must do the multiplication; don't type the answer.",
             requirements=["Print the result of 365 times 24.", "Use `*` to multiply."], constraints=PRINT_MATHS,
             starter="", solution="print(365 * 24)", out="8760",
             tests=[T("Python does the maths", "_typed(8760)", False, hidden=True)],
             hints=["`*` means multiply.", "`print(365 * 24)`"]),
        task("intermediate", "Label the answer", "Print the number of minutes in a day with a label, like this:\n\n```\nMinutes in a day: 1440\n```\n\nPython must work out 24 times 60.",
             requirements=["Give `print()` two things separated by a comma: the label and the sum.", "Don't type 1440."], constraints=PRINT_MATHS,
             starter='print("Minutes in a day:")\n', solution='print("Minutes in a day:", 24 * 60)', out="Minutes in a day: 1440",
             tests=[T("Python does the maths", "_typed(1440)", False, hidden=True)],
             hints=["A comma inside `print()` separates two values; Python adds a space between them.", 'print("Minutes in a day:", 24 * 60)']),
        task("intermediate", "Countdown", "Print a countdown: `3`, `2`, `1` and then `Lift off!`, each on its own line.",
             requirements=["Print the numbers as numbers (no quotes).", "Four lines in total."], constraints=PRINT_ONLY,
             starter="", solution='print(3)\nprint(2)\nprint(1)\nprint("Lift off!")', out="3\n2\n1\nLift off!",
             hints=["One `print()` per line.", "Order matters: Python runs from top to bottom."]),
        task("intermediate", "Quotes inside text", 'Print this line exactly, including the double quotes:\n\n```\nPython is "easy" to read.\n```',
             requirements=["The output must contain the two double quote marks."], constraints=PRINT_ONLY + ["Tip: you can put text inside single quotes `'...'`."],
             starter="", solution="print('Python is \"easy\" to read.')", out='Python is "easy" to read.',
             hints=["If the text contains double quotes, wrap it in single quotes.", "print('Python is \"easy\" to read.')"]),
        task("intermediate", "Leave a gap", "Print a title, then an empty line, then a sentence:\n\n```\nMy Python Notes\n\nPython runs code from top to bottom.\n```",
             requirements=["The second line must be empty.", "Use an empty `print()` for the gap."], constraints=PRINT_ONLY,
             starter="", solution='print("My Python Notes")\nprint()\nprint("Python runs code from top to bottom.")',
             out="My Python Notes\n\nPython runs code from top to bottom.", hints=["`print()` with nothing inside prints an empty line.", "Three `print()` calls in total."]),
        task("advanced", "Name in a box", "Print this box, exactly:\n\n```\n+--------+\n| Python |\n+--------+\n```",
             requirements=["Three lines, with the same characters and spaces."], constraints=PRINT_ONLY,
             starter="", solution='print("+--------+")\nprint("| Python |")\nprint("+--------+")',
             out="+--------+\n| Python |\n+--------+", sample_lines=1,
             hints=["Count the dashes: there are 8.", "There is one space on each side of the word Python."]),
        task("advanced", "Python vs English", "Print this small table, exactly. Each column is lined up with spaces.\n\n```\nEnglish       Python\nshow Hello    print(\"Hello\")\nadd 2 and 3   print(2 + 3)\n```",
             requirements=["Three lines, spaces exactly as shown.", "The output contains quote marks, so choose your outer quotes carefully."], constraints=PRINT_ONLY,
             starter="", solution="print(\"English       Python\")\nprint('show Hello    print(\"Hello\")')\nprint(\"add 2 and 3   print(2 + 3)\")",
             out="English       Python\nshow Hello    print(\"Hello\")\nadd 2 and 3   print(2 + 3)",
             hints=["Line 2 contains double quotes: wrap it in single quotes.", "The third line is just text: Python doesn't calculate inside quotes."]),
        task("advanced", "Seconds calculator", "Print these three lines. Python must calculate every number.\n\n```\nSeconds in a minute: 60\nSeconds in an hour: 3600\nSeconds in a day: 86400\n```",
             requirements=["Use labels and commas.", "Calculate 3600 and 86400 with `*`; don't type them."], constraints=PRINT_MATHS,
             starter="", solution='print("Seconds in a minute:", 60)\nprint("Seconds in an hour:", 60 * 60)\nprint("Seconds in a day:", 24 * 60 * 60)',
             out="Seconds in a minute: 60\nSeconds in an hour: 3600\nSeconds in a day: 86400",
             tests=[T("Python does the maths", "_typed(3600, 86400)", False, hidden=True)],
             hints=["An hour is 60 minutes of 60 seconds.", "A day is 24 hours: 24 * 60 * 60."]),
        task("debugging", "Fix: the capital letter", "This program should print `Hello, world!` but it crashes. Find and fix the bug.",
             requirements=["Fix the program so it prints `Hello, world!`."], constraints=PRINT_ONLY,
             starter='Print("Hello, world!")\n', solution='print("Hello, world!")', out="Hello, world!",
             hints=["Read the error: `NameError: name 'Print' is not defined`.", "Python is case-sensitive."]),
        task("debugging", "Fix: the missing quote", "This program should print two lines but Python refuses to run it. Fix it.\n\n```\nPython is fun\nLet's start!\n```",
             requirements=["Both lines must print exactly."], constraints=PRINT_ONLY,
             starter='print("Python is fun)\nprint("Let\'s start!")\n', solution='print("Python is fun")\nprint("Let\'s start!")',
             out="Python is fun\nLet's start!", hints=["A `SyntaxError` means Python can't understand a line.", "Text must start and end with a quote."]),
        task("real-world", "App welcome screen", "A learning app shows this welcome screen when it starts. Write the program that prints it exactly.\n\n```\n==============================\n  WELCOME TO PYTHON ACADEMY\n==============================\n\n1. Start learning\n2. Practise coding\n3. Quit\n```",
             requirements=["Seven lines, including the empty fourth line.", "Spaces and `=` signs exactly as shown (30 `=` signs)."], constraints=PRINT_ONLY,
             starter="", solution='print("==============================")\nprint("  WELCOME TO PYTHON ACADEMY")\nprint("==============================")\nprint()\nprint("1. Start learning")\nprint("2. Practise coding")\nprint("3. Quit")',
             out="==============================\n  WELCOME TO PYTHON ACADEMY\n==============================\n\n1. Start learning\n2. Practise coding\n3. Quit",
             sample_lines=2, hints=["Use an empty `print()` for the blank line.", "The title starts with two spaces.", "Count the `=` signs: 30."]),
    ],
    challenge=challenge("Beginner", "Python ID card",
        "Make an ID card for Python. Print exactly these four lines. Python must work out its age (2026 minus 1991).\n\n```\nName: Python\nCreator: Guido van Rossum\nFirst released: 1991\nAge in 2026: 35\n```",
        requirements=["Four lines exactly as shown.", "Calculate the age with `-`; don't type 35."], constraints=PRINT_MATHS,
        starter="", solution='print("Name: Python")\nprint("Creator: Guido van Rossum")\nprint("First released:", 1991)\nprint("Age in 2026:", 2026 - 1991)',
        out="Name: Python\nCreator: Guido van Rossum\nFirst released: 1991\nAge in 2026: 35",
        tests=[T("Python works out the age", "_typed(35)", False, hidden=True)],
        hints=["Use a label and a comma: `print(\"Age in 2026:\", ...)`.", "The age is `2026 - 1991`.", "Check each colon and space."]),
)

L2 = lesson(
    title="History of Python",
    minutes=30,
    objectives=[
        "Tell the story of how and why Python was created.",
        "Name the main Python versions and when they appeared.",
        "Explain why Python 3 replaced Python 2.",
        "Use Python to calculate with years.",
    ],
    intro=P("""
        Python was not made by a giant company. It started as a hobby project by one programmer during a Christmas holiday, and grew into the language used by millions of people.

        Knowing Python's history helps you understand its design: why it values readability, why there are "Python 2" and "Python 3", and why you will sometimes find old code online that doesn't work any more.
    """),
    definition=P("""
        **Python's history** is the story of the language from its creation in 1989 to today. It is a story of **versions**: each new version adds features and fixes problems.

        A **version number** such as `3.12` has two main parts: the **major** version (3) and the **minor** version (12). A new major version can change the language in ways that break old code; a new minor version adds features but keeps old code working.
    """),
    why=P("""
        - **Old code is everywhere.** You will find Python 2 examples online. Knowing the history helps you spot them and avoid them.
        - **Versions matter.** A program written for Python 3.12 might use features that Python 3.8 doesn't have.
        - **It explains Python's style.** Python's creator chose clear, readable code on purpose, and the community still follows that idea.
        - **Interviews and teamwork.** Developers talk about versions all the time ("we're upgrading to 3.13").
    """),
    how=P("""
        Python's story in short:

        - **December 1989**: Guido van Rossum, a Dutch programmer at the research centre CWI in Amsterdam, starts writing Python as a hobby project over the Christmas holidays.
        - **February 1991**: Python 0.9.0 is published for everyone to use.
        - **January 1994**: Python 1.0.
        - **October 2000**: Python 2.0 adds new features such as list comprehensions.
        - **March 2001**: the **Python Software Foundation (PSF)**, a non-profit organisation, is created to look after Python.
        - **December 2008**: Python 3.0, a big clean-up that fixes old design mistakes. It is not fully compatible with Python 2.
        - **July 2018**: Guido steps down as Python's "Benevolent Dictator For Life". A **steering council** elected by Python's core developers now leads the language.
        - **January 2020**: Python 2 reaches its end of life: no more fixes, not even for security problems.
        - **Today**: a new Python 3 version arrives every October (3.13 in 2024, 3.14 in 2025, and so on).

        New features are proposed in documents called **PEPs** (Python Enhancement Proposals). The community discusses each PEP before it is accepted.
    """),
    syntax=dict(
        code=D('''
            print("label", year)
            print(later_year - earlier_year)
        '''),
        notes=[
            "To find how many years passed between two dates, subtract the earlier year from the later one.",
            "Separate a label and a sum with a comma to show both on one line.",
            "Python works out the sum before printing it.",
        ],
    ),
    explanation=[
        dict(heading="Why the name Python?", body=P("""
            The name has nothing to do with snakes. Guido was a fan of the British comedy show *Monty Python's Flying Circus* and wanted a short, slightly mysterious name. Python's documentation still contains Monty Python jokes, such as using `spam` and `eggs` as example names.
        """)),
        dict(heading="Python's design goals", body=P("""
            Guido wanted a language that was easy to read, as powerful as the "serious" languages of the time, open source, and suitable for everyday tasks. Later, the developer Tim Peters wrote these ideas down as 19 short sayings called **The Zen of Python**, for example "Readability counts" and "Simple is better than complex". You can read them yourself by running `import this`.
        """)),
        dict(heading="Python 2 versus Python 3", body=P("""
            Python 3 fixed several design mistakes. The famous one: in Python 2, `print` was a statement written without brackets (`print "Hello"`). In Python 3 it is a function: `print("Hello")`. Text handling and division also changed: in Python 2, `7 / 2` gave `3`; in Python 3 it gives `3.5`.

            Because old programs needed changes, many companies took years to move to Python 3. Since 2020, Python 2 gets no updates at all. **Always use Python 3.** This course uses Python 3 only.
        """)),
        dict(heading="How Python is looked after today", body=P("""
            Python is open source: anyone can read its code and suggest improvements. The Python Software Foundation owns the name and organises events, and a five-person steering council, elected by the core developers, makes final decisions about the language.
        """)),
        dict(heading="Calculating with years", body=P("""
            History is full of dates. Python can work out time spans for you: `print(2026 - 1991)` shows `35`, the number of years from 1991 to 2026. Always subtract the earlier year from the later one; the other way round gives a negative number.
        """)),
    ],
    examples=[
        example("Python's birthday", '''
            print("Python was first released in", 1991)
            print("Years since then:", 2026 - 1991)
        ''', "Python was first released in 1991\nYears since then: 35", [
            "A label and a number, separated by a comma. Python adds a space between them.",
            "Python subtracts 1991 from 2026 and prints 35 after the label.",
        ]),
        example("A version timeline", '''
            print("1991  Python 0.9.0")
            print("1994  Python 1.0")
            print("2000  Python 2.0")
            print("2008  Python 3.0")
        ''', "1991  Python 0.9.0\n1994  Python 1.0\n2000  Python 2.0\n2008  Python 3.0", [
            "Each line is plain text. Two spaces after the year keep the columns tidy.",
            "Python 1.0 arrived three years after the first release.",
            "Python 2.0, the version that became hugely popular.",
            "Python 3.0, the big clean-up that we still use today.",
        ]),
        example("Gaps between versions", '''
            print("From 1.0 to 2.0:", 2000 - 1994, "years")
            print("From 2.0 to 3.0:", 2008 - 2000, "years")
        ''', "From 1.0 to 2.0: 6 years\nFrom 2.0 to 3.0: 8 years", [
            "Three values: a label, a subtraction and the word years. Python puts a space between each.",
            "The same pattern for the gap between Python 2.0 and 3.0.",
        ]),
        example("Python 2 versus Python 3 division", '''
            print(7 / 2)
            print("In Python 2 this printed 3")
        ''', "3.5\nIn Python 2 this printed 3", [
            "In Python 3, `/` gives the exact answer with decimals: 3.5.",
            "Just text, reminding us that Python 2 threw away the .5.",
        ], note="This is one of the changes that made old Python 2 programs give different answers in Python 3."),
        example("How long did Python 2 live?", '''
            print("Python 2.0 was released in 2000.")
            print("Python 2 support ended in 2020.")
            print("It was supported for", 2020 - 2000, "years.")
        ''', "Python 2.0 was released in 2000.\nPython 2 support ended in 2020.\nIt was supported for 20 years.", [
            "A plain sentence: the start of Python 2.",
            "The end of Python 2's life: no more fixes after January 2020.",
            "Python calculates 2020 - 2000 = 20 and prints it in the middle of the sentence.",
        ]),
    ],
    applications=[
        dict(title="Reading old tutorials", body="If you see `print \"Hello\"` without brackets, you know it is Python 2 code and needs updating."),
        dict(title="Choosing a version", body="Projects state which Python versions they support. Knowing the release history helps you pick a supported, safe version."),
        dict(title="Upgrading company code", body="Many companies spent years moving millions of lines of code from Python 2 to Python 3. Understanding the differences is a real job skill."),
        dict(title="Reading PEPs", body="Professional developers read PEPs to learn about new features before they arrive, and some write their own."),
    ],
    comparison=dict(
        title="Python 2 compared with Python 3",
        intro="Python 3 was designed to fix problems in Python 2, so the two are not fully compatible.",
        columns=["", "Python 2", "Python 3"],
        rows=[
            ["Released", "2000", "2008"],
            ["Supported today?", "No, ended in January 2020", "Yes, new version every October"],
            ["Printing", "`print \"Hello\"` (a statement)", "`print(\"Hello\")` (a function)"],
            ["`7 / 2`", "`3` (decimals thrown away)", "`3.5`"],
            ["Text", "ASCII by default; other alphabets needed care", "Unicode: every language works"],
            ["Should you learn it?", "No", "Yes"],
        ],
    ),
    mistakes=[
        mistake("Copying Python 2 code", '''
            print "Hello"
        ''', '''
            print("Hello")
        ''', "Python 3 needs brackets around what you print. Without them you get a `SyntaxError`."),
        mistake("Subtracting the wrong way round", '''
            print(1991 - 2026)
        ''', '''
            print(2026 - 1991)
        ''', "Earlier minus later gives a negative number (-35). Subtract the earlier year from the later year."),
        mistake("Thinking Python is named after the snake", "", "", "It's named after the comedy show Monty Python's Flying Circus. Snake logos came later."),
        mistake("Using an unsupported version", "", "", "Old versions no longer get security fixes. Install a current Python 3 version (you'll do that in lesson 5)."),
    ],
    best=[
        "Always use a supported Python 3 version.",
        "When you copy code from the internet, check whether it's Python 2 (`print` without brackets) or Python 3.",
        "When a program depends on new features, write down which Python version it needs.",
        "Run `import this` and read The Zen of Python: its ideas guide how good Python is written.",
    ],
    summary=[
        "Guido van Rossum started Python in December 1989; it was first released in February 1991.",
        "It is named after Monty Python's Flying Circus, not the snake.",
        "Python 2.0 came in 2000, Python 3.0 in 2008; Python 2 support ended in 2020.",
        "The Python Software Foundation and an elected steering council look after Python today.",
        "New features are proposed in PEPs, and a new Python 3 version arrives every October.",
    ],
    quiz=[
        choice("Who created Python?", ["Guido van Rossum", "Tim Peters", "Bill Gates", "Linus Torvalds"], 0,
               "Guido van Rossum started Python in 1989 at CWI in the Netherlands.",
               whys={1: "Tim Peters wrote The Zen of Python, but he didn't create the language.", 2: "Bill Gates co-founded Microsoft.", 3: "Linus Torvalds created Linux and Git."},
               topic="Python's creator"),
        choice("Where does the name Python come from?", ["A British comedy show, Monty Python's Flying Circus", "A large snake", "A Greek god", "The name of a computer"], 0,
               "Guido was a fan of Monty Python and wanted a short, slightly mysterious name.",
               whys={1: "Snake logos came later; the name came from comedy.", 2: "Python in Greek myths is a serpent, but that's not where the language's name came from.", 3: "No computer was involved."},
               topic="The name"),
        choice("Why should you write new programs in Python 3, not Python 2?", [
            "Python 2 stopped getting fixes in 2020, even for security problems",
            "Python 2 is faster but harder",
            "Python 3 is a completely different language from Python",
            "There is no difference",
        ], 0, "Python 2's end of life was January 2020; only Python 3 gets updates.",
            whys={1: "Speed isn't the reason; Python 2 is unsupported.", 2: "Python 3 is still Python, just cleaned up.", 3: "Printing, division and text all changed."},
            topic="Python 2 vs 3"),
        output('''
            print(2008 - 1991)
        ''', ["17", "-17", "2008 - 1991"], 0, "Python subtracts 1991 from 2008: 17 years passed between Python's first release and Python 3.",
            whys={1: "That would be 1991 - 2008, earlier minus later.", 2: "There are no quotes, so Python calculates."},
            topic="Calculating with years"),
        output('''
            print("Python", 3, "arrived in", 2008)
        ''', ["Python 3 arrived in 2008", "Python3arrived in2008", "Python, 3, arrived in, 2008"], 0,
            "Commas separate the values; Python prints them on one line with one space between each.",
            whys={1: "Python adds a space between comma-separated values.", 2: "The commas separate the values; they aren't printed."},
            topic="Labels and values"),
        blanks("Complete the code so it prints the number of years from 2000 to 2020.", '''
            print(2020 ___ 2000)
        ''', ["-", "+", "*", "/"], ["-"], "Subtract the earlier year from the later year: 2020 - 2000 = 20.", expect="20", topic="Calculating with years"),
        error('''
            print("Python 3 is here")
            print "Python 2 style"
            print("Goodbye")
        ''', 1, "Line 2 uses Python 2 style printing without brackets. In Python 3 that is a `SyntaxError`.", raises="SyntaxError", topic="Python 2 vs 3"),
        match([["1991", "Python's first public release"], ["2000", "Python 2.0"], ["2008", "Python 3.0"], ["2020", "End of Python 2"]],
              prompt="Match each year to what happened.", topic="Timeline"),
        arrange("Put Python's versions in the order they were released.", ['print("Python 0.9.0")', 'print("Python 1.0")', 'print("Python 2.0")', 'print("Python 3.0")'],
                "0.9.0 (1991), 1.0 (1994), 2.0 (2000), 3.0 (2008).", expect="Python 0.9.0\nPython 1.0\nPython 2.0\nPython 3.0", topic="Timeline"),
        write("Print how many years Python had existed in 2026, with this label: `Python's age: 35`. Let Python do the subtraction.", "Python's age: 35", '''
            print("Python's age:", 2026 - 1991)
        ''', "Use a comma between the label and `2026 - 1991`. The apostrophe works inside double quotes.", topic="Calculating with years"),
    ],
    tasks=[
        task("easy", "Release year", "Print `Python was first released in 1991.`",
             requirements=["Print the sentence exactly."], constraints=PRINT_ONLY, starter="",
             solution='print("Python was first released in 1991.")', out="Python was first released in 1991.",
             hints=["One `print()`, text in quotes.", "End with a full stop."]),
        task("easy", "Where it started", "Print these two lines:\n\n```\nCreator: Guido van Rossum\nCountry: the Netherlands\n```",
             requirements=["Two lines exactly as shown."], constraints=PRINT_ONLY, starter="",
             solution='print("Creator: Guido van Rossum")\nprint("Country: the Netherlands")', out="Creator: Guido van Rossum\nCountry: the Netherlands",
             hints=["Two `print()` calls.", "Lower-case \"the\"."]),
        task("easy", "Python's age", "Print how many years passed from 1991 to 2026. Python must do the subtraction.",
             requirements=["Print just the number.", "Use `-`; don't type 35."], constraints=PRINT_MATHS, starter="",
             solution="print(2026 - 1991)", out="35", tests=[T("Python does the maths", "_typed(35)", False, hidden=True)],
             hints=["Later year minus earlier year.", "print(2026 - 1991)"]),
        task("easy", "The name", "Print this line exactly (note the apostrophe):\n\n```\nPython is named after Monty Python's Flying Circus.\n```",
             requirements=["Print the line exactly."], constraints=PRINT_ONLY + ["The text contains `'`, so wrap it in double quotes."], starter="",
             solution='print("Python is named after Monty Python\'s Flying Circus.")', out="Python is named after Monty Python's Flying Circus.",
             hints=["An apostrophe is a single quote.", "Use double quotes around text that contains a single quote."]),
        task("easy", "Three versions", "Print this timeline:\n\n```\n1991 Python 0.9.0\n2000 Python 2.0\n2008 Python 3.0\n```",
             requirements=["Three lines in this order."], constraints=PRINT_ONLY, starter="",
             solution='print("1991 Python 0.9.0")\nprint("2000 Python 2.0")\nprint("2008 Python 3.0")', out="1991 Python 0.9.0\n2000 Python 2.0\n2008 Python 3.0",
             hints=["One line per version.", "One space between the year and the word Python."]),
        task("intermediate", "How old is Python 3?", "Print this sentence. Python must calculate the age (2026 minus 2008).\n\n```\nPython 3 is 18 years old in 2026.\n```",
             requirements=["Use commas to mix text and a sum.", "Don't type 18."], constraints=PRINT_MATHS, starter="",
             solution='print("Python 3 is", 2026 - 2008, "years old in 2026.")', out="Python 3 is 18 years old in 2026.",
             tests=[T("Python does the maths", "_typed(18)", False, hidden=True)],
             hints=["Three values: text, a sum, text.", "Python adds the spaces between values for you."]),
        task("intermediate", "Gap between 2 and 3", "Print `Years between Python 2.0 and 3.0: 8`. Python must calculate 8 from 2008 and 2000.",
             requirements=["Label, comma, subtraction.", "Don't type 8."], constraints=PRINT_MATHS, starter="",
             solution='print("Years between Python 2.0 and 3.0:", 2008 - 2000)', out="Years between Python 2.0 and 3.0: 8",
             tests=[T("Python does the maths", "_has('BinOp')", True, hidden=True)],
             hints=["Subtract 2000 from 2008.", "Put the label in quotes and the sum after a comma."]),
        task("intermediate", "Python 2's lifetime", "Python 2.0 came out in 2000 and support ended in 2020. Print:\n\n```\nStart: 2000\nEnd: 2020\nSupported for 20 years\n```\n\nThe 20 must be calculated.",
             requirements=["Three lines.", "Calculate 20 as 2020 - 2000."], constraints=PRINT_MATHS, starter="",
             solution='print("Start:", 2000)\nprint("End:", 2020)\nprint("Supported for", 2020 - 2000, "years")', out="Start: 2000\nEnd: 2020\nSupported for 20 years",
             tests=[T("Python does the maths", "_typed(20)", False, hidden=True)],
             hints=["The last line has three values: text, a sum, text.", "Don't type 20 anywhere."]),
        task("intermediate", "Arrow timeline", "Print the timeline on one line, exactly:\n\n```\n1991 -> 1994 -> 2000 -> 2008\n```",
             requirements=["One line, with ` -> ` between the years."], constraints=PRINT_ONLY, starter="",
             solution='print("1991 -> 1994 -> 2000 -> 2008")', out="1991 -> 1994 -> 2000 -> 2008",
             hints=["It's all text.", "An arrow is a dash and a greater-than sign: `->`."]),
        task("intermediate", "Average gap", "Python's first release (1991) and Python 3.0 (2008) are two release gaps apart if you count Python 2.0 in between. Print the **average** gap: (2008 - 1991) divided by 2.\n\n```\nAverage gap: 8.5 years\n```",
             requirements=["Use brackets so Python subtracts before dividing.", "Don't type 8.5."], constraints=PRINT_MATHS + ["Brackets `( )` work like in school maths."], starter="",
             solution='print("Average gap:", (2008 - 1991) / 2, "years")', out="Average gap: 8.5 years",
             tests=[T("Python does the maths", "_typed(8.5)", False, hidden=True)],
             hints=["Without brackets, Python divides first: 2008 - 1991 / 2.", "(2008 - 1991) / 2"]),
        task("advanced", "Lined-up timeline", "Print this table exactly. The years are lined up in a column.\n\n```\nVersion   Year\n0.9.0     1991\n1.0       1994\n2.0       2000\n3.0       2008\n```",
             requirements=["Five lines, spaces exactly as shown."], constraints=PRINT_ONLY, starter="",
             solution='print("Version   Year")\nprint("0.9.0     1991")\nprint("1.0       1994")\nprint("2.0       2000")\nprint("3.0       2008")',
             out="Version   Year\n0.9.0     1991\n1.0       1994\n2.0       2000\n3.0       2008",
             hints=["Every year starts at the same column (the 11th character).", "Count the spaces after each version."]),
        task("advanced", "Version birthdays", "Print the age of each major version in 2026. Every age must be calculated.\n\n```\nPython 1.0 (1994): 32 years\nPython 2.0 (2000): 26 years\nPython 3.0 (2008): 18 years\n```",
             requirements=["Three lines.", "Calculate 32, 26 and 18."], constraints=PRINT_MATHS, starter="",
             solution='print("Python 1.0 (1994):", 2026 - 1994, "years")\nprint("Python 2.0 (2000):", 2026 - 2000, "years")\nprint("Python 3.0 (2008):", 2026 - 2008, "years")',
             out="Python 1.0 (1994): 32 years\nPython 2.0 (2000): 26 years\nPython 3.0 (2008): 18 years",
             tests=[T("Python does the maths", "_typed(32, 26, 18)", False, hidden=True)],
             hints=["Each line: a label, a subtraction, and the word years.", "The brackets around the year are part of the text."]),
        task("advanced", "Python 3's share", "Print what part of Python's life (1991 to 2026) Python 3 has existed (2008 to 2026), as a fraction calculated by Python:\n\n```\nPython 3 years: 18\nAll Python years: 35\nShare: 0.5142857142857142\n```",
             requirements=["Calculate all three numbers.", "The share is (2026 - 2008) / (2026 - 1991)."], constraints=PRINT_MATHS, starter="",
             solution='print("Python 3 years:", 2026 - 2008)\nprint("All Python years:", 2026 - 1991)\nprint("Share:", (2026 - 2008) / (2026 - 1991))',
             out="Python 3 years: 18\nAll Python years: 35\nShare: 0.5142857142857142",
             tests=[T("Python does the maths", "_typed(18, 35, '0.514')", False, hidden=True)],
             hints=["Use brackets around both subtractions.", "Division gives a long decimal; that's expected."]),
        task("debugging", "Fix: negative age", "This program says Python is -35 years old. Fix the maths so it prints `Python is 35 years old.`",
             requirements=["Fix the subtraction; keep the sentence."], constraints=PRINT_MATHS,
             starter='print("Python is", 1991 - 2026, "years old.")\n', solution='print("Python is", 2026 - 1991, "years old.")', out="Python is 35 years old.",
             tests=[T("Python does the maths", "_typed(35)", False, hidden=True)],
             hints=["Earlier minus later is negative.", "Swap the two years."]),
        task("debugging", "Fix: the missing comma", "This program should print `Released in 1991` but Python reports a `SyntaxError`. Fix it.",
             requirements=["Keep 1991 as a number (no quotes)."], constraints=PRINT_ONLY,
             starter='print("Released in" 1991)\n', solution='print("Released in", 1991)', out="Released in 1991",
             tests=[T("1991 stays a number", "_number(1991)", True, hidden=True)],
             hints=["Values inside `print()` must be separated by commas.", "print(\"Released in\", 1991)"]),
        task("real-world", "Museum plaque", "A computer museum wants a plaque for Python. Print it exactly; the age must be calculated.\n\n```\n*** PYTHON ***\nCreated by Guido van Rossum\nFirst released: 1991\nPython 3 released: 2008\nAge in 2026: 35 years\n*** Readability counts ***\n```",
             requirements=["Six lines exactly as shown.", "Calculate the age."], constraints=PRINT_MATHS, starter="",
             solution='print("*** PYTHON ***")\nprint("Created by Guido van Rossum")\nprint("First released:", 1991)\nprint("Python 3 released:", 2008)\nprint("Age in 2026:", 2026 - 1991, "years")\nprint("*** Readability counts ***")',
             out="*** PYTHON ***\nCreated by Guido van Rossum\nFirst released: 1991\nPython 3 released: 2008\nAge in 2026: 35 years\n*** Readability counts ***",
             tests=[T("Python does the maths", "_typed(35)", False, hidden=True)], sample_lines=2,
             hints=["Six `print()` calls.", "The age line has three values: label, sum, word.", "\"Readability counts\" is a line from The Zen of Python."]),
    ],
    challenge=challenge("Beginner", "Release gaps",
        "Print the gaps between Python's big releases. Python must calculate each gap.\n\n```\n1991 -> 2000: 9 years\n2000 -> 2008: 8 years\n2008 -> 2020: 12 years\nTotal: 29 years\n```\n\nThe total is 2020 minus 1991.",
        requirements=["Four lines exactly as shown.", "Calculate 9, 8, 12 and 29."], constraints=PRINT_MATHS, starter="",
        solution='print("1991 -> 2000:", 2000 - 1991, "years")\nprint("2000 -> 2008:", 2008 - 2000, "years")\nprint("2008 -> 2020:", 2020 - 2008, "years")\nprint("Total:", 2020 - 1991, "years")',
        out="1991 -> 2000: 9 years\n2000 -> 2008: 8 years\n2008 -> 2020: 12 years\nTotal: 29 years",
        tests=[T("Python does the maths", "_typed(9, 8, 12, 29)", False, hidden=True)],
        hints=["Each line: label text, a subtraction, then `\"years\"`.", "The label includes the arrow and the colon: `\"1991 -> 2000:\"`.", "Total = last year minus first year."]),
)

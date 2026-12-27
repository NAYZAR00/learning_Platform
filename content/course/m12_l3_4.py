"""Module 12, lessons 3-4: Custom modules and Packages."""
import os
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD, imports

MODC = MOD + ["The setup block writes the module files and lets Python find them in this folder; in your own projects they're files you make in your editor."]

PATHFIX = ("# Setup: lets Python find modules in this folder (your own projects don't need this)\n"
           "import os, sys\n"
           "if os.getcwd() not in sys.path:\n"
           "    sys.path.insert(0, os.getcwd())\n\n")


def modfiles(files):
    """Setup code that writes module files (and package folders) and puts this folder on the import path."""
    lines = ["# Setup: this writes the module files for the exercise and lets Python find them here",
             "import importlib, os, sys"]
    for path, text in files.items():
        folder = os.path.dirname(path)
        if folder:
            lines.append(f"os.makedirs({folder!r}, exist_ok=True)")
        lines.append(f"with open({path!r}, 'w', encoding='utf-8') as setup:\n    setup.write({text!r})")
    lines.append("if os.getcwd() not in sys.path:\n    sys.path.insert(0, os.getcwd())")
    lines.append("importlib.invalidate_caches()")
    return "\n".join(lines) + "\n\n"


GREET = D('''
    """greetings.py: friendly messages."""
    LANG = "English"


    def hello(name):
        return f"Hello, {name}!"


    def goodbye(name):
        return f"Goodbye, {name}."
''')
GEOM = D('''
    """geometry.py: areas of shapes."""
    import math


    def area_rect(width, height):
        return width * height


    def area_circle(radius):
        return round(math.pi * radius ** 2, 2)
''')
TEMPS = D('''
    def c_to_f(c):
        return c * 9 / 5 + 32


    def f_to_c(f):
        return (f - 32) * 5 / 9
''')
SETTINGS = 'MAX_PLAYERS = 4\nGAME = "Space Race"\n'
NOISY = 'print("noisy is loading")\nVALUE = 7\n'
UNITS = D('''
    """units.py: converting lengths."""


    def _check(value):
        if value < 0:
            raise ValueError("lengths can't be negative")


    def cm_to_inch(cm):
        _check(cm)
        return round(cm / 2.54, 2)


    def inch_to_cm(inch):
        _check(inch)
        return round(inch * 2.54, 2)


    def km_to_miles(km):
        _check(km)
        return round(km * 0.621371, 2)
''')
TEXTKIT = D('''
    """textkit.py: small tools for text."""


    def shout(text):
        """Return the text in capitals with an exclamation mark."""
        return text.upper() + "!"
''')
PRICES = 'PRICES = {"tea": 1.5, "cake": 2.75, "soup": 3.2}\n'
BASKET = D('''
    import prices


    def total(items):
        return round(sum(prices.PRICES[item] for item in items), 2)
''')
GRADES = D('''
    """grades.py: marks to grades."""


    def letter(mark):
        if mark >= 70:
            return "A"
        if mark >= 60:
            return "B"
        if mark >= 50:
            return "C"
        return "F"


    def average(marks):
        return round(sum(marks) / len(marks), 1)
''')

L3 = lesson(
    title="Custom modules",
    minutes=40,
    objectives=[
        "Turn a file of functions into a module.",
        "Import your own module from another program.",
        "Know what runs when a module is imported.",
        "Use `if __name__ == \"__main__\":` for code that should only run directly.",
        "Name and organise modules sensibly.",
    ],
    intro=P("""
        Once a program grows past a few hundred lines, one file gets hard to work with. The fix is simple: move related functions into their own file, and **import** it, exactly like `math`.

        Every `.py` file you write is already a module. You just haven't imported one yet.
    """),
    definition=P("""
        A **custom module** is any `.py` file of your own. If `greetings.py` contains

        ```
        def hello(name):
            return f"Hello, {name}!"
        ```

        then another program in the same folder can write `import greetings` and call `greetings.hello("Ana")`.
    """),
    why=P("""
        - **Reuse**: write a function once, use it in many programs.
        - **Clarity**: each file has one job, so it's easier to find things.
        - **Teamwork**: people can work on different modules at the same time.
    """),
    how=P("""
        1. Save functions, constants and classes in a file such as `greetings.py`.
        2. Put your main program in the same folder.
        3. `import greetings` runs `greetings.py` **once** and makes its names available.
        4. Code at the top level of the module (not inside a function) runs on that first import.
        5. Wrap demo or test code in `if __name__ == "__main__":` so it only runs when the file is run directly.
    """),
    syntax=dict(
        code=D('''
            # greetings.py
            def hello(name):
                return f"Hello, {name}!"

            if __name__ == "__main__":
                print(hello("test"))

            # main.py
            import greetings
            print(greetings.hello("Ana"))
        '''),
        notes=[
            "The module file.",
            "A function to share.",
            "It returns a greeting.",
            "True only when greetings.py itself is run...",
            "...so this demo doesn't run on import.",
            "The program that uses it.",
            "Import by file name, without .py.",
            "Hello, Ana!",
        ],
    ),
    explanation=[
        dict(heading="Making a module", body=P("""
            Any `.py` file is a module. Its **name** is the file name without `.py`: `greetings.py` is the module `greetings`.

            Put functions, constants (`LANG = "English"`) and, later, classes in it. Start it with a docstring saying what it's for.
        """)),
        dict(heading="Importing your own module", body=P("""
            ```
            import greetings
            from greetings import hello
            import greetings as g
            ```

            All three forms from lesson 1 work. Python finds the file because the program's own folder is the first place on `sys.path`.
        """)),
        dict(heading="What runs on import", body=P("""
            Importing runs the module's top-level code **once**: definitions, constants and any `print` calls. A second `import` of the same module reuses it and runs nothing.

            So keep modules quiet: definitions only, no printing or input at the top level.
        """)),
        dict(heading="if __name__ == \"__main__\"", body=P("""
            Every module has a `__name__`. When you **run** a file, its `__name__` is `"__main__"`; when it's **imported**, it's the module's name.

            ```
            if __name__ == "__main__":
                print(hello("test"))   # only when run directly
            ```

            This lets one file be both a reusable module and a runnable program.
        """)),
        dict(heading="Naming and organising", body=P("""
            - Lower-case names with underscores: `shop_tools.py`.
            - **Never** name a file after a module you use: a `random.py` of your own hides the real `random`.
            - Group by job: `prices.py`, `basket.py`, `receipts.py`.
            - Names starting with `_` (like `_check`) are private helpers by convention.
        """)),
    ],
    examples=[
        example("Your first module", '''
            # Setup: write greetings.py (normally you'd make it in your editor)
            import os, sys
            with open("greetings.py", "w", encoding="utf-8") as f:
                f.write('def hello(name):\\n    return f"Hello, {name}!"\\n')
            sys.path.insert(0, os.getcwd())

            import greetings
            print(greetings.hello("Ana"))
        ''', "Hello, Ana!", [
            "Setup only: create the module file.",
            "Tools for the setup.",
            "Open greetings.py...",
            "...and write one function into it.",
            "Let Python find modules in this folder.",
            "Import it by name.",
            "Call its function.",
        ]),
        example("Importing names from it", '''
            # Setup: write geometry.py
            import os, sys
            with open("geometry.py", "w", encoding="utf-8") as f:
                f.write("def area_rect(w, h):\\n    return w * h\\n\\nSIDES = 4\\n")
            sys.path.insert(0, os.getcwd())

            from geometry import area_rect, SIDES
            print(area_rect(3, 5), SIDES)
        ''', "15 4", [
            "Setup only.",
            "Tools for the setup.",
            "Open geometry.py...",
            "...with a function and a constant.",
            "Let Python find it.",
            "Import two names.",
            "Use them directly.",
        ]),
        example("Code runs once on import", '''
            # Setup: write noisy.py
            import os, sys
            with open("noisy.py", "w", encoding="utf-8") as f:
                f.write('print("noisy is loading")\\nVALUE = 7\\n')
            sys.path.insert(0, os.getcwd())

            import noisy
            import noisy
            print(noisy.VALUE)
        ''', "noisy is loading\n7", [
            "Setup only.",
            "Tools for the setup.",
            "Open noisy.py...",
            "...a module that prints at the top level.",
            "Let Python find it.",
            "The first import runs the file.",
            "The second reuses it: no second message.",
            "Its value.",
        ]),
        example("__name__ in a module", '''
            # Setup: write shapes.py
            import os, sys
            with open("shapes.py", "w", encoding="utf-8") as f:
                f.write('def square(n):\\n    return n * n\\n\\nif __name__ == "__main__":\\n    print("demo:", square(3))\\n')
            sys.path.insert(0, os.getcwd())

            import shapes
            print(shapes.__name__, shapes.square(4))
            print(__name__)
        ''', "shapes 16\n__main__", [
            "Setup only.",
            "Tools for the setup.",
            "Open shapes.py...",
            "...a function plus a guarded demo.",
            "Let Python find it.",
            "Importing: the demo doesn't run.",
            "Inside the import, __name__ was \"shapes\".",
            "The program being run is \"__main__\".",
        ]),
        example("A private helper", '''
            # Setup: write units.py
            import os, sys
            with open("units.py", "w", encoding="utf-8") as f:
                f.write("def _round2(x):\\n    return round(x, 2)\\n\\ndef cm_to_inch(cm):\\n    return _round2(cm / 2.54)\\n")
            sys.path.insert(0, os.getcwd())

            import units
            print(units.cm_to_inch(30))
            print([n for n in dir(units) if not n.startswith("_")])
        ''', "11.81\n['cm_to_inch']", [
            "Setup only.",
            "Tools for the setup.",
            "Open units.py...",
            "...a helper starting with _ and a public function.",
            "Let Python find it.",
            "Import the module.",
            "Use the public function.",
            "The public names: _round2 is left out.",
        ]),
    ],
    applications=[
        dict(title="Shared helpers", body="A validation.py used by every form in an app."),
        dict(title="Games", body="Separate modules for the board, the players and the scores."),
        dict(title="Data projects", body="loading.py, cleaning.py and charts.py."),
        dict(title="Testing", body="Tests import the module they test."),
    ],
    comparison=dict(
        title="Running versus importing a file",
        intro="The same greetings.py, used two ways.",
        columns=["", "python greetings.py", "import greetings"],
        rows=[
            ["`__name__`", "\"__main__\"", "\"greetings\""],
            ["Top-level code", "runs", "runs once"],
            ["Code under the __main__ check", "runs", "doesn't run"],
        ],
    ),
    mistakes=[
        mistake("Naming your file like a real module", '''
            # random.py (your own file)
            import random
            random.randint(1, 6)    # AttributeError: your file has no randint
        ''', '''
            # dice.py
            import random
            random.randint(1, 6)
        ''', "Your file hides the standard module."),
        mistake("Including .py in the import", '''
            import greetings.py
        ''', '''
            import greetings
        ''', "Import by module name, not file name."),
        mistake("Demo code that runs on import", '''
            def hello(name): ...
            print(hello("test"))      # prints in every program that imports it
        ''', '''
            def hello(name): ...
            if __name__ == "__main__":
                print(hello("test"))
        ''', "Guard demo code with the __main__ check."),
        mistake("Module in a different folder", '''
            import tools     # tools.py is somewhere else: ModuleNotFoundError
        ''', '''
            # keep tools.py next to the program (or make a package)
        ''', "Python looks in the program's folder first."),
    ],
    best=[
        "One module, one job; give it a docstring.",
        "Keep modules quiet: definitions only at the top level.",
        "Guard demos and quick tests with if __name__ == \"__main__\".",
        "Use lower_case names that don't clash with standard modules.",
        "Prefix private helpers with _.",
    ],
    summary=[
        "Every .py file is a module named after the file.",
        "Import your own modules like built-in ones.",
        "A module's top-level code runs once, on the first import.",
        "__name__ is \"__main__\" only when the file is run directly.",
        "Good names avoid clashes and show each module's job.",
    ],
    quiz=[
        output(modfiles({"q_tools.py": "def twice(n):\n    return n * 2\n"}).replace("# Setup: this writes the module files for the exercise and lets Python find them here\n", "") + '''import q_tools
print(q_tools.twice(21))
''', ["42", "21", "q_tools.twice(21)"], 0, "The module's function doubles 21.",
            whys={1: "twice doubles it.", 2: "The call is run, not printed as text."}, topic="Importing your own module"),
        output(modfiles({"q_loud.py": "print('loading q_loud')\nX = 1\n"}).replace("# Setup: this writes the module files for the exercise and lets Python find them here\n", "") + '''import q_loud
import q_loud
print(q_loud.X)
''', ["loading q_loud\n1", "loading q_loud\nloading q_loud\n1", "1"], 0, "A module runs once, on the first import.",
            whys={1: "The second import reuses the module.", 2: "The first import runs its print."}, topic="What runs on import"),
        output(modfiles({"q_named.py": "WHO = __name__\n"}).replace("# Setup: this writes the module files for the exercise and lets Python find them here\n", "") + '''import q_named
print(q_named.WHO, __name__)
''', ["q_named __main__", "__main__ __main__", "q_named q_named"], 0, "An imported module's __name__ is its own name.",
            whys={1: "Only the program being run is __main__.", 2: "The running program is __main__."}, topic="if __name__ == \"__main__\""),
        output(modfiles({"q_demo.py": "def sq(n):\n    return n * n\n\nif __name__ == '__main__':\n    print('demo')\n"}).replace("# Setup: this writes the module files for the exercise and lets Python find them here\n", "") + '''from q_demo import sq
print(sq(5))
''', ["25", "demo\n25", "demo"], 0, "The guarded demo doesn't run on import.",
            whys={1: "The demo is guarded.", 2: "sq(5) is printed."}, topic="if __name__ == \"__main__\""),
        choice("What is the module name of the file `shop_tools.py`?", ["shop_tools", "shop_tools.py", "shop", "tools"], 0,
               "The file name without .py.", whys={1: "Leave out .py.", 2: "It's the whole name.", 3: "It's the whole name."}, topic="Making a module"),
        choice("You save your dice program as `random.py` and it does `import random`. What goes wrong?", ["It imports itself instead of the real random module", "Nothing", "Python renames the file", "It deletes the real module"], 0,
               "Your folder comes first on sys.path.", whys={1: "The names clash.", 2: "Python never renames files.", 3: "Nothing is deleted, only hidden."}, topic="Naming and organising"),
        error(modfiles({"q_mods.py": "def hi():\n    return 'hi'\n"}).replace("# Setup: this writes the module files for the exercise and lets Python find them here\n", "") + '''import q_mods
print(hi())
''', 8, "import q_mods only creates the name q_mods.", raises="NameError", topic="Importing your own module"),
        blanks("Complete the module so its demo only runs when the file is run directly.", '''
            def add(a, b):
                return a + b

            if ___ == ___:
                print(add(2, 3))
        ''', ['__name__', '"__main__"', '"main"', "__file__"], ['__name__', '"__main__"'], "if __name__ == \"__main__\":", expect="5", topic="if __name__ == \"__main__\""),
        match([["greetings.py", "A module file"], ["import greetings", "Loads it once"], ["greetings.hello", "A function inside it"], ["_helper", "A private name by convention"]],
              prompt="Match each piece to what it is.", topic="Making a module"),
        arrange("Arrange the lines so the program prints `3.0` after writing and importing its own module.", ["import os, sys", 'with open("q_half.py", "w", encoding="utf-8") as f:', '    f.write("def half(n):\\n    return n / 2\\n")', "sys.path.insert(0, os.getcwd())", "import q_half", "print(q_half.half(6))"],
                "Write the module, let Python find it, import, use.", expect="3.0", topic="Making a module"),
        write("Write `q_wr.py` containing `def triple(n): return n * 3` (with open, as text), put this folder on `sys.path`, import it and print `triple(4)`.", "12", '''
            import os, sys
            with open("q_wr.py", "w", encoding="utf-8") as f:
                f.write("def triple(n):\\n    return n * 3\\n")
            sys.path.insert(0, os.getcwd())
            import q_wr
            print(q_wr.triple(4))
        ''', "Write the file before importing it.", topic="Making a module"),
    ],
    tasks=[
        task("easy", "Say hello", "Import the `greetings` module and print a hello for Sam, a goodbye for Sam, and the module's LANG:\n\n```\nHello, Sam!\nGoodbye, Sam.\nLanguage: English\n```",
             requirements=["Use greetings.hello, greetings.goodbye and greetings.LANG."], constraints=MODC, starter=modfiles({"greetings.py": GREET}),
             solution=modfiles({"greetings.py": GREET}) + 'import greetings\n\nprint(greetings.hello("Sam"))\nprint(greetings.goodbye("Sam"))\nprint("Language:", greetings.LANG)', out="Hello, Sam!\nGoodbye, Sam.\nLanguage: English", tests=[imports("greetings")], hints=["import greetings", "greetings.LANG"]),
        task("easy", "Room area", "Use `from geometry import area_rect, area_circle` to print the area of a 4 × 5 room and a rug of radius 1.5:\n\n```\nRoom: 20\nRug: 7.07\n```",
             requirements=["Use from ... import."], constraints=MODC, starter=modfiles({"geometry.py": GEOM}),
             solution=modfiles({"geometry.py": GEOM}) + 'from geometry import area_rect, area_circle\n\nprint("Room:", area_rect(4, 5))\nprint("Rug:", area_circle(1.5))', out="Room: 20\nRug: 7.07", tests=[T("from import", "'geometry' in _imported() and _has('ImportFrom')", True, hidden=True)], hints=["from geometry import area_rect, area_circle", "Call them without geometry. in front."]),
        task("easy", "Temperature table", "Import `temperature_tools` as `tt` and print each Celsius value in TEMPS in Fahrenheit:\n\n```\n0C = 32.0F\n37C = 98.6F\n100C = 212.0F\n```",
             requirements=["Use the alias tt."], constraints=MODC, starter=modfiles({"temperature_tools.py": TEMPS}) + "TEMPS = [0, 37, 100]\n",
             solution=modfiles({"temperature_tools.py": TEMPS}) + 'import temperature_tools as tt\n\nTEMPS = [0, 37, 100]\nfor c in TEMPS:\n    print(f"{c}C = {round(tt.c_to_f(c), 1)}F")', out="0C = 32.0F\n37C = 98.6F\n100C = 212.0F", tests=[T("alias", "'as tt' in _SOURCE", True, hidden=True)], hints=["import temperature_tools as tt", "round(tt.c_to_f(c), 1)"]),
        task("easy", "Make a module", "Write a module `mathkit.py` (from your code, with open) containing `double(n)` and `square(n)`. Then import it and print `double(21)` and `square(7)`:\n\n```\n42\n49\n```",
             requirements=["Write mathkit.py, then import it."], constraints=MODC, starter=PATHFIX,
             solution=PATHFIX + 'with open("mathkit.py", "w", encoding="utf-8") as f:\n    f.write("def double(n):\\n    return n * 2\\n\\n\\ndef square(n):\\n    return n * n\\n")\n\nimport mathkit\n\nprint(mathkit.double(21))\nprint(mathkit.square(7))',
             out="42\n49", tests=[T("module file", "'def square' in (_file('mathkit.py') or '')", True, hidden=True), imports("mathkit")], hints=["Write the functions as text, with \\n for new lines.", "Import it after the file is written."]),
        task("easy", "Game settings", "Import GAME and MAX_PLAYERS from the `settings` module and print:\n\n```\nSpace Race for up to 4 players\n```",
             requirements=["Use from settings import ..."], constraints=MODC, starter=modfiles({"settings.py": SETTINGS}),
             solution=modfiles({"settings.py": SETTINGS}) + 'from settings import GAME, MAX_PLAYERS\n\nprint(f"{GAME} for up to {MAX_PLAYERS} players")', out="Space Race for up to 4 players", tests=[imports("settings")], hints=["from settings import GAME, MAX_PLAYERS", "An f-string."]),
        task("intermediate", "Import twice", "`noisy.py` prints a message when it loads. Import it twice, then print its VALUE. Notice the message appears once:\n\n```\nnoisy is loading\n7\n```",
             requirements=["Two import lines."], constraints=MODC, starter=modfiles({"noisy.py": NOISY}),
             solution=modfiles({"noisy.py": NOISY}) + "import noisy\nimport noisy\n\nprint(noisy.VALUE)", out="noisy is loading\n7", tests=[T("twice", "_SOURCE.count('import noisy') >= 2", True, hidden=True)], hints=["A module runs only on its first import.", "print(noisy.VALUE)"]),
        task("intermediate", "Guard the demo", "Write `counter.py` (with open) holding `count_vowels(text)` and a demo `print(\"Demo:\", count_vowels(\"education\"))` that only runs when the file is run directly. Import it and print the vowels in `programming`:\n\n```\n3\n```",
             requirements=["Use if __name__ == \"__main__\": in counter.py."], constraints=MODC, starter=PATHFIX,
             solution=PATHFIX + 'with open("counter.py", "w", encoding="utf-8") as f:\n    f.write(\'def count_vowels(text):\\n    return sum(1 for ch in text.lower() if ch in "aeiou")\\n\\n\\nif __name__ == "__main__":\\n    print("Demo:", count_vowels("education"))\\n\')\n\nimport counter\n\nprint(counter.count_vowels("programming"))',
             out="3", tests=[T("guard", "'__main__' in (_file('counter.py') or '')", True, hidden=True), T("vowels", "__import__('counter').count_vowels('AEIOU xyz')", 5, hidden=True)], hints=["The demo goes under if __name__ == \"__main__\": inside counter.py.", "Write the whole module as one string."]),
        task("intermediate", "Unit converter", "Use the `units` module to print 30 cm in inches, 10 inches in cm and 5 km in miles. Then print the module's public names (not starting with `_`):\n\n```\n11.81\n25.4\n3.11\n['cm_to_inch', 'inch_to_cm', 'km_to_miles']\n```",
             requirements=["Use dir()."], constraints=MODC, starter=modfiles({"units.py": UNITS}),
             solution=modfiles({"units.py": UNITS}) + 'import units\n\nprint(units.cm_to_inch(30))\nprint(units.inch_to_cm(10))\nprint(units.km_to_miles(5))\nprint([n for n in dir(units) if not n.startswith("_")])',
             out="11.81\n25.4\n3.11\n['cm_to_inch', 'inch_to_cm', 'km_to_miles']", tests=[T("dir", "_calls('dir') >= 1", True, hidden=True)], hints=["dir(units) lists every name.", "Leave out names starting with _."]),
        task("intermediate", "Read the docs", "Print the docstring of the `textkit` module and of its `shout` function, then use shout:\n\n```\ntextkit.py: small tools for text.\nReturn the text in capitals with an exclamation mark.\nWELL DONE!\n```",
             requirements=["Use __doc__."], constraints=MODC, starter=modfiles({"textkit.py": TEXTKIT}),
             solution=modfiles({"textkit.py": TEXTKIT}) + 'import textkit\n\nprint(textkit.__doc__)\nprint(textkit.shout.__doc__)\nprint(textkit.shout("well done"))', out="textkit.py: small tools for text.\nReturn the text in capitals with an exclamation mark.\nWELL DONE!", tests=[imports("textkit")], hints=["module.__doc__", "textkit.shout.__doc__"]),
        task("intermediate", "Bad lengths", "`units.cm_to_inch` raises ValueError for negative lengths. Convert each value in VALUES, printing `Error: MESSAGE` for bad ones:\n\n```\n2.54 cm = 1.0 in\nError: lengths can't be negative\n100 cm = 39.37 in\n```",
             requirements=["Catch the module's ValueError."], constraints=MODC, starter=modfiles({"units.py": UNITS}) + "VALUES = [2.54, -5, 100]\n",
             solution=modfiles({"units.py": UNITS}) + 'import units\n\nVALUES = [2.54, -5, 100]\nfor cm in VALUES:\n    try:\n        print(f"{cm} cm = {units.cm_to_inch(cm)} in")\n    except ValueError as e:\n        print("Error:", e)',
             out="2.54 cm = 1.0 in\nError: lengths can't be negative\n100 cm = 39.37 in", tests=[imports("units")], hints=["Errors raised inside a module reach your code.", "except ValueError as e:"]),
        task("advanced", "Modules working together", "`basket.py` imports `prices.py`. Use both: print each item in ORDER with its price from `prices.PRICES`, then the total from `basket.total`:\n\n```\ntea: £1.50\ncake: £2.75\ntea: £1.50\nTotal: £5.75\n```",
             requirements=["Import both modules."], constraints=MODC, starter=modfiles({"prices.py": PRICES, "basket.py": BASKET}) + 'ORDER = ["tea", "cake", "tea"]\n',
             solution=modfiles({"prices.py": PRICES, "basket.py": BASKET}) + 'import basket\nimport prices\n\nORDER = ["tea", "cake", "tea"]\nfor item in ORDER:\n    print(f"{item}: £{prices.PRICES[item]:.2f}")\nprint(f"Total: £{basket.total(ORDER):.2f}")',
             out="tea: £1.50\ncake: £2.75\ntea: £1.50\nTotal: £5.75", tests=[imports("basket", "prices")], hints=["import basket and import prices.", "basket.total(ORDER)"]),
        task("advanced", "Generate a config module", "Write `config.py` from CONFIG: one line `NAME = VALUE` per item, using `repr(value)` so strings get quotes. Import it and print its settings:\n\n```\nApp: Notes\nDark mode: True\nFont size: 14\n```",
             requirements=["Write config.py from the dictionary, then import it."], constraints=MODC, starter=PATHFIX + 'CONFIG = {"APP": "Notes", "DARK": True, "FONT_SIZE": 14}\n',
             solution=PATHFIX + 'CONFIG = {"APP": "Notes", "DARK": True, "FONT_SIZE": 14}\nwith open("config.py", "w", encoding="utf-8") as f:\n    for name, value in CONFIG.items():\n        f.write(f"{name} = {value!r}\\n")\n\nimport config\n\nprint("App:", config.APP)\nprint("Dark mode:", config.DARK)\nprint("Font size:", config.FONT_SIZE)',
             out="App: Notes\nDark mode: True\nFont size: 14", tests=[T("config.py", "_file('config.py')", "APP = 'Notes'\nDARK = True\nFONT_SIZE = 14\n", hidden=True)], hints=["f\"{name} = {value!r}\\n\" writes valid Python.", "Import after writing."]),
        task("advanced", "Where is it?", "Write `find_module_file(name)` that returns the path of `name + \".py\"` in the first folder of `sys.path` that has it, or `None`. Print the file name found for `local_tool` and the result for a missing module:\n\n```\nlocal_tool.py\nNone\n```",
             requirements=["Loop over sys.path; use os.path.join and os.path.exists."], constraints=MODC, starter=modfiles({"local_tool.py": "X = 1\n"}),
             solution=modfiles({"local_tool.py": "X = 1\n"}) + 'def find_module_file(name):\n    for folder in sys.path:\n        path = os.path.join(folder, name + ".py")\n        if os.path.exists(path):\n            return path\n    return None\n\n\nprint(os.path.basename(find_module_file("local_tool")))\nprint(find_module_file("nothing_here_xyz"))',
             out="local_tool.py\nNone", tests=[T("found here", "find_module_file('local_tool') == os.path.join(os.getcwd(), 'local_tool.py')", True, hidden=True), T("stdlib", "find_module_file('csv') is not None", True, hidden=True)], hints=["sys.path is a list of folders.", "os.path.join(folder, name + \".py\")"]),
        task("debugging", "Fix: module name typo", "The program imports `randomtools`, but the module is called `random_tools`. Fix the import:\n\n```\nToday: apple\n```",
             requirements=["Keep from ... import pick."], constraints=MODC, starter=modfiles({"random_tools.py": "def pick(items):\n    return items[0]\n"}) + 'from randomtools import pick\n\nprint("Today:", pick(["apple", "pear"]))\n',
             solution=modfiles({"random_tools.py": "def pick(items):\n    return items[0]\n"}) + 'from random_tools import pick\n\nprint("Today:", pick(["apple", "pear"]))', out="Today: apple", hints=["Module names must match file names exactly.", "random_tools"]),
        task("debugging", "Fix: noisy import", "The module this program writes prints a test line whenever it's imported. Guard the test inside the module so the program only prints:\n\n```\n25\n```",
             requirements=["Keep the test, but under the __main__ check."], constraints=MODC, starter=PATHFIX + 'with open("square_tools.py", "w", encoding="utf-8") as f:\n    f.write(\'def square(n):\\n    return n * n\\n\\n\\nprint("Testing:", square(2))\\n\')\n\nimport square_tools\n\nprint(square_tools.square(5))\n',
             solution=PATHFIX + 'with open("square_tools.py", "w", encoding="utf-8") as f:\n    f.write(\'def square(n):\\n    return n * n\\n\\n\\nif __name__ == "__main__":\\n    print("Testing:", square(2))\\n\')\n\nimport square_tools\n\nprint(square_tools.square(5))', out="25",
             tests=[T("kept", "'Testing:' in (_file('square_tools.py') or '')", True, hidden=True)], hints=["Top-level prints run on import.", "if __name__ == \"__main__\": inside the module text."]),
        task("real-world", "Report card", "Use the `grades` module: read marks until `done`, then print each mark with its letter, the average and the letter for the average. Bad input prints `Not a number`:\n\n```\nMark: 72\nMark: 58\nMark: abc\nNot a number\nMark: 64\nMark: done\n72: A\n58: C\n64: B\nAverage: 64.7 (B)\n```",
             requirements=["Use grades.letter and grades.average."], constraints=MODC + INP, stdin="72\n58\nabc\n64\ndone\n", starter=modfiles({"grades.py": GRADES}),
             solution=modfiles({"grades.py": GRADES}) + 'import grades\n\nmarks = []\nwhile True:\n    text = input("Mark: ")\n    if text == "done":\n        break\n    try:\n        marks.append(int(text))\n    except ValueError:\n        print("Not a number")\nfor mark in marks:\n    print(f"{mark}: {grades.letter(mark)}")\navg = grades.average(marks)\nprint(f"Average: {avg} ({grades.letter(avg)})")',
             out="Mark: 72\nMark: 58\nMark: abc\nNot a number\nMark: 64\nMark: done\n72: A\n58: C\n64: B\nAverage: 64.7 (B)", sample_lines=2,
             tests=[T("one", "run_program('45\\ndone\\n').split(chr(10))[-2:]", ["45: F", "Average: 45.0 (F)"], hidden=True), imports("grades")], hints=["Collect the marks first.", "grades.average(marks), then grades.letter(avg)."]),
    ],
    challenge=challenge("Intermediate", "Word tools",
        "Write `wordtools.py` (with open) with `count_words(text)` and `longest_word(text)` (the first longest). Import it and use it on SENTENCE:\n\n```\nWords: 9\nLongest: elephants\n```",
        requirements=["Write the module, then import it."], constraints=MODC, starter=PATHFIX + 'SENTENCE = "the big grey elephants walked slowly to the river"\n',
        solution=PATHFIX + 'SENTENCE = "the big grey elephants walked slowly to the river"\nwith open("wordtools.py", "w", encoding="utf-8") as f:\n    f.write("def count_words(text):\\n    return len(text.split())\\n\\n\\ndef longest_word(text):\\n    return max(text.split(), key=len)\\n")\n\nimport wordtools\n\nprint("Words:", wordtools.count_words(SENTENCE))\nprint("Longest:", wordtools.longest_word(SENTENCE))',
        out="Words: 9\nLongest: elephants", tests=[T("module", "__import__('wordtools').longest_word('a bb cc')", "bb", hidden=True)],
        hints=["max(words, key=len) gives the first longest.", "Import after writing the file."]),
)

SHOP = {
    "shop/__init__.py": '"""shop: a tiny shop package."""\nfrom .prices import price_of\n\nVERSION = "1.0"\n',
    "shop/prices.py": 'PRICES = {"tea": 1.5, "cake": 2.75, "soup": 3.2}\n\n\ndef price_of(item):\n    return PRICES[item]\n',
    "shop/basket.py": 'from .prices import price_of\n\n\ndef total(items):\n    return round(sum(price_of(item) for item in items), 2)\n',
}
ZOO = {
    "zoo/__init__.py": "",
    "zoo/animals/__init__.py": "",
    "zoo/animals/cats.py": 'def sound():\n    return "purr"\n\nNAMES = ["lion", "tiger", "lynx"]\n',
    "zoo/animals/birds.py": 'def sound():\n    return "tweet"\n',
}
LIBRARY = {
    "library/__init__.py": '"""library: books and searching."""\n',
    "library/books.py": 'BOOKS = [\n    {"title": "Wonder", "author": "Palacio", "year": 2012},\n    {"title": "Matilda", "author": "Dahl", "year": 1988},\n    {"title": "The BFG", "author": "Dahl", "year": 1982},\n    {"title": "Holes", "author": "Sachar", "year": 1998},\n]\n',
    "library/search.py": 'from .books import BOOKS\n\n\ndef by_author(name):\n    return [b["title"] for b in BOOKS if b["author"].lower() == name.lower()]\n\n\ndef before(year):\n    return [b["title"] for b in BOOKS if b["year"] < year]\n',
}

L4 = lesson(
    title="Packages",
    minutes=40,
    objectives=[
        "Explain what a package is: a folder of modules.",
        "Know what `__init__.py` does.",
        "Import modules and names from packages with dotted paths.",
        "Use relative imports inside a package.",
        "Lay out a small project as a package.",
    ],
    intro=P("""
        Modules organise functions into files. When you have many modules, you organise the **files** into folders. A folder of modules is a **package**.

        You've met packages already without noticing: `os.path` is the `path` module inside the `os` package, and libraries like pandas are packages with hundreds of modules.
    """),
    definition=P("""
        A **package** is a folder of modules, usually with an `__init__.py` file:

        ```
        shop/
            __init__.py
            prices.py
            basket.py
        ```

        You import its parts with dots: `import shop.prices` or `from shop.basket import total`.
    """),
    why=P("""
        - **Scale**: big programs stay navigable.
        - **Namespaces**: `shop.prices` and `school.prices` can't clash.
        - **Sharing**: packages are what pip installs (next lesson).
    """),
    how=P("""
        1. Make a folder, e.g. `shop`, next to your program.
        2. Add `__init__.py` (it can be empty). It runs when the package is first imported.
        3. Put modules in the folder: `shop/prices.py`.
        4. Import with dots: `from shop.prices import price_of`.
        5. Inside the package, modules import each other with relative imports: `from .prices import price_of`.
    """),
    syntax=dict(
        code=D('''
            # shop/__init__.py
            from .prices import price_of

            # shop/prices.py
            PRICES = {"tea": 1.5}
            def price_of(item):
                return PRICES[item]

            # main.py
            from shop.prices import PRICES
            import shop
            print(shop.price_of("tea"), PRICES)
        '''),
        notes=[
            "The package's start-up file.",
            "Make price_of available as shop.price_of.",
            "A module inside the package.",
            "Some data.",
            "A function.",
            "It looks up a price.",
            "The program using the package.",
            "A dotted import.",
            "Import the package itself.",
            "1.5 {'tea': 1.5}",
        ],
    ),
    explanation=[
        dict(heading="What a package is", body=P("""
            A folder that Python treats as a module containing other modules. Its name is the folder name; its modules are reached with dots: `shop.prices`, `shop.basket`.

            Packages can contain packages too: `zoo.animals.cats`.
        """)),
        dict(heading="__init__.py", body=P("""
            `__init__.py` marks the folder as a regular package and runs on the first import of the package. Use it for:

            - a docstring describing the package,
            - shortcuts: `from .prices import price_of` lets users write `shop.price_of`,
            - package-wide constants like `VERSION`.

            It can be empty.
        """)),
        dict(heading="Importing from packages", body=P("""
            ```
            import shop.prices                 # use shop.prices.price_of
            from shop import prices            # use prices.price_of
            from shop.prices import price_of   # use price_of
            import shop.prices as sp           # use sp.price_of
            ```
        """)),
        dict(heading="Relative imports", body=P("""
            Inside a package, a dot means "this package":

            ```
            # shop/basket.py
            from .prices import price_of     # shop/prices.py
            from . import prices              # the same module
            ```

            Relative imports only work **inside** packages. In your main program, use the full name.
        """)),
        dict(heading="Organising a project", body=P("""
            ```
            my_game/
                main.py           # starts the program
                game/
                    __init__.py
                    board.py
                    players.py
                    scores.py
            ```

            Keep `main.py` short: it imports the package and starts things.
        """)),
    ],
    examples=[
        example("A first package", '''
            # Setup: make the folder and its files (normally in your editor)
            import os, sys
            os.makedirs("kit", exist_ok=True)
            with open("kit/__init__.py", "w", encoding="utf-8") as f:
                f.write("")
            with open("kit/maths.py", "w", encoding="utf-8") as f:
                f.write("def double(n):\\n    return n * 2\\n")
            sys.path.insert(0, os.getcwd())

            import kit.maths
            print(kit.maths.double(8))
        ''', "16", [
            "Setup only.",
            "Tools for the setup.",
            "The package folder.",
            "Create __init__.py...",
            "...empty is fine.",
            "Create a module inside it...",
            "...with one function.",
            "Let Python find the package.",
            "Import with a dot.",
            "package.module.function",
        ]),
        example("Three ways to import", '''
            # Setup: the kit package with a maths module
            import os, sys
            os.makedirs("kit", exist_ok=True)
            with open("kit/maths.py", "w", encoding="utf-8") as f:
                f.write("def double(n):\\n    return n * 2\\n")
            sys.path.insert(0, os.getcwd())

            import kit.maths
            from kit import maths
            from kit.maths import double
            print(kit.maths.double(1), maths.double(2), double(3))
        ''', "2 4 6", [
            "Setup only.",
            "Tools for the setup.",
            "The folder.",
            "A module in it...",
            "...with a function.",
            "Let Python find it.",
            "The full path.",
            "Just the module.",
            "Just the function.",
            "All three reach the same function.",
        ]),
        example("__init__.py runs first", '''
            # Setup: a package whose __init__.py prints and makes a shortcut
            import os, sys
            os.makedirs("pets", exist_ok=True)
            with open("pets/__init__.py", "w", encoding="utf-8") as f:
                f.write('print("pets package loaded")\\nfrom .dogs import bark\\n')
            with open("pets/dogs.py", "w", encoding="utf-8") as f:
                f.write('def bark():\\n    return "Woof!"\\n')
            sys.path.insert(0, os.getcwd())

            import pets
            print(pets.bark())
        ''', "pets package loaded\nWoof!", [
            "Setup only.",
            "Tools for the setup.",
            "The folder.",
            "Open __init__.py...",
            "...a message and a shortcut using a relative import.",
            "Open a module...",
            "...with a function.",
            "Let Python find it.",
            "Importing the package runs __init__.py.",
            "The shortcut works: pets.bark.",
        ]),
        example("Relative imports between modules", '''
            # Setup: two modules in one package, one using the other
            import os, sys
            os.makedirs("cafe", exist_ok=True)
            with open("cafe/menu.py", "w", encoding="utf-8") as f:
                f.write('PRICES = {"tea": 1.5, "cake": 2.75}\\n')
            with open("cafe/till.py", "w", encoding="utf-8") as f:
                f.write("from .menu import PRICES\\n\\ndef total(items):\\n    return sum(PRICES[i] for i in items)\\n")
            sys.path.insert(0, os.getcwd())

            from cafe.till import total
            print(total(["tea", "cake", "tea"]))
        ''', "5.75", [
            "Setup only.",
            "Tools for the setup.",
            "The folder.",
            "Open a menu module...",
            "...with prices.",
            "Open a till module...",
            "...that imports the menu with a dot.",
            "Let Python find the package.",
            "Import the till's function.",
            "It uses the menu behind the scenes.",
        ]),
        example("Packages inside packages", '''
            # Setup: zoo/animals/cats.py
            import os, sys
            os.makedirs("zoo/animals", exist_ok=True)
            with open("zoo/animals/cats.py", "w", encoding="utf-8") as f:
                f.write('def sound():\\n    return "purr"\\n')
            sys.path.insert(0, os.getcwd())

            from zoo.animals import cats
            print(cats.__name__, cats.sound())
        ''', "zoo.animals.cats purr", [
            "Setup only.",
            "Tools for the setup.",
            "A folder inside a folder.",
            "Open a module in the inner folder...",
            "...with a function.",
            "Let Python find it.",
            "Two dots: package, subpackage, module.",
            "Its full dotted name, and the function.",
        ]),
    ],
    applications=[
        dict(title="Libraries", body="pandas, requests and flask are packages of many modules."),
        dict(title="Games", body="A game package with board, players and scores modules."),
        dict(title="Websites", body="Web projects split routes, models and templates into packages."),
        dict(title="Your own tools", body="Group the helpers you reuse into one package."),
    ],
    comparison=dict(
        title="Module versus package",
        intro="Both are imported the same way.",
        columns=["", "Module", "Package"],
        rows=[
            ["Is a", "file (shop.py)", "folder (shop/)"],
            ["Contains", "functions, constants, classes", "modules and subpackages"],
            ["Start-up code", "the whole file", "__init__.py"],
            ["Import", "import shop", "import shop.prices"],
        ],
    ),
    mistakes=[
        mistake("A relative import in the main program", '''
            # main.py
            from .prices import price_of     # ImportError: no parent package
        ''', '''
            # main.py
            from shop.prices import price_of
        ''', "Relative imports only work inside a package."),
        mistake("Forgetting the package name", '''
            import prices        # ModuleNotFoundError: it's inside shop/
        ''', '''
            from shop import prices
        ''', "Modules in a package are reached through the package."),
        mistake("Slashes instead of dots", '''
            import shop/prices
        ''', '''
            import shop.prices
        ''', "Imports use dots."),
        mistake("Doing too much in __init__.py", '''
            # shop/__init__.py
            data = load_everything()     # slow, runs on every import
        ''', '''
            # shop/__init__.py
            from .prices import price_of
        ''', "Keep __init__.py light: docstring, shortcuts, constants."),
    ],
    best=[
        "Give packages short, lower-case names.",
        "Keep __init__.py small.",
        "Use relative imports between modules of the same package.",
        "Use full dotted names in your main program.",
        "Keep main.py tiny: import, then start.",
    ],
    summary=[
        "A package is a folder of modules.",
        "__init__.py runs on the first import of the package.",
        "Dotted imports reach modules inside packages.",
        "from .module import name is a relative import inside a package.",
        "Packages can hold packages.",
    ],
    quiz=[
        output(modfiles({"qp/__init__.py": "", "qp/m.py": "X = 5\n"}).replace("# Setup: this writes the module files for the exercise and lets Python find them here\n", "") + '''from qp import m
print(m.X * 2)
''', ["10", "5", "55"], 0, "from qp import m gives the module m.",
            whys={1: "X is doubled.", 2: "X is a number, not text."}, topic="Importing from packages"),
        output(modfiles({"qp2/__init__.py": "print('init ran')\n", "qp2/a.py": "Y = 1\n"}).replace("# Setup: this writes the module files for the exercise and lets Python find them here\n", "") + '''import qp2.a
print(qp2.a.Y)
''', ["init ran\n1", "1", "1\ninit ran"], 0, "The package's __init__.py runs before its module.",
            whys={1: "__init__.py runs too.", 2: "__init__.py runs first."}, topic="__init__.py"),
        output(modfiles({"qp3/__init__.py": "", "qp3/b.py": "N = 1\n"}).replace("# Setup: this writes the module files for the exercise and lets Python find them here\n", "") + '''import qp3.b
print(qp3.b.__name__)
''', ["qp3.b", "b", "__main__"], 0, "A module in a package has a dotted name.",
            whys={1: "It includes the package.", 2: "It's imported, not run."}, topic="What a package is"),
        output(modfiles({"qp4/__init__.py": "", "qp4/data.py": "NUMS = [1, 2, 3]\n", "qp4/calc.py": "from .data import NUMS\n\ndef total():\n    return sum(NUMS)\n"}).replace("# Setup: this writes the module files for the exercise and lets Python find them here\n", "") + '''from qp4.calc import total
print(total())
''', ["6", "[1, 2, 3]", "ImportError"], 0, "calc imports data with a relative import.",
            whys={1: "total adds them.", 2: "Relative imports work inside a package."}, topic="Relative imports"),
        choice("What is a package?", ["A folder of modules", "A single .py file", "A zip file of Python", "A function inside a module"], 0,
               "Modules go in files; packages are folders of them.", whys={1: "That's a module.", 2: "Not in this course.", 3: "Functions live in modules."}, topic="What a package is"),
        choice("Inside `shop/basket.py`, how do you import `price_of` from `shop/prices.py`?", ["from .prices import price_of", "from prices import price_of", "import ./prices", "from shop/prices import price_of"], 0,
               "A dot means this package.", whys={1: "prices alone isn't on the path.", 2: "Imports don't use slashes.", 3: "Use dots, not slashes."}, topic="Relative imports"),
        error(modfiles({"qp5/__init__.py": "", "qp5/tools.py": "def go():\n    return 1\n"}).replace("# Setup: this writes the module files for the exercise and lets Python find them here\n", "") + '''import tools
print(tools.go())
''', 11, "tools lives inside the qp5 package.", raises="ModuleNotFoundError", topic="Importing from packages"),
        blanks("Complete the import so the program prints `purr`.", modfiles({"qz/__init__.py": "", "qz/cats.py": "def sound():\n    return 'purr'\n"}).replace("# Setup: this writes the module files for the exercise and lets Python find them here\n", "") + '''___ qz.cats ___ sound
print(sound())
''', ["from", "import", "include", "using"], ["from", "import"], "from qz.cats import sound", expect="purr", topic="Importing from packages"),
        match([["__init__.py", "Runs when the package is imported"], ["shop.prices", "A module inside a package"], ["from .prices import x", "A relative import"], ["main.py", "Starts the program"]],
              prompt="Match each piece to its role.", topic="Organising a project"),
        arrange("Arrange the lines so the program prints `8`.", ["import os, sys", 'os.makedirs("qk", exist_ok=True)', 'with open("qk/m.py", "w", encoding="utf-8") as f:', '    f.write("def four():\\n    return 4\\n")', "sys.path.insert(0, os.getcwd())", "from qk.m import four", "print(four() * 2)"],
                "Folder, module, path, import, use.", expect="8", topic="Organising a project"),
        write("Make a package folder `qw` with an empty `__init__.py` and a module `qw/hi.py` holding `def hi(): return \"hi\"`. Put this folder on sys.path, then print `hi()` imported with `from qw.hi import hi`.", "hi", '''
            import os, sys
            os.makedirs("qw", exist_ok=True)
            with open("qw/__init__.py", "w", encoding="utf-8") as f:
                f.write("")
            with open("qw/hi.py", "w", encoding="utf-8") as f:
                f.write('def hi():\\n    return "hi"\\n')
            sys.path.insert(0, os.getcwd())
            from qw.hi import hi
            print(hi())
        ''', "Folder, files, path, then import.", topic="__init__.py"),
    ],
    tasks=[
        task("easy", "Price check", "Use `from shop import prices` to print the price of cake:\n\n```\nCake: £2.75\n```",
             requirements=["from shop import prices"], constraints=MODC, starter=modfiles(SHOP),
             solution=modfiles(SHOP) + 'from shop import prices\n\nprint(f"Cake: £{prices.PRICES[\'cake\']:.2f}")', out="Cake: £2.75", tests=[imports("shop")], hints=["prices is a module inside shop.", "prices.PRICES[\"cake\"]"]),
        task("easy", "Full dotted name", "Use `import shop.prices` and call `shop.prices.price_of` for soup:\n\n```\n3.2\n```",
             requirements=["Use the full dotted name."], constraints=MODC, starter=modfiles(SHOP),
             solution=modfiles(SHOP) + 'import shop.prices\n\nprint(shop.prices.price_of("soup"))', out="3.2", tests=[imports("shop.prices")], hints=["import shop.prices", "shop.prices.price_of(\"soup\")"]),
        task("easy", "Import a function", "Import just `total` from `shop.basket` and print the total of tea and soup:\n\n```\n4.7\n```",
             requirements=["from shop.basket import total"], constraints=MODC, starter=modfiles(SHOP),
             solution=modfiles(SHOP) + 'from shop.basket import total\n\nprint(total(["tea", "soup"]))', out="4.7", tests=[imports("shop.basket")], hints=["from shop.basket import total", "total([\"tea\", \"soup\"])"]),
        task("easy", "Package shortcuts", "`shop/__init__.py` defines VERSION and a shortcut to price_of. Use `import shop` only:\n\n```\nshop 1.0\ntea costs 1.5\n```",
             requirements=["Only import shop."], constraints=MODC, starter=modfiles(SHOP),
             solution=modfiles(SHOP) + 'import shop\n\nprint("shop", shop.VERSION)\nprint("tea costs", shop.price_of("tea"))', out="shop 1.0\ntea costs 1.5", tests=[T("only shop", "_imported() & {'shop', 'shop.prices', 'shop.basket'} == {'shop'}", True, hidden=True)], hints=["__init__.py's names become shop.NAME.", "shop.price_of(\"tea\")"]),
        task("easy", "Inside the folder", "Print whether `shop/__init__.py` exists and the sorted `.py` files in the shop folder:\n\n```\nRegular package: True\n['__init__.py', 'basket.py', 'prices.py']\n```",
             requirements=["Use os.path.exists and os.listdir."], constraints=MODC, starter=modfiles(SHOP),
             solution=modfiles(SHOP) + 'print("Regular package:", os.path.exists("shop/__init__.py"))\nprint(sorted(name for name in os.listdir("shop") if name.endswith(".py")))', out="Regular package: True\n['__init__.py', 'basket.py', 'prices.py']", tests=[T("listdir", "_calls('listdir') >= 1", True, hidden=True)], hints=["A package is just a folder.", "Filter names ending in .py and sort them."]),
        task("intermediate", "Relative imports at work", "`shop/basket.py` gets prices through a relative import. Print the total for each order in ORDERS using `shop.basket.total`:\n\n```\nOrder 1: £4.25\nOrder 2: £6.40\nOrder 3: £0.00\n```",
             requirements=["Use shop.basket."], constraints=MODC, starter=modfiles(SHOP) + 'ORDERS = [["tea", "cake"], ["soup", "soup"], []]\n',
             solution=modfiles(SHOP) + 'from shop import basket\n\nORDERS = [["tea", "cake"], ["soup", "soup"], []]\nfor n, order in enumerate(ORDERS, start=1):\n    print(f"Order {n}: £{basket.total(order):.2f}")', out="Order 1: £4.25\nOrder 2: £6.40\nOrder 3: £0.00", tests=[imports("shop")], hints=["from shop import basket", "basket.total(order)"]),
        task("intermediate", "Build a package", "Make the package `games` (with open): an empty `games/__init__.py` and `games/dice.py` with `describe(sides)` returning `A SIDES-sided die`. Import and use it:\n\n```\nA 6-sided die\nA 20-sided die\n```",
             requirements=["Create the folder and both files, then import."], constraints=MODC, starter=PATHFIX,
             solution=PATHFIX + 'os.makedirs("games", exist_ok=True)\nwith open("games/__init__.py", "w", encoding="utf-8") as f:\n    f.write("")\nwith open("games/dice.py", "w", encoding="utf-8") as f:\n    f.write(\'def describe(sides):\\n    return f"A {sides}-sided die"\\n\')\n\nfrom games.dice import describe\n\nprint(describe(6))\nprint(describe(20))',
             out="A 6-sided die\nA 20-sided die", tests=[T("files", "os.path.exists('games/__init__.py') and os.path.exists('games/dice.py')", True, hidden=True)], hints=["os.makedirs(\"games\", exist_ok=True)", "Write both files before importing."]),
        task("intermediate", "Zoo sounds", "The `zoo` package has a subpackage `animals` with `cats` and `birds` modules. Print each module's dotted name and sound, then the cat NAMES:\n\n```\nzoo.animals.cats: purr\nzoo.animals.birds: tweet\nlion, tiger, lynx\n```",
             requirements=["Import both modules from zoo.animals."], constraints=MODC, starter=modfiles(ZOO),
             solution=modfiles(ZOO) + 'from zoo.animals import cats, birds\n\nfor module in [cats, birds]:\n    print(f"{module.__name__}: {module.sound()}")\nprint(", ".join(cats.NAMES))', out="zoo.animals.cats: purr\nzoo.animals.birds: tweet\nlion, tiger, lynx", tests=[imports("zoo.animals")], hints=["from zoo.animals import cats, birds", "module.__name__ gives the dotted name."]),
        task("intermediate", "Package docs", "Print the docstring of the `library` package, then each book from `library.books.BOOKS` as `TITLE (YEAR)`:\n\n```\nlibrary: books and searching.\nWonder (2012)\nMatilda (1988)\nThe BFG (1982)\nHoles (1998)\n```",
             requirements=["Use __doc__ and library.books."], constraints=MODC, starter=modfiles(LIBRARY),
             solution=modfiles(LIBRARY) + 'import library\nfrom library.books import BOOKS\n\nprint(library.__doc__)\nfor book in BOOKS:\n    print(f"{book[\'title\']} ({book[\'year\']})")', out="library: books and searching.\nWonder (2012)\nMatilda (1988)\nThe BFG (1982)\nHoles (1998)", tests=[imports("library")], hints=["The package docstring is in __init__.py.", "from library.books import BOOKS"]),
        task("intermediate", "Search the library", "Use `library.search` to print Dahl's books and the books from before 1990:\n\n```\nDahl: Matilda, The BFG\nBefore 1990: Matilda, The BFG\n```",
             requirements=["Use by_author and before."], constraints=MODC, starter=modfiles(LIBRARY),
             solution=modfiles(LIBRARY) + 'from library import search\n\nprint("Dahl:", ", ".join(search.by_author("dahl")))\nprint("Before 1990:", ", ".join(search.before(1990)))', out="Dahl: Matilda, The BFG\nBefore 1990: Matilda, The BFG", tests=[imports("library")], hints=["from library import search", "\", \".join(list)"]),
        task("advanced", "Package from a plan", "Write every file in PLAN (a dictionary of path to text), making folders as needed. Then import `tools.text` and `tools.numbers` and use them:\n\n```\nHELLO\n15\n```",
             requirements=["Use os.makedirs with os.path.dirname."], constraints=MODC, starter=PATHFIX + 'PLAN = {\n    "tools/__init__.py": "",\n    "tools/text.py": "def loud(s):\\n    return s.upper()\\n",\n    "tools/numbers.py": "def add_all(nums):\\n    return sum(nums)\\n",\n}\n',
             solution=PATHFIX + 'PLAN = {\n    "tools/__init__.py": "",\n    "tools/text.py": "def loud(s):\\n    return s.upper()\\n",\n    "tools/numbers.py": "def add_all(nums):\\n    return sum(nums)\\n",\n}\nfor path, text in PLAN.items():\n    os.makedirs(os.path.dirname(path), exist_ok=True)\n    with open(path, "w", encoding="utf-8") as f:\n        f.write(text)\n\nfrom tools import text, numbers\n\nprint(text.loud("hello"))\nprint(numbers.add_all([4, 5, 6]))',
             out="HELLO\n15", tests=[T("files", "all(os.path.exists(p) for p in PLAN)", True, hidden=True)], hints=["os.path.dirname(\"tools/text.py\") is \"tools\".", "Write all files before importing."]),
        task("advanced", "Plugin loader", "The `plugins` package has one module per plugin, each with `run()`. Use `importlib.import_module(\"plugins.\" + name)` to load each name in ENABLED and print its result:\n\n```\nhello: Hello from a plugin\nupper: SHOUTING\nreverse: desrever\n```",
             requirements=["Load the modules by name with importlib."], constraints=MODC,
             starter=modfiles({"plugins/__init__.py": "", "plugins/hello.py": "def run():\n    return 'Hello from a plugin'\n", "plugins/upper.py": "def run():\n    return 'shouting'.upper()\n", "plugins/reverse.py": "def run():\n    return 'reversed'[::-1]\n"}) + 'ENABLED = ["hello", "upper", "reverse"]\n',
             solution=modfiles({"plugins/__init__.py": "", "plugins/hello.py": "def run():\n    return 'Hello from a plugin'\n", "plugins/upper.py": "def run():\n    return 'shouting'.upper()\n", "plugins/reverse.py": "def run():\n    return 'reversed'[::-1]\n"}) + 'ENABLED = ["hello", "upper", "reverse"]\nfor name in ENABLED:\n    plugin = importlib.import_module("plugins." + name)\n    print(f"{name}: {plugin.run()}")',
             out="hello: Hello from a plugin\nupper: SHOUTING\nreverse: desrever", tests=[T("import_module", "_calls('import_module') >= 1", True, hidden=True)], hints=["importlib.import_module takes the dotted name as a string.", "It returns the module."]),
        task("advanced", "Package tree", "Print the `library` package as a tree: folder names end with `/`, contents are indented 4 spaces per level, everything sorted, `__pycache__` left out:\n\n```\nlibrary/\n    __init__.py\n    books.py\n    search.py\n```",
             requirements=["Write a recursive function using os.listdir and os.path.isdir."], constraints=MODC, starter=modfiles(LIBRARY),
             solution=modfiles(LIBRARY) + 'def tree(path, depth=0):\n    print("    " * depth + os.path.basename(path) + "/")\n    for name in sorted(os.listdir(path)):\n        if name == "__pycache__":\n            continue\n        full = os.path.join(path, name)\n        if os.path.isdir(full):\n            tree(full, depth + 1)\n        else:\n            print("    " * (depth + 1) + name)\n\n\ntree("library")',
             out="library/\n    __init__.py\n    books.py\n    search.py", tests=[T("nested", "(os.makedirs('t_x/inner', exist_ok=True), open('t_x/inner/a.py', 'w').close(), open('t_x/b.py', 'w').close(), output_of(tree, 't_x'))[3]", "t_x/\n    b.py\n    inner/\n        a.py", hidden=True)], hints=["The function calls itself for folders.", "\"    \" * depth indents."]),
        task("debugging", "Fix: relative import in main", "The main program uses a relative import, which only works inside packages. Use the full name instead:\n\n```\n2.75\n```",
             requirements=["Import from shop.prices."], constraints=MODC, starter=modfiles(SHOP) + 'from .prices import price_of\n\nprint(price_of("cake"))\n',
             solution=modfiles(SHOP) + 'from shop.prices import price_of\n\nprint(price_of("cake"))', out="2.75", hints=["The dot means \"this package\", but main isn't in one.", "from shop.prices import price_of"]),
        task("debugging", "Fix: wrong path", "The program imports `price` from `shop`, but the function is `price_of` in `shop.prices`... and `shop.basket` is spelt `shop.baskets`. Fix both imports:\n\n```\n1.5\n4.25\n```",
             requirements=["Fix the two import lines."], constraints=MODC, starter=modfiles(SHOP) + 'from shop.prices import price\nfrom shop.baskets import total\n\nprint(price("tea"))\nprint(total(["tea", "cake"]))\n',
             solution=modfiles(SHOP) + 'from shop.prices import price_of\nfrom shop.basket import total\n\nprint(price_of("tea"))\nprint(total(["tea", "cake"]))', out="1.5\n4.25", hints=["Look at the file names in the setup.", "price_of, and basket without s."]),
        task("real-world", "Library desk", "Commands until `quit`, using the `library` package: `author NAME` lists that author's titles (or `None found`), `before YEAR` lists older titles, anything else prints `Unknown command`:\n\n```\n> author dahl\nMatilda, The BFG\n> author smith\nNone found\n> before 2000\nMatilda, The BFG, Holes\n> borrow\nUnknown command\n> quit\n```",
             requirements=["Use library.search."], constraints=MODC + INP, stdin="author dahl\nauthor smith\nbefore 2000\nborrow\nquit\n", starter=modfiles(LIBRARY),
             solution=modfiles(LIBRARY) + 'from library import search\n\nwhile True:\n    parts = input("> ").split(maxsplit=1)\n    if parts == ["quit"]:\n        break\n    if len(parts) == 2 and parts[0] == "author":\n        found = search.by_author(parts[1])\n    elif len(parts) == 2 and parts[0] == "before" and parts[1].isdigit():\n        found = search.before(int(parts[1]))\n    else:\n        print("Unknown command")\n        continue\n    print(", ".join(found) if found else "None found")',
             out="> author dahl\nMatilda, The BFG\n> author smith\nNone found\n> before 2000\nMatilda, The BFG, Holes\n> borrow\nUnknown command\n> quit", sample_lines=2,
             tests=[T("before", "run_program('before 1985\\nbefore x\\nquit\\n').split(chr(10))[1:4]", ["The BFG", "> before x", "Unknown command"], hidden=True)], hints=["split(maxsplit=1) separates the command from its value.", "\", \".join(found) if found else \"None found\""]),
    ],
    challenge=challenge("Intermediate", "Shop receipt",
        "Use the `shop` package to print a receipt for ORDER: each item and price, then the total from `shop.basket` and the package version:\n\n```\ntea   £1.50\ncake  £2.75\nsoup  £3.20\nTotal £7.45\n(shop 1.0)\n```",
        requirements=["Use shop.price_of, shop.basket.total and shop.VERSION."], constraints=MODC, starter=modfiles(SHOP) + 'ORDER = ["tea", "cake", "soup"]\n',
        solution=modfiles(SHOP) + 'import shop\nfrom shop import basket\n\nORDER = ["tea", "cake", "soup"]\nfor item in ORDER:\n    print(f"{item:<6}£{shop.price_of(item):.2f}")\nprint(f"{\'Total\':<6}£{basket.total(ORDER):.2f}")\nprint(f"(shop {shop.VERSION})")',
        out="tea   £1.50\ncake  £2.75\nsoup  £3.20\nTotal £7.45\n(shop 1.0)", tests=[imports("shop")], hints=["f\"{item:<6}\" pads to 6 characters.", "basket.total(ORDER)"]),
)

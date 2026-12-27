"""Module 14, lessons 7-8: Type hints and Dataclasses."""
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD

ANN = "__annotations__"


def names(expr):
    """Test expression: the names of a function's annotation types, in order."""
    return f"[getattr(t, '__name__', str(t)) for t in {expr}.__annotations__.values()]"


L7 = lesson(
    title="Type hints",
    minutes=40,
    objectives=[
        "Annotate variables, parameters and return values.",
        "Use built-in types such as int, str, float and bool in hints.",
        "Write optional and union types with `|` and None.",
        "Write hints for lists, dictionaries, tuples and sets.",
        "Explain what hints do and don't do at run time.",
    ],
    intro=P("""
        Look at `def total(items, discount):`. Is `items` a list of prices or a dictionary? Is `discount` 10 or 0.1? You'd have to read the whole function to find out.

        **Type hints** write the answer into the code: `def total(items: list[float], discount: float) -> float:`. Editors use them to warn you about mistakes and suggest code, tools such as mypy check whole projects with them, and anyone reading the function knows what to pass.
    """),
    definition=P("""
        A **type hint** (or annotation) is a note after a name saying what type of value it should hold:

        ```
        age: int = 12

        def greet(name: str, times: int = 1) -> str:
            return ("Hi " + name + "! ") * times
        ```

        `: type` follows a variable or parameter; `-> type` gives the return type. Python itself **doesn't enforce** hints; they're for people and tools.
    """),
    why=P("""
        - **Readable code**: a function's signature explains how to use it.
        - **Fewer bugs**: editors and checkers such as mypy spot wrong types before you run anything.
        - **Better tools**: autocomplete knows what methods a value has.
    """),
    how=P("""
        1. Put `: type` after each parameter and `-> type` before the colon of a def.
        2. Use built-in types: `int`, `float`, `str`, `bool`, `None`.
        3. For collections, say what's inside: `list[str]`, `dict[str, int]`, `tuple[int, int]`.
        4. For "this or that", use `|`: `int | None`, `str | float`.
        5. Remember the program runs the same with or without hints.
    """),
    syntax=dict(
        code=D('''
            def average(scores: list[int], places: int = 1) -> float:
                return round(sum(scores) / len(scores), places)

            best: int | None = None
            print(average([7, 8, 10]))
            print(average.__annotations__["return"].__name__)
        '''),
        notes=[
            "A list of ints, an int with a default, returning a float.",
            "The body is unchanged by hints.",
            "A variable that can be an int or None.",
            "8.3",
            "Hints are stored in __annotations__: float",
        ],
    ),
    explanation=[
        dict(heading="Annotating variables and functions", body=P("""
            ```
            count: int = 0
            name: str = "Ana"

            def area(width: float, height: float) -> float:
                return width * height

            def show(message: str) -> None:     # returns nothing
                print(message)
            ```

            Hints go after the name and before any default: `times: int = 1`.
        """)),
        dict(heading="Built-in types in hints", body=P("""
            Any class works as a hint: `int`, `float`, `str`, `bool`, and your own classes too:

            ```
            def make_account(owner: str, balance: float = 0.0) -> Account:
                ...
            ```

            An `int` is accepted where `float` is hinted, since whole numbers are fine as amounts.
        """)),
        dict(heading="Optional and union types", body=P("""
            `|` means "either":

            ```
            def find(name: str) -> dict | None:    # a dict, or None if not found
                ...

            def parse(value: str | int) -> int:
                return int(value)
            ```

            `X | None` is so common it has a name: an **optional** value. (Older code writes `Optional[X]` and `Union[X, Y]` from the `typing` module.)
        """)),
        dict(heading="Hints for collections", body=P("""
            | Hint | Means |
            |---|---|
            | `list[int]` | a list of ints |
            | `dict[str, float]` | keys are str, values are float |
            | `tuple[str, int]` | exactly two items: a str, then an int |
            | `tuple[int, ...]` | any number of ints |
            | `set[str]` | a set of strings |
            | `list[dict[str, int]]` | a list of dictionaries |
        """)),
        dict(heading="What hints do and don't do", body=P("""
            Hints are stored but **not checked** when the program runs:

            ```
            def double(n: int) -> int:
                return n * 2

            double("ha")     # 'haha': no error!
            ```

            A checker like **mypy** reads the code without running it and reports `double("ha")` as a mistake. If you need a real check at run time, use `isinstance` and raise an error yourself.
        """)),
    ],
    examples=[
        example("Annotated functions", '''
            def area(width: float, height: float) -> float:
                return width * height

            def label(name: str, price: float) -> str:
                return f"{name}: £{price:.2f}"

            print(area(3, 4.5))
            print(label("Tea", 1.5))
        ''', "13.5\nTea: £1.50", [
            "Two floats in, a float out.",
            "Ordinary body.",
            "A str and a float in, a str out.",
            "Format the label.",
            "An int is fine where a float is hinted.",
            "Call it as usual.",
        ]),
        example("Variables and None", '''
            score: int = 0
            winner: str | None = None
            for name, points in [("Ana", 7), ("Bo", 9)]:
                if points > score:
                    score = points
                    winner = name
            print(winner, score)
        ''', "Bo 9", [
            "An annotated int.",
            "A str, or None until we know.",
            "Look at each player.",
            "A new best?",
            "Remember the score...",
            "...and the name.",
            "The result.",
        ]),
        example("An optional return", '''
            def find_price(menu: dict[str, float], item: str) -> float | None:
                if item in menu:
                    return menu[item]
                return None

            menu = {"tea": 1.5, "cake": 2.75}
            for item in ["cake", "soup"]:
                price = find_price(menu, item)
                print(item, "not found" if price is None else price)
        ''', "cake 2.75\nsoup not found", [
            "May return a float or None.",
            "Found it?",
            "Return the price.",
            "Otherwise None.",
            "A dict of str to float.",
            "Look up two items.",
            "Get a float or None.",
            "Always check for None.",
        ]),
        example("Collection hints", '''
            def summary(scores: dict[str, list[int]]) -> list[tuple[str, int]]:
                return [(name, max(points)) for name, points in scores.items()]

            data = {"Ana": [5, 9, 7], "Bo": [8, 6]}
            for name, best in summary(data):
                print(f"{name}: {best}")
        ''', "Ana: 9\nBo: 8", [
            "A dict of lists in, a list of pairs out.",
            "Each player's best score.",
            "Matching data.",
            "Unpack each pair.",
            "Print it.",
        ]),
        example("Hints aren't enforced", '''
            def double(n: int) -> int:
                return n * 2

            print(double(4))
            print(double("ha"))
            print(double.__annotations__)
        ''', "8\nhaha\n{'n': <class 'int'>, 'return': <class 'int'>}", [
            "Hints say int.",
            "But nothing checks.",
            "Fine.",
            "Also runs: a checker like mypy would flag it.",
            "The hints are stored here.",
        ]),
    ],
    applications=[
        dict(title="Large projects", body="Teams rely on hints to understand each other's code."),
        dict(title="Editors", body="Autocomplete and red underlines come from type information."),
        dict(title="Checking tools", body="mypy and pyright find type mistakes before the code runs."),
        dict(title="Libraries", body="Dataclasses, FastAPI and Pydantic read hints to do their work."),
    ],
    comparison=dict(
        title="Common hints",
        intro="What to write for common kinds of value.",
        columns=["Value", "Hint"],
        rows=[
            ["a whole number", "int"],
            ["text, or nothing", "str | None"],
            ["a list of prices", "list[float]"],
            ["names to scores", "dict[str, int]"],
            ["an (x, y) point", "tuple[int, int]"],
            ["a function that returns nothing", "-> None"],
        ],
    ),
    mistakes=[
        mistake("Expecting hints to stop bad values", '''
            def double(n: int) -> int:
                return n * 2
            double("ha")          # runs: 'haha'
        ''', '''
            def double(n: int) -> int:
                if not isinstance(n, int):
                    raise TypeError("n must be an int")
                return n * 2
        ''', "Hints aren't checked at run time; check yourself if you must."),
        mistake("Putting the default before the hint", '''
            def greet(name = "Ana": str):   # SyntaxError
        ''', '''
            def greet(name: str = "Ana"):
        ''', "The hint comes first, then = default."),
        mistake("Forgetting None in an optional return", '''
            def find(name: str) -> dict:    # but it can return None
        ''', '''
            def find(name: str) -> dict | None:
        ''', "Say so when a function can return None."),
        mistake("A vague collection hint", '''
            def total(prices: list) -> float:
        ''', '''
            def total(prices: list[float]) -> float:
        ''', "Say what's inside the collection."),
    ],
    best=[
        "Hint every parameter and return value of functions others will use.",
        "Use -> None for functions that return nothing.",
        "Say what's inside collections: list[str], not list.",
        "Use X | None whenever None is possible, and check for it.",
        "Run a type checker on bigger projects.",
    ],
    summary=[
        "name: type annotates variables and parameters; -> type gives the return type.",
        "Any class can be a hint: int, str, float, bool or your own.",
        "X | None is an optional value; | means either type.",
        "list[int], dict[str, float] and tuple[str, int] describe collections.",
        "Hints are stored but not enforced when the program runs.",
    ],
    quiz=[
        output('''
            def add(a: int, b: int) -> int:
                return a + b
            print(add("2", "3"))
        ''', ["23", "5", "TypeError"], 0, "Hints aren't checked, so strings are joined.",
            whys={1: "The arguments are strings.", 2: "Nothing checks the hints at run time."}, topic="What hints do and don't do"),
        output('''
            def area(w: float, h: float) -> float:
                return w * h
            print(area(2, 3))
        ''', ["6", "6.0", "TypeError"], 0, "Two ints multiply to an int; the hint doesn't convert anything.",
            whys={1: "Hints don't change values.", 2: "ints are fine."}, topic="Annotating variables and functions"),
        output('''
            def first(items: list[str]) -> str | None:
                return items[0] if items else None
            print(first([]), first(["a", "b"]))
        ''', ["None a", "a a", "IndexError"], 0, "An empty list gives None.",
            whys={1: "The first list is empty.", 2: "The empty case is handled."}, topic="Optional and union types"),
        output('''
            def f(n: int) -> str:
                return str(n)
            print(f.__annotations__["n"].__name__, f.__annotations__["return"].__name__)
        ''', ["int str", "str int", "n return"], 0, "Hints are stored in __annotations__.",
            whys={1: "n is int, return is str.", 2: "__name__ gives the type name."}, topic="Annotating variables and functions"),
        choice("Which hint means \"a dictionary from names to lists of scores\"?", ["dict[str, list[int]]", "list[str, int]", "dict[list[int], str]", "dict"], 0,
               "Keys first, then values.", whys={1: "That's not a dict.", 2: "Keys and values are swapped.", 3: "It doesn't say what's inside."}, topic="Hints for collections"),
        choice("What does `def save(data: dict) -> None:` tell you?", ["save takes a dictionary and returns nothing useful", "save must not be given a dictionary", "save returns a dictionary", "save raises an error if data isn't a dict"], 0,
               "-> None means nothing is returned.", whys={1: "It expects one.", 2: "It returns None.", 3: "Hints aren't enforced."}, topic="Built-in types in hints"),
        error('''
            def greet(name = "Ana": str) -> str:
                return "Hi " + name
            print(greet())
        ''', 0, "The hint must come before the default: name: str = \"Ana\".", raises="SyntaxError", topic="Annotating variables and functions"),
        blanks("Complete the hints: the function takes a list of floats and returns a float or None.", '''
            def biggest(values: ___) -> ___:
                return max(values) if values else None
            print(biggest([1.5, 4.0]), biggest([]))
        ''', ["list[float]", "float | None", "float", "list"], ["list[float]", "float | None"], "Say what's in the list, and allow None.", expect="4.0 None", topic="Optional and union types"),
        match([["int | None", "An int or nothing"], ["tuple[str, int]", "A pair: text then a number"], ["set[str]", "Unique strings"], ["-> None", "Returns nothing"]],
              prompt="Match each hint to its meaning.", topic="Hints for collections"),
        arrange("Arrange the lines so the program prints `Ana: 9`.", ["def best(scores: dict[str, int]) -> tuple[str, int]:", "    name = max(scores, key=scores.get)", "    return name, scores[name]", 'name, score = best({"Ana": 9, "Bo": 4})', 'print(f"{name}: {score}")'],
                "Define the hinted function, then use it.", expect="Ana: 9", topic="Hints for collections"),
        write("Write `def shout(text: str) -> str:` returning the text in capitals with `!`, and print `shout(\"hi\")`: `HI!`.", "HI!", '''
            def shout(text: str) -> str:
                return text.upper() + "!"

            print(shout("hi"))
        ''', "text.upper() + \"!\"", topic="Annotating variables and functions"),
    ],
    tasks=[
        task("easy", "Hint a function", "Add hints to `area` (two floats in, a float out) and print the result:\n\n```\n12.5\n```",
             requirements=["Hint both parameters and the return."], constraints=MOD, starter="def area(width, height):\n    return width * height\n\n\nprint(area(5, 2.5))\n",
             solution="def area(width: float, height: float) -> float:\n    return width * height\n\n\nprint(area(5, 2.5))", out="12.5",
             tests=[T("hints", names("area"), ["float", "float", "float"], hidden=True)], hints=["width: float", "-> float before the colon."]),
        task("easy", "Hint variables", "Annotate the three variables (str, int, bool) and print them:\n\n```\nAna 12 True\n```",
             requirements=["Use name: type = value."], constraints=MOD, starter='name = "Ana"\nage = 12\nmember = True\nprint(name, age, member)\n',
             solution='name: str = "Ana"\nage: int = 12\nmember: bool = True\nprint(name, age, member)', out="Ana 12 True",
             tests=[T("annotations", "[getattr(t, '__name__', str(t)) for t in __annotations__.values()]", ["str", "int", "bool"], hidden=True)], hints=["name: str = \"Ana\"", "Do the same for age and member."]),
        task("easy", "Returns nothing", "Write `show_total(prices: list[float]) -> None` that prints `Total: £X.XX`:\n\n```\nTotal: £7.45\n```",
             requirements=["Return type None."], constraints=MOD, starter="PRICES = [1.5, 2.75, 3.2]\n",
             solution='def show_total(prices: list[float]) -> None:\n    print(f"Total: £{sum(prices):.2f}")\n\n\nPRICES = [1.5, 2.75, 3.2]\nshow_total(PRICES)', out="Total: £7.45",
             tests=[T("return None", "show_total.__annotations__['return'] is None and output_of(show_total, [1]) == 'Total: £1.00'", True, hidden=True)], hints=["-> None", "list[float]"]),
        task("easy", "Default with hint", "Write `greet(name: str, greeting: str = \"Hello\") -> str` and call it twice:\n\n```\nHello, Ana!\nHi, Bo!\n```",
             requirements=["The hint comes before the default."], constraints=MOD, starter="",
             solution='def greet(name: str, greeting: str = "Hello") -> str:\n    return f"{greeting}, {name}!"\n\n\nprint(greet("Ana"))\nprint(greet("Bo", "Hi"))', out="Hello, Ana!\nHi, Bo!",
             tests=[T("hints", names("greet"), ["str", "str", "str"], hidden=True)], hints=["greeting: str = \"Hello\"", "-> str"]),
        task("easy", "Optional result", "Write `find_age(people: dict[str, int], name: str) -> int | None` that returns the age or None. Print the results:\n\n```\n12\nNone\n```",
             requirements=["Use int | None."], constraints=MOD, starter='PEOPLE = {"Ana": 12, "Bo": 14}\n',
             solution='def find_age(people: dict[str, int], name: str) -> int | None:\n    return people.get(name)\n\n\nPEOPLE = {"Ana": 12, "Bo": 14}\nprint(find_age(PEOPLE, "Ana"))\nprint(find_age(PEOPLE, "Cy"))', out="12\nNone",
             tests=[T("union", "'int | None' in _SOURCE and find_age({'x': 1}, 'x') == 1", True, hidden=True)], hints=["dict.get returns None when missing.", "-> int | None"]),
        task("intermediate", "Collection hints", "Add precise hints to `group_by_length` (a list of str in, a dict from int to a list of str out):\n\n```\n{3: ['cat', 'dog'], 5: ['horse'], 4: ['bird']}\n```",
             requirements=["Hint what's inside the collections."], constraints=MOD, starter='def group_by_length(words):\n    groups = {}\n    for w in words:\n        groups.setdefault(len(w), []).append(w)\n    return groups\n\n\nprint(group_by_length(["cat", "horse", "dog", "bird"]))\n',
             solution='def group_by_length(words: list[str]) -> dict[int, list[str]]:\n    groups: dict[int, list[str]] = {}\n    for w in words:\n        groups.setdefault(len(w), []).append(w)\n    return groups\n\n\nprint(group_by_length(["cat", "horse", "dog", "bird"]))', out="{3: ['cat', 'dog'], 5: ['horse'], 4: ['bird']}",
             tests=[T("hints", "[str(t) for t in group_by_length.__annotations__.values()]", ["list[str]", "dict[int, list[str]]"], hidden=True)], hints=["list[str]", "dict[int, list[str]]"]),
        task("intermediate", "Tuple results", "Write `min_max(values: list[int]) -> tuple[int, int]` and unpack its result:\n\n```\nLowest 2, highest 9\n```",
             requirements=["Return a pair."], constraints=MOD, starter="VALUES = [5, 2, 9, 4]\n",
             solution='def min_max(values: list[int]) -> tuple[int, int]:\n    return min(values), max(values)\n\n\nVALUES = [5, 2, 9, 4]\nlow, high = min_max(VALUES)\nprint(f"Lowest {low}, highest {high}")', out="Lowest 2, highest 9",
             tests=[T("hint", "str(min_max.__annotations__['return'])", "tuple[int, int]", hidden=True), T("pair", "list(min_max([3]))", [3, 3], hidden=True)], hints=["return min(values), max(values)", "tuple[int, int]"]),
        task("intermediate", "Str or number", "Write `to_pence(amount: str | float) -> int` that accepts `\"£1.50\"`, `\"2.75\"` or `3.2` and returns whole pence:\n\n```\n150\n275\n320\n```",
             requirements=["Use isinstance to handle both types."], constraints=MOD, starter="",
             solution='def to_pence(amount: str | float) -> int:\n    if isinstance(amount, str):\n        amount = float(amount.lstrip("£"))\n    return round(amount * 100)\n\n\nfor a in ["£1.50", "2.75", 3.2]:\n    print(to_pence(a))', out="150\n275\n320",
             tests=[T("int", "[to_pence(1), to_pence('£0.05')]", [100, 5], hidden=True)], hints=["isinstance(amount, str)", "lstrip(\"£\") then float()."]),
        task("intermediate", "Checked at run time", "Hints aren't enforced. Write `double(n: int) -> int` that raises `TypeError(\"n must be an int\")` for anything that isn't an int:\n\n```\n8\nError: n must be an int\n```",
             requirements=["Use isinstance."], constraints=MOD, starter="",
             solution='def double(n: int) -> int:\n    if not isinstance(n, int):\n        raise TypeError("n must be an int")\n    return n * 2\n\n\nprint(double(4))\ntry:\n    double("ha")\nexcept TypeError as e:\n    print("Error:", e)', out="8\nError: n must be an int",
             tests=[T("float", "_raises(double, 2.5)", "TypeError", hidden=True)], hints=["if not isinstance(n, int): raise ...", "Catch it with try/except."]),
        task("intermediate", "Hinted class", "Add hints to the `Item` class: the constructor takes `name: str`, `price: float` and `qty: int = 1` and returns None; `total` returns a float:\n\n```\nTea x3 = £4.50\n```",
             requirements=["Hint __init__ and total."], constraints=MOD, starter='class Item:\n    def __init__(self, name, price, qty=1):\n        self.name = name\n        self.price = price\n        self.qty = qty\n\n    def total(self):\n        return self.price * self.qty\n\n\nitem = Item("Tea", 1.5, 3)\nprint(f"{item.name} x{item.qty} = £{item.total():.2f}")\n',
             solution='class Item:\n    def __init__(self, name: str, price: float, qty: int = 1) -> None:\n        self.name = name\n        self.price = price\n        self.qty = qty\n\n    def total(self) -> float:\n        return self.price * self.qty\n\n\nitem = Item("Tea", 1.5, 3)\nprint(f"{item.name} x{item.qty} = £{item.total():.2f}")', out="Tea x3 = £4.50",
             tests=[T("init", names("Item.__init__"), ["str", "float", "int", "None"], hidden=True), T("total", names("Item.total"), ["float"], hidden=True)], hints=["Don't hint self.", "-> None for __init__."]),
        task("advanced", "Validate by hints", "Write `check_types(func, *args)` that compares each positional argument with the function's hints (in order, ignoring `return`) and returns a list of problems like `price should be float, got str`. Accept ints where float is hinted:\n\n```\n[]\n['price should be float, got str']\n['name should be str, got int', 'qty should be int, got float']\n```",
             requirements=["Read func.__annotations__."], constraints=MOD, starter='def add_item(name: str, price: float, qty: int) -> str:\n    return f"{qty} x {name}"\n',
             solution='def add_item(name: str, price: float, qty: int) -> str:\n    return f"{qty} x {name}"\n\n\ndef check_types(func, *args):\n    hints = {k: v for k, v in func.__annotations__.items() if k != "return"}\n    problems = []\n    for (param, kind), value in zip(hints.items(), args):\n        ok = isinstance(value, kind) or (kind is float and isinstance(value, int))\n        if not ok:\n            problems.append(f"{param} should be {kind.__name__}, got {type(value).__name__}")\n    return problems\n\n\nprint(check_types(add_item, "Tea", 2, 3))\nprint(check_types(add_item, "Tea", "1.50", 3))\nprint(check_types(add_item, 5, 1.5, 2.0))',
             out="[]\n['price should be float, got str']\n['name should be str, got int', 'qty should be int, got float']",
             tests=[T("other func", "check_types(lambda: 0)", [], hidden=True), T("bool", "(lambda f: (f.__annotations__.update(a=str), check_types(f, 1))[1])(lambda a: a)", ["a should be str, got int"], hidden=True)],
             hints=["Skip the 'return' key.", "zip the hints with the arguments."]),
        task("advanced", "Typed records", "Write `parse_row(row: str) -> tuple[str, int, float] | None` for rows like `Ana,12,45.5`; return None if there aren't three parts or the numbers don't convert. Print the parsed rows and a count of bad ones:\n\n```\n('Ana', 12, 45.5)\n('Cy', 11, 39.0)\nBad rows: 2\n```",
             requirements=["Use try/except ValueError."], constraints=MOD, starter='ROWS = ["Ana,12,45.5", "Bo,twelve,40", "Cy,11,39", "Dee,10"]\n',
             solution='def parse_row(row: str) -> tuple[str, int, float] | None:\n    parts = row.split(",")\n    if len(parts) != 3:\n        return None\n    try:\n        return parts[0], int(parts[1]), float(parts[2])\n    except ValueError:\n        return None\n\n\nROWS = ["Ana,12,45.5", "Bo,twelve,40", "Cy,11,39", "Dee,10"]\nbad = 0\nfor row in ROWS:\n    record = parse_row(row)\n    if record is None:\n        bad += 1\n    else:\n        print(record)\nprint("Bad rows:", bad)',
             out="('Ana', 12, 45.5)\n('Cy', 11, 39.0)\nBad rows: 2", tests=[T("parse", "[list(parse_row('X,1,2')), parse_row('X,1,y'), parse_row('a,b')]", [["X", 1, 2.0], None, None], hidden=True)], hints=["Check the number of parts first.", "int() and float() raise ValueError on bad text."]),
        task("advanced", "Hint report", "Write `describe(func) -> str` that builds a signature line from a function's hints, like `area(width: float, height: float) -> float`. Use `__name__` of each type, and `None` for a None return:\n\n```\narea(width: float, height: float) -> float\nshow(message: str) -> None\n```",
             requirements=["Read func.__name__ and func.__annotations__."], constraints=MOD, starter='def area(width: float, height: float) -> float:\n    return width * height\n\n\ndef show(message: str) -> None:\n    print(message)\n',
             solution='def area(width: float, height: float) -> float:\n    return width * height\n\n\ndef show(message: str) -> None:\n    print(message)\n\n\ndef type_name(t) -> str:\n    return "None" if t is None else t.__name__\n\n\ndef describe(func) -> str:\n    hints = dict(func.__annotations__)\n    ret = hints.pop("return", None)\n    params = ", ".join(f"{name}: {type_name(t)}" for name, t in hints.items())\n    return f"{func.__name__}({params}) -> {type_name(ret)}"\n\n\nprint(describe(area))\nprint(describe(show))',
             out="area(width: float, height: float) -> float\nshow(message: str) -> None", tests=[T("other", "describe(lambda: 0).endswith('() -> None')", True, hidden=True)], hints=["Pop 'return' off a copy of the hints.", "Join the parameters with \", \"."]),
        task("debugging", "Fix: wrong syntax", "The hints are written in the wrong places. Fix them so the program runs:\n\n```\nHi Ana, you have 3 messages\n```",
             requirements=["name: str, count: int = 0, returning str."], constraints=MOD, starter='def status(str: name, count = 0: int) -> str:\n    return f"Hi {name}, you have {count} messages"\n\n\nprint(status("Ana", 3))\n',
             solution='def status(name: str, count: int = 0) -> str:\n    return f"Hi {name}, you have {count} messages"\n\n\nprint(status("Ana", 3))', out="Hi Ana, you have 3 messages", hints=["The name comes first, then : type.", "The default goes after the hint."]),
        task("debugging", "Fix: forgotten None", "`find` can return None, but the code uses the result straight away, and the hint hides this. Fix the hint to `dict | None` and check for None:\n\n```\nAna is 12\nNo one called Zed\n```",
             requirements=["Keep find."], constraints=MOD, starter='PEOPLE = [{"name": "Ana", "age": 12}]\n\n\ndef find(name: str) -> dict:\n    for p in PEOPLE:\n        if p["name"] == name:\n            return p\n    return None\n\n\nfor name in ["Ana", "Zed"]:\n    person = find(name)\n    print(f"{name} is {person[\'age\']}")\n',
             solution='PEOPLE = [{"name": "Ana", "age": 12}]\n\n\ndef find(name: str) -> dict | None:\n    for p in PEOPLE:\n        if p["name"] == name:\n            return p\n    return None\n\n\nfor name in ["Ana", "Zed"]:\n    person = find(name)\n    if person is None:\n        print(f"No one called {name}")\n    else:\n        print(f"{name} is {person[\'age\']}")', out="Ana is 12\nNo one called Zed",
             tests=[T("hint", "'dict | None' in _SOURCE", True, hidden=True)], hints=["-> dict | None", "if person is None: ..."]),
        task("real-world", "Typed shopping basket", "Write hinted functions `parse_item(text: str) -> tuple[str, float] | None` (text like `tea 1.50`; None if the price is missing or not a number) and `basket_total(items: list[tuple[str, float]]) -> float`. Read items until `done`, rejecting bad ones, then print the total:\n\n```\nItem: tea 1.50\nItem: cake\nCould not read: cake\nItem: jam 2.25\nItem: done\nTotal for 2 items: £3.75\n```",
             requirements=["Hint both functions."], constraints=MOD + INP, stdin="tea 1.50\ncake\njam 2.25\ndone\n", starter="",
             solution='def parse_item(text: str) -> tuple[str, float] | None:\n    parts = text.rsplit(" ", 1)\n    if len(parts) != 2:\n        return None\n    try:\n        return parts[0], float(parts[1])\n    except ValueError:\n        return None\n\n\ndef basket_total(items: list[tuple[str, float]]) -> float:\n    return sum(price for _, price in items)\n\n\nitems: list[tuple[str, float]] = []\nwhile True:\n    text = input("Item: ").strip()\n    if text == "done":\n        break\n    item = parse_item(text)\n    if item is None:\n        print("Could not read:", text)\n    else:\n        items.append(item)\nprint(f"Total for {len(items)} items: £{basket_total(items):.2f}")',
             out="Item: tea 1.50\nItem: cake\nCould not read: cake\nItem: jam 2.25\nItem: done\nTotal for 2 items: £3.75", sample_lines=2,
             tests=[T("parse", "[list(parse_item('hot soup 3')), parse_item('soup x')]", [["hot soup", 3.0], None], hidden=True), T("hints", "str(basket_total.__annotations__['items'])", "list[tuple[str, float]]", hidden=True)], hints=["rsplit(\" \", 1) keeps names with spaces together.", "Return None from inside except ValueError."]),
    ],
    challenge=challenge("Intermediate", "Hinted grade book",
        "Write `averages(grades: dict[str, list[int]]) -> dict[str, float]` returning each student's average to one place, and `top(grades: dict[str, list[int]]) -> str | None` returning the best student, or None for an empty dictionary:\n\n```\n{'Ana': 8.0, 'Bo': 6.5}\nAna\nNone\n```",
        requirements=["Hint both functions."], constraints=MOD, starter='GRADES = {"Ana": [7, 9, 8], "Bo": [6, 7]}\n',
        solution='def averages(grades: dict[str, list[int]]) -> dict[str, float]:\n    return {name: round(sum(g) / len(g), 1) for name, g in grades.items()}\n\n\ndef top(grades: dict[str, list[int]]) -> str | None:\n    if not grades:\n        return None\n    avg = averages(grades)\n    return max(avg, key=avg.get)\n\n\nGRADES = {"Ana": [7, 9, 8], "Bo": [6, 7]}\nprint(averages(GRADES))\nprint(top(GRADES))\nprint(top({}))',
        out="{'Ana': 8.0, 'Bo': 6.5}\nAna\nNone", tests=[T("hint", "str(top.__annotations__['return'])", "str | None", hidden=True)],
        hints=["A dictionary comprehension for the averages.", "max(avg, key=avg.get)"]),
)


L8 = lesson(
    title="Dataclasses",
    minutes=45,
    objectives=[
        "Create a class quickly with `@dataclass`.",
        "Declare fields with type hints and defaults.",
        "Use the methods a dataclass writes for you: __init__, __repr__ and __eq__.",
        "Give list and dict fields safe defaults with `field(default_factory=...)`.",
        "Make frozen (unchangeable) and ordered dataclasses.",
    ],
    intro=P("""
        Many classes exist mainly to hold data: a `Book` with a title, author and year, a `Point` with x and y. Writing `__init__`, `__repr__` and `__eq__` by hand for each one is repetitive.

        The `@dataclass` decorator reads the type hints in your class and writes those methods for you. You get readable printing and sensible comparison in a few lines, and you can still add your own methods.
    """),
    definition=P("""
        A **dataclass** is a class decorated with `@dataclass`, whose fields are declared with type hints:

        ```
        from dataclasses import dataclass

        @dataclass
        class Book:
            title: str
            author: str
            year: int = 2000

        b = Book("Dune", "Herbert", 1965)
        print(b)     # Book(title='Dune', author='Herbert', year=1965)
        ```
    """),
    why=P("""
        - **Less code**: no hand-written `__init__`, `__repr__` or `__eq__`.
        - **Clear structure**: the fields and their types are listed at the top.
        - **Fewer bugs**: the generated methods are always in step with the fields.
    """),
    how=P("""
        1. `from dataclasses import dataclass, field`.
        2. Put `@dataclass` above the class.
        3. List each field as `name: type` or `name: type = default` (fields without defaults first).
        4. For a list or dict default, use `field(default_factory=list)`.
        5. Add `frozen=True` to stop changes, or `order=True` to allow `<` and sorting.
    """),
    syntax=dict(
        code=D('''
            from dataclasses import dataclass, field

            @dataclass
            class Player:
                name: str
                score: int = 0
                badges: list[str] = field(default_factory=list)

                def add_badge(self, badge: str) -> None:
                    self.badges.append(badge)

            p = Player("Ana")
            p.add_badge("starter")
            print(p)
        '''),
        notes=[
            "The decorator and a helper.",
            "Generate the methods.",
            "A dataclass.",
            "A required field.",
            "A field with a default.",
            "A new empty list for every player.",
            "Ordinary methods still work.",
            "Change a field.",
            "__init__ was written for you.",
            "Use the method.",
            "Player(name='Ana', score=0, badges=['starter'])",
        ],
    ),
    explanation=[
        dict(heading="@dataclass", body=P("""
            ```
            @dataclass
            class Point:
                x: int
                y: int
            ```

            is roughly the same as writing:

            ```
            class Point:
                def __init__(self, x: int, y: int):
                    self.x = x
                    self.y = y
                def __repr__(self):
                    return f"Point(x={self.x!r}, y={self.y!r})"
                def __eq__(self, other):
                    return (self.x, self.y) == (other.x, other.y)
            ```
        """)),
        dict(heading="Fields and defaults", body=P("""
            Each annotated class variable becomes a field, in order:

            ```
            @dataclass
            class Ticket:
                film: str
                seat: str
                price: float = 8.5
            ```

            Fields **without** defaults must come before fields with them (just like function parameters). The hints aren't enforced, as you learned in the last lesson.
        """)),
        dict(heading="Automatic methods", body=P("""
            - `__init__` takes the fields as arguments (by position or keyword).
            - `__repr__` prints `ClassName(field=value, ...)`.
            - `__eq__` says two objects are equal when all their fields are equal.

            ```
            Point(1, 2) == Point(1, 2)     # True (a normal class would say False)
            ```

            Add `__post_init__(self)` to run checks or work out extra values after `__init__`.
        """)),
        dict(heading="field(default_factory=...)", body=P("""
            A plain list default is refused, because every object would share one list:

            ```
            items: list[str] = []          # ValueError: mutable default
            items: list[str] = field(default_factory=list)   # a fresh list each time
            ```

            `field(repr=False)` hides a field from printing; `field(init=False)` leaves it out of `__init__`.
        """)),
        dict(heading="Frozen and ordered dataclasses", body=P("""
            ```
            @dataclass(frozen=True)
            class Colour:
                r: int
                g: int
                b: int
            ```

            Changing a frozen object raises `FrozenInstanceError`; frozen objects can be set members and dictionary keys.

            `@dataclass(order=True)` adds `<`, `>`, `<=` and `>=`, comparing fields in order, so a list of objects can be sorted.
        """)),
    ],
    examples=[
        example("A first dataclass", '''
            from dataclasses import dataclass

            @dataclass
            class Book:
                title: str
                author: str
                year: int

            b = Book("Dune", "Herbert", 1965)
            print(b)
            print(b.title, b.year)
        ''', "Book(title='Dune', author='Herbert', year=1965)\nDune 1965", [
            "The decorator.",
            "Generate the methods.",
            "The class.",
            "Three fields...",
            "...with hints...",
            "...in order.",
            "The generated __init__.",
            "The generated __repr__.",
            "Ordinary attributes.",
        ]),
        example("Defaults and keywords", '''
            from dataclasses import dataclass

            @dataclass
            class Ticket:
                film: str
                seat: str
                price: float = 8.5

            a = Ticket("Up", "A4")
            b = Ticket(seat="B1", film="Jaws", price=6.0)
            print(a)
            print(b.price)
        ''', "Ticket(film='Up', seat='A4', price=8.5)\n6.0", [
            "The decorator.",
            "Generate the methods.",
            "A class.",
            "Required.",
            "Required.",
            "Optional.",
            "Uses the default price.",
            "Keywords in any order.",
            "Readable printing.",
            "6.0",
        ]),
        example("Equality and methods", '''
            from dataclasses import dataclass

            @dataclass
            class Point:
                x: int
                y: int

                def moved(self, dx: int, dy: int) -> "Point":
                    return Point(self.x + dx, self.y + dy)

            p = Point(1, 2)
            print(p == Point(1, 2), p is Point(1, 2))
            print(p.moved(3, 0))
        ''', "True False\nPoint(x=4, y=2)", [
            "The decorator.",
            "Generate the methods.",
            "A class.",
            "A field.",
            "Another.",
            "Your own method...",
            "...returns a new point.",
            "Make one.",
            "Equal fields, different objects.",
            "Use the method.",
        ]),
        example("A safe list default", '''
            from dataclasses import dataclass, field

            @dataclass
            class Team:
                name: str
                members: list[str] = field(default_factory=list)

            red = Team("Red")
            blue = Team("Blue")
            red.members.append("Ana")
            print(red)
            print(blue)
        ''', "Team(name='Red', members=['Ana'])\nTeam(name='Blue', members=[])", [
            "Two helpers.",
            "Generate the methods.",
            "A class.",
            "A required field.",
            "A new list for each team.",
            "One team.",
            "Another.",
            "Change only red's list.",
            "Red has Ana...",
            "...blue is still empty.",
        ]),
        example("Frozen and ordered", '''
            from dataclasses import dataclass, FrozenInstanceError

            @dataclass(frozen=True, order=True)
            class Version:
                major: int
                minor: int

            versions = [Version(2, 1), Version(1, 9), Version(2, 0)]
            print(sorted(versions)[0], max(versions))
            try:
                versions[0].major = 3
            except FrozenInstanceError:
                print("Versions can't change")
        ''', "Version(major=1, minor=9) Version(major=2, minor=1)\nVersions can't change", [
            "The decorator and the error.",
            "Unchangeable and sortable.",
            "A class.",
            "Compared first.",
            "Then this.",
            "Some versions.",
            "Sorting and max compare the fields in order.",
            "Try to change one.",
            "Not allowed.",
            "Caught.",
            "Report it.",
        ]),
    ],
    applications=[
        dict(title="Records", body="Rows from files and databases: students, orders, readings."),
        dict(title="Settings", body="A frozen Config object passed around a program."),
        dict(title="Game state", body="Players, items and positions with sensible printing."),
        dict(title="APIs", body="Data sent between parts of a program, with clear fields."),
    ],
    comparison=dict(
        title="Normal class versus dataclass",
        intro="What you get for free.",
        columns=["", "Normal class", "@dataclass"],
        rows=[
            ["__init__", "write it yourself", "generated from the fields"],
            ["print(obj)", "<Book object at 0x...>", "Book(title='Dune', ...)"],
            ["==", "same object only", "all fields equal"],
            ["Sorting", "write __lt__", "order=True"],
            ["Read-only", "properties", "frozen=True"],
        ],
    ),
    mistakes=[
        mistake("Forgetting the type hints", '''
            @dataclass
            class Book:
                title = ""          # not a field: no hint
        ''', '''
            @dataclass
            class Book:
                title: str = ""
        ''', "Only annotated class variables become fields."),
        mistake("A list as a default", '''
            members: list[str] = []          # ValueError
        ''', '''
            members: list[str] = field(default_factory=list)
        ''', "Use default_factory for lists, dicts and sets."),
        mistake("Defaults before required fields", '''
            @dataclass
            class Ticket:
                price: float = 8.5
                film: str            # TypeError
        ''', '''
            @dataclass
            class Ticket:
                film: str
                price: float = 8.5
        ''', "Required fields come first."),
        mistake("Changing a frozen object", '''
            v = Version(1, 0)
            v.major = 2              # FrozenInstanceError
        ''', '''
            from dataclasses import replace
            v2 = replace(v, major=2)  # a new object
        ''', "Make a changed copy with dataclasses.replace."),
    ],
    best=[
        "Use dataclasses for classes that mainly hold data.",
        "Give every field a type hint.",
        "Use field(default_factory=...) for list, dict and set defaults.",
        "Use frozen=True for values that shouldn't change.",
        "Check values in __post_init__ when they need rules.",
    ],
    summary=[
        "@dataclass writes __init__, __repr__ and __eq__ from the fields.",
        "Fields are annotated class variables; required ones come first.",
        "Generated methods print nicely and compare by value.",
        "field(default_factory=list) gives each object its own list.",
        "frozen=True stops changes; order=True allows sorting.",
    ],
    quiz=[
        output('''
            from dataclasses import dataclass
            @dataclass
            class Pet:
                name: str
                legs: int = 4
            print(Pet("Rex"))
        ''', ["Pet(name='Rex', legs=4)", "<Pet object>", "Pet('Rex', 4)"], 0, "The generated __repr__ shows each field by name.",
            whys={1: "Dataclasses print readably.", 2: "Field names are shown."}, topic="Automatic methods"),
        output('''
            from dataclasses import dataclass
            @dataclass
            class P:
                x: int
                y: int
            print(P(1, 2) == P(1, 2), P(1, 2) == P(2, 1))
        ''', ["True False", "False False", "True True"], 0, "Equality compares the fields.",
            whys={1: "Same fields means equal.", 2: "The fields differ in the second pair."}, topic="Automatic methods"),
        output('''
            from dataclasses import dataclass, field
            @dataclass
            class Bag:
                items: list[str] = field(default_factory=list)
            a, b = Bag(), Bag()
            a.items.append("pen")
            print(len(a.items), len(b.items))
        ''', ["1 0", "1 1", "0 0"], 0, "Each Bag gets its own new list.",
            whys={1: "The lists aren't shared.", 2: "a's list got a pen."}, topic="field(default_factory=...)"),
        output('''
            from dataclasses import dataclass
            @dataclass(order=True)
            class Score:
                points: int
                name: str
            print(min([Score(5, "Bo"), Score(3, "Cy"), Score(3, "Ana")]).name)
        ''', ["Ana", "Cy", "Bo"], 0, "Fields are compared in order: points, then name.",
            whys={1: "Ties on points are broken by name.", 2: "Bo has the most points."}, topic="Frozen and ordered dataclasses"),
        choice("Which methods does `@dataclass` write by default?", ["__init__, __repr__ and __eq__", "Only __init__", "__init__, __str__ and __lt__", "None: it only adds type checking"], 0,
               "order=True adds the comparisons.", whys={1: "It writes more.", 2: "__lt__ needs order=True.", 3: "Hints aren't checked."}, topic="@dataclass"),
        choice("Why is `field(default_factory=list)` used instead of `= []`?", ["So each object gets its own new list", "Because lists can't be fields", "To make the field read-only", "To hide it from printing"], 0,
               "A shared list would be changed by every object.", whys={1: "They can, with a factory.", 2: "That's frozen=True.", 3: "That's repr=False."}, topic="field(default_factory=...)"),
        error('''
            from dataclasses import dataclass
            @dataclass
            class Pet:
                name: str
                kind: str
                age: int = 1
            p = Pet("Rex")
            print(p)
        ''', 6, "kind has no default, so Pet needs at least two arguments.", raises="TypeError", topic="Fields and defaults"),
        blanks("Complete the code so it prints `Book(title='Emma', pages=300)`.", '''
            from dataclasses import dataclass
            ___
            class Book:
                title: ___
                pages: int = 300
            print(Book("Emma"))
        ''', ["@dataclass", "str", "@property", "list"], ["@dataclass", "str"], "Decorate the class and hint each field.", expect="Book(title='Emma', pages=300)", topic="Fields and defaults"),
        match([["@dataclass", "Writes __init__, __repr__, __eq__"], ["frozen=True", "Fields can't be changed"], ["order=True", "Objects can be sorted"], ["field(default_factory=dict)", "A new dict for every object"]],
              prompt="Match each option to what it does.", topic="Frozen and ordered dataclasses"),
        arrange("Arrange the lines so the program prints `Point(x=1, y=2)`.", ["from dataclasses import dataclass", "@dataclass", "class Point:", "    x: int", "    y: int", "print(Point(1, 2))"],
                "Import, decorate, fields, then use it.", expect="Point(x=1, y=2)", topic="@dataclass"),
        write("Write a dataclass `City` with `name: str` and `people: int = 0`, and print `City(\"York\", 200000)`: `City(name='York', people=200000)`.", "City(name='York', people=200000)", '''
            from dataclasses import dataclass

            @dataclass
            class City:
                name: str
                people: int = 0

            print(City("York", 200000))
        ''', "Fields need type hints.", topic="Fields and defaults"),
    ],
    tasks=[
        task("easy", "First dataclass", "Write a dataclass `Book` with `title: str`, `author: str` and `year: int`, and print one:\n\n```\nBook(title='Emma', author='Austen', year=1815)\n```",
             requirements=["Use @dataclass."], constraints=MOD, starter="from dataclasses import dataclass\n",
             solution='from dataclasses import dataclass\n\n\n@dataclass\nclass Book:\n    title: str\n    author: str\n    year: int\n\n\nprint(Book("Emma", "Austen", 1815))', out="Book(title='Emma', author='Austen', year=1815)",
             tests=[T("dataclass", "__import__('dataclasses').is_dataclass(Book) and Book('a', 'b', 1) == Book('a', 'b', 1)", True, hidden=True)], hints=["@dataclass above class Book:", "Each field: name: type"]),
        task("easy", "A default", "Write a dataclass `Ticket` with `film: str`, `seat: str` and `price: float = 8.5`. Print two tickets:\n\n```\nTicket(film='Up', seat='A4', price=8.5)\nTicket(film='Jaws', seat='B1', price=6.0)\n```",
             requirements=["The default comes last."], constraints=MOD, starter="from dataclasses import dataclass\n",
             solution='from dataclasses import dataclass\n\n\n@dataclass\nclass Ticket:\n    film: str\n    seat: str\n    price: float = 8.5\n\n\nprint(Ticket("Up", "A4"))\nprint(Ticket("Jaws", "B1", 6.0))', out="Ticket(film='Up', seat='A4', price=8.5)\nTicket(film='Jaws', seat='B1', price=6.0)",
             tests=[T("default", "Ticket('x', 'y').price", 8.5, hidden=True)], hints=["price: float = 8.5", "Required fields first."]),
        task("easy", "Equal by value", "Write a dataclass `Point` with `x: int` and `y: int`. Print whether two points with the same values are equal, and whether they are the same object:\n\n```\nEqual: True\nSame object: False\n```",
             requirements=["Use == and is."], constraints=MOD, starter="from dataclasses import dataclass\n",
             solution='from dataclasses import dataclass\n\n\n@dataclass\nclass Point:\n    x: int\n    y: int\n\n\na = Point(1, 2)\nb = Point(1, 2)\nprint("Equal:", a == b)\nprint("Same object:", a is b)', out="Equal: True\nSame object: False",
             tests=[T("eq", "Point(1, 2) != Point(2, 1)", True, hidden=True)], hints=["== uses the generated __eq__.", "is checks identity."]),
        task("easy", "Add a method", "Write a dataclass `Rectangle` with `width: float` and `height: float` and a method `area()`. Print the rectangle and its area:\n\n```\nRectangle(width=3, height=4.5)\nArea: 13.5\n```",
             requirements=["Methods work as in any class."], constraints=MOD, starter="from dataclasses import dataclass\n",
             solution='from dataclasses import dataclass\n\n\n@dataclass\nclass Rectangle:\n    width: float\n    height: float\n\n    def area(self) -> float:\n        return self.width * self.height\n\n\nr = Rectangle(3, 4.5)\nprint(r)\nprint("Area:", r.area())', out="Rectangle(width=3, height=4.5)\nArea: 13.5",
             tests=[T("area", "Rectangle(2, 5).area()", 10, hidden=True)], hints=["def area(self) -> float:", "return self.width * self.height"]),
        task("easy", "Keyword arguments", "Write a dataclass `Pet` with `name: str`, `kind: str = \"cat\"` and `age: int = 1`. Make a pet using keywords only, in a different order, and print it:\n\n```\nPet(name='Rex', kind='dog', age=3)\n```",
             requirements=["Pass all three by keyword."], constraints=MOD, starter="from dataclasses import dataclass\n",
             solution='from dataclasses import dataclass\n\n\n@dataclass\nclass Pet:\n    name: str\n    kind: str = "cat"\n    age: int = 1\n\n\nprint(Pet(age=3, kind="dog", name="Rex"))', out="Pet(name='Rex', kind='dog', age=3)",
             tests=[T("defaults", "repr(Pet('Tom'))", "Pet(name='Tom', kind='cat', age=1)", hidden=True)], hints=["Pet(age=3, kind=\"dog\", name=\"Rex\")", "The printout follows the field order."]),
        task("intermediate", "List field", "Write a dataclass `Team` with `name: str` and `members: list[str]` defaulting to a new empty list. Add members to one team and show the other is unaffected:\n\n```\nTeam(name='Red', members=['Ana', 'Bo'])\nTeam(name='Blue', members=[])\n```",
             requirements=["Use field(default_factory=list)."], constraints=MOD, starter="from dataclasses import dataclass, field\n",
             solution='from dataclasses import dataclass, field\n\n\n@dataclass\nclass Team:\n    name: str\n    members: list[str] = field(default_factory=list)\n\n\nred = Team("Red")\nblue = Team("Blue")\nred.members.append("Ana")\nred.members.append("Bo")\nprint(red)\nprint(blue)', out="Team(name='Red', members=['Ana', 'Bo'])\nTeam(name='Blue', members=[])",
             tests=[T("factory", "'default_factory' in _SOURCE and Team('a').members is not Team('b').members", True, hidden=True)], hints=["field(default_factory=list)", "Each team gets its own list."]),
        task("intermediate", "Check in __post_init__", "Write a dataclass `Account` with `owner: str` and `balance: float = 0.0` whose `__post_init__` raises `ValueError(\"balance can't be negative\")` for a negative balance:\n\n```\nAccount(owner='Ana', balance=50.0)\nError: balance can't be negative\n```",
             requirements=["Use __post_init__."], constraints=MOD, starter="from dataclasses import dataclass\n",
             solution='from dataclasses import dataclass\n\n\n@dataclass\nclass Account:\n    owner: str\n    balance: float = 0.0\n\n    def __post_init__(self) -> None:\n        if self.balance < 0:\n            raise ValueError("balance can\'t be negative")\n\n\nprint(Account("Ana", 50.0))\ntry:\n    Account("Bo", -5)\nexcept ValueError as e:\n    print("Error:", e)', out="Account(owner='Ana', balance=50.0)\nError: balance can't be negative",
             tests=[T("raises", "_raises(Account, 'x', -0.01)", "ValueError", hidden=True)], hints=["__post_init__ runs right after __init__.", "Raise if self.balance < 0."]),
        task("intermediate", "Sort with order=True", "Write `@dataclass(order=True)` class `Score` with `points: int` and `name: str`. Sort the scores and print them from lowest to highest:\n\n```\n3 Ana\n3 Cy\n7 Bo\n```",
             requirements=["Use sorted() with no key."], constraints=MOD, starter='from dataclasses import dataclass\n\nDATA = [(7, "Bo"), (3, "Cy"), (3, "Ana")]\n',
             solution='from dataclasses import dataclass\n\nDATA = [(7, "Bo"), (3, "Cy"), (3, "Ana")]\n\n\n@dataclass(order=True)\nclass Score:\n    points: int\n    name: str\n\n\nscores = [Score(p, n) for p, n in DATA]\nfor s in sorted(scores):\n    print(s.points, s.name)', out="3 Ana\n3 Cy\n7 Bo",
             tests=[T("order", "Score(1, 'b') < Score(1, 'c') < Score(2, 'a')", True, hidden=True)], hints=["order=True compares fields in order.", "sorted(scores)"]),
        task("intermediate", "Frozen settings", "Write a frozen dataclass `Settings` with `theme: str = \"light\"` and `font_size: int = 12`. Try to change it (catching FrozenInstanceError), then make a changed copy with `dataclasses.replace`:\n\n```\nCannot change settings\nSettings(theme='light', font_size=12)\nSettings(theme='dark', font_size=12)\n```",
             requirements=["Use frozen=True and replace."], constraints=MOD, starter="from dataclasses import dataclass, replace, FrozenInstanceError\n",
             solution='from dataclasses import dataclass, replace, FrozenInstanceError\n\n\n@dataclass(frozen=True)\nclass Settings:\n    theme: str = "light"\n    font_size: int = 12\n\n\ns = Settings()\ntry:\n    s.theme = "dark"\nexcept FrozenInstanceError:\n    print("Cannot change settings")\nprint(s)\nprint(replace(s, theme="dark"))', out="Cannot change settings\nSettings(theme='light', font_size=12)\nSettings(theme='dark', font_size=12)",
             tests=[T("hashable", "len({Settings(), Settings()})", 1, hidden=True)], hints=["@dataclass(frozen=True)", "replace(s, theme=\"dark\") makes a new object."]),
        task("intermediate", "Rows to objects", "Write a dataclass `Student` with `name: str`, `age: int` and `score: float`. Turn each CSV row into a Student (converting the numbers), then print the best student:\n\n```\n[Student(name='Ana', age=12, score=81.5), Student(name='Bo', age=13, score=92.0), Student(name='Cy', age=12, score=77.0)]\nBest: Bo\n```",
             requirements=["Convert the types when making each object."], constraints=MOD, starter='from dataclasses import dataclass\n\nROWS = ["Ana,12,81.5", "Bo,13,92", "Cy,12,77"]\n',
             solution='from dataclasses import dataclass\n\nROWS = ["Ana,12,81.5", "Bo,13,92", "Cy,12,77"]\n\n\n@dataclass\nclass Student:\n    name: str\n    age: int\n    score: float\n\n\nstudents = []\nfor row in ROWS:\n    name, age, score = row.split(",")\n    students.append(Student(name, int(age), float(score)))\nprint(students)\nprint("Best:", max(students, key=lambda s: s.score).name)',
             out="[Student(name='Ana', age=12, score=81.5), Student(name='Bo', age=13, score=92.0), Student(name='Cy', age=12, score=77.0)]\nBest: Bo",
             tests=[T("types", "[type(students[0].age).__name__, type(students[1].score).__name__]", ["int", "float"], hidden=True)], hints=["Split each row on commas.", "int() and float() before making the object."]),
        task("advanced", "Order with items", "Write dataclasses `Item(name: str, price: float, qty: int = 1)` with a `total()` method, and `Order(customer: str, items: list[Item])` (a fresh list by default) with `add(item)` and `total()`. Print the receipt:\n\n```\nOrder for Ana\n  2 x Tea = £3.00\n  1 x Cake = £2.75\nTotal: £5.75\n```",
             requirements=["Use field(default_factory=list)."], constraints=MOD, starter="from dataclasses import dataclass, field\n",
             solution='from dataclasses import dataclass, field\n\n\n@dataclass\nclass Item:\n    name: str\n    price: float\n    qty: int = 1\n\n    def total(self) -> float:\n        return self.price * self.qty\n\n\n@dataclass\nclass Order:\n    customer: str\n    items: list[Item] = field(default_factory=list)\n\n    def add(self, item: Item) -> None:\n        self.items.append(item)\n\n    def total(self) -> float:\n        return sum(i.total() for i in self.items)\n\n\norder = Order("Ana")\norder.add(Item("Tea", 1.5, 2))\norder.add(Item("Cake", 2.75))\nprint("Order for", order.customer)\nfor i in order.items:\n    print(f"  {i.qty} x {i.name} = £{i.total():.2f}")\nprint(f"Total: £{order.total():.2f}")',
             out="Order for Ana\n  2 x Tea = £3.00\n  1 x Cake = £2.75\nTotal: £5.75", tests=[T("empty", "[Order('x').total(), Order('y').items is not Order('z').items]", [0, True], hidden=True)], hints=["Order.total sums each item's total().", "items: list[Item] = field(default_factory=list)"]),
        task("advanced", "Computed field", "Write a dataclass `Product` with `name: str`, `price: float`, `vat_rate: float = 0.2`, and a field `price_with_vat: float` that is left out of `__init__` (`field(init=False)`) and worked out in `__post_init__`, rounded to 2 places:\n\n```\nProduct(name='Lamp', price=20.0, vat_rate=0.2, price_with_vat=24.0)\nProduct(name='Book', price=8.99, vat_rate=0.0, price_with_vat=8.99)\n```",
             requirements=["Use field(init=False) and __post_init__."], constraints=MOD, starter="from dataclasses import dataclass, field\n",
             solution='from dataclasses import dataclass, field\n\n\n@dataclass\nclass Product:\n    name: str\n    price: float\n    vat_rate: float = 0.2\n    price_with_vat: float = field(init=False)\n\n    def __post_init__(self) -> None:\n        self.price_with_vat = round(self.price * (1 + self.vat_rate), 2)\n\n\nprint(Product("Lamp", 20.0))\nprint(Product("Book", 8.99, 0.0))',
             out="Product(name='Lamp', price=20.0, vat_rate=0.2, price_with_vat=24.0)\nProduct(name='Book', price=8.99, vat_rate=0.0, price_with_vat=8.99)", tests=[T("computed", "Product('x', 10, 0.5).price_with_vat", 15.0, hidden=True), T("not in init", "_raises(Product, 'x', 1, 0.2, 5)", "TypeError", hidden=True)], hints=["price_with_vat: float = field(init=False)", "Set it in __post_init__."]),
        task("advanced", "To and from dictionaries", "Write a dataclass `Contact` with `name: str`, `email: str` and `tags: list[str]` (default a fresh list). Use `dataclasses.asdict` to turn contacts into dictionaries for JSON, then rebuild them with `Contact(**d)` and check they're equal:\n\n```\n[{\"name\": \"Ana\", \"email\": \"ana@mail.com\", \"tags\": [\"friend\"]}, {\"name\": \"Bo\", \"email\": \"bo@mail.com\", \"tags\": []}]\nSame after reloading: True\n```",
             requirements=["Use asdict, json.dumps, json.loads and **."], constraints=MOD, starter="import json\nfrom dataclasses import dataclass, field, asdict\n",
             solution='import json\nfrom dataclasses import dataclass, field, asdict\n\n\n@dataclass\nclass Contact:\n    name: str\n    email: str\n    tags: list[str] = field(default_factory=list)\n\n\ncontacts = [Contact("Ana", "ana@mail.com", ["friend"]), Contact("Bo", "bo@mail.com")]\ntext = json.dumps([asdict(c) for c in contacts])\nprint(text)\nloaded = [Contact(**d) for d in json.loads(text)]\nprint("Same after reloading:", loaded == contacts)',
             out='[{"name": "Ana", "email": "ana@mail.com", "tags": ["friend"]}, {"name": "Bo", "email": "bo@mail.com", "tags": []}]\nSame after reloading: True', tests=[T("asdict", "asdict(Contact('x', 'y'))", {"name": "x", "email": "y", "tags": []}, hidden=True)], hints=["asdict(c) gives a dictionary of the fields.", "Contact(**d) passes the keys as keyword arguments."]),
        task("debugging", "Fix: shared list", "`= []` isn't allowed as a dataclass default. Fix the field so each playlist gets its own list:\n\n```\nPlaylist(name='Gym', songs=['Run'])\nPlaylist(name='Chill', songs=[])\n```",
             requirements=["Use field(default_factory=list)."], constraints=MOD, starter='from dataclasses import dataclass, field\n\n\n@dataclass\nclass Playlist:\n    name: str\n    songs: list[str] = []\n\n\ngym = Playlist("Gym")\nchill = Playlist("Chill")\ngym.songs.append("Run")\nprint(gym)\nprint(chill)\n',
             solution='from dataclasses import dataclass, field\n\n\n@dataclass\nclass Playlist:\n    name: str\n    songs: list[str] = field(default_factory=list)\n\n\ngym = Playlist("Gym")\nchill = Playlist("Chill")\ngym.songs.append("Run")\nprint(gym)\nprint(chill)', out="Playlist(name='Gym', songs=['Run'])\nPlaylist(name='Chill', songs=[])", hints=["The error is ValueError: mutable default.", "field(default_factory=list)"]),
        task("debugging", "Fix: field order", "A field without a default comes after one with a default, and one field has no type hint so it isn't a field at all. Fix both:\n\n```\nCourse(title='Python', level='beginner', weeks=6)\n```",
             requirements=["Keep the default for weeks."], constraints=MOD, starter='from dataclasses import dataclass\n\n\n@dataclass\nclass Course:\n    title: str\n    weeks: int = 6\n    level = "beginner"\n\n\nprint(Course("Python", "beginner"))\n',
             solution='from dataclasses import dataclass\n\n\n@dataclass\nclass Course:\n    title: str\n    level: str\n    weeks: int = 6\n\n\nprint(Course("Python", "beginner"))', out="Course(title='Python', level='beginner', weeks=6)", hints=["level needs a hint: level: str", "Required fields go before fields with defaults."]),
        task("real-world", "Library loans", "Write a dataclass `Loan(title: str, member: str, days: int)` with a method `fine()` returning £0.25 for each day over 14. Read loans as `title,member,days` until `done` (rows that don't fit print `Bad row`), then print each loan sorted by fine (highest first) and the total of fines:\n\n```\nLoan: Emma,Ana,20\nLoan: Dune,Bo,10\nLoan: oops\nBad row\nLoan: Holes,Cy,16\nLoan: done\nEmma (Ana): £1.50\nHoles (Cy): £0.50\nDune (Bo): £0.00\nTotal fines: £2.00\n```",
             requirements=["Store Loan objects in a list."], constraints=MOD + INP, stdin="Emma,Ana,20\nDune,Bo,10\noops\nHoles,Cy,16\ndone\n", starter="from dataclasses import dataclass\n",
             solution='from dataclasses import dataclass\n\n\n@dataclass\nclass Loan:\n    title: str\n    member: str\n    days: int\n\n    def fine(self) -> float:\n        return max(0, self.days - 14) * 0.25\n\n\nloans: list[Loan] = []\nwhile True:\n    row = input("Loan: ").strip()\n    if row == "done":\n        break\n    parts = row.split(",")\n    if len(parts) != 3 or not parts[2].isdigit():\n        print("Bad row")\n        continue\n    loans.append(Loan(parts[0], parts[1], int(parts[2])))\nfor loan in sorted(loans, key=lambda l: l.fine(), reverse=True):\n    print(f"{loan.title} ({loan.member}): £{loan.fine():.2f}")\nprint(f"Total fines: £{sum(l.fine() for l in loans):.2f}")',
             out="Loan: Emma,Ana,20\nLoan: Dune,Bo,10\nLoan: oops\nBad row\nLoan: Holes,Cy,16\nLoan: done\nEmma (Ana): £1.50\nHoles (Cy): £0.50\nDune (Bo): £0.00\nTotal fines: £2.00", sample_lines=2,
             tests=[T("fine", "[Loan('a', 'b', 14).fine(), Loan('a', 'b', 18).fine()]", [0, 1.0], hidden=True), T("other input", "run_program('X,Y,30\\ndone\\n').split(chr(10))[-2:]", ["X (Y): £4.00", "Total fines: £4.00"], hidden=True)], hints=["max(0, days - 14) * 0.25", "sorted(..., key=lambda l: l.fine(), reverse=True)"]),
    ],
    challenge=challenge("Intermediate", "Inventory records",
        "Write a dataclass `Stock(name: str, qty: int, reorder_at: int = 5)` with a method `needs_reorder()`. Print every item that needs reordering, sorted by name:\n\n```\nStock(name='eggs', qty=2, reorder_at=5)\nStock(name='milk', qty=3, reorder_at=4)\n```",
        requirements=["Use a list comprehension and sorted with a key."], constraints=MOD, starter='from dataclasses import dataclass\n',
        solution='from dataclasses import dataclass\n\n\n@dataclass\nclass Stock:\n    name: str\n    qty: int\n    reorder_at: int = 5\n\n    def needs_reorder(self) -> bool:\n        return self.qty <= self.reorder_at\n\n\nitems = [Stock("milk", 3, 4), Stock("bread", 9), Stock("eggs", 2)]\nlow = [s for s in items if s.needs_reorder()]\nfor s in sorted(low, key=lambda s: s.name):\n    print(s)',
        out="Stock(name='eggs', qty=2, reorder_at=5)\nStock(name='milk', qty=3, reorder_at=4)", tests=[T("boundary", "[Stock('a', 5).needs_reorder(), Stock('b', 6).needs_reorder()]", [True, False], hidden=True)],
        hints=["qty <= reorder_at", "sorted(low, key=lambda s: s.name)"]),
)

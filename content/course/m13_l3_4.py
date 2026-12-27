"""Module 13, lessons 3-4: Constructors and Attributes."""
from lib import *
from m11_l1_2 import INP, mk
from m12_l1_2 import MOD
from m13_l1_2 import has_class

PET = D('''
    class Pet:
        def __init__(self, name, age):
            self.name = name
            self.age = age
''') + "\n\n"

STUDENT = D('''
    class Student:
        school = "Hillside"

        def __init__(self, name, year):
            self.name = name
            self.year = year
''') + "\n\n"

L3 = lesson(
    title="Constructors",
    minutes=40,
    objectives=[
        "Write an `__init__` method that sets up every new object.",
        "Explain what `self` is.",
        "Give constructor parameters default values.",
        "Reject bad values in the constructor with `raise`.",
        "Build many objects from lists, dictionaries and files.",
    ],
    intro=P("""
        In the last lesson every object started empty, and you had to remember to give it a name and an age. Forget one and the program crashes later with AttributeError.

        A **constructor** fixes that: a special method that runs automatically whenever an object is created, so every object starts complete.
    """),
    definition=P("""
        The constructor is a method called `__init__` (two underscores each side). Python calls it every time you create an object:

        ```
        class Pet:
            def __init__(self, name, age):
                self.name = name
                self.age = age

        rex = Pet("Rex", 3)
        ```

        `Pet("Rex", 3)` makes a new empty object, passes it to `__init__` as `self`, along with `"Rex"` and `3`, and gives back the finished object.
    """),
    why=P("""
        - **Complete objects**: every Pet always has a name and an age.
        - **Less code**: one line makes an object instead of three.
        - **Safety**: the constructor can refuse impossible values.
    """),
    how=P("""
        1. Inside the class, write `def __init__(self, ...):` with a parameter for each value.
        2. Store each one on the object: `self.name = name`.
        3. Create objects by calling the class with those values: `Pet("Rex", 3)`.
        4. Give optional values defaults: `def __init__(self, name, age=0):`.
        5. Check values and `raise ValueError(...)` for bad ones.
    """),
    syntax=dict(
        code=D('''
            class Pet:
                def __init__(self, name, age=0):
                    self.name = name
                    self.age = age

            rex = Pet("Rex", 3)
            print(rex.name, rex.age, Pet("Tom").age)
        '''),
        notes=[
            "The class.",
            "The constructor: self, then the values; age is optional.",
            "Store the name on the new object.",
            "Store the age.",
            "Python calls __init__ with self = the new object.",
            "Rex 3 0",
        ],
    ),
    explanation=[
        dict(heading="__init__", body=P("""
            `__init__` runs **once per object**, straight after the object is made. It doesn't return anything: its job is to fill in the new object's attributes. You never call it yourself; calling the class does.
        """)),
        dict(heading="self", body=P("""
            `self` is the object being set up. When you write `Pet("Rex", 3)`, Python does roughly:

            ```
            obj = (a new empty Pet)
            Pet.__init__(obj, "Rex", 3)
            ```

            So `self.name = name` means "this object's name is the name I was given". `self` is just a convention, but everyone uses it.
        """)),
        dict(heading="Parameters and defaults", body=P("""
            Constructor parameters work like any function's: positional, keyword and defaults.

            ```
            def __init__(self, name, age=0, tricks=None):
                self.tricks = tricks if tricks is not None else []
            ```

            Never use a list as a default (`tricks=[]`): every object would share the same list.
        """)),
        dict(heading="Checking values in __init__", body=P("""
            ```
            def __init__(self, name, age):
                if age < 0:
                    raise ValueError("age can't be negative")
                self.name = name.strip().title()
                self.age = age
            ```

            If `__init__` raises, no object is created. You can also tidy values, like the name above.
        """)),
        dict(heading="Building objects from data", body=P("""
            ```
            DATA = [("Rex", 3), ("Tom", 5)]
            pets = [Pet(name, age) for name, age in DATA]
            pets = [Pet(*row) for row in DATA]
            pets = [Pet(**d) for d in [{"name": "Rex", "age": 3}]]
            ```

            `*row` spreads a tuple into arguments; `**d` spreads a dictionary into keyword arguments.
        """)),
    ],
    examples=[
        example("A constructor", '''
            class Pet:
                def __init__(self, name, age):
                    self.name = name
                    self.age = age

            rex = Pet("Rex", 3)
            print(rex.name, rex.age)
        ''', "Rex 3", [
            "The class.",
            "The constructor takes a name and an age.",
            "Store the name on this object.",
            "And the age.",
            "One line makes a complete pet.",
            "Both attributes are there.",
        ]),
        example("__init__ runs for every object", '''
            class Ticket:
                def __init__(self, seat):
                    print("Making ticket", seat)
                    self.seat = seat

            a = Ticket("A1")
            b = Ticket("B7")
            print(a.seat, b.seat)
        ''', "Making ticket A1\nMaking ticket B7\nA1 B7", [
            "The class.",
            "A constructor with one value.",
            "Shows when it runs.",
            "Store the seat.",
            "First object: __init__ runs.",
            "Second object: it runs again.",
            "Each has its own seat.",
        ]),
        example("Defaults", '''
            class Player:
                def __init__(self, name, lives=3):
                    self.name = name
                    self.lives = lives

            print(Player("Ana").lives, Player("Bo", lives=5).lives)
        ''', "3 5", [
            "The class.",
            "lives is optional.",
            "Store the name.",
            "Store the lives.",
            "The default, then a keyword argument.",
        ]),
        example("Refusing bad values", '''
            class Pet:
                def __init__(self, name, age):
                    if age < 0:
                        raise ValueError("age can't be negative")
                    self.name = name
                    self.age = age

            try:
                Pet("Rex", -1)
            except ValueError as e:
                print("Not created:", e)
        ''', "Not created: age can't be negative", [
            "The class.",
            "The constructor.",
            "Check the age first.",
            "Stop with an error.",
            "Only reached for good values.",
            "Store the age.",
            "Try to make a pet...",
            "...with a bad age.",
            "Catch the error...",
            "...and report it.",
        ]),
        example("Objects from a list", '''
            class Pet:
                def __init__(self, name, age):
                    self.name = name
                    self.age = age

            DATA = [("Rex", 3), ("Tom", 5)]
            pets = [Pet(*row) for row in DATA]
            print([p.name for p in pets], sum(p.age for p in pets))
        ''', "['Rex', 'Tom'] 8", [
            "The class.",
            "The constructor.",
            "Store the name.",
            "Store the age.",
            "Some data.",
            "*row passes each tuple's values to __init__.",
            "The names and the total age.",
        ]),
    ],
    applications=[
        dict(title="Games", body="Enemy(x, y, health) creates each enemy ready to play."),
        dict(title="Shops", body="Product(name, price) refuses negative prices."),
        dict(title="Loading data", body="One object per row of a CSV file."),
        dict(title="Settings", body="Config(width=800, height=600) with sensible defaults."),
    ],
    comparison=dict(
        title="Without and with a constructor",
        intro="The same pet, two ways.",
        columns=["", "Without __init__", "With __init__"],
        rows=[
            ["Creating", "rex = Pet(); rex.name = ...; rex.age = ...", "rex = Pet(\"Rex\", 3)"],
            ["Forgetting a value", "AttributeError later", "TypeError at once"],
            ["Checking values", "everywhere", "in one place"],
        ],
    ),
    mistakes=[
        mistake("Forgetting self", '''
            def __init__(name, age):     # TypeError when creating
                self.name = name
        ''', '''
            def __init__(self, name, age):
                self.name = name
        ''', "self is always the first parameter."),
        mistake("Not storing on self", '''
            def __init__(self, name):
                name = name              # a local variable, lost at once
        ''', '''
            def __init__(self, name):
                self.name = name
        ''', "Only self.something stays with the object."),
        mistake("One underscore, or misspelt", '''
            def _init_(self, name): ...
            def __int__(self, name): ...
        ''', '''
            def __init__(self, name): ...
        ''', "It must be exactly __init__, or Python won't call it."),
        mistake("A list as a default", '''
            def __init__(self, name, tricks=[]):
                self.tricks = tricks     # shared by every pet!
        ''', '''
            def __init__(self, name, tricks=None):
                self.tricks = tricks if tricks is not None else []
        ''', "Defaults are made once; use None and make a new list."),
    ],
    best=[
        "Set every attribute the object will ever have in __init__.",
        "Keep the parameter names the same as the attribute names.",
        "Validate and tidy values in the constructor.",
        "Use None, not [] or {}, as a default.",
        "Keep __init__ short: no printing or input.",
    ],
    summary=[
        "__init__ runs automatically for each new object.",
        "self is the object being created.",
        "self.name = name stores a value on the object.",
        "Parameters can have defaults.",
        "Raising in __init__ stops a bad object being made.",
    ],
    quiz=[
        output('''
            class Box:
                def __init__(self, size):
                    self.size = size
            print(Box(5).size + Box(2).size)
        ''', ["7", "52", "5"], 0, "Each Box stores its own size.",
            whys={1: "The sizes are numbers.", 2: "Both boxes are used."}, topic="__init__"),
        output('''
            class Lamp:
                def __init__(self, on=False):
                    self.on = on
            print(Lamp().on, Lamp(True).on)
        ''', ["False True", "True True", "False False"], 0, "The default is used when no value is given.",
            whys={1: "Lamp() uses the default.", 2: "Lamp(True) passes True."}, topic="Parameters and defaults"),
        output('''
            class Pet:
                def __init__(self, name):
                    print("hello", name)
                    self.name = name
            a = Pet("Rex")
            b = a
        ''', ["hello Rex", "hello Rex\nhello Rex", "Nothing"], 0, "b = a makes no new object, so __init__ runs once.",
            whys={1: "Only one object is created.", 2: "__init__ runs when Pet(...) is called."}, topic="self"),
        output('''
            class Pet:
                def __init__(self, name, age):
                    self.name = name
                    self.age = age
            pets = [Pet(*r) for r in [("Rex", 3), ("Tom", 5)]]
            print(pets[1].name)
        ''', ["Tom", "Rex", "5"], 0, "*r spreads each tuple into the constructor.",
            whys={1: "Index 1 is the second pet.", 2: "That's its age."}, topic="Building objects from data"),
        choice("What is `self` inside `__init__`?", ["The new object being set up", "The class", "The first value passed in", "A keyword that must be self"], 0,
               "Python passes the new object first.", whys={1: "It's the object, not the class.", 2: "That comes after self.", 3: "It's a convention; any name works."}, topic="self"),
        choice("When does `__init__` run?", ["Every time an object of the class is created", "When the class is defined", "Only if you call it yourself", "When the program ends"], 0,
               "Calling the class runs it.", whys={1: "Defining the class makes no objects.", 2: "You never call it directly.", 3: "That's not when."}, topic="__init__"),
        error('''
            class Pet:
                def __init__(self, name, age):
                    self.name = name
                    self.age = age
            rex = Pet("Rex")
        ''', 4, "The constructor needs an age too.", raises="TypeError", topic="Parameters and defaults"),
        blanks("Complete the constructor so the program prints `Mars 2`.", '''
            class Planet:
                def ___(self, name, moons):
                    self.name = name
                    ___.moons = moons
            p = Planet("Mars", 2)
            print(p.name, p.moons)
        ''', ["__init__", "self", "init", "Planet"], ["__init__", "self"], "__init__ and self.moons.", expect="Mars 2", topic="__init__"),
        match([["def __init__(self, ...)", "The constructor"], ["self", "The object being set up"], ["self.age = age", "Stores a value on it"], ["raise ValueError(...)", "Stops a bad object"]],
              prompt="Match each piece to its job.", topic="Checking values in __init__"),
        arrange("Arrange the lines so the program prints `Ana 3`.", ["class Player:", "    def __init__(self, name, lives=3):", "        self.name = name", "        self.lives = lives", "", 'p = Player("Ana")', "print(p.name, p.lives)"],
                "Class, constructor, object, print.", expect="Ana 3", topic="Parameters and defaults"),
        write("Write a class `Book` whose constructor stores `title` and `pages`. Create `Book(\"Holes\", 240)` and print `Holes 240`.", "Holes 240", '''
            class Book:
                def __init__(self, title, pages):
                    self.title = title
                    self.pages = pages

            b = Book("Holes", 240)
            print(b.title, b.pages)
        ''', "self.title = title", topic="__init__"),
    ],
    tasks=[
        task("easy", "Pet constructor", "Give `Pet` a constructor that stores `name` and `age`. Create Rex (3) and Tom (5) and print them:\n\n```\nRex is 3\nTom is 5\n```",
             requirements=["Use __init__."], constraints=MOD, starter="class Pet:\n    pass\n\n\n",
             solution=PET + 'for pet in [Pet("Rex", 3), Pet("Tom", 5)]:\n    print(pet.name, "is", pet.age)', out="Rex is 3\nTom is 5",
             tests=[T("constructor", "(lambda p: [p.name, p.age])(Pet('Q', 9))", ["Q", 9], hidden=True)], hints=["def __init__(self, name, age):", "self.name = name"]),
        task("easy", "Rectangle", "Write a class `Rectangle` whose constructor stores `width` and `height`. Make a 4 × 7 rectangle and print its area and perimeter (worked out outside the class):\n\n```\nArea: 28\nPerimeter: 22\n```",
             requirements=["Store both values on self."], constraints=MOD, starter="",
             solution='class Rectangle:\n    def __init__(self, width, height):\n        self.width = width\n        self.height = height\n\n\nr = Rectangle(4, 7)\nprint("Area:", r.width * r.height)\nprint("Perimeter:", 2 * (r.width + r.height))', out="Area: 28\nPerimeter: 22",
             tests=[T("Rectangle", "(lambda r: [r.width, r.height])(Rectangle(2, 3))", [2, 3], hidden=True)], hints=["self.width = width", "r.width * r.height"]),
        task("easy", "Default lives", "Write `Player(name, lives=3)`. Make Ana with the default and Bo with 5 lives:\n\n```\nAna: 3 lives\nBo: 5 lives\n```",
             requirements=["Give lives a default."], constraints=MOD, starter="",
             solution='class Player:\n    def __init__(self, name, lives=3):\n        self.name = name\n        self.lives = lives\n\n\nfor p in [Player("Ana"), Player("Bo", 5)]:\n    print(f"{p.name}: {p.lives} lives")', out="Ana: 3 lives\nBo: 5 lives",
             tests=[T("default", "Player('x').lives", 3, hidden=True)], hints=["def __init__(self, name, lives=3):", "Player(\"Ana\") uses the default."]),
        task("easy", "Watch it run", "Write a class `Ticket` whose constructor prints `Printing ticket for SEAT` and stores the seat. Make tickets for each seat in SEATS, then print how many were made:\n\n```\nPrinting ticket for A1\nPrinting ticket for A2\nPrinting ticket for B5\n3 tickets\n```",
             requirements=["The print goes inside __init__."], constraints=MOD, starter='SEATS = ["A1", "A2", "B5"]\n',
             solution='class Ticket:\n    def __init__(self, seat):\n        print("Printing ticket for", seat)\n        self.seat = seat\n\n\nSEATS = ["A1", "A2", "B5"]\ntickets = [Ticket(seat) for seat in SEATS]\nprint(len(tickets), "tickets")', out="Printing ticket for A1\nPrinting ticket for A2\nPrinting ticket for B5\n3 tickets",
             tests=[T("prints", "output_of(Ticket, 'Z9')", "Printing ticket for Z9", hidden=True)], hints=["__init__ runs once per Ticket(...).", "A list comprehension makes them all."]),
        task("easy", "Keyword arguments", "Write `Pizza(size, topping=\"cheese\", extra_cheese=False)`. Create the three pizzas shown using keyword arguments and print each:\n\n```\nlarge cheese False\nsmall ham False\nmedium cheese True\n```",
             requirements=["Use keyword arguments for at least one pizza."], constraints=MOD, starter="",
             solution='class Pizza:\n    def __init__(self, size, topping="cheese", extra_cheese=False):\n        self.size = size\n        self.topping = topping\n        self.extra_cheese = extra_cheese\n\n\nfor p in [Pizza("large"), Pizza("small", topping="ham"), Pizza("medium", extra_cheese=True)]:\n    print(p.size, p.topping, p.extra_cheese)', out="large cheese False\nsmall ham False\nmedium cheese True",
             tests=[T("defaults", "(lambda p: [p.topping, p.extra_cheese])(Pizza('x'))", ["cheese", False], hidden=True)], hints=["Two defaults in the constructor.", "Pizza(\"medium\", extra_cheese=True)"]),
        task("intermediate", "Tidy on the way in", "Write `Contact(name, email)` whose constructor stores the name in title case and the email in lower case, both with spaces stripped:\n\n```\nAna Diaz <ana@mail.com>\nBo Li <bo@mail.com>\n```",
             requirements=["Tidy the values in __init__."], constraints=MOD, starter='DATA = [("  ana diaz", "ANA@Mail.com "), ("BO LI", " bo@MAIL.com")]\n',
             solution='class Contact:\n    def __init__(self, name, email):\n        self.name = name.strip().title()\n        self.email = email.strip().lower()\n\n\nDATA = [("  ana diaz", "ANA@Mail.com "), ("BO LI", " bo@MAIL.com")]\nfor c in [Contact(*row) for row in DATA]:\n    print(f"{c.name} <{c.email}>")', out="Ana Diaz <ana@mail.com>\nBo Li <bo@mail.com>",
             tests=[T("tidy", "(lambda c: [c.name, c.email])(Contact(' cy  ', ' X@Y.Z '))", ["Cy", "x@y.z"], hidden=True)], hints=["self.name = name.strip().title()", "Contact(*row) passes both values."]),
        task("intermediate", "No negative prices", "Write `Product(name, price)` that raises `ValueError(\"price can't be negative\")` for a negative price. Try each item in ITEMS:\n\n```\nAdded tea at £1.50\nNot added: price can't be negative\nAdded cake at £2.75\n```",
             requirements=["Raise in __init__; catch outside."], constraints=MOD, starter='ITEMS = [("tea", 1.5), ("soup", -3), ("cake", 2.75)]\n',
             solution='class Product:\n    def __init__(self, name, price):\n        if price < 0:\n            raise ValueError("price can\'t be negative")\n        self.name = name\n        self.price = price\n\n\nITEMS = [("tea", 1.5), ("soup", -3), ("cake", 2.75)]\nfor name, price in ITEMS:\n    try:\n        p = Product(name, price)\n    except ValueError as e:\n        print("Not added:", e)\n    else:\n        print(f"Added {p.name} at £{p.price:.2f}")',
             out="Added tea at £1.50\nNot added: price can't be negative\nAdded cake at £2.75", tests=[T("raises", "_raises(Product, 'x', -0.01)", "ValueError", hidden=True), T("zero ok", "Product('x', 0).price", 0, hidden=True)], hints=["if price < 0: raise ValueError(...)", "try / except / else around Product(...)."]),
        task("intermediate", "Objects from dictionaries", "Build `Student` objects from ROWS using `**row`, then print each student and the school (a class attribute):\n\n```\nAna (year 8) at Hillside\nBo (year 9) at Hillside\n```",
             requirements=["Use Student(**row)."], constraints=MOD, starter=STUDENT + 'ROWS = [{"name": "Ana", "year": 8}, {"year": 9, "name": "Bo"}]\n',
             solution=STUDENT + 'ROWS = [{"name": "Ana", "year": 8}, {"year": 9, "name": "Bo"}]\nfor s in [Student(**row) for row in ROWS]:\n    print(f"{s.name} (year {s.year}) at {s.school}")', out="Ana (year 8) at Hillside\nBo (year 9) at Hillside",
             tests=[T("**", "'**' in _SOURCE", True, hidden=True)], hints=["**row turns keys into keyword arguments.", "s.school reads the class attribute."]),
        task("intermediate", "Safe tricks list", "Write `Dog(name, tricks=None)` that gives each dog its **own** list. Teach Rex `sit`; Tom must still have no tricks:\n\n```\nRex: ['sit']\nTom: []\n```",
             requirements=["Don't use [] as a default."], constraints=MOD, starter="",
             solution='class Dog:\n    def __init__(self, name, tricks=None):\n        self.name = name\n        self.tricks = tricks if tricks is not None else []\n\n\nrex = Dog("Rex")\ntom = Dog("Tom")\nrex.tricks.append("sit")\nprint(f"{rex.name}: {rex.tricks}")\nprint(f"{tom.name}: {tom.tricks}")', out="Rex: ['sit']\nTom: []",
             tests=[T("separate", "Dog('a').tricks is not Dog('b').tricks", True, hidden=True), T("given", "Dog('a', ['x']).tricks", ["x"], hidden=True)], hints=["tricks=None in the signature.", "Make a new [] inside __init__ when it's None."]),
        task("intermediate", "Load from CSV", "Read `pets.csv` with the csv module and make a `Pet` for each row (age as an int). Print each pet and the oldest:\n\n```\nRex (3)\nTom (5)\nPolly (1)\nOldest: Tom\n```",
             requirements=["One Pet object per row."], constraints=MOD, starter=mk("pets.csv", "name,age\nRex,3\nTom,5\nPolly,1\n") + PET,
             solution=mk("pets.csv", "name,age\nRex,3\nTom,5\nPolly,1\n") + 'import csv\n\n\n' + PET + 'with open("pets.csv", encoding="utf-8", newline="") as f:\n    pets = [Pet(row["name"], int(row["age"])) for row in csv.DictReader(f)]\nfor p in pets:\n    print(f"{p.name} ({p.age})")\nprint("Oldest:", max(pets, key=lambda p: p.age).name)',
             out="Rex (3)\nTom (5)\nPolly (1)\nOldest: Tom", tests=[T("ints", "all(isinstance(p.age, int) for p in pets)", True, hidden=True)], hints=["csv.DictReader gives a dictionary per row.", "int(row[\"age\"])"]),
        task("advanced", "Validated time", "Write `Time(hours, minutes)` that raises ValueError with `hours must be 0-23` or `minutes must be 0-59`. Print each valid time as HH:MM, and the error for the others:\n\n```\n09:05\nError: minutes must be 0-59\n23:59\nError: hours must be 0-23\n```",
             requirements=["Check both values in __init__."], constraints=MOD, starter="TIMES = [(9, 5), (10, 60), (23, 59), (24, 0)]\n",
             solution='class Time:\n    def __init__(self, hours, minutes):\n        if not 0 <= hours <= 23:\n            raise ValueError("hours must be 0-23")\n        if not 0 <= minutes <= 59:\n            raise ValueError("minutes must be 0-59")\n        self.hours = hours\n        self.minutes = minutes\n\n\nTIMES = [(9, 5), (10, 60), (23, 59), (24, 0)]\nfor h, m in TIMES:\n    try:\n        t = Time(h, m)\n    except ValueError as e:\n        print("Error:", e)\n    else:\n        print(f"{t.hours:02}:{t.minutes:02}")',
             out="09:05\nError: minutes must be 0-59\n23:59\nError: hours must be 0-23", tests=[T("edges", "[_raises(Time, -1, 0), _raises(Time, 0, -1), Time(0, 0).minutes]", ["ValueError", "ValueError", 0], hidden=True)], hints=["0 <= hours <= 23", "f\"{t.hours:02}\" pads with a zero."]),
        task("advanced", "ID numbers", "Write `Member(name)` that gives each new member the next ID from a class attribute `next_id = 1` (so IDs are 1, 2, 3...). Make members from NAMES and print them, then the next ID waiting:\n\n```\n#1 Ana\n#2 Bo\n#3 Cy\nNext ID: 4\n```",
             requirements=["The constructor reads and updates Member.next_id."], constraints=MOD, starter='NAMES = ["Ana", "Bo", "Cy"]\n',
             solution='class Member:\n    next_id = 1\n\n    def __init__(self, name):\n        self.name = name\n        self.id = Member.next_id\n        Member.next_id += 1\n\n\nNAMES = ["Ana", "Bo", "Cy"]\nmembers = [Member(n) for n in NAMES]\nfor m in members:\n    print(f"#{m.id} {m.name}")\nprint("Next ID:", Member.next_id)',
             out="#1 Ana\n#2 Bo\n#3 Cy\nNext ID: 4", tests=[T("more", "[Member('x').id, Member('y').id]", [4, 5], hidden=True)], hints=["self.id = Member.next_id", "Member.next_id += 1 (not self.next_id)."]),
        task("advanced", "Parse and build", "Each line of `orders.txt` is `NAME,ITEM,QTY`. Write `Order(name, item, qty)` that strips the text and turns qty into an int (raising ValueError if it isn't a positive whole number). Make orders from the good lines, count the bad ones, and print a summary per item, sorted:\n\n```\ncake: 3\ntea: 5\nSkipped 2 bad lines\n```",
             requirements=["Validation lives in the constructor."], constraints=MOD, starter=mk("orders.txt", "Ana, tea, 2\nBo, cake, 1\nCy, tea, x\nDee, cake, 2\nEli, tea, 3\nFay, soup, 0\n"),
             solution=mk("orders.txt", "Ana, tea, 2\nBo, cake, 1\nCy, tea, x\nDee, cake, 2\nEli, tea, 3\nFay, soup, 0\n") + 'class Order:\n    def __init__(self, name, item, qty):\n        qty = qty.strip()\n        if not qty.isdigit() or int(qty) == 0:\n            raise ValueError("quantity must be a positive whole number")\n        self.name = name.strip()\n        self.item = item.strip()\n        self.qty = int(qty)\n\n\norders = []\nbad = 0\nwith open("orders.txt", encoding="utf-8") as f:\n    for line in f:\n        try:\n            orders.append(Order(*line.split(",")))\n        except ValueError:\n            bad += 1\ntotals = {}\nfor o in orders:\n    totals[o.item] = totals.get(o.item, 0) + o.qty\nfor item in sorted(totals):\n    print(f"{item}: {totals[item]}")\nprint("Skipped", bad, "bad lines")',
             out="cake: 3\ntea: 5\nSkipped 2 bad lines", tests=[T("Order", "(lambda o: [o.name, o.item, o.qty])(Order(' a ', ' b ', ' 4 '))", ["a", "b", 4], hidden=True), T("bad", "_raises(Order, 'a', 'b', '-1')", "ValueError", hidden=True)], hints=["Order(*line.split(\",\")) passes the three parts.", "isdigit() rejects x and -1; also reject 0."]),
        task("debugging", "Fix: values not stored", "The constructor assigns to local variables, so the object never gets its attributes. Fix it:\n\n```\nMatilda by Dahl\n```",
             requirements=["Keep the constructor's parameters."], constraints=MOD, starter='class Book:\n    def __init__(self, title, author):\n        title = title\n        author = author\n\n\nb = Book("Matilda", "Dahl")\nprint(b.title, "by", b.author)\n',
             solution='class Book:\n    def __init__(self, title, author):\n        self.title = title\n        self.author = author\n\n\nb = Book("Matilda", "Dahl")\nprint(b.title, "by", b.author)', out="Matilda by Dahl", hints=["Only attributes on self stay with the object.", "self.title = title"]),
        task("debugging", "Fix: shared basket", "Every customer ends up with the same basket, because the default is a list. Give each customer its own:\n\n```\nAna: ['tea']\nBo: ['cake']\n```",
             requirements=["Keep the basket parameter, with None as its default."], constraints=MOD, starter='class Customer:\n    def __init__(self, name, basket=[]):\n        self.name = name\n        self.basket = basket\n\n\nana = Customer("Ana")\nbo = Customer("Bo")\nana.basket.append("tea")\nbo.basket.append("cake")\nprint("Ana:", ana.basket)\nprint("Bo:", bo.basket)\n',
             solution='class Customer:\n    def __init__(self, name, basket=None):\n        self.name = name\n        self.basket = basket if basket is not None else []\n\n\nana = Customer("Ana")\nbo = Customer("Bo")\nana.basket.append("tea")\nbo.basket.append("cake")\nprint("Ana:", ana.basket)\nprint("Bo:", bo.basket)', out="Ana: ['tea']\nBo: ['cake']",
             tests=[T("separate", "Customer('a').basket is not Customer('b').basket", True, hidden=True)], hints=["A default list is made once and shared.", "basket=None, then make a new list."]),
        task("real-world", "Sign-up form", "Write `Account(username, age)`: the username must be 3–12 letters or digits (`username must be 3-12 letters or digits`), the age 13 or more (`must be 13 or older`). Ask for a username and age until an account is made (bad ages that aren't numbers print `Age must be a number`):\n\n```\nUsername: ab\nAge: 14\nError: username must be 3-12 letters or digits\nUsername: sam99\nAge: ten\nAge must be a number\nUsername: sam99\nAge: 12\nError: must be 13 or older\nUsername: sam99\nAge: 15\nWelcome, sam99!\n```",
             requirements=["Validation lives in the constructor."], constraints=MOD + INP, stdin="ab\n14\nsam99\nten\nsam99\n12\nsam99\n15\n", starter="",
             solution='class Account:\n    def __init__(self, username, age):\n        if not (3 <= len(username) <= 12 and username.isalnum()):\n            raise ValueError("username must be 3-12 letters or digits")\n        if age < 13:\n            raise ValueError("must be 13 or older")\n        self.username = username\n        self.age = age\n\n\nwhile True:\n    username = input("Username: ").strip()\n    try:\n        age = int(input("Age: "))\n    except ValueError:\n        print("Age must be a number")\n        continue\n    try:\n        account = Account(username, age)\n    except ValueError as e:\n        print("Error:", e)\n    else:\n        print(f"Welcome, {account.username}!")\n        break',
             out="Username: ab\nAge: 14\nError: username must be 3-12 letters or digits\nUsername: sam99\nAge: ten\nAge must be a number\nUsername: sam99\nAge: 12\nError: must be 13 or older\nUsername: sam99\nAge: 15\nWelcome, sam99!", sample_lines=3,
             tests=[T("rules", "[_raises(Account, 'a b c', 20), _raises(Account, 'abcdefghijklm', 20), Account('abc', 13).age]", ["ValueError", "ValueError", 13], hidden=True)], hints=["isalnum() checks letters and digits only.", "Two try blocks: one for int(), one for Account()."]),
    ],
    challenge=challenge("Intermediate", "Fraction maker",
        "Write `Fraction(top, bottom)` that raises `ValueError(\"bottom can't be zero\")`, and stores the fraction in lowest terms (use `math.gcd`) with the sign on top. Print each:\n\n```\n1/2\n-3/4\nError: bottom can't be zero\n5/1\n```",
        requirements=["Simplify in the constructor."], constraints=MOD, starter="PAIRS = [(2, 4), (6, -8), (1, 0), (10, 2)]\n",
        solution='import math\n\n\nclass Fraction:\n    def __init__(self, top, bottom):\n        if bottom == 0:\n            raise ValueError("bottom can\'t be zero")\n        if bottom < 0:\n            top, bottom = -top, -bottom\n        d = math.gcd(top, bottom)\n        self.top = top // d\n        self.bottom = bottom // d\n\n\nPAIRS = [(2, 4), (6, -8), (1, 0), (10, 2)]\nfor top, bottom in PAIRS:\n    try:\n        f = Fraction(top, bottom)\n    except ValueError as e:\n        print("Error:", e)\n    else:\n        print(f"{f.top}/{f.bottom}")',
        out="1/2\n-3/4\nError: bottom can't be zero\n5/1", tests=[T("more", "(lambda f: [f.top, f.bottom])(Fraction(-4, -6))", [2, 3], hidden=True)],
        hints=["Move a negative sign from the bottom to the top first.", "Divide both by math.gcd(top, bottom)."]),
)


L4 = lesson(
    title="Attributes",
    minutes=40,
    objectives=[
        "Use instance attributes to hold each object's own data.",
        "Tell class attributes from instance attributes.",
        "Change attributes safely, including lists inside objects.",
        "Work with attributes by name using `getattr`, `setattr` and `hasattr`.",
        "Look inside an object with `vars()` and `__dict__`.",
    ],
    intro=P("""
        Attributes are an object's data: a pet's name, an account's balance, a player's score. You've been creating them in constructors; this lesson looks at them closely: where they live, how Python finds them, and how to work with them when you only know their names as text.
    """),
    definition=P("""
        An **attribute** is a name attached to an object with a dot.

        - **Instance attributes** (`self.name = ...`) belong to one object.
        - **Class attributes** (written in the class body) are shared by all objects of the class.

        When you read `rex.legs`, Python looks on the object first, then on its class.
    """),
    why=P("""
        - **Each object's own state**: two accounts, two balances.
        - **Shared defaults and constants**: one place for values every object needs.
        - **Flexible code**: `getattr(obj, field)` can read whichever field the user chose.
    """),
    how=P("""
        1. Set per-object data in `__init__` with `self.attr = value`.
        2. Put values shared by all objects in the class body.
        3. Read with `obj.attr`; change with `obj.attr = new` (that changes only that object).
        4. When the attribute's name is in a variable, use `getattr(obj, name)` and `setattr(obj, name, value)`.
        5. `vars(obj)` shows all of an object's own attributes as a dictionary.
    """),
    syntax=dict(
        code=D('''
            class Dog:
                legs = 4
                def __init__(self, name):
                    self.name = name

            rex = Dog("Rex")
            print(rex.legs, getattr(rex, "name"), vars(rex))
        '''),
        notes=[
            "The class.",
            "A class attribute: shared.",
            "The constructor.",
            "An instance attribute: this dog's own.",
            "Make a dog.",
            "4 Rex {'name': 'Rex'}: legs comes from the class.",
        ],
    ),
    explanation=[
        dict(heading="Instance attributes", body=P("""
            Instance attributes hold the data that differs between objects. Set them all in `__init__` so every object has the same set:

            ```
            self.name = name
            self.score = 0       # every player starts at 0
            ```
        """)),
        dict(heading="Class and instance attributes", body=P("""
            Reading `obj.x` looks on the object first, then on the class. **Assigning** `obj.x = ...` always creates or changes the object's own attribute, which then **hides** the class one for that object only:

            ```
            class Dog:
                legs = 4
            tripod = Dog()
            tripod.legs = 3     # only tripod; Dog.legs is still 4
            ```

            To change the shared value, assign through the class: `Dog.legs = 5`.
        """)),
        dict(heading="Changing attributes", body=P("""
            ```
            player.score += 10          # replace the value
            player.items.append("key")  # change a list inside the object
            ```

            A mutable class attribute (a list or dict in the class body) is shared: appending through one object changes it for all. Put per-object lists in `__init__`.
        """)),
        dict(heading="getattr, setattr and hasattr", body=P("""
            When the attribute's name is a string:

            ```
            field = "age"
            getattr(rex, field)            # rex.age
            getattr(rex, "colour", "?")    # a default instead of AttributeError
            setattr(rex, field, 4)         # rex.age = 4
            hasattr(rex, "owner")          # False
            ```
        """)),
        dict(heading="vars() and __dict__", body=P("""
            An object keeps its own attributes in a dictionary:

            ```
            vars(rex)        # {'name': 'Rex', 'age': 3}
            rex.__dict__     # the same dictionary
            ```

            Class attributes aren't in it: they live in the class. `vars()` is handy for printing or saving an object.
        """)),
    ],
    examples=[
        example("Shared and own", '''
            class Dog:
                legs = 4
                def __init__(self, name):
                    self.name = name

            a = Dog("Rex")
            b = Dog("Tom")
            print(a.name, b.name, a.legs, b.legs)
        ''', "Rex Tom 4 4", [
            "The class.",
            "Shared by every dog.",
            "The constructor.",
            "Each dog's own name.",
            "One dog.",
            "Another.",
            "Own names, shared legs.",
        ]),
        example("Hiding a class attribute", '''
            class Dog:
                legs = 4

            tripod = Dog()
            tripod.legs = 3
            print(tripod.legs, Dog().legs, Dog.legs)
        ''', "3 4 4", [
            "The class.",
            "The shared value.",
            "One dog.",
            "Its own attribute hides the class one.",
            "Other dogs and the class still say 4.",
        ]),
        example("The shared list trap", '''
            class Team:
                members = []

            red = Team()
            blue = Team()
            red.members.append("Ana")
            print(blue.members)
        ''', "['Ana']", [
            "The class.",
            "One list, shared by every team!",
            "One team.",
            "Another.",
            "Change the list through red...",
            "...blue sees it too.",
        ]),
        example("Attributes by name", '''
            class Pet:
                def __init__(self, name, age):
                    self.name = name
                    self.age = age

            rex = Pet("Rex", 3)
            for field in ["name", "age"]:
                print(field, "=", getattr(rex, field))
            setattr(rex, "age", 4)
            print(rex.age, hasattr(rex, "owner"))
        ''', "name = Rex\nage = 3\n4 False", [
            "The class.",
            "The constructor.",
            "Store the name.",
            "Store the age.",
            "A pet.",
            "Loop over field names as text...",
            "...and read each one.",
            "Change age by name.",
            "The new age; no owner attribute.",
        ]),
        example("Looking inside", '''
            class Pet:
                kind = "pet"
                def __init__(self, name, age):
                    self.name = name
                    self.age = age

            rex = Pet("Rex", 3)
            print(vars(rex))
            print("kind" in vars(rex), rex.kind)
        ''', "{'name': 'Rex', 'age': 3}\nFalse pet", [
            "The class.",
            "A class attribute.",
            "The constructor.",
            "Instance attribute.",
            "Instance attribute.",
            "A pet.",
            "Its own attributes as a dictionary.",
            "kind isn't its own, but it can still read it.",
        ]),
    ],
    applications=[
        dict(title="Saving objects", body="json.dump(vars(obj), f) saves an object's data."),
        dict(title="Sorting by a chosen field", body="sorted(books, key=lambda b: getattr(b, field))."),
        dict(title="Defaults", body="A class attribute such as currency = \"GBP\" for every account."),
        dict(title="Forms", body="setattr(profile, field, value) for whichever field was edited."),
    ],
    comparison=dict(
        title="Class versus instance attributes",
        intro="Where a value lives decides who shares it.",
        columns=["", "Class attribute", "Instance attribute"],
        rows=[
            ["Written", "in the class body", "self.x = ... in methods"],
            ["Shared by", "every object", "one object"],
            ["Change for all", "Class.x = ...", "not possible"],
            ["In vars(obj)", "no", "yes"],
        ],
    ),
    mistakes=[
        mistake("Changing a class attribute through an object", '''
            rex.legs = 5      # only rex changes
        ''', '''
            Dog.legs = 5      # every dog
        ''', "Assigning through an object creates its own attribute."),
        mistake("A list in the class body", '''
            class Team:
                members = []      # shared by all teams
        ''', '''
            class Team:
                def __init__(self):
                    self.members = []
        ''', "Per-object lists belong in __init__."),
        mistake("getattr without a default", '''
            getattr(rex, "colour")        # AttributeError
        ''', '''
            getattr(rex, "colour", "unknown")
        ''', "Give a default when the attribute might be missing."),
        mistake("Creating attributes outside __init__", '''
            rex = Pet("Rex", 3)
            rex.owner = "Ana"     # only some pets have an owner
        ''', '''
            def __init__(self, name, age, owner=None):
                self.owner = owner
        ''', "Give every object the same attributes."),
    ],
    best=[
        "Create every instance attribute in __init__.",
        "Use class attributes for constants and shared defaults.",
        "Never put a list or dict in the class body unless it's meant to be shared.",
        "Use getattr with a default when a name comes from outside.",
        "Use vars() for quick inspection and saving.",
    ],
    summary=[
        "Instance attributes belong to one object; class attributes are shared.",
        "Python looks on the object first, then the class.",
        "Assigning through an object hides the class attribute for that object.",
        "getattr, setattr and hasattr work with names as strings.",
        "vars(obj) and obj.__dict__ show an object's own attributes.",
    ],
    quiz=[
        output('''
            class Car:
                wheels = 4
            a = Car()
            a.wheels = 3
            print(a.wheels, Car.wheels)
        ''', ["3 4", "3 3", "4 4"], 0, "a gets its own attribute; the class is unchanged.",
            whys={1: "The class keeps 4.", 2: "a now has its own 3."}, topic="Class and instance attributes"),
        output('''
            class Box:
                items = []
            a = Box()
            b = Box()
            a.items.append(1)
            print(len(b.items))
        ''', ["1", "0", "Error"], 0, "The list lives in the class, so both boxes share it.",
            whys={1: "Appending changes the shared list.", 2: "b can read the class's list."}, topic="Changing attributes"),
        output('''
            class Pet:
                def __init__(self, name):
                    self.name = name
            p = Pet("Rex")
            print(getattr(p, "age", 0), hasattr(p, "name"))
        ''', ["0 True", "AttributeError", "None True"], 0, "getattr's third argument is the default.",
            whys={1: "The default stops the error.", 2: "The default is 0."}, topic="getattr, setattr and hasattr"),
        output('''
            class Pet:
                kind = "pet"
                def __init__(self, name):
                    self.name = name
            print(vars(Pet("Rex")))
        ''', ["{'name': 'Rex'}", "{'kind': 'pet', 'name': 'Rex'}", "{'Rex'}"], 0, "vars shows only the object's own attributes.",
            whys={1: "kind belongs to the class.", 2: "It's a dictionary of name: value."}, topic="vars() and __dict__"),
        choice("Where should a list that each object needs for itself be created?", ["In __init__, as self.name = []", "In the class body", "As a global variable", "In a default parameter: items=[]"], 0,
               "Each call to __init__ makes a new list.", whys={1: "That list would be shared.", 2: "That's shared too.", 3: "Defaults are made once and shared."}, topic="Instance attributes"),
        choice("`field = \"score\"`. How do you set the attribute named by field to 10?", ["setattr(player, field, 10)", "player.field = 10", "player[field] = 10", "getattr(player, field) = 10"], 0,
               "setattr takes the object, the name and the value.", whys={1: "That sets an attribute called field.", 2: "Objects aren't dictionaries.", 3: "You can't assign to a call."}, topic="getattr, setattr and hasattr"),
        error('''
            class Pet:
                def __init__(self, name):
                    self.name = name
            print(getattr(Pet("Rex"), "age"))
        ''', 3, "There's no age attribute and no default.", raises="AttributeError", topic="getattr, setattr and hasattr"),
        blanks("Complete the code so it prints `{'x': 1, 'y': 2}`.", '''
            class Point:
                def __init__(self, x, y):
                    self.x = x
                    ___.y = y
            print(___(Point(1, 2)))
        ''', ["self", "vars", "Point", "dict"], ["self", "vars"], "self.y and vars().", expect="{'x': 1, 'y': 2}", topic="vars() and __dict__"),
        match([["self.name = name", "Instance attribute"], ["legs = 4 in the class body", "Class attribute"], ["Dog.legs = 5", "Changes it for every dog"], ["rex.legs = 3", "Changes it for rex only"]],
              prompt="Match each line to what it does.", topic="Class and instance attributes"),
        arrange("Arrange the lines so the program prints `Rex 3`.", ["class Pet:", "    def __init__(self, name):", "        self.name = name", "", 'p = Pet("Rex")', 'setattr(p, "age", 3)', 'print(p.name, getattr(p, "age"))'],
                "Class, object, set by name, read by name.", expect="Rex 3", topic="getattr, setattr and hasattr"),
        write("Write a class `Point` with a constructor storing `x` and `y`, make `Point(3, 4)` and print `vars()` of it: `{'x': 3, 'y': 4}`.", "{'x': 3, 'y': 4}", '''
            class Point:
                def __init__(self, x, y):
                    self.x = x
                    self.y = y

            print(vars(Point(3, 4)))
        ''', "vars(obj)", topic="Instance attributes"),
    ],
    tasks=[
        task("easy", "Score keeper", "Give `Player` a constructor that stores `name` and sets `score = 0`. Add points from POINTS to Ana and print her score after each:\n\n```\nAna: 10\nAna: 15\nAna: 35\n```",
             requirements=["score starts at 0 in __init__."], constraints=MOD, starter="POINTS = [10, 5, 20]\n",
             solution='class Player:\n    def __init__(self, name):\n        self.name = name\n        self.score = 0\n\n\nPOINTS = [10, 5, 20]\nana = Player("Ana")\nfor p in POINTS:\n    ana.score += p\n    print(f"{ana.name}: {ana.score}")', out="Ana: 10\nAna: 15\nAna: 35",
             tests=[T("starts at 0", "Player('x').score", 0, hidden=True)], hints=["self.score = 0", "ana.score += p"]),
        task("easy", "Shared currency", "`Account` has a class attribute `currency = \"GBP\"` and an instance attribute `balance`. Make two accounts and print each balance with the currency, then change the currency for all to EUR and print again:\n\n```\n50 GBP\n20 GBP\n50 EUR\n20 EUR\n```",
             requirements=["Change the currency through the class."], constraints=MOD, starter="",
             solution='class Account:\n    currency = "GBP"\n\n    def __init__(self, balance):\n        self.balance = balance\n\n\naccounts = [Account(50), Account(20)]\nfor a in accounts:\n    print(a.balance, a.currency)\nAccount.currency = "EUR"\nfor a in accounts:\n    print(a.balance, a.currency)', out="50 GBP\n20 GBP\n50 EUR\n20 EUR",
             tests=[T("class changed", "Account.currency", "EUR", hidden=True)], hints=["currency goes in the class body.", "Account.currency = \"EUR\""]),
        task("easy", "One different dog", "`Dog` has `legs = 4`. Make three dogs, give only the second `legs = 3`, then print each dog's legs and the class's:\n\n```\n4 3 4\nClass: 4\n```",
             requirements=["Only one dog gets its own legs."], constraints=MOD, starter="class Dog:\n    legs = 4\n\n\n",
             solution='class Dog:\n    legs = 4\n\n\ndogs = [Dog(), Dog(), Dog()]\ndogs[1].legs = 3\nprint(*[d.legs for d in dogs])\nprint("Class:", Dog.legs)', out="4 3 4\nClass: 4", tests=[T("class", "Dog.legs", 4, hidden=True)], hints=["dogs[1].legs = 3", "print(*list) prints the values with spaces."]),
        task("easy", "Read a field", "Ask which field to show (`name`, `age` or `owner`) and print it for REX using getattr, or `No such field`:\n\n```\nField: age\n3\n```",
             requirements=["Use getattr with a default or hasattr."], constraints=MOD + INP, stdin="age\n", starter=PET.replace("self.age = age\n", "self.age = age\n        self.owner = \"Ana\"\n") + 'REX = Pet("Rex", 3)\n',
             solution=PET.replace("self.age = age\n", "self.age = age\n        self.owner = \"Ana\"\n") + 'REX = Pet("Rex", 3)\nfield = input("Field: ").strip()\nprint(getattr(REX, field, "No such field"))', out="Field: age\n3", sample_lines=2,
             tests=[T("owner", "run_program('owner\\n').split(chr(10))[1]", "Ana", hidden=True), T("missing", "run_program('colour\\n').split(chr(10))[1]", "No such field", hidden=True)], hints=["getattr(REX, field, \"No such field\")", "The field name comes from input()."]),
        task("easy", "What's inside?", "Print `vars()` of a Pet, then the names of its attributes and whether `kind` (a class attribute) is among them:\n\n```\n{'name': 'Rex', 'age': 3}\n['name', 'age']\nkind is own: False\n```",
             requirements=["Use vars()."], constraints=MOD, starter=PET.replace("class Pet:\n", "class Pet:\n    kind = \"pet\"\n\n"),
             solution=PET.replace("class Pet:\n", "class Pet:\n    kind = \"pet\"\n\n") + 'rex = Pet("Rex", 3)\nprint(vars(rex))\nprint(list(vars(rex)))\nprint("kind is own:", "kind" in vars(rex))', out="{'name': 'Rex', 'age': 3}\n['name', 'age']\nkind is own: False",
             tests=[T("vars", "_calls('vars') >= 1", True, hidden=True)], hints=["vars(rex) is a dictionary.", "list(dict) gives its keys."]),
        task("intermediate", "Inventory items", "Write `Item(name, qty=0)`. Apply each change in CHANGES (`(name, amount)`) to the right item, ignoring unknown names with `Unknown item: NAME`. Print the stock:\n\n```\nUnknown item: forks\napples: 7\npears: 3\n```",
             requirements=["Keep the Item objects in a dictionary by name."], constraints=MOD, starter='CHANGES = [("apples", 5), ("pears", 4), ("forks", 2), ("apples", 2), ("pears", -1)]\n',
             solution='class Item:\n    def __init__(self, name, qty=0):\n        self.name = name\n        self.qty = qty\n\n\nCHANGES = [("apples", 5), ("pears", 4), ("forks", 2), ("apples", 2), ("pears", -1)]\nstock = {name: Item(name) for name in ["apples", "pears"]}\nfor name, amount in CHANGES:\n    if name in stock:\n        stock[name].qty += amount\n    else:\n        print("Unknown item:", name)\nfor item in stock.values():\n    print(f"{item.name}: {item.qty}")',
             out="Unknown item: forks\napples: 7\npears: 3", tests=[T("Item", "Item('x').qty", 0, hidden=True)], hints=["stock = {name: Item(name) for name in [...]}", "stock[name].qty += amount"]),
        task("intermediate", "Fix the shared list", "Each Team should have its own `members` list made in `__init__`. Add members and print each team:\n\n```\nRed: Ana, Cy\nBlue: Bo\n```",
             requirements=["members is created in __init__."], constraints=MOD, starter="class Team:\n    members = []\n\n    def __init__(self, name):\n        self.name = name\n\n\n",
             solution='class Team:\n    def __init__(self, name):\n        self.name = name\n        self.members = []\n\n\nred, blue = Team("Red"), Team("Blue")\nred.members.append("Ana")\nblue.members.append("Bo")\nred.members.append("Cy")\nfor team in [red, blue]:\n    print(f"{team.name}: {\', \'.join(team.members)}")', out="Red: Ana, Cy\nBlue: Bo",
             tests=[T("own lists", "Team('a').members is not Team('b').members", True, hidden=True)], hints=["Remove the class-level list.", "self.members = [] in __init__."]),
        task("intermediate", "Sort by any field", "Ask for a field (`title`, `author` or `pages`) and print BOOKS sorted by it using getattr. An unknown field prints `Can't sort by FIELD`:\n\n```\nSort by: pages\nMatilda (240)\nThe Hobbit (310)\nWonder (315)\n```",
             requirements=["Use getattr in the sort key."], constraints=MOD + INP, stdin="pages\n",
             starter='class Book:\n    def __init__(self, title, author, pages):\n        self.title = title\n        self.author = author\n        self.pages = pages\n\n\nBOOKS = [Book("Wonder", "Palacio", 315), Book("Matilda", "Dahl", 240), Book("The Hobbit", "Tolkien", 310)]\n',
             solution='class Book:\n    def __init__(self, title, author, pages):\n        self.title = title\n        self.author = author\n        self.pages = pages\n\n\nBOOKS = [Book("Wonder", "Palacio", 315), Book("Matilda", "Dahl", 240), Book("The Hobbit", "Tolkien", 310)]\nfield = input("Sort by: ").strip()\nif field in ("title", "author", "pages"):\n    for b in sorted(BOOKS, key=lambda b: getattr(b, field)):\n        print(f"{b.title} ({b.pages})")\nelse:\n    print(f"Can\'t sort by {field}")',
             out="Sort by: pages\nMatilda (240)\nThe Hobbit (310)\nWonder (315)", sample_lines=2,
             tests=[T("author", "run_program('author\\n').split(chr(10))[1:]", ["Matilda (240)", "Wonder (315)", "The Hobbit (310)"], hidden=True), T("bad", "run_program('price\\n').split(chr(10))[1]", "Can't sort by price", hidden=True)], hints=["key=lambda b: getattr(b, field)", "Check the field is allowed first."]),
        task("intermediate", "Apply an update", "UPDATE is a dictionary of new values. Use setattr to apply each key that the profile already has; print `Ignored: KEY` for the others. Then print vars():\n\n```\nIgnored: password\n{'name': 'Ana', 'city': 'Leeds', 'age': 13}\n```",
             requirements=["Use hasattr and setattr."], constraints=MOD, starter='class Profile:\n    def __init__(self, name, city, age):\n        self.name = name\n        self.city = city\n        self.age = age\n\n\nana = Profile("Ana", "York", 12)\nUPDATE = {"city": "Leeds", "password": "x", "age": 13}\n',
             solution='class Profile:\n    def __init__(self, name, city, age):\n        self.name = name\n        self.city = city\n        self.age = age\n\n\nana = Profile("Ana", "York", 12)\nUPDATE = {"city": "Leeds", "password": "x", "age": 13}\nfor key, value in UPDATE.items():\n    if hasattr(ana, key):\n        setattr(ana, key, value)\n    else:\n        print("Ignored:", key)\nprint(vars(ana))',
             out="Ignored: password\n{'name': 'Ana', 'city': 'Leeds', 'age': 13}", tests=[T("not added", "hasattr(ana, 'password')", False, hidden=True)], hints=["hasattr(ana, key)", "setattr(ana, key, value)"]),
        task("intermediate", "Count the instances", "Give `Robot` a class attribute `count = 0` that the constructor increases, and an instance attribute `number` set to the new count. Make robots for NAMES and print them and the total:\n\n```\nRobot 1: Ada\nRobot 2: Bolt\nRobot 3: Cog\nTotal robots: 3\n```",
             requirements=["Update Robot.count, not self.count."], constraints=MOD, starter='NAMES = ["Ada", "Bolt", "Cog"]\n',
             solution='class Robot:\n    count = 0\n\n    def __init__(self, name):\n        Robot.count += 1\n        self.name = name\n        self.number = Robot.count\n\n\nNAMES = ["Ada", "Bolt", "Cog"]\nrobots = [Robot(n) for n in NAMES]\nfor r in robots:\n    print(f"Robot {r.number}: {r.name}")\nprint("Total robots:", Robot.count)',
             out="Robot 1: Ada\nRobot 2: Bolt\nRobot 3: Cog\nTotal robots: 3", tests=[T("count", "(Robot('x').number, Robot.count, 'count' in vars(robots[0]))", [4, 4, False], hidden=True)], hints=["Robot.count += 1", "self.number = Robot.count"]),
        task("advanced", "Save and load objects", "Save PETS to `pets.json` as a list of `vars()` dictionaries, then load the file and rebuild the Pet objects with `Pet(**d)`. Print the loaded pets:\n\n```\nSaved 2 pets\nRex 3\nTom 5\n```",
             requirements=["Use vars() to save and ** to load."], constraints=MOD, starter=PET + 'PETS = [Pet("Rex", 3), Pet("Tom", 5)]\n',
             solution='import json\n\n\n' + PET + 'PETS = [Pet("Rex", 3), Pet("Tom", 5)]\nwith open("pets.json", "w", encoding="utf-8") as f:\n    json.dump([vars(p) for p in PETS], f)\nprint("Saved", len(PETS), "pets")\nwith open("pets.json", encoding="utf-8") as f:\n    loaded = [Pet(**d) for d in json.load(f)]\nfor p in loaded:\n    print(p.name, p.age)',
             out="Saved 2 pets\nRex 3\nTom 5", tests=[T("file", "__import__('json').loads(_file('pets.json'))", [{"name": "Rex", "age": 3}, {"name": "Tom", "age": 5}], hidden=True), T("objects", "all(isinstance(p, Pet) for p in loaded)", True, hidden=True)], hints=["json.dump([vars(p) for p in PETS], f)", "Pet(**d) for each dictionary."]),
        task("advanced", "Compare two objects", "Write `differences(a, b)` that returns a sorted list of `FIELD: OLD -> NEW` for every attribute whose value differs between two objects of the same class. Print the differences between two versions of a profile:\n\n```\nage: 12 -> 13\ncity: York -> Leeds\n```",
             requirements=["Use vars()."], constraints=MOD, starter='class Profile:\n    def __init__(self, name, city, age):\n        self.name = name\n        self.city = city\n        self.age = age\n\n\nOLD = Profile("Ana", "York", 12)\nNEW = Profile("Ana", "Leeds", 13)\n',
             solution='class Profile:\n    def __init__(self, name, city, age):\n        self.name = name\n        self.city = city\n        self.age = age\n\n\ndef differences(a, b):\n    old, new = vars(a), vars(b)\n    return sorted(f"{k}: {old[k]} -> {new[k]}" for k in old if old[k] != new[k])\n\n\nOLD = Profile("Ana", "York", 12)\nNEW = Profile("Ana", "Leeds", 13)\nfor line in differences(OLD, NEW):\n    print(line)',
             out="age: 12 -> 13\ncity: York -> Leeds", tests=[T("same", "differences(OLD, OLD)", [], hidden=True), T("name", "differences(Profile('a', 'x', 1), Profile('b', 'x', 1))", ["name: a -> b"], hidden=True)], hints=["vars(a) and vars(b) are dictionaries.", "Compare the value for each key."]),
        task("advanced", "Price list editor", "Commands until `quit`: `set ITEM FIELD VALUE` changes `price` (a float) or `stock` (an int) of an item using setattr; `show ITEM` prints vars(); bad items print `No item ITEM`, bad fields `No field FIELD`, bad values `Bad value`:\n\n```\n> show tea\n{'name': 'tea', 'price': 1.5, 'stock': 10}\n> set tea price 1.75\n> set tea colour red\nNo field colour\n> set tea stock lots\nBad value\n> set soup stock 3\nNo item soup\n> show tea\n{'name': 'tea', 'price': 1.75, 'stock': 10}\n> quit\n```",
             requirements=["Use setattr; convert with the right type."], constraints=MOD + INP, stdin="show tea\nset tea price 1.75\nset tea colour red\nset tea stock lots\nset soup stock 3\nshow tea\nquit\n",
             starter='class Product:\n    def __init__(self, name, price, stock):\n        self.name = name\n        self.price = price\n        self.stock = stock\n\n\nITEMS = {"tea": Product("tea", 1.5, 10), "cake": Product("cake", 2.75, 4)}\n',
             solution='class Product:\n    def __init__(self, name, price, stock):\n        self.name = name\n        self.price = price\n        self.stock = stock\n\n\nITEMS = {"tea": Product("tea", 1.5, 10), "cake": Product("cake", 2.75, 4)}\nTYPES = {"price": float, "stock": int}\nwhile True:\n    words = input("> ").split()\n    if words == ["quit"]:\n        break\n    if not words or words[0] not in ("set", "show") or len(words) != (4 if words[0] == "set" else 2):\n        print("Unknown command")\n    elif words[1] not in ITEMS:\n        print("No item", words[1])\n    elif words[0] == "show":\n        print(vars(ITEMS[words[1]]))\n    elif words[2] not in TYPES:\n        print("No field", words[2])\n    else:\n        try:\n            setattr(ITEMS[words[1]], words[2], TYPES[words[2]](words[3]))\n        except ValueError:\n            print("Bad value")',
             out="> show tea\n{'name': 'tea', 'price': 1.5, 'stock': 10}\n> set tea price 1.75\n> set tea colour red\nNo field colour\n> set tea stock lots\nBad value\n> set soup stock 3\nNo item soup\n> show tea\n{'name': 'tea', 'price': 1.75, 'stock': 10}\n> quit", sample_lines=2,
             tests=[T("stock", "run_program('set cake stock 9\\nshow cake\\nquit\\n').split(chr(10))[2]", "{'name': 'cake', 'price': 2.75, 'stock': 9}", hidden=True)], hints=["A dictionary maps each field to float or int.", "setattr(item, field, TYPES[field](value))"]),
        task("debugging", "Fix: changing the wrong thing", "The program should raise the price of **every** ticket to 15, but only changes one. Fix it:\n\n```\n15 15 15\n```",
             requirements=["Change the class attribute."], constraints=MOD, starter='class Ticket:\n    price = 12\n\n\ntickets = [Ticket(), Ticket(), Ticket()]\ntickets[0].price = 15\nprint(*[t.price for t in tickets])\n',
             solution='class Ticket:\n    price = 12\n\n\ntickets = [Ticket(), Ticket(), Ticket()]\nTicket.price = 15\nprint(*[t.price for t in tickets])', out="15 15 15", tests=[T("class", "Ticket.price", 15, hidden=True)], hints=["Assigning through an object only changes that object.", "Ticket.price = 15"]),
        task("debugging", "Fix: missing default", "Some pets have no `owner` attribute, so the report crashes. Use getattr with a default so it prints:\n\n```\nRex: Ana\nTom: nobody\n```",
             requirements=["Use getattr with a default."], constraints=MOD, starter=PET + 'rex = Pet("Rex", 3)\nrex.owner = "Ana"\ntom = Pet("Tom", 5)\nfor p in [rex, tom]:\n    print(f"{p.name}: {p.owner}")\n',
             solution=PET + 'rex = Pet("Rex", 3)\nrex.owner = "Ana"\ntom = Pet("Tom", 5)\nfor p in [rex, tom]:\n    print(f"{p.name}: {getattr(p, \'owner\', \'nobody\')}")', out="Rex: Ana\nTom: nobody", tests=[T("getattr", "_calls('getattr') >= 1", True, hidden=True)], hints=["getattr(obj, name, default)", "getattr(p, \"owner\", \"nobody\")"]),
        task("real-world", "Character sheet", "Write `Character(name)` with `strength`, `speed` and `magic` all 5. The player has 6 points: read `STAT AMOUNT` lines and add them using setattr, refusing unknown stats (`No stat STAT`), bad amounts (`Bad amount`) and too many points (`Only N points left`). Stop when no points are left, then print the sheet:\n\n```\nStat and points: strength 3\nStat and points: luck 2\nNo stat luck\nStat and points: magic 5\nOnly 3 points left\nStat and points: magic two\nBad amount\nStat and points: magic 3\n{'name': 'Hero', 'strength': 8, 'speed': 5, 'magic': 8}\n```",
             requirements=["Use hasattr and setattr."], constraints=MOD + INP, stdin="strength 3\nluck 2\nmagic 5\nmagic two\nmagic 3\n", starter="",
             solution='class Character:\n    def __init__(self, name):\n        self.name = name\n        self.strength = 5\n        self.speed = 5\n        self.magic = 5\n\n\nhero = Character("Hero")\npoints = 6\nwhile points > 0:\n    parts = input("Stat and points: ").split()\n    if len(parts) != 2 or parts[0] == "name" or not hasattr(hero, parts[0]):\n        print("No stat", parts[0] if parts else "")\n        continue\n    stat, amount = parts\n    if not amount.isdigit() or int(amount) == 0:\n        print("Bad amount")\n    elif int(amount) > points:\n        print(f"Only {points} points left")\n    else:\n        setattr(hero, stat, getattr(hero, stat) + int(amount))\n        points -= int(amount)\nprint(vars(hero))',
             out="Stat and points: strength 3\nStat and points: luck 2\nNo stat luck\nStat and points: magic 5\nOnly 3 points left\nStat and points: magic two\nBad amount\nStat and points: magic 3\n{'name': 'Hero', 'strength': 8, 'speed': 5, 'magic': 8}", sample_lines=2,
             tests=[T("name protected", "run_program('name 3\\nspeed 6\\n').split(chr(10))[1:]", ["No stat name", "Stat and points: speed 6", "{'name': 'Hero', 'strength': 5, 'speed': 11, 'magic': 5}"], hidden=True)], hints=["getattr(hero, stat) + amount, then setattr.", "Don't let the player change name."]),
    ],
    challenge=challenge("Intermediate", "Object table",
        "Write `table(objects)` that prints any list of objects of one class as a table: a header of the attribute names (from vars of the first object), then one row each, every column 8 characters wide, left-aligned:\n\n```\nname    age     owner\nRex     3       Ana\nTom     5       Bo\n```",
        requirements=["Use vars(); don't hard-code the field names."], constraints=MOD, starter="class Pet:\n    def __init__(self, name, age, owner):\n        self.name = name\n        self.age = age\n        self.owner = owner\n\n\nPETS = [Pet(\"Rex\", 3, \"Ana\"), Pet(\"Tom\", 5, \"Bo\")]\n",
        solution='class Pet:\n    def __init__(self, name, age, owner):\n        self.name = name\n        self.age = age\n        self.owner = owner\n\n\ndef table(objects):\n    fields = list(vars(objects[0]))\n    print("".join(f"{f:<8}" for f in fields).rstrip())\n    for obj in objects:\n        print("".join(f"{str(getattr(obj, f)):<8}" for f in fields).rstrip())\n\n\nPETS = [Pet("Rex", 3, "Ana"), Pet("Tom", 5, "Bo")]\ntable(PETS)',
        out="name    age     owner\nRex     3       Ana\nTom     5       Bo", tests=[T("other class", "output_of(table, [Pet('a', 1, 'b')])", "name    age     owner\na       1       b", hidden=True)],
        hints=["list(vars(objects[0])) gives the field names.", "f\"{value:<8}\" pads to 8; rstrip the line."]),
)

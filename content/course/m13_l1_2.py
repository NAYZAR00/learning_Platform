"""Module 13, lessons 1-2: Classes and Objects."""
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD


def has_class(*names):
    """A hidden test that the learner's code defines these classes."""
    return T("classes " + ", ".join(names), f"all(isinstance(globals().get(n), type) for n in {list(names)!r})", True, hidden=True)


L1 = lesson(
    title="Classes",
    minutes=35,
    objectives=[
        "Explain what a class is: a blueprint for a kind of thing.",
        "Write a class with the `class` statement.",
        "Store shared values in class attributes.",
        "Name classes the way Python programmers expect.",
        "See that every class is a new type, just like int or str.",
    ],
    intro=P("""
        So far your programs have used Python's own types: numbers, strings, lists and dictionaries. Real programs are about *things*: players, books, bank accounts, robots.

        **Object-oriented programming** (OOP) lets you create your own types for those things. It starts with the **class**.
    """),
    definition=P("""
        A **class** is a blueprint that describes a kind of thing. You write it once with the `class` statement:

        ```
        class Dog:
            legs = 4
        ```

        From the blueprint you can make as many **objects** (dogs) as you like. Values written inside the class body, like `legs`, are **class attributes**: every dog shares them.
    """),
    why=P("""
        - **Organisation**: data about one kind of thing lives in one place.
        - **Realism**: code can mirror the world: a Library has Books.
        - **Reuse**: one blueprint makes thousands of objects.
    """),
    how=P("""
        1. Write `class Name:` with a capitalised name.
        2. Indent the class body underneath, like a function body.
        3. Put shared values in the body: `legs = 4`.
        4. Reach them through the class with a dot: `Dog.legs`.
        5. Call the class like a function, `Dog()`, to make an object (next lesson).
    """),
    syntax=dict(
        code=D('''
            class Planet:
                kind = "planet"
                has_moons = True

            print(Planet.kind)
            print(type(Planet))
        '''),
        notes=[
            "The class statement and the class name.",
            "A class attribute.",
            "Another one.",
            "Read an attribute through the class.",
            "<class 'type'>: a class is itself a type.",
        ],
    ),
    explanation=[
        dict(heading="What a class is", body=P("""
            A class describes **what a kind of thing is like**. `str` is the class of all strings; `"hi"` is one string object. Your own classes work the same way: `Dog` is the class, each dog is an object.
        """)),
        dict(heading="The class statement", body=P("""
            ```
            class Robot:
                pass
            ```

            The body is indented. An empty class needs `pass`, just like an empty function. Defining a class doesn't make any objects yet.
        """)),
        dict(heading="Class attributes", body=P("""
            Names assigned in the class body belong to the class and are shared:

            ```
            class Game:
                MAX_PLAYERS = 4
                level = 1

            Game.level = Game.level + 1   # change it through the class
            ```
        """)),
        dict(heading="Naming classes", body=P("""
            Use **CapWords**: `Dog`, `BankAccount`, `SpaceShip`. Variables and functions stay `lower_case`. The capital letter tells readers at a glance "this is a class".
        """)),
        dict(heading="Classes as types", body=P("""
            ```
            type(Dog)        # <class 'type'>
            Dog.__name__     # 'Dog'
            type(Dog())      # <class '__main__.Dog'>
            ```

            Every class you write is a new type that sits alongside int, str and list.
        """)),
    ],
    examples=[
        example("A first class", '''
            class Dog:
                species = "Canis familiaris"
                legs = 4

            print(Dog.species)
            print(Dog.legs)
        ''', "Canis familiaris\n4", [
            "Define a class called Dog.",
            "A class attribute shared by all dogs.",
            "Another one.",
            "Read it through the class.",
            "And the other.",
        ]),
        example("A class is a type", '''
            class Book:
                pass

            print(type(Book))
            print(Book.__name__)
        ''', "<class 'type'>\nBook", [
            "An empty class.",
            "pass fills the empty body.",
            "Classes are of type type.",
            "Every class knows its own name.",
        ]),
        example("Changing a class attribute", '''
            class Game:
                level = 1

            Game.level = Game.level + 1
            print(Game.level)
        ''', "2", [
            "A class with a level.",
            "It starts at 1.",
            "Change it through the class.",
            "The class now holds 2.",
        ]),
        example("Grouping settings", '''
            class Settings:
                WIDTH = 800
                HEIGHT = 600
                TITLE = "Space Race"

            print(Settings.TITLE)
            print(Settings.WIDTH * Settings.HEIGHT, "pixels")
        ''', "Space Race\n480000 pixels", [
            "A class used to group settings.",
            "Capitals mark values that shouldn't change.",
            "Another setting.",
            "And a title.",
            "Read the title.",
            "Use two settings together.",
        ]),
        example("Calling a class makes an object", '''
            class Cat:
                sound = "meow"

            tom = Cat()
            print(type(tom).__name__)
            print(tom.sound)
        ''', "Cat\nmeow", [
            "A class with one attribute.",
            "Every cat shares this sound.",
            "Call the class to make an object.",
            "The object's type is Cat.",
            "Objects can read their class's attributes.",
        ]),
    ],
    applications=[
        dict(title="Games", body="Player, Enemy and Level classes."),
        dict(title="Schools", body="Student, Teacher and Course classes."),
        dict(title="Shops", body="Product, Basket and Order classes."),
        dict(title="Python itself", body="int, str, list and dict are all classes."),
    ],
    comparison=dict(
        title="Class versus object",
        intro="The blueprint and the things made from it.",
        columns=["", "Class", "Object"],
        rows=[
            ["Example", "Dog", "rex = Dog()"],
            ["How many", "one", "as many as you make"],
            ["Name style", "CapWords", "lower_case"],
            ["Like", "a cake recipe", "a cake"],
        ],
    ),
    mistakes=[
        mistake("Forgetting the colon or the indent", '''
            class Dog
            legs = 4
        ''', '''
            class Dog:
                legs = 4
        ''', "A class body is a block, like a function's."),
        mistake("A lower-case class name", '''
            class bank_account:
                pass
        ''', '''
            class BankAccount:
                pass
        ''', "It works, but CapWords tells readers it's a class."),
        mistake("Using a class attribute without the class", '''
            class Game:
                level = 1
            print(level)        # NameError
        ''', '''
            print(Game.level)
        ''', "Class attributes live inside the class."),
        mistake("An empty body", '''
            class Robot:
        ''', '''
            class Robot:
                pass
        ''', "An empty class still needs a statement: pass."),
    ],
    best=[
        "Name classes in CapWords.",
        "One class per kind of thing.",
        "Use class attributes for values every object shares.",
        "Write constants in CAPITALS.",
        "Keep a class small and focused.",
    ],
    summary=[
        "A class is a blueprint for a kind of thing.",
        "class Name: starts it; the body is indented.",
        "Class attributes are shared and reached with Name.attr.",
        "Classes are named in CapWords.",
        "Every class is a new type.",
    ],
    quiz=[
        output('''
            class Car:
                wheels = 4
            print(Car.wheels * 2)
        ''', ["8", "4", "44"], 0, "A class attribute is an ordinary value.",
            whys={1: "It's doubled.", 2: "It's a number, not text."}, topic="Class attributes"),
        output('''
            class Car:
                pass
            print(Car.__name__)
        ''', ["Car", "<class 'Car'>", "car"], 0, "__name__ is the class's name as text.",
            whys={1: "That's what printing the class shows.", 2: "The name keeps its capital."}, topic="Classes as types"),
        output('''
            class Score:
                points = 0
            Score.points += 5
            Score.points += 5
            print(Score.points)
        ''', ["10", "5", "0"], 0, "Each += changes the class attribute.",
            whys={1: "It's added twice.", 2: "The class attribute changes."}, topic="Class attributes"),
        output('''
            class Robot:
                pass
            print(type(Robot) == type(int))
        ''', ["True", "False", "Error"], 0, "Your classes and Python's own are both of type type.",
            whys={1: "Both are classes.", 2: "type() works on classes."}, topic="Classes as types"),
        choice("What is a class?", ["A blueprint that describes a kind of thing", "A single object", "A list of functions", "A file of code"], 0,
               "Objects are made from it.", whys={1: "Objects are made from classes.", 2: "It can hold more than functions.", 3: "That's a module."}, topic="What a class is"),
        choice("Which is the best name for a class?", ["ShoppingBasket", "shopping_basket", "SHOPPING_BASKET", "shoppingbasket"], 0,
               "Classes use CapWords.", whys={1: "That's for variables and functions.", 2: "That's for constants.", 3: "Hard to read."}, topic="Naming classes"),
        error('''
            class Game:
                level = 1
            print(level)
        ''', 2, "level belongs to the class: write Game.level.", raises="NameError", topic="Class attributes"),
        blanks("Complete the code so it prints `4`.", '''
            ___ Table:
                legs = 4
            print(Table.___)
        ''', ["class", "legs", "def", "Legs"], ["class", "legs"], "class Table: then Table.legs.", expect="4", topic="The class statement"),
        match([["class Dog:", "Starts a class"], ["legs = 4", "A class attribute"], ["Dog.legs", "Reads it"], ["Dog()", "Makes an object"]],
              prompt="Match each piece to what it does.", topic="The class statement"),
        arrange("Arrange the lines so the program prints `Hello from Robot`.", ["class Robot:", '    greeting = "Hello from"', "", "print(Robot.greeting, Robot.__name__)"],
                "Class first, then use it.", expect="Hello from Robot", topic="What a class is"),
        write("Write a class `Planet` with a class attribute `name = \"Mars\"` and print it through the class.", "Mars", '''
            class Planet:
                name = "Mars"

            print(Planet.name)
        ''', "Planet.name", topic="The class statement"),
    ],
    tasks=[
        task("easy", "Planet facts", "Write a class `Earth` with class attributes `name = \"Earth\"`, `moons = 1` and `radius_km = 6371`. Print:\n\n```\nEarth has 1 moon and a radius of 6371 km\n```",
             requirements=["Read the values through the class."], constraints=MOD, starter="",
             solution='class Earth:\n    name = "Earth"\n    moons = 1\n    radius_km = 6371\n\n\nprint(f"{Earth.name} has {Earth.moons} moon and a radius of {Earth.radius_km} km")', out="Earth has 1 moon and a radius of 6371 km",
             tests=[has_class("Earth"), T("values", "[Earth.moons, Earth.radius_km]", [1, 6371], hidden=True)], hints=["class Earth: with three lines inside.", "Earth.name, Earth.moons, Earth.radius_km"]),
        task("easy", "An empty class", "Write an empty class `Robot`, then print its type and its name:\n\n```\n<class 'type'>\nRobot\n```",
             requirements=["Use pass for the empty body."], constraints=MOD, starter="",
             solution='class Robot:\n    pass\n\n\nprint(type(Robot))\nprint(Robot.__name__)', out="<class 'type'>\nRobot", tests=[has_class("Robot")], hints=["class Robot:\n    pass", "Robot.__name__"]),
        task("easy", "Opening hours", "Write a class `Shop` with `NAME = \"Corner Café\"`, `OPENS = 9` and `CLOSES = 17`. Print:\n\n```\nCorner Café is open 9:00-17:00 (8 hours)\n```",
             requirements=["Work out the hours from the class attributes."], constraints=MOD, starter="",
             solution='class Shop:\n    NAME = "Corner Café"\n    OPENS = 9\n    CLOSES = 17\n\n\nprint(f"{Shop.NAME} is open {Shop.OPENS}:00-{Shop.CLOSES}:00 ({Shop.CLOSES - Shop.OPENS} hours)")', out="Corner Café is open 9:00-17:00 (8 hours)",
             tests=[has_class("Shop"), T("uses the class", "'Shop.CLOSES - Shop.OPENS' in _SOURCE or 'Shop.CLOSES-Shop.OPENS' in _SOURCE", True, hidden=True)], hints=["Shop.CLOSES - Shop.OPENS", "An f-string."]),
        task("easy", "Level up", "Write a class `Player` with `level = 1`. Use a loop to raise the level by 1 three times, printing it each time:\n\n```\nLevel 2\nLevel 3\nLevel 4\n```",
             requirements=["Change Player.level in the loop."], constraints=MOD, starter="",
             solution='class Player:\n    level = 1\n\n\nfor _ in range(3):\n    Player.level += 1\n    print("Level", Player.level)', out="Level 2\nLevel 3\nLevel 4", tests=[has_class("Player"), T("level", "Player.level", 4, hidden=True)], hints=["Player.level += 1", "for _ in range(3):"]),
        task("easy", "Class names", "Write empty classes `Cat`, `Dog` and `Parrot`. Put the classes themselves in a list and print each one's name:\n\n```\nCat\nDog\nParrot\n```",
             requirements=["Loop over a list of classes."], constraints=MOD, starter="",
             solution='class Cat:\n    pass\n\n\nclass Dog:\n    pass\n\n\nclass Parrot:\n    pass\n\n\nfor animal in [Cat, Dog, Parrot]:\n    print(animal.__name__)', out="Cat\nDog\nParrot", tests=[has_class("Cat", "Dog", "Parrot")], hints=["Classes can go in a list like any value.", "animal.__name__"]),
        task("intermediate", "Café order", "Write a class `Prices` with `TEA = 1.5`, `COFFEE = 2.2` and `CAKE = 2.75`. ORDER uses those prices; print the number of items and the total:\n\n```\n4 items\nTotal: £7.95\n```",
             requirements=["Build ORDER from the class attributes."], constraints=MOD, starter="",
             solution='class Prices:\n    TEA = 1.5\n    COFFEE = 2.2\n    CAKE = 2.75\n\n\nORDER = [Prices.TEA, Prices.CAKE, Prices.TEA, Prices.COFFEE]\nprint(len(ORDER), "items")\nprint(f"Total: £{sum(ORDER):.2f}")', out="4 items\nTotal: £7.95",
             tests=[has_class("Prices"), T("prices", "[Prices.TEA, Prices.COFFEE, Prices.CAKE]", [1.5, 2.2, 2.75], hidden=True)], hints=["ORDER = [Prices.TEA, ...]", ":.2f for money."]),
        task("intermediate", "Visit counter", "Write a class `Visits` with `count = 0` and a function `visit(page)` that adds 1 to `Visits.count` and prints `Visit N: PAGE`. Visit each page in PAGES:\n\n```\nVisit 1: home\nVisit 2: shop\nVisit 3: home\nTotal visits: 3\n```",
             requirements=["The count lives in the class."], constraints=MOD, starter='PAGES = ["home", "shop", "home"]\n',
             solution='class Visits:\n    count = 0\n\n\ndef visit(page):\n    Visits.count += 1\n    print(f"Visit {Visits.count}: {page}")\n\n\nPAGES = ["home", "shop", "home"]\nfor page in PAGES:\n    visit(page)\nprint("Total visits:", Visits.count)', out="Visit 1: home\nVisit 2: shop\nVisit 3: home\nTotal visits: 3",
             tests=[T("more visits", "(output_of(visit, 'x'), Visits.count)[1]", 4, hidden=True)], hints=["Visits.count += 1 inside the function.", "No global statement needed: you change the class."]),
        task("intermediate", "Screen check", "Write a class `Screen` with `WIDTH = 1920` and `HEIGHT = 1080`. Print the pixel count, whether it's wide (width more than height) and the ratio in lowest terms using `math.gcd`:\n\n```\nPixels: 2073600\nWide: True\nRatio: 16:9\n```",
             requirements=["Use the class attributes and math.gcd."], constraints=MOD, starter="",
             solution='import math\n\n\nclass Screen:\n    WIDTH = 1920\n    HEIGHT = 1080\n\n\nd = math.gcd(Screen.WIDTH, Screen.HEIGHT)\nprint("Pixels:", Screen.WIDTH * Screen.HEIGHT)\nprint("Wide:", Screen.WIDTH > Screen.HEIGHT)\nprint(f"Ratio: {Screen.WIDTH // d}:{Screen.HEIGHT // d}")', out="Pixels: 2073600\nWide: True\nRatio: 16:9",
             tests=[has_class("Screen")], hints=["math.gcd(1920, 1080) is 120.", "Divide both by it with //."]),
        task("intermediate", "Team scores", "Write classes `Red` and `Blue`, each with `score = 0`. RESULTS lists the winner of each round; add 1 to that team's class each time. Print both scores and the winner:\n\n```\nRed: 3\nBlue: 2\nRed wins\n```",
             requirements=["Keep each score in its class."], constraints=MOD, starter='RESULTS = ["red", "blue", "red", "red", "blue"]\n',
             solution='class Red:\n    score = 0\n\n\nclass Blue:\n    score = 0\n\n\nRESULTS = ["red", "blue", "red", "red", "blue"]\nfor winner in RESULTS:\n    if winner == "red":\n        Red.score += 1\n    else:\n        Blue.score += 1\nprint("Red:", Red.score)\nprint("Blue:", Blue.score)\nif Red.score == Blue.score:\n    print("Draw")\nelse:\n    print(("Red" if Red.score > Blue.score else "Blue") + " wins")',
             out="Red: 3\nBlue: 2\nRed wins", tests=[has_class("Red", "Blue"), T("scores", "[Red.score, Blue.score]", [3, 2], hidden=True)], hints=["Red.score += 1", "Compare the two at the end; handle a draw."]),
        task("intermediate", "Unit converter", "Write a class `Units` with `CM_PER_INCH = 2.54` and `G_PER_OUNCE = 28.35`. Convert INCHES to cm and OUNCES to grams, rounded to 1 place:\n\n```\n10 in = 25.4 cm\n12 in = 30.5 cm\n4 oz = 113.4 g\n16 oz = 453.6 g\n```",
             requirements=["Use the class constants."], constraints=MOD, starter="INCHES = [10, 12]\nOUNCES = [4, 16]\n",
             solution='class Units:\n    CM_PER_INCH = 2.54\n    G_PER_OUNCE = 28.35\n\n\nINCHES = [10, 12]\nOUNCES = [4, 16]\nfor n in INCHES:\n    print(f"{n} in = {round(n * Units.CM_PER_INCH, 1)} cm")\nfor n in OUNCES:\n    print(f"{n} oz = {round(n * Units.G_PER_OUNCE, 1)} g")', out="10 in = 25.4 cm\n12 in = 30.5 cm\n4 oz = 113.4 g\n16 oz = 453.6 g",
             tests=[has_class("Units")], hints=["n * Units.CM_PER_INCH", "round(..., 1)"]),
        task("advanced", "Weather words", "Write a class `Weather` with `HOT = 25` and `COLD = 5`, and a function `describe(temp)` returning `hot` (at least HOT), `cold` (at most COLD) or `mild`. Print each temperature in TEMPS and a count of each word:\n\n```\n30: hot\n12: mild\n5: cold\n-2: cold\n25: hot\n{'hot': 2, 'mild': 1, 'cold': 2}\n```",
             requirements=["describe must use the class constants, so changing Weather.HOT changes the results."], constraints=MOD, starter="TEMPS = [30, 12, 5, -2, 25]\n",
             solution='class Weather:\n    HOT = 25\n    COLD = 5\n\n\ndef describe(temp):\n    if temp >= Weather.HOT:\n        return "hot"\n    if temp <= Weather.COLD:\n        return "cold"\n    return "mild"\n\n\nTEMPS = [30, 12, 5, -2, 25]\ncounts = {"hot": 0, "mild": 0, "cold": 0}\nfor t in TEMPS:\n    word = describe(t)\n    counts[word] += 1\n    print(f"{t}: {word}")\nprint(counts)',
             out="30: hot\n12: mild\n5: cold\n-2: cold\n25: hot\n{'hot': 2, 'mild': 1, 'cold': 2}", tests=[T("uses the class", "(setattr(Weather, 'HOT', 12), describe(12), setattr(Weather, 'HOT', 25))[1]", "hot", hidden=True)], hints=["Compare with Weather.HOT and Weather.COLD.", "Count with a dictionary."]),
        task("advanced", "Leaderboard", "Write a class `Leaderboard` with `scores = []` and a function `add(name, points)` that appends `(points, name)` to `Leaderboard.scores`. Add the RESULTS, then print the top 3, highest first (ties by name):\n\n```\n1. Cy 92\n2. Ana 88\n3. Bo 88\n```",
             requirements=["Store the scores in the class's list."], constraints=MOD, starter='RESULTS = [("Ana", 88), ("Bo", 88), ("Cy", 92), ("Dee", 70)]\n',
             solution='class Leaderboard:\n    scores = []\n\n\ndef add(name, points):\n    Leaderboard.scores.append((points, name))\n\n\nRESULTS = [("Ana", 88), ("Bo", 88), ("Cy", 92), ("Dee", 70)]\nfor name, points in RESULTS:\n    add(name, points)\ntop = sorted(Leaderboard.scores, key=lambda s: (-s[0], s[1]))[:3]\nfor n, (points, name) in enumerate(top, start=1):\n    print(f"{n}. {name} {points}")',
             out="1. Cy 92\n2. Ana 88\n3. Bo 88", tests=[T("stored", "len(Leaderboard.scores)", 4, hidden=True)], hints=["Leaderboard.scores.append((points, name))", "key=lambda s: (-s[0], s[1])"]),
        task("advanced", "Grade boundaries", "Write a class `Boundaries` with `A = 70`, `B = 60` and `C = 50`, and a function `grade(mark)` returning A, B, C or U. Print each student's grade and then the grade counts in A-B-C-U order:\n\n```\nAna: A\nBo: C\nCy: U\nDee: B\nEli: A\nA 2, B 1, C 1, U 1\n```",
             requirements=["grade must use the class."], constraints=MOD, starter='MARKS = {"Ana": 81, "Bo": 55, "Cy": 32, "Dee": 64, "Eli": 70}\n',
             solution='class Boundaries:\n    A = 70\n    B = 60\n    C = 50\n\n\ndef grade(mark):\n    if mark >= Boundaries.A:\n        return "A"\n    if mark >= Boundaries.B:\n        return "B"\n    if mark >= Boundaries.C:\n        return "C"\n    return "U"\n\n\nMARKS = {"Ana": 81, "Bo": 55, "Cy": 32, "Dee": 64, "Eli": 70}\ncounts = {"A": 0, "B": 0, "C": 0, "U": 0}\nfor name, mark in MARKS.items():\n    g = grade(mark)\n    counts[g] += 1\n    print(f"{name}: {g}")\nprint(", ".join(f"{g} {n}" for g, n in counts.items()))',
             out="Ana: A\nBo: C\nCy: U\nDee: B\nEli: A\nA 2, B 1, C 1, U 1", tests=[T("edges", "[grade(60), grade(59), grade(49)]", ["B", "C", "U"], hidden=True)], hints=["Check A first, then B, then C.", "A dictionary keeps the counts in order."]),
        task("debugging", "Fix: missing class name", "The program uses `level` on its own, but the value lives in the class. Fix it:\n\n```\nStart: level 1\nNow: level 2\n```",
             requirements=["Keep the class."], constraints=MOD, starter='class Game:\n    level = 1\n\n\nprint("Start: level", level)\nlevel += 1\nprint("Now: level", level)\n',
             solution='class Game:\n    level = 1\n\n\nprint("Start: level", Game.level)\nGame.level += 1\nprint("Now: level", Game.level)', out="Start: level 1\nNow: level 2", tests=[T("class changed", "Game.level", 2, hidden=True)], hints=["Class attributes are reached through the class.", "Game.level"]),
        task("debugging", "Fix: counting in a function", "The function crashes with UnboundLocalError because it tries to change a variable that doesn't exist. Make it change the class attribute:\n\n```\nTickets sold: 3\n```",
             requirements=["Keep the function sell()."], constraints=MOD, starter='class Tickets:\n    sold = 0\n\n\ndef sell():\n    sold = sold + 1\n\n\nfor _ in range(3):\n    sell()\nprint("Tickets sold:", Tickets.sold)\n',
             solution='class Tickets:\n    sold = 0\n\n\ndef sell():\n    Tickets.sold = Tickets.sold + 1\n\n\nfor _ in range(3):\n    sell()\nprint("Tickets sold:", Tickets.sold)', out="Tickets sold: 3", hints=["The count belongs to the class.", "Tickets.sold = Tickets.sold + 1"]),
        task("real-world", "Ticket machine", "Write a class `Fares` with `ADULT = 12`, `CHILD = 6` and `MAX = 5` (most tickets per order). Read tickets until `done`; `adult` or `child` adds one, anything else prints `Unknown ticket`, and going over MAX prints `Order full`. Then print the counts and total:\n\n```\nTicket: adult\nTicket: child\nTicket: student\nUnknown ticket\nTicket: child\nTicket: done\n1 adult, 2 child\nTotal: £24\n```",
             requirements=["Prices and the limit come from the class."], constraints=MOD + INP, stdin="adult\nchild\nstudent\nchild\ndone\n", starter="",
             solution='class Fares:\n    ADULT = 12\n    CHILD = 6\n    MAX = 5\n\n\nadults = children = 0\nwhile True:\n    ticket = input("Ticket: ").strip().lower()\n    if ticket == "done":\n        break\n    if ticket not in ("adult", "child"):\n        print("Unknown ticket")\n    elif adults + children >= Fares.MAX:\n        print("Order full")\n    elif ticket == "adult":\n        adults += 1\n    else:\n        children += 1\nprint(f"{adults} adult, {children} child")\nprint(f"Total: £{adults * Fares.ADULT + children * Fares.CHILD}")',
             out="Ticket: adult\nTicket: child\nTicket: student\nUnknown ticket\nTicket: child\nTicket: done\n1 adult, 2 child\nTotal: £24", sample_lines=2,
             tests=[T("full", "run_program('adult\\n' * 6 + 'done\\n').split(chr(10))[-4:]", ["Order full", "Ticket: done", "5 adult, 0 child", "Total: £60"], hidden=True)], hints=["Keep two counters.", "Check the limit before adding."]),
    ],
    challenge=challenge("Intermediate", "Traffic lights",
        "Write a class `Light` with `ORDER = [\"green\", \"amber\", \"red\"]` and `position = 0`, and a function `change()` that moves `Light.position` on by one (back to 0 after red) and returns the new colour. Print the starting colour, then 4 changes:\n\n```\nStart: green\namber\nred\ngreen\namber\n```",
        requirements=["Keep the position in the class; use % to wrap round."], constraints=MOD, starter="",
        solution='class Light:\n    ORDER = ["green", "amber", "red"]\n    position = 0\n\n\ndef change():\n    Light.position = (Light.position + 1) % len(Light.ORDER)\n    return Light.ORDER[Light.position]\n\n\nprint("Start:", Light.ORDER[Light.position])\nfor _ in range(4):\n    print(change())',
        out="Start: green\namber\nred\ngreen\namber", tests=[T("wraps", "[change(), change(), change()]", ["red", "green", "amber"], hidden=True)],
        hints=["(position + 1) % 3 wraps from 2 back to 0.", "Return Light.ORDER[Light.position]."]),
)

PET = "class Pet:\n    pass\n\n\n"


def make_pet_code():
    return PET + 'def make_pet(name, age):\n    pet = Pet()\n    pet.name = name\n    pet.age = age\n    return pet\n\n\n'


L2 = lesson(
    title="Objects",
    minutes=35,
    objectives=[
        "Create objects (instances) by calling a class.",
        "See that every object is separate from the others.",
        "Give an object its own attributes.",
        "Tell two equal-looking objects from the same object with `is`.",
        "Check an object's class with `isinstance()` and `type()`.",
    ],
    intro=P("""
        A class is the blueprint; **objects** are the things you build from it. One `Pet` class can give you Rex the dog, Tom the cat and Polly the parrot, each with its own name and age.
    """),
    definition=P("""
        An **object** (or **instance**) is one thing made from a class:

        ```
        rex = Pet()
        rex.name = "Rex"
        ```

        `rex` is an instance of `Pet`. Attributes set on it, like `rex.name`, belong to that object only.
    """),
    why=P("""
        - **Many things, one design**: one class, thousands of objects.
        - **Each keeps its own data**: Rex's age doesn't change Tom's.
        - **Everything is an object**: even `5` and `"hi"` are objects of int and str.
    """),
    how=P("""
        1. Call the class: `rex = Pet()` creates a new, empty object.
        2. Give it attributes with a dot: `rex.name = "Rex"`.
        3. Read them back the same way: `print(rex.name)`.
        4. Each call to `Pet()` makes another, separate object.
        5. Use `isinstance(rex, Pet)` to ask what kind of object it is.
    """),
    syntax=dict(
        code=D('''
            class Pet:
                pass

            rex = Pet()
            rex.name = "Rex"
            print(rex.name, isinstance(rex, Pet))
        '''),
        notes=[
            "The class.",
            "Empty for now.",
            "Create an object.",
            "Give it an attribute.",
            "Rex True",
        ],
    ),
    explanation=[
        dict(heading="Creating objects", body=P("""
            Calling a class like a function creates an object:

            ```
            a = Pet()
            b = Pet()
            ```

            Printing an object shows something like `<__main__.Pet object at 0x10a...>`: its class and where it lives in memory.
        """)),
        dict(heading="Each object is separate", body=P("""
            `a` and `b` above are two different objects, even though they came from the same class. Changing one never changes the other.
        """)),
        dict(heading="Adding attributes to an object", body=P("""
            ```
            rex.name = "Rex"
            rex.age = 3
            ```

            Attributes set on an object are **instance attributes**: only that object has them. Reading one that was never set raises `AttributeError`.
        """)),
        dict(heading="Identity and is", body=P("""
            `is` asks "are these the very same object?":

            ```
            a = Pet()
            b = a        # another name for the same object
            a is b       # True
            Pet() is Pet()   # False: two new objects
            ```

            Passing an object to a function passes the object itself, so the function can change it.
        """)),
        dict(heading="isinstance() and type()", body=P("""
            ```
            isinstance(rex, Pet)    # True
            type(rex) == Pet        # True
            type(rex).__name__      # 'Pet'
            isinstance(5, int)      # True
            ```

            `isinstance` is the usual choice: it also works with inheritance (lesson 6).
        """)),
    ],
    examples=[
        example("Two objects from one class", '''
            class Pet:
                kind = "pet"

            a = Pet()
            b = Pet()
            print(a == b, a is b)
            print(a.kind, b.kind)
        ''', "False False\npet pet", [
            "A class with a shared attribute.",
            "Every pet can read it.",
            "Make one object.",
            "Make another.",
            "Two different objects.",
            "Both share the class attribute.",
        ]),
        example("Giving an object its own data", '''
            class Pet:
                pass

            rex = Pet()
            rex.name = "Rex"
            rex.age = 3
            print(rex.name, "is", rex.age)
        ''', "Rex is 3", [
            "An empty class.",
            "Nothing inside yet.",
            "Make an object.",
            "Give it a name...",
            "...and an age.",
            "Read them back.",
        ]),
        example("Objects keep their own attributes", '''
            class Pet:
                pass

            a = Pet()
            b = Pet()
            a.name = "Rex"
            b.name = "Tom"
            print(a.name, b.name)
        ''', "Rex Tom", [
            "The class.",
            "Empty.",
            "One pet.",
            "Another pet.",
            "Name the first...",
            "...and the second.",
            "Each keeps its own name.",
        ]),
        example("Two names, one object", '''
            class Box:
                pass

            first = Box()
            second = first
            second.label = "toys"
            print(first.label, first is second)
        ''', "toys True", [
            "A class.",
            "Empty.",
            "One object.",
            "A second name for the same object.",
            "Change it through the second name...",
            "...the first name sees it: same object.",
        ]),
        example("Checking types", '''
            class Cat:
                pass

            class Dog:
                pass

            tom = Cat()
            print(isinstance(tom, Cat), isinstance(tom, Dog))
            print(type(tom) == Cat)
        ''', "True False\nTrue", [
            "One class...",
            "...empty.",
            "Another class...",
            "...also empty.",
            "Make a cat.",
            "It is a Cat, not a Dog.",
            "type() gives its exact class.",
        ]),
    ],
    applications=[
        dict(title="Games", body="Every enemy on screen is an object of the Enemy class."),
        dict(title="School systems", body="One Student object per pupil."),
        dict(title="Shops", body="Each product on sale is a Product object."),
        dict(title="Everyday Python", body="Every string, list and number you've used is an object."),
    ],
    comparison=dict(
        title="== versus is",
        intro="Two questions that sound alike.",
        columns=["", "a == b", "a is b"],
        rows=[
            ["Asks", "do they look equal?", "are they the same object?"],
            ["Two separate Pet() objects", "False (by default)", "False"],
            ["b = a", "True", "True"],
            ["Use for", "comparing values", "identity, and None checks"],
        ],
    ),
    mistakes=[
        mistake("Forgetting the brackets", '''
            rex = Pet          # rex is the class, not an object
            rex.name = "Rex"   # changes the class!
        ''', '''
            rex = Pet()
            rex.name = "Rex"
        ''', "Call the class to make an object."),
        mistake("Reading an attribute that was never set", '''
            rex = Pet()
            print(rex.age)     # AttributeError
        ''', '''
            rex = Pet()
            rex.age = 3
            print(rex.age)
        ''', "Set an attribute before reading it (constructors fix this, next lesson)."),
        mistake("One object appended twice", '''
            p = Pet()
            pets = []
            for name in ["Rex", "Tom"]:
                p.name = name
                pets.append(p)    # both entries are the same pet
        ''', '''
            pets = []
            for name in ["Rex", "Tom"]:
                p = Pet()
                p.name = name
                pets.append(p)
        ''', "Make a new object for each thing."),
        mistake("type() == for kinds of thing", '''
            if type(x) == Pet: ...
        ''', '''
            if isinstance(x, Pet): ...
        ''', "isinstance also accepts subclasses."),
    ],
    best=[
        "Name objects in lower_case: rex, my_account.",
        "Create a new object for each real thing.",
        "Prefer isinstance() to comparing type().",
        "Use is for identity, == for values.",
        "Give all objects of a class the same attributes (constructors make this easy).",
    ],
    summary=[
        "Calling a class creates an object.",
        "Objects are separate from each other.",
        "obj.attr = value gives one object its own data.",
        "is checks identity; b = a makes two names for one object.",
        "isinstance() and type() tell you an object's class.",
    ],
    quiz=[
        output('''
            class Pet:
                pass
            a = Pet()
            b = Pet()
            print(a is b)
        ''', ["False", "True", "Error"], 0, "Each call makes a new object.",
            whys={1: "They're two objects.", 2: "is works on any objects."}, topic="Each object is separate"),
        output('''
            class Pet:
                pass
            a = Pet()
            b = a
            b.name = "Rex"
            print(a.name)
        ''', ["Rex", "AttributeError", "None"], 0, "a and b are the same object.",
            whys={1: "The object has the attribute now.", 2: "It was set to Rex."}, topic="Identity and is"),
        output('''
            class Pet:
                legs = 4
            p = Pet()
            p.name = "Polly"
            print(p.name, p.legs)
        ''', ["Polly 4", "Polly", "AttributeError"], 0, "An object has its own attributes and can read its class's.",
            whys={1: "Both are printed.", 2: "legs comes from the class."}, topic="Adding attributes to an object"),
        output('''
            print(isinstance("hi", str), isinstance(5, str))
        ''', ["True False", "True True", "False False"], 0, "\"hi\" is a str object; 5 is an int.",
            whys={1: "5 isn't a string.", 2: "\"hi\" is a string."}, topic="isinstance() and type()"),
        choice("What does `rex = Pet()` do?", ["Creates a new Pet object and names it rex", "Defines the Pet class", "Copies the Pet class", "Calls a function called rex"], 0,
               "Calling a class makes an object.", whys={1: "The class already exists.", 2: "No copy of the class is made.", 3: "rex is the result."}, topic="Creating objects"),
        choice("Which check is usually best for 'is x a Pet?'", ["isinstance(x, Pet)", "type(x) == \"Pet\"", "x == Pet", "x is Pet"], 0,
               "isinstance is clear and works with subclasses.", whys={1: "type() gives a class, not text.", 2: "That compares with the class itself.", 3: "That asks if x is the class."}, topic="isinstance() and type()"),
        error('''
            class Pet:
                pass
            rex = Pet()
            print(rex.age)
        ''', 3, "rex never got an age attribute.", raises="AttributeError", topic="Adding attributes to an object"),
        blanks("Complete the code so it prints `Tom`.", '''
            class Cat:
                pass
            tom = Cat___
            tom.___ = "Tom"
            print(tom.name)
        ''', ["()", "name", "[]", "Name"], ["()", "name"], "Call the class, then set name.", expect="Tom", topic="Creating objects"),
        match([["Pet()", "Makes a new object"], ["rex.name = \"Rex\"", "Gives the object an attribute"], ["a is b", "Same object?"], ["isinstance(rex, Pet)", "Is it a Pet?"]],
              prompt="Match each piece to what it does.", topic="Identity and is"),
        arrange("Arrange the lines so the program prints `Rex Tom`.", ["class Dog:", "    pass", "", "a = Dog()", "b = Dog()", 'a.name, b.name = "Rex", "Tom"', "print(a.name, b.name)"],
                "Class, two objects, names, print.", expect="Rex Tom", topic="Each object is separate"),
        write("Make an empty class `Car`, create an object `c`, give it `colour = \"red\"` and print `red True` (its colour and whether it's a Car).", "red True", '''
            class Car:
                pass

            c = Car()
            c.colour = "red"
            print(c.colour, isinstance(c, Car))
        ''', "isinstance(c, Car)", topic="Adding attributes to an object"),
    ],
    tasks=[
        task("easy", "Make a pet", "Create a `Pet` object, give it `name = \"Rex\"` and `sound = \"Woof\"`, and print:\n\n```\nRex says Woof\n```",
             requirements=["Set the attributes on the object."], constraints=MOD, starter=PET,
             solution=PET + 'rex = Pet()\nrex.name = "Rex"\nrex.sound = "Woof"\nprint(rex.name, "says", rex.sound)', out="Rex says Woof",
             tests=[T("object", "any(isinstance(v, Pet) and getattr(v, 'sound', '') == 'Woof' for v in list(globals().values()))", True, hidden=True)], hints=["rex = Pet()", "rex.name = \"Rex\""]),
        task("easy", "Two players", "Create two `Player` objects with names and scores, then print them:\n\n```\nAna: 12\nBo: 9\n```",
             requirements=["Two separate objects."], constraints=MOD, starter="class Player:\n    pass\n\n\n",
             solution='class Player:\n    pass\n\n\nana = Player()\nana.name, ana.score = "Ana", 12\nbo = Player()\nbo.name, bo.score = "Bo", 9\nfor p in [ana, bo]:\n    print(f"{p.name}: {p.score}")', out="Ana: 12\nBo: 9",
             tests=[T("two players", "len([v for v in list(globals().values()) if isinstance(v, Player)]) >= 2", True, hidden=True)], hints=["Call Player() twice.", "Loop over the two objects to print."]),
        task("easy", "Same or different?", "Make `a = Box()` and `b = Box()`, then `c = a`. Print whether a is b and whether a is c, then give `c` a label and print `a.label`:\n\n```\na is b: False\na is c: True\ntoys\n```",
             requirements=["Use is."], constraints=MOD, starter="class Box:\n    pass\n\n\n",
             solution='class Box:\n    pass\n\n\na = Box()\nb = Box()\nc = a\nprint("a is b:", a is b)\nprint("a is c:", a is c)\nc.label = "toys"\nprint(a.label)', out="a is b: False\na is c: True\ntoys", tests=[T("same", "a is c and a is not b", True, hidden=True)], hints=["c = a gives a second name.", "Changing c changes a."]),
        task("easy", "What type?", "THINGS holds a Cat, a Dog and two other values. Print the class name of each:\n\n```\nCat\nDog\nint\nstr\n```",
             requirements=["Use type(x).__name__."], constraints=MOD, starter="class Cat:\n    pass\n\n\nclass Dog:\n    pass\n\n\nTHINGS = [Cat(), Dog(), 7, \"hi\"]\n",
             solution='class Cat:\n    pass\n\n\nclass Dog:\n    pass\n\n\nTHINGS = [Cat(), Dog(), 7, "hi"]\nfor thing in THINGS:\n    print(type(thing).__name__)', out="Cat\nDog\nint\nstr", tests=[T("type", "_calls('type') >= 1", True, hidden=True)], hints=["type(thing) gives its class.", ".__name__ gives the class's name."]),
        task("easy", "Shared and own", "`Player` has a class attribute `lives = 3`. Make two players; give only the second its own `lives = 1`. Print both players' lives and the class's:\n\n```\nFirst: 3\nSecond: 1\nClass: 3\n```",
             requirements=["Set lives on one object only."], constraints=MOD, starter="class Player:\n    lives = 3\n\n\n",
             solution='class Player:\n    lives = 3\n\n\nfirst = Player()\nsecond = Player()\nsecond.lives = 1\nprint("First:", first.lives)\nprint("Second:", second.lives)\nprint("Class:", Player.lives)', out="First: 3\nSecond: 1\nClass: 3", tests=[T("class kept", "Player.lives", 3, hidden=True)], hints=["first.lives falls back to the class.", "second.lives = 1 only changes that object."]),
        task("intermediate", "Pet factory", "Write `make_pet(name, age)` that creates a Pet, sets `name` and `age` and returns it. Build a list of pets from DATA and print each:\n\n```\nRex (3)\nTom (5)\nPolly (1)\n```",
             requirements=["Return a new Pet each time."], constraints=MOD, starter=PET + 'DATA = [("Rex", 3), ("Tom", 5), ("Polly", 1)]\n',
             solution=make_pet_code() + 'DATA = [("Rex", 3), ("Tom", 5), ("Polly", 1)]\npets = [make_pet(name, age) for name, age in DATA]\nfor pet in pets:\n    print(f"{pet.name} ({pet.age})")', out="Rex (3)\nTom (5)\nPolly (1)",
             tests=[T("make_pet", "(lambda p: [isinstance(p, Pet), p.name, p.age])(make_pet('Zed', 9))", [True, "Zed", 9], hidden=True), T("new each time", "make_pet('a', 1) is not make_pet('a', 1)", True, hidden=True)], hints=["pet = Pet() inside the function.", "Set the two attributes, then return pet."]),
        task("intermediate", "Oldest pet", "Using `make_pet`, build the pets from DATA, then print the oldest and the youngest, and the average age:\n\n```\nOldest: Tom (5)\nYoungest: Polly (1)\nAverage age: 3.0\n```",
             requirements=["Use max and min with key=lambda."], constraints=MOD, starter=make_pet_code() + 'DATA = [("Rex", 3), ("Tom", 5), ("Polly", 1)]\n',
             solution=make_pet_code() + 'DATA = [("Rex", 3), ("Tom", 5), ("Polly", 1)]\npets = [make_pet(name, age) for name, age in DATA]\noldest = max(pets, key=lambda p: p.age)\nyoungest = min(pets, key=lambda p: p.age)\nprint(f"Oldest: {oldest.name} ({oldest.age})")\nprint(f"Youngest: {youngest.name} ({youngest.age})")\nprint("Average age:", sum(p.age for p in pets) / len(pets))',
             out="Oldest: Tom (5)\nYoungest: Polly (1)\nAverage age: 3.0", tests=[T("key", "'key=' in _SOURCE", True, hidden=True)], hints=["max(pets, key=lambda p: p.age)", "sum(p.age for p in pets)"]),
        task("intermediate", "Count by kind", "ANIMALS mixes Cat and Dog objects. Use `isinstance` to count each kind:\n\n```\nCats: 3\nDogs: 2\n```",
             requirements=["Use isinstance."], constraints=MOD, starter="class Cat:\n    pass\n\n\nclass Dog:\n    pass\n\n\nANIMALS = [Cat(), Dog(), Cat(), Cat(), Dog()]\n",
             solution='class Cat:\n    pass\n\n\nclass Dog:\n    pass\n\n\nANIMALS = [Cat(), Dog(), Cat(), Cat(), Dog()]\nprint("Cats:", sum(1 for a in ANIMALS if isinstance(a, Cat)))\nprint("Dogs:", sum(1 for a in ANIMALS if isinstance(a, Dog)))', out="Cats: 3\nDogs: 2", tests=[T("isinstance", "_calls('isinstance') >= 1", True, hidden=True)], hints=["isinstance(a, Cat)", "sum(1 for a in ANIMALS if ...)"]),
        task("intermediate", "Rename in a function", "Write `rename(pet, new_name)` that changes the pet's name and returns nothing. Show that the original object changes:\n\n```\nBefore: Rex\nAfter: Max\nSame object: True\n```",
             requirements=["rename must change the object it's given."], constraints=MOD, starter=make_pet_code(),
             solution=make_pet_code() + 'def rename(pet, new_name):\n    pet.name = new_name\n\n\nrex = make_pet("Rex", 3)\nkeep = rex\nprint("Before:", rex.name)\nrename(rex, "Max")\nprint("After:", rex.name)\nprint("Same object:", keep is rex)',
             out="Before: Rex\nAfter: Max\nSame object: True", tests=[T("rename", "(lambda p: (rename(p, 'Q'), p.name))(make_pet('a', 1))", [None, "Q"], hidden=True)], hints=["Functions receive the object itself.", "pet.name = new_name"]),
        task("intermediate", "Copy, don't share", "Write `copy_pet(pet)` that returns a **new** Pet with the same name and age. Copy Rex, rename the copy to Max and show both:\n\n```\nRex 3\nMax 3\nSame object: False\n```",
             requirements=["Return a different object."], constraints=MOD, starter=make_pet_code(),
             solution=make_pet_code() + 'def copy_pet(pet):\n    return make_pet(pet.name, pet.age)\n\n\nrex = make_pet("Rex", 3)\ntwin = copy_pet(rex)\ntwin.name = "Max"\nprint(rex.name, rex.age)\nprint(twin.name, twin.age)\nprint("Same object:", rex is twin)',
             out="Rex 3\nMax 3\nSame object: False", tests=[T("copy", "(lambda p, q: [q is not p, q.name, q.age])(*(lambda p: (p, copy_pet(p)))(make_pet('a', 4)))", [True, "a", 4], hidden=True)], hints=["twin = rex only makes a second name.", "Make a new Pet inside copy_pet."]),
        task("advanced", "Bookshelf", "Write `make_book(title, author, pages)` returning a Book object. Build BOOKS from DATA, then print the books over 300 pages, longest first, and then the total pages of all the books:\n\n```\nWonder by Palacio: 315 pages\nThe Hobbit by Tolkien: 310 pages\nTotal pages: 1105\n```",
             requirements=["Use objects, not tuples, for the books."], constraints=MOD, starter='class Book:\n    pass\n\n\nDATA = [("Matilda", "Dahl", 240), ("The Hobbit", "Tolkien", 310), ("Holes", "Sachar", 240), ("Wonder", "Palacio", 315)]\n',
             solution='class Book:\n    pass\n\n\ndef make_book(title, author, pages):\n    book = Book()\n    book.title, book.author, book.pages = title, author, pages\n    return book\n\n\nDATA = [("Matilda", "Dahl", 240), ("The Hobbit", "Tolkien", 310), ("Holes", "Sachar", 240), ("Wonder", "Palacio", 315)]\nbooks = [make_book(*row) for row in DATA]\nfor book in sorted(books, key=lambda b: -b.pages):\n    if book.pages > 300:\n        print(f"{book.title} by {book.author}: {book.pages} pages")\nprint("Total pages:", sum(b.pages for b in books))',
             out="Wonder by Palacio: 315 pages\nThe Hobbit by Tolkien: 310 pages\nTotal pages: 1105", tests=[T("make_book", "(lambda b: [isinstance(b, Book), b.title, b.pages])(make_book('X', 'Y', 9))", [True, "X", 9], hidden=True)], hints=["make_book(*row) unpacks each tuple.", "Sort with key=lambda b: -b.pages."]),
        task("advanced", "Robot moves", "Write `make_robot(name)` (starting at x=0, y=0) and `move(robot, direction)` for `N`, `S`, `E`, `W` (N adds 1 to y, E adds 1 to x). Apply MOVES and print each robot's position:\n\n```\nAda: (2, 1)\nBolt: (-1, -2)\n```",
             requirements=["move changes the robot object."], constraints=MOD, starter='class Robot:\n    pass\n\n\nMOVES = [("Ada", "N"), ("Bolt", "S"), ("Ada", "E"), ("Bolt", "W"), ("Ada", "E"), ("Bolt", "S")]\n',
             solution='class Robot:\n    pass\n\n\ndef make_robot(name):\n    robot = Robot()\n    robot.name, robot.x, robot.y = name, 0, 0\n    return robot\n\n\ndef move(robot, direction):\n    dx, dy = {"N": (0, 1), "S": (0, -1), "E": (1, 0), "W": (-1, 0)}[direction]\n    robot.x += dx\n    robot.y += dy\n\n\nMOVES = [("Ada", "N"), ("Bolt", "S"), ("Ada", "E"), ("Bolt", "W"), ("Ada", "E"), ("Bolt", "S")]\nrobots = {name: make_robot(name) for name in ["Ada", "Bolt"]}\nfor name, direction in MOVES:\n    move(robots[name], direction)\nfor robot in robots.values():\n    print(f"{robot.name}: ({robot.x}, {robot.y})")',
             out="Ada: (2, 1)\nBolt: (-1, -2)", tests=[T("move", "(lambda r: (move(r, 'W'), move(r, 'N'), (r.x, r.y))[2])(make_robot('z'))", [-1, 1], hidden=True)], hints=["A dictionary maps each direction to (dx, dy).", "Keep the robots in a dictionary by name."]),
        task("advanced", "Wheels by type", "VEHICLES mixes Car, Bike and Bus objects; each class has a `wheels` class attribute. Print the vehicles of each type and their wheels in total, sorted by type name:\n\n```\nBike: 2 vehicles, 4 wheels\nBus: 1 vehicles, 6 wheels\nCar: 3 vehicles, 12 wheels\n```",
             requirements=["Group with type(v).__name__."], constraints=MOD, starter="class Car:\n    wheels = 4\n\n\nclass Bike:\n    wheels = 2\n\n\nclass Bus:\n    wheels = 6\n\n\nVEHICLES = [Car(), Bike(), Car(), Bus(), Bike(), Car()]\n",
             solution='class Car:\n    wheels = 4\n\n\nclass Bike:\n    wheels = 2\n\n\nclass Bus:\n    wheels = 6\n\n\nVEHICLES = [Car(), Bike(), Car(), Bus(), Bike(), Car()]\ntotals = {}\nfor v in VEHICLES:\n    name = type(v).__name__\n    count, wheels = totals.get(name, (0, 0))\n    totals[name] = (count + 1, wheels + v.wheels)\nfor name in sorted(totals):\n    count, wheels = totals[name]\n    print(f"{name}: {count} vehicles, {wheels} wheels")',
             out="Bike: 2 vehicles, 4 wheels\nBus: 1 vehicles, 6 wheels\nCar: 3 vehicles, 12 wheels", hints=["type(v).__name__ gives \"Car\".", "Keep (count, wheels) for each name."]),
        task("debugging", "Fix: one object, two names", "Both entries in the team end up called Bo, because the program makes only one Player. Make a new player for each name:\n\n```\nAna\nBo\n```",
             requirements=["Keep the loop."], constraints=MOD, starter='class Player:\n    pass\n\n\nteam = []\np = Player()\nfor name in ["Ana", "Bo"]:\n    p.name = name\n    team.append(p)\nfor player in team:\n    print(player.name)\n',
             solution='class Player:\n    pass\n\n\nteam = []\nfor name in ["Ana", "Bo"]:\n    p = Player()\n    p.name = name\n    team.append(p)\nfor player in team:\n    print(player.name)', out="Ana\nBo", tests=[T("two objects", "team[0] is not team[1]", True, hidden=True)], hints=["Each append adds the same object.", "Move p = Player() inside the loop."]),
        task("debugging", "Fix: attribute typo", "The program crashes with AttributeError. Fix the misspelt attribute:\n\n```\nRex is 3\n```",
             requirements=["Keep the attribute name age."], constraints=MOD, starter=PET + 'rex = Pet()\nrex.name = "Rex"\nrex.age = 3\nprint(rex.name, "is", rex.aeg)\n',
             solution=PET + 'rex = Pet()\nrex.name = "Rex"\nrex.age = 3\nprint(rex.name, "is", rex.age)', out="Rex is 3", hints=["Read the error: which attribute is missing?", "aeg should be age."]),
        task("real-world", "Class register", "Read pupil names until `done`. Make a `Pupil` object for each with `name` and `number` (1, 2, 3...). A name already in the register (any case) prints `Already registered`. Then print the register:\n\n```\nName: ana\nName: Bo\nName: ANA\nAlready registered\nName: cy\nName: done\n1. Ana\n2. Bo\n3. Cy\n```",
             requirements=["Store Pupil objects in a list."], constraints=MOD + INP, stdin="ana\nBo\nANA\ncy\ndone\n", starter="class Pupil:\n    pass\n\n\n",
             solution='class Pupil:\n    pass\n\n\npupils = []\nwhile True:\n    name = input("Name: ").strip().title()\n    if name == "Done":\n        break\n    if any(p.name == name for p in pupils):\n        print("Already registered")\n        continue\n    pupil = Pupil()\n    pupil.name = name\n    pupil.number = len(pupils) + 1\n    pupils.append(pupil)\nfor p in pupils:\n    print(f"{p.number}. {p.name}")',
             out="Name: ana\nName: Bo\nName: ANA\nAlready registered\nName: cy\nName: done\n1. Ana\n2. Bo\n3. Cy", sample_lines=2,
             tests=[T("objects", "all(isinstance(p, Pupil) for p in pupils) and len(pupils) == 3", True, hidden=True)], hints=["title() makes ana and ANA match.", "number = len(pupils) + 1"]),
    ],
    challenge=challenge("Intermediate", "Account transfers",
        "Write `make_account(owner, balance)` and `transfer(src, dst, amount)` which moves money only if src has enough (return True or False). Run the TRANSFERS and print each result and the final balances:\n\n```\nAna -> Bo 30: done\nBo -> Ana 100: not enough money\nBo -> Ana 50: done\nAna: 90\nBo: 30\n```",
        requirements=["Accounts are objects."], constraints=MOD, starter="class Account:\n    pass\n\n\n",
        solution='class Account:\n    pass\n\n\ndef make_account(owner, balance):\n    account = Account()\n    account.owner, account.balance = owner, balance\n    return account\n\n\ndef transfer(src, dst, amount):\n    if src.balance < amount:\n        return False\n    src.balance -= amount\n    dst.balance += amount\n    return True\n\n\nana, bo = make_account("Ana", 70), make_account("Bo", 50)\nfor src, dst, amount in [(ana, bo, 30), (bo, ana, 100), (bo, ana, 50)]:\n    result = "done" if transfer(src, dst, amount) else "not enough money"\n    print(f"{src.owner} -> {dst.owner} {amount}: {result}")\nprint("Ana:", ana.balance)\nprint("Bo:", bo.balance)',
        out="Ana -> Bo 30: done\nBo -> Ana 100: not enough money\nBo -> Ana 50: done\nAna: 90\nBo: 30", tests=[T("transfer", "(lambda a, b: [transfer(a, b, 6), transfer(a, b, 5), a.balance, b.balance])(make_account('a', 5), make_account('b', 0))", [False, True, 0, 5], hidden=True)],
        hints=["Check src.balance before changing anything.", "Return True after moving the money."]),
)

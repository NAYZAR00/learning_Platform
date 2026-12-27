"""Module 13, lesson 11: Composition."""
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD

ENGINE = D('''
    class Engine:
        def __init__(self, power):
            self.power = power
            self.running = False

        def start(self):
            self.running = True
            return "Engine started"
''') + "\n\n"

BOOK = D('''
    class Book:
        def __init__(self, title, author):
            self.title = title
            self.author = author

        def __str__(self):
            return f"{self.title} by {self.author}"
''') + "\n\n"

L11 = lesson(
    title="Composition",
    minutes=45,
    objectives=[
        "Tell has-a relationships from is-a relationships.",
        "Build objects that contain other objects.",
        "Manage lists of objects inside another object.",
        "Delegate work to the objects you contain.",
        "Choose between composition and inheritance.",
    ],
    intro=P("""
        A car isn't an engine, but it **has** one. A library isn't a book, but it **has** many. Most real things are built from parts, and code works the same way.

        **Composition** means building an object out of other objects. It's the other big way, besides inheritance, to reuse code, and it's often the better one.
    """),
    definition=P("""
        **Composition** is when an object holds other objects as attributes and uses them to do its job:

        ```
        class Engine:
            def start(self):
                return "Vroom"

        class Car:
            def __init__(self):
                self.engine = Engine()      # a Car has an Engine

            def start(self):
                return self.engine.start()  # the car asks its engine
        ```
    """),
    why=P("""
        - **Real structure**: code mirrors how things are built.
        - **Swappable parts**: give a car a different engine without changing Car.
        - **Smaller classes**: each class does one job well.
    """),
    how=P("""
        1. Write a class for each part: Engine, Wheel, Book.
        2. In the whole's `__init__`, create parts or accept them as parameters.
        3. Store many parts in a list or dictionary attribute.
        4. Let the whole's methods call its parts' methods (delegation).
        5. Ask "is-a or has-a?" before choosing inheritance.
    """),
    syntax=dict(
        code=D('''
            class Book:
                def __init__(self, title):
                    self.title = title

            class Library:
                def __init__(self):
                    self.books = []
                def add(self, book):
                    self.books.append(book)

            lib = Library()
            lib.add(Book("Holes"))
            print(len(lib.books), lib.books[0].title)
        '''),
        notes=[
            "The part.",
            "Its constructor.",
            "Its data.",
            "The whole.",
            "Its constructor.",
            "A library has a list of books.",
            "A method to add a part.",
            "Store the Book object.",
            "Make the library.",
            "Put a Book in it.",
            "1 Holes",
        ],
    ),
    explanation=[
        dict(heading="Has-a versus is-a", body=P("""
            - **is-a** → inheritance: a Dog is an Animal.
            - **has-a** → composition: a Car has an Engine; a Library has Books; a Team has Players.

            Say the sentence out loud. If "is a" sounds wrong, use composition.
        """)),
        dict(heading="Objects inside objects", body=P("""
            ```
            class Car:
                def __init__(self, engine):
                    self.engine = engine          # passed in

            car = Car(Engine(150))
            car.engine.power                       # 150
            ```

            Passing parts in (rather than creating them inside) makes them easy to swap.
        """)),
        dict(heading="Lists of objects", body=P("""
            ```
            class Team:
                def __init__(self, name):
                    self.name = name
                    self.players = []

                def add(self, player):
                    self.players.append(player)

                def best(self):
                    return max(self.players, key=lambda p: p.score)
            ```
        """)),
        dict(heading="Delegation", body=P("""
            The whole hands work to its parts:

            ```
            class Car:
                def start(self):
                    return self.engine.start()

            class Basket:
                def total(self):
                    return sum(item.price for item in self.items)
            ```

            Code using a Car never needs to touch the engine directly.
        """)),
        dict(heading="Composition or inheritance?", body=P("""
            | Prefer composition when... | Prefer inheritance when... |
            |---|---|
            | it's a has-a relationship | it's a true is-a relationship |
            | parts may change or be swapped | children share most behaviour |
            | you'd only use part of the parent | the parent's whole interface fits |

            Many programmers follow "favour composition over inheritance". Combining both is common: a Library has Items, and Book and DVD are Items.
        """)),
    ],
    examples=[
        example("A car has an engine", '''
            class Engine:
                def start(self):
                    return "Engine started"

            class Car:
                def __init__(self, name):
                    self.name = name
                    self.engine = Engine()

                def start(self):
                    return f"{self.name}: {self.engine.start()}"

            print(Car("Mini").start())
        ''', "Mini: Engine started", [
            "The part.",
            "Its method.",
            "Its job.",
            "The whole.",
            "Constructor.",
            "Name.",
            "The car makes its own engine.",
            "The car's start...",
            "...asks its engine.",
            "Users only talk to the car.",
        ]),
        example("Passing a part in", '''
            class Engine:
                def __init__(self, power):
                    self.power = power

            class Car:
                def __init__(self, engine):
                    self.engine = engine

            small = Car(Engine(70))
            fast = Car(Engine(300))
            print(small.engine.power, fast.engine.power)
        ''', "70 300", [
            "The part.",
            "Constructor.",
            "Power.",
            "The whole.",
            "Constructor takes a part...",
            "...and keeps it.",
            "One car, a small engine.",
            "Another, a big one.",
            "Same Car class, different parts.",
        ]),
        example("A list of objects", '''
            class Player:
                def __init__(self, name, score):
                    self.name = name
                    self.score = score

            class Team:
                def __init__(self):
                    self.players = []

                def add(self, player):
                    self.players.append(player)

                def best(self):
                    return max(self.players, key=lambda p: p.score).name

            team = Team()
            team.add(Player("Ana", 8))
            team.add(Player("Bo", 11))
            print(len(team.players), team.best())
        ''', "2 Bo", [
            "The part.",
            "Constructor.",
            "Name.",
            "Score.",
            "The whole.",
            "Constructor.",
            "A team has players.",
            "Add one.",
            "Store it.",
            "Find the best.",
            "By score.",
            "A team.",
            "Add Ana.",
            "Add Bo.",
            "Two players; Bo is best.",
        ]),
        example("Delegating a total", '''
            class Item:
                def __init__(self, name, price):
                    self.name = name
                    self.price = price

            class Basket:
                def __init__(self):
                    self.items = []

                def add(self, name, price):
                    self.items.append(Item(name, price))

                def total(self):
                    return sum(item.price for item in self.items)

            b = Basket()
            b.add("tea", 1.5)
            b.add("cake", 2.25)
            print(b.total())
        ''', "3.75", [
            "The part.",
            "Constructor.",
            "Name.",
            "Price.",
            "The whole.",
            "Constructor.",
            "A basket has items.",
            "Add one...",
            "...building the Item here.",
            "The total...",
            "...comes from the parts.",
            "A basket.",
            "Tea.",
            "Cake.",
            "The basket asks each item.",
        ]),
        example("Swapping a part", '''
            class Loud:
                def speak(self, text):
                    return text.upper() + "!"

            class Quiet:
                def speak(self, text):
                    return text.lower() + "..."

            class Robot:
                def __init__(self, voice):
                    self.voice = voice

                def greet(self):
                    return self.voice.speak("Hello")

            bot = Robot(Loud())
            print(bot.greet())
            bot.voice = Quiet()
            print(bot.greet())
        ''', "HELLO!\nhello...", [
            "One part.",
            "Its speak.",
            "Shout.",
            "Another part.",
            "Same method.",
            "Whisper.",
            "The whole.",
            "Takes a voice.",
            "Keeps it.",
            "greet...",
            "...delegates to the voice.",
            "A loud robot.",
            "HELLO!",
            "Swap the part while it runs.",
            "hello...",
        ]),
    ],
    applications=[
        dict(title="Libraries", body="A Library has Books and Members."),
        dict(title="Shops", body="An Order has OrderLines; a Basket has Items."),
        dict(title="Games", body="A Player has an Inventory, which has Items."),
        dict(title="Apps", body="An App has a Storage object it can swap for testing."),
    ],
    comparison=dict(
        title="Composition versus inheritance",
        intro="Two ways to reuse code.",
        columns=["", "Inheritance", "Composition"],
        rows=[
            ["Relationship", "is-a", "has-a"],
            ["Written as", "class Car(Vehicle):", "self.engine = Engine()"],
            ["Change at run time", "no", "yes: swap the part"],
            ["Coupling", "tight: child depends on parent", "loose: talks through methods"],
        ],
    ),
    mistakes=[
        mistake("Inheriting for has-a", '''
            class Library(list): ...      # a library isn't a list
        ''', '''
            class Library:
                def __init__(self):
                    self.books = []
        ''', "Hold a list; don't be one."),
        mistake("Sharing one list between objects", '''
            class Team:
                players = []               # class attribute: shared by all teams!
        ''', '''
            class Team:
                def __init__(self):
                    self.players = []
        ''', "Make each object's list in __init__."),
        mistake("Reaching deep inside parts", '''
            car.engine.parts[3].temperature = 90
        ''', '''
            car.cool_down()
        ''', "Ask the whole; let it delegate."),
        mistake("Storing names instead of objects", '''
            library.books.append("Holes")       # just text
        ''', '''
            library.books.append(Book("Holes", "Louis Sachar"))
        ''', "Store objects so their methods and data come along."),
    ],
    best=[
        "Ask is-a or has-a before choosing.",
        "Keep each part class small and focused.",
        "Create lists of parts in __init__.",
        "Give the whole methods that delegate to its parts.",
        "Pass parts in when they might be swapped.",
    ],
    summary=[
        "Composition models has-a; inheritance models is-a.",
        "Objects can hold other objects as attributes.",
        "Lists and dictionaries hold many parts.",
        "Delegation: the whole asks its parts to do the work.",
        "Favour composition when in doubt.",
    ],
    quiz=[
        output('''
            class Engine:
                def start(self):
                    return "vroom"
            class Car:
                def __init__(self):
                    self.engine = Engine()
                def go(self):
                    return self.engine.start() * 2
            print(Car().go())
        ''', ["vroomvroom", "vroom", "Error"], 0, "The car delegates to its engine.",
            whys={1: "It's doubled.", 2: "The engine exists."}, topic="Delegation"),
        output('''
            class Team:
                def __init__(self):
                    self.players = []
            a, b = Team(), Team()
            a.players.append("Ana")
            print(len(a.players), len(b.players))
        ''', ["1 0", "1 1", "0 0"], 0, "Each team has its own list.",
            whys={1: "The lists are made in __init__.", 2: "Ana was added to a."}, topic="Lists of objects"),
        output('''
            class P:
                def __init__(self, n):
                    self.n = n
            class Box:
                def __init__(self, part):
                    self.part = part
            print(Box(P(7)).part.n)
        ''', ["7", "P", "Error"], 0, "Box holds a P, which holds 7.",
            whys={1: ".n gives the number.", 2: "Each step exists."}, topic="Objects inside objects"),
        output('''
            class Item:
                def __init__(self, price):
                    self.price = price
            class Order:
                def __init__(self):
                    self.items = [Item(2), Item(3), Item(5)]
                def total(self):
                    return sum(i.price for i in self.items)
            print(Order().total())
        ''', ["10", "3", "[2, 3, 5]"], 0, "The order sums its items' prices.",
            whys={1: "All three are added.", 2: "sum returns one number."}, topic="Lists of objects"),
        choice("Which relationship calls for composition?", ["A Car has an Engine", "A Dog is an Animal", "A Square is a Shape", "A Manager is an Employee"], 0,
               "has-a means composition.", whys={1: "That's is-a.", 2: "That's is-a.", 3: "That's is-a."}, topic="Has-a versus is-a"),
        choice("Why might you choose composition over inheritance?", ["Parts can be swapped and classes stay loosely connected", "It's the only way to share code", "Inheritance doesn't work in Python", "It removes the need for __init__"], 0,
               "Flexibility and loose coupling.", whys={1: "Inheritance shares code too.", 2: "It does work.", 3: "Unrelated."}, topic="Composition or inheritance?"),
        error('''
            class Engine:
                def start(self):
                    return "on"
            class Car:
                def __init__(self):
                    self.engine = Engine
                def start(self):
                    return self.engine.start()
            print(Car().start())
        ''', 7, "self.engine is the class, not an Engine object, so start() is missing self.", raises="TypeError", topic="Objects inside objects"),
        blanks("Complete the code so it prints `2`.", '''
            class Book:
                def __init__(self, title):
                    self.title = title
            class Shelf:
                def __init__(self):
                    self.books = ___
                def add(self, book):
                    self.books.___(book)
            s = Shelf()
            s.add(Book("A"))
            s.add(Book("B"))
            print(len(s.books))
        ''', ["[]", "append", "{}", "add"], ["[]", "append"], "Start with an empty list and append each Book.", expect="2", topic="Lists of objects"),
        match([["self.engine = Engine()", "Composition: has-a"], ["class Dog(Animal):", "Inheritance: is-a"], ["return self.engine.start()", "Delegation"], ["Car(Engine(300))", "Passing a part in"]],
              prompt="Match each line to the idea it shows.", topic="Has-a versus is-a"),
        arrange("Arrange the lines so the program prints `Holes`.", ["class Book:", "    def __init__(self, title):", "        self.title = title", "class Library:", "    def __init__(self):", '        self.books = [Book("Holes")]', "print(Library().books[0].title)"],
                "Part, whole, use.", expect="Holes", topic="Objects inside objects"),
        write("Write `Wheel` (no attributes needed) and `Bike` whose constructor makes a list of two Wheel objects in `self.wheels`. Print `len(Bike().wheels)`: `2`.", "2", '''
            class Wheel:
                pass

            class Bike:
                def __init__(self):
                    self.wheels = [Wheel(), Wheel()]

            print(len(Bike().wheels))
        ''', "self.wheels = [Wheel(), Wheel()]", topic="Objects inside objects"),
    ],
    tasks=[
        task("easy", "A car with an engine", "Give `Car` an `Engine` (made in its constructor) and a `start()` method that delegates to it:\n\n```\nMini: Engine started\n```",
             requirements=["Car doesn't inherit from Engine."], constraints=MOD, starter=ENGINE,
             solution=ENGINE + 'class Car:\n    def __init__(self, name, power):\n        self.name = name\n        self.engine = Engine(power)\n\n    def start(self):\n        return f"{self.name}: {self.engine.start()}"\n\n\nprint(Car("Mini", 70).start())', out="Mini: Engine started",
             tests=[T("composition", "isinstance(Car('x', 1).engine, Engine) and not issubclass(Car, Engine)", True, hidden=True), T("running", "(lambda c: (c.start(), c.engine.running)[1])(Car('x', 1))", True, hidden=True)], hints=["self.engine = Engine(power)", "return ... self.engine.start()"]),
        task("easy", "Library of books", "Write `Library` with a `books` list and `add(book)`. Add the books and print each:\n\n```\nHoles by Louis Sachar\nMatilda by Roald Dahl\n2 books\n```",
             requirements=["Store Book objects."], constraints=MOD, starter=BOOK,
             solution=BOOK + 'class Library:\n    def __init__(self):\n        self.books = []\n\n    def add(self, book):\n        self.books.append(book)\n\n\nlib = Library()\nlib.add(Book("Holes", "Louis Sachar"))\nlib.add(Book("Matilda", "Roald Dahl"))\nfor book in lib.books:\n    print(book)\nprint(len(lib.books), "books")',
             out="Holes by Louis Sachar\nMatilda by Roald Dahl\n2 books", tests=[T("separate", "(lambda a, b: (a.add(Book('x', 'y')), len(b.books))[1])(Library(), Library())", 0, hidden=True)], hints=["self.books = [] in __init__.", "print(book) uses Book's __str__."]),
        task("easy", "Pass the part in", "Make `Car` accept an engine as a parameter. Make two cars with different engines and print their power:\n\n```\nCity car: 70\nRacer: 300\n```",
             requirements=["Car(name, engine)."], constraints=MOD, starter=ENGINE,
             solution=ENGINE + 'class Car:\n    def __init__(self, name, engine):\n        self.name = name\n        self.engine = engine\n\n\nfor car in [Car("City car", Engine(70)), Car("Racer", Engine(300))]:\n    print(f"{car.name}: {car.engine.power}")', out="City car: 70\nRacer: 300",
             tests=[T("same object", "(lambda e: Car('x', e).engine is e)(Engine(5))", True, hidden=True)], hints=["def __init__(self, name, engine):", "car.engine.power"]),
        task("easy", "Basket total", "Write `Item(name, price)` and `Basket` with `add(name, price)` (builds an Item) and `total()`:\n\n```\n3 items\nTotal: £6.25\n```",
             requirements=["total sums the items' prices."], constraints=MOD, starter='',
             solution='class Item:\n    def __init__(self, name, price):\n        self.name = name\n        self.price = price\n\n\nclass Basket:\n    def __init__(self):\n        self.items = []\n\n    def add(self, name, price):\n        self.items.append(Item(name, price))\n\n    def total(self):\n        return sum(item.price for item in self.items)\n\n\nb = Basket()\nb.add("tea", 1.5)\nb.add("cake", 2.75)\nb.add("milk", 2.0)\nprint(len(b.items), "items")\nprint(f"Total: £{b.total():.2f}")', out="3 items\nTotal: £6.25",
             tests=[T("items", "(lambda b: (b.add('x', 1), isinstance(b.items[0], Item))[1])(Basket())", True, hidden=True)], hints=["self.items.append(Item(name, price))", "sum(item.price for item in self.items)"]),
        task("easy", "Team captain", "Write `Player(name, score)` and `Team(name)` with `add(player)` and `best()` returning the top player's name:\n\n```\nRed Rovers: 3 players, best is Cy\n```",
             requirements=["Use max with key."], constraints=MOD, starter="",
             solution='class Player:\n    def __init__(self, name, score):\n        self.name = name\n        self.score = score\n\n\nclass Team:\n    def __init__(self, name):\n        self.name = name\n        self.players = []\n\n    def add(self, player):\n        self.players.append(player)\n\n    def best(self):\n        return max(self.players, key=lambda p: p.score).name\n\n\nteam = Team("Red Rovers")\nfor name, score in [("Ana", 8), ("Bo", 5), ("Cy", 12)]:\n    team.add(Player(name, score))\nprint(f"{team.name}: {len(team.players)} players, best is {team.best()}")', out="Red Rovers: 3 players, best is Cy",
             tests=[T("best", "(lambda t: (t.add(Player('z', 1)), t.best())[1])(Team('x'))", "z", hidden=True)], hints=["self.players = [] in __init__.", "max(self.players, key=lambda p: p.score)"]),
        task("intermediate", "Address book", "Write `Contact(name, phone)` and `AddressBook` with `add(contact)`, `find(name)` (returns the Contact or None, case-insensitive) and `remove(name)` (True/False). Run:\n\n```\nAna: 0123\nNot found: Dee\nRemoved Bo: True\nRemoved Bo: False\nContacts: Ana, Cy\n```",
             requirements=["Store Contact objects in a list."], constraints=MOD, starter="",
             solution='class Contact:\n    def __init__(self, name, phone):\n        self.name = name\n        self.phone = phone\n\n\nclass AddressBook:\n    def __init__(self):\n        self.contacts = []\n\n    def add(self, contact):\n        self.contacts.append(contact)\n\n    def find(self, name):\n        for c in self.contacts:\n            if c.name.lower() == name.lower():\n                return c\n        return None\n\n    def remove(self, name):\n        c = self.find(name)\n        if c is None:\n            return False\n        self.contacts.remove(c)\n        return True\n\n\nbook = AddressBook()\nfor name, phone in [("Ana", "0123"), ("Bo", "0456"), ("Cy", "0789")]:\n    book.add(Contact(name, phone))\nana = book.find("ana")\nprint(f"{ana.name}: {ana.phone}")\nif book.find("Dee") is None:\n    print("Not found: Dee")\nprint("Removed Bo:", book.remove("Bo"))\nprint("Removed Bo:", book.remove("Bo"))\nprint("Contacts:", ", ".join(c.name for c in book.contacts))',
             out="Ana: 0123\nNot found: Dee\nRemoved Bo: True\nRemoved Bo: False\nContacts: Ana, Cy", tests=[T("find object", "isinstance(book.find('CY'), Contact)", True, hidden=True)], hints=["remove can reuse find.", "Compare names in lower case."]),
        task("intermediate", "Swappable voice", "Write voice classes `Loud` and `Quiet` with `speak(text)`, and a `Robot(voice)` whose `greet(name)` delegates. Swap the voice while running:\n\n```\nHELLO, ANA!\nhello, ana...\n```",
             requirements=["Change robot.voice, not the Robot class."], constraints=MOD, starter="",
             solution='class Loud:\n    def speak(self, text):\n        return text.upper() + "!"\n\n\nclass Quiet:\n    def speak(self, text):\n        return text.lower() + "..."\n\n\nclass Robot:\n    def __init__(self, voice):\n        self.voice = voice\n\n    def greet(self, name):\n        return self.voice.speak(f"Hello, {name}")\n\n\nbot = Robot(Loud())\nprint(bot.greet("Ana"))\nbot.voice = Quiet()\nprint(bot.greet("Ana"))', out="HELLO, ANA!\nhello, ana...",
             tests=[T("delegates", "Robot(type('V', (), {'speak': lambda self, t: t[::-1]})()).greet('Bo')", "oB ,olleH", hidden=True)], hints=["greet returns self.voice.speak(...).", "bot.voice = Quiet() swaps the part."]),
        task("intermediate", "Computer parts", "Write `CPU(speed)`, `Memory(gb)` and `Computer(name, cpu, memory)` with `specs()` and `upgrade_memory(gb)` (swaps in a new Memory). Print:\n\n```\nHome PC: 3.2 GHz, 8 GB\nHome PC: 3.2 GHz, 16 GB\n```",
             requirements=["upgrade_memory replaces the Memory object."], constraints=MOD, starter="",
             solution='class CPU:\n    def __init__(self, speed):\n        self.speed = speed\n\n\nclass Memory:\n    def __init__(self, gb):\n        self.gb = gb\n\n\nclass Computer:\n    def __init__(self, name, cpu, memory):\n        self.name = name\n        self.cpu = cpu\n        self.memory = memory\n\n    def specs(self):\n        return f"{self.name}: {self.cpu.speed} GHz, {self.memory.gb} GB"\n\n    def upgrade_memory(self, gb):\n        self.memory = Memory(gb)\n\n\npc = Computer("Home PC", CPU(3.2), Memory(8))\nprint(pc.specs())\npc.upgrade_memory(16)\nprint(pc.specs())', out="Home PC: 3.2 GHz, 8 GB\nHome PC: 3.2 GHz, 16 GB",
             tests=[T("new object", "(lambda m: (lambda c: (c.upgrade_memory(4), c.memory is not m and isinstance(c.memory, Memory))[1])(Computer('x', CPU(1), m)))(Memory(2))", True, hidden=True)], hints=["specs reads from both parts.", "self.memory = Memory(gb)"]),
        task("intermediate", "Playlist of songs", "Write `Song(title, seconds)` and `Playlist(name)` with `add(song)`, `length()` (total as `M:SS`) and `longest()` (title). Print:\n\n```\nRoad trip: 3 songs, 11:05\nLongest: Epic\n```",
             requirements=["The playlist works out everything from its songs."], constraints=MOD, starter='SONGS = [("Intro", 95), ("Epic", 400), ("Outro", 170)]\n',
             solution='class Song:\n    def __init__(self, title, seconds):\n        self.title = title\n        self.seconds = seconds\n\n\nclass Playlist:\n    def __init__(self, name):\n        self.name = name\n        self.songs = []\n\n    def add(self, song):\n        self.songs.append(song)\n\n    def length(self):\n        total = sum(s.seconds for s in self.songs)\n        return f"{total // 60}:{total % 60:02}"\n\n    def longest(self):\n        return max(self.songs, key=lambda s: s.seconds).title\n\n\nSONGS = [("Intro", 95), ("Epic", 400), ("Outro", 170)]\ntrip = Playlist("Road trip")\nfor title, secs in SONGS:\n    trip.add(Song(title, secs))\nprint(f"{trip.name}: {len(trip.songs)} songs, {trip.length()}")\nprint("Longest:", trip.longest())',
             out="Road trip: 3 songs, 11:05\nLongest: Epic", tests=[T("length", "(lambda p: (p.add(Song('a', 61)), p.length())[1])(Playlist('x'))", "1:01", hidden=True)], hints=["total // 60 and total % 60:02.", "max with key=lambda s: s.seconds."]),
        task("intermediate", "Composition plus inheritance", "Write an `Item(title)` parent with `loan_days()` (14), children `Book` (21) and `DVD` (7), and a `Library` that **has** a list of items with `add(item)` and `report()`. Print:\n\n```\nBook 'Holes': 21 days\nDVD 'Up': 7 days\nBook 'Wonder': 21 days\nAverage loan: 16.3 days\n```",
             requirements=["Library doesn't inherit from anything."], constraints=MOD, starter="",
             solution='class Item:\n    def __init__(self, title):\n        self.title = title\n\n    def loan_days(self):\n        return 14\n\n\nclass Book(Item):\n    def loan_days(self):\n        return 21\n\n\nclass DVD(Item):\n    def loan_days(self):\n        return 7\n\n\nclass Library:\n    def __init__(self):\n        self.items = []\n\n    def add(self, item):\n        self.items.append(item)\n\n    def report(self):\n        lines = [f"{type(i).__name__} {i.title!r}: {i.loan_days()} days" for i in self.items]\n        average = sum(i.loan_days() for i in self.items) / len(self.items)\n        return lines + [f"Average loan: {average:.1f} days"]\n\n\nlib = Library()\nfor item in [Book("Holes"), DVD("Up"), Book("Wonder")]:\n    lib.add(item)\nprint("\\n".join(lib.report()))',
             out="Book 'Holes': 21 days\nDVD 'Up': 7 days\nBook 'Wonder': 21 days\nAverage loan: 16.3 days", tests=[T("structure", "Library.__bases__ == (object,) and issubclass(DVD, Item)", True, hidden=True)], hints=["Book and DVD inherit; Library holds a list.", "!r puts quotes round the title."]),
        task("advanced", "Shop orders", "Write `Product(name, price)`, `OrderLine(product, qty)` with `cost()`, and `Order` with `add(product, qty)` (adding to an existing line if the product is already there), `total()` and `receipt()`. Print:\n\n```\n3 x Pen @ £1.20 = £3.60\n1 x Pad @ £2.50 = £2.50\nTotal: £6.10\n```",
             requirements=["Lines hold Product objects."], constraints=MOD, starter="",
             solution='class Product:\n    def __init__(self, name, price):\n        self.name = name\n        self.price = price\n\n\nclass OrderLine:\n    def __init__(self, product, qty):\n        self.product = product\n        self.qty = qty\n\n    def cost(self):\n        return self.product.price * self.qty\n\n\nclass Order:\n    def __init__(self):\n        self.lines = []\n\n    def add(self, product, qty):\n        for line in self.lines:\n            if line.product is product:\n                line.qty += qty\n                return\n        self.lines.append(OrderLine(product, qty))\n\n    def total(self):\n        return sum(line.cost() for line in self.lines)\n\n    def receipt(self):\n        rows = [f"{l.qty} x {l.product.name} @ £{l.product.price:.2f} = £{l.cost():.2f}" for l in self.lines]\n        return "\\n".join(rows + [f"Total: £{self.total():.2f}"])\n\n\npen, pad = Product("Pen", 1.2), Product("Pad", 2.5)\norder = Order()\norder.add(pen, 2)\norder.add(pad, 1)\norder.add(pen, 1)\nprint(order.receipt())',
             out="3 x Pen @ £1.20 = £3.60\n1 x Pad @ £2.50 = £2.50\nTotal: £6.10", tests=[T("merge", "len(order.lines)", 2, hidden=True), T("cost", "OrderLine(Product('x', 2), 3).cost()", 6, hidden=True)], hints=["Look for an existing line first.", "OrderLine.cost uses self.product.price."]),
        task("advanced", "Game inventory", "Write `Item(name, weight)` and `Inventory(max_weight)` with `add(item)` (refuses items that would go over, returning False), `drop(name)`, `weight()` and `__len__`. A `Player(name)` **has** an Inventory of max 10. Run:\n\n```\nsword: added\nshield: added\nanvil: too heavy\npotion: added\nAria carries 3 items, 9.5 kg\nDropped shield\nAria carries 2 items, 4.5 kg\n```",
             requirements=["Player delegates to its inventory."], constraints=MOD, starter='LOOT = [("sword", 4.0), ("shield", 5.0), ("anvil", 20.0), ("potion", 0.5)]\n',
             solution='class Item:\n    def __init__(self, name, weight):\n        self.name = name\n        self.weight = weight\n\n\nclass Inventory:\n    def __init__(self, max_weight):\n        self.max_weight = max_weight\n        self.items = []\n\n    def weight(self):\n        return sum(i.weight for i in self.items)\n\n    def add(self, item):\n        if self.weight() + item.weight > self.max_weight:\n            return False\n        self.items.append(item)\n        return True\n\n    def drop(self, name):\n        self.items = [i for i in self.items if i.name != name]\n\n    def __len__(self):\n        return len(self.items)\n\n\nclass Player:\n    def __init__(self, name):\n        self.name = name\n        self.inventory = Inventory(10)\n\n    def pick_up(self, item):\n        return self.inventory.add(item)\n\n    def status(self):\n        return f"{self.name} carries {len(self.inventory)} items, {self.inventory.weight()} kg"\n\n\nLOOT = [("sword", 4.0), ("shield", 5.0), ("anvil", 20.0), ("potion", 0.5)]\naria = Player("Aria")\nfor name, weight in LOOT:\n    ok = aria.pick_up(Item(name, weight))\n    print(f"{name}: {\'added\' if ok else \'too heavy\'}")\nprint(aria.status())\naria.inventory.drop("shield")\nprint("Dropped shield")\nprint(aria.status())',
             out="sword: added\nshield: added\nanvil: too heavy\npotion: added\nAria carries 3 items, 9.5 kg\nDropped shield\nAria carries 2 items, 4.5 kg", tests=[T("limit", "(lambda inv: [inv.add(Item('a', 2)), inv.add(Item('b', 2)), len(inv)])(Inventory(3))", [True, False, 1], hidden=True)], hints=["Check weight() + item.weight before adding.", "Player makes its own Inventory(10)."]),
        task("advanced", "School classes", "Write `Student(name)` with a `scores` list, `Course(title)` that has students (`enrol`, `record(name, score)`, `average()`, `top()`), and `School` that has courses (`add_course`, `course(title)`, `summary()`). Print:\n\n```\nMaths: 3 students, average 74.0, top Cy\nArt: 2 students, average 81.5, top Ana\n```",
             requirements=["Each level delegates to the one below."], constraints=MOD, starter='DATA = {"Maths": [("Ana", 70), ("Bo", 64), ("Cy", 88)], "Art": [("Ana", 90), ("Cy", 73)]}\n',
             solution='class Student:\n    def __init__(self, name):\n        self.name = name\n        self.scores = []\n\n\nclass Course:\n    def __init__(self, title):\n        self.title = title\n        self.students = {}\n\n    def enrol(self, name):\n        self.students[name] = Student(name)\n\n    def record(self, name, score):\n        self.students[name].scores.append(score)\n\n    def average(self):\n        scores = [s for st in self.students.values() for s in st.scores]\n        return round(sum(scores) / len(scores), 1)\n\n    def top(self):\n        return max(self.students.values(), key=lambda st: max(st.scores)).name\n\n\nclass School:\n    def __init__(self):\n        self.courses = {}\n\n    def add_course(self, title):\n        self.courses[title] = Course(title)\n\n    def course(self, title):\n        return self.courses[title]\n\n    def summary(self):\n        return [f"{c.title}: {len(c.students)} students, average {c.average()}, top {c.top()}" for c in self.courses.values()]\n\n\nDATA = {"Maths": [("Ana", 70), ("Bo", 64), ("Cy", 88)], "Art": [("Ana", 90), ("Cy", 73)]}\nschool = School()\nfor title, results in DATA.items():\n    school.add_course(title)\n    for name, score in results:\n        school.course(title).enrol(name)\n        school.course(title).record(name, score)\nfor line in school.summary():\n    print(line)',
             out="Maths: 3 students, average 74.0, top Cy\nArt: 2 students, average 81.5, top Ana", tests=[T("objects", "isinstance(school.course('Art').students['Ana'], Student)", True, hidden=True)], hints=["Course keeps a dictionary of Student objects.", "School keeps a dictionary of Course objects."]),
        task("debugging", "Fix: shared list", "Every team shares one list because `players` is a class attribute. Make it an instance attribute:\n\n```\nReds: ['Ana']\nBlues: ['Bo']\n```",
             requirements=["Create the list in __init__."], constraints=MOD, starter='class Team:\n    players = []\n\n    def __init__(self, name):\n        self.name = name\n\n    def add(self, player):\n        self.players.append(player)\n\n\nreds, blues = Team("Reds"), Team("Blues")\nreds.add("Ana")\nblues.add("Bo")\nfor t in [reds, blues]:\n    print(f"{t.name}: {t.players}")\n',
             solution='class Team:\n    def __init__(self, name):\n        self.name = name\n        self.players = []\n\n    def add(self, player):\n        self.players.append(player)\n\n\nreds, blues = Team("Reds"), Team("Blues")\nreds.add("Ana")\nblues.add("Bo")\nfor t in [reds, blues]:\n    print(f"{t.name}: {t.players}")', out="Reds: ['Ana']\nBlues: ['Bo']", tests=[T("instance", "'players' not in vars(Team)", True, hidden=True)], hints=["A class attribute is shared by every object.", "self.players = [] in __init__."]),
        task("debugging", "Fix: the class, not an object", "`Car` stores the Engine **class** instead of an Engine object, so starting fails. Fix it:\n\n```\nEngine started\nRunning: True\n```",
             requirements=["Make an Engine object."], constraints=MOD, starter=ENGINE + 'class Car:\n    def __init__(self):\n        self.engine = Engine\n\n    def start(self):\n        return self.engine.start()\n\n\ncar = Car()\nprint(car.start())\nprint("Running:", car.engine.running)\n',
             solution=ENGINE + 'class Car:\n    def __init__(self):\n        self.engine = Engine(100)\n\n    def start(self):\n        return self.engine.start()\n\n\ncar = Car()\nprint(car.start())\nprint("Running:", car.engine.running)', out="Engine started\nRunning: True", tests=[T("object", "isinstance(Car().engine, Engine)", True, hidden=True)], hints=["Engine is the class; Engine(...) makes an object.", "Engine needs a power value."]),
        task("real-world", "Mini library desk", "Write `Book(title)` (with an `on_loan` flag) and `Library` with `add`, `lend(title)` and `give_back(title)`, each returning a message. Commands until `quit`: `lend TITLE`, `return TITLE`, `list` (each book with `in` or `out`):\n\n```\n> lend Holes\nLent Holes\n> lend Holes\nHoles is already out\n> lend Dune\nNo book called Dune\n> list\nHoles: out\nMatilda: in\nWonder: in\n> return Holes\nThanks for returning Holes\n> quit\n```",
             requirements=["The library holds Book objects."], constraints=MOD + INP, stdin="lend Holes\nlend Holes\nlend Dune\nlist\nreturn Holes\nquit\n", starter='TITLES = ["Holes", "Matilda", "Wonder"]\n',
             solution='class Book:\n    def __init__(self, title):\n        self.title = title\n        self.on_loan = False\n\n\nclass Library:\n    def __init__(self):\n        self.books = {}\n\n    def add(self, book):\n        self.books[book.title.lower()] = book\n\n    def lend(self, title):\n        book = self.books.get(title.lower())\n        if book is None:\n            return f"No book called {title}"\n        if book.on_loan:\n            return f"{book.title} is already out"\n        book.on_loan = True\n        return f"Lent {book.title}"\n\n    def give_back(self, title):\n        book = self.books.get(title.lower())\n        if book is None:\n            return f"No book called {title}"\n        if not book.on_loan:\n            return f"{book.title} wasn\'t on loan"\n        book.on_loan = False\n        return f"Thanks for returning {book.title}"\n\n    def listing(self):\n        return [f"{b.title}: {\'out\' if b.on_loan else \'in\'}" for b in self.books.values()]\n\n\nTITLES = ["Holes", "Matilda", "Wonder"]\nlib = Library()\nfor t in TITLES:\n    lib.add(Book(t))\nwhile True:\n    command, _, title = input("> ").strip().partition(" ")\n    if command == "quit":\n        break\n    if command == "lend":\n        print(lib.lend(title))\n    elif command == "return":\n        print(lib.give_back(title))\n    elif command == "list":\n        for line in lib.listing():\n            print(line)\n    else:\n        print("Unknown command")',
             out="> lend Holes\nLent Holes\n> lend Holes\nHoles is already out\n> lend Dune\nNo book called Dune\n> list\nHoles: out\nMatilda: in\nWonder: in\n> return Holes\nThanks for returning Holes\n> quit", sample_lines=2,
             tests=[T("not on loan", "run_program('return Wonder\\nquit\\n').split(chr(10))[1]", "Wonder wasn't on loan", hidden=True), T("objects", "all(isinstance(b, Book) for b in lib.books.values())", True, hidden=True)], hints=["partition(\" \") splits off the command.", "Each Book keeps its own on_loan flag."]),
    ],
    challenge=challenge("Intermediate", "Pizza builder",
        "Write `Topping(name, price)` and `Pizza(size)` that has a list of toppings (`add`, `price()`; base £6 small, £8 large) and `__str__`. Print:\n\n```\nLarge pizza with cheese, ham, olives: £10.30\nSmall pizza with cheese: £6.80\n```",
        requirements=["price() adds the base and the toppings."], constraints=MOD, starter='',
        solution='class Topping:\n    def __init__(self, name, price):\n        self.name = name\n        self.price = price\n\n\nclass Pizza:\n    BASE = {"small": 6.0, "large": 8.0}\n\n    def __init__(self, size):\n        self.size = size\n        self.toppings = []\n\n    def add(self, topping):\n        self.toppings.append(topping)\n\n    def price(self):\n        return self.BASE[self.size] + sum(t.price for t in self.toppings)\n\n    def __str__(self):\n        names = ", ".join(t.name for t in self.toppings)\n        return f"{self.size.title()} pizza with {names}: £{self.price():.2f}"\n\n\ncheese, ham, olives = Topping("cheese", 0.8), Topping("ham", 1.0), Topping("olives", 0.5)\nbig = Pizza("large")\nfor t in [cheese, ham, olives]:\n    big.add(t)\nsmall = Pizza("small")\nsmall.add(cheese)\nprint(big)\nprint(small)',
        out="Large pizza with cheese, ham, olives: £10.30\nSmall pizza with cheese: £6.80", tests=[T("price", "(lambda p: (p.add(Topping('x', 1.5)), p.price())[1])(Pizza('small'))", 7.5, hidden=True)],
        hints=["Keep the base prices in a dictionary.", "sum(t.price for t in self.toppings)"]),
)

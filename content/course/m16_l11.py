"""Module 16, lesson 11: Software architecture."""
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD
from m16_l7_8 import S

L11 = lesson(
    title="Software architecture",
    minutes=50,
    objectives=[
        "Explain what software architecture is and why it matters.",
        "Separate a program into presentation, business logic and storage.",
        "Use dependency injection to keep parts replaceable.",
        "Describe what a part must do with a Protocol or an abstract class.",
        "Recognise and use the repository, strategy and observer patterns.",
    ],
    intro=P("""
        Clean code is about lines and functions. **Architecture** is about the big pieces: what parts a program has, what each part is responsible for, and which parts know about each other.

        You've already met the pieces: classes, modules, packages, tests and API clients. This last lesson shows how professionals fit them together, so a program can grow for years without becoming a tangle.
    """),
    definition=P("""
        **Software architecture** is the structure of a program: its main parts, their responsibilities and the **dependencies** between them.

        Two words describe a good one:

        - **high cohesion**: things inside one part belong together;
        - **low coupling**: parts know as little as possible about each other.

        A common shape is **layers**, where each layer uses only the one below:

        ```
        presentation   (menu, web pages, API routes)
              ↓
        service        (the rules of the business)
              ↓
        repository     (files, database)
        ```
    """),
    why=P("""
        - **Change**: swap a JSON file for a database by changing one part.
        - **Testing**: test the rules without files, networks or keyboards.
        - **Understanding**: new people know where to look.
        - **Teamwork**: people can work on different parts at once.
    """),
    how=P("""
        1. List what the program must do, and what is likely to change.
        2. Give each responsibility its own part.
        3. Decide which part may use which, in one direction only.
        4. Pass dependencies in, rather than creating them inside.
        5. Start simple, and add structure when the program needs it.
    """),
    syntax=dict(
        code=D('''
            from typing import Protocol

            class NoteStore(Protocol):
                def add(self, text: str) -> None: ...
                def all(self) -> list[str]: ...

            class NoteService:
                def __init__(self, store: NoteStore):
                    self.store = store

                def write(self, text):
                    if not text.strip():
                        raise ValueError("a note needs text")
                    self.store.add(text.strip())
        '''),
        notes=[
            "Protocol describes what an object must be able to do.",
            "The interface: anything with these methods will do.",
            "... means there's no code here, only the description.",
            "The second method.",
            "The business rules.",
            "The storage is passed in (injected)...",
            "...and kept.",
            "One thing users can do.",
            "A rule: it lives here, not in the menu or the storage.",
            "...",
            "The service doesn't know how notes are stored.",
        ],
    ),
    explanation=[
        dict(heading="Separation of concerns", body=P("""
            A **concern** is one job or reason to change. Three that should almost always be apart:

            | Concern | Changes when |
            |---|---|
            | input and output | the screen, menu or language changes |
            | business rules | the discount or the law changes |
            | storage | the file format or database changes |

            A quick test: *could I test the rules without typing anything and without a file?* If a function contains `input()`, a calculation **and** `open()`, it has three concerns.
        """)),
        dict(heading="Layered architecture", body=P("""
            Each layer uses the layer below it, never the one above:

            - **Presentation** reads input, calls the service and shows results.
            - **Service** contains the rules. It never prints or reads files.
            - **Repository** saves and loads. It has no rules.

            Errors travel up: the service raises `ValueError("not enough stock")`, and the presentation decides whether that becomes a printed line or a `409` response. So the same service can sit behind a menu, a website and an API.
        """)),
        dict(heading="Dependency injection", body=P("""
            Code that creates its own helpers is tied to them:

            ```
            class Shop:
                def __init__(self):
                    self.mailer = SmtpMailer()     # tests would send real email!
            ```

            **Dependency injection** means passing them in:

            ```
            class Shop:
                def __init__(self, mailer):
                    self.mailer = mailer
            ```

            The parts are connected in one place, usually `main()`: `Shop(SmtpMailer())` for real, `Shop(FakeMailer())` in tests. It works for functions and values too: a clock, a random generator, a send function.
        """)),
        dict(heading="Interfaces with Protocol", body=P("""
            An **interface** says what a part can do, not how. Python has two ways to write one:

            - **`typing.Protocol`**: any class with the right methods fits; it doesn't have to inherit anything. Type checkers such as mypy check it.
            - **`abc.ABC`** with `@abstractmethod`: classes inherit from it, and Python refuses to create one with a method missing.

            Depend on the interface, not on a particular class. That's the **D** (dependency inversion) in the well-known **SOLID** principles; the **S** is *single responsibility*: one reason to change per class.
        """)),
        dict(heading="Common patterns", body=P("""
            A **design pattern** is a proven solution to a problem that keeps coming back:

            | Pattern | Idea |
            |---|---|
            | **Repository** | one object hides how data is stored |
            | **Strategy** | choose an algorithm by passing in a function or object |
            | **Observer** | tell interested parts that something happened |
            | **Factory** | one function decides which class to create |
            | **Adapter** | make one interface look like another |

            In Python a strategy is often just a function, and a factory a dictionary of classes. Use a pattern when you *have* its problem. **YAGNI**, "you aren't gonna need it": the simplest design that works is the best one to start with.
        """)),
    ],
    examples=[
        example("Separating the concerns", '''
            def price_after_discount(price, member):
                return price * 0.9 if member else price

            def receipt(name, price):
                return f"{name}: £{price:.2f}"

            orders = [("Tea", 4.0, True), ("Cake", 6.5, False)]
            for name, price, member in orders:
                print(receipt(name, price_after_discount(price, member)))
        ''', "Tea: £3.60\nCake: £6.50", [
            "The rule: no printing, no input.",
            "Easy to test: price_after_discount(10, True) == 9.",
            "The presentation: how it looks.",
            "It knows nothing about discounts.",
            "The data could come from a file or an API.",
            "The main program...",
            "...connects the pieces.",
        ]),
        example("Three layers", '''
            class MemoryStock:
                def __init__(self, items):
                    self.items = dict(items)
                def get(self, name):
                    return self.items.get(name, 0)
                def set(self, name, count):
                    self.items[name] = count

            class StockService:
                def __init__(self, repository):
                    self.repository = repository
                def sell(self, name, count):
                    left = self.repository.get(name) - count
                    if left < 0:
                        raise ValueError(f"not enough {name}")
                    self.repository.set(name, left)
                    return left

            def handle(service, name, count):
                try:
                    return f"sold {count}, {service.sell(name, count)} left"
                except ValueError as error:
                    return f"sorry: {error}"

            service = StockService(MemoryStock({"tea": 5}))
            print(handle(service, "tea", 3))
            print(handle(service, "tea", 3))
        ''', "sold 3, 2 left\nsorry: not enough tea", [
            "Repository layer: only storage.",
            "...",
            "A copy of the starting data.",
            "Read...",
            "...with 0 for unknown items.",
            "Write...",
            "...no rules here.",
            "Service layer: the rules.",
            "Its repository is passed in...",
            "...so it could be a database.",
            "One thing the business does.",
            "What would be left?",
            "The rule...",
            "...reported by raising, not printing.",
            "Save the new count.",
            "The result.",
            "Presentation layer: words for people.",
            "...",
            "Success in words.",
            "The service's error...",
            "...becomes a friendly message.",
            "Connect the layers in one place.",
            "3 of 5 sold.",
            "Only 2 left: the rule stops it.",
        ]),
        example("Injecting a clock", '''
            from datetime import datetime

            def greeting(clock=datetime.now):
                hour = clock().hour
                if hour < 12:
                    return "Good morning"
                return "Good afternoon" if hour < 18 else "Good evening"

            for hour in [8, 14, 21]:
                fake_clock = lambda: datetime(2026, 1, 1, hour)
                print(hour, greeting(fake_clock))
        ''', "8 Good morning\n14 Good afternoon\n21 Good evening", [
            "The real clock.",
            "The clock is a parameter; normally it's the real one.",
            "Ask whichever clock we were given.",
            "Before noon.",
            "...",
            "Afternoon or evening.",
            "Three times of day...",
            "...from a fake clock...",
            "...so all three can be tested at any time.",
        ]),
        example("Abstract classes as interfaces", '''
            from abc import ABC, abstractmethod

            class Exporter(ABC):
                @abstractmethod
                def export(self, rows):
                    """Return the rows as text."""

            class CsvExporter(Exporter):
                def export(self, rows):
                    return "\\n".join(",".join(map(str, row)) for row in rows)

            class BrokenExporter(Exporter):
                pass

            print(CsvExporter().export([("tea", 3), ("milk", 2)]))
            try:
                BrokenExporter()
            except TypeError as error:
                print("TypeError:", "export" in str(error))
        ''', "tea,3\nmilk,2\nTypeError: True", [
            "Tools for abstract classes.",
            "The interface.",
            "Every exporter must have this...",
            "...method.",
            "What it should do.",
            "One way to do it.",
            "The same name and arguments.",
            "Rows of comma-separated values.",
            "This one forgets...",
            "...to write export.",
            "The complete class works.",
            "Creating the incomplete one...",
            "...",
            "...is refused...",
            "...and the message names the missing method.",
        ]),
        example("Strategy and observer", '''
            def standard(weight):
                return 3 + weight

            def express(weight):
                return 8 + 2 * weight

            class Checkout:
                def __init__(self, shipping):
                    self.shipping = shipping
                    self.listeners = []

                def buy(self, weight):
                    cost = self.shipping(weight)
                    for listener in self.listeners:
                        listener(cost)

            for strategy in [standard, express]:
                checkout = Checkout(strategy)
                checkout.listeners.append(lambda cost: print("email: shipping is", cost))
                checkout.listeners.append(lambda cost: print("log:", cost))
                checkout.buy(2)
        ''', "email: shipping is 5\nlog: 5\nemail: shipping is 12\nlog: 12", [
            "One strategy...",
            "...",
            "...and another with the same shape.",
            "...",
            "Works with any strategy.",
            "Strategy: choose the algorithm from outside.",
            "...",
            "Observer: who wants to know?",
            "Something happens...",
            "...the chosen strategy decides the cost...",
            "...and every listener...",
            "...is told. Checkout doesn't know what they do.",
            "Try both strategies.",
            "Same class, different behaviour.",
            "One listener sends email...",
            "...another writes a log.",
            "New reactions need no change in Checkout.",
        ]),
    ],
    applications=[
        dict(title="Web back ends", body="Routes, services and repositories are the standard layers of most web APIs."),
        dict(title="Payment providers", body="Each provider is a strategy behind one interface, so a shop can switch."),
        dict(title="Apps on several platforms", body="One set of rules serves a website, a phone app and a command line."),
        dict(title="Games", body="The rules, the drawing and the input are kept apart, so each can change."),
    ],
    comparison=dict(
        title="Common architectures",
        intro="Start with the simplest that fits.",
        columns=["Style", "Idea", "Suits"],
        rows=[
            ["Script", "one file, top to bottom", "small, one-off jobs"],
            ["Layered", "presentation → service → repository", "most applications"],
            ["Event-driven", "parts react to messages", "many independent reactions"],
            ["Microservices", "several programs talking through APIs", "large companies with many teams"],
        ],
    ),
    mistakes=[
        mistake("Rules inside the presentation", '''
            count = int(input("How many? "))
            if count > stock[name]:          # the website needs this rule too
                print("Not enough")
        ''', '''
            try:
                service.sell(name, int(input("How many? ")))
            except ValueError as error:
                print(error)
        ''', "Rules belong in the service, where every interface can use them."),
        mistake("Creating dependencies inside", '''
            class Report:
                def __init__(self):
                    self.db = Database("live-server")
        ''', '''
            class Report:
                def __init__(self, db):
                    self.db = db
        ''', "Now tests can pass a fake database."),
        mistake("A class that does everything", '''
            class App:       # 60 methods: menu, rules, files, email...
        ''', '''
            class Menu: ...
            class OrderService: ...
            class OrderRepository: ...
        ''', "One reason to change per class."),
        mistake("Designing for a future that never comes", '''
            class AbstractNoteFactoryProvider: ...     # for a 40-line program
        ''', '''
            notes = []
        ''', "Extra structure has a cost too. Add it when you need it."),
    ],
    best=[
        "Keep input/output, rules and storage apart.",
        "Let dependencies point one way: presentation → service → repository.",
        "Pass dependencies in, and connect everything in main().",
        "Depend on small interfaces rather than particular classes.",
        "Start simple; add patterns when their problem appears.",
    ],
    summary=[
        "Architecture is the parts of a program and how they depend on each other.",
        "Aim for high cohesion and low coupling.",
        "Layers separate presentation, business rules and storage.",
        "Dependency injection and interfaces make parts replaceable and testable.",
        "Repository, strategy, observer, factory and adapter solve recurring problems.",
    ],
    quiz=[
        output('''
            class Service:
                def __init__(self, send):
                    self.send = send
                def welcome(self, name):
                    self.send(f"Hi {name}")
            sent = []
            Service(sent.append).welcome("Ana")
            print(sent)
        ''', ["['Hi Ana']", "Hi Ana", "[]"], 0, "sent.append is injected as the sender, so the message lands in the list.",
            whys={1: "Nothing is printed by the service.", 2: "welcome calls send once."}, topic="Dependency injection"),
        output('''
            strategies = {"half": lambda p: p / 2, "none": lambda p: p}
            def final(price, name):
                return strategies[name](price)
            print(final(10, "half"), final(10, "none"))
        ''', ["5.0 10", "10 5.0", "5 10"], 0, "The chosen function decides the price; / gives a float.",
            whys={1: "half comes first.", 2: "/ always gives a float."}, topic="Common patterns"),
        choice("In a layered design, where does the rule \"no more than 5 loans each\" belong?", ["The service layer", "The menu", "The repository", "The README"], 0,
               "Rules live in the service, so every interface shares them.", whys={1: "A website would need it too.", 2: "Storage has no rules.", 3: "Documentation doesn't enforce anything."}, topic="Layered architecture"),
        choice("A function reads input, computes tax and writes a file. What's the problem?", ["It mixes three concerns", "It's too fast", "Functions can't write files", "It needs a class"], 0,
               "Input, rules and storage change for different reasons.", whys={1: "Speed isn't the issue.", 2: "They can.", 3: "Three functions would do."}, topic="Separation of concerns"),
        choice("What does low coupling mean?", ["Parts know little about each other", "Few lines per file", "No classes", "Slow connections"], 0,
               "So one can change without breaking the others.", whys={1: "Length is a separate matter.", 2: "Classes can be loosely coupled.", 3: "It isn't about networks."}, topic="Separation of concerns"),
        choice("How does a class satisfy a `typing.Protocol`?", ["By having the right methods", "By inheriting from it, always", "By registering online", "By having the same name"], 0,
               "The shape is what counts; inheriting is optional.", whys={1: "That's how an ABC works.", 2: "There's no register.", 3: "Names don't matter."}, topic="Interfaces with Protocol"),
        error('''
            from abc import ABC, abstractmethod
            class Store(ABC):
                @abstractmethod
                def save(self, item): ...
            class ListStore(Store):
                def add(self, item): ...
            store = ListStore()
        ''', 6, "ListStore has no save method, so it's still abstract.", raises="TypeError", topic="Interfaces with Protocol"),
        blanks("Complete the injected clock so the program prints `9 am`.", '''
            def opening(___):
                return f"{clock()} am"
            print(opening(___: 9))
        ''', ["clock", "lambda", "time", "def"], ["clock", "lambda"], "The clock is a parameter; the caller passes a function returning 9.", expect="9 am", topic="Dependency injection"),
        match([["Repository", "Hides how data is stored"], ["Strategy", "Swaps one algorithm for another"], ["Observer", "Tells others that something happened"], ["Factory", "Decides which class to create"]],
              prompt="Match each pattern to its idea.", topic="Common patterns"),
        arrange("Arrange the lines so the service uses its repository and prints `2`.", ["class Repo:", "    def load(self):", "        return [\"a\", \"b\"]", "class Service:", "    def __init__(self, repo):", "        self.count = len(repo.load())", "print(Service(Repo()).count)"],
                "The lower layer first, then the service, then connect them.", expect="2", topic="Layered architecture"),
        write("Write `notify(events, message)` that calls every function in the list `events` with the message. Use it with the two listeners given:\n\n```\nA: saved\nB: saved\n```", "A: saved\nB: saved", '''
            listeners = [lambda m: print("A:", m), lambda m: print("B:", m)]

            def notify(events, message):
                for event in events:
                    event(message)

            notify(listeners, "saved")
        ''', "Loop over the functions and call each one.", starter='listeners = [lambda m: print("A:", m), lambda m: print("B:", m)]\n', topic="Common patterns"),
    ],
    tasks=[
        task("easy", "Pull the rule out", "The rule and the printing are mixed. Write `delivery_cost(total)` (free from 50, otherwise 4.99) that **returns** the cost, and `message(total)` that returns the text; then print two messages:\n\n```\nDelivery: £4.99\nDelivery: free\n```",
             requirements=["Neither function prints."], constraints=MOD, starter='def show_delivery(total):\n    if total >= 50:\n        print("Delivery: free")\n    else:\n        print("Delivery: £4.99")\n',
             solution=S('''
                 def delivery_cost(total):
                     return 0 if total >= 50 else 4.99


                 def message(total):
                     cost = delivery_cost(total)
                     return f"Delivery: £{cost:.2f}" if cost else "Delivery: free"


                 print(message(20))
                 print(message(50))
             '''), out="Delivery: £4.99\nDelivery: free",
             tests=[T("the rule", "[delivery_cost(49.99), delivery_cost(50), delivery_cost(0)]", [4.99, 0, 4.99], hidden=True), T("no printing", "output_of(message, 10)", "", hidden=True)],
             hints=["message calls delivery_cost.", "Return values; print only at the end."]),
        task("easy", "Inject the sender", "`OrderService` is tied to `send_email`. Change it so the send function is passed to `__init__`, then use `outbox.append` as a fake:\n\n```\n['Order 7 received']\n```",
             requirements=["The class must not mention send_email."], constraints=MOD, starter='def send_email(text):\n    raise RuntimeError("no real emails in tests!")\n\n\nclass OrderService:\n    def place(self, number):\n        send_email(f"Order {number} received")\n',
             solution=S('''
                 def send_email(text):
                     raise RuntimeError("no real emails in tests!")


                 class OrderService:
                     def __init__(self, send):
                         self.send = send

                     def place(self, number):
                         self.send(f"Order {number} received")


                 outbox = []
                 OrderService(outbox.append).place(7)
                 print(outbox)
             '''), out="['Order 7 received']",
             tests=[T("another sender", "(lambda box: (OrderService(lambda t: box.append(t.upper())).place(1), box)[1])([])", ["ORDER 1 RECEIVED"], hidden=True)],
             hints=["def __init__(self, send): self.send = send", "Functions can be passed around like any value."]),
        task("easy", "Pick a strategy", "Make a dictionary STRATEGIES with `cheapest`, `newest` and `name`, each a function that sorts a list of `(name, price, year)`. Write `listing(items, how)` returning the names in that order; an unknown name uses `name`:\n\n```\n['mug', 'lamp', 'desk']\n['lamp', 'desk', 'mug']\n['desk', 'lamp', 'mug']\n```",
             requirements=["No if statements: look the strategy up."], constraints=MOD, starter='ITEMS = [("lamp", 20, 2025), ("desk", 90, 2023), ("mug", 6, 2021)]\n',
             solution=S('''
                 ITEMS = [("lamp", 20, 2025), ("desk", 90, 2023), ("mug", 6, 2021)]

                 STRATEGIES = {
                     "cheapest": lambda items: sorted(items, key=lambda item: item[1]),
                     "newest": lambda items: sorted(items, key=lambda item: item[2], reverse=True),
                     "name": sorted,
                 }


                 def listing(items, how):
                     strategy = STRATEGIES.get(how, STRATEGIES["name"])
                     return [item[0] for item in strategy(items)]


                 print(listing(ITEMS, "cheapest"))
                 print(listing(ITEMS, "newest"))
                 print(listing(ITEMS, "whatever"))
             '''), out="['mug', 'lamp', 'desk']\n['lamp', 'desk', 'mug']\n['desk', 'lamp', 'mug']",
             tests=[T("new strategy", "(STRATEGIES.update(dearest=lambda i: sorted(i, key=lambda x: -x[1])), listing(ITEMS, 'dearest'))[1]", ["desk", "lamp", "mug"], hidden=True), T("no if", "_has('If')", False, hidden=True)],
             hints=["The values of the dictionary are functions.", "STRATEGIES.get(how, STRATEGIES['name'])"]),
        task("easy", "A repository in memory", "Write `MemoryNotes` with `add(text)` (returns the new id, from 1), `get(note_id)` (None if missing), `delete(note_id)` (True if it existed) and `all()` (a list of `(id, text)`). Ids are never reused:\n\n```\n1 2\n[(2, 'call Bo')]\n3\n```",
             requirements=["Keep the notes in a dictionary."], constraints=MOD, starter="",
             solution=S('''
                 class MemoryNotes:
                     def __init__(self):
                         self.notes = {}
                         self.next_id = 1

                     def add(self, text):
                         note_id = self.next_id
                         self.notes[note_id] = text
                         self.next_id += 1
                         return note_id

                     def get(self, note_id):
                         return self.notes.get(note_id)

                     def delete(self, note_id):
                         return self.notes.pop(note_id, None) is not None

                     def all(self):
                         return list(self.notes.items())


                 notes = MemoryNotes()
                 print(notes.add("milk"), notes.add("call Bo"))
                 notes.delete(1)
                 print(notes.all())
                 print(notes.add("post"))
             '''), out="1 2\n[(2, 'call Bo')]\n3",
             tests=[T("missing", "(lambda n: [n.get(1), n.delete(1), n.add('x'), n.get(1), n.delete(1), n.delete(1), n.add('y')])(MemoryNotes())", [None, False, 1, "x", True, False, 2], hidden=True)],
             hints=["Keep a separate next_id counter.", "pop(key, None) doesn't fail for a missing key."]),
        task("easy", "A simple factory", "Write classes `TextReport` and `HtmlReport`, each with `render(title)`, and `make_report(kind)` that chooses the class from a dictionary, raising `ValueError('unknown report: KIND')`:\n\n```\n== Sales ==\n<h1>Sales</h1>\nunknown report: pdf\n```",
             requirements=["Look the class up in a dictionary."], constraints=MOD, starter="",
             solution=S('''
                 class TextReport:
                     def render(self, title):
                         return f"== {title} =="


                 class HtmlReport:
                     def render(self, title):
                         return f"<h1>{title}</h1>"


                 REPORTS = {"text": TextReport, "html": HtmlReport}


                 def make_report(kind):
                     if kind not in REPORTS:
                         raise ValueError(f"unknown report: {kind}")
                     return REPORTS[kind]()


                 print(make_report("text").render("Sales"))
                 print(make_report("html").render("Sales"))
                 try:
                     make_report("pdf")
                 except ValueError as error:
                     print(error)
             '''), out="== Sales ==\n<h1>Sales</h1>\nunknown report: pdf",
             tests=[T("types", "[type(make_report('text')).__name__, type(make_report('html')).__name__]", ["TextReport", "HtmlReport"], hidden=True), T("message", "_message(make_report, 'x')", "unknown report: x", hidden=True)],
             hints=["A dictionary can hold classes.", "REPORTS[kind]() creates the object."]),
        task("intermediate", "An abstract interface", "Write an abstract class `Storage` (ABC) with abstract methods `save(key, value)` and `load(key)`, and a `DictStorage` that implements it. Creating `Storage()` must fail:\n\n```\n42\nTypeError\nTrue\n```",
             requirements=["Use ABC and @abstractmethod."], constraints=MOD, starter="from abc import ABC, abstractmethod\n",
             solution=S('''
                 from abc import ABC, abstractmethod


                 class Storage(ABC):
                     @abstractmethod
                     def save(self, key, value):
                         """Store a value."""

                     @abstractmethod
                     def load(self, key):
                         """Return a value, or None."""


                 class DictStorage(Storage):
                     def __init__(self):
                         self.data = {}

                     def save(self, key, value):
                         self.data[key] = value

                     def load(self, key):
                         return self.data.get(key)


                 storage = DictStorage()
                 storage.save("answer", 42)
                 print(storage.load("answer"))
                 try:
                     Storage()
                 except TypeError as error:
                     print(type(error).__name__)
                 print(isinstance(storage, Storage))
             '''), out="42\nTypeError\nTrue",
             tests=[T("both abstract", "sorted(Storage.__abstractmethods__)", ["load", "save"], hidden=True), T("missing", "DictStorage().load('x')", None, hidden=True)],
             hints=["class Storage(ABC): with @abstractmethod above each method.", "DictStorage inherits from Storage."]),
        task("intermediate", "Layer by layer", "Write `AccountRepository` (`get(name)`, 0 if new; `set(name, balance)`), `BankService(repository)` with `deposit` and `withdraw` (raise ValueError for amounts <= 0, `amount must be positive`, or too little money, `not enough money`; return the new balance), and `handle(service, line)` that turns `deposit ana 50` into a message:\n\n```\nana has 50\nerror: not enough money\nana has 20\nerror: amount must be positive\n```",
             requirements=["Only the last lines of the program print.", "The service never touches a dictionary directly."], constraints=MOD, starter="",
             solution=S('''
                 class AccountRepository:
                     def __init__(self):
                         self.balances = {}

                     def get(self, name):
                         return self.balances.get(name, 0)

                     def set(self, name, balance):
                         self.balances[name] = balance


                 class BankService:
                     def __init__(self, repository):
                         self.repository = repository

                     def change(self, name, amount):
                         balance = self.repository.get(name) + amount
                         if balance < 0:
                             raise ValueError("not enough money")
                         self.repository.set(name, balance)
                         return balance

                     def deposit(self, name, amount):
                         self.require_positive(amount)
                         return self.change(name, amount)

                     def withdraw(self, name, amount):
                         self.require_positive(amount)
                         return self.change(name, -amount)

                     @staticmethod
                     def require_positive(amount):
                         if amount <= 0:
                             raise ValueError("amount must be positive")


                 def handle(service, line):
                     action, name, amount = line.split()
                     actions = {"deposit": service.deposit, "withdraw": service.withdraw}
                     try:
                         return f"{name} has {actions[action](name, int(amount))}"
                     except ValueError as error:
                         return f"error: {error}"


                 service = BankService(AccountRepository())
                 for line in ["deposit ana 50", "withdraw ana 80", "withdraw ana 30", "deposit ana 0"]:
                     print(handle(service, line))
             '''), out="ana has 50\nerror: not enough money\nana has 20\nerror: amount must be positive",
             tests=[T("nothing changes on error", "(lambda r: (lambda s: [s.deposit('x', 5), _message(s.withdraw, 'x', 6), r.get('x'), s.withdraw('x', 5)])(BankService(r)))(AccountRepository())", [5, "not enough money", 5, 0], hidden=True),
                    T("any repository", "(lambda R: BankService(R()).deposit('a', 5))(type('R', (), {'get': lambda self, n: 100, 'set': lambda self, n, b: None}))", 105, hidden=True), T("silent", "output_of(handle, BankService(AccountRepository()), 'deposit a 1')", "", hidden=True)],
             hints=["Check the rule before saving.", "handle catches ValueError and turns it into words."]),
        task("intermediate", "Swap the storage", "`HighScores(storage)` works with any object that has `load()` and `save(data)`. Write `MemoryStorage` and `JsonStorage(path)` (missing file → `{}`), and show that both work:\n\n```\n[('Bo', 9), ('Ana', 7)]\n[('Bo', 9), ('Ana', 7)]\n{\"Ana\": 7, \"Bo\": 9}\n```",
             requirements=["Don't change HighScores."], constraints=MOD,
             starter='import json\nfrom pathlib import Path\n\n\nclass HighScores:\n    def __init__(self, storage):\n        self.storage = storage\n\n    def add(self, name, score):\n        scores = self.storage.load()\n        scores[name] = max(score, scores.get(name, 0))\n        self.storage.save(scores)\n\n    def table(self):\n        return sorted(self.storage.load().items(), key=lambda item: (-item[1], item[0]))\n',
             solution=S('''
                 import json
                 from pathlib import Path


                 class HighScores:
                     def __init__(self, storage):
                         self.storage = storage

                     def add(self, name, score):
                         scores = self.storage.load()
                         scores[name] = max(score, scores.get(name, 0))
                         self.storage.save(scores)

                     def table(self):
                         return sorted(self.storage.load().items(), key=lambda item: (-item[1], item[0]))


                 class MemoryStorage:
                     def __init__(self):
                         self.data = {}

                     def load(self):
                         return dict(self.data)

                     def save(self, data):
                         self.data = dict(data)


                 class JsonStorage:
                     def __init__(self, path):
                         self.path = Path(path)

                     def load(self):
                         if not self.path.exists():
                             return {}
                         return json.loads(self.path.read_text(encoding="utf-8"))

                     def save(self, data):
                         self.path.write_text(json.dumps(data), encoding="utf-8")


                 for storage in [MemoryStorage(), JsonStorage("scores.json")]:
                     scores = HighScores(storage)
                     scores.add("Ana", 7)
                     scores.add("Bo", 9)
                     scores.add("Ana", 3)
                     print(scores.table())
                 print(Path("scores.json").read_text(encoding="utf-8"))
             '''), out="[('Bo', 9), ('Ana', 7)]\n[('Bo', 9), ('Ana', 7)]\n{\"Ana\": 7, \"Bo\": 9}",
             tests=[T("missing file", "[JsonStorage('nowhere.json').load(), MemoryStorage().load()]", [{}, {}], hidden=True), T("kept between objects", "(JsonStorage('s2.json').save({'x': 1}), JsonStorage('s2.json').load())[1]", {"x": 1}, hidden=True)],
             hints=["Both classes need the same two methods.", "Check path.exists() in load."]),
        task("intermediate", "Tell the listeners", "Write `EventBus` with `subscribe(event, function)` and `publish(event, data)`, which calls the event's functions in order and returns how many there were:\n\n```\nemail to ana\nstats: ana\n2\n0\n```",
             requirements=["An event with no listeners is fine."], constraints=MOD, starter="",
             solution=S('''
                 class EventBus:
                     def __init__(self):
                         self.listeners = {}

                     def subscribe(self, event, function):
                         self.listeners.setdefault(event, []).append(function)

                     def publish(self, event, data):
                         functions = self.listeners.get(event, [])
                         for function in functions:
                             function(data)
                         return len(functions)


                 bus = EventBus()
                 bus.subscribe("signup", lambda name: print("email to", name))
                 bus.subscribe("signup", lambda name: print("stats:", name))
                 print(bus.publish("signup", "ana"))
                 print(bus.publish("logout", "ana"))
             '''), out="email to ana\nstats: ana\n2\n0",
             tests=[T("separate events", "(lambda b, got: (b.subscribe('a', got.append), b.subscribe('b', lambda d: got.append(d * 2)), b.publish('b', 4), b.publish('a', 1), got)[4])(EventBus(), [])", [8, 1], hidden=True), T("separate buses", "(lambda a, b: (a.subscribe('x', print), b.publish('x', 1))[1])(EventBus(), EventBus())", 0, hidden=True)],
             hints=["Keep a dictionary of event → list of functions.", "setdefault(event, []).append(function)"]),
        task("intermediate", "Adapt an old class", "New code expects `logger.log(level, text)`, but the old class only has `write_line(line)`. Without changing either, write `LoggerAdapter(old)` that offers `log`, writing `[LEVEL] text`:\n\n```\n['[INFO] started', '[ERROR] disk full']\n```",
             requirements=["The level is shown in capitals."], constraints=MOD,
             starter='class OldLog:\n    def __init__(self):\n        self.lines = []\n\n    def write_line(self, line):\n        self.lines.append(line)\n\n\ndef run_job(logger):\n    logger.log("info", "started")\n    logger.log("error", "disk full")\n',
             solution=S('''
                 class OldLog:
                     def __init__(self):
                         self.lines = []

                     def write_line(self, line):
                         self.lines.append(line)


                 def run_job(logger):
                     logger.log("info", "started")
                     logger.log("error", "disk full")


                 class LoggerAdapter:
                     def __init__(self, old):
                         self.old = old

                     def log(self, level, text):
                         self.old.write_line(f"[{level.upper()}] {text}")


                 old_log = OldLog()
                 run_job(LoggerAdapter(old_log))
                 print(old_log.lines)
             '''), out="['[INFO] started', '[ERROR] disk full']",
             tests=[T("wraps it", "(lambda o: (LoggerAdapter(o).log('debug', 'x'), o.lines)[1])(OldLog())", ["[DEBUG] x"], hidden=True), T("old class unchanged", "hasattr(OldLog, 'log')", False, hidden=True)],
             hints=["The adapter keeps the old object.", "Its log method calls write_line."]),
        task("advanced", "Pricing rules as plug-ins", "Write `PriceCalculator(rules)`: each rule is a function `(price, order) -> price`, applied in order; the result is never below 0 and is rounded to 2 places. Write rules `member_discount` (10% off when `order[\"member\"]`), `bulk_discount` (5 off when `order[\"count\"] >= 10`) and a **function that makes a rule**, `coupon(amount)`:\n\n```\n83.0\n100.0\n0\n```",
             requirements=["Adding a rule must not need a change to the class."], constraints=MOD, starter="",
             solution=S('''
                 class PriceCalculator:
                     def __init__(self, rules):
                         self.rules = rules

                     def total(self, price, order):
                         for rule in self.rules:
                             price = rule(price, order)
                         return max(round(price, 2), 0)


                 def member_discount(price, order):
                     return price * 0.9 if order["member"] else price


                 def bulk_discount(price, order):
                     return price - 5 if order["count"] >= 10 else price


                 def coupon(amount):
                     def rule(price, order):
                         return price - amount
                     return rule


                 big = {"member": True, "count": 12}
                 small = {"member": False, "count": 1}
                 print(PriceCalculator([member_discount, bulk_discount, coupon(2)]).total(100, big))
                 print(PriceCalculator([member_discount, bulk_discount]).total(100.0, small))
                 print(PriceCalculator([coupon(50)]).total(20, small))
             '''), out="83.0\n100.0\n0",
             tests=[T("order matters", "[PriceCalculator([coupon(10), member_discount]).total(100, big), PriceCalculator([member_discount, coupon(10)]).total(100, big)]", [81.0, 80.0], hidden=True), T("no rules", "PriceCalculator([]).total(9.999, small)", 10.0, hidden=True), T("limit", "[bulk_discount(50, {'count': 9}), bulk_discount(50, {'count': 10})]", [50, 45], hidden=True)],
             hints=["price = rule(price, order) for each rule.", "coupon returns an inner function that remembers the amount."]),
        task("advanced", "Undo with commands", "The **command** pattern stores actions as objects so they can be undone. Write `AddText(text)` and `DeleteLast(count)` with `do(document)` and `undo(document)`, and `Editor` with `run(command)`, `undo()` and `redo()` (a new command clears the redo list; undo/redo with nothing to do return False, otherwise True):\n\n```\nHello wor\nHello world\nHello wor\nFalse\n```",
             requirements=["document is a dict with the key `text`."], constraints=MOD, starter="",
             solution=S('''
                 class AddText:
                     def __init__(self, text):
                         self.text = text

                     def do(self, document):
                         document["text"] += self.text

                     def undo(self, document):
                         document["text"] = document["text"][:len(document["text"]) - len(self.text)]


                 class DeleteLast:
                     def __init__(self, count):
                         self.count = count
                         self.removed = ""

                     def do(self, document):
                         cut = max(len(document["text"]) - self.count, 0)
                         self.removed = document["text"][cut:]
                         document["text"] = document["text"][:cut]

                     def undo(self, document):
                         document["text"] += self.removed


                 class Editor:
                     def __init__(self):
                         self.document = {"text": ""}
                         self.done = []
                         self.undone = []

                     def run(self, command):
                         command.do(self.document)
                         self.done.append(command)
                         self.undone.clear()

                     def undo(self):
                         if not self.done:
                             return False
                         command = self.done.pop()
                         command.undo(self.document)
                         self.undone.append(command)
                         return True

                     def redo(self):
                         if not self.undone:
                             return False
                         command = self.undone.pop()
                         command.do(self.document)
                         self.done.append(command)
                         return True


                 editor = Editor()
                 editor.run(AddText("Hello world"))
                 editor.run(DeleteLast(2))
                 print(editor.document["text"])
                 editor.undo()
                 print(editor.document["text"])
                 editor.redo()
                 print(editor.document["text"])
                 editor.run(AddText("!"))
                 print(editor.redo())
             '''), out="Hello wor\nHello world\nHello wor\nFalse",
             tests=[T("too many deleted", "(lambda e: (e.run(AddText('ab')), e.run(DeleteLast(9)), e.document['text'], e.undo(), e.document['text'], e.undo(), e.document['text'], e.undo())[2:])(Editor())", ["", True, "ab", True, "", False], hidden=True),
                    T("nothing added", "(lambda e: (e.run(AddText('ab')), e.run(AddText('')), e.undo(), e.document['text'])[3])(Editor())", "ab", hidden=True)],
             hints=["DeleteLast must remember what it removed.", "Two lists: commands done and commands undone."]),
        task("advanced", "Check the layers", "Modules are listed with what they import. Write `violations(modules)`: a module in `presentation` may import `service`, `service` may import `repository`, and any layer may import its own; everything else is a violation. Return sorted lines `A -> B`:\n\n```\npresentation.menu -> repository.files\nrepository.files -> service.orders\n```",
             requirements=["The layer is the part before the dot; ignore imports that aren't in a layer (such as json)."], constraints=MOD,
             starter='MODULES = {\n    "presentation.menu": ["service.orders", "repository.files", "presentation.text"],\n    "service.orders": ["repository.files", "json"],\n    "repository.files": ["service.orders", "json"],\n}\n',
             solution=S('''
                 MODULES = {
                     "presentation.menu": ["service.orders", "repository.files", "presentation.text"],
                     "service.orders": ["repository.files", "json"],
                     "repository.files": ["service.orders", "json"],
                 }
                 ALLOWED = {
                     "presentation": {"presentation", "service"},
                     "service": {"service", "repository"},
                     "repository": {"repository"},
                 }


                 def layer(module):
                     return module.split(".")[0]


                 def violations(modules):
                     found = []
                     for module, imports in modules.items():
                         for other in imports:
                             if layer(other) in ALLOWED and layer(other) not in ALLOWED[layer(module)]:
                                 found.append(f"{module} -> {other}")
                     return sorted(found)


                 print("\\n".join(violations(MODULES)))
             '''), out="presentation.menu -> repository.files\nrepository.files -> service.orders",
             tests=[T("clean", "violations({'service.a': ['service.b', 'repository.c', 'os.path'], 'presentation.x': ['service.a']})", [], hidden=True), T("upwards", "violations({'service.a': ['presentation.x']})", ["service.a -> presentation.x"], hidden=True)],
             hints=["Write the allowed layers as a dictionary of sets.", "Skip names whose layer you don't know."]),
        task("debugging", "Fix: a shared list", "Two carts share their items because of the default argument. Each cart should start with its own empty list, unless one is injected:\n\n```\n['tea'] []\n['mug', 'tea']\n```",
             requirements=["Cart() and Cart(items) must both work."], constraints=MOD,
             starter='class Cart:\n    def __init__(self, items=[]):\n        self.items = items\n\n    def add(self, item):\n        self.items.append(item)\n\n\nfirst = Cart()\nfirst.add("tea")\nsecond = Cart()\nprint(first.items, second.items)\nthird = Cart(["mug"])\nthird.add("tea")\nprint(third.items)\n',
             solution='class Cart:\n    def __init__(self, items=None):\n        self.items = [] if items is None else items\n\n    def add(self, item):\n        self.items.append(item)\n\n\nfirst = Cart()\nfirst.add("tea")\nsecond = Cart()\nprint(first.items, second.items)\nthird = Cart(["mug"])\nthird.add("tea")\nprint(third.items)',
             out="['tea'] []\n['mug', 'tea']", tests=[T("still separate", "(lambda a, b: (a.add(1), b.items)[1])(Cart(), Cart())", [], hidden=True)],
             hints=["A default value is created once, when the function is defined.", "Use None as the default and make the list inside."]),
        task("debugging", "Fix: a service that prints", "The service prints its errors and carries on, so a refused sale still counts. Make `sell` raise `ValueError` instead, and let `handle` turn it into words:\n\n```\nsold tea\nrefused: not enough tea\n1\n```",
             requirements=["Shop must not call print."], constraints=MOD,
             starter='class Shop:\n    def __init__(self, stock):\n        self.stock = stock\n        self.sales = 0\n\n    def sell(self, name):\n        if self.stock.get(name, 0) < 1:\n            print(f"not enough {name}")\n        else:\n            self.stock[name] -= 1\n        self.sales += 1\n\n\ndef handle(shop, name):\n    shop.sell(name)\n    return f"sold {name}"\n\n\nshop = Shop({"tea": 1})\nprint(handle(shop, "tea"))\nprint(handle(shop, "tea"))\nprint(shop.sales)\n',
             solution='class Shop:\n    def __init__(self, stock):\n        self.stock = stock\n        self.sales = 0\n\n    def sell(self, name):\n        if self.stock.get(name, 0) < 1:\n            raise ValueError(f"not enough {name}")\n        self.stock[name] -= 1\n        self.sales += 1\n\n\ndef handle(shop, name):\n    try:\n        shop.sell(name)\n    except ValueError as error:\n        return f"refused: {error}"\n    return f"sold {name}"\n\n\nshop = Shop({"tea": 1})\nprint(handle(shop, "tea"))\nprint(handle(shop, "tea"))\nprint(shop.sales)',
             out="sold tea\nrefused: not enough tea\n1", tests=[T("raises", "_message(Shop({}).sell, 'mug')", "not enough mug", hidden=True), T("silent", "output_of(handle, Shop({}), 'mug')", "", hidden=True)],
             hints=["raise stops the method before the sale is counted.", "handle needs a try/except."]),
        task("real-world", "A library in layers", "Read commands until `quit`: `add TITLE`, `borrow ID NAME`, `return ID` and `list`. Use a `BookRepository`, a `LibraryService` with the rules, and a `handle(service, line)` for the words:\n\n```\n> add Dune\nadded 1: Dune\n> borrow 1 Ana\nAna borrowed Dune\n> borrow 1 Bo\nerror: Dune is already borrowed\n> list\n1 Dune (Ana)\n> return 1\nDune is back\n> return 1\nerror: Dune isn't borrowed\n> borrow 9 Bo\nerror: no book 9\n> quit\n```",
             requirements=["The service raises ValueError; only the main loop prints.", "list prints `ID TITLE`, plus ` (NAME)` when borrowed, or `no books`; anything else gives `error: unknown command`."],
             constraints=MOD + INP, stdin="add Dune\nborrow 1 Ana\nborrow 1 Bo\nlist\nreturn 1\nreturn 1\nborrow 9 Bo\nquit\n", starter="",
             solution=S('''
                 from dataclasses import dataclass


                 @dataclass
                 class Book:
                     id: int
                     title: str
                     borrower: str | None = None


                 class BookRepository:
                     def __init__(self):
                         self.books = {}

                     def add(self, title):
                         book = Book(len(self.books) + 1, title)
                         self.books[book.id] = book
                         return book

                     def get(self, book_id):
                         return self.books.get(book_id)

                     def all(self):
                         return list(self.books.values())


                 class LibraryService:
                     def __init__(self, repository):
                         self.repository = repository

                     def add(self, title):
                         return self.repository.add(title)

                     def find(self, book_id):
                         book = self.repository.get(book_id)
                         if book is None:
                             raise ValueError(f"no book {book_id}")
                         return book

                     def borrow(self, book_id, name):
                         book = self.find(book_id)
                         if book.borrower:
                             raise ValueError(f"{book.title} is already borrowed")
                         book.borrower = name
                         return book

                     def give_back(self, book_id):
                         book = self.find(book_id)
                         if not book.borrower:
                             raise ValueError(f"{book.title} isn't borrowed")
                         book.borrower = None
                         return book

                     def all(self):
                         return self.repository.all()


                 def show(book):
                     return f"{book.id} {book.title}" + (f" ({book.borrower})" if book.borrower else "")


                 def handle(service, line):
                     command, *words = line.split()
                     try:
                         if command == "add" and words:
                             book = service.add(" ".join(words))
                             return f"added {book.id}: {book.title}"
                         if command == "borrow" and len(words) == 2 and words[0].isdigit():
                             return f"{words[1]} borrowed {service.borrow(int(words[0]), words[1]).title}"
                         if command == "return" and len(words) == 1 and words[0].isdigit():
                             return f"{service.give_back(int(words[0])).title} is back"
                         if command == "list" and not words:
                             return "\\n".join(show(book) for book in service.all()) or "no books"
                     except ValueError as error:
                         return f"error: {error}"
                     return "error: unknown command"


                 service = LibraryService(BookRepository())
                 while True:
                     line = input("> ").strip()
                     if line == "quit":
                         break
                     print(handle(service, line))
             '''), out="> add Dune\nadded 1: Dune\n> borrow 1 Ana\nAna borrowed Dune\n> borrow 1 Bo\nerror: Dune is already borrowed\n> list\n1 Dune (Ana)\n> return 1\nDune is back\n> return 1\nerror: Dune isn't borrowed\n> borrow 9 Bo\nerror: no book 9\n> quit", sample_lines=2,
             tests=[T("the service alone", "(lambda s: [s.add('Emma').id, s.borrow(1, 'Cy').borrower, _message(s.borrow, 1, 'Di'), _message(s.give_back, 5)])(LibraryService(BookRepository()))", [1, "Cy", "Emma is already borrowed", "no book 5"], hidden=True),
                    T("two books", "run_program('list\\nadd War and Peace\\nadd Emma\\nborrow 2 Al\\nlist\\nburn 1\\nquit\\n').split(chr(10))", ["> list", "no books", "> add War and Peace", "added 1: War and Peace", "> add Emma", "added 2: Emma", "> borrow 2 Al", "Al borrowed Emma", "> list", "1 War and Peace", "2 Emma (Al)", "> burn 1", "error: unknown command", "> quit"], hidden=True)],
             hints=["Let a find method raise the `no book` error for both commands.", "handle catches ValueError once for every command."]),
    ],
    challenge=challenge("Intermediate", "One rule, two interfaces",
        "Write `TicketService(seats)` with `book(count)` (returns the seats left; raises ValueError `only N left`), then two presentations of it: `text_reply(service, count)` and `api_reply(service, count)` returning `(status, dict)` with 200 or 409:\n\n```\nBooked 3. 2 left.\nSorry, only 2 left.\n(200, {'left': 0})\n(409, {'error': 'only 0 left'})\n```",
        requirements=["The rule appears once, in the service."], constraints=MOD, starter="",
        solution=S('''
            class TicketService:
                def __init__(self, seats):
                    self.seats = seats

                def book(self, count):
                    if count > self.seats:
                        raise ValueError(f"only {self.seats} left")
                    self.seats -= count
                    return self.seats


            def text_reply(service, count):
                try:
                    left = service.book(count)
                except ValueError as error:
                    return f"Sorry, {error}."
                return f"Booked {count}. {left} left."


            def api_reply(service, count):
                try:
                    return 200, {"left": service.book(count)}
                except ValueError as error:
                    return 409, {"error": str(error)}


            service = TicketService(5)
            print(text_reply(service, 3))
            print(text_reply(service, 3))
            print(api_reply(service, 2))
            print(api_reply(service, 1))
        '''), out="Booked 3. 2 left.\nSorry, only 2 left.\n(200, {'left': 0})\n(409, {'error': 'only 0 left'})",
        tests=[T("the rule", "(lambda s: [s.book(1), _message(s.book, 2), s.seats])(TicketService(2))", [1, "only 1 left", 1], hidden=True), T("any service", "api_reply(type('S', (), {'book': lambda self, n: n * 10})(), 4)", [200, {"left": 40}], hidden=True)],
        hints=["Both functions call service.book and catch ValueError.", "Neither presentation compares numbers itself."]),
)

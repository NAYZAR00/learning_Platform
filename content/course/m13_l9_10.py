"""Module 13, lessons 9-10: Abstraction and Magic methods."""
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD

SHAPE_ABC = D('''
    from abc import ABC, abstractmethod


    class Shape(ABC):
        @abstractmethod
        def area(self):
            pass

        def describe(self):
            return f"{type(self).__name__} with area {self.area()}"
''') + "\n\n"

MONEY = D('''
    class Money:
        def __init__(self, pence):
            self.pence = pence

        def __str__(self):
            return f"£{self.pence // 100}.{self.pence % 100:02}"
''') + "\n\n"

L9 = lesson(
    title="Abstraction",
    minutes=40,
    objectives=[
        "Explain abstraction: showing what an object does, hiding how.",
        "Make an abstract base class with the `abc` module.",
        "Mark methods that every child must write with `@abstractmethod`.",
        "Write concrete subclasses that fill in the abstract methods.",
        "Use abstract classes as interfaces that code can rely on.",
    ],
    intro=P("""
        You drive a car with a wheel and two pedals. You don't need to know how the engine, gearbox or brakes work. That's **abstraction**: a simple outside hiding a complicated inside.

        In code, abstraction means deciding **what** a family of classes must be able to do, and leaving **how** to each class. Python's `abc` module lets you write that promise down so it's enforced.
    """),
    definition=P("""
        An **abstract base class** (ABC) lists methods that its children **must** provide. You can't make objects from it directly:

        ```
        from abc import ABC, abstractmethod

        class Shape(ABC):
            @abstractmethod
            def area(self):
                pass

        Shape()          # TypeError: can't instantiate an abstract class
        ```

        A child that writes every abstract method is **concrete** and can be used normally.
    """),
    why=P("""
        - **A clear contract**: every Shape is guaranteed to have area().
        - **Early errors**: forgetting a method fails when the object is made, not later.
        - **Simpler code elsewhere**: other code relies only on the contract.
    """),
    how=P("""
        1. `from abc import ABC, abstractmethod`.
        2. Write `class Base(ABC):`.
        3. Put `@abstractmethod` above each method every child must write. The body can be `pass`.
        4. Add ordinary methods to the base too: children inherit them.
        5. Write child classes that implement every abstract method.
    """),
    syntax=dict(
        code=D('''
            from abc import ABC, abstractmethod

            class Animal(ABC):
                @abstractmethod
                def speak(self):
                    pass

            class Dog(Animal):
                def speak(self):
                    return "Woof"

            print(Dog().speak())
        '''),
        notes=[
            "Bring in the tools.",
            "An abstract base class.",
            "Marks the next method as required.",
            "Every child must write speak.",
            "No body needed here.",
            "A concrete child.",
            "It writes speak...",
            "...so Dog objects can be made.",
            "Woof",
        ],
    ),
    explanation=[
        dict(heading="What abstraction means", body=P("""
            Abstraction separates **what** from **how**. `list.sort()` sorts; you don't need its algorithm. A `PaymentMethod` can `pay(amount)`; whether that's a card or a voucher is hidden inside each class.

            Functions are a kind of abstraction too: a good name hides the steps inside.
        """)),
        dict(heading="The abc module", body=P("""
            `ABC` is a base class that turns on the checking. `abstractmethod` is a decorator for required methods.

            ```
            from abc import ABC, abstractmethod

            class Storage(ABC):
                ...
            ```
        """)),
        dict(heading="Abstract methods", body=P("""
            ```
            class Storage(ABC):
                @abstractmethod
                def save(self, data):
                    pass

                @abstractmethod
                def load(self):
                    pass
            ```

            A class with any abstract methods left unwritten can't be instantiated: Python raises `TypeError`.
        """)),
        dict(heading="Concrete subclasses", body=P("""
            ```
            class MemoryStorage(Storage):
                def __init__(self):
                    self._data = None
                def save(self, data):
                    self._data = data
                def load(self):
                    return self._data
            ```

            Writing every abstract method makes the class concrete. Leaving one out makes the child abstract too.
        """)),
        dict(heading="Interfaces in practice", body=P("""
            The base class acts as an **interface**: a list of what's guaranteed. Functions can then accept any child:

            ```
            def backup(store: Storage, data):
                store.save(data)
            ```

            `isinstance(obj, Storage)` checks the promise; ordinary methods in the base (like `describe`) can call the abstract ones.
        """)),
    ],
    examples=[
        example("Abstraction without abc", '''
            class Kettle:
                def boil(self):
                    self._fill()
                    self._heat()
                    return "Water boiled"

                def _fill(self):
                    pass

                def _heat(self):
                    pass

            print(Kettle().boil())
        ''', "Water boiled", [
            "A class.",
            "One simple public method...",
            "...hides the steps.",
            "Hidden step.",
            "The result.",
            "Internal helper.",
            "Details hidden.",
            "Internal helper.",
            "Details hidden.",
            "Users only call boil.",
        ]),
        example("An abstract class can't be made", '''
            from abc import ABC, abstractmethod

            class Shape(ABC):
                @abstractmethod
                def area(self):
                    pass

            try:
                Shape()
            except TypeError as e:
                print(type(e).__name__)
        ''', "TypeError", [
            "The tools.",
            "An abstract base.",
            "Required method...",
            "...area.",
            "No body.",
            "Try to make one...",
            "...refused.",
            "Catch it.",
            "Show the error type.",
        ]),
        example("A concrete subclass", '''
            from abc import ABC, abstractmethod

            class Shape(ABC):
                @abstractmethod
                def area(self):
                    pass

                def describe(self):
                    return f"{type(self).__name__}: {self.area()}"

            class Square(Shape):
                def __init__(self, side):
                    self.side = side

                def area(self):
                    return self.side ** 2

            print(Square(3).describe())
        ''', "Square: 9", [
            "The tools.",
            "The base.",
            "Required...",
            "...area.",
            "No body.",
            "An ordinary inherited method...",
            "...that relies on area.",
            "A concrete child.",
            "Constructor.",
            "Side.",
            "Fills in area.",
            "Its maths.",
            "describe works because area exists.",
        ]),
        example("Forgetting a method", '''
            from abc import ABC, abstractmethod

            class Storage(ABC):
                @abstractmethod
                def save(self, data):
                    pass

                @abstractmethod
                def load(self):
                    pass

            class HalfDone(Storage):
                def save(self, data):
                    self.data = data

            try:
                HalfDone()
            except TypeError:
                print("load is missing")
        ''', "load is missing", [
            "The tools.",
            "The base.",
            "Required.",
            "save.",
            "No body.",
            "Required.",
            "load.",
            "No body.",
            "A child...",
            "...with save...",
            "...but no load.",
            "Try to make one...",
            "...refused.",
            "Python spots it early.",
            "Say what's wrong.",
        ]),
        example("Code that relies on the interface", '''
            from abc import ABC, abstractmethod

            class Payment(ABC):
                @abstractmethod
                def pay(self, amount):
                    pass

            class Card(Payment):
                def pay(self, amount):
                    return f"£{amount} by card"

            class Cash(Payment):
                def pay(self, amount):
                    return f"£{amount} in cash"

            def checkout(method, amount):
                return method.pay(amount)

            print(checkout(Card(), 5), "|", checkout(Cash(), 3))
        ''', "£5 by card | £3 in cash", [
            "The tools.",
            "The interface.",
            "Required.",
            "pay.",
            "No body.",
            "One kind of payment.",
            "Its pay.",
            "How a card pays.",
            "Another.",
            "Its pay.",
            "How cash pays.",
            "This function only needs the interface.",
            "Any Payment works.",
            "Two methods, one checkout.",
        ]),
    ],
    applications=[
        dict(title="Payments", body="A Payment ABC with pay(); card, PayPal and voucher classes."),
        dict(title="Storage", body="Save to memory, a file or a database behind one interface."),
        dict(title="Games", body="Every Enemy must have update() and draw()."),
        dict(title="Python itself", body="collections.abc defines interfaces such as Sequence and Mapping."),
    ],
    comparison=dict(
        title="Ordinary parent versus abstract base",
        intro="Both share code; only one enforces it.",
        columns=["", "Ordinary parent", "Abstract base class"],
        rows=[
            ["Make objects of it?", "yes", "no (TypeError)"],
            ["Child forgets a method", "silently uses the parent's", "TypeError when the child is made"],
            ["Purpose", "share code", "share code and enforce a contract"],
        ],
    ),
    mistakes=[
        mistake("Forgetting to inherit from ABC", '''
            class Shape:
                @abstractmethod
                def area(self): pass
            Shape()               # works: nothing is enforced
        ''', '''
            class Shape(ABC):
                @abstractmethod
                def area(self): pass
        ''', "The checking only happens for ABC subclasses."),
        mistake("Making objects of the base", '''
            s = Shape()           # TypeError
        ''', '''
            s = Square(3)
        ''', "Make objects of concrete children."),
        mistake("Misspelling the method in the child", '''
            class Square(Shape):
                def aera(self): ...   # area still missing: TypeError
        ''', '''
            class Square(Shape):
                def area(self): ...
        ''', "The name must match exactly."),
        mistake("Abstract classes for everything", '''
            class GreeterBase(ABC): ...   # only one child, ever
        ''', '''
            class Greeter: ...
        ''', "Use an ABC when several classes share a contract."),
    ],
    best=[
        "Name the base after the idea: Shape, Storage, Payment.",
        "Make only the truly required methods abstract.",
        "Put shared, ordinary methods in the base.",
        "Write functions against the base, not a particular child.",
        "Keep interfaces small.",
    ],
    summary=[
        "Abstraction shows what an object does and hides how.",
        "ABC and abstractmethod come from the abc module.",
        "Abstract methods must be written by every concrete child.",
        "Abstract classes can't be instantiated.",
        "The base class works as an interface other code relies on.",
    ],
    quiz=[
        output('''
            from abc import ABC, abstractmethod
            class A(ABC):
                @abstractmethod
                def go(self):
                    pass
            try:
                A()
                print("made")
            except TypeError:
                print("refused")
        ''', ["refused", "made", "made refused"], 0, "Abstract classes can't be instantiated.",
            whys={1: "A() raises first.", 2: "print('made') never runs."}, topic="Abstract methods"),
        output('''
            from abc import ABC, abstractmethod
            class A(ABC):
                @abstractmethod
                def go(self):
                    pass
                def twice(self):
                    return self.go() * 2
            class B(A):
                def go(self):
                    return "hi"
            print(B().twice())
        ''', ["hihi", "hi", "TypeError"], 0, "B is concrete; twice comes from A.",
            whys={1: "twice doubles it.", 2: "B writes go, so it can be made."}, topic="Concrete subclasses"),
        output('''
            from abc import ABC, abstractmethod
            class A(ABC):
                @abstractmethod
                def x(self):
                    pass
                @abstractmethod
                def y(self):
                    pass
            class B(A):
                def x(self):
                    return 1
            try:
                B()
            except TypeError:
                print("y missing")
        ''', ["y missing", "1", "Nothing"], 0, "B still lacks y, so it's abstract too.",
            whys={1: "B() fails first.", 2: "The except prints."}, topic="Concrete subclasses"),
        output('''
            class Kettle:
                def boil(self):
                    return self._heat() + " done"
                def _heat(self):
                    return "heated"
            print(Kettle().boil())
        ''', ["heated done", "done", "Error"], 0, "boil hides the helper it calls.",
            whys={1: "_heat's text is included.", 2: "Internal methods still work."}, topic="What abstraction means"),
        choice("Which import gives you the tools for abstract classes?", ["from abc import ABC, abstractmethod", "import abstract", "from typing import Abstract", "import ABC"], 0,
               "The abc module.", whys={1: "No such module.", 2: "Not this one.", 3: "ABC is inside abc."}, topic="The abc module"),
        choice("What does abstraction mean?", ["Showing what something does while hiding how it does it", "Making every attribute private", "Copying a class", "Deleting unused methods"], 0,
               "What, not how.", whys={1: "That's closer to encapsulation.", 2: "Unrelated.", 3: "Unrelated."}, topic="What abstraction means"),
        error('''
            from abc import ABC, abstractmethod
            class Shape(ABC):
                @abstractmethod
                def area(self):
                    pass
            class Sq(Shape):
                def aera(self):
                    return 4
            print(Sq().area())
        ''', 8, "Sq misspells area, so it's still abstract and can't be made.", raises="TypeError", topic="Abstract methods"),
        blanks("Complete the code so it prints `Meow`.", '''
            from abc import ___, abstractmethod
            class Animal(ABC):
                @___
                def speak(self):
                    pass
            class Cat(Animal):
                def speak(self):
                    return "Meow"
            print(Cat().speak())
        ''', ["ABC", "abstractmethod", "abstract", "staticmethod"], ["ABC", "abstractmethod"], "Import ABC; decorate with abstractmethod.", expect="Meow", topic="The abc module"),
        match([["class Shape(ABC):", "An abstract base class"], ["@abstractmethod", "A method children must write"], ["class Square(Shape): with area", "A concrete subclass"], ["def total(shapes): ...area()...", "Code using the interface"]],
              prompt="Match each piece to its role.", topic="Interfaces in practice"),
        arrange("Arrange the lines so the program prints `Woof`.", ["from abc import ABC, abstractmethod", "class Animal(ABC):", "    @abstractmethod", "    def speak(self):", "        pass", "class Dog(Animal):", "    def speak(self):", '        return "Woof"', "print(Dog().speak())"],
                "Import, base, child, call.", expect="Woof", topic="Concrete subclasses"),
        write("Write an abstract class `Vehicle` with an abstract method `wheels`, and a concrete `Car` returning 4. Print `Car().wheels()`: `4`.", "4", '''
            from abc import ABC, abstractmethod

            class Vehicle(ABC):
                @abstractmethod
                def wheels(self):
                    pass

            class Car(Vehicle):
                def wheels(self):
                    return 4

            print(Car().wheels())
        ''', "class Vehicle(ABC): with @abstractmethod", topic="Abstract methods"),
    ],
    tasks=[
        task("easy", "First abstract class", "Make `Animal` an abstract base class with an abstract `speak()` method, and write `Dog` and `Cat`:\n\n```\nWoof\nMeow\n```",
             requirements=["Use ABC and abstractmethod."], constraints=MOD, starter="",
             solution='from abc import ABC, abstractmethod\n\n\nclass Animal(ABC):\n    @abstractmethod\n    def speak(self):\n        pass\n\n\nclass Dog(Animal):\n    def speak(self):\n        return "Woof"\n\n\nclass Cat(Animal):\n    def speak(self):\n        return "Meow"\n\n\nfor a in [Dog(), Cat()]:\n    print(a.speak())', out="Woof\nMeow",
             tests=[T("abstract", "_raises(Animal)", "TypeError", hidden=True), T("children", "issubclass(Dog, Animal) and issubclass(Cat, Animal)", True, hidden=True)], hints=["from abc import ABC, abstractmethod", "class Animal(ABC): then @abstractmethod above speak."]),
        task("easy", "Can't make the base", "Show that `Shape` can't be made, but `Square` can. Print the error's type name:\n\n```\nShape: TypeError\nSquare: Square with area 16\n```",
             requirements=["Catch the TypeError."], constraints=MOD, starter=SHAPE_ABC + "class Square(Shape):\n    def __init__(self, side):\n        self.side = side\n\n    def area(self):\n        return self.side ** 2\n\n\n",
             solution=SHAPE_ABC + 'class Square(Shape):\n    def __init__(self, side):\n        self.side = side\n\n    def area(self):\n        return self.side ** 2\n\n\ntry:\n    Shape()\nexcept TypeError as e:\n    print("Shape:", type(e).__name__)\nprint("Square:", Square(4).describe())', out="Shape: TypeError\nSquare: Square with area 16",
             tests=[T("try", "_has('Try')", True, hidden=True)], hints=["try: Shape() except TypeError as e:", "type(e).__name__"]),
        task("easy", "Fill in the method", "`Circle` is missing its `area()` method, so it can't be made. Add it (rounded to 2 places with math.pi):\n\n```\nCircle with area 28.27\n```",
             requirements=["Keep Shape abstract."], constraints=MOD, starter="import math\n" + SHAPE_ABC + "class Circle(Shape):\n    def __init__(self, radius):\n        self.radius = radius\n\n\nprint(Circle(3).describe())\n",
             solution="import math\n" + SHAPE_ABC + 'class Circle(Shape):\n    def __init__(self, radius):\n        self.radius = radius\n\n    def area(self):\n        return round(math.pi * self.radius ** 2, 2)\n\n\nprint(Circle(3).describe())', out="Circle with area 28.27",
             tests=[T("area", "Circle(1).area()", 3.14, hidden=True)], hints=["def area(self):", "round(math.pi * self.radius ** 2, 2)"]),
        task("easy", "Hide the steps", "Write a class `CoffeeMachine` with one public method `make()` that calls the internal methods `_grind()`, `_brew()` and `_pour()`, each printing a step, then returns `Coffee ready`:\n\n```\nGrinding beans\nBrewing\nPouring\nCoffee ready\n```",
             requirements=["The helper names start with _."], constraints=MOD, starter="",
             solution='class CoffeeMachine:\n    def make(self):\n        self._grind()\n        self._brew()\n        self._pour()\n        return "Coffee ready"\n\n    def _grind(self):\n        print("Grinding beans")\n\n    def _brew(self):\n        print("Brewing")\n\n    def _pour(self):\n        print("Pouring")\n\n\nprint(CoffeeMachine().make())', out="Grinding beans\nBrewing\nPouring\nCoffee ready",
             tests=[T("helpers", "all(hasattr(CoffeeMachine, n) for n in ['_grind', '_brew', '_pour'])", True, hidden=True)], hints=["make calls self._grind() and the others.", "Return the final text."]),
        task("easy", "Check the family", "Print whether each object is a `Shape` with isinstance:\n\n```\nSquare: True\nstr: False\n```",
             requirements=["Use isinstance."], constraints=MOD, starter=SHAPE_ABC + "class Square(Shape):\n    def __init__(self, side):\n        self.side = side\n\n    def area(self):\n        return self.side ** 2\n\n\nTHINGS = [Square(2), \"hello\"]\n",
             solution=SHAPE_ABC + 'class Square(Shape):\n    def __init__(self, side):\n        self.side = side\n\n    def area(self):\n        return self.side ** 2\n\n\nTHINGS = [Square(2), "hello"]\nfor t in THINGS:\n    print(f"{type(t).__name__}: {isinstance(t, Shape)}")', out="Square: True\nstr: False",
             tests=[T("isinstance", "_calls('isinstance') >= 1", True, hidden=True)], hints=["isinstance(t, Shape)", "type(t).__name__"]),
        task("intermediate", "Storage interface", "Write an abstract `Storage` with abstract `save(key, value)` and `load(key)`, and a concrete `MemoryStorage` using a dictionary (`load` returns None for missing keys). Save and load:\n\n```\nAna\n9\nNone\n```",
             requirements=["MemoryStorage writes both methods."], constraints=MOD, starter="",
             solution='from abc import ABC, abstractmethod\n\n\nclass Storage(ABC):\n    @abstractmethod\n    def save(self, key, value):\n        pass\n\n    @abstractmethod\n    def load(self, key):\n        pass\n\n\nclass MemoryStorage(Storage):\n    def __init__(self):\n        self._data = {}\n\n    def save(self, key, value):\n        self._data[key] = value\n\n    def load(self, key):\n        return self._data.get(key)\n\n\nstore = MemoryStorage()\nstore.save("name", "Ana")\nstore.save("score", 9)\nprint(store.load("name"))\nprint(store.load("score"))\nprint(store.load("age"))',
             out="Ana\n9\nNone", tests=[T("abstract", "_raises(Storage)", "TypeError", hidden=True), T("separate", "(lambda a, b: (a.save('k', 1), b.load('k'))[1])(MemoryStorage(), MemoryStorage())", None, hidden=True)], hints=["Two abstract methods in Storage.", "self._data.get(key) returns None if missing."]),
        task("intermediate", "Shapes with a base", "Using the abstract Shape, write `Rectangle(w, h)` and `Triangle(b, h)`. Print each description and the total area:\n\n```\nRectangle with area 12\nTriangle with area 10.0\nTotal: 22.0\n```",
             requirements=["Both are subclasses of Shape."], constraints=MOD, starter=SHAPE_ABC,
             solution=SHAPE_ABC + 'class Rectangle(Shape):\n    def __init__(self, w, h):\n        self.w = w\n        self.h = h\n\n    def area(self):\n        return self.w * self.h\n\n\nclass Triangle(Shape):\n    def __init__(self, b, h):\n        self.b = b\n        self.h = h\n\n    def area(self):\n        return self.b * self.h / 2\n\n\nshapes = [Rectangle(3, 4), Triangle(4, 5)]\nfor s in shapes:\n    print(s.describe())\nprint("Total:", sum(s.area() for s in shapes))',
             out="Rectangle with area 12\nTriangle with area 10.0\nTotal: 22.0", tests=[T("subclasses", "issubclass(Rectangle, Shape) and issubclass(Triangle, Shape)", True, hidden=True)], hints=["class Rectangle(Shape):", "sum(s.area() for s in shapes)"]),
        task("intermediate", "Payment interface", "Write an abstract `Payment` with abstract `pay(amount)` returning a message, and concrete `Card` and `Voucher(value)` (pays at most its value). `checkout(method, amount)` prints the message. Pay:\n\n```\nCard paid £20\nVoucher paid £10, £5 still to pay\nVoucher paid £3\n```",
             requirements=["checkout only uses pay."], constraints=MOD, starter="",
             solution='from abc import ABC, abstractmethod\n\n\nclass Payment(ABC):\n    @abstractmethod\n    def pay(self, amount):\n        pass\n\n\nclass Card(Payment):\n    def pay(self, amount):\n        return f"Card paid £{amount}"\n\n\nclass Voucher(Payment):\n    def __init__(self, value):\n        self.value = value\n\n    def pay(self, amount):\n        paid = min(amount, self.value)\n        if paid < amount:\n            return f"Voucher paid £{paid}, £{amount - paid} still to pay"\n        return f"Voucher paid £{paid}"\n\n\ndef checkout(method, amount):\n    print(method.pay(amount))\n\n\ncheckout(Card(), 20)\ncheckout(Voucher(10), 15)\ncheckout(Voucher(10), 3)',
             out="Card paid £20\nVoucher paid £10, £5 still to pay\nVoucher paid £3", tests=[T("abstract", "_raises(Payment)", "TypeError", hidden=True)], hints=["min(amount, self.value)", "checkout calls method.pay(amount)."]),
        task("intermediate", "Abstract with shared code", "Write an abstract `Employee(name)` with abstract `pay()` and an ordinary `payslip()` returning `NAME: £PAY`. Concrete classes: `Salaried(name, yearly)` (yearly // 12) and `Hourly(name, rate, hours)`. Print:\n\n```\nAna: £2500\nBo: £480\n```",
             requirements=["payslip is only in Employee."], constraints=MOD, starter="",
             solution='from abc import ABC, abstractmethod\n\n\nclass Employee(ABC):\n    def __init__(self, name):\n        self.name = name\n\n    @abstractmethod\n    def pay(self):\n        pass\n\n    def payslip(self):\n        return f"{self.name}: £{self.pay()}"\n\n\nclass Salaried(Employee):\n    def __init__(self, name, yearly):\n        super().__init__(name)\n        self.yearly = yearly\n\n    def pay(self):\n        return self.yearly // 12\n\n\nclass Hourly(Employee):\n    def __init__(self, name, rate, hours):\n        super().__init__(name)\n        self.rate = rate\n        self.hours = hours\n\n    def pay(self):\n        return self.rate * self.hours\n\n\nfor e in [Salaried("Ana", 30000), Hourly("Bo", 12, 40)]:\n    print(e.payslip())',
             out="Ana: £2500\nBo: £480", tests=[T("structure", "'payslip' not in vars(Salaried) and 'payslip' not in vars(Hourly) and _raises(Employee, 'x') == 'TypeError'", True, hidden=True)], hints=["super().__init__(name) in each child.", "payslip calls self.pay()."]),
        task("intermediate", "Report formats", "Write an abstract `Report` with abstract `header()` and `line(name, score)`, plus an ordinary `render(rows)` that joins the header and lines. Concrete: `PlainReport` and `CSVReport`:\n\n```\nRESULTS\nAna - 9\nBo - 7\nname,score\nAna,9\nBo,7\n```",
             requirements=["render lives only in Report."], constraints=MOD, starter='ROWS = [("Ana", 9), ("Bo", 7)]\n',
             solution='from abc import ABC, abstractmethod\n\n\nclass Report(ABC):\n    @abstractmethod\n    def header(self):\n        pass\n\n    @abstractmethod\n    def line(self, name, score):\n        pass\n\n    def render(self, rows):\n        return "\\n".join([self.header()] + [self.line(n, s) for n, s in rows])\n\n\nclass PlainReport(Report):\n    def header(self):\n        return "RESULTS"\n\n    def line(self, name, score):\n        return f"{name} - {score}"\n\n\nclass CSVReport(Report):\n    def header(self):\n        return "name,score"\n\n    def line(self, name, score):\n        return f"{name},{score}"\n\n\nROWS = [("Ana", 9), ("Bo", 7)]\nfor report in [PlainReport(), CSVReport()]:\n    print(report.render(ROWS))',
             out="RESULTS\nAna - 9\nBo - 7\nname,score\nAna,9\nBo,7", tests=[T("render only in base", "'render' not in vars(PlainReport) and 'render' not in vars(CSVReport)", True, hidden=True)], hints=["render calls self.header() and self.line(...).", "Two abstract methods."]),
        task("advanced", "Plug-in storage", "Write abstract `Storage` (`save(items)`, `load()`) and two concrete classes: `ListStorage` (keeps a copy in memory) and `TextStorage` (keeps the items joined by `,` in a string attribute and splits it on load; empty string gives []). `round_trip(store, items)` saves then loads. Print both:\n\n```\nListStorage: ['a', 'b', 'c']\nTextStorage: ['a', 'b', 'c']\nTextStorage empty: []\n```",
             requirements=["round_trip only uses save and load."], constraints=MOD, starter="",
             solution='from abc import ABC, abstractmethod\n\n\nclass Storage(ABC):\n    @abstractmethod\n    def save(self, items):\n        pass\n\n    @abstractmethod\n    def load(self):\n        pass\n\n\nclass ListStorage(Storage):\n    def __init__(self):\n        self._items = []\n\n    def save(self, items):\n        self._items = list(items)\n\n    def load(self):\n        return list(self._items)\n\n\nclass TextStorage(Storage):\n    def __init__(self):\n        self._text = ""\n\n    def save(self, items):\n        self._text = ",".join(items)\n\n    def load(self):\n        return self._text.split(",") if self._text else []\n\n\ndef round_trip(store, items):\n    store.save(items)\n    return store.load()\n\n\nfor store in [ListStorage(), TextStorage()]:\n    print(f"{type(store).__name__}: {round_trip(store, [\'a\', \'b\', \'c\'])}")\nprint("TextStorage empty:", round_trip(TextStorage(), []))',
             out="ListStorage: ['a', 'b', 'c']\nTextStorage: ['a', 'b', 'c']\nTextStorage empty: []", tests=[T("copy", "(lambda s, x: (s.save(x), x.append('z'), s.load())[2])(ListStorage(), ['q'])", ["q"], hidden=True), T("abstract", "_raises(Storage)", "TypeError", hidden=True)], hints=["list(items) makes a copy.", "Check for an empty string before splitting."]),
        task("advanced", "Game enemies", "Write abstract `Enemy(name, health)` with abstract `attack()` (returns damage) and ordinary `take_hit(n)` and `alive()`. Concrete: `Goblin` (5 damage) and `Troll` (12 damage, but only takes half hits, rounded down). Run 3 rounds where each enemy attacks and takes 20:\n\n```\nRound 1: Goblin hits 5, Troll hits 12\nGoblin 10, Troll 40\nRound 2: Goblin hits 5, Troll hits 12\nGoblin 0, Troll 30\nRound 3: Troll hits 12\nGoblin 0, Troll 20\n```",
             requirements=["Only living enemies attack; health never goes below 0."], constraints=MOD, starter="",
             solution='from abc import ABC, abstractmethod\n\n\nclass Enemy(ABC):\n    def __init__(self, name, health):\n        self.name = name\n        self.health = health\n\n    @abstractmethod\n    def attack(self):\n        pass\n\n    def take_hit(self, n):\n        self.health = max(0, self.health - n)\n\n    def alive(self):\n        return self.health > 0\n\n\nclass Goblin(Enemy):\n    def attack(self):\n        return 5\n\n\nclass Troll(Enemy):\n    def attack(self):\n        return 12\n\n    def take_hit(self, n):\n        super().take_hit(n // 2)\n\n\nenemies = [Goblin("Goblin", 30), Troll("Troll", 50)]\nfor rnd in range(1, 4):\n    hits = [f"{e.name} hits {e.attack()}" for e in enemies if e.alive()]\n    print(f"Round {rnd}: " + ", ".join(hits))\n    for e in enemies:\n        e.take_hit(20)\n    print(", ".join(f"{e.name} {e.health}" for e in enemies))',
             out="Round 1: Goblin hits 5, Troll hits 12\nGoblin 10, Troll 40\nRound 2: Goblin hits 5, Troll hits 12\nGoblin 0, Troll 30\nRound 3: Troll hits 12\nGoblin 0, Troll 20", tests=[T("abstract", "_raises(Enemy, 'x', 1)", "TypeError", hidden=True), T("troll", "(lambda t: (t.take_hit(7), t.health)[1])(Troll('t', 10))", 7, hidden=True)], hints=["Troll.take_hit calls super().take_hit(n // 2).", "Filter with if e.alive()."]),
        task("advanced", "Notification channels", "Write abstract `Channel` with abstract `send(text)` and an ordinary `send_all(texts)` that returns how many were sent. `EmailChannel` keeps a list of sent texts; `SMSChannel` refuses texts over 20 characters (send returns False instead of True). Print:\n\n```\nEmail sent 3 of 3\nSMS sent 2 of 3\nSMS log: ['Book due', 'Book returned']\n```",
             requirements=["send returns True or False; send_all counts the Trues."], constraints=MOD, starter='TEXTS = ["Book due", "Your reservation is ready to collect", "Book returned"]\n',
             solution='from abc import ABC, abstractmethod\n\n\nclass Channel(ABC):\n    def __init__(self):\n        self.sent = []\n\n    @abstractmethod\n    def send(self, text):\n        pass\n\n    def send_all(self, texts):\n        return sum(1 for t in texts if self.send(t))\n\n\nclass EmailChannel(Channel):\n    def send(self, text):\n        self.sent.append(text)\n        return True\n\n\nclass SMSChannel(Channel):\n    def send(self, text):\n        if len(text) > 20:\n            return False\n        self.sent.append(text)\n        return True\n\n\nTEXTS = ["Book due", "Your reservation is ready to collect", "Book returned"]\nemail, sms = EmailChannel(), SMSChannel()\nprint(f"Email sent {email.send_all(TEXTS)} of {len(TEXTS)}")\nprint(f"SMS sent {sms.send_all(TEXTS)} of {len(TEXTS)}")\nprint("SMS log:", sms.sent)',
             out="Email sent 3 of 3\nSMS sent 2 of 3\nSMS log: ['Book due', 'Book returned']", tests=[T("abstract", "_raises(Channel)", "TypeError", hidden=True), T("send_all only in base", "'send_all' not in vars(SMSChannel)", True, hidden=True)], hints=["sum(1 for t in texts if self.send(t))", "self.sent = [] in Channel's __init__."]),
        task("debugging", "Fix: not enforced", "`Shape` should refuse to be made, but it forgot to inherit from ABC. Fix it:\n\n```\nShape refused\nSquare: 9\n```",
             requirements=["Keep the abstract method."], constraints=MOD, starter='from abc import ABC, abstractmethod\n\n\nclass Shape:\n    @abstractmethod\n    def area(self):\n        pass\n\n\nclass Square(Shape):\n    def __init__(self, side):\n        self.side = side\n\n    def area(self):\n        return self.side ** 2\n\n\ntry:\n    Shape()\n    print("Shape made")\nexcept TypeError:\n    print("Shape refused")\nprint("Square:", Square(3).area())\n',
             solution='from abc import ABC, abstractmethod\n\n\nclass Shape(ABC):\n    @abstractmethod\n    def area(self):\n        pass\n\n\nclass Square(Shape):\n    def __init__(self, side):\n        self.side = side\n\n    def area(self):\n        return self.side ** 2\n\n\ntry:\n    Shape()\n    print("Shape made")\nexcept TypeError:\n    print("Shape refused")\nprint("Square:", Square(3).area())', out="Shape refused\nSquare: 9", hints=["Checking only happens for subclasses of ABC.", "class Shape(ABC):"]),
        task("debugging", "Fix: misspelt method", "`Robot` misspells the abstract method, so it can't be made. Fix the name:\n\n```\nBeep\n```",
             requirements=["Don't change Speaker."], constraints=MOD, starter='from abc import ABC, abstractmethod\n\n\nclass Speaker(ABC):\n    @abstractmethod\n    def speak(self):\n        pass\n\n\nclass Robot(Speaker):\n    def speek(self):\n        return "Beep"\n\n\nprint(Robot().speak())\n',
             solution='from abc import ABC, abstractmethod\n\n\nclass Speaker(ABC):\n    @abstractmethod\n    def speak(self):\n        pass\n\n\nclass Robot(Speaker):\n    def speak(self):\n        return "Beep"\n\n\nprint(Robot().speak())', out="Beep", hints=["The names must match exactly.", "speek → speak"]),
        task("real-world", "Unit converter", "Write abstract `Converter` with abstract `convert(value)` and abstract `units()` (returns e.g. `km -> miles`), and three concrete converters: km→miles (× 0.621371), kg→pounds (× 2.20462) and C→F. Read lines `TYPE VALUE` until `quit`, where TYPE is `distance`, `weight` or `temp`. Print `VALUE FROM = RESULT TO` rounded to 2 places, or `Unknown converter`:\n\n```\nConvert: distance 10\n10.0 km = 6.21 miles\nConvert: temp 100\n100.0 C = 212.0 F\nConvert: speed 5\nUnknown converter\nConvert: weight 3\n3.0 kg = 6.61 lb\nConvert: quit\n```",
             requirements=["Choose the converter object from a dictionary."], constraints=MOD + INP, stdin="distance 10\ntemp 100\nspeed 5\nweight 3\nquit\n", starter="",
             solution='from abc import ABC, abstractmethod\n\n\nclass Converter(ABC):\n    @abstractmethod\n    def convert(self, value):\n        pass\n\n    @abstractmethod\n    def units(self):\n        pass\n\n\nclass KmToMiles(Converter):\n    def convert(self, value):\n        return value * 0.621371\n\n    def units(self):\n        return ("km", "miles")\n\n\nclass KgToPounds(Converter):\n    def convert(self, value):\n        return value * 2.20462\n\n    def units(self):\n        return ("kg", "lb")\n\n\nclass CToF(Converter):\n    def convert(self, value):\n        return value * 9 / 5 + 32\n\n    def units(self):\n        return ("C", "F")\n\n\nCONVERTERS = {"distance": KmToMiles(), "weight": KgToPounds(), "temp": CToF()}\nwhile True:\n    words = input("Convert: ").split()\n    if words == ["quit"]:\n        break\n    if len(words) != 2 or words[0] not in CONVERTERS:\n        print("Unknown converter")\n        continue\n    conv = CONVERTERS[words[0]]\n    value = float(words[1])\n    src, dst = conv.units()\n    print(f"{value} {src} = {round(conv.convert(value), 2)} {dst}")',
             out="Convert: distance 10\n10.0 km = 6.21 miles\nConvert: temp 100\n100.0 C = 212.0 F\nConvert: speed 5\nUnknown converter\nConvert: weight 3\n3.0 kg = 6.61 lb\nConvert: quit", sample_lines=2,
             tests=[T("abstract", "_raises(Converter)", "TypeError", hidden=True), T("all converters", "all(isinstance(c, Converter) for c in CONVERTERS.values())", True, hidden=True)], hints=["units() can return a pair like (\"km\", \"miles\").", "A dictionary maps words to converter objects."]),
    ],
    challenge=challenge("Intermediate", "Exam markers",
        "Write abstract `Marker` with abstract `mark(answer)` returning points, plus an ordinary `total(answers)`. Concrete: `ExactMarker(correct)` (2 points if equal, else 0) and `KeywordMarker(words)` (1 point per keyword found, case-insensitive). Print:\n\n```\nExact: 4\nKeyword: 3\n```",
        requirements=["total only in Marker."], constraints=MOD, starter='ANSWERS = ["Paris", "paris", "Lyon"]\nESSAYS = ["A class holds data", "Objects are made from a CLASS with methods"]\n',
        solution='from abc import ABC, abstractmethod\n\n\nclass Marker(ABC):\n    @abstractmethod\n    def mark(self, answer):\n        pass\n\n    def total(self, answers):\n        return sum(self.mark(a) for a in answers)\n\n\nclass ExactMarker(Marker):\n    def __init__(self, correct):\n        self.correct = correct\n\n    def mark(self, answer):\n        return 2 if answer.lower() == self.correct.lower() else 0\n\n\nclass KeywordMarker(Marker):\n    def __init__(self, words):\n        self.words = words\n\n    def mark(self, answer):\n        text = answer.lower()\n        return sum(1 for w in self.words if w in text)\n\n\nANSWERS = ["Paris", "paris", "Lyon"]\nESSAYS = ["A class holds data", "Objects are made from a CLASS with methods"]\nprint("Exact:", ExactMarker("Paris").total(ANSWERS))\nprint("Keyword:", KeywordMarker(["class", "method"]).total(ESSAYS))',
        out="Exact: 4\nKeyword: 3", tests=[T("abstract", "_raises(Marker)", "TypeError", hidden=True)],
        hints=["Compare in lower case.", "total sums self.mark(a)."]),
)


L10 = lesson(
    title="Magic methods",
    minutes=45,
    objectives=[
        "Give objects readable text with `__str__` and `__repr__`.",
        "Compare objects with `__eq__` and `__lt__`.",
        "Add objects together with `__add__`.",
        "Make objects work with `len()`, indexing and `in`.",
        "Use magic methods where they make code clearer.",
    ],
    intro=P("""
        `print(book)` shows `<__main__.Book object at 0x10f3...>`, which helps no one. And `a == b` is False even when two books have the same title.

        **Magic methods** (also called dunder methods, for their double underscores) let your objects work with Python's built-in operations: `print`, `==`, `<`, `+`, `len`, `[]` and `in`. You've already written one: `__init__`.
    """),
    definition=P("""
        A **magic method** has a special name that Python calls for you when an operation happens:

        ```
        class Book:
            def __init__(self, title):
                self.title = title
            def __str__(self):              # print(book), str(book)
                return f"Book: {self.title}"
            def __eq__(self, other):        # book1 == book2
                return self.title == other.title
        ```
    """),
    why=P("""
        - **Natural code**: `total = a + b` instead of `total = a.add(b)`.
        - **Readable output**: objects print as something meaningful.
        - **Works with Python**: sorted(), max(), in and len() all work on your objects.
    """),
    how=P("""
        1. Decide which operation your object should support.
        2. Write the matching method: `__str__`, `__eq__`, `__lt__`, `__add__`, `__len__`...
        3. Return the right kind of value: text from `__str__`, True/False from `__eq__`, a new object from `__add__`.
        4. Never call them directly: use `print`, `==`, `+`, `len()`.
        5. Only add the ones that make sense for your class.
    """),
    syntax=dict(
        code=D('''
            class Point:
                def __init__(self, x, y):
                    self.x, self.y = x, y
                def __str__(self):
                    return f"({self.x}, {self.y})"
                def __add__(self, other):
                    return Point(self.x + other.x, self.y + other.y)

            print(Point(1, 2) + Point(3, 4))
        '''),
        notes=[
            "The class.",
            "The constructor: also a magic method.",
            "Store both values.",
            "Runs for print() and str().",
            "Return the text to show.",
            "Runs for +.",
            "Return a new Point.",
            "+ calls __add__, print calls __str__: (4, 6).",
        ],
    ),
    explanation=[
        dict(heading="__str__ and __repr__", body=P("""
            - `__str__`: friendly text for users, used by `print()`, `str()` and f-strings.
            - `__repr__`: exact text for programmers, used in lists and the shell. A good repr looks like the code that makes the object: `Book('Wonder')`.

            If there's no `__str__`, Python uses `__repr__`.
        """)),
        dict(heading="Comparisons: __eq__ and __lt__", body=P("""
            ```
            def __eq__(self, other):
                return self.title == other.title
            def __lt__(self, other):
                return self.pages < other.pages
            ```

            `==` calls `__eq__`; `<` calls `__lt__`. With `__lt__`, `sorted()`, `min()` and `max()` work on your objects.
        """)),
        dict(heading="Arithmetic: __add__", body=P("""
            ```
            def __add__(self, other):
                return Money(self.pence + other.pence)
            ```

            Return a **new** object rather than changing self. Others include `__sub__` (-) and `__mul__` (*).
        """)),
        dict(heading="Containers: __len__, __getitem__, __contains__", body=P("""
            ```
            class Shelf:
                def __len__(self):            # len(shelf)
                    return len(self.books)
                def __getitem__(self, i):     # shelf[0]
                    return self.books[i]
                def __contains__(self, b):    # b in shelf
                    return b in self.books
            ```

            With `__getitem__`, a for loop works over your object too.
        """)),
        dict(heading="Using magic methods well", body=P("""
            - Add them only when the meaning is obvious. `a + b` for money is clear; for two users it isn't.
            - Keep them simple and quick.
            - Return `NotImplemented` from `__eq__` or `__add__` when `other` is the wrong type, so Python can try the other side.
        """)),
    ],
    examples=[
        example("__str__ for print", '''
            class Book:
                def __init__(self, title, author):
                    self.title = title
                    self.author = author

                def __str__(self):
                    return f"{self.title} by {self.author}"

            print(Book("Wonder", "R. J. Palacio"))
        ''', "Wonder by R. J. Palacio", [
            "The class.",
            "Constructor.",
            "Title.",
            "Author.",
            "Runs for print.",
            "Friendly text.",
            "print uses __str__.",
        ]),
        example("__repr__ in lists", '''
            class Book:
                def __init__(self, title):
                    self.title = title

                def __repr__(self):
                    return f"Book({self.title!r})"

            shelf = [Book("Holes"), Book("Matilda")]
            print(shelf)
        ''', "[Book('Holes'), Book('Matilda')]", [
            "The class.",
            "Constructor.",
            "Title.",
            "Runs when shown in a list.",
            "Looks like the code that makes it.",
            "A list of books.",
            "Lists use repr for their items.",
        ]),
        example("Equality and sorting", '''
            class Book:
                def __init__(self, title, pages):
                    self.title = title
                    self.pages = pages

                def __eq__(self, other):
                    return self.title == other.title

                def __lt__(self, other):
                    return self.pages < other.pages

            a, b, c = Book("Holes", 272), Book("Holes", 272), Book("Matilda", 240)
            print(a == b, a == c)
            print([x.title for x in sorted([a, c])])
        ''', "True False\n['Matilda', 'Holes']", [
            "The class.",
            "Constructor.",
            "Title.",
            "Pages.",
            "Runs for ==.",
            "Same title means equal.",
            "Runs for <.",
            "Fewer pages comes first.",
            "Three books.",
            "== uses __eq__.",
            "sorted uses __lt__.",
        ]),
        example("Adding objects", '''
            class Money:
                def __init__(self, pence):
                    self.pence = pence

                def __add__(self, other):
                    return Money(self.pence + other.pence)

                def __str__(self):
                    return f"£{self.pence / 100:.2f}"

            print(Money(250) + Money(199))
        ''', "£4.49", [
            "The class.",
            "Constructor.",
            "Store pence.",
            "Runs for +.",
            "A new Money object.",
            "Text for print.",
            "Pounds with 2 places.",
            "+ then print.",
        ]),
        example("A container class", '''
            class Shelf:
                def __init__(self, books):
                    self.books = list(books)

                def __len__(self):
                    return len(self.books)

                def __getitem__(self, i):
                    return self.books[i]

                def __contains__(self, title):
                    return title in self.books

            s = Shelf(["Holes", "Matilda", "Wonder"])
            print(len(s), s[0], "Wonder" in s)
            for title in s:
                print(title.upper())
        ''', "3 Holes True\nHOLES\nMATILDA\nWONDER", [
            "The class.",
            "Constructor.",
            "Keep a copy.",
            "Runs for len().",
            "How many books.",
            "Runs for s[i].",
            "Return that book.",
            "Runs for in.",
            "Is it on the shelf?",
            "A shelf.",
            "len, indexing and in.",
            "__getitem__ makes for loops work too.",
            "Each title.",
        ]),
    ],
    applications=[
        dict(title="Money and measurements", body="Money(250) + Money(100), Distance comparisons."),
        dict(title="Games", body="Vector + Vector for positions; sort players by score."),
        dict(title="Collections", body="A Playlist or Library that works with len(), in and for."),
        dict(title="Debugging", body="A good __repr__ makes lists of objects readable."),
    ],
    comparison=dict(
        title="Common magic methods",
        intro="Which operation calls which method.",
        columns=["You write", "Python calls", "Return"],
        rows=[
            ["print(x), str(x)", "__str__", "text"],
            ["[x], repr(x)", "__repr__", "text"],
            ["x == y", "__eq__", "True or False"],
            ["x < y, sorted()", "__lt__", "True or False"],
            ["x + y", "__add__", "a new object"],
            ["len(x)", "__len__", "an int"],
            ["x[i]", "__getitem__", "the item"],
            ["y in x", "__contains__", "True or False"],
        ],
    ),
    mistakes=[
        mistake("Printing inside __str__", '''
            def __str__(self):
                print(self.title)       # TypeError: __str__ returned non-string
        ''', '''
            def __str__(self):
                return self.title
        ''', "__str__ must return text."),
        mistake("Changing self in __add__", '''
            def __add__(self, other):
                self.pence += other.pence
                return self             # a + b changed a!
        ''', '''
            def __add__(self, other):
                return Money(self.pence + other.pence)
        ''', "Return a new object; leave both sides alone."),
        mistake("Calling magic methods directly", '''
            print(book.__str__())
        ''', '''
            print(book)
        ''', "Let Python call them through the normal operations."),
        mistake("One underscore instead of two", '''
            def _str_(self):            # never called
        ''', '''
            def __str__(self):
        ''', "Two underscores on each side."),
    ],
    best=[
        "Give every class a helpful __repr__ or __str__.",
        "Make __repr__ look like the code that builds the object.",
        "Add operators only when their meaning is obvious.",
        "Return new objects from arithmetic methods.",
        "Use container methods to make collection classes feel like lists.",
    ],
    summary=[
        "__str__ is for users; __repr__ is for programmers.",
        "__eq__ and __lt__ power ==, < and sorting.",
        "__add__ powers +, returning a new object.",
        "__len__, __getitem__ and __contains__ make container classes.",
        "Use magic methods where they make code read naturally.",
    ],
    quiz=[
        output('''
            class P:
                def __init__(self, n):
                    self.n = n
                def __str__(self):
                    return f"P{self.n}"
            print(P(3))
        ''', ["P3", "3", "<__main__.P object>"], 0, "print calls __str__.",
            whys={1: "__str__ adds the P.", 2: "__str__ replaces the default text."}, topic="__str__ and __repr__"),
        output('''
            class V:
                def __init__(self, n):
                    self.n = n
                def __add__(self, other):
                    return V(self.n + other.n)
            print((V(2) + V(5)).n)
        ''', ["7", "25", "Error"], 0, "+ calls __add__, which makes V(7).",
            whys={1: "The numbers are added, not joined.", 2: "__add__ is defined."}, topic="Arithmetic: __add__"),
        output('''
            class Box:
                def __init__(self, items):
                    self.items = items
                def __len__(self):
                    return len(self.items)
                def __contains__(self, x):
                    return x in self.items
            b = Box(["a", "b"])
            print(len(b), "c" in b)
        ''', ["2 False", "2 True", "Error"], 0, "len and in use the magic methods.",
            whys={1: "c isn't in the box.", 2: "Both methods are defined."}, topic="Containers: __len__, __getitem__, __contains__"),
        output('''
            class C:
                def __init__(self, n):
                    self.n = n
                def __lt__(self, other):
                    return self.n < other.n
            print([c.n for c in sorted([C(3), C(1), C(2)])])
        ''', ["[1, 2, 3]", "[3, 1, 2]", "TypeError"], 0, "sorted uses __lt__.",
            whys={1: "The list is sorted.", 2: "__lt__ makes comparing possible."}, topic="Comparisons: __eq__ and __lt__"),
        choice("Which method does `print(obj)` use first?", ["__str__", "__repr__", "__init__", "__print__"], 0,
               "__str__, falling back to __repr__.", whys={1: "Only if there's no __str__.", 2: "That builds the object.", 3: "No such method."}, topic="__str__ and __repr__"),
        choice("When is it a good idea to define `__add__`?", ["When adding two objects has an obvious meaning, like money", "For every class", "Only for classes with __init__", "Never"], 0,
               "Only when + reads naturally.", whys={1: "Most classes don't need it.", 2: "Unrelated.", 3: "It's useful where it fits."}, topic="Using magic methods well"),
        error('''
            class Book:
                def __init__(self, title):
                    self.title = title
                def __str__(self):
                    print(self.title)
            print(str(Book("Holes")))
        ''', 5, "__str__ prints instead of returning text, so it returns None.", raises="TypeError", topic="__str__ and __repr__"),
        blanks("Complete the code so it prints `True`.", '''
            class Card:
                def __init__(self, rank):
                    self.rank = rank
                def ___(self, other):
                    return self.rank == other.rank
            print(Card(5) ___ Card(5))
        ''', ["__eq__", "==", "__lt__", "is"], ["__eq__", "=="], "== calls __eq__.", expect="True", topic="Comparisons: __eq__ and __lt__"),
        match([["__str__", "print(x)"], ["__eq__", "x == y"], ["__add__", "x + y"], ["__len__", "len(x)"]],
              prompt="Match each magic method to the operation that calls it.", topic="Using magic methods well"),
        arrange("Arrange the lines so the program prints `Ana (9)`.", ["class Player:", "    def __init__(self, name, score):", "        self.name, self.score = name, score", "    def __str__(self):", '        return f"{self.name} ({self.score})"', 'print(Player("Ana", 9))'],
                "Class, constructor, __str__, print.", expect="Ana (9)", topic="__str__ and __repr__"),
        write("Write a class `Stack` that stores a list `items` and has `__len__`. Print `len(Stack([1, 2, 3]))`: `3`.", "3", '''
            class Stack:
                def __init__(self, items):
                    self.items = items

                def __len__(self):
                    return len(self.items)

            print(len(Stack([1, 2, 3])))
        ''', "def __len__(self): return len(self.items)", topic="Containers: __len__, __getitem__, __contains__"),
    ],
    tasks=[
        task("easy", "Printable book", "Give `Book` a `__str__` method so each book prints as `TITLE by AUTHOR`:\n\n```\nHoles by Louis Sachar\nMatilda by Roald Dahl\n```",
             requirements=["Use print(book)."], constraints=MOD, starter="class Book:\n    def __init__(self, title, author):\n        self.title = title\n        self.author = author\n\n\nBOOKS = [Book(\"Holes\", \"Louis Sachar\"), Book(\"Matilda\", \"Roald Dahl\")]\n",
             solution='class Book:\n    def __init__(self, title, author):\n        self.title = title\n        self.author = author\n\n    def __str__(self):\n        return f"{self.title} by {self.author}"\n\n\nBOOKS = [Book("Holes", "Louis Sachar"), Book("Matilda", "Roald Dahl")]\nfor book in BOOKS:\n    print(book)', out="Holes by Louis Sachar\nMatilda by Roald Dahl",
             tests=[T("str", "str(Book('A', 'B'))", "A by B", hidden=True)], hints=["def __str__(self):", "Return the text; don't print it."]),
        task("easy", "Readable lists", "Give `Pet` a `__repr__` that looks like `Pet('Rex', 3)`, then print the list:\n\n```\n[Pet('Rex', 3), Pet('Tom', 5)]\n```",
             requirements=["Use !r for the name."], constraints=MOD, starter="class Pet:\n    def __init__(self, name, age):\n        self.name = name\n        self.age = age\n\n\nPETS = [Pet(\"Rex\", 3), Pet(\"Tom\", 5)]\n",
             solution='class Pet:\n    def __init__(self, name, age):\n        self.name = name\n        self.age = age\n\n    def __repr__(self):\n        return f"Pet({self.name!r}, {self.age})"\n\n\nPETS = [Pet("Rex", 3), Pet("Tom", 5)]\nprint(PETS)', out="[Pet('Rex', 3), Pet('Tom', 5)]",
             tests=[T("repr", "repr(Pet('Z', 1))", "Pet('Z', 1)", hidden=True)], hints=["def __repr__(self):", "f\"Pet({self.name!r}, {self.age})\""]),
        task("easy", "Equal points", "Give `Point` an `__eq__` so points with the same x and y are equal:\n\n```\nTrue\nFalse\n```",
             requirements=["Compare both coordinates."], constraints=MOD, starter="class Point:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n\n\n",
             solution='class Point:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n\n    def __eq__(self, other):\n        return self.x == other.x and self.y == other.y\n\n\nprint(Point(1, 2) == Point(1, 2))\nprint(Point(1, 2) == Point(2, 1))', out="True\nFalse",
             tests=[T("eq", "[Point(0, 5) == Point(0, 5), Point(0, 5) == Point(0, 6)]", [True, False], hidden=True)], hints=["def __eq__(self, other):", "Both x and y must match."]),
        task("easy", "Adding money", "Give `Money` an `__add__` that returns a new Money. Add the prices:\n\n```\n£4.49\n£10.00\n```",
             requirements=["Return a new object."], constraints=MOD, starter=MONEY,
             solution=MONEY.rstrip("\n").replace("    def __str__", "    def __add__(self, other):\n        return Money(self.pence + other.pence)\n\n    def __str__") + "\n\n\nprint(Money(250) + Money(199))\nprint(Money(999) + Money(1))",
             out="£4.49\n£10.00", tests=[T("new object", "(lambda a: (a + Money(1)) is not a and a.pence == 5)(Money(5))", True, hidden=True)], hints=["def __add__(self, other):", "return Money(self.pence + other.pence)"]),
        task("easy", "Length of a playlist", "Give `Playlist` a `__len__` method:\n\n```\n3 songs\n```",
             requirements=["Use len(playlist)."], constraints=MOD, starter="class Playlist:\n    def __init__(self, songs):\n        self.songs = list(songs)\n\n\np = Playlist([\"Song A\", \"Song B\", \"Song C\"])\n",
             solution='class Playlist:\n    def __init__(self, songs):\n        self.songs = list(songs)\n\n    def __len__(self):\n        return len(self.songs)\n\n\np = Playlist(["Song A", "Song B", "Song C"])\nprint(len(p), "songs")', out="3 songs",
             tests=[T("len", "len(Playlist([]))", 0, hidden=True)], hints=["def __len__(self):", "return len(self.songs)"]),
        task("intermediate", "Sort by score", "Give `Player` a `__lt__` (by score) and a `__str__` (`NAME: SCORE`). Print the players sorted, and the best:\n\n```\nBo: 5\nAna: 8\nCy: 12\nBest: Cy: 12\n```",
             requirements=["Use sorted() and max() with no key."], constraints=MOD, starter="class Player:\n    def __init__(self, name, score):\n        self.name = name\n        self.score = score\n\n\nPLAYERS = [Player(\"Ana\", 8), Player(\"Bo\", 5), Player(\"Cy\", 12)]\n",
             solution='class Player:\n    def __init__(self, name, score):\n        self.name = name\n        self.score = score\n\n    def __lt__(self, other):\n        return self.score < other.score\n\n    def __str__(self):\n        return f"{self.name}: {self.score}"\n\n\nPLAYERS = [Player("Ana", 8), Player("Bo", 5), Player("Cy", 12)]\nfor p in sorted(PLAYERS):\n    print(p)\nprint("Best:", max(PLAYERS))',
             out="Bo: 5\nAna: 8\nCy: 12\nBest: Cy: 12", tests=[T("no key", "'key=' not in _SOURCE", True, hidden=True), T("lt", "Player('a', 1) < Player('b', 2)", True, hidden=True)], hints=["def __lt__(self, other): return self.score < other.score", "max() also uses comparisons."]),
        task("intermediate", "Vectors", "Write `Vector(x, y)` with `__add__`, `__sub__`, `__eq__` and `__repr__` (`Vector(1, 2)`). Print:\n\n```\nVector(4, 6)\nVector(-2, -2)\nTrue\n```",
             requirements=["Arithmetic returns new Vectors."], constraints=MOD, starter="",
             solution='class Vector:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n\n    def __add__(self, other):\n        return Vector(self.x + other.x, self.y + other.y)\n\n    def __sub__(self, other):\n        return Vector(self.x - other.x, self.y - other.y)\n\n    def __eq__(self, other):\n        return self.x == other.x and self.y == other.y\n\n    def __repr__(self):\n        return f"Vector({self.x}, {self.y})"\n\n\na, b = Vector(1, 2), Vector(3, 4)\nprint(a + b)\nprint(a - b)\nprint(a + b - b == a)',
             out="Vector(4, 6)\nVector(-2, -2)\nTrue", tests=[T("ops", "[repr(Vector(5, 5) - Vector(1, 2)), Vector(0, 0) == Vector(0, 1)]", ["Vector(4, 3)", False], hidden=True)], hints=["__sub__ works like __add__ with minus.", "__repr__ returns the text."]),
        task("intermediate", "Bookshelf container", "Write `Shelf` with `add(title)`, `__len__`, `__getitem__` and `__contains__`. Print:\n\n```\n3 books\nFirst: Holes\nHas Wonder: True\nHas Dune: False\n- Holes\n- Matilda\n- Wonder\n```",
             requirements=["The for loop runs over the shelf itself."], constraints=MOD, starter="",
             solution='class Shelf:\n    def __init__(self):\n        self.books = []\n\n    def add(self, title):\n        self.books.append(title)\n\n    def __len__(self):\n        return len(self.books)\n\n    def __getitem__(self, i):\n        return self.books[i]\n\n    def __contains__(self, title):\n        return title in self.books\n\n\nshelf = Shelf()\nfor t in ["Holes", "Matilda", "Wonder"]:\n    shelf.add(t)\nprint(len(shelf), "books")\nprint("First:", shelf[0])\nprint("Has Wonder:", "Wonder" in shelf)\nprint("Has Dune:", "Dune" in shelf)\nfor title in shelf:\n    print("-", title)',
             out="3 books\nFirst: Holes\nHas Wonder: True\nHas Dune: False\n- Holes\n- Matilda\n- Wonder", tests=[T("container", "(lambda s: (s.add('x'), [len(s), s[-1], 'x' in s])[1])(Shelf())", [1, "x", True], hidden=True)], hints=["__getitem__ returns self.books[i].", "for loops use __getitem__ when there's no __iter__."]),
        task("intermediate", "Time durations", "Write `Duration(minutes)` with `__add__`, `__lt__` and `__str__` (`Hh MMm`). Add the durations and print the longest:\n\n```\nTotal: 3h 05m\nLongest: 1h 50m\n```",
             requirements=["Use sum with a start value of Duration(0)."], constraints=MOD, starter="TIMES = [45, 110, 30]\n",
             solution='class Duration:\n    def __init__(self, minutes):\n        self.minutes = minutes\n\n    def __add__(self, other):\n        return Duration(self.minutes + other.minutes)\n\n    def __lt__(self, other):\n        return self.minutes < other.minutes\n\n    def __str__(self):\n        return f"{self.minutes // 60}h {self.minutes % 60:02}m"\n\n\nTIMES = [45, 110, 30]\ndurations = [Duration(m) for m in TIMES]\nprint("Total:", sum(durations, Duration(0)))\nprint("Longest:", max(durations))',
             out="Total: 3h 05m\nLongest: 1h 50m", tests=[T("str", "str(Duration(5) + Duration(60))", "1h 05m", hidden=True)], hints=["sum(durations, Duration(0)) starts from a Duration.", "minutes // 60 and minutes % 60."]),
        task("intermediate", "Wrong types", "Make `Money.__eq__` and `__add__` return `NotImplemented` when `other` isn't Money, so `Money(5) == 5` is False and `Money(5) + 5` raises TypeError:\n\n```\nTrue\nFalse\nTypeError\n```",
             requirements=["Use isinstance(other, Money)."], constraints=MOD, starter="class Money:\n    def __init__(self, pence):\n        self.pence = pence\n\n\n",
             solution='class Money:\n    def __init__(self, pence):\n        self.pence = pence\n\n    def __eq__(self, other):\n        if not isinstance(other, Money):\n            return NotImplemented\n        return self.pence == other.pence\n\n    def __add__(self, other):\n        if not isinstance(other, Money):\n            return NotImplemented\n        return Money(self.pence + other.pence)\n\n\nprint(Money(5) == Money(5))\nprint(Money(5) == 5)\ntry:\n    Money(5) + 5\nexcept TypeError as e:\n    print(type(e).__name__)',
             out="True\nFalse\nTypeError", tests=[T("add", "(Money(2) + Money(3)).pence", 5, hidden=True), T("NotImplemented", "_SOURCE.count('NotImplemented') >= 2", True, hidden=True)], hints=["return NotImplemented (not raise).", "Python then gives False for == and TypeError for +."]),
        task("advanced", "Fractions", "Write `Fraction(top, bottom)` that always stores the simplest form (use math.gcd), with `__add__`, `__mul__`, `__eq__` and `__str__` (`3/4`; whole numbers print as just the number). Print:\n\n```\n1/2 + 1/3 = 5/6\n2/3 * 3/4 = 1/2\n1/2 + 1/2 = 1\n2/4 == 1/2: True\n```",
             requirements=["Simplify in __init__."], constraints=MOD, starter="import math\n\n\n",
             solution='import math\n\n\nclass Fraction:\n    def __init__(self, top, bottom):\n        g = math.gcd(top, bottom)\n        self.top = top // g\n        self.bottom = bottom // g\n\n    def __add__(self, other):\n        return Fraction(self.top * other.bottom + other.top * self.bottom, self.bottom * other.bottom)\n\n    def __mul__(self, other):\n        return Fraction(self.top * other.top, self.bottom * other.bottom)\n\n    def __eq__(self, other):\n        return self.top == other.top and self.bottom == other.bottom\n\n    def __str__(self):\n        if self.bottom == 1:\n            return str(self.top)\n        return f"{self.top}/{self.bottom}"\n\n\nhalf, third = Fraction(1, 2), Fraction(1, 3)\nprint(f"{half} + {third} = {half + third}")\nprint(f"{Fraction(2, 3)} * {Fraction(3, 4)} = {Fraction(2, 3) * Fraction(3, 4)}")\nprint(f"{half} + {half} = {half + half}")\nprint(f"2/4 == 1/2: {Fraction(2, 4) == half}")',
             out="1/2 + 1/3 = 5/6\n2/3 * 3/4 = 1/2\n1/2 + 1/2 = 1\n2/4 == 1/2: True", tests=[T("simplest", "[Fraction(6, 8).top, Fraction(6, 8).bottom, str(Fraction(10, 5))]", [3, 4, "2"], hidden=True)], hints=["g = math.gcd(top, bottom)", "a/b + c/d = (a*d + c*b) / (b*d)"]),
        task("advanced", "Shopping basket", "Write `Basket` with `add(item, price)`, `__len__`, `__contains__` (by item name), `__getitem__` (by item name, returns the price; KeyError if missing), `__add__` (a new basket with both baskets' items) and `__str__`. Print:\n\n```\nBasket: tea £1.50, cake £2.75\nBasket: soup £3.20\nBasket: tea £1.50, cake £2.75, soup £3.20\n3 items, has soup: True, cake costs 2.75\n```",
             requirements=["Adding baskets doesn't change either one."], constraints=MOD, starter="",
             solution='class Basket:\n    def __init__(self):\n        self.items = {}\n\n    def add(self, item, price):\n        self.items[item] = price\n\n    def __len__(self):\n        return len(self.items)\n\n    def __contains__(self, item):\n        return item in self.items\n\n    def __getitem__(self, item):\n        return self.items[item]\n\n    def __add__(self, other):\n        result = Basket()\n        result.items = {**self.items, **other.items}\n        return result\n\n    def __str__(self):\n        return "Basket: " + ", ".join(f"{i} £{p:.2f}" for i, p in self.items.items())\n\n\na, b = Basket(), Basket()\na.add("tea", 1.5)\na.add("cake", 2.75)\nb.add("soup", 3.2)\nboth = a + b\nprint(a)\nprint(b)\nprint(both)\nprint(f"{len(both)} items, has soup: {\'soup\' in both}, cake costs {both[\'cake\']}")',
             out="Basket: tea £1.50, cake £2.75\nBasket: soup £3.20\nBasket: tea £1.50, cake £2.75, soup £3.20\n3 items, has soup: True, cake costs 2.75", tests=[T("unchanged", "len(a)", 2, hidden=True), T("missing", "_raises(lambda: both['jam'])", "KeyError", hidden=True)], hints=["{**self.items, **other.items} merges two dictionaries.", "__getitem__ returns self.items[item]."]),
        task("advanced", "Grade book", "Write `Grades(name)` with `add(score)`, `__len__`, `__getitem__`, `__lt__` (by average) and `__str__` (`NAME: AVG over N`; average to 1 place). Print students sorted by average and the top one:\n\n```\nBo: 61.0 over 2\nAna: 74.3 over 3\nCy: 88.5 over 2\nTop: Cy\nAna's first score: 70\n```",
             requirements=["sorted() with no key."], constraints=MOD, starter='SCORES = {"Ana": [70, 81, 72], "Bo": [55, 67], "Cy": [90, 87]}\n',
             solution='class Grades:\n    def __init__(self, name):\n        self.name = name\n        self.scores = []\n\n    def add(self, score):\n        self.scores.append(score)\n\n    def average(self):\n        return round(sum(self.scores) / len(self.scores), 1)\n\n    def __len__(self):\n        return len(self.scores)\n\n    def __getitem__(self, i):\n        return self.scores[i]\n\n    def __lt__(self, other):\n        return self.average() < other.average()\n\n    def __str__(self):\n        return f"{self.name}: {self.average()} over {len(self)}"\n\n\nSCORES = {"Ana": [70, 81, 72], "Bo": [55, 67], "Cy": [90, 87]}\nstudents = []\nfor name, scores in SCORES.items():\n    g = Grades(name)\n    for s in scores:\n        g.add(s)\n    students.append(g)\nfor g in sorted(students):\n    print(g)\nprint("Top:", max(students).name)\nprint("Ana\'s first score:", students[0][0])',
             out="Bo: 61.0 over 2\nAna: 74.3 over 3\nCy: 88.5 over 2\nTop: Cy\nAna's first score: 70", tests=[T("no key", "'key=' not in _SOURCE", True, hidden=True), T("str", "(lambda g: (g.add(10), g.add(20), str(g))[2])(Grades('Z'))", "Z: 15.0 over 2", hidden=True)], hints=["len(self) inside __str__ uses __len__.", "__lt__ compares averages."]),
        task("debugging", "Fix: __str__ prints", "`__str__` prints instead of returning, so `print(card)` crashes. Fix it:\n\n```\nAce of Spades\n```",
             requirements=["Keep print(card)."], constraints=MOD, starter='class Card:\n    def __init__(self, rank, suit):\n        self.rank = rank\n        self.suit = suit\n\n    def __str__(self):\n        print(f"{self.rank} of {self.suit}")\n\n\ncard = Card("Ace", "Spades")\nprint(card)\n',
             solution='class Card:\n    def __init__(self, rank, suit):\n        self.rank = rank\n        self.suit = suit\n\n    def __str__(self):\n        return f"{self.rank} of {self.suit}"\n\n\ncard = Card("Ace", "Spades")\nprint(card)', out="Ace of Spades", hints=["__str__ must return a string.", "Change print(...) to return ..."]),
        task("debugging", "Fix: __add__ changes self", "`__add__` changes the left-hand object, so `a` is wrong after `a + b`. Make it return a new object instead:\n\n```\nTotal: 7\na is still 3\n```",
             requirements=["Return a new Score."], constraints=MOD, starter='class Score:\n    def __init__(self, points):\n        self.points = points\n\n    def __add__(self, other):\n        self.points += other.points\n        return self\n\n\na, b = Score(3), Score(4)\ntotal = a + b\nprint("Total:", total.points)\nprint("a is still", a.points)\n',
             solution='class Score:\n    def __init__(self, points):\n        self.points = points\n\n    def __add__(self, other):\n        return Score(self.points + other.points)\n\n\na, b = Score(3), Score(4)\ntotal = a + b\nprint("Total:", total.points)\nprint("a is still", a.points)', out="Total: 7\na is still 3", hints=["Don't change self.points.", "return Score(self.points + other.points)"]),
        task("real-world", "Recipe scaler", "Write `Ingredient(name, amount, unit)` with `__mul__` (scale by a number, rounding to 1 place) and `__str__` (`AMOUNT UNIT NAME`), and `Recipe(name)` with `add(...)`, `__len__`, `__mul__` (scales every ingredient into a new recipe) and `__str__`. Ask how many servings (the recipe serves 2) and print the scaled recipe:\n\n```\nServings: 5\nPancakes (5 servings, 3 ingredients)\n250.0 g flour\n2.5 eggs\n375.0 ml milk\n```",
             requirements=["Scaling makes new objects."], constraints=MOD + INP, stdin="5\n", starter="",
             solution='class Ingredient:\n    def __init__(self, name, amount, unit):\n        self.name = name\n        self.amount = amount\n        self.unit = unit\n\n    def __mul__(self, factor):\n        return Ingredient(self.name, round(self.amount * factor, 1), self.unit)\n\n    def __str__(self):\n        if self.unit:\n            return f"{self.amount} {self.unit} {self.name}"\n        return f"{self.amount} {self.name}"\n\n\nclass Recipe:\n    def __init__(self, name, servings):\n        self.name = name\n        self.servings = servings\n        self.ingredients = []\n\n    def add(self, name, amount, unit=""):\n        self.ingredients.append(Ingredient(name, amount, unit))\n\n    def __len__(self):\n        return len(self.ingredients)\n\n    def __mul__(self, factor):\n        result = Recipe(self.name, round(self.servings * factor))\n        result.ingredients = [i * factor for i in self.ingredients]\n        return result\n\n    def __str__(self):\n        lines = [f"{self.name} ({self.servings} servings, {len(self)} ingredients)"]\n        return "\\n".join(lines + [str(i) for i in self.ingredients])\n\n\npancakes = Recipe("Pancakes", 2)\npancakes.add("flour", 100, "g")\npancakes.add("eggs", 1)\npancakes.add("milk", 150, "ml")\nservings = int(input("Servings: "))\nprint(pancakes * (servings / pancakes.servings))',
             out="Servings: 5\nPancakes (5 servings, 3 ingredients)\n250.0 g flour\n2.5 eggs\n375.0 ml milk", sample_lines=2,
             tests=[T("one", "run_program('1\\n').split(chr(10))[1:3]", ["Pancakes (1 servings, 3 ingredients)", "50.0 g flour"], hidden=True), T("unchanged", "str(pancakes.ingredients[0])", "100 g flour", hidden=True)], hints=["Recipe.__mul__ builds a new Recipe.", "Scale by servings / 2."]),
    ],
    challenge=challenge("Intermediate", "Temperature readings",
        "Write `Reading(celsius)` with `__str__` (`21.5°C`), `__lt__` and `__eq__`, and `__add__`/`__truediv__` so `sum(readings, Reading(0)) / len(readings)` gives the average Reading (rounded to 1 place). Print:\n\n```\nLowest: 12.0°C\nHighest: 21.5°C\nAverage: 17.1°C\nSame: True\n```",
        requirements=["min, max and sum work with no key."], constraints=MOD, starter="TEMPS = [18.0, 12.0, 21.5, 17.0]\n",
        solution='class Reading:\n    def __init__(self, celsius):\n        self.celsius = celsius\n\n    def __str__(self):\n        return f"{self.celsius}°C"\n\n    def __lt__(self, other):\n        return self.celsius < other.celsius\n\n    def __eq__(self, other):\n        return self.celsius == other.celsius\n\n    def __add__(self, other):\n        return Reading(self.celsius + other.celsius)\n\n    def __truediv__(self, n):\n        return Reading(round(self.celsius / n, 1))\n\n\nTEMPS = [18.0, 12.0, 21.5, 17.0]\nreadings = [Reading(t) for t in TEMPS]\nprint("Lowest:", min(readings))\nprint("Highest:", max(readings))\nprint("Average:", sum(readings, Reading(0)) / len(readings))\nprint("Same:", Reading(12.0) == min(readings))',
        out="Lowest: 12.0°C\nHighest: 21.5°C\nAverage: 17.1°C\nSame: True", tests=[T("div", "str(Reading(9) / 2)", "4.5°C", hidden=True)],
        hints=["__truediv__ runs for /.", "sum needs a start value: Reading(0)."]),
)

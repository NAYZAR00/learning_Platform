"""Module 13 assessments: the exam pool, the practical programming test and the module project.

Each exam attempt draws EXAM_SIZE questions from EXAM, spread across the
lessons; `lesson` says which lesson a question tests (for weak-topic reports)."""
from lib import *

EXAM_SIZE = 20

def q(lesson, question):
    question["lesson"] = lesson
    return question

EXAM = [
    # ---- Lesson 1: Classes
    q(1, output('''
        class Shop:
            name = "Corner Shop"
            opens = 9
        print(Shop.name, Shop.opens + 8)
    ''', ["Corner Shop 17", "Corner Shop 98", "Shop 17"], 0, "Class attributes are read with ClassName.attribute.",
        whys={1: "opens is a number, so + adds.", 2: "Shop.name is the attribute's value."}, topic="Class attributes")),
    q(1, choice("What is a class?", ["A blueprint that describes a kind of object", "A single object", "A list of functions", "A type of loop"], 0,
        "Objects are made from it.", whys={1: "Objects are made from classes.", 2: "It can hold data and behaviour.", 3: "Unrelated."}, topic="What a class is")),
    q(1, choice("Which class name follows Python's naming style?", ["LibraryBook", "library_book", "libraryBook", "LIBRARY_BOOK"], 0,
        "Classes use CapitalisedWords (PascalCase).", whys={1: "That's the style for functions and variables.", 2: "Each word starts with a capital, including the first.", 3: "Capitals are for constants."}, topic="Naming classes")),
    q(1, output('''
        class Pet:
            pass
        print(type(Pet()).__name__, type(Pet).__name__)
    ''', ["Pet type", "Pet Pet", "object type"], 0, "An object's type is its class; a class's type is type.",
        whys={1: "A class itself is of type type.", 2: "The object's type is Pet."}, topic="Classes as types")),
    # ---- Lesson 2: Objects
    q(2, output('''
        class Pet:
            pass
        a = Pet()
        b = Pet()
        a.name = "Rex"
        print(hasattr(a, "name"), hasattr(b, "name"))
    ''', ["True False", "True True", "False False"], 0, "Attributes added to one object don't appear on another.",
        whys={1: "Only a got a name.", 2: "a.name was set."}, topic="Adding attributes to an object")),
    q(2, output('''
        class Pet:
            pass
        a = Pet()
        b = a
        c = Pet()
        print(a is b, a is c)
    ''', ["True False", "False False", "True True"], 0, "b is another name for a; c is a separate object.",
        whys={1: "b refers to the same object as a.", 2: "c was made separately."}, topic="Identity and is")),
    q(2, error('''
        class Pet:
            pass
        rex = Pet()
        rex.name = "Rex"
        tom = Pet()
        print(tom.name)
    ''', 5, "Only rex was given a name; tom has none.", raises="AttributeError", topic="Each object is separate")),
    q(2, choice("What does `isinstance(rex, Pet)` check?", ["Whether rex was made from Pet (or a child of Pet)", "Whether rex and Pet are the same object", "Whether Pet has an attribute rex", "Whether rex is a class"], 0,
        "It checks an object's class.", whys={1: "That would be is.", 2: "That would be hasattr.", 3: "It checks the object's class."}, topic="isinstance() and type()")),
    # ---- Lesson 3: Constructors
    q(3, output('''
        class Pet:
            def __init__(self, name, age=1):
                self.name = name
                self.age = age
        p = Pet("Rex")
        print(p.name, p.age)
    ''', ["Rex 1", "Rex None", "TypeError"], 0, "age uses its default value.",
        whys={1: "The default is 1.", 2: "age has a default, so one argument is enough."}, topic="Parameters and defaults")),
    q(3, error('''
        class Pet:
            def __init__(self, name):
                self.name = name
        rex = Pet()
        print(rex.name)
    ''', 3, "__init__ needs a name, but none was given.", raises="TypeError", topic="__init__")),
    q(3, output('''
        class Score:
            def __init__(self, points):
                if points < 0:
                    raise ValueError("negative")
                self.points = points
        try:
            Score(-3)
        except ValueError as e:
            print("Refused:", e)
    ''', ["Refused: negative", "-3", "Nothing"], 0, "__init__ can refuse bad values by raising.",
        whys={1: "The object is never made.", 2: "The except prints."}, topic="Checking values in __init__")),
    q(3, blanks("Complete the code so it prints `Ana 9`.", '''
        class Player:
            def ___(self, name, score):
                ___.name = name
                self.score = score
        p = Player("Ana", 9)
        print(p.name, p.score)
    ''', ["__init__", "self", "init", "Player"], ["__init__", "self"], "The constructor is __init__, and attributes go on self.", expect="Ana 9", topic="self")),
    q(3, output('''
        class Pet:
            def __init__(self, name, kind):
                self.name = name
                self.kind = kind
        rows = [("Rex", "dog"), ("Tom", "cat")]
        pets = [Pet(n, k) for n, k in rows]
        print(len(pets), pets[1].kind)
    ''', ["2 cat", "2 dog", "1 cat"], 0, "One object per row.",
        whys={1: "pets[1] is Tom.", 2: "There are two rows."}, topic="Building objects from data")),
    # ---- Lesson 4: Attributes
    q(4, output('''
        class Student:
            school = "Hillside"
            def __init__(self, name):
                self.name = name
        a = Student("Ana")
        a.school = "Oakwood"
        print(a.school, Student.school, Student("Bo").school)
    ''', ["Oakwood Hillside Hillside", "Oakwood Oakwood Oakwood", "Hillside Hillside Hillside"], 0, "Assigning on an object makes an instance attribute that hides the class one.",
        whys={1: "Only a's own attribute changed.", 2: "a now has its own school."}, topic="Class and instance attributes")),
    q(4, output('''
        class Pet:
            def __init__(self, name):
                self.name = name
        p = Pet("Rex")
        setattr(p, "age", 3)
        print(getattr(p, "age"), getattr(p, "colour", "unknown"))
    ''', ["3 unknown", "3 None", "AttributeError"], 0, "getattr's third argument is the default.",
        whys={1: "The default given is 'unknown'.", 2: "A default stops the error."}, topic="getattr, setattr and hasattr")),
    q(4, output('''
        class Pet:
            def __init__(self, name, age):
                self.name = name
                self.age = age
        print(vars(Pet("Rex", 3)))
    ''', ["{'name': 'Rex', 'age': 3}", "['name', 'age']", "Pet('Rex', 3)"], 0, "vars() gives the object's attribute dictionary.",
        whys={1: "It's a dictionary, not a list.", 2: "That would need __repr__."}, topic="vars() and __dict__")),
    q(4, match([["self.name = name", "An instance attribute"], ["school = \"Hillside\" (in the class body)", "A class attribute"], ["p.age += 1", "Changing an attribute"], ["hasattr(p, \"age\")", "Checking an attribute exists"]],
        prompt="Match each line to what it is.", topic="Instance attributes")),
    # ---- Lesson 5: Methods
    q(5, output('''
        class Counter:
            def __init__(self):
                self.n = 0
            def add(self, k=1):
                self.n += k
                return self.n
        c = Counter()
        c.add()
        print(c.add(4))
    ''', ["5", "4", "1"], 0, "The first call makes it 1, the second adds 4.",
        whys={1: "n was already 1.", 2: "The second call adds 4."}, topic="Methods that change the object")),
    q(5, output('''
        class Rect:
            def __init__(self, w, h):
                self.w, self.h = w, h
            def area(self):
                return self.w * self.h
            def describe(self):
                return f"{self.w}x{self.h}={self.area()}"
        print(Rect(2, 5).describe())
    ''', ["2x5=10", "2x5=area", "Error"], 0, "describe calls area through self.",
        whys={1: "area() is called.", 2: "self.area() works inside the class."}, topic="Methods calling methods")),
    q(5, error('''
        class Rect:
            def __init__(self, w, h):
                self.w, self.h = w, h
            def area(self):
                return w * h
        print(Rect(2, 3).area())
    ''', 4, "w and h must be read as self.w and self.h.", raises="NameError", topic="self in methods")),
    q(5, arrange("Arrange the lines so the program prints `9`.", ["class Square:", "    def __init__(self, side):", "        self.side = side", "    def area(self):", "        return self.side ** 2", "print(Square(3).area())"],
        "Class, constructor, method, call.", expect="9", topic="Defining methods")),
    # ---- Lesson 6: Inheritance
    q(6, output('''
        class Animal:
            def __init__(self, name):
                self.name = name
            def speak(self):
                return "..."
            def describe(self):
                return f"{self.name}: {self.speak()}"
        class Cow(Animal):
            def speak(self):
                return "Moo"
        print(Cow("Daisy").describe(), Animal("X").describe())
    ''', ["Daisy: Moo X: ...", "Daisy: ... X: ...", "Daisy: Moo X: Moo"], 0, "describe uses each object's own speak.",
        whys={1: "Cow overrides speak.", 2: "Animal keeps its own version."}, topic="Overriding methods")),
    q(6, output('''
        class Employee:
            def __init__(self, pay):
                self.pay = pay
            def total(self):
                return self.pay
        class Manager(Employee):
            def total(self):
                return super().total() + 100
        print(Manager(500).total())
    ''', ["600", "500", "100"], 0, "super().total() gives 500, plus 100.",
        whys={1: "The bonus is added.", 2: "The parent's pay is included."}, topic="super()")),
    q(6, output('''
        class A:
            pass
        class B(A):
            pass
        class C(B):
            pass
        print(issubclass(C, A), isinstance(B(), C))
    ''', ["True False", "True True", "False False"], 0, "C is a grandchild of A; a B isn't a C.",
        whys={1: "B is the parent of C, not a child.", 2: "Inheritance passes down the chain."}, topic="isinstance and issubclass")),
    q(6, choice("Which pair suits inheritance?", ["Book is a kind of LibraryItem", "Library has Books", "Car has an Engine", "Order has OrderLines"], 0,
        "Inheritance models is-a.", whys={1: "That's has-a.", 2: "That's has-a.", 3: "That's has-a."}, topic="When to inherit")),
    # ---- Lesson 7: Encapsulation
    q(7, output('''
        class Temp:
            def __init__(self, c):
                self.c = c
            @property
            def c(self):
                return self._c
            @c.setter
            def c(self, value):
                self._c = max(-50, min(50, value))
        t = Temp(80)
        t.c = t.c - 100
        print(t.c)
    ''', ["-50", "-20", "80"], 0, "The setter clamps 80 to 50, then 50 - 100 = -50.",
        whys={1: "The constructor already clamped it to 50.", 2: "Every assignment goes through the setter."}, topic="Validation with setters")),
    q(7, output('''
        class Safe:
            def __init__(self):
                self.__code = 42
        s = Safe()
        print(hasattr(s, "__code"), s._Safe__code)
    ''', ["False 42", "True 42", "AttributeError"], 0, "Two underscores make Python rename the attribute to _Safe__code.",
        whys={1: "__code is stored under a new name.", 2: "The mangled name works."}, topic="Name mangling")),
    q(7, error('''
        class Acc:
            def __init__(self):
                self._balance = 10
            @property
            def balance(self):
                return self._balance
        a = Acc()
        a.balance = 99
    ''', 7, "balance has no setter, so it's read-only.", raises="AttributeError", topic="@property")),
    q(7, choice("What does a leading underscore, as in `self._total`, tell other programmers?", ["It's internal: use the class's methods instead", "It can never be read", "It's a constant", "It belongs to the parent class"], 0,
        "A convention, not a lock.", whys={1: "Python still allows reading it.", 2: "Constants use capitals.", 3: "Unrelated."}, topic="Public and private by convention")),
    # ---- Lesson 8: Polymorphism
    q(8, output('''
        class Car:
            def wheels(self):
                return 4
        class Bike:
            def wheels(self):
                return 2
        print(sum(v.wheels() for v in [Car(), Bike(), Bike()]))
    ''', ["8", "6", "TypeError"], 0, "Each object answers with its own wheels().",
        whys={1: "4 + 2 + 2 = 8.", 2: "Both classes have wheels()."}, topic="Mixed collections")),
    q(8, output('''
        class Duck:
            def sound(self):
                return "Quack"
        class Phone:
            def sound(self):
                return "Ring"
        def noise(x):
            return x.sound().lower()
        print(noise(Duck()), noise(Phone()))
    ''', ["quack ring", "Quack Ring", "Error"], 0, "Duck typing: noise only needs a sound() method.",
        whys={1: "noise lower-cases the sound.", 2: "Python doesn't check the class."}, topic="Duck typing")),
    q(8, blanks("Complete the code so it prints `16 3.14`.", '''
        import math
        class Square:
            def __init__(self, s):
                self.s = s
            def area(self):
                return self.s ** 2
        class Circle:
            def __init__(self, r):
                self.r = r
            def ___(self):
                return round(math.pi * self.r ** 2, 2)
        print(*[shape.___() for shape in [Square(4), Circle(1)]])
    ''', ["area", "area", "size", "pi"], ["area", "area"], "Both classes share the method name area.", expect="16 3.14", topic="Same method, different classes")),
    q(8, choice("Why is `for s in shapes: total += s.area()` better than checking each shape's type?", ["New shape classes work without changing the loop", "It's the only way Python allows", "It makes the shapes faster", "It stops errors in every case"], 0,
        "Polymorphism keeps code open to new classes.", whys={1: "Type checks are allowed, just clumsy.", 2: "Speed isn't the point.", 3: "A shape without area() still fails."}, topic="Polymorphic functions")),
    # ---- Lesson 9: Abstraction
    q(9, output('''
        from abc import ABC, abstractmethod
        class Shape(ABC):
            @abstractmethod
            def area(self):
                pass
        class Sq(Shape):
            def area(self):
                return 4
        for cls in [Sq, Shape]:
            try:
                print(cls().area())
            except TypeError:
                print("abstract")
    ''', ["4\nabstract", "4\n4", "abstract\nabstract"], 0, "Sq is concrete; Shape can't be made.",
        whys={1: "Shape is abstract.", 2: "Sq writes area, so it can be made."}, topic="Concrete subclasses")),
    q(9, error('''
        from abc import ABC, abstractmethod
        class Store(ABC):
            @abstractmethod
            def save(self, x):
                pass
            @abstractmethod
            def load(self):
                pass
        class Memory(Store):
            def save(self, x):
                self.x = x
        m = Memory()
    ''', 11, "Memory doesn't write load, so it's still abstract.", raises="TypeError", topic="Abstract methods")),
    q(9, choice("Which line makes a method that every concrete child must write?", ["@abstractmethod", "@property", "super().__init__()", "class Base:"], 0,
        "abstractmethod marks it as required.", whys={1: "That makes a property.", 2: "That calls the parent's constructor.", 3: "That alone enforces nothing."}, topic="The abc module")),
    q(9, choice("What is abstraction?", ["Exposing what an object does while hiding how it does it", "Copying attributes between objects", "Sorting a list of objects", "Giving every class two parents"], 0,
        "Users see a simple interface.", whys={1: "Unrelated.", 2: "Unrelated.", 3: "Unrelated."}, topic="What abstraction means")),
    # ---- Lesson 10: Magic methods
    q(10, output('''
        class Book:
            def __init__(self, title):
                self.title = title
            def __repr__(self):
                return f"Book({self.title!r})"
            def __str__(self):
                return self.title
        b = Book("Holes")
        print(b, [b])
    ''', ["Holes [Book('Holes')]", "Holes [Holes]", "Book('Holes') [Book('Holes')]"], 0, "print uses __str__; lists show their items with __repr__.",
        whys={1: "Lists use repr.", 2: "print uses __str__ first."}, topic="__str__ and __repr__")),
    q(10, output('''
        class Money:
            def __init__(self, p):
                self.p = p
            def __add__(self, other):
                return Money(self.p + other.p)
            def __lt__(self, other):
                return self.p < other.p
        items = [Money(5), Money(2), Money(9)]
        print((items[0] + items[1]).p, max(items).p)
    ''', ["7 9", "52 9", "7 5"], 0, "+ uses __add__; max uses __lt__.",
        whys={1: "The values are numbers.", 2: "max finds 9."}, topic="Arithmetic: __add__")),
    q(10, output('''
        class Deck:
            def __init__(self):
                self.cards = ["A", "K", "Q"]
            def __len__(self):
                return len(self.cards)
            def __getitem__(self, i):
                return self.cards[i]
        d = Deck()
        print(len(d), d[-1], "K" in d)
    ''', ["3 Q True", "3 A True", "TypeError"], 0, "With __getitem__, in works by looping over the items.",
        whys={1: "d[-1] is the last card.", 2: "__getitem__ makes in work even without __contains__."}, topic="Containers: __len__, __getitem__, __contains__")),
    q(10, choice("Which comparison method lets `sorted()` order your objects?", ["__lt__", "__eq__", "__str__", "__len__"], 0,
        "Sorting compares with <.", whys={1: "== isn't enough to order.", 2: "That's for text.", 3: "That's for len()."}, topic="Comparisons: __eq__ and __lt__")),
    # ---- Lesson 11: Composition
    q(11, output('''
        class Engine:
            def start(self):
                return "on"
        class Car:
            def __init__(self, engine):
                self.engine = engine
            def start(self):
                return "Car " + self.engine.start()
        print(Car(Engine()).start())
    ''', ["Car on", "on", "Car"], 0, "The car delegates to the engine it was given.",
        whys={1: "Car adds its own word.", 2: "The engine's answer is included."}, topic="Delegation")),
    q(11, output('''
        class Item:
            def __init__(self, price):
                self.price = price
        class Basket:
            items = []
            def add(self, item):
                self.items.append(item)
        a, b = Basket(), Basket()
        a.add(Item(3))
        print(len(b.items))
    ''', ["1", "0", "Error"], 0, "items is a class attribute, so every basket shares one list.",
        whys={1: "The list belongs to the class, not each basket.", 2: "The code runs."}, topic="Lists of objects")),
    q(11, match([["A Library has Books", "Composition"], ["A Novel is a Book", "Inheritance"], ["self.engine.start()", "Delegation"], ["Car(Engine(300))", "Passing a part in"]],
        prompt="Match each phrase to the idea.", topic="Has-a versus is-a")),
    q(11, choice("When is composition usually the better choice?", ["When one object has parts that might be swapped", "When one class truly is a kind of another", "When you need to override a method", "When a class has no attributes"], 0,
        "has-a and swappable parts suit composition.", whys={1: "That's is-a: inheritance.", 2: "That's an inheritance tool.", 3: "Unrelated."}, topic="Composition or inheritance?")),
]

TESTRULES = ["Use only what Modules 1 to 13 taught: everything up to modules and packages, plus classes, inheritance, properties, abstract classes, magic methods and composition.",
             "Use the class, method and file names given: the tests create your objects and call your methods.",
             "Spelling, spaces and capital letters in the output must match exactly."]

SHAPES_DATA = 'ROWS = [("rectangle", 3, 4), ("circle", 2), ("triangle", 3, 4, 5), ("triangle", 1, 2, 5), ("hexagon", 2)]\n'

T1 = "import math\nfrom abc import ABC, abstractmethod\n\n" + SHAPES_DATA + r'''

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

    def __str__(self):
        return f"{type(self).__name__}: area {self.area():.2f}, perimeter {self.perimeter():.2f}"

    def __lt__(self, other):
        return self.area() < other.area()


class Rectangle(Shape):
    def __init__(self, w, h):
        self.w = w
        self.h = h

    def area(self):
        return self.w * self.h

    def perimeter(self):
        return 2 * (self.w + self.h)


class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r ** 2

    def perimeter(self):
        return 2 * math.pi * self.r


class Triangle(Shape):
    def __init__(self, a, b, c):
        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("not a triangle")
        self.a, self.b, self.c = a, b, c

    def area(self):
        s = self.perimeter() / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def perimeter(self):
        return self.a + self.b + self.c


KINDS = {"rectangle": Rectangle, "circle": Circle, "triangle": Triangle}
shapes = []
for kind, *sizes in ROWS:
    if kind not in KINDS:
        print(f"Skipped {kind}: unknown shape")
        continue
    try:
        shapes.append(KINDS[kind](*sizes))
    except ValueError as e:
        print(f"Skipped {kind}: {e}")
for shape in sorted(shapes):
    print(shape)
print("Largest:", type(max(shapes)).__name__)
print(f"Total area: {sum(s.area() for s in shapes):.2f}")'''

STOCK_ACTIONS = 'ACTIONS = [("add", "pen", 1.2, 50), ("add", "pad", 2.5, 10), ("add", "ink", 4.0, 3), ("remove", "pen", 45),\n           ("remove", "pad", 20), ("add", "pad", 2.5, 5), ("remove", "glue", 1), ("remove", "ink", 3)]\n'

T2 = STOCK_ACTIONS + r'''

class Product:
    def __init__(self, name, price, qty):
        self.name = name
        self.price = price
        self.qty = qty

    def value(self):
        return self.price * self.qty

    def __str__(self):
        return f"{self.name}: {self.qty} @ £{self.price:.2f}"


class Inventory:
    def __init__(self):
        self.products = {}

    def add(self, name, price, qty):
        if name in self.products:
            self.products[name].qty += qty
        else:
            self.products[name] = Product(name, price, qty)

    def remove(self, name, qty):
        if name not in self.products:
            raise ValueError(f"no product called {name}")
        product = self.products[name]
        if qty > product.qty:
            raise ValueError(f"only {product.qty} {name} in stock")
        product.qty -= qty

    def total_value(self):
        return sum(p.value() for p in self.products.values())

    def low_stock(self, limit):
        return sorted(p.name for p in self.products.values() if p.qty < limit)

    def __len__(self):
        return len(self.products)

    def __contains__(self, name):
        return name in self.products

    def __getitem__(self, name):
        return self.products[name]


stock = Inventory()
for action, name, *details in ACTIONS:
    try:
        if action == "add":
            stock.add(name, *details)
            print(f"Added {details[1]} {name}")
        else:
            stock.remove(name, *details)
            print(f"Removed {details[0]} {name}")
    except ValueError as e:
        print("Error:", e)
print("Stock:")
for name in sorted(stock.products):
    print(" ", stock[name])
print(f"{len(stock)} products, total value £{stock.total_value():.2f}")
print("Low stock (under 6):", ", ".join(stock.low_stock(6)))'''

T3_FIXED = r'''class Account:
    """A bank account whose balance can never go below zero."""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.history = []

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("balance can't be negative")
        self._balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self.balance += amount
        self.history.append(f"+{amount}")

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("not enough money")
        self.balance -= amount
        self.history.append(f"-{amount}")

    def __str__(self):
        return f"{self.owner}: £{self.balance:.2f}"


class SavingsAccount(Account):
    """An account that earns interest at rate percent."""

    def __init__(self, owner, balance=0, rate=2):
        super().__init__(owner, balance)
        self.rate = rate

    def add_interest(self):
        interest = round(self.balance * self.rate / 100, 2)
        self.deposit(interest)
        return interest


acc = Account("Ana", 50)
sav = SavingsAccount("Bo", 200, 3)
acc.deposit(25)
print(acc)
for amount in [100, 30]:
    try:
        acc.withdraw(amount)
    except ValueError as e:
        print("Error:", e)
    else:
        print(acc)
print(f"Interest: £{sav.add_interest():.2f}")
print(sav)
sav.withdraw(6)
print(sav)
print("Ana history:", ", ".join(acc.history))'''

T3_BROKEN = (T3_FIXED.replace("        self._balance = value", "        self.balance = value")
             .replace("        if amount > self.balance:", "        if amount < self.balance:")
             .replace("        super().__init__(owner, balance)", "        self.owner = owner"))
assert T3_BROKEN.count("self.balance = value") == 1 and "amount < self.balance" in T3_BROKEN and "super()" not in T3_BROKEN

TEST = [
    task("advanced", "Shape report", "Write an abstract `Shape` with abstract `area()` and `perimeter()`, a `__str__` giving `NAME: area A, perimeter P` (2 decimal places) and a `__lt__` comparing areas. Write concrete `Rectangle(w, h)`, `Circle(r)` (with math.pi) and `Triangle(a, b, c)` (Heron's formula: with s half the perimeter, the area is √(s(s−a)(s−b)(s−c)); raise `ValueError(\"not a triangle\")` if one side is at least as long as the other two together). Build a shape for each row of ROWS through a dictionary of classes, skipping bad rows with a message. Print the shapes from smallest to largest, then the largest and the total area:\n\n```\nSkipped triangle: not a triangle\nSkipped hexagon: unknown shape\nTriangle: area 6.00, perimeter 12.00\nRectangle: area 12.00, perimeter 14.00\nCircle: area 12.57, perimeter 12.57\nLargest: Circle\nTotal area: 30.57\n```",
         requirements=["Shape is abstract (from the abc module); sorted() and max() work with no key.", "Define Shape, Rectangle, Circle and Triangle."], constraints=TESTRULES,
         starter="import math\nfrom abc import ABC, abstractmethod\n\n" + SHAPES_DATA, solution=T1,
         out="Skipped triangle: not a triangle\nSkipped hexagon: unknown shape\nTriangle: area 6.00, perimeter 12.00\nRectangle: area 12.00, perimeter 14.00\nCircle: area 12.57, perimeter 12.57\nLargest: Circle\nTotal area: 30.57",
         tests=[T("abstract", "[_raises(Shape), issubclass(Circle, Shape), issubclass(Triangle, Shape)]", ["TypeError", True, True], hidden=True),
                T("shapes", "[str(Rectangle(2, 5)), str(Triangle(5, 5, 6)), round(Circle(1).perimeter(), 3)]", ["Rectangle: area 10.00, perimeter 14.00", "Triangle: area 12.00, perimeter 16.00", 6.283], hidden=True),
                T("bad triangles", "[_raises(Triangle, 1, 1, 2), _raises(Triangle, 9, 2, 3)]", ["ValueError", "ValueError"], hidden=True),
                T("ordering", "[Rectangle(1, 3) < Circle(1), Circle(1) < Rectangle(1, 3), type(max([Rectangle(2, 2), Triangle(3, 4, 5)])).__name__]", [True, False, "Triangle"], hidden=True)],
         hints=["for kind, *sizes in ROWS: then KINDS[kind](*sizes).", "Put __str__ and __lt__ in Shape so every child gets them."]),
    task("advanced", "Inventory management", "Write `Product(name, price, qty)` with `value()` and `__str__` (`NAME: QTY @ £PRICE`), and `Inventory`, which has a dictionary of products. `add(name, price, qty)` adds to an existing product's quantity or creates a new one; `remove(name, qty)` raises `ValueError` with `no product called NAME` or `only N NAME in stock`. Give Inventory `total_value()`, `low_stock(limit)` (sorted names with quantity below limit), `__len__`, `__contains__` and `__getitem__` (by name). Run ACTIONS, printing each result or `Error: MESSAGE`, then the report:\n\n```\nAdded 50 pen\nAdded 10 pad\nAdded 3 ink\nRemoved 45 pen\nError: only 10 pad in stock\nAdded 5 pad\nError: no product called glue\nRemoved 3 ink\nStock:\n  ink: 0 @ £4.00\n  pad: 15 @ £2.50\n  pen: 5 @ £1.20\n3 products, total value £43.50\nLow stock (under 6): ink, pen\n```",
         requirements=["Inventory stores Product objects.", "Define Product and Inventory."], constraints=TESTRULES,
         starter=STOCK_ACTIONS, solution=T2,
         out="Added 50 pen\nAdded 10 pad\nAdded 3 ink\nRemoved 45 pen\nError: only 10 pad in stock\nAdded 5 pad\nError: no product called glue\nRemoved 3 ink\nStock:\n  ink: 0 @ £4.00\n  pad: 15 @ £2.50\n  pen: 5 @ £1.20\n3 products, total value £43.50\nLow stock (under 6): ink, pen",
         tests=[T("container", "[len(stock), 'pad' in stock, 'glue' in stock, isinstance(stock['pen'], Product), str(stock['pad'])]", [3, True, False, True, "pad: 15 @ £2.50"], hidden=True),
                T("new inventory", "(lambda inv: (inv.add('a', 2.0, 3), inv.add('a', 9.0, 2), [inv['a'].qty, inv['a'].price, inv.total_value(), inv.low_stock(5), inv.low_stock(6)]))(Inventory())[2]", [5, 2.0, 10.0, [], ["a"]], hidden=True),
                T("remove errors", "(lambda inv: (inv.add('a', 1.0, 2), [_raises(inv.remove, 'a', 3), _raises(inv.remove, 'b', 1), inv.remove('a', 2), inv['a'].qty]))(Inventory())[1]", ["ValueError", "ValueError", None, 0], hidden=True)],
         hints=["The ValueError message is what you print after Error:.", "for action, name, *details in ACTIONS: works for both kinds of row."]),
    task("advanced", "Repair the bank account", "This program has an `Account` with a validated `balance` property and a `SavingsAccount` child that earns interest. It has three bugs: the balance setter calls itself forever, `withdraw`'s check is the wrong way round, and `SavingsAccount` never runs Account's constructor. Fix it so it prints:\n\n```\nAna: £75.00\nError: not enough money\nAna: £45.00\nInterest: £6.00\nBo: £206.00\nBo: £200.00\nAna history: +25, -30\n```",
         requirements=["Fix every bug; keep the classes, the property and the messages."], constraints=TESTRULES,
         starter=T3_BROKEN + "\n", solution=T3_FIXED,
         out="Ana: £75.00\nError: not enough money\nAna: £45.00\nInterest: £6.00\nBo: £206.00\nBo: £200.00\nAna history: +25, -30",
         tests=[T("validation", "[_raises(Account, 'x', -5), _raises(Account('x', 5).withdraw, 6), _raises(Account('x').deposit, 0)]", ["ValueError", "ValueError", "ValueError"], hidden=True),
                T("savings", "(lambda s: (s.add_interest(), [s.balance, s.history, s.owner, isinstance(s, Account)]))(SavingsAccount('Cy', 100, 5))[1]", [105.0, ["+5.0"], "Cy", True], hidden=True),
                T("property kept", "isinstance(vars(Account)['balance'], property) and 'super().__init__' in _SOURCE", True, hidden=True)],
         hints=["Run it and read each error: a RecursionError means a setter is assigning to its own property.", "Store the value in self._balance; call super().__init__(owner, balance)."]),
]

LIBRARY = r'''"""library.py: a library management system built from Book, Member and Library classes."""
import json
from pathlib import Path

DATA_FILE = "library.json"
HELP = "Commands: add TITLE by AUTHOR, join NAME, books, members, lend BOOK MEMBER, return BOOK, search TEXT, save, help, quit"


class Book:
    """One book in the library, with the ID of whoever has borrowed it."""

    def __init__(self, book_id, title, author, borrower=None):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.borrower = borrower

    def is_available(self):
        """Return True if nobody has borrowed the book."""
        return self.borrower is None

    def to_dict(self):
        """Return the book as a dictionary that json can save."""
        return {"id": self.book_id, "title": self.title, "author": self.author, "borrower": self.borrower}

    def __str__(self):
        return f"{self.book_id}: {self.title} by {self.author}"


class Member:
    """A library member and the IDs of the books they have on loan."""

    LIMIT = 2

    def __init__(self, member_id, name, loans=None):
        self.member_id = member_id
        self.name = name
        # A new list for every member, so members never share loans
        self.loans = list(loans) if loans else []

    def can_borrow(self):
        """Return True if the member is below the loan limit."""
        return len(self.loans) < self.LIMIT

    def to_dict(self):
        """Return the member as a dictionary that json can save."""
        return {"id": self.member_id, "name": self.name, "loans": self.loans}

    def __str__(self):
        return f"{self.member_id}: {self.name} ({len(self.loans)}/{self.LIMIT} books)"


class Library:
    """The whole library: it has books and members, and handles loans."""

    def __init__(self):
        self.books = {}
        self.members = {}

    def __len__(self):
        return len(self.books)

    def add_book(self, title, author):
        """Create a Book with the next ID, store it and return it."""
        book = Book(f"B{len(self.books) + 1}", title, author)
        self.books[book.book_id] = book
        return book

    def add_member(self, name):
        """Create a Member with the next ID, store it and return it."""
        member = Member(f"M{len(self.members) + 1}", name)
        self.members[member.member_id] = member
        return member

    def status(self, book):
        """Return a book's line, with who has it or 'available'."""
        if book.is_available():
            return f"{book} [available]"
        return f"{book} [on loan to {self.members[book.borrower].name}]"

    def lend(self, book_id, member_id):
        """Lend a book to a member and return the message to show."""
        book = self.books.get(book_id)
        member = self.members.get(member_id)
        # Check the rules in order and stop at the first one that fails
        if book is None:
            return f"No such book: {book_id}"
        if member is None:
            return f"No such member: {member_id}"
        if not book.is_available():
            return f"{book.title} is already on loan"
        if not member.can_borrow():
            return f"{member.name} already has {Member.LIMIT} books"
        book.borrower = member_id
        member.loans.append(book_id)
        return f"{book.title} is now on loan to {member.name}"

    def give_back(self, book_id):
        """Return a book to the shelf and return the message to show."""
        book = self.books.get(book_id)
        if book is None:
            return f"No such book: {book_id}"
        if book.is_available():
            return f"{book.title} isn't on loan"
        member = self.members[book.borrower]
        member.loans.remove(book_id)
        book.borrower = None
        return f"{book.title} returned by {member.name}"

    def search(self, text):
        """Return the books whose title or author contains text, in any case."""
        text = text.lower()
        return [b for b in self.books.values() if text in b.title.lower() or text in b.author.lower()]

    def save(self, filename):
        """Save every book and member to a JSON file."""
        data = {"books": [b.to_dict() for b in self.books.values()],
                "members": [m.to_dict() for m in self.members.values()]}
        Path(filename).write_text(json.dumps(data, indent=2), encoding="utf-8")

    def load(self, filename):
        """Load books and members from a JSON file; return False if there is none."""
        path = Path(filename)
        if not path.exists():
            return False
        data = json.loads(path.read_text(encoding="utf-8"))
        for b in data["books"]:
            self.books[b["id"]] = Book(b["id"], b["title"], b["author"], b["borrower"])
        for m in data["members"]:
            self.members[m["id"]] = Member(m["id"], m["name"], m["loans"])
        return True


def plural(n, word):
    """Return text such as '1 book' or '3 books'."""
    return f"{n} {word}" if n == 1 else f"{n} {word}s"


def counts(library):
    """Return text such as '3 books and 2 members'."""
    return f"{plural(len(library), 'book')} and {plural(len(library.members), 'member')}"


def run(library, line):
    """Carry out one command; return False when it is time to quit."""
    command, _, rest = line.strip().partition(" ")
    command = command.lower()
    rest = rest.strip()
    words = rest.split()
    if command == "quit":
        print("Goodbye!")
        return False
    if command == "help":
        print(HELP)
    elif command == "add":
        title, sep, author = rest.partition(" by ")
        if not sep or not title.strip() or not author.strip():
            print("Usage: add TITLE by AUTHOR")
        else:
            book = library.add_book(title.strip(), author.strip())
            print(f"Added {book}")
    elif command == "join":
        if not rest:
            print("Usage: join NAME")
        else:
            member = library.add_member(rest)
            print(f"Welcome, {member.name}! Your member ID is {member.member_id}")
    elif command == "books":
        lines = [library.status(b) for b in library.books.values()]
        print("\n".join(lines) if lines else "No books yet")
    elif command == "members":
        lines = [str(m) for m in library.members.values()]
        print("\n".join(lines) if lines else "No members yet")
    elif command == "lend":
        if len(words) != 2:
            print("Usage: lend BOOK MEMBER")
        else:
            print(library.lend(words[0].upper(), words[1].upper()))
    elif command == "return":
        if len(words) != 1:
            print("Usage: return BOOK")
        else:
            print(library.give_back(words[0].upper()))
    elif command == "search":
        if not rest:
            print("Usage: search TEXT")
        else:
            found = library.search(rest)
            print("\n".join(library.status(b) for b in found) if found else "No matches")
    elif command == "save":
        library.save(DATA_FILE)
        print(f"Saved {counts(library)} to {DATA_FILE}")
    else:
        print("Unknown command (type help)")
    return True


def main():
    """Load the library if it was saved before, then run commands until quit."""
    library = Library()
    print("=== LIBRARY ===")
    # Pick up where the last run left off
    if library.load(DATA_FILE):
        print(f"Loaded {counts(library)}")
    else:
        print("Starting a new library")
    print(HELP)
    while True:
        line = input("> ")
        if line.strip() and not run(library, line):
            break


if __name__ == "__main__":
    main()'''

HELP = "Commands: add TITLE by AUTHOR, join NAME, books, members, lend BOOK MEMBER, return BOOK, search TEXT, save, help, quit"
HEAD = ["=== LIBRARY ===", "Starting a new library", HELP]
RESET = "(__import__('os').remove('library.json') if __import__('os').path.exists('library.json') else None)"

SESSION = "books\nadd Holes by Louis Sachar\nadd Matilda by Roald Dahl\nadd The BFG by Roald Dahl\nadd Wonder\njoin Ana\njoin Bo\nbooks\nlend B1 M1\nlend B1 M2\nlend b2 m1\nlend B3 M1\nlend B9 M1\nlend B3 M7\nmembers\nsearch dahl\nsearch space\nreturn B1\nreturn B1\nlend B3 M1\nlend B1 M2\nbooks\nsave\nfly\nlend B1\nquit\n"


def lines_after(session, start=3):
    """Test expression: delete the saved library, run a session and return its lines from `start`."""
    return f"({RESET}, run_program({session!r}))[1].split(chr(10))[{start}:]"


PROJECT = project(
    "Library management system",
    "Build a library management system from three classes: `Book`, `Member` and `Library`. Members join, books are added, lent and returned, the library refuses loans that break its rules, and everything is saved to a JSON file so the next run carries on where the last one stopped. It brings Module 13 together: classes, constructors, methods, magic methods and composition (a Library has Books and Members).",
    objectives=[
        "Design classes that each have one clear job.",
        "Use composition: a Library object holds Book and Member objects.",
        "Give classes magic methods such as __str__ and __len__.",
        "Save objects to JSON and rebuild them when the program starts.",
    ],
    requirements=[
        "Starts with a docstring and has at least three comments; every class and every function has a docstring.",
        "Imports `json` and `Path` from pathlib. Constants: `DATA_FILE = \"library.json\"` and `HELP`, the help line shown below.",
        "`Book(book_id, title, author, borrower=None)` stores those four attributes (borrower is a member ID or None), with `is_available()`, `to_dict()` (keys `id`, `title`, `author`, `borrower`) and `__str__` giving `ID: TITLE by AUTHOR`.",
        "`Member(member_id, name, loans=None)` has a class attribute `LIMIT = 2`, its own list of borrowed book IDs in `loans`, `can_borrow()`, `to_dict()` (keys `id`, `name`, `loans`) and `__str__` giving `ID: NAME (N/2 books)`.",
        "`Library()` has dictionaries `books` and `members` keyed by ID, and `__len__` (the number of books). `add_book(title, author)` and `add_member(name)` create, store and return objects with the next ID (`B1`, `B2`... and `M1`, `M2`...). `status(book)` returns the book's text plus ` [available]` or ` [on loan to NAME]`. `search(text)` returns the books whose title or author contains text in any case.",
        "`lend(book_id, member_id)` and `give_back(book_id)` change the objects and return the message to print: `TITLE is now on loan to NAME`, `No such book: ID`, `No such member: ID`, `TITLE is already on loan`, `NAME already has 2 books`, `TITLE returned by NAME` and `TITLE isn't on loan`, checked in that order.",
        "`save(filename)` writes `{\"books\": [...], \"members\": [...]}` with indent=2 using to_dict(); `load(filename)` rebuilds the objects and returns True, or returns False if the file doesn't exist.",
        "`main()` prints `=== LIBRARY ===`, then `Loaded N books and M members` (singular for 1: `1 book`, `1 member`) or `Starting a new library`, then the help line, and reads commands after `> ` until `quit` (`Goodbye!`). Blank lines are ignored; command words are not case-sensitive and IDs are changed to capitals.",
        "Commands: `add TITLE by AUTHOR` (`Added ID: TITLE by AUTHOR`), `join NAME` (`Welcome, NAME! Your member ID is ID`), `books` (every book's status, or `No books yet`), `members` (every member, or `No members yet`), `lend BOOK MEMBER`, `return BOOK`, `search TEXT` (statuses, or `No matches`), `save` (`Saved N books and M members to library.json`) and `help`. Wrong arguments print `Usage: ` and the command's pattern from the help line; anything else prints `Unknown command (type help)`.",
        "The menu starts only through `if __name__ == \"__main__\": main()`.",
    ],
    features=[
        "Add books and members with automatic IDs.",
        "Lend and return books, with a two-book limit per member.",
        "Search by title or author.",
        "Save to library.json and load it again on the next run.",
    ],
    steps=[
        "Create `library.py` with the docstring, imports and constants.",
        "Write the Book class and test it: make a book, print it, check is_available().",
        "Write the Member class and test can_borrow() with 0, 1 and 2 loans.",
        "Write the Library class: add_book, add_member, status, lend, give_back and search, testing each in a few lines.",
        "Add save and load, and check that library.json looks right.",
        "Write main() with the command loop, then finish with `if __name__ == \"__main__\": main()`.",
        "Delete library.json, run the sample session and compare every line.",
    ],
    expected=D('''
        === LIBRARY ===
        Starting a new library
        Commands: add TITLE by AUTHOR, join NAME, books, members, lend BOOK MEMBER, return BOOK, search TEXT, save, help, quit
        > books
        No books yet
        > add Holes by Louis Sachar
        Added B1: Holes by Louis Sachar
        > add Matilda by Roald Dahl
        Added B2: Matilda by Roald Dahl
        > add The BFG by Roald Dahl
        Added B3: The BFG by Roald Dahl
        > add Wonder
        Usage: add TITLE by AUTHOR
        > join Ana
        Welcome, Ana! Your member ID is M1
        > join Bo
        Welcome, Bo! Your member ID is M2
        > books
        B1: Holes by Louis Sachar [available]
        B2: Matilda by Roald Dahl [available]
        B3: The BFG by Roald Dahl [available]
        > lend B1 M1
        Holes is now on loan to Ana
        > lend B1 M2
        Holes is already on loan
        > lend b2 m1
        Matilda is now on loan to Ana
        > lend B3 M1
        Ana already has 2 books
        > lend B9 M1
        No such book: B9
        > lend B3 M7
        No such member: M7
        > members
        M1: Ana (2/2 books)
        M2: Bo (0/2 books)
        > search dahl
        B2: Matilda by Roald Dahl [on loan to Ana]
        B3: The BFG by Roald Dahl [available]
        > search space
        No matches
        > return B1
        Holes returned by Ana
        > return B1
        Holes isn't on loan
        > lend B3 M1
        The BFG is now on loan to Ana
        > lend B1 M2
        Holes is now on loan to Bo
        > books
        B1: Holes by Louis Sachar [on loan to Bo]
        B2: Matilda by Roald Dahl [on loan to Ana]
        B3: The BFG by Roald Dahl [on loan to Ana]
        > save
        Saved 3 books and 2 members to library.json
        > fly
        Unknown command (type help)
        > lend B1
        Usage: lend BOOK MEMBER
        > quit
        Goodbye!
    ''').rstrip("\n"),
    testing=[
        "Delete library.json, run the sample commands and compare every line with the expected output.",
        "Run it again: it should say `Loaded 3 books and 2 members`, and `books` should show the same loans.",
        "Open library.json and check the books and members are all there.",
        "Import your module from another program and make a Library in code: the menu must not start.",
        "Submit: sample tests check the first lines and the line count; hidden tests run other sessions, read library.json and use your classes directly.",
    ],
    assessment=[
        "Correct output for the sample session (30%).",
        "Correct output for other sessions, including the loan rules and saving and loading (35%).",
        "Book, Member and Library behave as described when used directly (20%).",
        "Docstrings, comments, the __main__ check, magic methods and composition (15%).",
        "Pass mark: all tests pass.",
    ],
    constraints=["Use only what Modules 1 to 13 taught.", "Keep the library's data in Book and Member objects, not in loose lists or dictionaries of text."],
    stdin=SESSION,
    starter=r'''"""library.py: a library management system built from Book, Member and Library classes."""
import json
from pathlib import Path

DATA_FILE = "library.json"
HELP = "Commands: add TITLE by AUTHOR, join NAME, books, members, lend BOOK MEMBER, return BOOK, search TEXT, save, help, quit"


class Book:
    """One book in the library, with the ID of whoever has borrowed it."""

    def __init__(self, book_id, title, author, borrower=None):
        # TODO: store the four attributes
        pass


class Member:
    """A library member and the IDs of the books they have on loan."""

    LIMIT = 2

    # TODO: __init__, can_borrow, to_dict and __str__


class Library:
    """The whole library: it has books and members, and handles loans."""

    def __init__(self):
        self.books = {}
        self.members = {}

    # TODO: __len__, add_book, add_member, status, lend, give_back, search, save and load


def main():
    """Load the library if it was saved before, then run commands until quit."""
    library = Library()
    print("=== LIBRARY ===")
    # TODO: load DATA_FILE, print the help line and run the command loop


if __name__ == "__main__":
    main()
''',
    solution=LIBRARY,
    tests=[T("quit at once", f"({RESET}, run_program('quit\\n'))[1].split(chr(10))", HEAD + ["> quit", "Goodbye!"], hidden=True),
           T("loan rules", lines_after("join Cy\nadd Dune by Frank Herbert\nadd Emma by Jane Austen\nadd Persuasion by Jane Austen\nlend B1 M1\nlend B2 M1\nlend B3 M1\nreturn b2\nlend B3 M1\nmembers\nsearch AUSTEN\nbooks\nquit\n"),
             ["> join Cy", "Welcome, Cy! Your member ID is M1", "> add Dune by Frank Herbert", "Added B1: Dune by Frank Herbert", "> add Emma by Jane Austen", "Added B2: Emma by Jane Austen",
              "> add Persuasion by Jane Austen", "Added B3: Persuasion by Jane Austen", "> lend B1 M1", "Dune is now on loan to Cy", "> lend B2 M1", "Emma is now on loan to Cy", "> lend B3 M1", "Cy already has 2 books",
              "> return b2", "Emma returned by Cy", "> lend B3 M1", "Persuasion is now on loan to Cy", "> members", "M1: Cy (2/2 books)", "> search AUSTEN", "B2: Emma by Jane Austen [available]",
              "B3: Persuasion by Jane Austen [on loan to Cy]", "> books", "B1: Dune by Frank Herbert [on loan to Cy]", "B2: Emma by Jane Austen [available]", "B3: Persuasion by Jane Austen [on loan to Cy]", "> quit", "Goodbye!"], hidden=True),
           T("errors and usage", lines_after("books\nmembers\nadd by X\nadd Title by\njoin\nlend B1 M1\nreturn B1\nreturn\nsearch\nsearch x\nhelp\nHELP\nsave\nquit\n"),
             ["> books", "No books yet", "> members", "No members yet", "> add by X", "Usage: add TITLE by AUTHOR", "> add Title by", "Usage: add TITLE by AUTHOR", "> join", "Usage: join NAME",
              "> lend B1 M1", "No such book: B1", "> return B1", "No such book: B1", "> return", "Usage: return BOOK", "> search", "Usage: search TEXT", "> search x", "No matches",
              "> help", HELP, "> HELP", HELP, "> save", "Saved 0 books and 0 members to library.json", "> quit", "Goodbye!"], hidden=True),
           T("kept between runs", f"({RESET}, run_program('add Holes by Louis Sachar\\njoin Ana\\nlend B1 M1\\nsave\\nquit\\n'), run_program('books\\nmembers\\nquit\\n'))[2].split(chr(10))[1:]",
             ["Loaded 1 book and 1 member", HELP, "> books", "B1: Holes by Louis Sachar [on loan to Ana]", "> members", "M1: Ana (1/2 books)", "> quit", "Goodbye!"], hidden=True),
           T("library.json", f"({RESET}, run_program('add Holes by Louis Sachar\\nadd Emma by Jane Austen\\njoin Ana\\nlend B2 M1\\nsave\\nquit\\n'), __import__('json').loads(_file('library.json')))[2]",
             {"books": [{"id": "B1", "title": "Holes", "author": "Louis Sachar", "borrower": None}, {"id": "B2", "title": "Emma", "author": "Jane Austen", "borrower": "M1"}],
              "members": [{"id": "M1", "name": "Ana", "loans": ["B2"]}]}, hidden=True),
           T("only saved when asked", f"({RESET}, run_program('add X by Y\\nquit\\n'), run_program('quit\\n'))[2].split(chr(10))[1]", "Starting a new library", hidden=True),
           T("classes", "(lambda L: (L.add_book('Holes', 'Louis Sachar'), L.add_book('Matilda', 'Roald Dahl'), L.add_member('Zed'), [str(L.books['B1']), Member.LIMIT, str(L.members['M1']), len(L), L.lend('B2', 'M1'), L.books['B2'].borrower, list(L.members['M1'].loans), [b.book_id for b in L.search('DAHL')], L.status(L.books['B2']), L.give_back('B2'), L.books['B2'].is_available(), list(L.members['M1'].loans), L.books['B1'].to_dict()]))(Library())[3]",
             ["B1: Holes by Louis Sachar", 2, "M1: Zed (0/2 books)", 2, "Matilda is now on loan to Zed", "M1", ["B2"], ["B2"], "B2: Matilda by Roald Dahl [on loan to Zed]", "Matilda returned by Zed", True, [],
              {"id": "B1", "title": "Holes", "author": "Louis Sachar", "borrower": None}], hidden=True),
           T("separate loans", "(lambda a, b: (a.loans.append('B1'), b.loans, Member('M3', 'C', ['B4']).can_borrow(), Member('M4', 'D', ['B5', 'B6']).can_borrow())[1:])(Member('M1', 'A'), Member('M2', 'B'))", [[], True, False], hidden=True),
           T("starts with a docstring", "isinstance(_tree().body[0], __import__('ast').Expr) and isinstance(_tree().body[0].value.value, str)", True, hidden=True),
           T("three comments", "_comments() >= 3", True, hidden=True),
           T("__main__ check and modules", "'__main__' in _SOURCE and {'json', 'pathlib'} <= _imported() and all(isinstance(globals().get(n), type) for n in ['Book', 'Member', 'Library'])", True, hidden=True)],
    hints=["Write and test the classes before main(): each one can be tried in a few lines.", "The library's lend method can check the rules one by one and return as soon as one fails.", "In load, build Book(...) and Member(...) objects from each dictionary in the JSON file."],
)

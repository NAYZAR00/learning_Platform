"""Module 13, lessons 5-6: Methods and Inheritance."""
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD
from m13_l1_2 import has_class

ACCOUNT = D('''
    class Account:
        def __init__(self, owner, balance=0):
            self.owner = owner
            self.balance = balance

        def deposit(self, amount):
            self.balance += amount

        def withdraw(self, amount):
            if amount > self.balance:
                return False
            self.balance -= amount
            return True
''') + "\n\n"

ANIMALS = D('''
    class Animal:
        def __init__(self, name):
            self.name = name

        def speak(self):
            return "..."

        def describe(self):
            return f"{self.name} says {self.speak()}"


    class Dog(Animal):
        def speak(self):
            return "Woof"


    class Cat(Animal):
        def speak(self):
            return "Meow"
''') + "\n\n"

L5 = lesson(
    title="Methods",
    minutes=40,
    objectives=[
        "Write methods: functions that belong to a class.",
        "Use `self` inside a method to reach the object's attributes.",
        "Write methods that change the object.",
        "Write methods that work something out and return it.",
        "Have one method call another through `self`.",
    ],
    intro=P("""
        Objects so far have held data, and separate functions did things to them: `deposit(account, 50)`. OOP puts the behaviour **inside** the class, next to the data it works on: `account.deposit(50)`.

        Functions that belong to a class are called **methods**. You've used them for years: `"hi".upper()` and `scores.append(9)` are methods of str and list.
    """),
    definition=P("""
        A **method** is a function defined inside a class. Its first parameter is `self`, the object it was called on:

        ```
        class Account:
            def deposit(self, amount):
                self.balance += amount

        acc.deposit(50)    # Python runs Account.deposit(acc, 50)
        ```
    """),
    why=P("""
        - **Data and behaviour together**: everything about an account is in the Account class.
        - **Readable code**: `acc.deposit(50)` reads like a sentence.
        - **Protection**: methods can enforce rules, such as no overdrafts.
    """),
    how=P("""
        1. Inside the class, write `def name(self, ...):`, indented under the class.
        2. Use `self.attribute` to read or change the object's data.
        3. Call it on an object: `obj.name(...)`. Don't pass self: Python does that.
        4. `return` a value if the method works something out.
        5. Call other methods of the same object with `self.other()`.
    """),
    syntax=dict(
        code=D('''
            class Counter:
                def __init__(self):
                    self.count = 0
                def add(self, n=1):
                    self.count += n
                    return self.count

            c = Counter()
            c.add()
            print(c.add(5))
        '''),
        notes=[
            "The class.",
            "The constructor.",
            "Each counter starts at 0.",
            "A method: self, then its own parameters.",
            "Change this object's count.",
            "Hand back the new count.",
            "Make a counter.",
            "Python passes c as self: count is 1.",
            "6",
        ],
    ),
    explanation=[
        dict(heading="Defining methods", body=P("""
            A method is written like a function, but inside the class and with `self` first:

            ```
            class Pet:
                def __init__(self, name):
                    self.name = name
                def greet(self):
                    print("Hi, I'm", self.name)
            ```
        """)),
        dict(heading="self in methods", body=P("""
            `rex.greet()` is really `Pet.greet(rex)`. So inside the method, `self` is `rex`, and `self.name` is Rex's name. Called on `tom`, the same method uses Tom's data.

            Forgetting `self` in the definition gives `TypeError: ... takes 0 positional arguments but 1 was given`.
        """)),
        dict(heading="Methods that change the object", body=P("""
            ```
            def deposit(self, amount):
                if amount <= 0:
                    raise ValueError("amount must be positive")
                self.balance += amount
            ```

            Methods like this usually return nothing (None), like `list.append`.
        """)),
        dict(heading="Methods that return values", body=P("""
            ```
            def area(self):
                return self.width * self.height

            def is_square(self):
                return self.width == self.height
            ```

            Methods like these answer a question about the object without changing it.
        """)),
        dict(heading="Methods calling methods", body=P("""
            ```
            def describe(self):
                return f"{self.width}x{self.height}, area {self.area()}"
            ```

            Inside a class, reach the object's other methods through `self`, just like its attributes. Small methods that build on each other keep code tidy.
        """)),
    ],
    examples=[
        example("A first method", '''
            class Pet:
                def __init__(self, name):
                    self.name = name

                def greet(self):
                    print("Hi, I'm", self.name)

            Pet("Rex").greet()
            Pet("Tom").greet()
        ''', "Hi, I'm Rex\nHi, I'm Tom", [
            "The class.",
            "The constructor.",
            "Store the name.",
            "A method.",
            "self is whichever pet it's called on.",
            "Called on Rex...",
            "...and on Tom.",
        ]),
        example("Changing the object", '''
            class Account:
                def __init__(self, balance):
                    self.balance = balance

                def deposit(self, amount):
                    self.balance += amount

            acc = Account(10)
            acc.deposit(25)
            print(acc.balance)
        ''', "35", [
            "The class.",
            "The constructor.",
            "Store the balance.",
            "A method that changes the object.",
            "Add to this account's balance.",
            "An account with 10.",
            "Python passes acc as self.",
            "The balance has changed.",
        ]),
        example("Returning answers", '''
            class Rectangle:
                def __init__(self, width, height):
                    self.width = width
                    self.height = height

                def area(self):
                    return self.width * self.height

                def is_square(self):
                    return self.width == self.height

            r = Rectangle(3, 4)
            print(r.area(), r.is_square())
        ''', "12 False", [
            "The class.",
            "The constructor.",
            "Store the width.",
            "Store the height.",
            "A method that works something out.",
            "Return the area.",
            "Another question about the object.",
            "True only if the sides match.",
            "A 3 by 4 rectangle.",
            "Ask both questions.",
        ]),
        example("One method using another", '''
            class Rectangle:
                def __init__(self, width, height):
                    self.width = width
                    self.height = height

                def area(self):
                    return self.width * self.height

                def describe(self):
                    return f"{self.width}x{self.height} (area {self.area()})"

            print(Rectangle(5, 2).describe())
        ''', "5x2 (area 10)", [
            "The class.",
            "The constructor.",
            "Width.",
            "Height.",
            "The area method.",
            "Returns the area.",
            "describe builds on area...",
            "...calling it through self.",
            "Make a rectangle and describe it.",
        ]),
        example("Rules inside methods", '''
            class Account:
                def __init__(self, balance):
                    self.balance = balance

                def withdraw(self, amount):
                    if amount > self.balance:
                        return False
                    self.balance -= amount
                    return True

            acc = Account(20)
            print(acc.withdraw(50), acc.withdraw(15), acc.balance)
        ''', "False True 5", [
            "The class.",
            "The constructor.",
            "Store the balance.",
            "A withdraw method.",
            "Refuse if there isn't enough...",
            "...and say so.",
            "Otherwise take the money...",
            "...and report success.",
            "An account with 20.",
            "Too much, then fine; 5 left.",
        ]),
    ],
    applications=[
        dict(title="Banking", body="deposit(), withdraw() and statement() on an Account."),
        dict(title="Games", body="move(), jump() and take_damage() on a Player."),
        dict(title="Shopping", body="add_item() and total() on a Basket."),
        dict(title="Built-in types", body="str.upper(), list.sort() and dict.get() are all methods."),
    ],
    comparison=dict(
        title="Function versus method",
        intro="The same job, two styles.",
        columns=["", "Function", "Method"],
        rows=[
            ["Defined", "on its own", "inside the class"],
            ["Called", "deposit(acc, 50)", "acc.deposit(50)"],
            ["The object", "an ordinary parameter", "self, passed automatically"],
            ["Found by", "searching the program", "looking in the class"],
        ],
    ),
    mistakes=[
        mistake("Forgetting self in the definition", '''
            def greet():
                print("Hi")
            rex.greet()      # TypeError: takes 0 positional arguments but 1 was given
        ''', '''
            def greet(self):
                print("Hi")
        ''', "Every method's first parameter is self."),
        mistake("Forgetting self. inside the method", '''
            def area(self):
                return width * height      # NameError
        ''', '''
            def area(self):
                return self.width * self.height
        ''', "The object's data is reached through self."),
        mistake("Forgetting the brackets", '''
            print(r.area)        # <bound method ...>
        ''', '''
            print(r.area())
        ''', "Without () you get the method, not its result."),
        mistake("Passing self yourself", '''
            acc.deposit(acc, 50)     # TypeError: too many arguments
        ''', '''
            acc.deposit(50)
        ''', "Python passes self for you."),
    ],
    best=[
        "Name methods with verbs: deposit, move, add_item.",
        "Keep each method to one job.",
        "Let methods enforce the rules for the object's data.",
        "Return values from questions; change state in actions.",
        "Reuse methods with self.method() instead of copying code.",
    ],
    summary=[
        "A method is a function inside a class.",
        "self is the object the method was called on.",
        "Methods can change the object's attributes.",
        "Methods can return answers about the object.",
        "Methods call each other through self.",
    ],
    quiz=[
        output('''
            class Dog:
                def __init__(self, name):
                    self.name = name
                def bark(self):
                    return self.name + " says woof"
            print(Dog("Rex").bark())
        ''', ["Rex says woof", "self says woof", "Dog says woof"], 0, "self is the dog it was called on.",
            whys={1: "self.name is the dog's name.", 2: "It uses the object's name, not the class's."}, topic="self in methods"),
        output('''
            class Counter:
                def __init__(self):
                    self.n = 0
                def up(self):
                    self.n += 1
            c = Counter()
            c.up()
            c.up()
            print(c.n)
        ''', ["2", "0", "1"], 0, "Each call changes the same object.",
            whys={1: "up changes n.", 2: "It's called twice."}, topic="Methods that change the object"),
        output('''
            class Square:
                def __init__(self, side):
                    self.side = side
                def area(self):
                    return self.side ** 2
                def double_area(self):
                    return 2 * self.area()
            print(Square(3).double_area())
        ''', ["18", "9", "36"], 0, "double_area calls area through self.",
            whys={1: "It's doubled.", 2: "It doubles 9, not squares 6."}, topic="Methods calling methods"),
        output('''
            class Box:
                def __init__(self, items):
                    self.items = items
                def count(self):
                    return len(self.items)
            b = Box(["a", "b"])
            print(b.count() + 1)
        ''', ["3", "2", "Error"], 0, "count returns 2.",
            whys={1: "1 is added.", 2: "The method returns a number."}, topic="Methods that return values"),
        choice("What does Python do when you write `rex.greet()`?", ["It calls Pet.greet(rex)", "It calls greet() with no arguments", "It creates a new Pet", "It copies rex"], 0,
               "The object goes in as self.", whys={1: "rex is passed as self.", 2: "No new object.", 3: "Nothing is copied."}, topic="self in methods"),
        choice("Which is a method definition?", ["def area(self): return self.w * self.h  (inside a class)", "area = self.w * self.h", "def area(): return w * h  (outside a class)", "self.area()"], 0,
               "Inside the class, with self first.", whys={1: "That's an assignment.", 2: "That's a plain function.", 3: "That's a call."}, topic="Defining methods"),
        error('''
            class Pet:
                def greet():
                    print("Hi")
            Pet().greet()
        ''', 3, "greet has no self parameter, but Python passes the object.", raises="TypeError", topic="Defining methods"),
        blanks("Complete the method so the program prints `12`.", '''
            class Rect:
                def __init__(self, w, h):
                    self.w, self.h = w, h
                def area(___):
                    return self.w * ___.h
            print(Rect(3, 4).area())
        ''', ["self", "self", "Rect", "this"], ["self", "self"], "self in the definition and in self.h.", expect="12", topic="Defining methods"),
        match([["def deposit(self, amount):", "Defines a method"], ["self.balance += amount", "Changes the object"], ["return self.balance", "Hands back a value"], ["acc.deposit(5)", "Calls the method"]],
              prompt="Match each line to what it does.", topic="Methods that change the object"),
        arrange("Arrange the lines so the program prints `Hi, Ana`.", ["class Greeter:", "    def __init__(self, name):", "        self.name = name", "    def hello(self):", '        return "Hi, " + self.name', "", 'print(Greeter("Ana").hello())'],
                "Class, constructor, method, call.", expect="Hi, Ana", topic="Methods that return values"),
        write("Write a class `Circle` with a constructor storing `radius` and a method `diameter()` that returns twice the radius. Print `Circle(4).diameter()`: `8`.", "8", '''
            class Circle:
                def __init__(self, radius):
                    self.radius = radius

                def diameter(self):
                    return 2 * self.radius

            print(Circle(4).diameter())
        ''', "return 2 * self.radius", topic="Methods that return values"),
    ],
    tasks=[
        task("easy", "Say hello", "Add a method `greet()` to `Pet` that prints `Hi, I'm NAME`. Call it on both pets:\n\n```\nHi, I'm Rex\nHi, I'm Tom\n```",
             requirements=["greet uses self.name."], constraints=MOD, starter="class Pet:\n    def __init__(self, name):\n        self.name = name\n\n\n",
             solution='class Pet:\n    def __init__(self, name):\n        self.name = name\n\n    def greet(self):\n        print("Hi, I\'m", self.name)\n\n\nfor pet in [Pet("Rex"), Pet("Tom")]:\n    pet.greet()', out="Hi, I'm Rex\nHi, I'm Tom",
             tests=[T("greet", "output_of(Pet('Zed').greet)", "Hi, I'm Zed", hidden=True)], hints=["def greet(self):", "print(\"Hi, I'm\", self.name)"]),
        task("easy", "Rectangle area", "Add `area()` and `perimeter()` methods to `Rectangle`:\n\n```\nArea: 28\nPerimeter: 22\n```",
             requirements=["Both methods return their answer."], constraints=MOD, starter="class Rectangle:\n    def __init__(self, width, height):\n        self.width = width\n        self.height = height\n\n\nr = Rectangle(4, 7)\n",
             solution='class Rectangle:\n    def __init__(self, width, height):\n        self.width = width\n        self.height = height\n\n    def area(self):\n        return self.width * self.height\n\n    def perimeter(self):\n        return 2 * (self.width + self.height)\n\n\nr = Rectangle(4, 7)\nprint("Area:", r.area())\nprint("Perimeter:", r.perimeter())', out="Area: 28\nPerimeter: 22",
             tests=[T("methods", "[Rectangle(2, 5).area(), Rectangle(2, 5).perimeter()]", [10, 14], hidden=True)], hints=["return self.width * self.height", "Call them with ()."]),
        task("easy", "Deposits", "Add `deposit(amount)` to `Account`. Deposit each amount in AMOUNTS and print the balance after each:\n\n```\nBalance: 10\nBalance: 35\nBalance: 40\n```",
             requirements=["deposit changes self.balance."], constraints=MOD, starter="class Account:\n    def __init__(self, balance=0):\n        self.balance = balance\n\n\nAMOUNTS = [10, 25, 5]\n",
             solution='class Account:\n    def __init__(self, balance=0):\n        self.balance = balance\n\n    def deposit(self, amount):\n        self.balance += amount\n\n\nAMOUNTS = [10, 25, 5]\nacc = Account()\nfor amount in AMOUNTS:\n    acc.deposit(amount)\n    print("Balance:", acc.balance)', out="Balance: 10\nBalance: 35\nBalance: 40",
             tests=[T("deposit", "(lambda a: (a.deposit(7), a.balance)[1])(Account(3))", 10, hidden=True)], hints=["self.balance += amount", "acc.deposit(amount)"]),
        task("easy", "Light switch", "Write a class `Lamp` that starts off, with `switch()` (flips it) and `state()` (returns `on` or `off`). Switch it three times, printing the state each time:\n\n```\non\noff\non\n```",
             requirements=["Store a True/False attribute."], constraints=MOD, starter="",
             solution='class Lamp:\n    def __init__(self):\n        self.on = False\n\n    def switch(self):\n        self.on = not self.on\n\n    def state(self):\n        return "on" if self.on else "off"\n\n\nlamp = Lamp()\nfor _ in range(3):\n    lamp.switch()\n    print(lamp.state())', out="on\noff\non",
             tests=[T("new lamp", "Lamp().state()", "off", hidden=True)], hints=["self.on = not self.on", "\"on\" if self.on else \"off\""]),
        task("easy", "Shout and whisper", "Write a class `Message` with `shout()` (upper case plus `!`) and `whisper()` (lower case plus `...`):\n\n```\nWELL DONE!\nwell done...\n```",
             requirements=["Both methods return text."], constraints=MOD, starter='',
             solution='class Message:\n    def __init__(self, text):\n        self.text = text\n\n    def shout(self):\n        return self.text.upper() + "!"\n\n    def whisper(self):\n        return self.text.lower() + "..."\n\n\nm = Message("Well Done")\nprint(m.shout())\nprint(m.whisper())', out="WELL DONE!\nwell done...",
             tests=[T("methods", "[Message('Hi').shout(), Message('Hi').whisper()]", ["HI!", "hi..."], hidden=True)], hints=["self.text.upper() + \"!\"", "Make the object with Message(\"Well Done\")."]),
        task("intermediate", "Safe withdrawals", "Add `withdraw(amount)` to Account: return False (and change nothing) if there isn't enough money, otherwise take it and return True. Try each amount:\n\n```\n30: done, balance 20\n50: refused, balance 20\n20: done, balance 0\n```",
             requirements=["Never let the balance go below 0."], constraints=MOD, starter="class Account:\n    def __init__(self, balance=0):\n        self.balance = balance\n\n\nacc = Account(50)\nAMOUNTS = [30, 50, 20]\n",
             solution='class Account:\n    def __init__(self, balance=0):\n        self.balance = balance\n\n    def withdraw(self, amount):\n        if amount > self.balance:\n            return False\n        self.balance -= amount\n        return True\n\n\nacc = Account(50)\nAMOUNTS = [30, 50, 20]\nfor amount in AMOUNTS:\n    result = "done" if acc.withdraw(amount) else "refused"\n    print(f"{amount}: {result}, balance {acc.balance}")',
             out="30: done, balance 20\n50: refused, balance 20\n20: done, balance 0", tests=[T("withdraw", "(lambda a: [a.withdraw(6), a.balance, a.withdraw(5), a.balance])(Account(5))", [False, 5, True, 0], hidden=True)], hints=["Check first, change second.", "Return True or False."]),
        task("intermediate", "Shopping basket", "Write a class `Basket` with `add(item, price)`, `count()` and `total()`. Add the items and print:\n\n```\n3 items\nTotal: £7.45\n```",
             requirements=["Keep the items in a list made in __init__."], constraints=MOD, starter='ITEMS = [("tea", 1.5), ("cake", 2.75), ("soup", 3.2)]\n',
             solution='class Basket:\n    def __init__(self):\n        self.items = []\n\n    def add(self, item, price):\n        self.items.append((item, price))\n\n    def count(self):\n        return len(self.items)\n\n    def total(self):\n        return sum(price for _, price in self.items)\n\n\nITEMS = [("tea", 1.5), ("cake", 2.75), ("soup", 3.2)]\nbasket = Basket()\nfor item, price in ITEMS:\n    basket.add(item, price)\nprint(basket.count(), "items")\nprint(f"Total: £{basket.total():.2f}")',
             out="3 items\nTotal: £7.45", tests=[T("separate", "(lambda a, b: (a.add('x', 1), b.count())[1])(Basket(), Basket())", 0, hidden=True)], hints=["self.items = [] in __init__.", "sum(price for _, price in self.items)"]),
        task("intermediate", "Describe with area", "Give `Rectangle` an `area()` method and a `describe()` method that uses it, returning `WxH, area A, square`/`not square` (via an `is_square()` method):\n\n```\n3x3, area 9, square\n4x2, area 8, not square\n```",
             requirements=["describe calls area() and is_square() through self."], constraints=MOD, starter="class Rectangle:\n    def __init__(self, width, height):\n        self.width = width\n        self.height = height\n\n\n",
             solution='class Rectangle:\n    def __init__(self, width, height):\n        self.width = width\n        self.height = height\n\n    def area(self):\n        return self.width * self.height\n\n    def is_square(self):\n        return self.width == self.height\n\n    def describe(self):\n        kind = "square" if self.is_square() else "not square"\n        return f"{self.width}x{self.height}, area {self.area()}, {kind}"\n\n\nfor r in [Rectangle(3, 3), Rectangle(4, 2)]:\n    print(r.describe())',
             out="3x3, area 9, square\n4x2, area 8, not square", tests=[T("self.area", "'self.area()' in _SOURCE and 'self.is_square()' in _SOURCE", True, hidden=True)], hints=["self.area() inside describe.", "\"square\" if self.is_square() else \"not square\""]),
        task("intermediate", "Temperature log", "Write a class `TempLog` with `record(temp)`, `highest()`, `lowest()` and `average()` (rounded to 1 place). Record TEMPS and print a summary:\n\n```\nReadings: 5\nHighest: 21\nLowest: 12\nAverage: 16.8\n```",
             requirements=["All the numbers come from methods."], constraints=MOD, starter="TEMPS = [14, 21, 12, 19, 18]\n",
             solution='class TempLog:\n    def __init__(self):\n        self.readings = []\n\n    def record(self, temp):\n        self.readings.append(temp)\n\n    def highest(self):\n        return max(self.readings)\n\n    def lowest(self):\n        return min(self.readings)\n\n    def average(self):\n        return round(sum(self.readings) / len(self.readings), 1)\n\n\nTEMPS = [14, 21, 12, 19, 18]\nlog = TempLog()\nfor t in TEMPS:\n    log.record(t)\nprint("Readings:", len(log.readings))\nprint("Highest:", log.highest())\nprint("Lowest:", log.lowest())\nprint("Average:", log.average())',
             out="Readings: 5\nHighest: 21\nLowest: 12\nAverage: 16.8", tests=[T("other", "(lambda l: (l.record(1), l.record(2), [l.highest(), l.lowest(), l.average()])[2])(TempLog())", [2, 1, 1.5], hidden=True)], hints=["Keep a list of readings.", "round(sum / len, 1)"]),
        task("intermediate", "Countdown timer", "Write a class `Timer(seconds)` with `tick()` (takes 1 second off, never below 0) and `finished()`. Tick until finished, printing the time left:\n\n```\n2\n1\n0\nDone!\n```",
             requirements=["Use a while loop with finished()."], constraints=MOD, starter="",
             solution='class Timer:\n    def __init__(self, seconds):\n        self.seconds = seconds\n\n    def tick(self):\n        if self.seconds > 0:\n            self.seconds -= 1\n\n    def finished(self):\n        return self.seconds == 0\n\n\ntimer = Timer(3)\nwhile not timer.finished():\n    timer.tick()\n    print(timer.seconds)\nprint("Done!")', out="2\n1\n0\nDone!",
             tests=[T("never below 0", "(lambda t: (t.tick(), t.tick(), t.seconds)[2])(Timer(1))", 0, hidden=True)], hints=["Only subtract when seconds > 0.", "while not timer.finished():"]),
        task("advanced", "Bank statement", "Write `Account(owner, balance=0)` with `deposit`, `withdraw` (refuses overdrafts, returning False) and a `history` list of strings such as `deposit 50` or `withdraw 20 refused`. Add `statement()` that returns all the lines plus the balance. Run the ACTIONS:\n\n```\ndeposit 50\nwithdraw 20\nwithdraw 100 refused\ndeposit 5\nBalance: 35\n```",
             requirements=["Every action is recorded by its method."], constraints=MOD, starter='ACTIONS = [("deposit", 50), ("withdraw", 20), ("withdraw", 100), ("deposit", 5)]\n',
             solution='class Account:\n    def __init__(self, owner, balance=0):\n        self.owner = owner\n        self.balance = balance\n        self.history = []\n\n    def deposit(self, amount):\n        self.balance += amount\n        self.history.append(f"deposit {amount}")\n\n    def withdraw(self, amount):\n        if amount > self.balance:\n            self.history.append(f"withdraw {amount} refused")\n            return False\n        self.balance -= amount\n        self.history.append(f"withdraw {amount}")\n        return True\n\n    def statement(self):\n        return "\\n".join(self.history + [f"Balance: {self.balance}"])\n\n\nACTIONS = [("deposit", 50), ("withdraw", 20), ("withdraw", 100), ("deposit", 5)]\nacc = Account("Ana")\nfor action, amount in ACTIONS:\n    if action == "deposit":\n        acc.deposit(amount)\n    else:\n        acc.withdraw(amount)\nprint(acc.statement())',
             out="deposit 50\nwithdraw 20\nwithdraw 100 refused\ndeposit 5\nBalance: 35", tests=[T("fresh", "Account('x', 3).statement()", "Balance: 3", hidden=True)], hints=["Append to self.history in each method.", "\"\\n\".join(lines)"]),
        task("advanced", "Game character", "Write `Hero(name, health=100)` with `take_damage(n)` (health never below 0), `heal(n)` (never above 100), `is_alive()` and `status()` returning `NAME: HEALTH/100` plus ` (down)` when health is 0. Run the EVENTS:\n\n```\nAria: 70/100\nAria: 90/100\nAria: 100/100\nAria: 0/100 (down)\nAlive: False\n```",
             requirements=["status calls is_alive."], constraints=MOD, starter='EVENTS = [("damage", 30), ("heal", 20), ("heal", 50), ("damage", 150)]\n',
             solution='class Hero:\n    def __init__(self, name, health=100):\n        self.name = name\n        self.health = health\n\n    def take_damage(self, n):\n        self.health = max(0, self.health - n)\n\n    def heal(self, n):\n        self.health = min(100, self.health + n)\n\n    def is_alive(self):\n        return self.health > 0\n\n    def status(self):\n        text = f"{self.name}: {self.health}/100"\n        return text if self.is_alive() else text + " (down)"\n\n\nEVENTS = [("damage", 30), ("heal", 20), ("heal", 50), ("damage", 150)]\nhero = Hero("Aria")\nfor kind, amount in EVENTS:\n    if kind == "damage":\n        hero.take_damage(amount)\n    else:\n        hero.heal(amount)\n    print(hero.status())\nprint("Alive:", hero.is_alive())',
             out="Aria: 70/100\nAria: 90/100\nAria: 100/100\nAria: 0/100 (down)\nAlive: False", tests=[T("limits", "(lambda h: (h.heal(50), h.health, h.take_damage(99), h.status())[1::2])(Hero('Z', 60))", [100, "Z: 1/100"], hidden=True)], hints=["max(0, ...) and min(100, ...).", "self.is_alive() inside status."]),
        task("advanced", "To-do list", "Write a class `TodoList` with `add(task)`, `done(number)` (1-based; returns False for a bad number), `remaining()` (count) and `show()` (returns lines like `1. [x] buy milk`). Run the steps:\n\n```\n1. [x] buy milk\n2. [ ] walk dog\n3. [x] homework\nRemaining: 1\nBad number: 7\n```",
             requirements=["Keep tasks as [text, done] pairs."], constraints=MOD, starter="",
             solution='class TodoList:\n    def __init__(self):\n        self.tasks = []\n\n    def add(self, task):\n        self.tasks.append([task, False])\n\n    def done(self, number):\n        if not 1 <= number <= len(self.tasks):\n            return False\n        self.tasks[number - 1][1] = True\n        return True\n\n    def remaining(self):\n        return sum(1 for _, finished in self.tasks if not finished)\n\n    def show(self):\n        return [f"{n}. [{\'x\' if finished else \' \'}] {text}" for n, (text, finished) in enumerate(self.tasks, start=1)]\n\n\ntodo = TodoList()\nfor task in ["buy milk", "walk dog", "homework"]:\n    todo.add(task)\ntodo.done(1)\ntodo.done(3)\nfor line in todo.show():\n    print(line)\nprint("Remaining:", todo.remaining())\nif not todo.done(7):\n    print("Bad number: 7")',
             out="1. [x] buy milk\n2. [ ] walk dog\n3. [x] homework\nRemaining: 1\nBad number: 7", tests=[T("edges", "(lambda t: (t.add('a'), [t.done(0), t.done(1), t.remaining()])[1])(TodoList())", [False, True, 0], hidden=True)], hints=["Check 1 <= number <= len(self.tasks).", "enumerate(self.tasks, start=1)"]),
        task("debugging", "Fix: missing self", "Two methods are missing `self` in different places. Fix them:\n\n```\nRex says Woof\nRex is 3\n```",
             requirements=["Keep both methods."], constraints=MOD, starter='class Dog:\n    def __init__(self, name, age):\n        self.name = name\n        self.age = age\n\n    def speak():\n        return self.name + " says Woof"\n\n    def info(self):\n        return name + " is " + str(self.age)\n\n\nrex = Dog("Rex", 3)\nprint(rex.speak())\nprint(rex.info())\n',
             solution='class Dog:\n    def __init__(self, name, age):\n        self.name = name\n        self.age = age\n\n    def speak(self):\n        return self.name + " says Woof"\n\n    def info(self):\n        return self.name + " is " + str(self.age)\n\n\nrex = Dog("Rex", 3)\nprint(rex.speak())\nprint(rex.info())', out="Rex says Woof\nRex is 3", hints=["Every method needs self as its first parameter.", "Attributes need self. in front."]),
        task("debugging", "Fix: missing brackets", "The program prints `<bound method ...>` instead of the totals because two method calls are missing their brackets. Fix them:\n\n```\nItems: 2\nTotal: 4.25\n```",
             requirements=["Call the methods."], constraints=MOD, starter='class Basket:\n    def __init__(self):\n        self.prices = []\n\n    def add(self, price):\n        self.prices.append(price)\n\n    def count(self):\n        return len(self.prices)\n\n    def total(self):\n        return sum(self.prices)\n\n\nb = Basket()\nb.add(1.5)\nb.add(2.75)\nprint("Items:", b.count)\nprint("Total:", b.total)\n',
             solution='class Basket:\n    def __init__(self):\n        self.prices = []\n\n    def add(self, price):\n        self.prices.append(price)\n\n    def count(self):\n        return len(self.prices)\n\n    def total(self):\n        return sum(self.prices)\n\n\nb = Basket()\nb.add(1.5)\nb.add(2.75)\nprint("Items:", b.count())\nprint("Total:", b.total())', out="Items: 2\nTotal: 4.25", hints=["b.count is the method itself.", "b.count() runs it."]),
        task("real-world", "Vending machine", "Write a class `Vending` with `insert(pence)`, `buy(item)` and `refund()`. PRICES are in pence. Commands until `quit`: `insert N`, `buy ITEM` (prints `Here is your ITEM`, `Not enough money` or `No such item`), `refund` (prints `Refund: Np`) and `credit`:\n\n```\n> insert 100\n> buy crisps\nNot enough money\n> insert 50\n> buy crisps\nHere is your crisps\n> credit\nCredit: 15p\n> buy gum\nNo such item\n> refund\nRefund: 15p\n> quit\n```",
             requirements=["The machine's state lives in the object."], constraints=MOD + INP, stdin="insert 100\nbuy crisps\ninsert 50\nbuy crisps\ncredit\nbuy gum\nrefund\nquit\n", starter='PRICES = {"crisps": 135, "water": 90, "apple": 60}\n',
             solution='PRICES = {"crisps": 135, "water": 90, "apple": 60}\n\n\nclass Vending:\n    def __init__(self, prices):\n        self.prices = prices\n        self.credit = 0\n\n    def insert(self, pence):\n        self.credit += pence\n\n    def buy(self, item):\n        if item not in self.prices:\n            return "No such item"\n        if self.credit < self.prices[item]:\n            return "Not enough money"\n        self.credit -= self.prices[item]\n        return f"Here is your {item}"\n\n    def refund(self):\n        amount, self.credit = self.credit, 0\n        return amount\n\n\nmachine = Vending(PRICES)\nwhile True:\n    words = input("> ").split()\n    if words == ["quit"]:\n        break\n    if len(words) == 2 and words[0] == "insert" and words[1].isdigit():\n        machine.insert(int(words[1]))\n    elif len(words) == 2 and words[0] == "buy":\n        print(machine.buy(words[1]))\n    elif words == ["refund"]:\n        print(f"Refund: {machine.refund()}p")\n    elif words == ["credit"]:\n        print(f"Credit: {machine.credit}p")\n    else:\n        print("Unknown command")',
             out="> insert 100\n> buy crisps\nNot enough money\n> insert 50\n> buy crisps\nHere is your crisps\n> credit\nCredit: 15p\n> buy gum\nNo such item\n> refund\nRefund: 15p\n> quit", sample_lines=2,
             tests=[T("class", "(lambda v: (v.insert(60), v.buy('apple'), v.refund())[1:])(Vending(PRICES))", ["Here is your apple", 0], hidden=True)], hints=["buy returns the message to print.", "refund hands back the credit and sets it to 0."]),
    ],
    challenge=challenge("Intermediate", "Stopwatch laps",
        "Write a class `Stopwatch` with `lap(seconds)` (records a lap time), `total()`, `best()` and `report()` that returns lines `Lap N: Ss` plus `Best: Lap N`. Record LAPS:\n\n```\nLap 1: 62s\nLap 2: 58s\nLap 3: 60s\nTotal: 180s\nBest: Lap 2\n```",
        requirements=["report uses total() and best()."], constraints=MOD, starter="LAPS = [62, 58, 60]\n",
        solution='class Stopwatch:\n    def __init__(self):\n        self.laps = []\n\n    def lap(self, seconds):\n        self.laps.append(seconds)\n\n    def total(self):\n        return sum(self.laps)\n\n    def best(self):\n        return self.laps.index(min(self.laps)) + 1\n\n    def report(self):\n        lines = [f"Lap {n}: {s}s" for n, s in enumerate(self.laps, start=1)]\n        return lines + [f"Total: {self.total()}s", f"Best: Lap {self.best()}"]\n\n\nLAPS = [62, 58, 60]\nwatch = Stopwatch()\nfor s in LAPS:\n    watch.lap(s)\nprint("\\n".join(watch.report()))',
        out="Lap 1: 62s\nLap 2: 58s\nLap 3: 60s\nTotal: 180s\nBest: Lap 2", tests=[T("best", "(lambda w: (w.lap(5), w.lap(3), w.lap(3), w.best())[3])(Stopwatch())", 2, hidden=True)],
        hints=["laps.index(min(laps)) + 1 gives the lap number.", "Call self.total() and self.best() in report."]),
)


L6 = lesson(
    title="Inheritance",
    minutes=45,
    objectives=[
        "Make a child class that inherits from a parent class.",
        "Override a parent's method with a new version.",
        "Use `super()` to run the parent's version as well.",
        "Check relationships with `isinstance()` and `issubclass()`.",
        "Decide when inheritance is the right tool.",
    ],
    intro=P("""
        Dogs, cats and parrots are all animals: they all have a name and can describe themselves, but each makes a different sound. Writing three separate classes would repeat the shared parts three times.

        **Inheritance** lets you write the shared parts once in a parent class, and have each child class add or change only what's different.
    """),
    definition=P("""
        A **child class** (or subclass) inherits everything from its **parent class** (or base class):

        ```
        class Animal:
            def __init__(self, name):
                self.name = name

        class Dog(Animal):          # Dog inherits from Animal
            def speak(self):
                return "Woof"
        ```

        A Dog has Animal's constructor and attributes, plus its own `speak` method. A Dog **is an** Animal.
    """),
    why=P("""
        - **No repetition**: shared code lives in one place.
        - **Easy to extend**: a new animal is just a few lines.
        - **One fix, everywhere**: fixing the parent fixes all its children.
    """),
    how=P("""
        1. Write the parent class with the shared attributes and methods.
        2. Write `class Child(Parent):`: the child gets everything from the parent.
        3. Add new methods to the child, or **override** a parent method by defining one with the same name.
        4. Call `super().method(...)` to run the parent's version from inside the child's.
        5. Python looks for a method in the child first, then the parent.
    """),
    syntax=dict(
        code=D('''
            class Animal:
                def __init__(self, name):
                    self.name = name
                def speak(self):
                    return "..."

            class Dog(Animal):
                def speak(self):
                    return "Woof"

            print(Dog("Rex").name, Dog("Rex").speak(), Animal("x").speak())
        '''),
        notes=[
            "The parent class.",
            "Its constructor...",
            "...is inherited by every child.",
            "A general method.",
            "The parent's version.",
            "Dog inherits from Animal.",
            "Dog overrides speak...",
            "...with its own version.",
            "Rex Woof ...",
        ],
    ),
    explanation=[
        dict(heading="Parent and child classes", body=P("""
            `class Dog(Animal):` makes Dog a child of Animal. Everything Animal has (attributes set in its constructor, methods, class attributes) Dog has too, without writing it again. A child can also add its own new methods.
        """)),
        dict(heading="Overriding methods", body=P("""
            If the child defines a method with the same name as the parent's, the child's version wins for child objects:

            ```
            class Cat(Animal):
                def speak(self):
                    return "Meow"
            ```

            Parent methods that call `self.speak()` automatically use the right version for each object.
        """)),
        dict(heading="super()", body=P("""
            `super()` reaches the parent's version, usually to extend rather than replace it:

            ```
            class Dog(Animal):
                def __init__(self, name, breed):
                    super().__init__(name)    # the parent sets self.name
                    self.breed = breed        # then the child adds its own
            ```
        """)),
        dict(heading="isinstance and issubclass", body=P("""
            ```
            rex = Dog("Rex", "collie")
            isinstance(rex, Dog)       # True
            isinstance(rex, Animal)    # True: a Dog is an Animal
            issubclass(Dog, Animal)    # True
            issubclass(Animal, Dog)    # False
            ```
        """)),
        dict(heading="When to inherit", body=P("""
            Use inheritance for an **is-a** relationship: a Dog is an Animal, a SavingsAccount is an Account. If the honest sentence is "has a" (a Car has an Engine), use composition instead (lesson 11). Keep hierarchies shallow: one or two levels is plenty.
        """)),
    ],
    examples=[
        example("Inheriting everything", '''
            class Animal:
                def __init__(self, name):
                    self.name = name

                def describe(self):
                    return f"{self.name} is an animal"

            class Dog(Animal):
                pass

            print(Dog("Rex").describe())
        ''', "Rex is an animal", [
            "The parent class.",
            "Its constructor.",
            "Store the name.",
            "A parent method.",
            "Uses the name.",
            "Dog inherits from Animal...",
            "...and adds nothing.",
            "Dog still has the constructor and describe.",
        ]),
        example("Overriding a method", '''
            class Animal:
                def speak(self):
                    return "..."

            class Dog(Animal):
                def speak(self):
                    return "Woof"

            class Fish(Animal):
                pass

            print(Dog().speak(), Fish().speak())
        ''', "Woof ...", [
            "The parent.",
            "A general version.",
            "Returns ...",
            "A child.",
            "Its own version.",
            "Returns Woof.",
            "Another child...",
            "...that doesn't override speak.",
            "Dog uses its own; Fish uses the parent's.",
        ]),
        example("Parent methods use the child's version", '''
            class Animal:
                def __init__(self, name):
                    self.name = name

                def speak(self):
                    return "..."

                def describe(self):
                    return f"{self.name} says {self.speak()}"

            class Cat(Animal):
                def speak(self):
                    return "Meow"

            print(Cat("Tom").describe())
        ''', "Tom says Meow", [
            "The parent.",
            "Constructor.",
            "Name.",
            "General speak.",
            "Returns ...",
            "describe calls self.speak()...",
            "...which finds the right version for each object.",
            "A child.",
            "Overrides speak.",
            "Returns Meow.",
            "describe comes from Animal, speak from Cat.",
        ]),
        example("Extending with super()", '''
            class Animal:
                def __init__(self, name):
                    self.name = name

            class Dog(Animal):
                def __init__(self, name, breed):
                    super().__init__(name)
                    self.breed = breed

            rex = Dog("Rex", "collie")
            print(rex.name, rex.breed)
        ''', "Rex collie", [
            "The parent.",
            "Its constructor.",
            "Sets the name.",
            "A child.",
            "Its own constructor with an extra value.",
            "Let the parent set the name...",
            "...then add the breed.",
            "Make a dog.",
            "It has both.",
        ]),
        example("Checking relationships", '''
            class Animal:
                pass

            class Dog(Animal):
                pass

            rex = Dog()
            print(isinstance(rex, Dog), isinstance(rex, Animal))
            print(issubclass(Dog, Animal), issubclass(Animal, Dog))
        ''', "True True\nTrue False", [
            "The parent.",
            "Empty.",
            "The child.",
            "Empty.",
            "A dog.",
            "It's a Dog and an Animal.",
            "Dog is a subclass of Animal, not the other way round.",
        ]),
    ],
    applications=[
        dict(title="Games", body="Enemy, with Zombie and Dragon children that move differently."),
        dict(title="Banking", body="Account, with SavingsAccount adding interest."),
        dict(title="School", body="Person, with Student and Teacher children."),
        dict(title="Python itself", body="Every exception class inherits from Exception."),
    ],
    comparison=dict(
        title="Override versus extend",
        intro="Two ways a child can change a parent's method.",
        columns=["", "Override", "Extend with super()"],
        rows=[
            ["The parent's code", "doesn't run", "runs too"],
            ["Typical use", "a different sound", "extra setup in __init__"],
            ["Written as", "def speak(self): ...", "super().__init__(name); ..."],
        ],
    ),
    mistakes=[
        mistake("Forgetting super().__init__", '''
            class Dog(Animal):
                def __init__(self, name, breed):
                    self.breed = breed        # self.name never set!
        ''', '''
            class Dog(Animal):
                def __init__(self, name, breed):
                    super().__init__(name)
                    self.breed = breed
        ''', "A child constructor replaces the parent's unless you call it."),
        mistake("Inheriting for has-a", '''
            class Car(Engine): ...      # a car isn't an engine
        ''', '''
            class Car:
                def __init__(self):
                    self.engine = Engine()
        ''', "Use composition when the thing has a part."),
        mistake("Copying parent code into the child", '''
            class Dog(Animal):
                def describe(self):       # same as Animal's
                    return f"{self.name} says {self.speak()}"
        ''', '''
            class Dog(Animal):
                def speak(self):
                    return "Woof"
        ''', "Override only what's different."),
        mistake("Parent and child the wrong way round", '''
            issubclass(Animal, Dog)     # False
        ''', '''
            issubclass(Dog, Animal)     # True
        ''', "The child comes first: issubclass(child, parent)."),
    ],
    best=[
        "Inherit only for is-a relationships.",
        "Put shared behaviour in the parent.",
        "Override only what differs.",
        "Call super().__init__(...) first in a child's constructor.",
        "Keep the family tree shallow.",
    ],
    summary=[
        "class Child(Parent): inherits everything from the parent.",
        "A method with the same name overrides the parent's.",
        "super() runs the parent's version.",
        "A child object is an instance of its parent class too.",
        "Use inheritance for is-a, composition for has-a.",
    ],
    quiz=[
        output('''
            class A:
                def hi(self):
                    return "A"
            class B(A):
                pass
            print(B().hi())
        ''', ["A", "B", "Error"], 0, "B inherits hi from A.",
            whys={1: "B doesn't override hi.", 2: "B has every method A has."}, topic="Parent and child classes"),
        output('''
            class A:
                def hi(self):
                    return "A"
            class B(A):
                def hi(self):
                    return "B"
            print(A().hi(), B().hi())
        ''', ["A B", "B B", "A A"], 0, "B's version overrides A's for B objects only.",
            whys={1: "A objects use A's version.", 2: "B overrides hi."}, topic="Overriding methods"),
        output('''
            class A:
                def __init__(self):
                    self.x = 1
            class B(A):
                def __init__(self):
                    super().__init__()
                    self.y = 2
            b = B()
            print(b.x + b.y)
        ''', ["3", "2", "AttributeError"], 0, "super().__init__() sets x; then B sets y.",
            whys={1: "x is set by the parent.", 2: "super() ran the parent's constructor."}, topic="super()"),
        output('''
            class A:
                pass
            class B(A):
                pass
            print(isinstance(A(), B), issubclass(B, A))
        ''', ["False True", "True True", "True False"], 0, "An A isn't a B, but B is a kind of A.",
            whys={1: "A objects aren't Bs.", 2: "B inherits from A."}, topic="isinstance and issubclass"),
        choice("Which relationship suits inheritance?", ["A SavingsAccount is an Account", "A Car has an Engine", "A Library has Books", "A Team has Players"], 0,
               "Inheritance models is-a.", whys={1: "That's has-a: composition.", 2: "That's has-a.", 3: "That's has-a."}, topic="When to inherit"),
        choice("What does `super().__init__(name)` do in a child's constructor?", ["Runs the parent's constructor so it can set up its attributes", "Creates a second object", "Deletes the parent", "Calls the child's constructor again"], 0,
               "It reaches the parent's version.", whys={1: "Still one object.", 2: "Nothing is deleted.", 3: "That would loop forever."}, topic="super()"),
        error('''
            class Animal:
                def __init__(self, name):
                    self.name = name
            class Dog(Animal):
                def __init__(self, name, breed):
                    self.breed = breed
            print(Dog("Rex", "pug").name)
        ''', 6, "Dog's constructor never calls super().__init__, so name is never set.", raises="AttributeError", topic="super()"),
        blanks("Complete the code so it prints `Tweet`.", '''
            class Bird:
                def sound(self):
                    return "..."
            class Robin(___):
                def ___(self):
                    return "Tweet"
            print(Robin().sound())
        ''', ["Bird", "sound", "super", "speak"], ["Bird", "sound"], "Inherit from Bird and override sound.", expect="Tweet", topic="Overriding methods"),
        match([["class Dog(Animal):", "Dog inherits from Animal"], ["def speak(self): (in Dog)", "Overrides the parent's method"], ["super().__init__(name)", "Runs the parent's constructor"], ["issubclass(Dog, Animal)", "Checks the relationship"]],
              prompt="Match each line to what it does.", topic="Parent and child classes"),
        arrange("Arrange the lines so the program prints `Rex says Woof`.", ["class Animal:", "    def __init__(self, name):", "        self.name = name", "class Dog(Animal):", "    def speak(self):", '        return self.name + " says Woof"', 'print(Dog("Rex").speak())'],
                "Parent, child, call.", expect="Rex says Woof", topic="Parent and child classes"),
        write("Write a class `Vehicle` whose `wheels()` returns 4, and a child `Bike` that overrides it to return 2. Print `Vehicle().wheels()` and `Bike().wheels()` on one line: `4 2`.", "4 2", '''
            class Vehicle:
                def wheels(self):
                    return 4

            class Bike(Vehicle):
                def wheels(self):
                    return 2

            print(Vehicle().wheels(), Bike().wheels())
        ''', "class Bike(Vehicle):", topic="Overriding methods"),
    ],
    tasks=[
        task("easy", "A child class", "Make `Dog` and `Cat` children of `Animal` that override `speak()`. Print each animal's `describe()`:\n\n```\nRex says Woof\nTom says Meow\nGeneric says ...\n```",
             requirements=["Don't copy describe into the children."], constraints=MOD, starter="class Animal:\n    def __init__(self, name):\n        self.name = name\n\n    def speak(self):\n        return \"...\"\n\n    def describe(self):\n        return f\"{self.name} says {self.speak()}\"\n\n\n",
             solution=ANIMALS + 'for animal in [Dog("Rex"), Cat("Tom"), Animal("Generic")]:\n    print(animal.describe())', out="Rex says Woof\nTom says Meow\nGeneric says ...",
             tests=[T("subclasses", "issubclass(Dog, Animal) and issubclass(Cat, Animal)", True, hidden=True), T("not copied", "'describe' not in vars(Dog) and 'describe' not in vars(Cat)", True, hidden=True)], hints=["class Dog(Animal):", "Only speak goes in Dog and Cat."]),
        task("easy", "Inherit without changes", "Make `Manager` a child of `Employee` that adds nothing (use `pass`). Show that a manager can do everything an employee can:\n\n```\nAna works at Cafe Ten\nAna is an Employee: True\n```",
             requirements=["Manager's body is just pass."], constraints=MOD, starter="class Employee:\n    company = \"Cafe Ten\"\n\n    def __init__(self, name):\n        self.name = name\n\n    def intro(self):\n        return f\"{self.name} works at {self.company}\"\n\n\n",
             solution='class Employee:\n    company = "Cafe Ten"\n\n    def __init__(self, name):\n        self.name = name\n\n    def intro(self):\n        return f"{self.name} works at {self.company}"\n\n\nclass Manager(Employee):\n    pass\n\n\nana = Manager("Ana")\nprint(ana.intro())\nprint(f"{ana.name} is an Employee: {isinstance(ana, Employee)}")', out="Ana works at Cafe Ten\nAna is an Employee: True",
             tests=[T("child", "issubclass(Manager, Employee)", True, hidden=True)], hints=["class Manager(Employee):\n    pass", "isinstance(ana, Employee)"]),
        task("easy", "Add a method", "Make `Square` a child of `Shape` and give it its own `area()` method (Shape doesn't have one). Print:\n\n```\nSquare with side 4\nArea: 16\n```",
             requirements=["Square adds area(); describe comes from Shape."], constraints=MOD, starter="class Shape:\n    def __init__(self, side):\n        self.side = side\n\n    def describe(self):\n        return f\"{type(self).__name__} with side {self.side}\"\n\n\n",
             solution='class Shape:\n    def __init__(self, side):\n        self.side = side\n\n    def describe(self):\n        return f"{type(self).__name__} with side {self.side}"\n\n\nclass Square(Shape):\n    def area(self):\n        return self.side ** 2\n\n\ns = Square(4)\nprint(s.describe())\nprint("Area:", s.area())', out="Square with side 4\nArea: 16",
             tests=[T("area", "Square(3).area()", 9, hidden=True), T("Shape has none", "hasattr(Shape, 'area')", False, hidden=True)], hints=["class Square(Shape):", "return self.side ** 2"]),
        task("easy", "Family check", "Print the isinstance and issubclass results shown:\n\n```\nrex is a Dog: True\nrex is an Animal: True\nAnimal is a subclass of Dog: False\nDog is a subclass of Animal: True\n```",
             requirements=["Use isinstance and issubclass."], constraints=MOD, starter="class Animal:\n    pass\n\n\nclass Dog(Animal):\n    pass\n\n\nrex = Dog()\n",
             solution='class Animal:\n    pass\n\n\nclass Dog(Animal):\n    pass\n\n\nrex = Dog()\nprint("rex is a Dog:", isinstance(rex, Dog))\nprint("rex is an Animal:", isinstance(rex, Animal))\nprint("Animal is a subclass of Dog:", issubclass(Animal, Dog))\nprint("Dog is a subclass of Animal:", issubclass(Dog, Animal))', out="rex is a Dog: True\nrex is an Animal: True\nAnimal is a subclass of Dog: False\nDog is a subclass of Animal: True",
             tests=[T("calls", "_calls('issubclass') >= 2 and _calls('isinstance') >= 2", True, hidden=True)], hints=["isinstance(object, Class)", "issubclass(Child, Parent)"]),
        task("easy", "Different greetings", "Make `Teacher` and `Student` children of `Person`, each overriding `greet()`:\n\n```\nGood morning, I'm Ms Khan\nHi, I'm Sam\nHello, I'm Alex\n```",
             requirements=["Person's greet says Hello."], constraints=MOD, starter="class Person:\n    def __init__(self, name):\n        self.name = name\n\n    def greet(self):\n        return f\"Hello, I'm {self.name}\"\n\n\n",
             solution='class Person:\n    def __init__(self, name):\n        self.name = name\n\n    def greet(self):\n        return f"Hello, I\'m {self.name}"\n\n\nclass Teacher(Person):\n    def greet(self):\n        return f"Good morning, I\'m {self.name}"\n\n\nclass Student(Person):\n    def greet(self):\n        return f"Hi, I\'m {self.name}"\n\n\nfor p in [Teacher("Ms Khan"), Student("Sam"), Person("Alex")]:\n    print(p.greet())', out="Good morning, I'm Ms Khan\nHi, I'm Sam\nHello, I'm Alex",
             tests=[T("subclasses", "issubclass(Teacher, Person) and issubclass(Student, Person)", True, hidden=True)], hints=["class Teacher(Person):", "Override greet in each."]),
        task("intermediate", "Extend the constructor", "Make `Dog(name, breed)` a child of `Animal` that calls `super().__init__(name)` and adds `breed`. Print:\n\n```\nRex the collie\nTom the poodle\n```",
             requirements=["Use super()."], constraints=MOD, starter="class Animal:\n    def __init__(self, name):\n        self.name = name\n\n\n",
             solution='class Animal:\n    def __init__(self, name):\n        self.name = name\n\n\nclass Dog(Animal):\n    def __init__(self, name, breed):\n        super().__init__(name)\n        self.breed = breed\n\n\nfor d in [Dog("Rex", "collie"), Dog("Tom", "poodle")]:\n    print(f"{d.name} the {d.breed}")', out="Rex the collie\nTom the poodle",
             tests=[T("super", "'super().__init__' in _SOURCE", True, hidden=True)], hints=["super().__init__(name)", "Then self.breed = breed."]),
        task("intermediate", "Savings account", "Make `SavingsAccount(owner, balance, rate)` a child of `Account` that adds `add_interest()` (balance grows by rate percent, rounded to 2 places). Deposit 50, add interest twice:\n\n```\nAfter deposit: 150\nAfter interest: 153.0\nAfter interest: 156.06\n```",
             requirements=["Reuse deposit from Account."], constraints=MOD, starter=ACCOUNT,
             solution=ACCOUNT + 'class SavingsAccount(Account):\n    def __init__(self, owner, balance, rate):\n        super().__init__(owner, balance)\n        self.rate = rate\n\n    def add_interest(self):\n        self.balance = round(self.balance * (1 + self.rate / 100), 2)\n\n\nacc = SavingsAccount("Ana", 100, 2)\nacc.deposit(50)\nprint("After deposit:", acc.balance)\nfor _ in range(2):\n    acc.add_interest()\n    print("After interest:", acc.balance)',
             out="After deposit: 150\nAfter interest: 153.0\nAfter interest: 156.06", tests=[T("inherits", "issubclass(SavingsAccount, Account) and 'deposit' not in vars(SavingsAccount)", True, hidden=True), T("withdraw", "(lambda a: (a.withdraw(5), a.balance))(SavingsAccount('x', 10, 1))", [True, 5], hidden=True)], hints=["super().__init__(owner, balance)", "balance * (1 + rate / 100)"]),
        task("intermediate", "Extend a method", "`Employee.pay()` returns the salary. Make `Manager` override `pay()` to return the parent's pay plus a bonus, using `super().pay()`:\n\n```\nAna: 2000\nBo: 2500\n```",
             requirements=["Use super().pay()."], constraints=MOD, starter="class Employee:\n    def __init__(self, name, salary):\n        self.name = name\n        self.salary = salary\n\n    def pay(self):\n        return self.salary\n\n\n",
             solution='class Employee:\n    def __init__(self, name, salary):\n        self.name = name\n        self.salary = salary\n\n    def pay(self):\n        return self.salary\n\n\nclass Manager(Employee):\n    def __init__(self, name, salary, bonus):\n        super().__init__(name, salary)\n        self.bonus = bonus\n\n    def pay(self):\n        return super().pay() + self.bonus\n\n\nfor e in [Employee("Ana", 2000), Manager("Bo", 2100, 400)]:\n    print(f"{e.name}: {e.pay()}")', out="Ana: 2000\nBo: 2500",
             tests=[T("super().pay", "'super().pay()' in _SOURCE", True, hidden=True), T("bonus", "Manager('x', 10, 5).pay()", 15, hidden=True)], hints=["super().pay() is the parent's answer.", "Add self.bonus to it."]),
        task("intermediate", "Shapes family", "Make `Rectangle(w, h)` and `Circle(r)` children of `Shape`, each with `area()` (circle rounded to 2 places with math.pi). Shape's `describe()` uses `self.area()`:\n\n```\nRectangle: area 12\nCircle: area 12.57\n```",
             requirements=["describe stays in Shape."], constraints=MOD, starter="import math\n\n\nclass Shape:\n    def area(self):\n        return 0\n\n    def describe(self):\n        return f\"{type(self).__name__}: area {self.area()}\"\n\n\n",
             solution='import math\n\n\nclass Shape:\n    def area(self):\n        return 0\n\n    def describe(self):\n        return f"{type(self).__name__}: area {self.area()}"\n\n\nclass Rectangle(Shape):\n    def __init__(self, w, h):\n        self.w = w\n        self.h = h\n\n    def area(self):\n        return self.w * self.h\n\n\nclass Circle(Shape):\n    def __init__(self, r):\n        self.r = r\n\n    def area(self):\n        return round(math.pi * self.r ** 2, 2)\n\n\nfor shape in [Rectangle(3, 4), Circle(2)]:\n    print(shape.describe())',
             out="Rectangle: area 12\nCircle: area 12.57", tests=[T("describe in Shape only", "'describe' not in vars(Rectangle) and 'describe' not in vars(Circle)", True, hidden=True)], hints=["Each child has its own __init__ and area.", "describe calls self.area(), which finds the child's."]),
        task("intermediate", "Three generations", "`Vehicle` → `Car` → `ElectricCar`. Each level adds something: Vehicle stores `name`, Car adds `seats`, ElectricCar adds `range_km`. Each constructor calls super(). Print:\n\n```\nZap: 5 seats, 400 km\nElectricCar is a Vehicle: True\n```",
             requirements=["Each constructor calls super().__init__."], constraints=MOD, starter="",
             solution='class Vehicle:\n    def __init__(self, name):\n        self.name = name\n\n\nclass Car(Vehicle):\n    def __init__(self, name, seats):\n        super().__init__(name)\n        self.seats = seats\n\n\nclass ElectricCar(Car):\n    def __init__(self, name, seats, range_km):\n        super().__init__(name, seats)\n        self.range_km = range_km\n\n\nzap = ElectricCar("Zap", 5, 400)\nprint(f"{zap.name}: {zap.seats} seats, {zap.range_km} km")\nprint("ElectricCar is a Vehicle:", issubclass(ElectricCar, Vehicle))',
             out="Zap: 5 seats, 400 km\nElectricCar is a Vehicle: True", tests=[T("chain", "issubclass(ElectricCar, Car) and issubclass(Car, Vehicle) and _SOURCE.count('super().__init__') >= 2", True, hidden=True)], hints=["class ElectricCar(Car):", "super().__init__(name, seats) in ElectricCar."]),
        task("advanced", "Enemies", "Write `Enemy(name, health)` with `hit(damage)` and `is_alive()`. `Armoured` takes only half damage (rounded down) by overriding `hit` and calling `super().hit(...)`. `Healer` heals 5 after every hit (never above its starting health). Hit each enemy with 20 twice:\n\n```\nGoblin: 10\nKnight: 30\nMonk: 20\n```",
             requirements=["Children use super().hit."], constraints=MOD, starter="",
             solution='class Enemy:\n    def __init__(self, name, health):\n        self.name = name\n        self.health = health\n        self.max_health = health\n\n    def hit(self, damage):\n        self.health = max(0, self.health - damage)\n\n    def is_alive(self):\n        return self.health > 0\n\n\nclass Armoured(Enemy):\n    def hit(self, damage):\n        super().hit(damage // 2)\n\n\nclass Healer(Enemy):\n    def hit(self, damage):\n        super().hit(damage)\n        if self.is_alive():\n            self.health = min(self.max_health, self.health + 5)\n\n\nenemies = [Enemy("Goblin", 50), Armoured("Knight", 50), Healer("Monk", 50)]\nfor e in enemies:\n    e.hit(20)\n    e.hit(20)\n    print(f"{e.name}: {e.health}")',
             out="Goblin: 10\nKnight: 30\nMonk: 20", tests=[T("super().hit", "_SOURCE.count('super().hit') >= 2", True, hidden=True), T("dead healer", "(lambda h: (h.hit(50), h.health)[1])(Healer('x', 10))", 0, hidden=True)], hints=["Armoured: super().hit(damage // 2)", "Healer heals only if still alive."]),
        task("advanced", "Library items", "Write `Item(title, days)` with `loan_text()` returning `TITLE: back in DAYS days`. `Book` lends for 21 days, `DVD` for 7 and charges £1 (`fee()`); `Item.fee()` returns 0. Print each item and the total fees:\n\n```\nWonder: back in 21 days, fee £0\nUp: back in 7 days, fee £1\nHoles: back in 21 days, fee £0\nTotal fees: £1\n```",
             requirements=["Book and DVD set days with super().__init__."], constraints=MOD, starter='',
             solution='class Item:\n    def __init__(self, title, days):\n        self.title = title\n        self.days = days\n\n    def fee(self):\n        return 0\n\n    def loan_text(self):\n        return f"{self.title}: back in {self.days} days, fee £{self.fee()}"\n\n\nclass Book(Item):\n    def __init__(self, title):\n        super().__init__(title, 21)\n\n\nclass DVD(Item):\n    def __init__(self, title):\n        super().__init__(title, 7)\n\n    def fee(self):\n        return 1\n\n\nloans = [Book("Wonder"), DVD("Up"), Book("Holes")]\nfor item in loans:\n    print(item.loan_text())\nprint(f"Total fees: £{sum(i.fee() for i in loans)}")',
             out="Wonder: back in 21 days, fee £0\nUp: back in 7 days, fee £1\nHoles: back in 21 days, fee £0\nTotal fees: £1", tests=[T("classes", "[Book('a').days, DVD('b').days, DVD('b').fee(), issubclass(DVD, Item)]", [21, 7, 1, True], hidden=True)], hints=["super().__init__(title, 21)", "loan_text calls self.fee()."]),
        task("advanced", "Custom exceptions", "Exceptions are classes too. Write `ShopError(Exception)` and children `OutOfStock` and `UnknownItem`. `buy(item)` raises the right one. Catch them by their **parent** class and print the class name and message:\n\n```\nBought tea\nOutOfStock: cake is sold out\nUnknownItem: no such item: soup\n```",
             requirements=["One except ShopError catches both."], constraints=MOD, starter='STOCK = {"tea": 3, "cake": 0}\n',
             solution='STOCK = {"tea": 3, "cake": 0}\n\n\nclass ShopError(Exception):\n    pass\n\n\nclass OutOfStock(ShopError):\n    pass\n\n\nclass UnknownItem(ShopError):\n    pass\n\n\ndef buy(item):\n    if item not in STOCK:\n        raise UnknownItem(f"no such item: {item}")\n    if STOCK[item] == 0:\n        raise OutOfStock(f"{item} is sold out")\n    STOCK[item] -= 1\n\n\nfor item in ["tea", "cake", "soup"]:\n    try:\n        buy(item)\n    except ShopError as e:\n        print(f"{type(e).__name__}: {e}")\n    else:\n        print("Bought", item)',
             out="Bought tea\nOutOfStock: cake is sold out\nUnknownItem: no such item: soup", tests=[T("family", "[issubclass(OutOfStock, ShopError), issubclass(UnknownItem, ShopError), issubclass(ShopError, Exception)]", [True, True, True], hidden=True), T("one except", "_SOURCE.count('except') == 1", True, hidden=True)], hints=["class ShopError(Exception): pass", "except ShopError catches its children."]),
        task("debugging", "Fix: lost name", "`Cat`'s constructor forgets to call the parent's, so `name` is never set. Fix it:\n\n```\nTom (ginger)\n```",
             requirements=["Use super()."], constraints=MOD, starter='class Animal:\n    def __init__(self, name):\n        self.name = name\n\n\nclass Cat(Animal):\n    def __init__(self, name, colour):\n        self.colour = colour\n\n\ntom = Cat("Tom", "ginger")\nprint(f"{tom.name} ({tom.colour})")\n',
             solution='class Animal:\n    def __init__(self, name):\n        self.name = name\n\n\nclass Cat(Animal):\n    def __init__(self, name, colour):\n        super().__init__(name)\n        self.colour = colour\n\n\ntom = Cat("Tom", "ginger")\nprint(f"{tom.name} ({tom.colour})")', out="Tom (ginger)", tests=[T("super", "'super().__init__(name)' in _SOURCE", True, hidden=True)], hints=["The child's constructor replaces the parent's.", "super().__init__(name)"]),
        task("debugging", "Fix: wrong parent", "`Penguin` should inherit from `Bird`, and its method name has a typo so it never overrides `move`. Fix both:\n\n```\nRobin flies\nPingu swims\n```",
             requirements=["Penguin overrides move."], constraints=MOD, starter='class Bird:\n    def __init__(self, name):\n        self.name = name\n\n    def move(self):\n        return f"{self.name} flies"\n\n\nclass Penguin:\n    def mvoe(self):\n        return f"{self.name} swims"\n\n\nfor b in [Bird("Robin"), Penguin("Pingu")]:\n    print(b.move())\n',
             solution='class Bird:\n    def __init__(self, name):\n        self.name = name\n\n    def move(self):\n        return f"{self.name} flies"\n\n\nclass Penguin(Bird):\n    def move(self):\n        return f"{self.name} swims"\n\n\nfor b in [Bird("Robin"), Penguin("Pingu")]:\n    print(b.move())', out="Robin flies\nPingu swims", tests=[T("parent", "issubclass(Penguin, Bird)", True, hidden=True)], hints=["class Penguin(Bird):", "The method must be called move."]),
        task("real-world", "Staff payroll", "Write `Employee(name, rate)` with `pay(hours)` (rate × hours), `Manager` (adds a £200 bonus with super().pay) and `Intern` (paid at most 20 hours). Read lines `ROLE NAME HOURS` until `done` and print each payslip and the total. Unknown roles print `Unknown role`:\n\n```\nStaff: employee Ana 30\nAna: £360\nStaff: manager Bo 40\nBo: £800\nStaff: intern Cy 35\nCy: £160\nStaff: boss Dee 10\nUnknown role\nStaff: done\nTotal: £1320\n```",
             requirements=["Rates: employee 12, manager 15, intern 8; choose the class from a dictionary."], constraints=MOD + INP, stdin="employee Ana 30\nmanager Bo 40\nintern Cy 35\nboss Dee 10\ndone\n", starter="",
             solution='class Employee:\n    rate = 12\n\n    def __init__(self, name):\n        self.name = name\n\n    def pay(self, hours):\n        return self.rate * hours\n\n\nclass Manager(Employee):\n    rate = 15\n\n    def pay(self, hours):\n        return super().pay(hours) + 200\n\n\nclass Intern(Employee):\n    rate = 8\n\n    def pay(self, hours):\n        return super().pay(min(hours, 20))\n\n\nROLES = {"employee": Employee, "manager": Manager, "intern": Intern}\ntotal = 0\nwhile True:\n    line = input("Staff: ").split()\n    if line == ["done"]:\n        break\n    if len(line) != 3 or line[0] not in ROLES or not line[2].isdigit():\n        print("Unknown role")\n        continue\n    worker = ROLES[line[0]](line[1])\n    amount = worker.pay(int(line[2]))\n    total += amount\n    print(f"{worker.name}: £{amount}")\nprint(f"Total: £{total}")',
             out="Staff: employee Ana 30\nAna: £360\nStaff: manager Bo 40\nBo: £800\nStaff: intern Cy 35\nCy: £160\nStaff: boss Dee 10\nUnknown role\nStaff: done\nTotal: £1320", sample_lines=2,
             tests=[T("classes", "[Employee('a').pay(2), Manager('b').pay(2), Intern('c').pay(25), issubclass(Intern, Employee)]", [24, 230, 160, True], hidden=True)], hints=["Each class can set its own rate as a class attribute.", "A dictionary maps role words to classes."]),
    ],
    challenge=challenge("Intermediate", "Pet sounds",
        "Make `Dog`, `Cat` and `Cow` children of `Animal`, overriding `sound()`. Animal's `speak(times)` returns the sound repeated with spaces. Print each:\n\n```\nRex: woof woof\nTom: meow\nDaisy: moo moo moo\n```",
        requirements=["speak lives only in Animal."], constraints=MOD, starter="class Animal:\n    def __init__(self, name):\n        self.name = name\n\n    def sound(self):\n        return \"...\"\n\n\n",
        solution='class Animal:\n    def __init__(self, name):\n        self.name = name\n\n    def sound(self):\n        return "..."\n\n    def speak(self, times):\n        return " ".join([self.sound()] * times)\n\n\nclass Dog(Animal):\n    def sound(self):\n        return "woof"\n\n\nclass Cat(Animal):\n    def sound(self):\n        return "meow"\n\n\nclass Cow(Animal):\n    def sound(self):\n        return "moo"\n\n\nfor animal, times in [(Dog("Rex"), 2), (Cat("Tom"), 1), (Cow("Daisy"), 3)]:\n    print(f"{animal.name}: {animal.speak(times)}")',
        out="Rex: woof woof\nTom: meow\nDaisy: moo moo moo", tests=[T("speak only in Animal", "all('speak' not in vars(c) for c in [Dog, Cat, Cow])", True, hidden=True)],
        hints=["\" \".join([self.sound()] * times)", "Children only override sound."]),
)

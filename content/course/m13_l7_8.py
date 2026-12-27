"""Module 13, lessons 7-8: Encapsulation and Polymorphism."""
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD

TEMP = D('''
    class Thermostat:
        def __init__(self, celsius):
            self.celsius = celsius

        @property
        def celsius(self):
            return self._celsius

        @celsius.setter
        def celsius(self, value):
            if not 5 <= value <= 30:
                raise ValueError("temperature must be 5-30")
            self._celsius = value
''') + "\n\n"

SHAPES = D('''
    import math


    class Square:
        def __init__(self, side):
            self.side = side

        def area(self):
            return self.side ** 2


    class Circle:
        def __init__(self, radius):
            self.radius = radius

        def area(self):
            return round(math.pi * self.radius ** 2, 2)


    class Triangle:
        def __init__(self, base, height):
            self.base = base
            self.height = height

        def area(self):
            return self.base * self.height / 2
''') + "\n\n"

L7 = lesson(
    title="Encapsulation",
    minutes=45,
    objectives=[
        "Mark attributes as internal with a leading underscore.",
        "Explain name mangling with two underscores.",
        "Control access through getter and setter methods.",
        "Use `@property` to make a method look like an attribute.",
        "Keep an object's data valid with checks in setters.",
    ],
    intro=P("""
        Anyone can write `acc.balance = -1000000`. Nothing stops them, and the account is now nonsense. **Encapsulation** means bundling an object's data with the methods that look after it, and steering other code to use those methods instead of poking at the data directly.
    """),
    definition=P("""
        **Encapsulation** hides an object's inner details behind a small set of methods:

        ```
        class Account:
            def __init__(self):
                self._balance = 0          # internal: please don't touch

            @property
            def balance(self):             # read it like an attribute
                return self._balance

            def deposit(self, amount):     # change it only through methods
                if amount <= 0:
                    raise ValueError("amount must be positive")
                self._balance += amount
        ```
    """),
    why=P("""
        - **Valid data**: every change goes through a check.
        - **Freedom to change**: the inside can be rewritten without breaking code that uses the class.
        - **Simpler use**: other programmers only need to know the public methods.
    """),
    how=P("""
        1. Store internal data with a leading underscore: `self._balance`.
        2. Offer methods for the things others should do: `deposit`, `withdraw`.
        3. Use `@property` to let others **read** a value as `acc.balance`.
        4. Add a `@balance.setter` only if others may change it, and check the value there.
        5. Leave out the setter to make it read-only.
    """),
    syntax=dict(
        code=D('''
            class Pet:
                def __init__(self, age):
                    self.age = age
                @property
                def age(self):
                    return self._age
                @age.setter
                def age(self, value):
                    if value < 0:
                        raise ValueError("age can't be negative")
                    self._age = value
        '''),
        notes=[
            "The class.",
            "The constructor.",
            "This goes through the setter below, so it's checked too.",
            "Turns the next method into a property.",
            "Reading pet.age runs this.",
            "The real value lives in _age.",
            "Marks the setter for age.",
            "pet.age = value runs this.",
            "Check the new value.",
            "Refuse bad values.",
            "Store good ones.",
        ],
    ),
    explanation=[
        dict(heading="Public and private by convention", body=P("""
            Python has no truly private attributes. Instead there's a convention:

            - `name`: public, use freely.
            - `_name`: internal. Code outside the class shouldn't use it, though it can.

            Methods can be internal too: `def _recalculate(self):`.
        """)),
        dict(heading="Name mangling", body=P("""
            Two leading underscores make Python rename the attribute:

            ```
            self.__pin = 1234     # stored as _Account__pin
            acc.__pin             # AttributeError
            ```

            This mainly stops child classes clashing with the parent's names. It's not security: `acc._Account__pin` still works. Most code uses one underscore.
        """)),
        dict(heading="Getters and setters", body=P("""
            The classic approach is a pair of methods:

            ```
            def get_balance(self):
                return self._balance

            def set_pin(self, pin):
                if len(str(pin)) != 4:
                    raise ValueError("PIN must be 4 digits")
                self._pin = pin
            ```

            It works, but Python has a neater tool.
        """)),
        dict(heading="@property", body=P("""
            `@property` makes a method run when an attribute is **read**:

            ```
            @property
            def balance(self):
                return self._balance

            acc.balance          # no brackets
            acc.balance = 5      # AttributeError: no setter, so read-only
            ```

            Properties can also compute values: `@property def area(self): return self.w * self.h`.
        """)),
        dict(heading="Validation with setters", body=P("""
            ```
            @balance.setter
            def balance(self, value):
                if value < 0:
                    raise ValueError("balance can't be negative")
                self._balance = value
            ```

            In `__init__`, assign `self.balance = value` (not `_balance`) so the constructor goes through the same check.
        """)),
    ],
    examples=[
        example("An internal attribute", '''
            class Account:
                def __init__(self, owner):
                    self.owner = owner
                    self._balance = 0

                def deposit(self, amount):
                    self._balance += amount

                def get_balance(self):
                    return self._balance

            acc = Account("Ana")
            acc.deposit(30)
            print(acc.owner, acc.get_balance())
        ''', "Ana 30", [
            "The class.",
            "The constructor.",
            "Public: anyone may read or change it.",
            "Internal: please use the methods.",
            "A public method that changes it.",
            "Add to the balance.",
            "A getter.",
            "Hand the balance back.",
            "An account.",
            "Change it the proper way.",
            "Read it the proper way.",
        ]),
        example("Name mangling", '''
            class Safe:
                def __init__(self, code):
                    self.__code = code

                def opens_with(self, guess):
                    return guess == self.__code

            s = Safe(1234)
            print(s.opens_with(1111), s.opens_with(1234))
            print(hasattr(s, "__code"), hasattr(s, "_Safe__code"))
        ''', "False True\nFalse True", [
            "The class.",
            "The constructor.",
            "Two underscores: Python renames it.",
            "A method that uses it.",
            "Inside the class the name works normally.",
            "A safe.",
            "Wrong guess, then right.",
            "Outside, it's stored under a mangled name.",
        ]),
        example("A read-only property", '''
            class Account:
                def __init__(self):
                    self._balance = 0

                @property
                def balance(self):
                    return self._balance

            acc = Account()
            print(acc.balance)
            try:
                acc.balance = 100
            except AttributeError:
                print("balance is read-only")
        ''', "0\nbalance is read-only", [
            "The class.",
            "The constructor.",
            "The real value.",
            "Make balance a property.",
            "Runs when balance is read.",
            "Return the real value.",
            "An account.",
            "Read it like an attribute.",
            "Try to set it...",
            "...there's no setter.",
            "So it fails.",
            "And we say why.",
        ]),
        example("A setter that checks", '''
            class Pet:
                def __init__(self, age):
                    self.age = age

                @property
                def age(self):
                    return self._age

                @age.setter
                def age(self, value):
                    if value < 0:
                        raise ValueError("age can't be negative")
                    self._age = value

            rex = Pet(3)
            rex.age = 4
            try:
                rex.age = -1
            except ValueError as e:
                print(rex.age, e)
        ''', "4 age can't be negative", [
            "The class.",
            "The constructor.",
            "Goes through the setter.",
            "A property...",
            "...the getter.",
            "Return the stored age.",
            "The setter.",
            "Runs on every assignment.",
            "Check.",
            "Refuse.",
            "Store.",
            "A pet aged 3.",
            "Allowed.",
            "Try a bad value...",
            "...refused.",
            "Catch it...",
            "...the age is still 4.",
        ]),
        example("A computed property", '''
            class Rectangle:
                def __init__(self, width, height):
                    self.width = width
                    self.height = height

                @property
                def area(self):
                    return self.width * self.height

            r = Rectangle(3, 4)
            r.width = 5
            print(r.area)
        ''', "20", [
            "The class.",
            "The constructor.",
            "Width.",
            "Height.",
            "A property...",
            "...worked out each time it's read.",
            "Return the area.",
            "A rectangle.",
            "Change the width.",
            "The area is always up to date.",
        ]),
    ],
    applications=[
        dict(title="Banking", body="A balance you can read but only change through deposit and withdraw."),
        dict(title="Games", body="Health that a setter keeps between 0 and 100."),
        dict(title="Settings", body="A volume property that refuses values outside 0–10."),
        dict(title="Libraries", body="Public methods stay the same while the inside improves."),
    ],
    comparison=dict(
        title="Ways to protect data",
        intro="From lightest to strongest.",
        columns=["Style", "Looks like", "Use for"],
        rows=[
            ["_name", "acc._balance", "internal details (the usual choice)"],
            ["__name", "acc._Account__pin", "avoiding name clashes in children"],
            ["get_/set_ methods", "acc.get_balance()", "styles from other languages"],
            ["@property", "acc.balance", "Python's way: checks with attribute syntax"],
        ],
    ),
    mistakes=[
        mistake("A setter that stores to the property itself", '''
            @age.setter
            def age(self, value):
                self.age = value        # calls the setter again: RecursionError
        ''', '''
            @age.setter
            def age(self, value):
                self._age = value
        ''', "Store in the underscore name."),
        mistake("Skipping the check in __init__", '''
            def __init__(self, age):
                self._age = age         # bad ages slip in here
        ''', '''
            def __init__(self, age):
                self.age = age          # goes through the setter
        ''', "Let the constructor use the setter too."),
        mistake("Calling a property", '''
            print(acc.balance())        # TypeError: 'int' object is not callable
        ''', '''
            print(acc.balance)
        ''', "Properties are read without brackets."),
        mistake("Thinking _ is a lock", '''
            acc._balance = -999         # Python allows it
        ''', '''
            acc.withdraw(999)           # use the public methods
        ''', "Underscores are a promise between programmers, not security."),
    ],
    best=[
        "Prefix internal attributes and methods with one underscore.",
        "Expose values with @property; add a setter only when needed.",
        "Put every rule for a value in one setter.",
        "Make __init__ assign through the setter.",
        "Don't use _attributes of other classes.",
    ],
    summary=[
        "Encapsulation keeps data and the code that guards it together.",
        "_name means internal; __name is renamed by Python.",
        "Getters and setters control access through methods.",
        "@property makes a method look like an attribute.",
        "Setters check values so objects stay valid.",
    ],
    quiz=[
        output('''
            class A:
                def __init__(self):
                    self._x = 5
                @property
                def x(self):
                    return self._x * 2
            print(A().x)
        ''', ["10", "5", "<bound method>"], 0, "Reading the property runs the method.",
            whys={1: "The method doubles _x.", 2: "Properties are run, not shown."}, topic="@property"),
        output('''
            class A:
                def __init__(self):
                    self.__secret = 1
            print(hasattr(A(), "_A__secret"))
        ''', ["True", "False", "Error"], 0, "__secret is stored as _A__secret.",
            whys={1: "That's the mangled name.", 2: "hasattr never raises here."}, topic="Name mangling"),
        output('''
            class Box:
                def __init__(self, size):
                    self.size = size
                @property
                def size(self):
                    return self._size
                @size.setter
                def size(self, v):
                    self._size = max(1, v)
            b = Box(0)
            print(b.size)
        ''', ["1", "0", "Error"], 0, "The constructor goes through the setter, which raises 0 to 1.",
            whys={1: "max(1, 0) is 1.", 2: "The setter stores a value."}, topic="Validation with setters"),
        output('''
            class Acc:
                def __init__(self):
                    self._balance = 0
                @property
                def balance(self):
                    return self._balance
            a = Acc()
            try:
                a.balance = 9
            except AttributeError:
                print("read-only")
        ''', ["read-only", "9", "0"], 0, "There's no setter, so assignment fails.",
            whys={1: "The assignment is refused.", 2: "Nothing is printed except the message."}, topic="@property"),
        choice("What does a single leading underscore, as in `self._balance`, mean?", ["It's internal: other code shouldn't use it directly", "Python makes it impossible to read", "It's a constant", "It's a class attribute"], 0,
               "A convention between programmers.", whys={1: "Python still allows it.", 2: "Constants use CAPITALS.", 3: "Where it's set decides that."}, topic="Public and private by convention"),
        choice("How do you make a property read-only?", ["Give it a getter with @property and no setter", "Name it in capitals", "Use two underscores", "Call it in __init__"], 0,
               "Without a setter, assignment raises AttributeError.", whys={1: "Capitals are only a hint.", 2: "That only renames it.", 3: "Unrelated."}, topic="Getters and setters"),
        error('''
            class Pet:
                def __init__(self):
                    self._age = 1
                @property
                def age(self):
                    return self._age
            print(Pet().age())
        ''', 6, "age is a property: reading it gives an int, which can't be called.", raises="TypeError", topic="@property"),
        blanks("Complete the code so it prints `5` then `refused`.", '''
            class Volume:
                def __init__(self):
                    self._level = 5
                @property
                def level(self):
                    return self._level
                @level.___
                def level(self, v):
                    if not 0 <= v <= 10:
                        raise ___("bad level")
                    self._level = v
            vol = Volume()
            print(vol.level)
            try:
                vol.level = 11
            except ValueError:
                print("refused")
        ''', ["setter", "ValueError", "getter", "TypeError"], ["setter", "ValueError"], "@level.setter and raise ValueError.", expect="5\nrefused", topic="Validation with setters"),
        match([["self._x", "Internal by convention"], ["self.__x", "Renamed by Python"], ["@property", "Runs when the value is read"], ["@x.setter", "Runs when the value is set"]],
              prompt="Match each piece to what it does.", topic="Public and private by convention"),
        arrange("Arrange the lines so the program prints `12`.", ["class Rect:", "    def __init__(self, w, h):", "        self.w, self.h = w, h", "    @property", "    def area(self):", "        return self.w * self.h", "print(Rect(3, 4).area)"],
                "The decorator goes right above the method.", expect="12", topic="@property"),
        write("Write a class `Square` with a constructor storing `side` and a property `area` returning side squared. Print `Square(5).area`: `25`.", "25", '''
            class Square:
                def __init__(self, side):
                    self.side = side

                @property
                def area(self):
                    return self.side ** 2

            print(Square(5).area)
        ''', "@property above def area(self):", topic="@property"),
    ],
    tasks=[
        task("easy", "Use the methods", "`Account` keeps its balance in `_balance`. Without touching `_balance` directly, deposit 50, withdraw 20 and print the balance with `get_balance()`:\n\n```\nBalance: 30\n```",
             requirements=["Don't write _balance outside the class."], constraints=MOD, starter="class Account:\n    def __init__(self):\n        self._balance = 0\n\n    def deposit(self, amount):\n        self._balance += amount\n\n    def withdraw(self, amount):\n        self._balance -= amount\n\n    def get_balance(self):\n        return self._balance\n\n\n",
             solution='class Account:\n    def __init__(self):\n        self._balance = 0\n\n    def deposit(self, amount):\n        self._balance += amount\n\n    def withdraw(self, amount):\n        self._balance -= amount\n\n    def get_balance(self):\n        return self._balance\n\n\nacc = Account()\nacc.deposit(50)\nacc.withdraw(20)\nprint("Balance:", acc.get_balance())', out="Balance: 30",
             tests=[T("no direct access", "'acc._balance' not in _SOURCE", True, hidden=True)], hints=["acc.deposit(50)", "acc.get_balance()"]),
        task("easy", "Read-only balance", "Replace `get_balance()` with a read-only `balance` property:\n\n```\n30\nCan't set balance\n```",
             requirements=["@property with no setter."], constraints=MOD, starter="class Account:\n    def __init__(self, balance):\n        self._balance = balance\n\n\nacc = Account(30)\n",
             solution='class Account:\n    def __init__(self, balance):\n        self._balance = balance\n\n    @property\n    def balance(self):\n        return self._balance\n\n\nacc = Account(30)\nprint(acc.balance)\ntry:\n    acc.balance = 1000\nexcept AttributeError:\n    print("Can\'t set balance")', out="30\nCan't set balance",
             tests=[T("property", "isinstance(vars(Account)['balance'], property)", True, hidden=True)], hints=["@property above def balance(self):", "Assigning raises AttributeError."]),
        task("easy", "Computed area", "Give `Rectangle` an `area` property. Change the width and print the area again:\n\n```\n12\n20\n```",
             requirements=["area is a property, not stored."], constraints=MOD, starter="class Rectangle:\n    def __init__(self, width, height):\n        self.width = width\n        self.height = height\n\n\nr = Rectangle(3, 4)\n",
             solution='class Rectangle:\n    def __init__(self, width, height):\n        self.width = width\n        self.height = height\n\n    @property\n    def area(self):\n        return self.width * self.height\n\n\nr = Rectangle(3, 4)\nprint(r.area)\nr.width = 5\nprint(r.area)', out="12\n20",
             tests=[T("not stored", "'area' not in vars(Rectangle(1, 2))", True, hidden=True)], hints=["@property\ndef area(self):", "Read it as r.area."]),
        task("easy", "Mangled names", "`Safe` stores its code as `__code`. Show that `hasattr` can't find `__code` but can find the mangled name, and that `opens_with` still works:\n\n```\n__code: False\n_Safe__code: True\nOpens with 4321: True\n```",
             requirements=["Use hasattr."], constraints=MOD, starter="class Safe:\n    def __init__(self, code):\n        self.__code = code\n\n    def opens_with(self, guess):\n        return guess == self.__code\n\n\ns = Safe(4321)\n",
             solution='class Safe:\n    def __init__(self, code):\n        self.__code = code\n\n    def opens_with(self, guess):\n        return guess == self.__code\n\n\ns = Safe(4321)\nprint("__code:", hasattr(s, "__code"))\nprint("_Safe__code:", hasattr(s, "_Safe__code"))\nprint("Opens with 4321:", s.opens_with(4321))', out="__code: False\n_Safe__code: True\nOpens with 4321: True",
             tests=[T("hasattr", "_calls('hasattr') >= 2", True, hidden=True)], hints=["Python renames __code to _Safe__code.", "hasattr(s, \"_Safe__code\")"]),
        task("easy", "Getter and setter", "Write a class `Player` with `get_score()` and `set_score(n)`, where set_score refuses negative numbers by printing `Score can't be negative` and leaving the score alone:\n\n```\n10\nScore can't be negative\n10\n```",
             requirements=["Keep the score in _score."], constraints=MOD, starter="",
             solution='class Player:\n    def __init__(self):\n        self._score = 0\n\n    def get_score(self):\n        return self._score\n\n    def set_score(self, n):\n        if n < 0:\n            print("Score can\'t be negative")\n        else:\n            self._score = n\n\n\np = Player()\np.set_score(10)\nprint(p.get_score())\np.set_score(-5)\nprint(p.get_score())', out="10\nScore can't be negative\n10",
             tests=[T("stays", "(lambda p: (p.set_score(4), p.set_score(-1), p.get_score())[2])(Player())", 4, hidden=True)], hints=["Check n < 0 in set_score.", "Store in self._score."]),
        task("intermediate", "Thermostat", "Write `Thermostat(celsius)` with a `celsius` property whose setter refuses values outside 5–30 with `ValueError(\"temperature must be 5-30\")`. Try each setting:\n\n```\nSet to 21\nRefused 35: temperature must be 5-30\nSet to 18\nNow 18\n```",
             requirements=["The constructor goes through the setter."], constraints=MOD, starter="SETTINGS = [21, 35, 18]\n",
             solution=TEMP + 'SETTINGS = [21, 35, 18]\nt = Thermostat(20)\nfor value in SETTINGS:\n    try:\n        t.celsius = value\n    except ValueError as e:\n        print(f"Refused {value}: {e}")\n    else:\n        print("Set to", value)\nprint("Now", t.celsius)',
             out="Set to 21\nRefused 35: temperature must be 5-30\nSet to 18\nNow 18", tests=[T("constructor checked", "_raises(Thermostat, 40)", "ValueError", hidden=True), T("edges", "[Thermostat(5).celsius, Thermostat(30).celsius]", [5, 30], hidden=True)], hints=["@celsius.setter", "In __init__, write self.celsius = celsius."]),
        task("intermediate", "Fahrenheit view", "Give the Thermostat a read-only `fahrenheit` property (celsius × 9/5 + 32). Print both for each temperature:\n\n```\n20C = 68.0F\n25C = 77.0F\n```",
             requirements=["fahrenheit is computed from celsius."], constraints=MOD, starter=TEMP,
             solution=TEMP.rstrip("\n").replace("    @celsius.setter", "    @property\n    def fahrenheit(self):\n        return self._celsius * 9 / 5 + 32\n\n    @celsius.setter") + "\n\n\nfor c in [20, 25]:\n    t = Thermostat(c)\n    print(f\"{t.celsius}C = {t.fahrenheit}F\")",
             out="20C = 68.0F\n25C = 77.0F", tests=[T("read-only", "_raises(setattr, Thermostat(10), 'fahrenheit', 1)", "AttributeError", hidden=True)], hints=["@property def fahrenheit(self):", "No setter for fahrenheit."]),
        task("intermediate", "PIN check", "Write `Card(pin)` that stores the PIN as `__pin` (validated to be 4 digits as text, else ValueError `PIN must be 4 digits`) with a method `try_pin(guess)` that allows 3 wrong tries, then blocks the card. Run the guesses:\n\n```\n1111: wrong\n2222: wrong\n1234: correct\n0000: wrong\n0000: blocked\n1234: blocked\n```",
             requirements=["Keep the PIN and tries internal."], constraints=MOD, starter='GUESSES = ["1111", "2222", "1234", "0000", "0000", "1234"]\n',
             solution='class Card:\n    def __init__(self, pin):\n        if not (len(pin) == 4 and pin.isdigit()):\n            raise ValueError("PIN must be 4 digits")\n        self.__pin = pin\n        self._wrong = 0\n\n    def try_pin(self, guess):\n        if self._wrong >= 3:\n            return "blocked"\n        if guess == self.__pin:\n            return "correct"\n        self._wrong += 1\n        return "wrong"\n\n\nGUESSES = ["1111", "2222", "1234", "0000", "0000", "1234"]\ncard = Card("1234")\nfor g in GUESSES:\n    print(f"{g}: {card.try_pin(g)}")',
             out="1111: wrong\n2222: wrong\n1234: correct\n0000: wrong\n0000: blocked\n1234: blocked", tests=[T("validation", "[_raises(Card, '12a4'), _raises(Card, '123')]", ["ValueError", "ValueError"], hidden=True), T("mangled", "hasattr(Card('1234'), '_Card__pin')", True, hidden=True)], hints=["self.__pin is stored as _Card__pin.", "Count wrong tries; block at 3."]),
        task("intermediate", "Name property", "Write `Person(name)` with a `name` property whose setter strips and title-cases the value and refuses an empty name (`ValueError(\"name can't be empty\")`):\n\n```\nAna Diaz\nBo Li\nError: name can't be empty\nBo Li\n```",
             requirements=["All tidying happens in the setter."], constraints=MOD, starter="",
             solution='class Person:\n    def __init__(self, name):\n        self.name = name\n\n    @property\n    def name(self):\n        return self._name\n\n    @name.setter\n    def name(self, value):\n        value = value.strip().title()\n        if not value:\n            raise ValueError("name can\'t be empty")\n        self._name = value\n\n\np = Person("  ana diaz ")\nprint(p.name)\np.name = "BO LI"\nprint(p.name)\ntry:\n    p.name = "   "\nexcept ValueError as e:\n    print("Error:", e)\nprint(p.name)',
             out="Ana Diaz\nBo Li\nError: name can't be empty\nBo Li", tests=[T("constructor", "_raises(Person, '')", "ValueError", hidden=True)], hints=["strip() then title() in the setter.", "Raise for an empty result."]),
        task("intermediate", "Bounded health", "Write `Hero` with a `health` property whose setter **clamps** the value to 0–100 instead of refusing it. Apply the changes:\n\n```\n70\n100\n0\n```",
             requirements=["Use max and min in the setter."], constraints=MOD, starter="",
             solution='class Hero:\n    def __init__(self):\n        self.health = 100\n\n    @property\n    def health(self):\n        return self._health\n\n    @health.setter\n    def health(self, value):\n        self._health = max(0, min(100, value))\n\n\nhero = Hero()\nhero.health -= 30\nprint(hero.health)\nhero.health += 50\nprint(hero.health)\nhero.health -= 500\nprint(hero.health)', out="70\n100\n0",
             tests=[T("clamp", "(lambda h: (setattr(h, 'health', 150), h.health)[1])(Hero())", 100, hidden=True)], hints=["max(0, min(100, value))", "hero.health -= 30 reads, then sets."]),
        task("advanced", "Bank account", "Write `Account(owner, balance=0)` with a read-only `balance` property, `deposit(amount)` and `withdraw(amount)` which raise ValueError (`amount must be positive`, `not enough money`), and a read-only `history` property returning a **copy** of the internal list. Run the actions:\n\n```\ndeposit 50: ok\nwithdraw 80: not enough money\nwithdraw -5: amount must be positive\nwithdraw 20: ok\nBalance: 30\nHistory: ['+50', '-20']\n```",
             requirements=["Changing the returned history must not change the account."], constraints=MOD, starter='ACTIONS = [("deposit", 50), ("withdraw", 80), ("withdraw", -5), ("withdraw", 20)]\n',
             solution='class Account:\n    def __init__(self, owner, balance=0):\n        self.owner = owner\n        self._balance = balance\n        self._history = []\n\n    @property\n    def balance(self):\n        return self._balance\n\n    @property\n    def history(self):\n        return list(self._history)\n\n    def deposit(self, amount):\n        if amount <= 0:\n            raise ValueError("amount must be positive")\n        self._balance += amount\n        self._history.append(f"+{amount}")\n\n    def withdraw(self, amount):\n        if amount <= 0:\n            raise ValueError("amount must be positive")\n        if amount > self._balance:\n            raise ValueError("not enough money")\n        self._balance -= amount\n        self._history.append(f"-{amount}")\n\n\nACTIONS = [("deposit", 50), ("withdraw", 80), ("withdraw", -5), ("withdraw", 20)]\nacc = Account("Ana")\nfor action, amount in ACTIONS:\n    try:\n        getattr(acc, action)(amount)\n    except ValueError as e:\n        print(f"{action} {amount}: {e}")\n    else:\n        print(f"{action} {amount}: ok")\nprint("Balance:", acc.balance)\nprint("History:", acc.history)',
             out="deposit 50: ok\nwithdraw 80: not enough money\nwithdraw -5: amount must be positive\nwithdraw 20: ok\nBalance: 30\nHistory: ['+50', '-20']", tests=[T("copy", "(acc.history.append('x'), len(acc.history))[1]", 2, hidden=True), T("read-only", "_raises(setattr, acc, 'balance', 5)", "AttributeError", hidden=True)], hints=["return list(self._history) gives a copy.", "getattr(acc, action) finds the method by name."]),
        task("advanced", "Timer with seconds", "Write `Duration(seconds)` with properties `minutes` and `seconds_part` (read-only) and a `seconds` property whose setter refuses negatives. Add a method `text()` returning `M:SS`:\n\n```\n2:05\n0:59\n61:01\nError: seconds can't be negative\n```",
             requirements=["Only total seconds are stored."], constraints=MOD, starter="VALUES = [125, 59, 3661, -1]\n",
             solution='class Duration:\n    def __init__(self, seconds):\n        self.seconds = seconds\n\n    @property\n    def seconds(self):\n        return self._seconds\n\n    @seconds.setter\n    def seconds(self, value):\n        if value < 0:\n            raise ValueError("seconds can\'t be negative")\n        self._seconds = value\n\n    @property\n    def minutes(self):\n        return self._seconds // 60\n\n    @property\n    def seconds_part(self):\n        return self._seconds % 60\n\n    def text(self):\n        return f"{self.minutes}:{self.seconds_part:02}"\n\n\nVALUES = [125, 59, 3661, -1]\nfor v in VALUES:\n    try:\n        print(Duration(v).text())\n    except ValueError as e:\n        print("Error:", e)',
             out="2:05\n0:59\n61:01\nError: seconds can't be negative", tests=[T("stored", "list(vars(Duration(5)))", ["_seconds"], hidden=True), T("change", "(lambda d: (setattr(d, 'seconds', 70), d.text())[1])(Duration(1))", "1:10", hidden=True)], hints=["// 60 and % 60.", "Only _seconds is stored; the rest are computed."]),
        task("advanced", "Stock with limits", "Write `StockItem(name, qty, max_qty)` where `qty` is a property: setting it below 0 raises `ValueError(\"not enough stock\")`, above max raises `ValueError(\"too much stock\")`. Methods `add(n)` and `remove(n)` use the property. Run the changes:\n\n```\nadd 5: 15\nremove 20: not enough stock\nadd 10: too much stock\nremove 15: 0\n```",
             requirements=["add and remove go through the qty setter."], constraints=MOD, starter='CHANGES = [("add", 5), ("remove", 20), ("add", 10), ("remove", 15)]\n',
             solution='class StockItem:\n    def __init__(self, name, qty, max_qty):\n        self.name = name\n        self.max_qty = max_qty\n        self.qty = qty\n\n    @property\n    def qty(self):\n        return self._qty\n\n    @qty.setter\n    def qty(self, value):\n        if value < 0:\n            raise ValueError("not enough stock")\n        if value > self.max_qty:\n            raise ValueError("too much stock")\n        self._qty = value\n\n    def add(self, n):\n        self.qty += n\n\n    def remove(self, n):\n        self.qty -= n\n\n\nCHANGES = [("add", 5), ("remove", 20), ("add", 10), ("remove", 15)]\nitem = StockItem("pens", 10, 20)\nfor action, n in CHANGES:\n    try:\n        getattr(item, action)(n)\n    except ValueError as e:\n        print(f"{action} {n}: {e}")\n    else:\n        print(f"{action} {n}: {item.qty}")',
             out="add 5: 15\nremove 20: not enough stock\nadd 10: too much stock\nremove 15: 0", tests=[T("constructor", "_raises(StockItem, 'x', 30, 20)", "ValueError", hidden=True)], hints=["Set max_qty before qty in __init__.", "self.qty += n goes through the setter."]),
        task("debugging", "Fix: endless setter", "The setter assigns to `self.speed`, which calls the setter again forever (RecursionError). Store the value in `_speed`:\n\n```\n30\n0\n```",
             requirements=["Keep the property and its check."], constraints=MOD, starter='class Car:\n    def __init__(self):\n        self.speed = 0\n\n    @property\n    def speed(self):\n        return self._speed\n\n    @speed.setter\n    def speed(self, value):\n        self.speed = max(0, value)\n\n\ncar = Car()\ncar.speed = 30\nprint(car.speed)\ncar.speed = -10\nprint(car.speed)\n',
             solution='class Car:\n    def __init__(self):\n        self.speed = 0\n\n    @property\n    def speed(self):\n        return self._speed\n\n    @speed.setter\n    def speed(self, value):\n        self._speed = max(0, value)\n\n\ncar = Car()\ncar.speed = 30\nprint(car.speed)\ncar.speed = -10\nprint(car.speed)', out="30\n0", hints=["self.speed = ... inside the setter calls the setter.", "Store in self._speed."]),
        task("debugging", "Fix: skipped check", "The constructor writes straight to `_age`, so a negative age gets through. Make it use the property:\n\n```\nError: age can't be negative\n```",
             requirements=["Keep the setter."], constraints=MOD, starter='class Pet:\n    def __init__(self, age):\n        self._age = age\n\n    @property\n    def age(self):\n        return self._age\n\n    @age.setter\n    def age(self, value):\n        if value < 0:\n            raise ValueError("age can\'t be negative")\n        self._age = value\n\n\ntry:\n    p = Pet(-2)\n    print("Made a pet aged", p.age)\nexcept ValueError as e:\n    print("Error:", e)\n',
             solution='class Pet:\n    def __init__(self, age):\n        self.age = age\n\n    @property\n    def age(self):\n        return self._age\n\n    @age.setter\n    def age(self, value):\n        if value < 0:\n            raise ValueError("age can\'t be negative")\n        self._age = value\n\n\ntry:\n    p = Pet(-2)\n    print("Made a pet aged", p.age)\nexcept ValueError as e:\n    print("Error:", e)', out="Error: age can't be negative", hints=["self._age = age skips the setter.", "self.age = age goes through it."]),
        task("real-world", "Volume control", "Write `Speaker` with a `volume` property (0–10, refusing other values with ValueError `volume must be 0-10`) and a `muted` flag. Commands until `quit`: `up`, `down` (by 1), `set N`, `mute` (toggles), `show` (prints `Volume N` or `Muted (N)`). Refused changes print the error:\n\n```\n> show\nVolume 5\n> set 9\n> up\n> up\nvolume must be 0-10\n> mute\n> show\nMuted (10)\n> set loud\nvolume must be 0-10\n> quit\n```",
             requirements=["All checks live in the setter."], constraints=MOD + INP, stdin="show\nset 9\nup\nup\nmute\nshow\nset loud\nquit\n", starter="",
             solution='class Speaker:\n    def __init__(self):\n        self.volume = 5\n        self.muted = False\n\n    @property\n    def volume(self):\n        return self._volume\n\n    @volume.setter\n    def volume(self, value):\n        if not isinstance(value, int) or not 0 <= value <= 10:\n            raise ValueError("volume must be 0-10")\n        self._volume = value\n\n    def show(self):\n        return f"Muted ({self.volume})" if self.muted else f"Volume {self.volume}"\n\n\nspeaker = Speaker()\nwhile True:\n    words = input("> ").split()\n    if words == ["quit"]:\n        break\n    try:\n        if words == ["up"]:\n            speaker.volume += 1\n        elif words == ["down"]:\n            speaker.volume -= 1\n        elif len(words) == 2 and words[0] == "set":\n            speaker.volume = int(words[1]) if words[1].lstrip("-").isdigit() else words[1]\n        elif words == ["mute"]:\n            speaker.muted = not speaker.muted\n        elif words == ["show"]:\n            print(speaker.show())\n        else:\n            print("Unknown command")\n    except ValueError as e:\n        print(e)',
             out="> show\nVolume 5\n> set 9\n> up\n> up\nvolume must be 0-10\n> mute\n> show\nMuted (10)\n> set loud\nvolume must be 0-10\n> quit", sample_lines=2,
             tests=[T("down", "run_program('set 0\\ndown\\nshow\\nquit\\n').split(chr(10))[2:4]", ["volume must be 0-10", "> show"], hidden=True), T("setter", "_raises(setattr, Speaker(), 'volume', 11)", "ValueError", hidden=True)], hints=["speaker.volume += 1 goes through the setter.", "Catch ValueError around every command."]),
    ],
    challenge=challenge("Intermediate", "Password rules",
        "Write `User(name, password)` with a write-only password: a setter that checks the rules (at least 8 characters, containing a digit, else ValueError with `too short` or `needs a digit`) and stores it, plus `check(guess)` returning True or False. Reading `password` gives `********`:\n\n```\nError: too short\nError: needs a digit\nCreated\n********\nTrue False\n```",
        requirements=["The getter never reveals the password."], constraints=MOD, starter='',
        solution='class User:\n    def __init__(self, name, password):\n        self.name = name\n        self.password = password\n\n    @property\n    def password(self):\n        return "********"\n\n    @password.setter\n    def password(self, value):\n        if len(value) < 8:\n            raise ValueError("too short")\n        if not any(ch.isdigit() for ch in value):\n            raise ValueError("needs a digit")\n        self._password = value\n\n    def check(self, guess):\n        return guess == self._password\n\n\nfor pw in ["abc1", "abcdefgh", "sunshine7"]:\n    try:\n        user = User("ana", pw)\n    except ValueError as e:\n        print("Error:", e)\n    else:\n        print("Created")\nprint(user.password)\nprint(user.check("sunshine7"), user.check("abcdefgh"))',
        out="Error: too short\nError: needs a digit\nCreated\n********\nTrue False", tests=[T("hidden", "User('b', 'qwerty123').password", "********", hidden=True)],
        hints=["The getter always returns stars.", "Store the real one in _password."]),
)


L8 = lesson(
    title="Polymorphism",
    minutes=40,
    objectives=[
        "Give different classes methods with the same name.",
        "Explain duck typing: if it has the method, it can be used.",
        "Use overridden methods polymorphically through a parent class.",
        "Loop over mixed lists of objects.",
        "Write functions that work with any object that has the right methods.",
    ],
    intro=P("""
        `len("hello")`, `len([1, 2])` and `len({"a": 1})` all work, even though strings, lists and dictionaries are completely different inside. One operation, many types: that's **polymorphism** ("many shapes").

        Your own classes can do the same: a game loop can call `enemy.move()` on zombies, bats and dragons without caring which is which.
    """),
    definition=P("""
        **Polymorphism** means code can work with objects of different classes through the **same method names**:

        ```
        for shape in [Square(2), Circle(1)]:
            print(shape.area())      # each class does area its own way
        ```

        The loop doesn't check types. It just trusts that each object has `area()`.
    """),
    why=P("""
        - **Simpler code**: no long `if type == ...` chains.
        - **Easy to extend**: add a new class with the same methods and existing code just works.
        - **Flexible functions**: one function serves many kinds of object.
    """),
    how=P("""
        1. Decide on the method names a group of classes should share: `area()`, `speak()`.
        2. Give each class its own version of those methods.
        3. Write code that calls the methods without checking the class.
        4. Optionally, share a parent class that defines the common methods.
        5. Add new classes with the same methods whenever you need them.
    """),
    syntax=dict(
        code=D('''
            class Dog:
                def speak(self):
                    return "Woof"
            class Duck:
                def speak(self):
                    return "Quack"

            for animal in [Dog(), Duck()]:
                print(animal.speak())
        '''),
        notes=[
            "One class...",
            "...with speak().",
            "Its version.",
            "An unrelated class...",
            "...with a speak() of its own.",
            "Its version.",
            "The loop doesn't care which class each is.",
            "Woof, then Quack.",
        ],
    ),
    explanation=[
        dict(heading="Same method, different classes", body=P("""
            Classes that agree on method names can be used interchangeably. `Square.area()` and `Circle.area()` do different maths, but both answer "what's your area?".
        """)),
        dict(heading="Duck typing", body=P("""
            "If it walks like a duck and quacks like a duck, it's a duck." Python doesn't care about an object's class, only whether it has the method you call. A `Robot` with `speak()` can join the animals' loop without being an Animal.

            If an object lacks the method, you get `AttributeError` when the call runs.
        """)),
        dict(heading="Polymorphism with inheritance", body=P("""
            A parent class can define the shared methods and children override them:

            ```
            class Shape:
                def area(self):
                    return 0
                def describe(self):
                    return f"{type(self).__name__} with area {self.area()}"
            ```

            `describe` works for every child, because `self.area()` finds each child's version.
        """)),
        dict(heading="Mixed collections", body=P("""
            ```
            zoo = [Dog("Rex"), Cat("Tom"), Duck("Dot")]
            for animal in zoo:
                print(animal.speak())
            total = sum(shape.area() for shape in shapes)
            ```

            Lists of different objects, treated alike, are where polymorphism shines.
        """)),
        dict(heading="Polymorphic functions", body=P("""
            ```
            def loudest(things):
                return max(things, key=lambda t: t.volume())
            ```

            The function works with anything that has `volume()`. Built-in functions do the same: `len()`, `str()`, `sorted()` and `sum()` all work on many types.
        """)),
    ],
    examples=[
        example("Same method name", '''
            class Dog:
                def speak(self):
                    return "Woof"

            class Cat:
                def speak(self):
                    return "Meow"

            for animal in [Dog(), Cat(), Dog()]:
                print(animal.speak())
        ''', "Woof\nMeow\nWoof", [
            "A class.",
            "Its speak.",
            "Returns Woof.",
            "Another class.",
            "Its own speak.",
            "Returns Meow.",
            "Mixed objects in one list.",
            "Each answers in its own way.",
        ]),
        example("Duck typing", '''
            class Duck:
                def speak(self):
                    return "Quack"

            class Robot:
                def speak(self):
                    return "Beep"

            def chorus(things):
                return " ".join(t.speak() for t in things)

            print(chorus([Duck(), Robot(), Duck()]))
        ''', "Quack Beep Quack", [
            "A class.",
            "speak.",
            "Quack.",
            "An unrelated class.",
            "Also has speak.",
            "Beep.",
            "A function for anything with speak().",
            "It never checks the class.",
            "Ducks and robots together.",
        ]),
        example("Shapes with areas", '''
            import math

            class Square:
                def __init__(self, side):
                    self.side = side

                def area(self):
                    return self.side ** 2

            class Circle:
                def __init__(self, radius):
                    self.radius = radius

                def area(self):
                    return round(math.pi * self.radius ** 2, 2)

            shapes = [Square(2), Circle(1), Square(3)]
            print([s.area() for s in shapes], round(sum(s.area() for s in shapes), 2))
        ''', "[4, 3.14, 9] 16.14", [
            "For pi.",
            "A square.",
            "Constructor.",
            "Side.",
            "Its area.",
            "side squared.",
            "A circle.",
            "Constructor.",
            "Radius.",
            "Its area.",
            "pi r squared.",
            "A mixed list.",
            "Every area, and the total.",
        ]),
        example("Through a parent class", '''
            class Shape:
                def area(self):
                    return 0

                def describe(self):
                    return f"{type(self).__name__}: {self.area()}"

            class Square(Shape):
                def __init__(self, side):
                    self.side = side

                def area(self):
                    return self.side ** 2

            print(Square(4).describe(), Shape().describe())
        ''', "Square: 16 Shape: 0", [
            "The parent.",
            "A default area.",
            "Returns 0.",
            "One describe for every shape...",
            "...using whichever area the object has.",
            "A child.",
            "Constructor.",
            "Side.",
            "Overrides area.",
            "Its own maths.",
            "The same describe, different results.",
        ]),
        example("When a method is missing", '''
            class Dog:
                def speak(self):
                    return "Woof"

            class Rock:
                pass

            for thing in [Dog(), Rock()]:
                if hasattr(thing, "speak"):
                    print(thing.speak())
                else:
                    print(type(thing).__name__, "can't speak")
        ''', "Woof\nRock can't speak", [
            "A class with speak.",
            "speak.",
            "Woof.",
            "A class without it.",
            "Empty.",
            "Both in a loop.",
            "Check before calling...",
            "...so we can call it.",
            "Otherwise...",
            "...say so instead of crashing.",
        ]),
    ],
    applications=[
        dict(title="Games", body="Every enemy type has update() and draw(); the game loop calls them all."),
        dict(title="Payments", body="Card, PayPal and Voucher all have pay(amount)."),
        dict(title="File export", body="CSVExporter and JSONExporter both have save(data)."),
        dict(title="Python itself", body="len(), str() and for loops work on many types."),
    ],
    comparison=dict(
        title="Type checks versus polymorphism",
        intro="Two ways to handle different kinds of object.",
        columns=["", "if/elif on type", "Polymorphism"],
        rows=[
            ["Code", "if isinstance(s, Square): ... elif ...", "s.area()"],
            ["Adding a class", "edit every if chain", "write the new class"],
            ["Where the logic lives", "spread around", "in each class"],
        ],
    ),
    mistakes=[
        mistake("Type checks instead of methods", '''
            if type(s) == Square:
                a = s.side ** 2
            elif type(s) == Circle:
                a = 3.14 * s.radius ** 2
        ''', '''
            a = s.area()
        ''', "Let each class answer for itself."),
        mistake("Different names for the same job", '''
            Square.get_area()
            Circle.area_of_circle()
        ''', '''
            Square.area()
            Circle.area()
        ''', "Polymorphism needs one shared name."),
        mistake("Different parameters for the same method", '''
            Dog.speak(self)
            Cat.speak(self, loud)     # breaks the shared loop
        ''', '''
            Dog.speak(self)
            Cat.speak(self)
        ''', "Shared methods should take the same arguments."),
        mistake("Forgetting a class needs the method", '''
            for t in [Dog(), Rock()]:
                t.speak()             # AttributeError for Rock
        ''', '''
            class Rock:
                def speak(self):
                    return ""
        ''', "Every object in the loop needs the method (or check with hasattr)."),
    ],
    best=[
        "Agree on method names and parameters for a family of classes.",
        "Call methods; don't check types.",
        "Use a parent class to document the shared methods.",
        "Keep each class's version of a method focused.",
        "Write functions that ask for behaviour, not a class.",
    ],
    summary=[
        "Polymorphism: one interface, many classes.",
        "Duck typing: having the method is what matters.",
        "Parents define methods; children override them.",
        "Mixed lists of objects can be treated alike.",
        "Functions can work with any object that has the right methods.",
    ],
    quiz=[
        output('''
            class A:
                def go(self):
                    return "a"
            class B:
                def go(self):
                    return "b"
            print("".join(x.go() for x in [B(), A(), B()]))
        ''', ["bab", "aba", "abb"], 0, "Each object uses its own go.",
            whys={1: "The list starts with B.", 2: "Order follows the list."}, topic="Same method, different classes"),
        output('''
            class Shape:
                def area(self):
                    return 0
                def big(self):
                    return self.area() > 10
            class Sq(Shape):
                def __init__(self, s):
                    self.s = s
                def area(self):
                    return self.s ** 2
            print(Sq(4).big(), Shape().big())
        ''', ["True False", "False False", "True True"], 0, "big uses each object's own area.",
            whys={1: "16 > 10 for the square.", 2: "Shape's area is 0."}, topic="Polymorphism with inheritance"),
        output('''
            print(len("abc"), len([1, 2]), len({"x": 1}))
        ''', ["3 2 1", "3 3 3", "Error"], 0, "len works on many types: built-in polymorphism.",
            whys={1: "Each has its own length.", 2: "All three types support len."}, topic="Polymorphic functions"),
        output('''
            class Robot:
                def speak(self):
                    return "Beep"
            def talk(x):
                return x.speak()
            print(talk(Robot()))
        ''', ["Beep", "Error: Robot isn't an animal", "None"], 0, "Duck typing: talk only needs speak().",
            whys={1: "Python doesn't check the class.", 2: "speak returns Beep."}, topic="Duck typing"),
        choice("What is duck typing?", ["Using an object because it has the methods you need, whatever its class", "Checking an object's type before using it", "A class called Duck", "Copying a class"], 0,
               "Behaviour matters, not the class name.", whys={1: "That's the opposite.", 2: "It's an idea, not a class.", 3: "Nothing is copied."}, topic="Duck typing"),
        choice("You add a `Triangle` class with an `area()` method. What must change in `total = sum(s.area() for s in shapes)`?", ["Nothing", "Add an elif for Triangle", "Rename area", "Make Triangle a list"], 0,
               "That's the point of polymorphism.", whys={1: "No type checks are needed.", 2: "The shared name is what makes it work.", 3: "It's a class."}, topic="Mixed collections"),
        error('''
            class Dog:
                def speak(self):
                    return "Woof"
            class Rock:
                pass
            for t in [Dog(), Rock()]:
                print(t.speak())
        ''', 6, "Rock has no speak method.", raises="AttributeError", topic="Duck typing"),
        blanks("Complete the code so it prints `12.0`.", '''
            class Sq:
                def __init__(self, s):
                    self.s = s
                def area(self):
                    return self.s ** 2
            class Tri:
                def __init__(self, b, h):
                    self.b, self.h = b, h
                def ___(self):
                    return self.b * self.h / 2
            print(sum(x.area() for x in [Sq(2), ___(4, 4)]))
        ''', ["area", "Tri", "size", "Sq"], ["area", "Tri"], "Both classes need area().", expect="12.0", topic="Mixed collections"),
        match([["Same method name in many classes", "Polymorphism"], ["It has the method, so use it", "Duck typing"], ["A child replaces a parent method", "Overriding"], ["len() on str, list and dict", "Built-in polymorphism"]],
              prompt="Match each idea to its name.", topic="Same method, different classes"),
        arrange("Arrange the lines so the program prints `Woof` then `Quack`.", ["class Dog:", "    def speak(self):", '        return "Woof"', "class Duck:", "    def speak(self):", '        return "Quack"', "for a in [Dog(), Duck()]:", "    print(a.speak())"],
                "Two classes, then the loop.", expect="Woof\nQuack", topic="Same method, different classes"),
        write("Write classes `Car` and `Bike`, each with `wheels()` returning 4 and 2. Print the total wheels of `[Car(), Bike(), Car()]`: `10`.", "10", '''
            class Car:
                def wheels(self):
                    return 4

            class Bike:
                def wheels(self):
                    return 2

            print(sum(v.wheels() for v in [Car(), Bike(), Car()]))
        ''', "sum(v.wheels() for v in ...)", topic="Mixed collections"),
    ],
    tasks=[
        task("easy", "Animal chorus", "Write `Dog`, `Cat` and `Cow` classes, each with `speak()`. Loop over ZOO and print each sound:\n\n```\nWoof\nMeow\nMoo\nWoof\n```",
             requirements=["No if statements in the loop."], constraints=MOD, starter="",
             solution='class Dog:\n    def speak(self):\n        return "Woof"\n\n\nclass Cat:\n    def speak(self):\n        return "Meow"\n\n\nclass Cow:\n    def speak(self):\n        return "Moo"\n\n\nZOO = [Dog(), Cat(), Cow(), Dog()]\nfor animal in ZOO:\n    print(animal.speak())', out="Woof\nMeow\nMoo\nWoof",
             tests=[T("no if", "not _has('If')", True, hidden=True)], hints=["Three classes, each with def speak(self):", "for animal in ZOO: print(animal.speak())"]),
        task("easy", "Total area", "SHAPES mixes squares, circles and triangles, each with `area()`. Print each area and the total, rounded to 2 places:\n\n```\n4\n3.14\n6.0\n9\nTotal: 22.14\n```",
             requirements=["Call area() on each."], constraints=MOD, starter=SHAPES + "SHAPES = [Square(2), Circle(1), Triangle(3, 4), Square(3)]\n",
             solution=SHAPES + 'SHAPES = [Square(2), Circle(1), Triangle(3, 4), Square(3)]\nfor s in SHAPES:\n    print(s.area())\nprint("Total:", round(sum(s.area() for s in SHAPES), 2))', out="4\n3.14\n6.0\n9\nTotal: 22.14",
             tests=[T("no isinstance", "_calls('isinstance') == 0 and _calls('type') == 0", True, hidden=True)], hints=["s.area() for each shape.", "round(sum(...), 2)"]),
        task("easy", "Add a new kind", "Add a `Rectangle(w, h)` class with `area()` so the existing loop works without changes:\n\n```\n4\n15\n9\n```",
             requirements=["Don't change the loop."], constraints=MOD, starter=SHAPES + "for s in [Square(2), Rectangle(3, 5), Square(3)]:\n    print(s.area())\n",
             solution=SHAPES + 'class Rectangle:\n    def __init__(self, w, h):\n        self.w = w\n        self.h = h\n\n    def area(self):\n        return self.w * self.h\n\n\nfor s in [Square(2), Rectangle(3, 5), Square(3)]:\n    print(s.area())', out="4\n15\n9",
             tests=[T("Rectangle", "Rectangle(2, 7).area()", 14, hidden=True)], hints=["Define Rectangle before the loop.", "def area(self): return self.w * self.h"]),
        task("easy", "Describe yourself", "Give `Car`, `Boat` and `Plane` a `move()` method each. Print `TYPE: MOVE` for each vehicle using `type(v).__name__`:\n\n```\nCar: drives on roads\nBoat: sails on water\nPlane: flies in the sky\n```",
             requirements=["One loop."], constraints=MOD, starter="",
             solution='class Car:\n    def move(self):\n        return "drives on roads"\n\n\nclass Boat:\n    def move(self):\n        return "sails on water"\n\n\nclass Plane:\n    def move(self):\n        return "flies in the sky"\n\n\nfor v in [Car(), Boat(), Plane()]:\n    print(f"{type(v).__name__}: {v.move()}")', out="Car: drives on roads\nBoat: sails on water\nPlane: flies in the sky",
             tests=[T("move", "[Car().move(), Plane().move()]", ["drives on roads", "flies in the sky"], hidden=True)], hints=["Each class has def move(self):", "type(v).__name__ gives the class name."]),
        task("easy", "Duck typing", "`Duck` and `Robot` are unrelated, but both have `speak()`. Write `make_noise(thing)` that prints `THING says SOUND` (class name and speak()) and use it on both:\n\n```\nDuck says Quack\nRobot says Beep\n```",
             requirements=["make_noise doesn't check the class."], constraints=MOD, starter="class Duck:\n    def speak(self):\n        return \"Quack\"\n\n\nclass Robot:\n    def speak(self):\n        return \"Beep\"\n\n\n",
             solution='class Duck:\n    def speak(self):\n        return "Quack"\n\n\nclass Robot:\n    def speak(self):\n        return "Beep"\n\n\ndef make_noise(thing):\n    print(type(thing).__name__, "says", thing.speak())\n\n\nmake_noise(Duck())\nmake_noise(Robot())', out="Duck says Quack\nRobot says Beep",
             tests=[T("any object", "output_of(make_noise, type('Kettle', (), {'speak': lambda self: 'Whistle'})())", "Kettle says Whistle", hidden=True)], hints=["thing.speak()", "type(thing).__name__"]),
        task("intermediate", "Shape parent", "Make `Square` and `Circle` children of `Shape`, which has `area()` returning 0 and `describe()` returning `NAME: AREA`. Only override area:\n\n```\nSquare: 9\nCircle: 12.57\nShape: 0\n```",
             requirements=["describe only in Shape."], constraints=MOD, starter="import math\n\n\n",
             solution='import math\n\n\nclass Shape:\n    def area(self):\n        return 0\n\n    def describe(self):\n        return f"{type(self).__name__}: {self.area()}"\n\n\nclass Square(Shape):\n    def __init__(self, side):\n        self.side = side\n\n    def area(self):\n        return self.side ** 2\n\n\nclass Circle(Shape):\n    def __init__(self, radius):\n        self.radius = radius\n\n    def area(self):\n        return round(math.pi * self.radius ** 2, 2)\n\n\nfor s in [Square(3), Circle(2), Shape()]:\n    print(s.describe())',
             out="Square: 9\nCircle: 12.57\nShape: 0", tests=[T("structure", "issubclass(Square, Shape) and 'describe' not in vars(Square) and 'describe' not in vars(Circle)", True, hidden=True)], hints=["class Square(Shape):", "describe uses self.area()."]),
        task("intermediate", "Payment methods", "Write `Card`, `Cash` and `Voucher`, each with `pay(amount)` returning a message; Voucher pays at most its value. Pay for each order:\n\n```\nPaid £12.50 by card\nPaid £8.00 in cash, change £2.00\nVoucher covers £10.00, £5.00 left to pay\n```",
             requirements=["The checkout loop calls pay() only."], constraints=MOD, starter="",
             solution='class Card:\n    def pay(self, amount):\n        return f"Paid £{amount:.2f} by card"\n\n\nclass Cash:\n    def __init__(self, given):\n        self.given = given\n\n    def pay(self, amount):\n        return f"Paid £{amount:.2f} in cash, change £{self.given - amount:.2f}"\n\n\nclass Voucher:\n    def __init__(self, value):\n        self.value = value\n\n    def pay(self, amount):\n        covered = min(amount, self.value)\n        left = amount - covered\n        if left:\n            return f"Voucher covers £{covered:.2f}, £{left:.2f} left to pay"\n        return f"Voucher covers £{covered:.2f}"\n\n\nfor method, amount in [(Card(), 12.5), (Cash(10), 8), (Voucher(10), 15)]:\n    print(method.pay(amount))',
             out="Paid £12.50 by card\nPaid £8.00 in cash, change £2.00\nVoucher covers £10.00, £5.00 left to pay", tests=[T("voucher", "Voucher(10).pay(4)", "Voucher covers £4.00", hidden=True)], hints=["Each class has def pay(self, amount):", "min(amount, self.value)"]),
        task("intermediate", "Loudest thing", "Write `loudest(things)` that returns the object with the biggest `volume()`, whatever its class. Print the name of the loudest of each group:\n\n```\nDrum\nLion\n```",
             requirements=["Use max with key."], constraints=MOD, starter="class Drum:\n    def volume(self):\n        return 90\n\n\nclass Flute:\n    def volume(self):\n        return 60\n\n\nclass Lion:\n    def volume(self):\n        return 110\n\n\n",
             solution='class Drum:\n    def volume(self):\n        return 90\n\n\nclass Flute:\n    def volume(self):\n        return 60\n\n\nclass Lion:\n    def volume(self):\n        return 110\n\n\ndef loudest(things):\n    return max(things, key=lambda t: t.volume())\n\n\nprint(type(loudest([Flute(), Drum()])).__name__)\nprint(type(loudest([Drum(), Lion(), Flute()])).__name__)', out="Drum\nLion",
             tests=[T("loudest", "type(loudest([Flute()])).__name__", "Flute", hidden=True)], hints=["max(things, key=lambda t: t.volume())", "type(x).__name__ for the name."]),
        task("intermediate", "Exporters", "Write `CSVExporter` and `TextExporter`, each with `export(rows)` returning text. Write `save_all(rows, exporters)` that prints each export with a heading:\n\n```\n== CSVExporter ==\nname,score\nAna,9\nBo,7\n== TextExporter ==\nAna scored 9\nBo scored 7\n```",
             requirements=["save_all works with any object that has export()."], constraints=MOD, starter='ROWS = [("Ana", 9), ("Bo", 7)]\n',
             solution='class CSVExporter:\n    def export(self, rows):\n        return "\\n".join(["name,score"] + [f"{n},{s}" for n, s in rows])\n\n\nclass TextExporter:\n    def export(self, rows):\n        return "\\n".join(f"{n} scored {s}" for n, s in rows)\n\n\ndef save_all(rows, exporters):\n    for e in exporters:\n        print(f"== {type(e).__name__} ==")\n        print(e.export(rows))\n\n\nROWS = [("Ana", 9), ("Bo", 7)]\nsave_all(ROWS, [CSVExporter(), TextExporter()])',
             out="== CSVExporter ==\nname,score\nAna,9\nBo,7\n== TextExporter ==\nAna scored 9\nBo scored 7", tests=[T("csv", "CSVExporter().export([('x', 1)])", "name,score\nx,1", hidden=True)], hints=["\"\\n\".join(lines)", "save_all calls e.export(rows) for each."]),
        task("intermediate", "Safe calls", "Some objects in THINGS can't `speak`. Print each one's sound, or `NAME is silent`, using hasattr:\n\n```\nWoof\nRock is silent\nBeep\n```",
             requirements=["Use hasattr."], constraints=MOD, starter="class Dog:\n    def speak(self):\n        return \"Woof\"\n\n\nclass Rock:\n    pass\n\n\nclass Robot:\n    def speak(self):\n        return \"Beep\"\n\n\nTHINGS = [Dog(), Rock(), Robot()]\n",
             solution='class Dog:\n    def speak(self):\n        return "Woof"\n\n\nclass Rock:\n    pass\n\n\nclass Robot:\n    def speak(self):\n        return "Beep"\n\n\nTHINGS = [Dog(), Rock(), Robot()]\nfor t in THINGS:\n    if hasattr(t, "speak"):\n        print(t.speak())\n    else:\n        print(type(t).__name__, "is silent")', out="Woof\nRock is silent\nBeep",
             tests=[T("hasattr", "_calls('hasattr') >= 1", True, hidden=True)], hints=["hasattr(t, \"speak\")", "type(t).__name__"]),
        task("advanced", "Game loop", "Write `Zombie`, `Bat` and `Dragon` with a `position` and `update()` (zombie moves 1, bat 3, dragon 5 but only every second turn). Run 4 turns, printing positions after each:\n\n```\nTurn 1: Zombie 1, Bat 3, Dragon 0\nTurn 2: Zombie 2, Bat 6, Dragon 5\nTurn 3: Zombie 3, Bat 9, Dragon 5\nTurn 4: Zombie 4, Bat 12, Dragon 10\n```",
             requirements=["The loop calls update() on each enemy."], constraints=MOD, starter="",
             solution='class Zombie:\n    def __init__(self):\n        self.position = 0\n\n    def update(self):\n        self.position += 1\n\n\nclass Bat:\n    def __init__(self):\n        self.position = 0\n\n    def update(self):\n        self.position += 3\n\n\nclass Dragon:\n    def __init__(self):\n        self.position = 0\n        self.turns = 0\n\n    def update(self):\n        self.turns += 1\n        if self.turns % 2 == 0:\n            self.position += 5\n\n\nenemies = [Zombie(), Bat(), Dragon()]\nfor turn in range(1, 5):\n    for e in enemies:\n        e.update()\n    print(f"Turn {turn}: " + ", ".join(f"{type(e).__name__} {e.position}" for e in enemies))',
             out="Turn 1: Zombie 1, Bat 3, Dragon 0\nTurn 2: Zombie 2, Bat 6, Dragon 5\nTurn 3: Zombie 3, Bat 9, Dragon 5\nTurn 4: Zombie 4, Bat 12, Dragon 10", tests=[T("dragon", "(lambda d: (d.update(), d.position, d.update(), d.position)[1::2])(Dragon())", [0, 5], hidden=True)], hints=["Dragon counts its own turns.", "for e in enemies: e.update()"]),
        task("advanced", "Discount rules", "Write discount classes `NoDiscount`, `PercentOff(p)` and `BuyTwoGetOne` (every third item of the same price free), each with `apply(prices)` returning the total. Print each total for BASKET:\n\n```\nNoDiscount: £12.00\nPercentOff: £10.80\nBuyTwoGetOne: £10.00\n```",
             requirements=["One loop over the discount objects."], constraints=MOD, starter="BASKET = [2.0, 2.0, 2.0, 3.0, 3.0]\n",
             solution='class NoDiscount:\n    def apply(self, prices):\n        return sum(prices)\n\n\nclass PercentOff:\n    def __init__(self, percent):\n        self.percent = percent\n\n    def apply(self, prices):\n        return sum(prices) * (100 - self.percent) / 100\n\n\nclass BuyTwoGetOne:\n    def apply(self, prices):\n        total = 0\n        for price in set(prices):\n            count = prices.count(price)\n            total += price * (count - count // 3)\n        return total\n\n\nBASKET = [2.0, 2.0, 2.0, 3.0, 3.0]\nfor rule in [NoDiscount(), PercentOff(10), BuyTwoGetOne()]:\n    print(f"{type(rule).__name__}: £{rule.apply(BASKET):.2f}")',
             out="NoDiscount: £12.00\nPercentOff: £10.80\nBuyTwoGetOne: £10.00", tests=[T("b2g1", "BuyTwoGetOne().apply([1.0] * 7)", 5.0, hidden=True)], hints=["count // 3 items are free for each price.", "Each class has apply(self, prices)."]),
        task("advanced", "Notifications", "Write `Email`, `SMS` and `Push` notifiers, each with `send(user, text)` returning a string; SMS cuts text to 20 characters with `...`. Write `notify_all(user, text, notifiers)` returning the list of results:\n\n```\nEmail to ana@mail.com: Your library book is due tomorrow\nSMS to 07700900123: Your library book is...\nPush to Ana: Your library book is due tomorrow\n```",
             requirements=["notify_all only calls send()."], constraints=MOD, starter='USER = {"name": "Ana", "email": "ana@mail.com", "phone": "07700900123"}\nTEXT = "Your library book is due tomorrow"\n',
             solution='class Email:\n    def send(self, user, text):\n        return f"Email to {user[\'email\']}: {text}"\n\n\nclass SMS:\n    def send(self, user, text):\n        short = text if len(text) <= 20 else text[:20] + "..."\n        return f"SMS to {user[\'phone\']}: {short}"\n\n\nclass Push:\n    def send(self, user, text):\n        return f"Push to {user[\'name\']}: {text}"\n\n\ndef notify_all(user, text, notifiers):\n    return [n.send(user, text) for n in notifiers]\n\n\nUSER = {"name": "Ana", "email": "ana@mail.com", "phone": "07700900123"}\nTEXT = "Your library book is due tomorrow"\nfor line in notify_all(USER, TEXT, [Email(), SMS(), Push()]):\n    print(line)',
             out="Email to ana@mail.com: Your library book is due tomorrow\nSMS to 07700900123: Your library book is...\nPush to Ana: Your library book is due tomorrow", tests=[T("short sms", "SMS().send(USER, 'Hi')", "SMS to 07700900123: Hi", hidden=True)], hints=["text[:20] + \"...\" for long texts.", "A list comprehension calling n.send."]),
        task("debugging", "Fix: type checks", "The loop checks types and misses the new `Triangle`. Give every class an `area()` method and replace the if chain with one call:\n\n```\n4\n6.0\n9\n```",
             requirements=["No isinstance or type checks."], constraints=MOD, starter='class Square:\n    def __init__(self, side):\n        self.side = side\n\n\nclass Triangle:\n    def __init__(self, base, height):\n        self.base = base\n        self.height = height\n\n\nfor s in [Square(2), Triangle(3, 4), Square(3)]:\n    if isinstance(s, Square):\n        print(s.side ** 2)\n',
             solution='class Square:\n    def __init__(self, side):\n        self.side = side\n\n    def area(self):\n        return self.side ** 2\n\n\nclass Triangle:\n    def __init__(self, base, height):\n        self.base = base\n        self.height = height\n\n    def area(self):\n        return self.base * self.height / 2\n\n\nfor s in [Square(2), Triangle(3, 4), Square(3)]:\n    print(s.area())', out="4\n6.0\n9",
             tests=[T("no checks", "_calls('isinstance') == 0", True, hidden=True)], hints=["Add area() to each class.", "print(s.area())"]),
        task("debugging", "Fix: mismatched names", "The classes use different method names, so the loop crashes. Rename them so both have `speak()`:\n\n```\nWoof\nMeow\n```",
             requirements=["Keep the loop as it is."], constraints=MOD, starter='class Dog:\n    def bark(self):\n        return "Woof"\n\n\nclass Cat:\n    def meow(self):\n        return "Meow"\n\n\nfor a in [Dog(), Cat()]:\n    print(a.speak())\n',
             solution='class Dog:\n    def speak(self):\n        return "Woof"\n\n\nclass Cat:\n    def speak(self):\n        return "Meow"\n\n\nfor a in [Dog(), Cat()]:\n    print(a.speak())', out="Woof\nMeow", hints=["Polymorphism needs one shared name.", "Rename bark and meow to speak."]),
        task("real-world", "Delivery quotes", "Write `Standard`, `Express` and `Collect` delivery options, each with `name`, `cost(weight)` and `days()`: Standard £3 plus £1 per kg over 2, 3 days; Express double Standard, 1 day; Collect free, 0 days. Ask for a weight and print every option, cheapest first (ties by days):\n\n```\nWeight (kg): 5\nCollect: £0.00, ready today\nStandard: £6.00, 3 days\nExpress: £12.00, 1 day\n```",
             requirements=["Sort the option objects with a key that calls their methods."], constraints=MOD + INP, stdin="5\n", starter="",
             solution='class Standard:\n    name = "Standard"\n\n    def cost(self, weight):\n        return 3 + max(0, weight - 2)\n\n    def days(self):\n        return 3\n\n\nclass Express(Standard):\n    name = "Express"\n\n    def cost(self, weight):\n        return 2 * super().cost(weight)\n\n    def days(self):\n        return 1\n\n\nclass Collect:\n    name = "Collect"\n\n    def cost(self, weight):\n        return 0\n\n    def days(self):\n        return 0\n\n\ndef when(days):\n    if days == 0:\n        return "ready today"\n    return f"{days} day" + ("s" if days > 1 else "")\n\n\nweight = float(input("Weight (kg): "))\noptions = [Standard(), Express(), Collect()]\nfor o in sorted(options, key=lambda o: (o.cost(weight), o.days())):\n    print(f"{o.name}: £{o.cost(weight):.2f}, {when(o.days())}")',
             out="Weight (kg): 5\nCollect: £0.00, ready today\nStandard: £6.00, 3 days\nExpress: £12.00, 1 day", sample_lines=2,
             tests=[T("light", "run_program('1\\n').split(chr(10))[2:]", ["Standard: £3.00, 3 days", "Express: £6.00, 1 day"], hidden=True)], hints=["key=lambda o: (o.cost(weight), o.days())", "Express can inherit from Standard and double its cost."]),
    ],
    challenge=challenge("Intermediate", "Instrument band",
        "Write `Guitar`, `Drum` and `Piano` with `play()` and `volume()`. Write `band_report(instruments)` that prints each `NAME plays SOUND` and then the loudest instrument's name:\n\n```\nGuitar plays strum\nDrum plays boom\nPiano plays plink\nLoudest: Drum\n```",
        requirements=["band_report never checks types."], constraints=MOD, starter="",
        solution='class Guitar:\n    def play(self):\n        return "strum"\n\n    def volume(self):\n        return 70\n\n\nclass Drum:\n    def play(self):\n        return "boom"\n\n    def volume(self):\n        return 95\n\n\nclass Piano:\n    def play(self):\n        return "plink"\n\n    def volume(self):\n        return 60\n\n\ndef band_report(instruments):\n    for i in instruments:\n        print(type(i).__name__, "plays", i.play())\n    print("Loudest:", type(max(instruments, key=lambda i: i.volume())).__name__)\n\n\nband_report([Guitar(), Drum(), Piano()])',
        out="Guitar plays strum\nDrum plays boom\nPiano plays plink\nLoudest: Drum", tests=[T("other", "output_of(band_report, [Piano()])", "Piano plays plink\nLoudest: Piano", hidden=True)],
        hints=["Each class has play and volume.", "max(instruments, key=lambda i: i.volume())"]),
)

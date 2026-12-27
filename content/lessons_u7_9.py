# Python Academy lesson content, units 7-9. Checked by verify_lessons.py.
from lessons_u1_3 import arrange, blanks, choice, error, match, output, write

L = {}

# ======================= Unit 7: Object-Oriented Programming =======================

L["u7-l1"] = dict(
    objective="Describe a kind of thing with a class, and make objects from it.",
    explain=[
        "A class is a blueprint. `class Dog:` describes what every dog has; each dog you make from it is an object (also called an instance).",
        "`__init__` runs when an object is made. Its first parameter, `self`, is the new object, and `self.name = name` stores a value on it. Values stored on `self` are called attributes.",
        "You make an object by calling the class like a function: `rex = Dog(\"Rex\", 3)`. Then `rex.name` reads its attribute. Each object keeps its own values.",
    ],
    example='class Dog:\n    def __init__(self, name, age):\n        self.name = name\n        self.age = age\n\nrex = Dog("Rex", 3)\nfido = Dog("Fido", 5)\nprint(rex.name, rex.age)\nprint(fido.name)\nrex.age = 4\nprint(rex.age, fido.age)',
    exercises=[
        output('class Cat:\n    def __init__(self, name):\n        self.name = name\n\nc = Cat("Tom")\nprint(c.name)', ["Tom", "name", "Cat"],
               explain="`__init__` stored `\"Tom\"` on the object as `name`."),
        output('class Point:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n\na = Point(1, 2)\nb = Point(5, 6)\nprint(a.x + b.y)', ["7", "3", "11"],
               explain="Each object has its own values: `a.x` is 1 and `b.y` is 6."),
        output('class Box:\n    def __init__(self, size):\n        self.size = size\n\nb = Box(3)\nb.size = 10\nprint(b.size)', ["10", "3", "13"],
               explain="An attribute can be changed after the object is made."),
        blanks("Fill the gaps so the class stores the title.", 'class Book:\n    def ___(self, title):\n        ___.title = title\n\nprint(Book("Dune").title)',
               ["__init__", "self", "init", "this"], ["__init__", "self"], explain="`__init__` runs on creation and `self` is the new object.", expect="Dune"),
        error('class Car:\n    def __init__(self, brand):\n        self.brand = brand\n\ncar = Car()\nprint(car.brand)', 4, "`Car` needs a brand, but line 5 makes one without passing it.", raises="TypeError"),
        match([["class", "A blueprint"], ["Object", "One thing made from a class"], ["__init__", "Runs when an object is made"], ["self", "The object itself"], ["Attribute", "A value stored on an object"]]),
        choice("What does `self` refer to inside `__init__`?", ["The object being created", "The class", "The previous object", "The program"],
               explain="Python passes the new object in as `self` so you can store values on it."),
        write("Write a class `Rectangle` whose `__init__` takes `width` and `height` and stores them, plus an attribute `area` set to width times height.",
              "class Rectangle:\n    pass\n",
              'check("width", lambda: Rectangle(3, 4).width, 3)\ncheck("height", lambda: Rectangle(3, 4).height, 4)\ncheck("area", lambda: Rectangle(3, 4).area, 12)\n'
              'check("another rectangle", lambda: Rectangle(10, 2).area, 20, hidden=True)\n',
              "class Rectangle:\n    def __init__(self, width, height):\n        self.width = width\n        self.height = height\n        self.area = width * height\n",
              "Inside `def __init__(self, width, height):` store `self.width = width`, the same for height, and `self.area = width * height`."),
    ],
)

L["u7-l2"] = dict(
    objective="Give objects behaviour with methods.",
    explain=[
        "A method is a function written inside a class. Its first parameter is always `self`, so it can read and change the object's attributes.",
        "You call a method on an object with a dot: `counter.add()`. Python passes the object in as `self` for you, so you don't write it in the call.",
        "Methods can take more parameters and can `return` values, just like other functions.",
    ],
    example='class Counter:\n    def __init__(self):\n        self.count = 0\n\n    def add(self, n=1):\n        self.count = self.count + n\n\n    def is_big(self):\n        return self.count > 10\n\nc = Counter()\nc.add()\nc.add(20)\nprint(c.count, c.is_big())',
    exercises=[
        output('class Light:\n    def __init__(self):\n        self.on = False\n\n    def flip(self):\n        self.on = not self.on\n\nl = Light()\nl.flip()\nl.flip()\nl.flip()\nprint(l.on)', ["True", "False", "3"],
               explain="Three flips from False: True, False, True."),
        output('class Greeter:\n    def __init__(self, name):\n        self.name = name\n\n    def hello(self):\n        return "Hi " + self.name\n\nprint(Greeter("Ana").hello())', ["Hi Ana", "Hi name", "Hi self.name"],
               explain="The method reads the object's `name` through `self`."),
        output('class Wallet:\n    def __init__(self):\n        self.money = 0\n\n    def add(self, n):\n        self.money = self.money + n\n\na = Wallet()\nb = Wallet()\na.add(5)\nb.add(2)\na.add(1)\nprint(a.money, b.money)', ["6 2", "8 8", "6 0"],
               explain="Each wallet keeps its own money."),
        blanks("Fill the gap so the method can reach the object's attributes.", 'class Dog:\n    def __init__(self, name):\n        self.name = name\n\n    def speak(___):\n        return self.name + " says woof"\n\nprint(Dog("Rex").speak())',
               ["self", "dog", "this"], ["self"], explain="Every method's first parameter is `self`.", expect="Rex says woof"),
        choice("Why does this code fail?", ["`tick` is missing its `self` parameter", "`t.tick()` should be `Timer.tick()`", "`seconds` must be set outside the class", "Methods can't change attributes"],
               code='class Timer:\n    def __init__(self):\n        self.seconds = 0\n\n    def tick():\n        self.seconds = self.seconds + 1\n\nt = Timer()\nt.tick()', raises="TypeError",
               explain="Python passes the object to every method, but `tick()` accepts nothing. The error shows on the call line, but the mistake is in the `def` line."),
        match([["Method", "A function inside a class"], ["c.add()", "Calls a method"], ["self.count", "Reads an attribute in a method"], ["return in a method", "Gives a value back"]]),
        arrange("Order the lines so the program prints 15.", ["class Score:", "    def __init__(self):", "        self.points = 0", "    def win(self, n):", "        self.points = self.points + n", "s = Score()", "s.win(10)", "s.win(5)", "print(s.points)"],
                explain="Define the class and its methods, then make an object and use it.", expect="15"),
        write("Add two methods to `Cart`: `add(price)` appends a price to `self.items`, and `total()` returns the sum of the prices.",
              "class Cart:\n    def __init__(self):\n        self.items = []\n",
              'def _cart():\n    c = Cart()\n    c.add(5)\n    c.add(7)\n    return c\ncheck("total", lambda: _cart().total(), 12)\ncheck("items", lambda: _cart().items, [5, 7])\n'
              'check("empty cart", lambda: Cart().total(), 0, hidden=True)\n',
              "class Cart:\n    def __init__(self):\n        self.items = []\n\n    def add(self, price):\n        self.items.append(price)\n\n    def total(self):\n        return sum(self.items)\n",
              "`def add(self, price):` appends to `self.items`; `def total(self):` returns `sum(self.items)`."),
    ],
)

L["u7-l3"] = dict(
    objective="Build a new class on top of an existing one with inheritance.",
    explain=[
        "`class Dog(Animal):` makes `Dog` a child of `Animal`. A dog gets all of an animal's methods and attributes without writing them again.",
        "A child can replace (override) a method by defining one with the same name. Python looks in the child first, then the parent.",
        "`super().__init__(name)` runs the parent's `__init__`, so the child can add its own attributes without repeating the parent's code. `isinstance(rex, Animal)` is True for a Dog.",
    ],
    example='class Animal:\n    def __init__(self, name):\n        self.name = name\n\n    def speak(self):\n        return "..."\n\nclass Dog(Animal):\n    def speak(self):\n        return self.name + ": Woof"\n\nclass Puppy(Dog):\n    def __init__(self, name, weeks):\n        super().__init__(name)\n        self.weeks = weeks\n\nprint(Animal("Generic").speak())\nprint(Dog("Rex").speak())\np = Puppy("Bit", 8)\nprint(p.speak(), p.weeks)\nprint(isinstance(p, Animal))',
    exercises=[
        output('class A:\n    def hi(self):\n        return "A"\n\nclass B(A):\n    pass\n\nprint(B().hi())', ["A", "B", "Error"], explain="B has no `hi` of its own, so it uses A's."),
        output('class A:\n    def hi(self):\n        return "A"\n\nclass B(A):\n    def hi(self):\n        return "B"\n\nprint(B().hi())', ["B", "A", "AB"], explain="B overrides `hi`, and Python looks in the child first."),
        output('class Shape:\n    def __init__(self, name):\n        self.name = name\n\nclass Square(Shape):\n    def __init__(self, side):\n        super().__init__("square")\n        self.side = side\n\ns = Square(3)\nprint(s.name, s.side)', ["square 3", "Square 3", "3 square"],
               explain="`super().__init__` set `name`, then the child set `side`."),
        blanks("Fill the gap so `Cat` inherits from `Pet`.", 'class Pet:\n    def legs(self):\n        return 4\n\nclass Cat(___):\n    pass\n\nprint(Cat().legs())', ["Pet", "self", "object"], ["Pet"],
               explain="The parent class goes in brackets after the child's name.", expect="4"),
        choice("What does `super().__init__(name)` do?", ["Runs the parent class's __init__", "Makes a new parent object", "Deletes the parent", "Calls __init__ twice on the child"],
               explain="It reuses the parent's setup instead of repeating it."),
        match([["class B(A):", "B inherits from A"], ["Override", "Replace a parent's method"], ["super()", "Reaches the parent class"], ["isinstance(x, A)", "Is x an A (or a child of A)?"]]),
        choice("Why does `Bike().wheels` fail?", ["Bike's `__init__` never runs the parent's `__init__`", "Bike doesn't inherit from Vehicle", "`wheels` is a method", "`bell` overwrites `wheels`"],
               code='class Vehicle:\n    def __init__(self, wheels):\n        self.wheels = wheels\n\nclass Bike(Vehicle):\n    def __init__(self):\n        self.bell = True\n\nprint(Bike().wheels)', raises="AttributeError",
               explain="Bike's own `__init__` replaces the parent's. Adding `super().__init__(2)` would set `wheels`."),
        write("Write `Employee(name, salary)` with a method `pay()` that returns the salary, and `Manager(Employee)` whose `pay()` returns the salary plus a bonus of 1000.",
              "class Employee:\n    pass\n\nclass Manager:\n    pass\n",
              'check("employee", lambda: Employee("Ana", 3000).pay(), 3000)\ncheck("manager", lambda: Manager("Bo", 5000).pay(), 6000)\n'
              'check("manager is an employee", lambda: isinstance(Manager("Cy", 1), Employee), True)\ncheck("name kept", lambda: Manager("Di", 1).name, "Di", hidden=True)\n',
              "class Employee:\n    def __init__(self, name, salary):\n        self.name = name\n        self.salary = salary\n\n    def pay(self):\n        return self.salary\n\nclass Manager(Employee):\n    def pay(self):\n        return super().pay() + 1000\n",
              "`Manager(Employee)` inherits `__init__`. Its own `pay` can return `super().pay() + 1000`."),
    ],
)

L["u7-l4"] = dict(
    objective="Make your objects work with print, ==, len and + using special methods.",
    explain=[
        "Special methods have double underscores on both sides, like `__init__`. Python calls them for you at the right moment.",
        "`__str__` decides what `print(obj)` shows. Without it you get something like `<__main__.Point object at 0x...>`.",
        "`__eq__` decides what `==` means, `__len__` what `len()` gives, and `__add__` what `+` does. They let your classes feel like built-in types.",
    ],
    example='class Point:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n\n    def __str__(self):\n        return f"({self.x}, {self.y})"\n\n    def __eq__(self, other):\n        return self.x == other.x and self.y == other.y\n\n    def __add__(self, other):\n        return Point(self.x + other.x, self.y + other.y)\n\na = Point(1, 2)\nb = Point(3, 4)\nprint(a + b)\nprint(a == Point(1, 2))',
    exercises=[
        output('class Coin:\n    def __init__(self, value):\n        self.value = value\n\n    def __str__(self):\n        return f"{self.value}c"\n\nprint(Coin(50))', ["50c", "Coin(50)", "50"],
               explain="`print` uses `__str__`."),
        output('class Team:\n    def __init__(self, members):\n        self.members = members\n\n    def __len__(self):\n        return len(self.members)\n\nprint(len(Team(["a", "b", "c"])))', ["3", "1", "Error"],
               explain="`len()` calls `__len__`."),
        output('class Money:\n    def __init__(self, n):\n        self.n = n\n\n    def __eq__(self, other):\n        return self.n == other.n\n\nprint(Money(5) == Money(5))', ["True", "False", "Error"],
               explain="`__eq__` compares the amounts. Without it, two separate objects are never equal."),
        output('class Money:\n    def __init__(self, n):\n        self.n = n\n\nprint(Money(5) == Money(5))', ["False", "True", "Error"],
               explain="Without `__eq__`, `==` asks whether they are the very same object, and they aren't."),
        blanks("Fill the gap so `print` shows the name.", 'class User:\n    def __init__(self, name):\n        self.name = name\n\n    def ___(self):\n        return "User " + self.name\n\nprint(User("ana"))',
               ["__str__", "__print__", "__len__"], ["__str__"], explain="`print` looks for `__str__`.", expect="User ana"),
        match([["__str__", "Used by print()"], ["__eq__", "Used by =="], ["__len__", "Used by len()"], ["__add__", "Used by +"]]),
        error('class Bag:\n    def __init__(self):\n        self.items = []\n\nprint(len(Bag()))', 4, "`Bag` has no `__len__`, so `len()` doesn't know how to measure it.", raises="TypeError"),
        write("Give `Vector` an `__add__` that returns a new Vector with the x and y added, and a `__str__` that returns text like `Vector(4, 6)`.",
              "class Vector:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n",
              'def _v():\n    return Vector(1, 2) + Vector(3, 4)\ncheck("x", lambda: _v().x, 4)\ncheck("y", lambda: _v().y, 6)\ncheck("str", lambda: str(_v()), "Vector(4, 6)")\n'
              'check("returns a Vector", lambda: isinstance(_v(), Vector), True, hidden=True)\n',
              'class Vector:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n\n    def __add__(self, other):\n        return Vector(self.x + other.x, self.y + other.y)\n\n    def __str__(self):\n        return f"Vector({self.x}, {self.y})"\n',
              "`def __add__(self, other):` returns `Vector(self.x + other.x, self.y + other.y)`. `__str__` returns an f-string."),
    ],
)

L["u7-c"] = dict(
    objective="Design a small class with rules: a bank account.",
    explain=[
        "`BankAccount(owner, balance=0)` stores the owner and balance. `deposit(amount)` adds money. `withdraw(amount)` takes money out and returns `True`, but if there isn't enough it changes nothing and returns `False`.",
        "`history` is a list of every successful change, like `[\"deposit 50\", \"withdraw 20\"]`.",
    ],
    example="class Example:\n    def __init__(self):\n        self.log = []\n\ne = Example()\ne.log.append(\"hello\")\nprint(e.log)",
    exercises=[
        write("Write the `BankAccount` class.",
              "class BankAccount:\n    pass\n",
              'def _acct():\n    a = BankAccount("Ana")\n    a.deposit(50)\n    a.withdraw(20)\n    return a\ndef _refused():\n    a = _acct()\n    return a.withdraw(100), a.balance\n'
              'check("balance after deposit 50, withdraw 20", lambda: _acct().balance, 30)\ncheck("withdraw returns True", lambda: BankAccount("Bo", 50).withdraw(20), True)\n'
              'check("withdrawing too much: False, balance unchanged", _refused, (False, 30))\n'
              'check("history", lambda: _acct().history, ["deposit 50", "withdraw 20"])\n'
              'check("starting balance", lambda: BankAccount("Bo", 10).balance, 10, hidden=True)\ncheck("owner", lambda: _acct().owner, "Ana", hidden=True)\n'
              'check("exact amount", lambda: BankAccount("Cy", 5).withdraw(5), True, hidden=True)\n',
              'class BankAccount:\n    def __init__(self, owner, balance=0):\n        self.owner = owner\n        self.balance = balance\n        self.history = []\n\n    def deposit(self, amount):\n        self.balance = self.balance + amount\n        self.history.append(f"deposit {amount}")\n\n    def withdraw(self, amount):\n        if amount > self.balance:\n            return False\n        self.balance = self.balance - amount\n        self.history.append(f"withdraw {amount}")\n        return True\n',
              "In `withdraw`, check `amount > self.balance` first and return False. Each successful change appends an f-string to `self.history`."),
    ],
)

# ======================= Unit 8: Algorithms and Data Structures =======================

L["u8-l1"] = dict(
    objective="Estimate how the running time of code grows with Big-O.",
    explain=[
        "Big-O describes how the work grows as the input gets bigger, ignoring small details. Looping once over n items is **O(n)**: twice the data, about twice the work.",
        "Work that doesn't depend on the size, like `items[0]` or a dictionary lookup, is **O(1)**. A loop inside a loop over the same items is **O(n²)**: twice the data, four times the work.",
        "Halving the problem at each step, as binary search does, is **O(log n)**: a million items need only about 20 steps.",
    ],
    example="def count_steps(n):\n    steps = 0\n    for i in range(n):\n        for j in range(n):\n            steps = steps + 1\n    return steps\n\nprint(count_steps(10), count_steps(20))\n\nn = 1_000_000\nhalvings = 0\nwhile n > 1:\n    n = n // 2\n    halvings = halvings + 1\nprint(halvings)",
    exercises=[
        choice("What is the Big-O of summing a list with one for loop?", ["O(n)", "O(1)", "O(n²)", "O(log n)"], explain="Each item is visited once."),
        choice("What is the Big-O of `scores[\"ana\"]` on a dictionary?", ["O(1)", "O(n)", "O(n²)", "O(log n)"], explain="A dictionary jumps straight to the key, however big it is."),
        choice("What is the Big-O of this code?", ["O(n²)", "O(n)", "O(2n)", "O(1)"], code="for a in items:\n    for b in items:\n        print(a, b)",
               explain="For each of n items, the inner loop runs n times."),
        output("steps = 0\nfor i in range(4):\n    for j in range(4):\n        steps = steps + 1\nprint(steps)", ["16", "8", "4"], explain="4 × 4 = 16. Nested loops multiply."),
        output("n = 64\nsteps = 0\nwhile n > 1:\n    n = n // 2\n    steps = steps + 1\nprint(steps)", ["6", "32", "64"], explain="64, 32, 16, 8, 4, 2, 1: six halvings. That's O(log n)."),
        match([["O(1)", "Same time, any size"], ["O(log n)", "Halves the problem each step"], ["O(n)", "Looks at each item once"], ["O(n²)", "A loop inside a loop"]]),
        choice("A list has 1,000 items and an O(n²) function takes 1 second. Roughly how long for 2,000 items?", ["4 seconds", "2 seconds", "1 second", "8 seconds"],
               explain="Twice the data, squared: 2² = 4 times the work."),
        write("`has_duplicate(items)` should return True if any value appears twice. The starter compares every pair (O(n²)). Rewrite it in O(n) using a set to remember what you've seen.",
              "def has_duplicate(items):\n    for i in range(len(items)):\n        for j in range(len(items)):\n            if i != j and items[i] == items[j]:\n                return True\n    return False\n",
              'check("[1, 2, 3, 2]", lambda: has_duplicate([1, 2, 3, 2]), True)\ncheck("[1, 2, 3]", lambda: has_duplicate([1, 2, 3]), False)\n'
              'check("uses a set", lambda: "set(" in _CODE or "{" in _CODE, True)\ncheck("one loop only", lambda: _CODE.count("for ") <= 1, True)\n'
              'check("big list is fast", lambda: has_duplicate(list(range(20000)) + [5]), True, hidden=True)\ncheck("empty", lambda: has_duplicate([]), False, hidden=True)\n',
              "def has_duplicate(items):\n    seen = set()\n    for x in items:\n        if x in seen:\n            return True\n        seen.add(x)\n    return False\n",
              "Start with `seen = set()`. For each item: if it's already `in seen` return True, otherwise `seen.add(x)`."),
    ],
)

L["u8-l2"] = dict(
    objective="Find items with linear search and with binary search.",
    explain=[
        "Linear search checks items one by one from the start. It works on any list and is O(n).",
        "Binary search only works on a **sorted** list. Look at the middle: if the target is bigger, throw away the left half; if smaller, the right half. Repeat. That's O(log n).",
        "Searches usually return the item's index, or -1 when it isn't there. Python's `in` and `.index()` do a linear search for you.",
    ],
    example='def linear_search(items, target):\n    for i in range(len(items)):\n        if items[i] == target:\n            return i\n    return -1\n\nnums = [3, 8, 12, 20, 31, 47]\nprint(linear_search(nums, 20))\nprint(linear_search(nums, 5))\nprint(nums.index(31))',
    exercises=[
        output("def find(items, t):\n    for i in range(len(items)):\n        if items[i] == t:\n            return i\n    return -1\n\nprint(find([4, 9, 2, 9], 9))", ["1", "3", "9"],
               explain="It returns as soon as it finds the first 9, at index 1."),
        output('print(["a", "b", "c"].index("c"))', ["2", "3", "c"], explain="`index` gives the position, counting from 0."),
        choice("Which list can binary search be used on?", ["[2, 5, 9, 14]", "[9, 2, 14, 5]", "[14, 9, 5, 2, 7]", "Any list"],
               explain="Binary search needs the items in order. (A list sorted largest-first needs the comparisons flipped.)"),
        choice("Binary search on 1,000 sorted items needs at most about how many looks?", ["10", "500", "1,000", "100"],
               explain="Each look halves what's left: 2¹⁰ = 1,024, so about 10."),
        output("nums = [1, 3, 5, 7, 9, 11, 13]\nlow, high = 0, len(nums) - 1\nmid = (low + high) // 2\nprint(nums[mid])", ["7", "5", "9"],
               explain="low 0 and high 6 give mid 3, and `nums[3]` is 7."),
        match([["Linear search", "Checks items one by one"], ["Binary search", "Halves a sorted list"], ["-1", "Means not found"], ["mid", "The middle index"]]),
        error("items = [5, 6, 7]\nprint(items.index(8))", 1, "8 isn't in the list, so `index` raises an error. Check with `in` first.", raises="ValueError"),
        write("Write `count_at_least(items, limit)` that returns how many items are at least `limit`, using a loop (a linear scan).",
              "def count_at_least(items, limit):\n    pass\n",
              'check("[3, 8, 5, 10], 5", lambda: count_at_least([3, 8, 5, 10], 5), 3)\ncheck("none", lambda: count_at_least([1, 2], 9), 0)\n'
              'check("empty", lambda: count_at_least([], 1), 0, hidden=True)\n',
              "def count_at_least(items, limit):\n    count = 0\n    for x in items:\n        if x >= limit:\n            count = count + 1\n    return count\n",
              "Keep a count, add 1 whenever `x >= limit`, and return it."),
    ],
)

L["u8-l3"] = dict(
    objective="Sort data with Python's built-in tools and understand how a simple sort works.",
    explain=[
        "`sorted(items)` returns a new sorted list; `items.sort()` sorts the list in place and returns `None`. Add `reverse=True` for largest first.",
        "`key=` says what to sort by: `sorted(words, key=len)` sorts by length. With tuples or dictionaries, `key=lambda p: p[1]` sorts by the second item. A `lambda` is a tiny unnamed function.",
        "Under the hood, simple sorts like bubble sort swap neighbours that are in the wrong order, again and again (O(n²)). Python's own sort is much faster: O(n log n).",
    ],
    example='nums = [5, 2, 9, 1]\nprint(sorted(nums))\nprint(sorted(nums, reverse=True))\nprint(nums)\n\nwords = ["kiwi", "fig", "banana"]\nprint(sorted(words, key=len))\n\npeople = [("Ana", 31), ("Bo", 25)]\nprint(sorted(people, key=lambda p: p[1]))',
    exercises=[
        output("print(sorted([3, 1, 2]))", ["[1, 2, 3]", "[3, 2, 1]", "[3, 1, 2]"], explain="Smallest first by default."),
        output("nums = [3, 1, 2]\nresult = nums.sort()\nprint(result)", ["None", "[1, 2, 3]", "[3, 1, 2]"], explain="`.sort()` changes the list itself and returns None."),
        output('print(sorted(["pear", "fig", "apple"], key=len))', ["['fig', 'pear', 'apple']", "['apple', 'fig', 'pear']", "['pear', 'fig', 'apple']"],
               explain="Sorted by length: 3, 4, 5 letters."),
        output('print(sorted(["b", "C", "a"]))', ["['C', 'a', 'b']", "['a', 'b', 'C']", "['a', 'C', 'b']"],
               explain="Capital letters sort before lower-case ones. Use `key=str.lower` to ignore case."),
        blanks("Fill the gap to sort from highest to lowest.", "print(sorted([4, 9, 1], ___=True))", ["reverse", "desc", "backwards"], ["reverse"],
               explain="`reverse=True` flips the order.", expect="[9, 4, 1]"),
        match([["sorted(x)", "Returns a new sorted list"], ["x.sort()", "Sorts in place"], ["key=len", "Sort by length"], ["reverse=True", "Largest first"]]),
        arrange("Order the lines so one pass of bubble sort runs and prints [2, 5, 1, 9].",
                ["nums = [5, 2, 9, 1]", "for i in range(len(nums) - 1):", "    if nums[i] > nums[i + 1]:", "        nums[i], nums[i + 1] = nums[i + 1], nums[i]", "print(nums)"],
                explain="One pass swaps each out-of-order neighbour pair, carrying the biggest number to the end.", expect="[2, 5, 1, 9]"),
        write("Set `ranked` to the names in `scores`, sorted from the highest score to the lowest.",
              'scores = {"Ana": 72, "Bo": 95, "Cy": 88}\n',
              'check("ranked", lambda: ranked, ["Bo", "Cy", "Ana"])\ncheck("other scores", lambda: rerun(scores={"x": 1, "y": 3, "z": 2})["ranked"], ["y", "z", "x"], hidden=True)\n',
              'scores = {"Ana": 72, "Bo": 95, "Cy": 88}\nranked = sorted(scores, key=lambda name: scores[name], reverse=True)\n',
              "`sorted(scores, ...)` sorts the keys. Use `key=lambda name: scores[name]` and `reverse=True`."),
    ],
)

L["u8-l4"] = dict(
    objective="Use stacks (last in, first out) and queues (first in, first out).",
    explain=[
        "A **stack** is like a pile of plates: you add to the top and take from the top. A list does this with `append()` and `pop()`. Undo buttons and checking brackets use stacks.",
        "A **queue** is like a line at a shop: first in, first out. `collections.deque` does this fast with `append()` and `popleft()`.",
        "Taking from the front of a plain list with `pop(0)` works but is O(n), because every other item shifts. `deque` makes both ends O(1).",
    ],
    example='from collections import deque\n\nstack = []\nstack.append("a")\nstack.append("b")\nstack.append("c")\nprint(stack.pop(), stack)\n\nqueue = deque()\nqueue.append("Ana")\nqueue.append("Bo")\nprint(queue.popleft(), list(queue))',
    exercises=[
        output("s = []\ns.append(1)\ns.append(2)\ns.append(3)\nprint(s.pop())", ["3", "1", "[1, 2]"], explain="A stack gives back the last item added."),
        output("from collections import deque\nq = deque([1, 2, 3])\nq.append(4)\nprint(q.popleft())", ["1", "4", "3"], explain="A queue gives back the first item."),
        output("s = [\"x\"]\ns.append(\"y\")\ns.pop()\ns.append(\"z\")\nprint(s)", ["['x', 'z']", "['x', 'y', 'z']", "['z']"], explain="y is added, then removed, then z is added."),
        match([["Stack", "Last in, first out"], ["Queue", "First in, first out"], ["list.pop()", "Takes from the end"], ["deque.popleft()", "Takes from the front"]]),
        choice("Which fits an Undo button best?", ["A stack", "A queue", "A sorted list", "A dictionary"], explain="Undo reverses the most recent action first: last in, first out."),
        choice("Which fits printing documents in the order they were sent?", ["A queue", "A stack", "A set", "A tuple"], explain="First sent, first printed."),
        error("s = []\ns.append(1)\ns.pop()\ns.pop()", 3, "The stack is already empty when line 4 tries to pop again.", raises="IndexError"),
        write("Write `balanced(text)` that returns True if every `(` has a matching `)` in the right order. Use a list as a stack.",
              "def balanced(text):\n    pass\n",
              'check("(a(b)c)", lambda: balanced("(a(b)c)"), True)\ncheck(")(", lambda: balanced(")("), False)\ncheck("((", lambda: balanced("(("), False)\n'
              'check("no brackets", lambda: balanced("abc"), True, hidden=True)\ncheck("()())", lambda: balanced("()())"), False, hidden=True)\n',
              'def balanced(text):\n    stack = []\n    for c in text:\n        if c == "(":\n            stack.append(c)\n        elif c == ")":\n            if not stack:\n                return False\n            stack.pop()\n    return len(stack) == 0\n',
              "Push on `(`. On `)`, if the stack is empty return False, otherwise pop. At the end the stack must be empty."),
    ],
)

L["u8-c"] = dict(
    objective="Write binary search yourself.",
    explain=[
        "`binary_search(items, target)` gets a sorted list. Return the target's index, or -1 if it isn't there.",
        "Keep `low` and `high` indexes. While `low <= high`, look at `mid = (low + high) // 2` and move `low` or `high` past it. The tests check you don't simply call `.index()` or loop over every item.",
    ],
    example="low, high = 0, 9\nprint((low + high) // 2)",
    exercises=[
        write("Write `binary_search(items, target)`.",
              "def binary_search(items, target):\n    return -1\n",
              '_nums = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]\ncheck("finds 23", lambda: binary_search(_nums, 23), 5)\ncheck("first item", lambda: binary_search(_nums, 2), 0)\n'
              'check("last item", lambda: binary_search(_nums, 91), 9)\ncheck("missing", lambda: binary_search(_nums, 7), -1)\n'
              'check("empty list", lambda: binary_search([], 3), -1, hidden=True)\ncheck("no .index()", lambda: ".index(" not in _CODE and " in items" not in _CODE, True, hidden=True)\n'
              'check("large list", lambda: binary_search(list(range(0, 2000000, 2)), 1999998), 999999, hidden=True)\n',
              "def binary_search(items, target):\n    low, high = 0, len(items) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if items[mid] == target:\n            return mid\n        if items[mid] < target:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return -1\n",
              "If `items[mid] < target`, set `low = mid + 1`; if bigger, `high = mid - 1`. Stop when `low > high`."),
    ],
)

# ======================= Unit 9: Mathematics for AI =======================

L["u9-l1"] = dict(
    objective="Work with vectors: lists of numbers that describe a point or a direction.",
    explain=[
        "In AI, almost everything becomes a vector: a list of numbers. A house might be `[3, 120, 1998]` for rooms, square metres and year built.",
        "Vectors of the same length are added item by item: `[1, 2] + [3, 4]` gives `[4, 6]`. Multiplying by a number (a scalar) scales every item.",
        "The length (or norm) of `[3, 4]` is √(3² + 4²) = 5. In Python, `zip(a, b)` walks two lists side by side, which makes item-by-item maths easy.",
    ],
    example="import math\n\na = [1, 2, 3]\nb = [4, 5, 6]\nprint([x + y for x, y in zip(a, b)])\nprint([2 * x for x in a])\n\nv = [3, 4]\nprint(math.sqrt(sum(x * x for x in v)))",
    exercises=[
        output("a = [1, 2]\nb = [10, 20]\nprint([x + y for x, y in zip(a, b)])", ["[11, 22]", "[1, 2, 10, 20]", "[30, 3]"], explain="Item by item: 1 + 10, 2 + 20."),
        output("print([1, 2] + [3, 4])", ["[1, 2, 3, 4]", "[4, 6]", "Error"], explain="Careful: `+` on Python lists joins them. Vector addition needs `zip` (or a library like NumPy)."),
        output("v = [1, -2, 3]\nprint([3 * x for x in v])", ["[3, -6, 9]", "[1, -2, 3, 1, -2, 3, 1, -2, 3]", "[4, 1, 6]"], explain="Each item is scaled by 3."),
        output("import math\nprint(math.sqrt(6 * 6 + 8 * 8))", ["10.0", "14.0", "100"], explain="√(36 + 64) = √100 = 10. `sqrt` always gives a float."),
        blanks("Fill the gap so the two vectors are walked side by side.", "a = [5, 7]\nb = [1, 2]\nprint([x - y for x, y in ___(a, b)])", ["zip", "range", "sum"], ["zip"],
               explain="`zip` pairs up the items.", expect="[4, 5]"),
        match([["Vector", "A list of numbers"], ["Scalar", "A single number"], ["Norm", "The vector's length"], ["zip(a, b)", "Pairs items side by side"]]),
        choice("Why do machine learning models use vectors?", ["Models can only do maths on numbers", "Vectors take less memory than text", "Python needs them", "They sort faster"],
               explain="Text, images and sound are turned into numbers so models can compute with them."),
        write("Write `distance(a, b)` that returns the straight-line distance between two points of any dimension: the square root of the sum of squared differences.",
              "import math\n\ndef distance(a, b):\n    pass\n",
              'check("(0,0) to (3,4)", lambda: distance([0, 0], [3, 4]), 5.0)\ncheck("3D", lambda: distance([1, 2, 3], [1, 2, 3]), 0.0)\n'
              'check("(1,1) to (4,5)", lambda: distance([1, 1], [4, 5]), 5.0, hidden=True)\ncheck("1D", lambda: distance([2], [7]), 5.0, hidden=True)\n',
              "import math\n\ndef distance(a, b):\n    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))\n",
              "`zip(a, b)` gives pairs; square each difference, `sum` them, then `math.sqrt`."),
    ],
)

L["u9-l2"] = dict(
    objective="Store tables of numbers as matrices and multiply them.",
    explain=[
        "A matrix is a grid of numbers. In Python, a list of rows: `m = [[1, 2], [3, 4]]`. `m[0][1]` is row 0, column 1, which is 2. A 2×3 matrix has 2 rows and 3 columns.",
        "Transposing swaps rows and columns: row 0 becomes column 0. `[list(col) for col in zip(*m)]` does it in one line.",
        "Multiplying a matrix by a vector gives one number per row: the dot product of that row with the vector. A neural network layer is exactly this: inputs times a matrix of weights.",
    ],
    example="m = [[1, 2],\n     [3, 4],\n     [5, 6]]\nprint(len(m), \"rows,\", len(m[0]), \"columns\")\nprint(m[2][0])\nprint([list(col) for col in zip(*m)])\n\nv = [10, 1]\nprint([sum(a * b for a, b in zip(row, v)) for row in m])",
    exercises=[
        output("m = [[1, 2, 3], [4, 5, 6]]\nprint(m[1][2])", ["6", "2", "5"], explain="Row 1 is `[4, 5, 6]`; column 2 of it is 6."),
        output("m = [[1, 2, 3], [4, 5, 6]]\nprint(len(m), len(m[0]))", ["2 3", "3 2", "6 6"], explain="2 rows, each with 3 columns: a 2×3 matrix."),
        output("m = [[1, 2], [3, 4]]\nprint([list(c) for c in zip(*m)])", ["[[1, 3], [2, 4]]", "[[1, 2], [3, 4]]", "[[4, 3], [2, 1]]"], explain="Transposing turns columns into rows."),
        output("row = [2, 3]\nv = [10, 1]\nprint(sum(a * b for a, b in zip(row, v)))", ["23", "13", "[20, 3]"], explain="2×10 + 3×1 = 23."),
        blanks("Fill the gap to read the bottom-right number.", "m = [[7, 8], [9, 4]]\nprint(m[1][___])", ["1", "0", "2"], ["1"], explain="Row 1, column 1.", expect="4"),
        match([["m[i][j]", "Row i, column j"], ["Transpose", "Swaps rows and columns"], ["2×3", "2 rows, 3 columns"], ["Matrix × vector", "One dot product per row"]]),
        error("m = [[1, 2], [3, 4]]\nprint(m[2][0])", 1, "There are only rows 0 and 1, so row 2 doesn't exist.", raises="IndexError"),
        write("Write `mat_vec(m, v)` that multiplies matrix `m` by vector `v` and returns the resulting list.",
              "def mat_vec(m, v):\n    pass\n",
              'check("2×2", lambda: mat_vec([[1, 2], [3, 4]], [1, 1]), [3, 7])\ncheck("identity", lambda: mat_vec([[1, 0], [0, 1]], [5, 9]), [5, 9])\n'
              'check("3×2", lambda: mat_vec([[1, 2], [0, 1], [2, 0]], [3, 4]), [11, 4, 6], hidden=True)\n',
              "def mat_vec(m, v):\n    return [sum(a * b for a, b in zip(row, v)) for row in m]\n",
              "For each row, compute `sum(a * b for a, b in zip(row, v))`."),
    ],
)

L["u9-l3"] = dict(
    objective="Understand derivatives as slopes, and use them to find a minimum.",
    explain=[
        "The derivative of a function tells you its slope: how fast the output changes when the input changes a little. For `f(x) = x²` the derivative is `2x`, so at x = 3 the slope is 6.",
        "You can estimate it in code: `(f(x + h) - f(x)) / h` with a tiny `h`, like 0.0001.",
        "Machine learning trains by **gradient descent**: take a small step against the slope, `x = x - rate * slope`, again and again, and you slide down to the lowest point of the error.",
    ],
    example="def f(x):\n    return x * x\n\ndef slope(f, x, h=0.0001):\n    return (f(x + h) - f(x)) / h\n\nprint(round(slope(f, 3), 2))\n\nx = 5.0\nfor step in range(50):\n    x = x - 0.1 * slope(f, x)\nprint(round(x, 3))",
    exercises=[
        choice("The derivative of a function at a point tells you…", ["its slope there", "its highest value", "where it crosses zero", "its average"],
               explain="It measures how steeply the output changes."),
        output("def f(x):\n    return 3 * x + 1\n\nh = 0.001\nprint(round((f(2 + h) - f(2)) / h, 2))", ["3.0", "7.0", "1.0"], explain="A straight line `3x + 1` has the same slope, 3, everywhere."),
        choice("For f(x) = x², what is the slope at x = 0?", ["0", "1", "2", "It has none"], explain="The derivative is 2x, which is 0 at the bottom of the curve."),
        output("x = 4.0\nslope = 2 * x\nx = x - 0.25 * slope\nprint(x)", ["2.0", "6.0", "4.0"], explain="One gradient descent step: 4 − 0.25 × 8 = 2. It moved towards the minimum at 0."),
        blanks("Fill the gap so each step moves downhill.", "x = 10.0\nfor i in range(100):\n    slope = 2 * x\n    x = x ___ 0.1 * slope\nprint(round(x, 3))", ["-", "+", "*"], ["-"],
               explain="Going against the slope moves towards the minimum.", expect="0.0"),
        match([["Derivative", "The slope of a function"], ["h", "A tiny change in x"], ["Gradient descent", "Steps downhill repeatedly"], ["Learning rate", "How big each step is"]]),
        choice("What happens if the learning rate is far too big?", ["The steps overshoot and can jump away from the minimum", "Training gets more accurate", "Nothing changes", "It always stops at once"],
               explain="Huge steps jump over the valley, sometimes further each time."),
        write("Find the minimum of `f(x) = (x - 3)²` with gradient descent: start at `x = 0`, use the slope `2 * (x - 3)`, a learning rate of 0.1, and 100 steps. Store the result in `x`.",
              "x = 0\n",
              'check("near 3", lambda: round(x, 3), 3.0)\ncheck("uses a loop", lambda: "for " in _CODE or "while " in _CODE, True)\ncheck("doesn\'t just set x = 3", lambda: "x = 3\\n" not in _CODE, True)\n'
              'check("from another start", lambda: round(rerun(x=50)["x"], 3), 3.0, hidden=True)\n',
              "x = 0\nfor step in range(100):\n    slope = 2 * (x - 3)\n    x = x - 0.1 * slope\n",
              "Loop 100 times: `slope = 2 * (x - 3)`, then `x = x - 0.1 * slope`."),
    ],
)

L["u9-l4"] = dict(
    objective="Reason about chance with probability, and simulate it in code.",
    explain=[
        "A probability is a number from 0 (never) to 1 (certain). For equally likely outcomes it's favourable ÷ total: a die rolls a 6 with probability 1/6.",
        "For two independent events, multiply: two heads in a row is 0.5 × 0.5 = 0.25. The chance something does **not** happen is 1 minus the chance it does.",
        "You can estimate a probability by simulation with `random`: try it many times and count. Classifiers in AI output probabilities, like \"spam: 0.92\".",
    ],
    example="import random\nrandom.seed(1)\n\nrolls = [random.randint(1, 6) for _ in range(60000)]\nprint(round(rolls.count(6) / len(rolls), 3))\nprint(round(1 / 6, 3))\n\nprint(0.5 * 0.5)\nprint(1 - 0.9)",
    exercises=[
        output("print(0.5 * 0.5 * 0.5)", ["0.125", "1.5", "0.5"], explain="Three independent coin flips all landing heads: ½ × ½ × ½."),
        choice("A bag has 3 red and 7 blue marbles. What is the chance of drawing red?", ["0.3", "0.7", "3", "0.37"], explain="3 favourable out of 10."),
        choice("The chance of rain is 0.2. What is the chance it stays dry?", ["0.8", "0.2", "1.2", "0.02"], explain="1 − 0.2 = 0.8."),
        output("outcomes = [1, 2, 3, 4, 5, 6]\neven = [n for n in outcomes if n % 2 == 0]\nprint(len(even) / len(outcomes))", ["0.5", "3", "0.333"], explain="3 even faces out of 6."),
        blanks("Fill the gap to pick a random whole number from 1 to 6.", "import random\nroll = random.___(1, 6)\nprint(1 <= roll <= 6)", ["randint", "choice", "range"], ["randint"],
               explain="`randint(a, b)` includes both ends.", expect="True"),
        match([["0", "Impossible"], ["1", "Certain"], ["P(A and B)", "Multiply, if independent"], ["P(not A)", "1 − P(A)"]]),
        choice("A spam filter says a message is spam with probability 0.92. What does that mean?", ["It's very likely, but not certain, to be spam", "92% of the message is spam", "It is definitely spam", "92 people marked it"],
               explain="Models give a confidence; you choose the threshold for acting on it."),
        write("Estimate the chance that two dice add up to 7: simulate `trials` rolls of two dice with `random.randint`, and set `estimate` to the fraction that sum to 7. (The true answer is 1/6.)",
              "import random\ntrials = 100000\n",
              'check("close to 1/6", lambda: abs(estimate - 1 / 6) < 0.01, True)\ncheck("uses random", lambda: "randint" in _CODE, True)\n'
              'check("is a fraction", lambda: 0 <= estimate <= 1, True, hidden=True)\n',
              "import random\ntrials = 100000\nhits = 0\nfor _ in range(trials):\n    if random.randint(1, 6) + random.randint(1, 6) == 7:\n        hits = hits + 1\nestimate = hits / trials\n",
              "Count `hits` in a loop of `trials`, then `estimate = hits / trials`."),
    ],
)

L["u9-c"] = dict(
    objective="Compute a dot product and cosine similarity by hand.",
    explain=[
        "The dot product multiplies two vectors item by item and adds the results: `[1, 2, 3] · [4, 5, 6]` = 4 + 10 + 18 = 32.",
        "Cosine similarity, `dot(a, b) / (|a| × |b|)`, says how alike two vectors' directions are: 1 means the same direction, 0 unrelated. Search engines and chatbots use it to find similar text. Don't use any libraries other than `math`.",
    ],
    example="import math\nprint(math.sqrt(9 + 16))",
    exercises=[
        write("Write `dot(a, b)` and `cosine(a, b)`. Round the cosine to 3 decimal places.",
              "import math\n\ndef dot(a, b):\n    pass\n\ndef cosine(a, b):\n    pass\n",
              'check("dot", lambda: dot([1, 2, 3], [4, 5, 6]), 32)\ncheck("dot of zeros", lambda: dot([0, 0], [5, 5]), 0)\n'
              'check("same direction", lambda: cosine([1, 2], [2, 4]), 1.0)\ncheck("at right angles", lambda: cosine([1, 0], [0, 1]), 0.0)\n'
              'check("in between", lambda: cosine([1, 2, 3], [4, 5, 6]), 0.975, hidden=True)\ncheck("opposite", lambda: cosine([1, 1], [-1, -1]), -1.0, hidden=True)\n',
              "import math\n\ndef dot(a, b):\n    return sum(x * y for x, y in zip(a, b))\n\ndef cosine(a, b):\n    return round(dot(a, b) / (math.sqrt(dot(a, a)) * math.sqrt(dot(b, b))), 3)\n",
              "`dot` is `sum(x * y for x, y in zip(a, b))`. The length of `a` is `math.sqrt(dot(a, a))`."),
    ],
)

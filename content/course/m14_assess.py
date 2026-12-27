"""Module 14 assessments: the exam pool, the practical programming test and the module project.

Each exam attempt draws EXAM_SIZE questions from EXAM, spread across the
lessons; `lesson` says which lesson a question tests (for weak-topic reports)."""
from lib import *

EXAM_SIZE = 20

def q(lesson, question):
    question["lesson"] = lesson
    return question

EXAM = [
    # ---- Lesson 1: Iterators
    q(1, output('''
        it = iter([10, 20, 30])
        next(it)
        print(next(it), list(it))
    ''', ["20 [30]", "10 [20, 30]", "20 [20, 30]"], 0, "Each next() moves the iterator on; list() takes what is left.",
        whys={1: "next(it) was already called once.", 2: "20 has been used up."}, topic="iter() and next()")),
    q(1, choice("What does a for loop do when the iterator raises StopIteration?", ["Ends the loop quietly", "Crashes with an error", "Starts again from the beginning", "Skips one item"], 0,
        "StopIteration is how an iterator says it has finished.", whys={1: "The for loop catches it.", 2: "An iterator doesn't restart.", 3: "It ends the loop."}, topic="StopIteration")),
    q(1, error('''
        it = iter("ab")
        print(next(it))
        print(next(it))
        print(next(it))
    ''', 3, "Only two letters: the third next() raises StopIteration.", raises="StopIteration", topic="StopIteration")),
    q(1, match([["__iter__", "Returns the iterator"], ["__next__", "Returns the next value"], ["StopIteration", "Signals the end"], ["iter(x)", "Gets an iterator from an iterable"]],
        prompt="Match each piece to its job.", topic="Writing an iterator class")),
    # ---- Lesson 2: Generators
    q(2, output('''
        def gen():
            yield 1
            yield 2
            yield 3
        g = gen()
        print(next(g), sum(g))
    ''', ["1 5", "1 6", "6 0"], 0, "next takes 1; sum adds what is left: 2 + 3.",
        whys={1: "1 has already been taken.", 2: "next(g) runs first."}, topic="Generator functions")),
    q(2, output('''
        squares = (n * n for n in range(4))
        print(list(squares), list(squares))
    ''', ["[0, 1, 4, 9] []", "[0, 1, 4, 9] [0, 1, 4, 9]", "[1, 4, 9, 16] []"], 0, "A generator can only be used once.",
        whys={1: "The second list() finds it used up.", 2: "range(4) starts at 0."}, topic="Generator expressions")),
    q(2, choice("Why can a generator handle a huge or endless sequence?", ["It makes one value at a time, only when asked", "It stores every value in memory first", "It runs in the background", "It skips most of the values"], 0,
        "That's lazy evaluation.", whys={1: "That's what a list does.", 2: "It runs only when next() is called.", 3: "It produces every value, on demand."}, topic="Lazy evaluation")),
    q(2, blanks("Complete the generator so the program prints `[0, 2, 4]`.", '''
        def evens(limit):
            n = 0
            while n < limit:
                ___ n
                n += 2
        print(___(evens(6)))
    ''', ["yield", "list", "return", "next"], ["yield", "list"], "yield hands back a value and pauses; list() collects them.", expect="[0, 2, 4]", topic="yield")),
    # ---- Lesson 3: Decorators
    q(3, output('''
        def twice(func):
            def wrapper():
                func()
                func()
            return wrapper
        @twice
        def hi():
            print("hi")
        hi()
    ''', ["hi\nhi", "hi", "Nothing"], 0, "The wrapper calls the original twice.",
        whys={1: "func() is called two times.", 2: "hi() calls the wrapper."}, topic="The @ syntax")),
    q(3, output('''
        import functools
        def log(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                return func(*args, **kwargs)
            return wrapper
        @log
        def area(w, h):
            return w * h
        print(area.__name__, area(2, h=5))
    ''', ["area 10", "wrapper 10", "area None"], 0, "wraps keeps the name; the wrapper passes the arguments on and returns the result.",
        whys={1: "functools.wraps copies the name.", 2: "The wrapper returns the result."}, topic="*args, **kwargs and functools.wraps")),
    q(3, choice("Which decorator needs three layers of functions?", ["@repeat(3)", "@log", "@functools.wraps", "@property"], 0,
        "A decorator with arguments: factory → decorator → wrapper.", whys={1: "A simple decorator has two layers.", 2: "That's used inside a wrapper.", 3: "Built in; you don't write its layers."}, topic="Decorators with arguments")),
    q(3, match([["f = deco(f)", "Applying a decorator by hand"], ["@deco", "Applying it with the @ syntax"], ["def wrapper(*args, **kwargs)", "Accepting any arguments"], ["say = hello", "Storing a function in a variable"]],
        prompt="Match each line to what it does.", topic="Functions are objects")),
    # ---- Lesson 4: Closures
    q(4, output('''
        def make_adder(n):
            def add(x):
                return x + n
            return add
        add2 = make_adder(2)
        add9 = make_adder(9)
        print(add2(1), add9(1))
    ''', ["3 10", "3 3", "10 10"], 0, "Each closure remembers its own n.",
        whys={1: "add9 has n = 9.", 2: "add2 has n = 2."}, topic="Function factories")),
    q(4, error('''
        def make_counter():
            total = 0
            def add():
                total += 1
                return total
            return add
        make_counter()()
    ''', 3, "total is assigned inside add, so it's local there; nonlocal is missing.", raises="UnboundLocalError", topic="nonlocal")),
    q(4, choice("What is a closure?", ["An inner function that remembers variables from the function that made it", "A function that closes files", "A class with no methods", "A loop that ends early"], 0,
        "It keeps the enclosing variables alive.", whys={1: "That's a context manager.", 2: "Unrelated.", 3: "Unrelated."}, topic="What a closure is")),
    q(4, output('''
        def make_counter():
            n = 0
            def count():
                nonlocal n
                n += 1
                return n
            return count
        a = make_counter()
        b = make_counter()
        a()
        print(a(), b())
    ''', ["2 1", "2 2", "1 1"], 0, "a and b each have their own n.",
        whys={1: "b has its own, fresh n.", 2: "a was called before the print."}, topic="Closures versus classes")),
    # ---- Lesson 5: Context managers
    q(5, output('''
        class Box:
            def __enter__(self):
                print("open")
                return "item"
            def __exit__(self, exc_type, exc, tb):
                print("close")
        with Box() as thing:
            print(thing)
    ''', ["open\nitem\nclose", "item\nopen\nclose", "open\nclose\nitem"], 0, "__enter__, then the block, then __exit__.",
        whys={1: "__enter__ runs first.", 2: "__exit__ runs after the block."}, topic="Writing a context manager class")),
    q(5, output('''
        from contextlib import contextmanager
        @contextmanager
        def tag(name):
            print(f"<{name}>")
            try:
                yield
            finally:
                print(f"</{name}>")
        try:
            with tag("p"):
                raise ValueError("x")
        except ValueError:
            print("caught")
    ''', ["<p>\n</p>\ncaught", "<p>\ncaught", "<p>\ncaught\n</p>"], 0, "finally runs the clean-up before the error reaches the except.",
        whys={1: "The finally block still runs.", 2: "Clean-up happens as the with block ends."}, topic="contextlib.contextmanager")),
    q(5, choice("What does returning True from `__exit__` do?", ["Swallows the exception from the block", "Re-raises the exception", "Runs the block again", "Closes the file twice"], 0,
        "Only do it for errors you truly handle.", whys={1: "Returning False or None lets it carry on.", 2: "with never repeats.", 3: "Unrelated."}, topic="Handling exceptions in __exit__")),
    q(5, choice("Why is `with open(...) as f:` better than calling `f.close()` yourself?", ["The file is closed even if an error happens", "It reads files faster", "It stops other programs reading the file", "It makes the file read-only"], 0,
        "Clean-up always runs.", whys={1: "Speed is the same.", 2: "Unrelated.", 3: "The mode decides that."}, topic="What with does for you")),
    # ---- Lesson 6: Regular expressions
    q(6, output(r'''
        import re
        print(re.findall(r"\d+", "Rooms 12, 7 and 104"))
    ''', ["['12', '7', '104']", "[12, 7, 104]", "['1', '2', '7', '1', '0', '4']"], 0, "findall returns each run of digits as a string.",
        whys={1: "findall returns strings.", 2: "+ takes as many digits as it can."}, topic="re.search and re.findall")),
    q(6, output(r'''
        import re
        m = re.search(r"(\d{2}):(\d{2})", "Meet at 09:45 today")
        print(m.group(2), m.group())
    ''', ["45 09:45", "09 09:45", "45 45"], 0, "Group 2 is the minutes; group() is the whole match.",
        whys={1: "Group 1 is the hours.", 2: "group() with no number is the whole match."}, topic="Groups")),
    q(6, output(r'''
        import re
        print(re.sub(r"\s+", "-", "big   red  bus"))
    ''', ["big-red-bus", "big---red--bus", "big red bus"], 0, "Each run of spaces becomes one dash.",
        whys={1: "\\s+ matches the whole run at once.", 2: "sub replaces the spaces."}, topic="re.sub and re.split")),
    q(6, choice("Which pattern matches exactly a capital letter followed by three digits, like `B123`?", ["[A-Z]\\d{3}", "[a-z]\\d+", "\\w{4}", "[A-Z]\\d*"], 0,
        "[A-Z] is one capital; \\d{3} is exactly three digits.", whys={1: "That's a lower-case letter.", 2: "\\w matches letters and digits in any order.", 3: "* allows any number of digits."}, topic="Character classes and quantifiers")),
    q(6, choice("Why use `re.fullmatch` rather than `re.search` to check a postcode?", ["fullmatch needs the whole text to fit the pattern", "fullmatch is faster", "search can't use groups", "search only finds digits"], 0,
        "search would accept extra text around a match.", whys={1: "Speed isn't the reason.", 2: "It can.", 3: "It finds any pattern."}, topic="What a regex is")),
    # ---- Lesson 7: Type hints
    q(7, output('''
        def double(n: int) -> int:
            return n * 2
        print(double("ab"))
    ''', ["abab", "TypeError", "4"], 0, "Hints aren't checked when the program runs.",
        whys={1: "Nothing enforces the hint.", 2: "The argument is the string \"ab\"."}, topic="What hints do and don't do")),
    q(7, choice("Which hint means \"a list of (name, score) pairs\"?", ["list[tuple[str, int]]", "dict[str, int]", "tuple[list[str], int]", "list[str, int]"], 0,
        "A list whose items are tuples of a str and an int.", whys={1: "That's a dictionary.", 2: "That's one pair of a list and an int.", 3: "list takes one type."}, topic="Hints for collections")),
    q(7, choice("What does `-> str | None` say about a function?", ["It returns a string, or None", "It takes a string or None", "It never returns anything", "It raises an error for None"], 0,
        "| means either.", whys={1: "-> is about the return value.", 2: "It can return a string.", 3: "Hints don't raise anything."}, topic="Optional and union types")),
    q(7, error('''
        def greet(name = "Ana": str) -> str:
            return "Hi " + name
        print(greet())
    ''', 0, "The hint comes before the default: name: str = \"Ana\".", raises="SyntaxError", topic="Annotating variables and functions")),
    # ---- Lesson 8: Dataclasses
    q(8, output('''
        from dataclasses import dataclass
        @dataclass
        class Card:
            suit: str
            value: int = 1
        print(Card("hearts"), Card("spades", 5) == Card("spades", 5))
    ''', ["Card(suit='hearts', value=1) True", "Card(suit='hearts', value=1) False", "<Card object> True"], 0, "Dataclasses print their fields and compare by value.",
        whys={1: "== compares the fields.", 2: "__repr__ is written for you."}, topic="Automatic methods")),
    q(8, output('''
        from dataclasses import dataclass, field
        @dataclass
        class Team:
            players: list[str] = field(default_factory=list)
        a = Team()
        b = Team()
        a.players.append("Ana")
        print(a.players, b.players)
    ''', ["['Ana'] []", "['Ana'] ['Ana']", "[] []"], 0, "default_factory makes a new list for each team.",
        whys={1: "The lists aren't shared.", 2: "a's list got Ana."}, topic="field(default_factory=...)")),
    q(8, choice("What does `@dataclass(frozen=True)` do?", ["Stops the fields being changed after creation", "Makes the class load faster", "Sorts the objects", "Saves the object to a file"], 0,
        "Changing a field raises FrozenInstanceError.", whys={1: "Unrelated.", 2: "That's order=True.", 3: "Unrelated."}, topic="Frozen and ordered dataclasses")),
    q(8, choice("In a dataclass, which line makes a field?", ["name: str = \"\"", "name = \"\"", "self.name = \"\"", "def name(self): ..."], 0,
        "Only annotated class variables become fields.", whys={1: "Without a hint it's an ordinary class attribute.", 2: "That belongs in a method.", 3: "That's a method."}, topic="@dataclass")),
    # ---- Lesson 9: Functional programming
    q(9, output('''
        nums = [1, 2, 3, 4, 5]
        print(list(map(lambda n: n * 2, filter(lambda n: n > 2, nums))))
    ''', ["[6, 8, 10]", "[2, 4, 6, 8, 10]", "[3, 4, 5]"], 0, "filter keeps 3, 4 and 5; map doubles them.",
        whys={1: "Only numbers above 2 are kept.", 2: "map doubles the kept numbers."}, topic="map and filter")),
    q(9, output('''
        from functools import reduce
        print(reduce(lambda a, b: a + b, ["x", "y", "z"], ">"))
    ''', [">xyz", "xyz", "xyz>"], 0, "reduce starts from \">\" and adds each letter.",
        whys={1: "The start value comes first.", 2: "The start value is at the front."}, topic="functools.reduce")),
    q(9, choice("Which function is pure?", ["def total(prices): return sum(prices)", "def add(x): items.append(x)", "def show(x): print(x)", "def now(): return time.time()"], 0,
        "It depends only on its argument and changes nothing.", whys={1: "It changes an outside list.", 2: "Printing is a side effect.", 3: "Its answer changes over time."}, topic="Pure functions")),
    q(9, output('''
        def apply(f, items):
            return [f(x) for x in items]
        print(apply(len, ["hi", "hello"]), apply(lambda s: s[0], ["hi", "hello"]))
    ''', ["[2, 5] ['h', 'h']", "[2, 5] ['hi', 'hello']", "['hi', 'hello'] [2, 5]"], 0, "apply calls whatever function it is given on each item.",
        whys={1: "s[0] is the first letter.", 2: "len comes first."}, topic="Functions that take functions")),
    q(9, choice("What does `lambda x, y: x * y` create?", ["A function that returns x * y", "A list of products", "A variable called lambda", "A generator"], 0,
        "lambda makes a small unnamed function.", whys={1: "It makes a function.", 2: "lambda is a keyword.", 3: "Generators use yield."}, topic="lambda")),
]

TESTRULES = ["Use only what Modules 1 to 14 taught: everything up to object-oriented programming, plus iterators, generators, decorators, closures, context managers, regular expressions, type hints, dataclasses and functional tools.",
             "Use the class, function and file names given: the tests call them directly.",
             "Spelling, spaces and capital letters in the output must match exactly."]

SALES_DATA = 'LINES = ["2026-03-01 | Ana | tea x2 @ 1.50", "2026-03-01 | Bo | cake x1 @ 2.75", "bad line",\n         "2026-03-02 | Ana | soup x3 @ 3.20", "2026-03-03 | Dee | cake x0 @ 2.75", "2026-03-02 | Cy | tea x5 @ 1.50"]\n'

T1 = r'''import re
from dataclasses import dataclass
from functools import reduce

LINES = ["2026-03-01 | Ana | tea x2 @ 1.50", "2026-03-01 | Bo | cake x1 @ 2.75", "bad line",
         "2026-03-02 | Ana | soup x3 @ 3.20", "2026-03-03 | Dee | cake x0 @ 2.75", "2026-03-02 | Cy | tea x5 @ 1.50"]

PATTERN = r"(?P<date>\d{4}-\d{2}-\d{2}) \| (?P<customer>\w+) \| (?P<item>\w+) x(?P<qty>[1-9]\d*) @ (?P<price>\d+\.\d{2})"


@dataclass(frozen=True)
class Sale:
    date: str
    customer: str
    item: str
    qty: int
    price: float

    def total(self) -> float:
        return round(self.qty * self.price, 2)


def parse(line: str) -> Sale | None:
    m = re.fullmatch(PATTERN, line)
    if m is None:
        return None
    return Sale(m["date"], m["customer"], m["item"], int(m["qty"]), float(m["price"]))


def read_sales(lines):
    for line in lines:
        sale = parse(line)
        if sale is None:
            print("Skipped:", line)
        else:
            yield sale


def totals_by(key, sales: list[Sale]) -> dict[str, float]:
    result: dict[str, float] = {}
    for sale in sales:
        result[key(sale)] = round(result.get(key(sale), 0) + sale.total(), 2)
    return result


sales = list(read_sales(LINES))
revenue = reduce(lambda acc, s: acc + s.total(), sales, 0)
print("Sales:", len(sales))
print(f"Revenue: £{revenue:.2f}")
print("By item:")
for item, amount in sorted(totals_by(lambda s: s.item, sales).items(), key=lambda pair: -pair[1]):
    print(f"  {item}: £{amount:.2f}")
print("By day:")
for day, amount in sorted(totals_by(lambda s: s.date, sales).items()):
    print(f"  {day}: £{amount:.2f}")
customers = totals_by(lambda s: s.customer, sales)
best = max(customers, key=customers.get)
print(f"Best customer: {best} (£{customers[best]:.2f})")'''
T2 = r'''import functools
from contextlib import contextmanager

LOG = []


def logged(func):
    @functools.wraps(func)
    def wrapper(*args):
        call = f"{func.__name__}({', '.join(map(str, args))})"
        try:
            result = func(*args)
        except ValueError as e:
            LOG.append(f"{call} failed: {e}")
            raise
        LOG.append(f"{call} = {result}")
        return result
    return wrapper


@contextmanager
def section(title):
    start = len(LOG)
    print(f"== {title} ==")
    try:
        yield
    finally:
        print(f"== end of {title}: {len(LOG) - start} logged ==")


@logged
def divide(a, b):
    if b == 0:
        raise ValueError("cannot divide by zero")
    return round(a / b, 2)


@logged
def power(base, exp):
    return base ** exp


with section("Maths"):
    print(divide(10, 4))
    print(power(2, 5))
with section("Errors"):
    try:
        divide(1, 0)
    except ValueError as e:
        print("Caught:", e)
print("Log:")
for line in LOG:
    print(" ", line)
print("Names kept:", divide.__name__, power.__name__)'''
T3_FIXED = r'''class Countdown:
    """Counts down from start to 1, and can be looped over again."""

    def __init__(self, start):
        self.start = start

    def __iter__(self):
        self.current = self.start
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


def chunks(items, size):
    """Yield the items in lists of at most size."""
    for i in range(0, len(items), size):
        yield items[i:i + size]


def make_counter():
    """Return a function that counts how often it is called."""
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count
    return counter


c = Countdown(3)
print(list(c), list(c))
for chunk in chunks([1, 2, 3, 4, 5, 6, 7], 3):
    print(chunk)
tick = make_counter()
tick()
tick()
print("Ticks:", tick())
print("New counter:", make_counter()())'''

T3_BROKEN = (T3_FIXED.replace("        self.current = self.start\n        return self\n", "        self.current = self.start\n")
             .replace("        yield items[i:i + size]", "        return items[i:i + size]")
             .replace("        nonlocal count\n", ""))
assert "return self\n" not in T3_BROKEN and "yield" not in T3_BROKEN and "nonlocal" not in T3_BROKEN

ISGEN = "__import__('inspect').isgeneratorfunction"

TEST = [
    task("advanced", "Sales data analysis", "Each line of LINES records a sale as `DATE | CUSTOMER | ITEM xQTY @ PRICE`. Write a frozen dataclass `Sale(date: str, customer: str, item: str, qty: int, price: float)` with `total()` (rounded to 2 places), and `parse(line: str) -> Sale | None` which uses `re.fullmatch` with a pattern of named groups (the quantity must be 1 or more and the price must have two decimal places). Write a generator `read_sales(lines)` that yields a Sale for each good line and prints `Skipped: LINE` for the others. Then report the number of sales, the revenue (with `functools.reduce`), the revenue by item (highest first), by day (in date order) and the best customer:\n\n```\nSkipped: bad line\nSkipped: 2026-03-03 | Dee | cake x0 @ 2.75\nSales: 4\nRevenue: £22.85\nBy item:\n  tea: £10.50\n  soup: £9.60\n  cake: £2.75\nBy day:\n  2026-03-01: £5.75\n  2026-03-02: £17.10\nBest customer: Ana (£12.60)\n```",
         requirements=["Sale is a frozen dataclass; read_sales is a generator function.", "Define Sale, parse and read_sales."], constraints=TESTRULES,
         starter="import re\nfrom dataclasses import dataclass\nfrom functools import reduce\n\n" + SALES_DATA, solution=T1,
         out="Skipped: bad line\nSkipped: 2026-03-03 | Dee | cake x0 @ 2.75\nSales: 4\nRevenue: £22.85\nBy item:\n  tea: £10.50\n  soup: £9.60\n  cake: £2.75\nBy day:\n  2026-03-01: £5.75\n  2026-03-02: £17.10\nBest customer: Ana (£12.60)",
         tests=[T("parse", "[repr(parse('2026-01-05 | Zed | pie x12 @ 0.99')), parse('2026-01-05 | Zed | pie x2 @ 1.5'), parse('2026-01-05 | Zed | pie x-1 @ 1.50'), parse('x')]",
                  ["Sale(date='2026-01-05', customer='Zed', item='pie', qty=12, price=0.99)", None, None, None], hidden=True),
                T("sale", "[Sale('d', 'c', 'i', 3, 1.1).total(), _raises(setattr, Sale('d', 'c', 'i', 1, 1.0), 'qty', 5)]", [3.3, "FrozenInstanceError"], hidden=True),
                T("generator", f"[{ISGEN}(read_sales), output_of(lambda: print([s.item for s in read_sales(['nope', '2026-01-01 | A | x x1 @ 1.00'])]))]", [True, "Skipped: nope\n['x']"], hidden=True),
                T("tools", "_calls('reduce') >= 1 and _calls('fullmatch') >= 1", True, hidden=True)],
         hints=["(?P<qty>[1-9]\\d*) matches a quantity of 1 or more.", "A helper that totals sales by any key function saves writing three loops."]),
    task("advanced", "Logged calculations", "Write a decorator `logged` (using `functools.wraps`) that adds a line to the list LOG for each call: `NAME(ARGS) = RESULT`, or `NAME(ARGS) failed: MESSAGE` when the function raises ValueError (then re-raise it). ARGS are the arguments joined with `, `. Write a generator-based context manager `section(title)` that prints `== TITLE ==` and, in a finally, `== end of TITLE: N logged ==` where N is how many lines were logged inside the block. Decorate `divide(a, b)` (raising `ValueError(\"cannot divide by zero\")`, otherwise rounding to 2 places) and `power(base, exp)`, then run:\n\n```\n== Maths ==\n2.5\n32\n== end of Maths: 2 logged ==\n== Errors ==\nCaught: cannot divide by zero\n== end of Errors: 1 logged ==\nLog:\n  divide(10, 4) = 2.5\n  power(2, 5) = 32\n  divide(1, 0) failed: cannot divide by zero\nNames kept: divide power\n```",
         requirements=["Use @contextmanager with try/finally.", "Define logged, section, divide and power."], constraints=TESTRULES,
         starter="import functools\nfrom contextlib import contextmanager\n\nLOG = []\n", solution=T2,
         out="== Maths ==\n2.5\n32\n== end of Maths: 2 logged ==\n== Errors ==\nCaught: cannot divide by zero\n== end of Errors: 1 logged ==\nLog:\n  divide(10, 4) = 2.5\n  power(2, 5) = 32\n  divide(1, 0) failed: cannot divide by zero\nNames kept: divide power",
         tests=[T("decorator", "(LOG.clear(), logged(lambda a, b, c: a + b + c)(1, 2, 3), list(LOG))[1:]", [6, ["<lambda>(1, 2, 3) = 6"]], hidden=True),
                T("error logged", "(LOG.clear(), _raises(divide, 5, 0), list(LOG))[1:]", ["ValueError", ["divide(5, 0) failed: cannot divide by zero"]], hidden=True),
                T("section after error", "(lambda cm: (output_of(cm.__enter__), LOG.append('x'), output_of(lambda: print(cm.__exit__(KeyError, KeyError('k'), None))))[::2])(section('T'))", ["== T ==", "== end of T: 1 logged ==\nFalse"], hidden=True),
                T("wraps", "[divide.__name__, power(3, 2)]", ["divide", 9], hidden=True)],
         hints=["Build the call text first: f\"{func.__name__}({', '.join(map(str, args))})\".", "Count LOG before the yield and again in the finally."]),
    task("advanced", "Repair the iteration tools", "This program has an iterator class `Countdown`, a generator `chunks` and a closure `make_counter`. It has three bugs: `__iter__` doesn't return the iterator, `chunks` returns the first chunk instead of yielding every chunk, and the counter can't change its count. Fix it so it prints:\n\n```\n[3, 2, 1] [3, 2, 1]\n[1, 2, 3]\n[4, 5, 6]\n[7]\nTicks: 3\nNew counter: 1\n```",
         requirements=["Fix every bug; keep the class, the generator and the closure."], constraints=TESTRULES,
         starter=T3_BROKEN + "\n", solution=T3_FIXED,
         out="[3, 2, 1] [3, 2, 1]\n[1, 2, 3]\n[4, 5, 6]\n[7]\nTicks: 3\nNew counter: 1",
         tests=[T("countdown", "[list(Countdown(2)), list(Countdown(0)), sum(Countdown(4))]", [[2, 1], [], 10], hidden=True),
                T("chunks", f"[{ISGEN}(chunks), list(chunks('abcde', 2)), list(chunks([], 3))]", [True, ["ab", "cd", "e"], []], hidden=True),
                T("counter", "(lambda a, b: [a(), a(), b()])(make_counter(), make_counter())", [1, 2, 1], hidden=True)],
         hints=["Run it and read each error: a TypeError about iter() points at __iter__.", "Use yield inside the loop, and nonlocal count in the inner function."]),
]

BANK = r'''"""bank.py: a small banking application built from Module 14's advanced Python tools."""
import functools
import json
import re
from contextlib import contextmanager
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Callable, Iterator

DATA_FILE = "bank.json"
ID_PATTERN = r"ACC-\d{4}"
AMOUNT_PATTERN = r"\d+(\.\d{1,2})?"
HELP = "Commands: open NAME AMOUNT, deposit ID AMOUNT, withdraw ID AMOUNT, transfer FROM TO AMOUNT, statement ID, accounts, audit, save, help, quit"
USAGE = {"open": "open NAME AMOUNT", "deposit": "deposit ID AMOUNT", "withdraw": "withdraw ID AMOUNT",
         "transfer": "transfer FROM TO AMOUNT", "statement": "statement ID"}


@dataclass
class Transaction:
    """One change to an account: what happened, the amount and the balance after it."""
    kind: str
    amount: float
    balance: float

    def __str__(self) -> str:
        sign = "-" if self.kind in ("withdraw", "transfer out") else "+"
        return f"{self.kind}: {sign}{self.amount:.2f} -> {self.balance:.2f}"


@dataclass
class Account:
    """A bank account with its owner, balance and history of transactions."""
    account_id: str
    owner: str
    balance: float = 0.0
    history: list[Transaction] = field(default_factory=list)

    def record(self, kind: str, amount: float) -> None:
        """Add a transaction to the history using the current balance."""
        self.history.append(Transaction(kind, amount, round(self.balance, 2)))

    def deposit(self, amount: float, kind: str = "deposit") -> None:
        """Add money to the account."""
        if amount <= 0:
            raise ValueError("amount must be more than £0")
        self.balance = round(self.balance + amount, 2)
        self.record(kind, amount)

    def withdraw(self, amount: float, kind: str = "withdraw") -> None:
        """Take money out, refusing to go below zero."""
        if amount <= 0:
            raise ValueError("amount must be more than £0")
        if amount > self.balance:
            raise ValueError(f"insufficient funds in {self.account_id} (balance £{self.balance:.2f})")
        self.balance = round(self.balance - amount, 2)
        self.record(kind, amount)

    def statement(self) -> Iterator[str]:
        """Yield the statement one line at a time."""
        yield f"Statement for {self.account_id} ({self.owner})"
        for t in self.history:
            yield f"  {t}"
        yield f"  Balance: £{self.balance:.2f}"

    @classmethod
    def from_dict(cls, data: dict) -> "Account":
        """Rebuild an account, and its Transaction objects, from saved data."""
        history = [Transaction(**t) for t in data["history"]]
        return cls(data["account_id"], data["owner"], data["balance"], history)


def make_id_maker(start: int) -> Callable[[], str]:
    """Return a function that gives the next account ID each time it is called."""
    number = start

    def next_id() -> str:
        nonlocal number
        number += 1
        return f"ACC-{number}"
    return next_id


def audited(func: Callable) -> Callable:
    """Decorator: record every call of a Bank method in the bank's audit log."""
    @functools.wraps(func)
    def wrapper(self: "Bank", *args):
        call = f"{func.__name__}({', '.join(repr(a) for a in args)})"
        try:
            result = func(self, *args)
        except ValueError as e:
            self.audit.append(f"{call} failed: {e}")
            raise
        self.audit.append(f"{call} ok")
        return result
    return wrapper


@contextmanager
def transaction(bank: "Bank") -> Iterator[None]:
    """Context manager: if the block raises ValueError, undo every change it made."""
    saved = {a.account_id: (a.balance, len(a.history)) for a in bank.accounts.values()}
    try:
        yield
    except ValueError:
        for account_id, (balance, length) in saved.items():
            account = bank.accounts[account_id]
            account.balance = balance
            del account.history[length:]
        raise


class Bank:
    """All the accounts, with audited operations and saving and loading."""

    def __init__(self) -> None:
        self.accounts: dict[str, Account] = {}
        self.audit: list[str] = []
        self.next_id = make_id_maker(1000)

    def get(self, account_id: str) -> Account:
        """Return the account with this ID, or raise ValueError."""
        if account_id not in self.accounts:
            raise ValueError(f"no account {account_id}")
        return self.accounts[account_id]

    @audited
    def open_account(self, owner: str, amount: float) -> Account:
        """Open an account with a starting amount (which may be 0)."""
        account = Account(self.next_id(), owner, amount)
        account.record("open", amount)
        self.accounts[account.account_id] = account
        return account

    @audited
    def deposit(self, account_id: str, amount: float) -> Account:
        """Pay money into an account."""
        account = self.get(account_id)
        account.deposit(amount)
        return account

    @audited
    def withdraw(self, account_id: str, amount: float) -> Account:
        """Take money out of an account."""
        account = self.get(account_id)
        account.withdraw(amount)
        return account

    @audited
    def transfer(self, from_id: str, to_id: str, amount: float) -> None:
        """Move money between accounts: all of it happens, or none of it."""
        with transaction(self):
            self.get(from_id).withdraw(amount, "transfer out")
            # The money has left; if the other account is missing, the rollback returns it
            self.get(to_id).deposit(amount, "transfer in")

    def total(self) -> float:
        """The money held in every account."""
        return round(sum(map(lambda a: a.balance, self.accounts.values())), 2)

    def save(self, filename: str) -> None:
        """Write every account to a JSON file."""
        data = [asdict(a) for a in self.accounts.values()]
        Path(filename).write_text(json.dumps(data, indent=2), encoding="utf-8")

    def load(self, filename: str) -> bool:
        """Read the accounts back; return False if there is no file yet."""
        path = Path(filename)
        if not path.exists():
            return False
        for data in json.loads(path.read_text(encoding="utf-8")):
            account = Account.from_dict(data)
            self.accounts[account.account_id] = account
        # Carry on numbering after the highest ID that was saved
        highest = max((int(i[4:]) for i in self.accounts), default=1000)
        self.next_id = make_id_maker(highest)
        return True


def parse_amount(text: str) -> float | None:
    """Return the amount as a float, or None if it isn't like 25 or 25.50."""
    if re.fullmatch(AMOUNT_PATTERN, text):
        return float(text)
    return None


def plural(n: int, word: str) -> str:
    """'1 account', '2 accounts'."""
    return f"{n} {word}" + ("" if n == 1 else "s")


def run_command(bank: Bank, words: list[str]) -> list[str]:
    """Carry out one command and return the lines to print."""
    command, args = words[0].lower(), words[1:]
    if command == "help":
        return [HELP]
    if command == "accounts":
        if not bank.accounts:
            return ["No accounts yet"]
        lines = [f"{a.account_id}: {a.owner} £{a.balance:.2f}" for a in sorted(bank.accounts.values(), key=lambda a: a.account_id)]
        return lines + [f"Total held: £{bank.total():.2f}"]
    if command == "audit":
        return bank.audit[:] or ["Nothing audited yet"]
    if command == "save":
        bank.save(DATA_FILE)
        return [f"Saved {plural(len(bank.accounts), 'account')} to {DATA_FILE}"]
    if command not in USAGE:
        return ["Unknown command (type help)"]
    needed = len(USAGE[command].split()) - 1
    if len(args) != needed:
        return ["Usage: " + USAGE[command]]
    if command == "open":
        amount = parse_amount(args[1])
        if amount is None:
            return [f"Invalid amount: {args[1]}"]
        account = bank.open_account(args[0], amount)
        return [f"Opened {account.account_id} for {account.owner} with £{amount:.2f}"]
    # Every other command starts with account IDs and may end with an amount
    ids = [a.upper() for a in args[:2 if command == "transfer" else 1]]
    for account_id in ids:
        if not re.fullmatch(ID_PATTERN, account_id):
            return [f"Invalid account ID: {account_id}"]
    try:
        if command == "statement":
            return list(bank.get(ids[0]).statement())
        amount = parse_amount(args[-1])
        if amount is None:
            return [f"Invalid amount: {args[-1]}"]
        if command == "deposit":
            account = bank.deposit(ids[0], amount)
            return [f"Deposited £{amount:.2f} into {account.account_id}. Balance: £{account.balance:.2f}"]
        if command == "withdraw":
            account = bank.withdraw(ids[0], amount)
            return [f"Withdrew £{amount:.2f} from {account.account_id}. Balance: £{account.balance:.2f}"]
        bank.transfer(ids[0], ids[1], amount)
        return [f"Transferred £{amount:.2f} from {ids[0]} to {ids[1]}"]
    except ValueError as e:
        return [f"Error: {e}"]


def main() -> None:
    """Load the bank if it was saved before, then run commands until quit."""
    bank = Bank()
    print("=== BANK ===")
    if bank.load(DATA_FILE):
        print(f"Loaded {plural(len(bank.accounts), 'account')}")
    else:
        print("Starting a new bank")
    print(HELP)
    while True:
        words = input("> ").split()
        if not words:
            continue
        if words[0].lower() == "quit":
            print("Goodbye!")
            break
        for line in run_command(bank, words):
            print(line)


if __name__ == "__main__":
    main()'''

HELP = "Commands: open NAME AMOUNT, deposit ID AMOUNT, withdraw ID AMOUNT, transfer FROM TO AMOUNT, statement ID, accounts, audit, save, help, quit"
HEAD = ["=== BANK ===", "Starting a new bank", HELP]
RESET = "(__import__('os').remove('bank.json') if __import__('os').path.exists('bank.json') else None)"

SESSION = "accounts\nopen Ana 50\nopen Bo 0\nopen Cy 12.345\ndeposit ACC-1001 20\ndeposit acc-1002 15.50\nwithdraw ACC-1002 40\nwithdraw ACC-1001 0\ndeposit ACC-9 5\ndeposit ACC-1003 5\ntransfer ACC-1001 ACC-1002 30\ntransfer ACC-1001 ACC-1009 10\ntransfer ACC-1001 ACC-1002 500\nstatement ACC-1001\nstatement acc-1002\naccounts\naudit\nsave\nwithdraw ACC-1001\nfly\nquit\n"


def lines_after(session, start=3):
    """Test expression: delete the saved bank, run a session and return its lines from `start`."""
    return f"({RESET}, run_program({session!r}))[1].split(chr(10))[{start}:]"


PROJECT = project(
    "Banking application",
    "Build a banking application that opens accounts, takes deposits and withdrawals, moves money between accounts, prints statements and keeps an audit log, saving everything to a JSON file. It brings Module 14 together: dataclasses with type hints, a decorator, a closure, a context manager that rolls back failed transfers, a generator, regular expressions and functional tools.",
    objectives=[
        "Model data with dataclasses and type hints.",
        "Add behaviour to methods with a decorator, and make IDs with a closure.",
        "Make a transfer all-or-nothing with a context manager.",
        "Validate input with regular expressions and save data as JSON.",
    ],
    requirements=[
        "Starts with a docstring and has at least three comments; every class and function has a docstring and type hints.",
        "Imports `functools`, `json`, `re`, `contextmanager`, `asdict`, `dataclass`, `field` and `Path`. Constants: `DATA_FILE = \"bank.json\"`, `ID_PATTERN = r\"ACC-\\d{4}\"`, `AMOUNT_PATTERN = r\"\\d+(\\.\\d{1,2})?\"` and `HELP`, the help line shown below.",
        "`Transaction(kind, amount, balance)` is a dataclass whose `__str__` gives `KIND: +AMOUNT -> BALANCE` (a `-` sign for `withdraw` and `transfer out`), with 2 decimal places.",
        "`Account(account_id, owner, balance=0.0, history=[])` is a dataclass (history uses `field(default_factory=list)`) with `record(kind, amount)` (adds a Transaction with the current balance), `deposit(amount, kind=\"deposit\")` and `withdraw(amount, kind=\"withdraw\")`, which raise ValueError `amount must be more than £0` or `insufficient funds in ID (balance £B)`. `statement()` is a **generator** yielding `Statement for ID (OWNER)`, each transaction indented by two spaces, then `  Balance: £B`. The class method `from_dict(data)` rebuilds an account and its Transaction objects.",
        "`make_id_maker(start)` returns a closure giving `ACC-` and the next number each call (start 1000 gives ACC-1001 first).",
        "`audited` is a decorator (with functools.wraps) for Bank methods that appends `NAME('ARG', 1.0) ok` or `NAME(...) failed: MESSAGE` (the arguments shown with repr) to `bank.audit`, re-raising the ValueError.",
        "`transaction(bank)` is a generator-based context manager that saves every account's balance and history length and, if the block raises ValueError, restores them and re-raises.",
        "`Bank()` has `accounts` (a dictionary by ID), `audit` (a list) and `next_id` (from make_id_maker(1000)). `get(id)` raises ValueError `no account ID`. The audited methods `open_account(owner, amount)` (records `open`), `deposit(id, amount)`, `withdraw(id, amount)` and `transfer(from_id, to_id, amount)` (inside `transaction`: withdraw as `transfer out`, then deposit as `transfer in`). `total()` uses map; `save(filename)` writes the list of `asdict` accounts with indent=2; `load(filename)` rebuilds them, sets next_id after the highest saved ID and returns True, or returns False without a file.",
        "`parse_amount(text)` returns a float if the text fully matches AMOUNT_PATTERN, otherwise None.",
        "`main()` prints `=== BANK ===`, `Loaded N accounts` (`1 account`) or `Starting a new bank`, then the help line, and reads commands after `> ` until `quit` (`Goodbye!`); blank lines are ignored and command words are not case-sensitive. IDs are changed to capitals and must fully match ID_PATTERN (`Invalid account ID: X`); bad amounts print `Invalid amount: X`; ValueErrors print `Error: MESSAGE`; wrong argument counts print `Usage: ` and the command's pattern; anything else prints `Unknown command (type help)`.",
        "Messages: `Opened ID for NAME with £A`, `Deposited £A into ID. Balance: £B`, `Withdrew £A from ID. Balance: £B`, `Transferred £A from ID to ID`, the statement lines, `accounts` (`ID: NAME £B` sorted by ID then `Total held: £T`, or `No accounts yet`), `audit` (the log, or `Nothing audited yet`) and `save` (`Saved N accounts to bank.json`). The menu starts only through `if __name__ == \"__main__\": main()`.",
    ],
    features=[
        "Open accounts with automatic IDs and starting amounts.",
        "Deposits, withdrawals and transfers with clear error messages.",
        "Transfers that roll back completely if any part fails.",
        "Statements, an audit log, and saving to bank.json.",
    ],
    steps=[
        "Create `bank.py` with the docstring, imports and constants.",
        "Write Transaction and Account and try them in a few lines: deposit, withdraw, print the statement.",
        "Write make_id_maker and check it gives ACC-1001, ACC-1002...",
        "Write the audited decorator and the transaction context manager.",
        "Write the Bank class with save and load, testing a failed transfer to see the rollback.",
        "Write parse_amount and the command loop in main(), then finish with `if __name__ == \"__main__\": main()`.",
        "Delete bank.json, run the sample session and compare every line.",
    ],
    expected=D('''
        === BANK ===
        Starting a new bank
        Commands: open NAME AMOUNT, deposit ID AMOUNT, withdraw ID AMOUNT, transfer FROM TO AMOUNT, statement ID, accounts, audit, save, help, quit
        > accounts
        No accounts yet
        > open Ana 50
        Opened ACC-1001 for Ana with £50.00
        > open Bo 0
        Opened ACC-1002 for Bo with £0.00
        > open Cy 12.345
        Invalid amount: 12.345
        > deposit ACC-1001 20
        Deposited £20.00 into ACC-1001. Balance: £70.00
        > deposit acc-1002 15.50
        Deposited £15.50 into ACC-1002. Balance: £15.50
        > withdraw ACC-1002 40
        Error: insufficient funds in ACC-1002 (balance £15.50)
        > withdraw ACC-1001 0
        Error: amount must be more than £0
        > deposit ACC-9 5
        Invalid account ID: ACC-9
        > deposit ACC-1003 5
        Error: no account ACC-1003
        > transfer ACC-1001 ACC-1002 30
        Transferred £30.00 from ACC-1001 to ACC-1002
        > transfer ACC-1001 ACC-1009 10
        Error: no account ACC-1009
        > transfer ACC-1001 ACC-1002 500
        Error: insufficient funds in ACC-1001 (balance £40.00)
        > statement ACC-1001
        Statement for ACC-1001 (Ana)
          open: +50.00 -> 50.00
          deposit: +20.00 -> 70.00
          transfer out: -30.00 -> 40.00
          Balance: £40.00
        > statement acc-1002
        Statement for ACC-1002 (Bo)
          open: +0.00 -> 0.00
          deposit: +15.50 -> 15.50
          transfer in: +30.00 -> 45.50
          Balance: £45.50
        > accounts
        ACC-1001: Ana £40.00
        ACC-1002: Bo £45.50
        Total held: £85.50
        > audit
        open_account('Ana', 50.0) ok
        open_account('Bo', 0.0) ok
        deposit('ACC-1001', 20.0) ok
        deposit('ACC-1002', 15.5) ok
        withdraw('ACC-1002', 40.0) failed: insufficient funds in ACC-1002 (balance £15.50)
        withdraw('ACC-1001', 0.0) failed: amount must be more than £0
        deposit('ACC-1003', 5.0) failed: no account ACC-1003
        transfer('ACC-1001', 'ACC-1002', 30.0) ok
        transfer('ACC-1001', 'ACC-1009', 10.0) failed: no account ACC-1009
        transfer('ACC-1001', 'ACC-1002', 500.0) failed: insufficient funds in ACC-1001 (balance £40.00)
        > save
        Saved 2 accounts to bank.json
        > withdraw ACC-1001
        Usage: withdraw ID AMOUNT
        > fly
        Unknown command (type help)
        > quit
        Goodbye!
    ''').rstrip("\n"),
    testing=[
        "Delete bank.json, run the sample commands and compare every line with the expected output.",
        "Run it again: it should say `Loaded 2 accounts`, keep the balances and statements, and give the next account the ID ACC-1003.",
        "Open bank.json and check every account and transaction is there.",
        "Import your module from another program and use Bank directly: the menu must not start.",
        "Submit: sample tests check the first lines and the line count; hidden tests run other sessions, read bank.json and use your classes and functions directly.",
    ],
    assessment=[
        "Correct output for the sample session (30%).",
        "Correct output for other sessions, including rollbacks and saving and loading (35%).",
        "The dataclasses, decorator, closure, context manager and generator behave as described when used directly (20%).",
        "Docstrings, comments, type hints and the __main__ check (15%).",
        "Pass mark: all tests pass.",
    ],
    constraints=["Use only what Modules 1 to 14 taught.", "Keep the bank's data in Account and Transaction objects."],
    stdin=SESSION,
    starter=r'''"""bank.py: a small banking application built from Module 14's advanced Python tools."""
import functools
import json
import re
from contextlib import contextmanager
from dataclasses import asdict, dataclass, field
from pathlib import Path

DATA_FILE = "bank.json"
ID_PATTERN = r"ACC-\d{4}"
AMOUNT_PATTERN = r"\d+(\.\d{1,2})?"
HELP = "Commands: open NAME AMOUNT, deposit ID AMOUNT, withdraw ID AMOUNT, transfer FROM TO AMOUNT, statement ID, accounts, audit, save, help, quit"


@dataclass
class Transaction:
    """One change to an account: what happened, the amount and the balance after it."""
    # TODO: the fields kind, amount and balance, and __str__


@dataclass
class Account:
    """A bank account with its owner, balance and history of transactions."""
    # TODO: the fields, record, deposit, withdraw, statement (a generator) and from_dict


def make_id_maker(start: int):
    """Return a function that gives the next account ID each time it is called."""
    # TODO: a closure using nonlocal


def audited(func):
    """Decorator: record every call of a Bank method in the bank's audit log."""
    # TODO


@contextmanager
def transaction(bank):
    """Context manager: if the block raises ValueError, undo every change it made."""
    # TODO
    yield


class Bank:
    """All the accounts, with audited operations and saving and loading."""

    def __init__(self) -> None:
        self.accounts: dict = {}
        self.audit: list[str] = []
        self.next_id = make_id_maker(1000)

    # TODO: get, open_account, deposit, withdraw, transfer, total, save and load


def parse_amount(text: str) -> float | None:
    """Return the amount as a float, or None if it isn't like 25 or 25.50."""
    # TODO


def main() -> None:
    """Load the bank if it was saved before, then run commands until quit."""
    bank = Bank()
    print("=== BANK ===")
    # TODO: load DATA_FILE, print the help line and run the command loop


if __name__ == "__main__":
    main()
''',
    solution=BANK,
    tests=[T("quit at once", f"({RESET}, run_program('quit\\n'))[1].split(chr(10))", HEAD + ["> quit", "Goodbye!"], hidden=True),
           T("rollback in a session", lines_after("open Dee 100\ntransfer acc-1001 ACC-1002 60\nstatement ACC-1001\nOPEN Eve 5\ntransfer ACC-1001 ACC-1002 60\naccounts\nquit\n"),
             ["> open Dee 100", "Opened ACC-1001 for Dee with £100.00", "> transfer acc-1001 ACC-1002 60", "Error: no account ACC-1002", "> statement ACC-1001", "Statement for ACC-1001 (Dee)", "  open: +100.00 -> 100.00", "  Balance: £100.00",
              "> OPEN Eve 5", "Opened ACC-1002 for Eve with £5.00", "> transfer ACC-1001 ACC-1002 60", "Transferred £60.00 from ACC-1001 to ACC-1002", "> accounts", "ACC-1001: Dee £40.00", "ACC-1002: Eve £65.00", "Total held: £105.00", "> quit", "Goodbye!"], hidden=True),
           T("errors and usage", lines_after("audit\ndeposit\ntransfer ACC-1001 5\nstatement ACC-1001\nstatement 1001\nopen Al x\nopen Al 1.5.0\nopen Al 2.5\nwithdraw ACC-1001 2.505\nwithdraw ACC-1001 2.50\nhelp\nsave\nquit\n"),
             ["> audit", "Nothing audited yet", "> deposit", "Usage: deposit ID AMOUNT", "> transfer ACC-1001 5", "Usage: transfer FROM TO AMOUNT", "> statement ACC-1001", "Error: no account ACC-1001", "> statement 1001", "Invalid account ID: 1001",
              "> open Al x", "Invalid amount: x", "> open Al 1.5.0", "Invalid amount: 1.5.0", "> open Al 2.5", "Opened ACC-1001 for Al with £2.50", "> withdraw ACC-1001 2.505", "Invalid amount: 2.505",
              "> withdraw ACC-1001 2.50", "Withdrew £2.50 from ACC-1001. Balance: £0.00", "> help", HELP, "> save", "Saved 1 account to bank.json", "> quit", "Goodbye!"], hidden=True),
           T("kept between runs", f"({RESET}, run_program('open Ana 10\\ndeposit ACC-1001 5\\nsave\\nquit\\n'), run_program('open Bo 1\\nstatement ACC-1001\\naudit\\nquit\\n'))[2].split(chr(10))[1:]",
             ["Loaded 1 account", HELP, "> open Bo 1", "Opened ACC-1002 for Bo with £1.00", "> statement ACC-1001", "Statement for ACC-1001 (Ana)", "  open: +10.00 -> 10.00", "  deposit: +5.00 -> 15.00", "  Balance: £15.00",
              "> audit", "open_account('Bo', 1.0) ok", "> quit", "Goodbye!"], hidden=True),
           T("bank.json", f"({RESET}, run_program('open Ana 10\\nwithdraw ACC-1001 4\\nsave\\nquit\\n'), __import__('json').loads(_file('bank.json')))[2]",
             [{"account_id": "ACC-1001", "owner": "Ana", "balance": 6.0, "history": [{"kind": "open", "amount": 10.0, "balance": 10.0}, {"kind": "withdraw", "amount": 4.0, "balance": 6.0}]}], hidden=True),
           T("only saved when asked", f"({RESET}, run_program('open X 1\\nquit\\n'), run_program('quit\\n'))[2].split(chr(10))[1]", "Starting a new bank", hidden=True),
           T("bank in code", "(lambda b: (b.open_account('Zed', 20.0), b.open_account('Yo', 0.0), _raises(b.transfer, 'ACC-1001', 'ACC-1005', 5.0), _raises(b.withdraw, 'ACC-1002', 1.0), b.transfer('ACC-1001', 'ACC-1002', 7.5), [b.accounts['ACC-1001'].balance, b.accounts['ACC-1002'].balance, len(b.accounts['ACC-1001'].history), b.total(), b.audit[2], b.audit[-1], b.deposit.__name__]))(Bank())[5]",
             [12.5, 7.5, 2, 20.0, "transfer('ACC-1001', 'ACC-1005', 5.0) failed: no account ACC-1005", "transfer('ACC-1001', 'ACC-1002', 7.5) ok", "deposit"], hidden=True),
           T("pieces", f"(lambda n: [n(), n(), parse_amount('3'), parse_amount('3.25'), parse_amount('3.256'), parse_amount('-3'), {ISGEN}(Account.statement), str(Transaction('transfer out', 2.5, 7.0)), list(Account('ACC-1234', 'Q').statement())])(make_id_maker(4999))",
             ["ACC-5000", "ACC-5001", 3.0, 3.25, None, None, True, "transfer out: -2.50 -> 7.00", ["Statement for ACC-1234 (Q)", "  Balance: £0.00"]], hidden=True),
           T("account rules", "(lambda a, b: (a.deposit(5), [_raises(a.withdraw, 6), _raises(a.deposit, 0), b.history, __import__('dataclasses').is_dataclass(a), repr(Account.from_dict({'account_id': 'ACC-1', 'owner': 'Z', 'balance': 1.0, 'history': [{'kind': 'open', 'amount': 1.0, 'balance': 1.0}]}))]))(Account('ACC-1111', 'A'), Account('ACC-2222', 'B'))[1]",
             ["ValueError", "ValueError", [], True, "Account(account_id='ACC-1', owner='Z', balance=1.0, history=[Transaction(kind='open', amount=1.0, balance=1.0)])"], hidden=True),
           T("transaction rolls back", "(lambda b: (b.open_account('A', 10.0), (lambda cm: (cm.__enter__(), b.accounts['ACC-1001'].deposit(5), _raises(cm.__exit__, ValueError, ValueError('x'), None)))(transaction(b)), [b.accounts['ACC-1001'].balance, len(b.accounts['ACC-1001'].history)]))(Bank())[2]",
             [10.0, 1], hidden=True),
           T("starts with a docstring", "isinstance(_tree().body[0], __import__('ast').Expr) and isinstance(_tree().body[0].value.value, str)", True, hidden=True),
           T("three comments", "_comments() >= 3", True, hidden=True),
           T("__main__ check and modules", "'__main__' in _SOURCE and {'json', 're', 'functools', 'contextlib', 'dataclasses', 'pathlib'} <= _imported() and all(isinstance(globals().get(n), type) for n in ['Transaction', 'Account', 'Bank'])", True, hidden=True)],
    hints=["Build and test the dataclasses first; each method can be tried in a few lines.", "In the context manager, save {id: (balance, len(history))} before the yield and restore it in except ValueError.", "The audited wrapper takes (self, *args) so it can reach self.audit."],
)

"""Module 16 assessments: the exam pool, the practical programming test and the module project.

Each exam attempt draws EXAM_SIZE questions from EXAM, spread across the
lessons; `lesson` says which lesson a question tests (for weak-topic reports)."""
from lib import *
from m16_l5_6 import CATCHES, PASSES, PTEX

EXAM_SIZE = 20


def q(lesson, question):
    question["lesson"] = lesson
    return question


EXAM = [
    # ---- Lesson 1: Clean code
    q(1, choice("Which name is best for a list of prices including tax?", ["prices_with_tax", "p2", "data", "theListOfAllThePricesThatIncludeTheTax"], 0,
        "It says exactly what it holds, briefly.", whys={1: "Nobody can guess what p2 is.", 2: "Everything is data.", 3: "Too long, and not in snake_case."}, topic="Meaningful names")),
    q(1, output('''
        def ticket(age):
            if age < 5:
                return "free"
            if age < 16:
                return "child"
            return "adult"
        print(ticket(4), ticket(16))
    ''', ["free adult", "free child", "child adult"], 0, "Early returns: 16 isn't below 16, so it's adult.",
        whys={1: "16 < 16 is False.", 2: "4 is below 5."}, topic="Simple control flow")),
    q(1, choice("The same five lines appear in three functions. What should you do?", ["Move them into one function and call it", "Add a comment to each copy", "Delete two of the functions", "Leave them: repetition is faster"], 0,
        "Then a fix is needed in only one place.", whys={1: "There are still three copies to fix.", 2: "They're used for different jobs.", 3: "It isn't faster, and it's harder to change."}, topic="Don't repeat yourself")),
    # ---- Lesson 2: PEP 8
    q(2, match([["UserAccount", "A class"], ["total_price", "A variable or function"], ["MAX_RETRIES", "A constant"], ["shop_tools", "A module"]],
        prompt="Match each PEP 8 name to what it names. (`shop_tools` is a file name.)", topic="Naming conventions")),
    q(2, choice("Which line follows PEP 8?", ["total = price * (1 + rate)", "total=price*( 1+rate )", "Total = price * (1 + rate)", "total  =  price * (1 + rate)"], 0,
        "One space around operators, none just inside brackets, lower-case names.", whys={1: "Spaces are missing round = and inside the brackets are extra ones.", 2: "Variables are lower case.", 3: "Only one space round =."}, topic="Whitespace")),
    q(2, arrange("Arrange the imports in PEP 8 order (standard library first, then this project's constant and the output) so the program prints `4.0 200`.", ["import math", "from http import HTTPStatus", "LIMIT = 16", "print(math.sqrt(LIMIT), HTTPStatus.OK.value)"],
        "Imports at the top, then constants, then code.", expect="4.0 200", topic="Imports")),
    # ---- Lesson 3: Debugging
    q(3, error('''
        def average(numbers):
            return sum(numbers) / len(numbers)
        print(average([4, 6]))
        print(average([]))
    ''', 1, "The traceback's last frame is the division: len([]) is 0.", raises="ZeroDivisionError", topic="Reading tracebacks")),
    q(3, output('''
        items = ["a", "b"]
        print(f"{items=}")
        print(f"{len(items)=}")
    ''', ["items=['a', 'b']\nlen(items)=2", "['a', 'b']\n2", "items=[a, b]\nlen=2"], 0, "= inside an f-string shows the expression and its value.",
        whys={1: "The = adds the expression too.", 2: "Values are shown as repr shows them."}, topic="Print debugging")),
    q(3, choice("A bug appears in a file of 1,000 lines. What's the fastest way to find the line that causes it?", ["Halve the file again and again", "Remove one line at a time", "Rewrite the program", "Change lines at random"], 0,
        "Bisecting needs about 10 tests instead of 1,000.", whys={1: "Up to 1,000 tests.", 2: "You'd lose working code.", 3: "Random changes add bugs."}, topic="Finding bugs step by step")),
    q(3, error('''
        def discount(price, percent):
            assert 0 <= percent <= 100, "percent out of range"
            return price * (100 - percent) / 100
        print(discount(50, 10))
        print(discount(50, 120))
    ''', 1, "120 breaks the assertion.", raises="AssertionError", topic="Assertions")),
    # ---- Lesson 4: Logging
    q(4, choice("The level is set to WARNING. Which call shows a message?", ["logging.error(\"disk full\")", "logging.info(\"started\")", "logging.debug(\"x = 3\")", "None of them"], 0,
        "ERROR is above WARNING.", whys={1: "INFO is below WARNING.", 2: "DEBUG is the lowest.", 3: "ERROR gets through."}, topic="Log levels")),
    q(4, output('''
        import logging
        import sys
        logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(levelname)s:%(message)s")
        logging.debug("one")
        logging.info("two")
        logging.warning("three")
    ''', ["INFO:two\nWARNING:three", "DEBUG:one\nINFO:two\nWARNING:three", "WARNING:three"], 0, "INFO and above are shown.",
        whys={1: "DEBUG is below INFO.", 2: "The level was lowered to INFO."}, topic="Configuring logging")),
    q(4, match([["DEBUG", "Details for finding a bug"], ["INFO", "Normal events"], ["WARNING", "Unexpected, but still working"], ["ERROR", "Something failed"]],
        prompt="Match each level to its use.", topic="Log levels")),
    # ---- Lesson 5: Unit testing
    q(5, output('''
        import unittest
        class TestText(unittest.TestCase):
            def test_upper(self):
                self.assertEqual("a".upper(), "A")
            def test_strip(self):
                self.assertEqual(" a ".strip(), " a")
        r = unittest.TestResult()
        unittest.defaultTestLoader.loadTestsFromTestCase(TestText).run(r)
        print(r.testsRun, len(r.failures))
    ''', ["2 1", "2 0", "1 1"], 0, "Both run; strip removes both spaces, so the second fails.",
        whys={1: "' a '.strip() is 'a'.", 2: "A failure doesn't stop the others."}, topic="Running tests and reading results")),
    q(5, choice("When does `setUp` run?", ["Before every test method", "Once, before all the tests", "After every test", "Only when a test fails"], 0,
        "So each test starts fresh.", whys={1: "That's setUpClass.", 2: "That's tearDown.", 3: "It always runs."}, topic="setUp and tearDown")),
    q(5, blanks("Complete the test class so the program prints `1 True`.", '''
        import unittest
        class TestLen(unittest.___):
            def test_len(self):
                self.___(len("abc"), 3)
        r = unittest.TestResult()
        unittest.defaultTestLoader.loadTestsFromTestCase(TestLen).run(r)
        print(r.testsRun, r.wasSuccessful())
    ''', ["TestCase", "assertEqual", "TestResult", "assertRaises"], ["TestCase", "assertEqual"], "Inherit from TestCase and compare with assertEqual.", expect="1 True", topic="unittest.TestCase")),
    q(5, choice("A function gives free delivery from £50. Which tests find an off-by-one mistake?", ["49.99 and 50", "10 and 100", "Only 100", "0 and 1000"], 0,
        "Test both sides of the boundary.", whys={1: "Both far from 50.", 2: "It passes with > or >=.", 3: "Both far from 50."}, topic="What a unit test is")),
    # ---- Lesson 6: pytest
    q(6, choice("How do you check with pytest that `parse(\"x\")` raises ValueError?", ["with pytest.raises(ValueError): parse(\"x\")", "assert parse(\"x\") == ValueError", "pytest.error(parse(\"x\"))", "try: parse(\"x\")"], 0,
        "The block must raise that error or the test fails.", whys={1: "The error would stop the test before comparing.", 2: "There's no pytest.error.", 3: "That needs an except, and passes if nothing is raised."}, topic="pytest.raises")),
    q(6, output('''
        def basket():
            return ["tea"]
        def test_add():
            items = basket()
            items.append("jam")
            assert len(items) == 2
        def test_fresh():
            assert basket() == ["tea"]
        test_add()
        test_fresh()
        print("2 passed")
    ''', ["2 passed", "AssertionError", "1 passed"], 0, "Each test gets a new list, just as a fixture would give.",
        whys={1: "basket() makes a new list each time.", 2: "Both asserts are true."}, topic="Fixtures")),
    q(6, match([["parametrize", "One test, many inputs"], ["fixture", "Shared set-up"], ["raises", "Expect an error"], ["approx", "Compare floats"]],
        prompt="Match each pytest tool to its use.", topic="Parametrize")),
    q(6, choice("What's wrong with this test? `def test_add(): add(2, 2) == 4`", ["It has no assert, so it can never fail", "The name is wrong", "It needs a class", "2 + 2 isn't 4"], 0,
        "The comparison's result is thrown away.", whys={1: "test_add is a good name.", 2: "pytest uses plain functions.", 3: "It is."}, topic="Plain assert tests")),
    # ---- Lesson 7: Git and GitHub
    q(7, choice("You edited `app.py` and want to save a version in Git. What do you run?", ["git add app.py, then git commit", "git commit, then git add app.py", "git push only", "git clone app.py"], 0,
        "Stage first, then commit.", whys={1: "The commit would miss the change.", 2: "Push sends commits; there's none yet.", 3: "Clone copies a repository."}, topic="The basic workflow")),
    q(7, choice("Which of these belongs in `.gitignore`?", [".env", "README.md", "app.py", "tests/test_app.py"], 0,
        "It holds secrets.", whys={1: "Readers need it.", 2: "It's the code.", 3: "Tests are part of the project."}, topic="Ignoring files")),
    q(7, output('''
        parents = {"c4": "c2", "c3": "c2", "c2": "c1", "c1": None}
        def history(c):
            return [c] + history(parents[c]) if c else []
        print([c for c in history("c4") if c in history("c3")])
    ''', ["['c2', 'c1']", "['c4', 'c3']", "['c1']"], 0, "The two branches share c2 and c1.",
        whys={1: "Those are only on their own branches.", 2: "c2 is the parent of both."}, topic="Branches and merging")),
    q(7, match([["Commit", "A saved snapshot"], ["Branch", "A separate line of work"], ["Pull request", "Asking to merge a branch"], ["Remote", "A copy of the repo elsewhere"]],
        prompt="Match each word to its meaning.", topic="GitHub and pull requests")),
    # ---- Lesson 8: Project structure
    q(8, choice("Where does `python -m shop` start?", ["shop/__main__.py", "shop/__init__.py only", "tests/", "README.md"], 0,
        "__main__.py is the package's entry point.", whys={1: "It's imported first, but the program is __main__.py.", 2: "Those are the tests.", 3: "That's documentation."}, topic="Entry points")),
    q(8, output('''
        defaults = {"port": 8000, "debug": False}
        file = {"port": 9000}
        environment = {"debug": True}
        print(defaults | file | environment)
    ''', ["{'port': 9000, 'debug': True}", "{'port': 8000, 'debug': False}", "{'port': 9000, 'debug': False}"], 0, "Later dictionaries win.",
        whys={1: "Those are only the defaults.", 2: "The environment sets debug."}, topic="Configuration and data files")),
    q(8, blanks("Complete the program so it prints `running` only when the file is run directly.", '''
        def main():
            print("running")

        if ___ == "__main__":
            ___()
    ''', ["__name__", "main", "__file__", "print"], ["__name__", "main"], "__name__ is '__main__' when the file is run.", expect="running", topic="Entry points")),
    # ---- Lesson 9: Dependency management
    q(9, output('''
        def parse(v):
            return tuple(map(int, v.split(".")))
        print("1.10.0" > "1.9.0", parse("1.10.0") > parse("1.9.0"))
    ''', ["False True", "True True", "True False"], 0, "Text compares '1' with '9'; numbers compare 10 with 9.",
        whys={1: "As text, '1.1...' comes first.", 2: "It's the other way round."}, topic="Version numbers and specifiers")),
    q(9, choice("Which upgrade is most likely to break your code?", ["2.9.4 → 3.0.0", "2.9.4 → 2.9.5", "2.9.4 → 2.10.0", "2.9.0 → 2.9.4"], 0,
        "A new major version may change things you use.", whys={1: "A patch: bug fixes.", 2: "A minor version: new features only.", 3: "Patches only."}, topic="Version numbers and specifiers")),
    q(9, error('''
        import tomllib
        project = tomllib.loads('name = "shop"')
        print(project["name"])
        print(project["version"])
    ''', 3, "The text has no version.", raises="KeyError", topic="pyproject.toml")),
    # ---- Lesson 10: API integration
    q(10, match([["GET", "Read"], ["POST", "Create"], ["PATCH", "Change part"], ["DELETE", "Remove"]],
        prompt="Match each HTTP method to its meaning.", topic="Requests and responses")),
    q(10, choice("Which status is worth retrying after a short wait?", ["503", "404", "400", "401"], 0,
        "The server is busy for now.", whys={1: "It still won't exist.", 2: "The request is wrong.", 3: "You must sign in first."}, topic="Status codes and errors")),
    q(10, output('''
        def titles(send):
            status, data = send("/tasks")
            return [t["title"] for t in data] if status == 200 else []
        print(titles(lambda path: (200, [{"title": "Milk"}])), titles(lambda path: (500, None)))
    ''', ["['Milk'] []", "['Milk'] None", "Milk 500"], 0, "Two fake senders: one works, one fails.",
        whys={1: "The else gives an empty list.", 2: "The function returns lists."}, topic="Testable API clients")),
    q(10, arrange("Arrange the lines so the program builds a safe URL and prints `/search?q=a+%26+b`.", ["from urllib.parse import urlencode", "query = urlencode({\"q\": \"a & b\"})", "url = \"/search?\" + query", "print(url)"],
        "Import, encode, join, print.", expect="/search?q=a+%26+b", topic="Building requests")),
    # ---- Lesson 11: Software architecture
    q(11, choice("A `ReportService` creates its own `SmtpMailer()` in `__init__`. What's the best change?", ["Pass the mailer in as an argument", "Make the mailer global", "Copy the mailer's code into the service", "Never test it"], 0,
        "Tests can then pass a fake.", whys={1: "It's still fixed, and shared by everything.", 2: "That mixes two concerns.", 3: "Untested code breaks quietly."}, topic="Dependency injection")),
    q(11, match([["Presentation", "Input and output"], ["Service", "The business rules"], ["Repository", "Saving and loading"], ["main()", "Connecting the parts"]],
        prompt="Match each part to its job.", topic="Layered architecture")),
    q(11, error('''
        from abc import ABC, abstractmethod
        class Shape(ABC):
            @abstractmethod
            def area(self): ...
        class Dot(Shape):
            def size(self): return 0
        print(Dot().size())
    ''', 6, "Dot doesn't define area, so it can't be created.", raises="TypeError", topic="Interfaces with Protocol")),
    q(11, output('''
        rules = [lambda p: p * 0.5, lambda p: p - 1]
        price = 20
        for rule in rules:
            price = rule(price)
        print(price)
    ''', ["9.0", "9.5", "19"], 0, "Half of 20 is 10.0, minus 1 is 9.0: strategies in a list.",
        whys={1: "The rules run in order: halve first.", 2: "Both rules are applied."}, topic="Common patterns")),
]

TESTRULES = ["Use only what Modules 1 to 16 taught: the standard library plus pytest. No internet.",
             "Use the class, function and file names given: the tests call them directly.",
             "Spelling, spaces and capital letters in the output must match exactly."]

BOOKING = r'''import pytest


class Room:
    """A room that can be booked for whole hours from 9 to 17."""

    def __init__(self, seats):
        self.seats = seats
        self.bookings = {}

    def book(self, hour, name, people):
        if not 9 <= hour <= 17:
            raise ValueError("closed")
        if people > self.seats:
            raise ValueError("room too small")
        if hour in self.bookings:
            raise ValueError("already booked")
        self.bookings[hour] = name

    def cancel(self, hour):
        return self.bookings.pop(hour, None) is not None

    def free_hours(self):
        return [hour for hour in range(9, 18) if hour not in self.bookings]'''

T1 = BOOKING + r'''


@pytest.fixture
def room():
    return Room(6)


@pytest.mark.parametrize("hour", [9, 17])
def test_open_hours(room, hour):
    room.book(hour, "Ana", 6)
    assert room.bookings == {hour: "Ana"}


@pytest.mark.parametrize("hour", [8, 18])
def test_closed(room, hour):
    with pytest.raises(ValueError, match="closed"):
        room.book(hour, "Ana", 2)


def test_too_many_people(room):
    with pytest.raises(ValueError, match="too small"):
        room.book(10, "Ana", 7)


def test_already_booked(room):
    room.book(10, "Ana", 2)
    with pytest.raises(ValueError, match="already booked"):
        room.book(10, "Bo", 2)
    assert room.bookings == {10: "Ana"}


def test_cancel(room):
    room.book(10, "Ana", 2)
    assert room.cancel(10) is True
    assert room.cancel(10) is False
    assert room.bookings == {}


def test_free_hours(room):
    room.book(9, "Ana", 1)
    room.book(12, "Bo", 1)
    assert room.free_hours() == [10, 11, 13, 14, 15, 16, 17]'''

IMPORT_DATA = r'''import logging
import sys
from dataclasses import dataclass

LINES = ["tea,3,2.50", "milk,2,1.20", "sugar,4", "jam,x,3.00", "tea,1,2.50", "eggs,0,2.00"]
'''

T2 = IMPORT_DATA + r'''
logger = logging.getLogger("importer")


@dataclass
class Order:
    """One line of an order."""
    item: str
    quantity: int
    price: float

    @property
    def total(self):
        """Return the cost of this line."""
        return self.quantity * self.price


def parse_order(line):
    """Turn 'ITEM,QUANTITY,PRICE' into an Order or raise ValueError."""
    parts = [part.strip() for part in line.split(",")]
    if len(parts) != 3:
        raise ValueError("expected 3 parts")
    item, quantity, price = parts
    try:
        order = Order(item, int(quantity), float(price))
    except ValueError:
        raise ValueError("bad number") from None
    if order.quantity < 1:
        raise ValueError("quantity must be at least 1")
    return order


def import_orders(lines):
    """Return the good orders and log a warning for every bad line."""
    orders = []
    for number, line in enumerate(lines, start=1):
        try:
            orders.append(parse_order(line))
        except ValueError as error:
            logger.warning("line %d skipped: %s", number, error)
    logger.info("imported %d of %d lines", len(orders), len(lines))
    return orders


def totals(orders):
    """Return {item: total cost}, in alphabetical order of item."""
    result = {}
    for order in sorted(orders, key=lambda order: order.item):
        result[order.item] = result.get(order.item, 0) + order.total
    return result


def main():
    """Import the sample lines and print the totals."""
    logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(levelname)s %(name)s: %(message)s", force=True)
    for item, total in totals(import_orders(LINES)).items():
        print(f"{item}: {total:.2f}")


if __name__ == "__main__":
    main()'''

T2_OUT = "WARNING importer: line 3 skipped: expected 3 parts\nWARNING importer: line 4 skipped: bad number\nWARNING importer: line 6 skipped: quantity must be at least 1\nINFO importer: imported 3 of 6 lines\nmilk: 2.40\ntea: 10.00"

FAKE = r'''from urllib.parse import parse_qs, urlencode, urlsplit

BOOKS = ["Dune", "Salt & Smoke", "Emma", "Salt Road", "Sea Salt"]
log = []


def fake_send(path):
    """Pretend to be a book API: two results a page, and busy the first time it's asked."""
    log.append(path)
    if len(log) == 1:
        return 503, {"error": "busy"}
    query = parse_qs(urlsplit(path).query)
    page = int(query.get("page", ["1"])[0])
    found = [book for book in BOOKS if query.get("q", [""])[0] in book]
    if page > 5:
        return 404, {"error": "no such page"}
    more = page * 2 < len(found)
    return 200, {"items": found[page * 2 - 2:page * 2], "next": page + 1 if more else None}

'''

T3_TAIL = r'''

client = BookClient(fake_send)
print(client.search("Salt"))
print(client.search("Salt & S"))
try:
    client.get("/books?page=9")
except ApiError as error:
    print(error)
print(len(log), "requests")'''

T3_BROKEN = FAKE + r'''
class ApiError(Exception):
    """The API refused a request."""


class BookClient:
    def __init__(self, send, attempts=3):
        self.send = fake_send
        self.attempts = attempts

    def get(self, path):
        for attempt in range(self.attempts):
            status, data = self.send(path)
            if status == 200:
                return data
        raise ApiError(f"{path} failed: {status}")

    def search(self, text):
        data = self.get("/books?q=" + text)
        return data["items"]
''' + T3_TAIL

T3_FIXED = FAKE + r'''
class ApiError(Exception):
    """The API refused a request."""


class BookClient:
    def __init__(self, send, attempts=3):
        self.send = send
        self.attempts = attempts

    def get(self, path):
        for attempt in range(self.attempts):
            status, data = self.send(path)
            if status == 200:
                return data
            if status != 429 and status < 500:
                break
        raise ApiError(f"{path} failed: {status}")

    def search(self, text):
        books = []
        page = 1
        while page:
            data = self.get("/books?" + urlencode({"q": text, "page": page}))
            books += data["items"]
            page = data["next"]
        return books
''' + T3_TAIL

T3_OUT = "['Salt & Smoke', 'Salt Road', 'Sea Salt']\n['Salt & Smoke']\n/books?page=9 failed: 404\n5 requests"

TEST = [
    task("advanced", "Test the booking system", "Write a pytest suite for `Room` with a fixture, at least one parametrized test and `pytest.raises`. At least 6 tests must run (each parametrized case counts) and pass. Your tests are then run against eight broken versions of `Room`, and must catch every one. Test the first and last hour, both closed sides, the seat limit, double bookings, cancelling and the list of free hours.",
         requirements=["Don't change the Room class.", "Use @pytest.fixture, @pytest.mark.parametrize and pytest.raises."], constraints=TESTRULES, examples=PTEX,
         starter=BOOKING + "\n", solution=T1,
         tests=[PASSES(6),
                CATCHES("open at 8", "if not 9 <= hour <= 17:", "if not 8 <= hour <= 17:"),
                CATCHES("closed at 9", "if not 9 <= hour <= 17:", "if not 9 < hour <= 17:"),
                CATCHES("closed at 17", "if not 9 <= hour <= 17:", "if not 9 <= hour < 17:"),
                CATCHES("a full room refused", "if people > self.seats:", "if people >= self.seats:"),
                CATCHES("too many people allowed", "if people > self.seats:", "if False:"),
                CATCHES("double booking", "if hour in self.bookings:", "if False:"),
                CATCHES("cancel does nothing", "self.bookings.pop(hour, None)", "self.bookings.get(hour)"),
                CATCHES("last hour missing", "range(9, 18)", "range(9, 17)"),
                T("tools", "all(word in _SOURCE for word in ['pytest.fixture', 'parametrize', 'pytest.raises'])", True, hidden=True)],
         hints=["Book exactly 6 people in a 6-seat room: that must work, and 7 must not.", "Cancel the same hour twice: True, then False."]),
    task("advanced", "Order importer", "Each line of LINES is `ITEM,QUANTITY,PRICE`. Write a dataclass `Order` with a `total` property, `parse_order(line)` (raises ValueError `expected 3 parts`, `bad number` or `quantity must be at least 1`, checked in that order), `import_orders(lines)` (returns the good orders, and **logs** problems with the logger `importer`), and `totals(orders)` (a dict of item to total cost, items in alphabetical order). Log to standard output so the program prints:\n\n```\n" + T2_OUT + "\n```",
         requirements=["Skipped lines are logged as WARNING with their line number (from 1); the summary is INFO.", "Put logging.basicConfig (with stream=sys.stdout and force=True) and the prints in main(), started by the __main__ check.", "Every function has a docstring."], constraints=TESTRULES,
         starter=IMPORT_DATA, solution=T2, out=T2_OUT,
         tests=[T("parse_order", "(lambda o: [o.item, o.quantity, o.price, o.total])(parse_order(' tea , 2 , 1.5 '))", ["tea", 2, 1.5, 3.0], hidden=True),
                T("errors", "[_message(parse_order, 'a,1,2,3'), _message(parse_order, 'a,1.5,2'), _message(parse_order, 'a,0,2'), _message(parse_order, 'a,0,x')]", ["expected 3 parts", "bad number", "quantity must be at least 1", "bad number"], hidden=True),
                T("import", "[[o.item, o.quantity] for o in import_orders(['b,1,1', 'bad', 'a,2,2'])]", [["b", 1], ["a", 2]], hidden=True),
                T("totals", "(lambda t: [t, list(t)])(totals([Order('b', 1, 2.0), Order('a', 2, 1.0), Order('b', 3, 1.0)]))", [{"a": 2.0, "b": 5.0}, ["a", "b"]], hidden=True),
                T("uses logging, not print, for problems", "'getLogger' in _SOURCE and _calls('print') <= 1 and output_of(parse_order, 'a,1,1') == ''", True, hidden=True),
                T("docstrings", "all(f.__doc__ for f in [parse_order, import_orders, totals, main])", True, hidden=True)],
         hints=["Raise ValueError in parse_order and catch it in import_orders, where the line number is known.", "int('x') raises ValueError too: catch it and raise your own message."]),
    task("advanced", "Repair the API client", "`BookClient` has four bugs: it ignores the `send` function it's given, it builds the URL by joining text (so `&` breaks searches), it only reads the first page, and it retries errors such as 404 that can't fix themselves (only 429 and 5xx are worth retrying). Repair it so it prints:\n\n```\n" + T3_OUT + "\n```",
         requirements=["Don't change fake_send or the lines at the bottom.", "Ask for pages with `/books?q=...&page=N`, built with urlencode, until `next` is None."], constraints=TESTRULES,
         starter=T3_BROKEN + "\n", solution=T3_FIXED, out=T3_OUT,
         tests=[T("uses the injected send", "BookClient(lambda path: (200, {'items': ['X'], 'next': None})).search('a')", ["X"], hidden=True),
                T("no retry for 404", "(lambda asked: [_message(BookClient(lambda p: (asked.append(p), (404, {}))[1]).get, '/x'), len(asked)])([])", ["/x failed: 404", 1], hidden=True),
                T("retries 500 and 429", "(lambda asked: [_message(BookClient(lambda p: (asked.append(p), (500, {}))[1], 4).get, '/x'), len(asked), _message(BookClient(lambda p: (asked.append(p), (429, {}))[1], 2).get, '/y'), len(asked)])([])", ["/x failed: 500", 4, "/y failed: 429", 6], hidden=True),
                T("the URLs", "(lambda asked: (BookClient(lambda p: (asked.append(p), (200, {'items': [], 'next': 2 if len(asked) == 1 else None}))[1]).search('a&b'), asked)[1])([])", ["/books?q=a%26b&page=1", "/books?q=a%26b&page=2"], hidden=True)],
         hints=["urlencode({'q': text, 'page': page}) builds the whole query.", "Loop while there's a next page; and leave the retry loop at once for a 4xx that isn't 429."]),
]

API = r'''"""api.py: a small REST API for tasks, with separate layers for requests, rules and storage."""
import json
import logging
from dataclasses import asdict, dataclass
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

DATA_FILE = "tasks.json"
LOG_FILE = "api.log"
MAX_TITLE = 50
REASONS = {200: "OK", 201: "Created", 204: "No Content", 400: "Bad Request", 404: "Not Found", 405: "Method Not Allowed"}

logger = logging.getLogger("api")


class ApiError(Exception):
    """A request that can't be carried out, with its HTTP status code."""

    def __init__(self, status: int, message: str):
        """Remember the status and the message."""
        super().__init__(message)
        self.status = status


@dataclass
class Task:
    """One task on the list."""
    id: int
    title: str
    done: bool = False


class TaskRepository:
    """Stores tasks in a JSON file, or only in memory when there's no file name."""

    def __init__(self, filename: str | None = None):
        """Load the saved tasks, if there are any."""
        self.path = Path(filename) if filename else None
        self.tasks = {}
        self.next_id = 1
        if self.path and self.path.exists():
            saved = json.loads(self.path.read_text(encoding="utf-8"))
            self.next_id = saved["next_id"]
            self.tasks = {item["id"]: Task(**item) for item in saved["tasks"]}

    def save(self) -> None:
        """Write every task to the file."""
        if self.path:
            data = {"next_id": self.next_id, "tasks": [asdict(task) for task in self.all()]}
            self.path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

    def add(self, title: str) -> Task:
        """Create, save and return a task with the next free id."""
        task = Task(self.next_id, title)
        self.tasks[task.id] = task
        self.next_id += 1
        self.save()
        return task

    def get(self, task_id: int) -> Task | None:
        """Return the task, or None if it doesn't exist."""
        return self.tasks.get(task_id)

    def all(self) -> list:
        """Return every task in the order they were created."""
        return list(self.tasks.values())

    def delete(self, task_id: int) -> None:
        """Remove a task."""
        del self.tasks[task_id]
        self.save()


class TaskService:
    """The rules: what a valid task is and what can be done with it."""

    def __init__(self, repository: TaskRepository):
        """Use the repository that's passed in."""
        self.repository = repository

    @staticmethod
    def check(data: dict, allowed: set) -> None:
        """Raise ApiError 400 if the data has unknown fields or bad values."""
        for field in data:
            if field not in allowed:
                raise ApiError(400, f"unknown field: {field}")
        if "title" in data:
            title = data["title"]
            if not isinstance(title, str) or not 1 <= len(title.strip()) <= MAX_TITLE:
                raise ApiError(400, f"title must be 1 to {MAX_TITLE} characters")
        if "done" in data and not isinstance(data["done"], bool):
            raise ApiError(400, "done must be true or false")

    def find(self, done: bool | None = None) -> list:
        """Return all tasks, or only the finished or unfinished ones."""
        return [task for task in self.repository.all() if done is None or task.done == done]

    def create(self, data: dict) -> Task:
        """Create a task from the data of a request."""
        self.check(data, {"title"})
        if "title" not in data:
            raise ApiError(400, "title is required")
        return self.repository.add(data["title"].strip())

    def read(self, task_id: int) -> Task:
        """Return one task or raise ApiError 404."""
        task = self.repository.get(task_id)
        if task is None:
            raise ApiError(404, f"no task {task_id}")
        return task

    def update(self, task_id: int, data: dict) -> Task:
        """Change the title, the done flag or both."""
        task = self.read(task_id)
        # Check everything first, so a refused request changes nothing
        self.check(data, {"title", "done"})
        if "title" in data:
            task.title = data["title"].strip()
        task.done = data.get("done", task.done)
        self.repository.save()
        return task

    def delete(self, task_id: int) -> None:
        """Delete a task or raise ApiError 404."""
        self.read(task_id)
        self.repository.delete(task_id)

    def stats(self) -> dict:
        """Count the tasks."""
        done = len(self.find(done=True))
        total = len(self.find())
        return {"total": total, "done": done, "open": total - done}


class Api:
    """Turns requests into calls to the service, and results into responses."""

    def __init__(self, service: TaskService):
        """Use the service that's passed in."""
        self.service = service

    def handle(self, method: str, path: str, body: str = "") -> tuple:
        """Return (status, data) for one request and log it."""
        try:
            status, data = self.route(method.upper(), path, body)
        except ApiError as error:
            status, data = error.status, {"error": str(error)}
        # Refused requests are logged as warnings so they stand out
        level = logging.INFO if status < 400 else logging.WARNING
        logger.log(level, "%s %s -> %d", method.upper(), path, status)
        return status, data

    def route(self, method: str, path: str, body: str) -> tuple:
        """Choose the handler for a method and path."""
        url = urlsplit(path)
        parts = url.path.strip("/").split("/")
        # Each kind of path has a table of the methods it accepts
        if parts == ["tasks"]:
            handlers = {
                "GET": lambda: (200, [asdict(task) for task in self.service.find(self.done_filter(url.query))]),
                "POST": lambda: (201, asdict(self.service.create(self.parse(body)))),
            }
        elif parts == ["stats"]:
            handlers = {"GET": lambda: (200, self.service.stats())}
        elif len(parts) == 2 and parts[0] == "tasks" and parts[1].isdecimal():
            task_id = int(parts[1])
            handlers = {
                "GET": lambda: (200, asdict(self.service.read(task_id))),
                "PATCH": lambda: (200, asdict(self.service.update(task_id, self.parse(body)))),
                "DELETE": lambda: (204, self.service.delete(task_id)),
            }
        else:
            raise ApiError(404, f"no such path: {url.path}")
        if method not in handlers:
            raise ApiError(405, f"{method} not allowed on {url.path}")
        return handlers[method]()

    @staticmethod
    def parse(body: str) -> dict:
        """Turn a JSON body into a dict or raise ApiError 400."""
        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            data = None
        if not isinstance(data, dict):
            raise ApiError(400, "body must be a JSON object")
        return data

    @staticmethod
    def done_filter(query: str) -> bool | None:
        """Read ?done=true or ?done=false; None when it isn't there."""
        values = parse_qs(query, keep_blank_values=True).get("done")
        if values is None:
            return None
        if values[0] not in ("true", "false"):
            raise ApiError(400, "done must be true or false")
        return values[0] == "true"


def show(status: int, data) -> str:
    """Return a response as text: the status line, then the JSON if there is any."""
    line = f"{status} {REASONS[status]}"
    return line if data is None else f"{line}\n{json.dumps(data, ensure_ascii=False)}"


def main() -> None:
    """Connect the layers and answer requests typed by the user."""
    logging.basicConfig(filename=LOG_FILE, level=logging.INFO, format="%(levelname)s %(message)s",
                        encoding="utf-8", force=True)
    # The layers are connected here and nowhere else
    repository = TaskRepository(DATA_FILE)
    api = Api(TaskService(repository))
    print("=== TASK API ===")
    print(f"Loaded {len(repository.all())} tasks")
    while True:
        line = input("> ").strip()
        if line.lower() == "quit":
            print("Goodbye!")
            break
        words = line.split(maxsplit=2)
        if len(words) < 2:
            print("Use: METHOD PATH [JSON]")
            continue
        print(show(*api.handle(*words)))


if __name__ == "__main__":
    main()'''

SESSION = 'GET /tasks\nPOST /tasks {"title": "Buy milk"}\nPOST /tasks {"title": "Call Bo"}\nPOST /tasks {"title": ""}\nPOST /tasks title=Post\nPATCH /tasks/1 {"done": true}\nGET /tasks?done=false\nGET /tasks/1\nGET /stats\nDELETE /tasks/2\nGET /tasks/2\nPUT /tasks\nGET /users\nhello\nPOST /tasks {"title": "Fix the bike", "colour": "red"}\npost /tasks {"title": "Fix the bike"}\nGET /tasks\nquit\n'
HEAD = ["=== TASK API ===", "Loaded 0 tasks"]
RESET = "[__import__('os').remove(f) for f in ('tasks.json', 'api.log') if __import__('os').path.exists(f)]"


def lines_after(session, start=2):
    """Test expression: delete the saved files, run a session and return its lines from `start`."""
    return f"({RESET}, run_program({session!r}))[1].split(chr(10))[{start}:]"


NEW = "Api(TaskService(TaskRepository()))"

PROJECT = project(
    "REST API application",
    "Build the back end of a to-do app: a REST API that lists, creates, reads, updates and deletes tasks. Requests such as `POST /tasks {\"title\": \"Buy milk\"}` are typed in, so no network is needed, but everything behind them is what a real web framework would call: routes, status codes, JSON, validation, storage and logging, in separate layers. It brings Module 16 together: clean code, logging, project structure, API design and architecture.",
    objectives=[
        "Design a REST API with sensible paths, methods and status codes.",
        "Separate requests, rules and storage into layers connected in main().",
        "Validate JSON input and turn errors into clear responses.",
        "Log every request, and write code that's easy to test.",
    ],
    requirements=[
        "Starts with a docstring and has at least three comments; every class and function has a docstring.",
        "Constants: `DATA_FILE = \"tasks.json\"`, `LOG_FILE = \"api.log\"`, `MAX_TITLE = 50`. `ApiError(status, message)` is an exception with a `status`. `Task` is a dataclass with `id`, `title` and `done` (False by default).",
        "`TaskRepository(filename=None)` keeps tasks in memory and, when given a file name, in a JSON file `{\"next_id\": ..., \"tasks\": [...]}` that is loaded at the start and saved (indent=2, ensure_ascii=False) after every change. Methods: `add(title)`, `get(task_id)` (None if missing), `all()`, `delete(task_id)` and `save()`. Ids start at 1 and are never reused.",
        "`TaskService(repository)` holds the rules: `find(done=None)`, `create(data)`, `read(task_id)`, `update(task_id, data)`, `delete(task_id)` and `stats()` (`{\"total\", \"done\", \"open\"}`). It raises ApiError 400 `unknown field: NAME` (create accepts only `title`; update accepts `title` and `done`), `title must be 1 to 50 characters` (text, after stripping spaces), `done must be true or false` or `title is required`, and 404 `no task ID`. Titles are saved without spaces at the ends.",
        "`Api(service).handle(method, path, body=\"\")` returns `(status, data)` and logs `METHOD PATH -> STATUS` with the logger `api`: INFO below 400, otherwise WARNING. Errors become `{\"error\": message}`. Methods aren't case-sensitive.",
        "Routes: `GET /tasks` (200, a list; `?done=true` or `?done=false` filters, anything else is 400 `done must be true or false`), `POST /tasks` (201), `GET`, `PATCH` (200) and `DELETE` (204, no data) on `/tasks/ID`, and `GET /stats`. Other paths give 404 `no such path: PATH`; known paths with another method give 405 `METHOD not allowed on PATH`. A body that isn't a JSON object gives 400 `body must be a JSON object`.",
        "`main()` logs to `api.log` (level INFO, format `%(levelname)s %(message)s`, force=True), prints `=== TASK API ===` and `Loaded N tasks`, then reads requests `METHOD PATH [JSON]` after `> ` until `quit` (`Goodbye!`). It prints the status line, such as `201 Created`, then the data as JSON on one line (ensure_ascii=False) unless there is none. Fewer than two words prints `Use: METHOD PATH [JSON]`. It starts only through `if __name__ == \"__main__\": main()`.",
    ],
    features=[
        "Seven routes with correct methods and status codes.",
        "Validation with helpful error messages.",
        "Tasks kept in a JSON file between runs.",
        "A log file that records every request.",
    ],
    steps=[
        "Create `api.py` with the docstring, imports, constants, ApiError and Task.",
        "Write TaskRepository, first in memory only, and try it in a few lines.",
        "Write TaskService with its rules. Test it with `TaskService(TaskRepository())`: no files needed.",
        "Write Api: parse the path, choose the handler, turn ApiError into a response.",
        "Add saving and loading to the repository, and logging to handle().",
        "Write main() to connect the layers and read requests, then finish with the __main__ check.",
        "Delete tasks.json and api.log, run the sample session and compare every line.",
    ],
    expected=D('''
        === TASK API ===
        Loaded 0 tasks
        > GET /tasks
        200 OK
        []
        > POST /tasks {"title": "Buy milk"}
        201 Created
        {"id": 1, "title": "Buy milk", "done": false}
        > POST /tasks {"title": "Call Bo"}
        201 Created
        {"id": 2, "title": "Call Bo", "done": false}
        > POST /tasks {"title": ""}
        400 Bad Request
        {"error": "title must be 1 to 50 characters"}
        > POST /tasks title=Post
        400 Bad Request
        {"error": "body must be a JSON object"}
        > PATCH /tasks/1 {"done": true}
        200 OK
        {"id": 1, "title": "Buy milk", "done": true}
        > GET /tasks?done=false
        200 OK
        [{"id": 2, "title": "Call Bo", "done": false}]
        > GET /tasks/1
        200 OK
        {"id": 1, "title": "Buy milk", "done": true}
        > GET /stats
        200 OK
        {"total": 2, "done": 1, "open": 1}
        > DELETE /tasks/2
        204 No Content
        > GET /tasks/2
        404 Not Found
        {"error": "no task 2"}
        > PUT /tasks
        405 Method Not Allowed
        {"error": "PUT not allowed on /tasks"}
        > GET /users
        404 Not Found
        {"error": "no such path: /users"}
        > hello
        Use: METHOD PATH [JSON]
        > POST /tasks {"title": "Fix the bike", "colour": "red"}
        400 Bad Request
        {"error": "unknown field: colour"}
        > post /tasks {"title": "Fix the bike"}
        201 Created
        {"id": 3, "title": "Fix the bike", "done": false}
        > GET /tasks
        200 OK
        [{"id": 1, "title": "Buy milk", "done": true}, {"id": 3, "title": "Fix the bike", "done": false}]
        > quit
        Goodbye!
    ''').rstrip("\n"),
    testing=[
        "Delete tasks.json, run the sample requests and compare every line with the expected output.",
        "Run it again: it should say `Loaded 2 tasks`, and the next new task gets id 4.",
        "Open api.log: every request is there, with refused ones marked WARNING.",
        "Write a few pytest tests that call `Api(TaskService(TaskRepository())).handle(...)` directly.",
        "Submit: sample tests check the first lines and the line count; hidden tests run other sessions, read the files and call your classes directly.",
    ],
    assessment=[
        "Correct responses for the sample session (30%).",
        "Correct responses for other sessions, including saving and loading (30%).",
        "The repository, service and Api classes work when used directly, and requests are logged (25%).",
        "Docstrings, comments and the __main__ check (15%).",
        "Pass mark: all tests pass.",
    ],
    constraints=["Use only what Modules 1 to 16 taught: the standard library, no web framework.", "Only main() prints; the service never handles JSON text or files."],
    stdin=SESSION,
    starter=r'''"""api.py: a small REST API for tasks, with separate layers for requests, rules and storage."""
import json
import logging
from dataclasses import asdict, dataclass
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

DATA_FILE = "tasks.json"
LOG_FILE = "api.log"
MAX_TITLE = 50
REASONS = {200: "OK", 201: "Created", 204: "No Content", 400: "Bad Request", 404: "Not Found", 405: "Method Not Allowed"}

logger = logging.getLogger("api")


class ApiError(Exception):
    """A request that can't be carried out, with its HTTP status code."""

    def __init__(self, status: int, message: str):
        """Remember the status and the message."""
        super().__init__(message)
        self.status = status


@dataclass
class Task:
    """One task on the list."""
    id: int
    title: str
    done: bool = False


class TaskRepository:
    """Stores tasks in a JSON file, or only in memory when there's no file name."""

    def __init__(self, filename: str | None = None):
        """Load the saved tasks, if there are any."""
        self.path = Path(filename) if filename else None
        self.tasks = {}
        self.next_id = 1
        # TODO: load the file if it exists

    # TODO: save, add, get, all and delete


class TaskService:
    """The rules: what a valid task is and what can be done with it."""

    def __init__(self, repository: TaskRepository):
        """Use the repository that's passed in."""
        self.repository = repository

    # TODO: find, create, read, update, delete and stats


class Api:
    """Turns requests into calls to the service, and results into responses."""

    def __init__(self, service: TaskService):
        """Use the service that's passed in."""
        self.service = service

    def handle(self, method: str, path: str, body: str = "") -> tuple:
        """Return (status, data) for one request and log it."""
        # TODO: choose the route, catch ApiError, log the request
        return 404, {"error": f"no such path: {path}"}


def main() -> None:
    """Connect the layers and answer requests typed by the user."""
    print("=== TASK API ===")
    # TODO


if __name__ == "__main__":
    main()''',
    solution=API,
    tests=[T("quit at once", f"({RESET}, run_program('quit\\n'))[1].split(chr(10))", HEAD + ["> quit", "Goodbye!"], hidden=True),
           T("updates and filters", lines_after('POST /tasks {"title": "  Paint the café  "}\nPOST /tasks {"title": "B"}\nPATCH /tasks/2 {"title": "Bake", "done": true}\nGET /tasks?done=true\nGET /tasks?done=maybe\nPATCH /tasks/2 {"done": false}\nGET /stats\nquit\n'),
             ['> POST /tasks {"title": "  Paint the café  "}', "201 Created", '{"id": 1, "title": "Paint the café", "done": false}', '> POST /tasks {"title": "B"}', "201 Created", '{"id": 2, "title": "B", "done": false}',
              '> PATCH /tasks/2 {"title": "Bake", "done": true}', "200 OK", '{"id": 2, "title": "Bake", "done": true}', "> GET /tasks?done=true", "200 OK", '[{"id": 2, "title": "Bake", "done": true}]',
              "> GET /tasks?done=maybe", "400 Bad Request", '{"error": "done must be true or false"}', '> PATCH /tasks/2 {"done": false}', "200 OK", '{"id": 2, "title": "Bake", "done": false}',
              "> GET /stats", "200 OK", '{"total": 2, "done": 0, "open": 2}', "> quit", "Goodbye!"], hidden=True),
           T("refused requests", lines_after('POST /tasks\nPOST /tasks [1]\nPOST /tasks {}\nPOST /tasks {"title": 5}\nPATCH /tasks/1 {"done": true}\nDELETE /tasks/1\nDELETE /tasks\nPOST /stats\nGET /tasks/x\nGET /tasks/1/2\nget\nQUIT\n'),
             ["> POST /tasks", "400 Bad Request", '{"error": "body must be a JSON object"}', "> POST /tasks [1]", "400 Bad Request", '{"error": "body must be a JSON object"}', "> POST /tasks {}", "400 Bad Request", '{"error": "title is required"}',
              '> POST /tasks {"title": 5}', "400 Bad Request", '{"error": "title must be 1 to 50 characters"}', '> PATCH /tasks/1 {"done": true}', "404 Not Found", '{"error": "no task 1"}', "> DELETE /tasks/1", "404 Not Found", '{"error": "no task 1"}',
              "> DELETE /tasks", "405 Method Not Allowed", '{"error": "DELETE not allowed on /tasks"}', "> POST /stats", "405 Method Not Allowed", '{"error": "POST not allowed on /stats"}', "> GET /tasks/x", "404 Not Found", '{"error": "no such path: /tasks/x"}',
              "> GET /tasks/1/2", "404 Not Found", '{"error": "no such path: /tasks/1/2"}', "> get", "Use: METHOD PATH [JSON]", "> QUIT", "Goodbye!"], hidden=True),
           T("kept between runs, ids never reused", f"({RESET}, run_program('POST /tasks {{\"title\": \"A\"}}\\nPOST /tasks {{\"title\": \"B\"}}\\nDELETE /tasks/2\\nquit\\n'), run_program('POST /tasks {{\"title\": \"C\"}}\\nGET /tasks\\nquit\\n'))[2].split(chr(10))[1:]",
             ["Loaded 1 tasks", '> POST /tasks {"title": "C"}', "201 Created", '{"id": 3, "title": "C", "done": false}', "> GET /tasks", "200 OK", '[{"id": 1, "title": "A", "done": false}, {"id": 3, "title": "C", "done": false}]', "> quit", "Goodbye!"], hidden=True),
           T("tasks.json", f"({RESET}, run_program('POST /tasks {{\"title\": \"A\"}}\\nPATCH /tasks/1 {{\"done\": true}}\\nquit\\n'), __import__('json').loads(_file('tasks.json')))[2]",
             {"next_id": 2, "tasks": [{"id": 1, "title": "A", "done": True}]}, hidden=True),
           T("api.log", f"({RESET}, run_program('GET /tasks?done=true\\nget /tasks/4\\nGET /nope\\nhello\\nquit\\n'), _file('api.log').splitlines())[2]",
             ["INFO GET /tasks?done=true -> 200", "WARNING GET /tasks/4 -> 404", "WARNING GET /nope -> 404"], hidden=True),
           T("the API in code", "(lambda a: [a.handle('POST', '/tasks', '{\"title\": \"x\"}'), a.handle('patch', '/tasks/1', '{\"done\": 1}'), a.handle('DELETE', '/tasks/1'), a.handle('GET', '/tasks')])(" + NEW + ")",
             [[201, {"id": 1, "title": "x", "done": False}], [400, {"error": "done must be true or false"}], [204, None], [200, []]], hidden=True),
           T("the service's rules", "(lambda s: [_message(s.create, {'title': 'x' * 51}), s.create({'title': 'x' * 50}).id, _message(s.create, {'title': 'a', 'done': True}), _message(s.update, 1, {'id': 9}), _message(s.read, 7), [t.id for t in s.find(done=False)], s.stats()])(TaskService(TaskRepository()))",
             ["title must be 1 to 50 characters", 1, "unknown field: done", "unknown field: id", "no task 7", [1], {"total": 1, "done": 0, "open": 1}], hidden=True),
           T("a refused update changes nothing", "(lambda a: [a.handle('POST', '/tasks', '{\"title\": \"x\"}')[0], a.handle('PATCH', '/tasks/1', '{\"title\": \"y\", \"done\": \"no\"}')[0], a.handle('GET', '/tasks/1')[1]['title']])(" + NEW + ")", [201, 400, "x"], hidden=True),
           T("repository in memory", f"({RESET}, (lambda r: [r.add('a').id, r.add('b').id, r.delete(1), r.get(1), [t.title for t in r.all()], __import__('os').path.exists('tasks.json')])(TaskRepository()))[1]", [1, 2, None, None, ["b"], False], hidden=True),
           T("any repository can be injected", "(lambda R: TaskService(R()).find())(type('R', (), {'all': lambda self: [Task(5, 'fake')]}))[0].id", 5, hidden=True),
           T("starts with a docstring", "isinstance(_tree().body[0], __import__('ast').Expr) and isinstance(_tree().body[0].value.value, str)", True, hidden=True),
           T("three comments", "_comments() >= 3", True, hidden=True),
           T("docstrings, __main__ check and modules", "all(c.__doc__ for c in [ApiError, Task, TaskRepository, TaskService, Api, main]) and '__main__' in _SOURCE and {'json', 'logging', 'dataclasses'} <= _imported()", True, hidden=True)],
    hints=["Build from the bottom up: repository, service, Api, main. Test each layer before starting the next.", "In route(), use a dictionary of method → function for each kind of path: a missing method is then a 405.", "Check all the values in an update before you change the task, so a refused request changes nothing."],
)

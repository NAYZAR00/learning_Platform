"""Module 16, lessons 5-6: Unit testing and pytest."""
from itertools import count
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD

_n = count(1)


def PASSES(n):
    """Sample test: pytest finds at least n tests in the learner's code and they all pass."""
    return T("your tests pass", f"(lambda r: [len(r) >= {n}, sorted(set(r.values()))])(_pytest())", [True, ["passed"]],
             show=f"at least {n} test{'s' if n > 1 else ''} found, and their results")


def CATCHES(what, old, new):
    """Hidden test: put a bug in the code under test; the learner's tests must notice."""
    return T(f"catches: {what}", f"{old!r} in _SOURCE and 'failed' in _pytest(_SOURCE.replace({old!r}, {new!r}), 'test_bug{next(_n)}.py').values()", True, hidden=True)


RUNNER = '''import unittest


def run_tests(case):
    """Run a TestCase and print the counts."""
    result = unittest.TestResult()
    unittest.defaultTestLoader.loadTestsFromTestCase(case).run(result)
    failed = len(result.failures) + len(result.errors)
    print(f"{result.testsRun} run, {failed} failed")


'''
UTRULES = MOD + ["Don't change run_tests or the code being tested.", "Your tests are also run against broken versions of the code, and must fail there."]
PTRULES = MOD + ["Don't change the code being tested.", "Your tests are also run against broken versions of the code, and must fail there."]
PTEX = [dict(input="(pytest runs your code)", output="Every test passes", explain="Your program doesn't need to print anything: Submit runs pytest on it.")]


def ut(level, title, desc, code, tests, out, checks, hints, reqs):
    """A 'write the TestCase' task: code under test + run_tests given, the learner writes the tests."""
    return task(level, title, desc + f"\n\n```\n{out}\n```", requirements=reqs, constraints=UTRULES,
                starter=RUNNER + code + "\n", solution=RUNNER + code + "\n\n" + tests, out=out, tests=checks, hints=hints)


def pt(level, title, desc, code, tests, checks, hints, reqs, imp=True):
    """A 'write pytest tests' task."""
    head = "import pytest\n\n\n" if imp else ""
    return task(level, title, desc, requirements=reqs, constraints=PTRULES, examples=PTEX,
                starter=head + code + "\n", solution=head + code + "\n\n\n" + tests, tests=checks, hints=hints)


L5 = lesson(
    title="Unit testing",
    minutes=50,
    objectives=[
        "Explain what a unit test is and why professionals write them.",
        "Write tests as methods of a unittest.TestCase.",
        "Choose the right assertion method.",
        "Prepare each test with setUp and clean up with tearDown.",
        "Run tests, read the results and test edge cases.",
    ],
    intro=P("""
        How do you know your code works? You could run it and look, but you'd have to look again after **every** change. A **unit test** is code that checks your code: it calls a function with known input and compares the result with the right answer. Run hundreds of them in a second, whenever you like.

        Python comes with a testing framework, `unittest`. The next lesson covers pytest, the most popular alternative; the ideas are the same.
    """),
    definition=P("""
        A **unit test** checks one small piece (a *unit*, usually a function or method) in isolation. Each test follows **arrange, act, assert**:

        ```
        def test_total_adds_prices(self):
            basket = Basket([2, 3])          # arrange: set up
            total = basket.total()           # act: do one thing
            self.assertEqual(total, 5)       # assert: compare
        ```

        A test **passes** if no assertion fails, **fails** if an assertion is false, and is an **error** if something else goes wrong.
    """),
    why=P("""
        - **Safety**: change code without fear; the tests tell you if something broke.
        - **Bugs stay fixed**: a test for each bug stops it coming back.
        - **Documentation**: tests show exactly how the code should behave.
        - **Better design**: code that's easy to test is usually well structured.
    """),
    how=P("""
        1. Import `unittest` and make a class that inherits from `unittest.TestCase`.
        2. Write methods whose names **start with `test`**, each checking one behaviour.
        3. Compare with assertion methods such as `self.assertEqual(actual, expected)`.
        4. Put shared preparation in `setUp`, which runs before every test.
        5. Run the tests with `python -m unittest` and fix whatever fails.
    """),
    syntax=dict(
        code=D('''
            import unittest

            def add_vat(price):
                return round(price * 1.2, 2)

            class TestAddVat(unittest.TestCase):
                def test_adds_twenty_percent(self):
                    self.assertEqual(add_vat(10), 12)

            if __name__ == "__main__":
                unittest.main()
        '''),
        notes=[
            "The built-in testing framework.",
            "The code to test...",
            "...",
            "A group of tests: inherits from TestCase.",
            "Each test is a method starting with test.",
            "Actual result, then expected result.",
            "When run directly...",
            "...find and run every test in this file.",
        ],
    ),
    explanation=[
        dict(heading="What a unit test is", body=P("""
            A good unit test is:

            - **small**: it checks one behaviour;
            - **independent**: it doesn't need other tests to run first;
            - **repeatable**: same result every time (no network, no clock, no randomness);
            - **fast**: so you run it constantly;
            - **named** after the behaviour: `test_empty_basket_costs_nothing`.

            Test the normal case, the **edge cases** (empty, zero, one item, exactly on a boundary) and the **errors** (what should raise?).
        """)),
        dict(heading="unittest.TestCase", body=P("""
            Tests are methods of a class that inherits from `unittest.TestCase`:

            ```
            class TestAverage(unittest.TestCase):
                def test_two_numbers(self):
                    self.assertEqual(average([2, 4]), 3)

                def test_single_number(self):
                    self.assertEqual(average([7]), 7)
            ```

            Only methods whose names start with `test` are run. Every test gets its own fresh object, so tests can't affect each other through `self`. Keep tests in files named `test_*.py`.
        """)),
        dict(heading="Assertion methods", body=P("""
            | Method | Checks |
            |---|---|
            | `assertEqual(a, b)` | a == b |
            | `assertTrue(x)` / `assertFalse(x)` | x is truthy / falsy |
            | `assertIn(x, items)` | x in items |
            | `assertIsNone(x)` | x is None |
            | `assertAlmostEqual(a, b)` | equal to 7 decimal places (for floats) |
            | `assertRaises(Error)` | the code raises that error |

            ```
            with self.assertRaises(ValueError):
                parse_age("old")
            ```

            Specific methods give better messages: `assertEqual` shows both values when it fails.
        """)),
        dict(heading="setUp and tearDown", body=P("""
            When tests need the same objects, create them in `setUp`. It runs **before every test**; `tearDown` runs **after** every test, even if it failed:

            ```
            class TestBasket(unittest.TestCase):
                def setUp(self):
                    self.basket = Basket()

                def tearDown(self):
                    self.basket.close()
            ```

            Each test gets a brand-new basket, so the order of the tests doesn't matter. Use `tearDown` to delete files or close connections.
        """)),
        dict(heading="Running tests and reading results", body=P("""
            In a terminal, `python -m unittest` finds and runs every test in files named `test*.py`:

            ```
            .F.
            ======================================================
            FAIL: test_single_number (test_stats.TestAverage)
            ------------------------------------------------------
            AssertionError: 8 != 7
            ------------------------------------------------------
            Ran 3 tests in 0.001s

            FAILED (failures=1)
            ```

            A dot is a pass, `F` a failure and `E` an error. Read the failing test's name, then the difference. In this course, a small `run_tests` function runs the tests from inside a program and prints the counts.
        """)),
    ],
    examples=[
        example("A first test case", '''
            import unittest

            def average(numbers):
                return sum(numbers) / len(numbers)

            class TestAverage(unittest.TestCase):
                def test_two_numbers(self):
                    self.assertEqual(average([2, 4]), 3)

                def test_single_number(self):
                    self.assertEqual(average([7]), 7)

            result = unittest.TestResult()
            unittest.defaultTestLoader.loadTestsFromTestCase(TestAverage).run(result)
            print(result.testsRun, "run,", len(result.failures), "failed")
        ''', "2 run, 0 failed", [
            "The testing framework.",
            "The function being tested.",
            "...",
            "A group of tests for it.",
            "One behaviour...",
            "...actual, then expected.",
            "An edge case: one number...",
            "...is its own average.",
            "Somewhere to collect the results.",
            "Find the test methods and run them (in a terminal: python -m unittest).",
            "Both tests pass.",
        ]),
        example("A failing test", '''
            import unittest

            def is_adult(age):
                return age > 18

            class TestIsAdult(unittest.TestCase):
                def test_child(self):
                    self.assertFalse(is_adult(12))

                def test_exactly_eighteen(self):
                    self.assertTrue(is_adult(18))

            result = unittest.TestResult()
            unittest.defaultTestLoader.loadTestsFromTestCase(TestIsAdult).run(result)
            for test, report in result.failures:
                print("FAIL:", test.id().split(".")[-1])
                print(report.strip().splitlines()[-1])
        ''', "FAIL: test_exactly_eighteen\nAssertionError: False is not true", [
            "The framework.",
            "There's a bug here...",
            "...> should be >=.",
            "The tests.",
            "A clear case...",
            "...passes.",
            "The boundary...",
            "...finds the bug.",
            "Collect the results...",
            "...of running every test.",
            "Each failure is a test and its report.",
            "Which test failed...",
            "...and why. Boundaries are where bugs hide.",
        ]),
        example("Different assertions", '''
            import unittest

            def parse_age(text):
                age = int(text)
                if age < 0:
                    raise ValueError("age can't be negative")
                return age

            class TestParseAge(unittest.TestCase):
                def test_number(self):
                    self.assertEqual(parse_age("42"), 42)

                def test_negative(self):
                    with self.assertRaises(ValueError) as caught:
                        parse_age("-1")
                    self.assertIn("negative", str(caught.exception))

                def test_float_sums(self):
                    self.assertAlmostEqual(0.1 + 0.2, 0.3)

            result = unittest.TestResult()
            unittest.defaultTestLoader.loadTestsFromTestCase(TestParseAge).run(result)
            print(result.wasSuccessful(), result.testsRun)
        ''', "True 3", [
            "The framework.",
            "Code that can raise an error.",
            "...",
            "Negative ages...",
            "...are refused.",
            "...",
            "The tests.",
            "Normal input...",
            "...gives a number.",
            "Bad input...",
            "...must raise ValueError, or the test fails.",
            "The call that should raise.",
            "Check the message too.",
            "Floats aren't exact...",
            "...so compare them approximately.",
            "Collect...",
            "...and run.",
            "All three pass.",
        ]),
        example("setUp runs before every test", '''
            import unittest

            class TestList(unittest.TestCase):
                def setUp(self):
                    print("setUp")
                    self.items = [1, 2]

                def tearDown(self):
                    print("tearDown")

                def test_append(self):
                    self.items.append(3)
                    self.assertEqual(self.items, [1, 2, 3])

                def test_length(self):
                    self.assertEqual(len(self.items), 2)

            result = unittest.TestResult()
            unittest.defaultTestLoader.loadTestsFromTestCase(TestList).run(result)
            print(result.testsRun, result.wasSuccessful())
        ''', "setUp\ntearDown\nsetUp\ntearDown\n2 True", [
            "The framework.",
            "The tests.",
            "Before every test...",
            "...",
            "...make a fresh list.",
            "After every test...",
            "...clean up.",
            "This test changes the list...",
            "...",
            "...",
            "...but this one...",
            "...still gets a fresh one with 2 items.",
            "Collect...",
            "...and run.",
            "setUp and tearDown ran once per test.",
        ]),
        example("Many cases with subTest", '''
            import unittest

            def grade(score):
                return "A" if score >= 70 else "B" if score >= 50 else "F"

            class TestGrade(unittest.TestCase):
                def test_boundaries(self):
                    cases = [(100, "A"), (70, "A"), (69, "B"), (50, "B"), (49, "F"), (0, "F")]
                    for score, expected in cases:
                        with self.subTest(score=score):
                            self.assertEqual(grade(score), expected)

            result = unittest.TestResult()
            unittest.defaultTestLoader.loadTestsFromTestCase(TestGrade).run(result)
            print(result.testsRun, "test,", len(result.failures), "failures")
        ''', "1 test, 0 failures", [
            "The framework.",
            "A function with boundaries.",
            "...",
            "The tests.",
            "One test for a table of cases.",
            "Both sides of every boundary.",
            "Each case...",
            "...is reported separately if it fails...",
            "...so one failure doesn't hide the others.",
            "Collect...",
            "...and run.",
            "One test method, six cases.",
        ]),
    ],
    applications=[
        dict(title="Continuous integration", body="Teams run every test automatically before a change is merged."),
        dict(title="Refactoring", body="Tests let you restructure code and prove that it still works."),
        dict(title="Bug fixes", body="Write a test that shows the bug, then fix the code until it passes."),
        dict(title="Critical software", body="Banks, hospitals and aircraft systems need tests as evidence."),
    ],
    comparison=dict(
        title="Kinds of tests",
        intro="Unit tests are the base; bigger tests check the pieces together.",
        columns=["Kind", "Checks", "Speed"],
        rows=[
            ["Unit test", "one function or class on its own", "milliseconds"],
            ["Integration test", "several parts together (code + database)", "seconds"],
            ["End-to-end test", "the whole application, like a user", "slowest"],
        ],
    ),
    mistakes=[
        mistake("A test name that doesn't start with test", '''
            def check_total(self):          # never runs!
                self.assertEqual(total([1]), 1)
        ''', '''
            def test_total(self):
                self.assertEqual(total([1]), 1)
        ''', "unittest only runs methods whose names start with test."),
        mistake("Comparing floats exactly", '''
            self.assertEqual(0.1 + 0.2, 0.3)      # fails
        ''', '''
            self.assertAlmostEqual(0.1 + 0.2, 0.3)
        ''', "Floats carry tiny rounding errors."),
        mistake("Calling the function instead of passing it to assertRaises", '''
            self.assertRaises(ValueError, parse_age("-1"))   # raises too early
        ''', '''
            with self.assertRaises(ValueError):
                parse_age("-1")
        ''', "Use the with form so the error happens inside the check."),
        mistake("Testing only the happy path", '''
            self.assertEqual(average([2, 4]), 3)   # and nothing else
        ''', '''
            # also: [7], negative numbers, and what should happen for []
        ''', "Most bugs are at the edges."),
    ],
    best=[
        "Test one behaviour per test and name it after that behaviour.",
        "Follow arrange, act, assert.",
        "Test both sides of every boundary, and the errors.",
        "Use setUp for shared preparation so tests stay independent.",
        "Write a failing test before fixing a bug.",
    ],
    summary=[
        "A unit test checks one small piece of code automatically.",
        "Tests are test* methods in a unittest.TestCase class.",
        "assertEqual, assertRaises and friends compare results and report differences.",
        "setUp runs before every test and tearDown after it.",
        "Run python -m unittest; a dot is a pass, F a failure, E an error.",
    ],
    quiz=[
        output('''
            import unittest
            class TestMath(unittest.TestCase):
                def test_add(self):
                    self.assertEqual(1 + 1, 2)
                def check_mul(self):
                    self.assertEqual(2 * 2, 5)
            r = unittest.TestResult()
            unittest.defaultTestLoader.loadTestsFromTestCase(TestMath).run(r)
            print(r.testsRun, len(r.failures))
        ''', ["1 0", "2 1", "2 0"], 0, "check_mul doesn't start with test, so it never runs.",
            whys={1: "Only test* methods are run.", 2: "Only one method is a test."}, topic="unittest.TestCase"),
        output('''
            import unittest
            class TestList(unittest.TestCase):
                def setUp(self):
                    self.items = []
                def test_a(self):
                    self.items.append(1)
                    self.assertEqual(len(self.items), 1)
                def test_b(self):
                    self.items.append(2)
                    self.assertEqual(len(self.items), 1)
            r = unittest.TestResult()
            unittest.defaultTestLoader.loadTestsFromTestCase(TestList).run(r)
            print(r.testsRun, r.wasSuccessful())
        ''', ["2 True", "2 False", "1 True"], 0, "setUp makes a new list before each test.",
            whys={1: "test_b gets its own empty list.", 2: "There are two test methods."}, topic="setUp and tearDown"),
        choice("What are the three steps of a good test?", ["Arrange, act, assert", "Write, run, delete", "Import, print, compare", "Try, except, finally"], 0,
               "Set up, do one thing, check the result.", whys={1: "Tests are kept.", 2: "Tests compare for you; no printing.", 3: "That's error handling."}, topic="What a unit test is"),
        choice("Which assertion suits a function that returns a float like 0.30000000000000004?", ["assertAlmostEqual", "assertEqual", "assertIs", "assertIn"], 0,
               "It ignores tiny rounding differences.", whys={1: "An exact comparison with 0.3 fails.", 2: "That checks for the same object.", 3: "That checks membership."}, topic="Assertion methods"),
        choice("In the test output `..E.`, what does E mean?", ["A test had an unexpected error", "The end of the tests", "A test passed", "An assertion failed"], 0,
               "E: something other than an assertion went wrong.", whys={1: "Each character is one test.", 2: "A pass is a dot.", 3: "That's F."}, topic="Running tests and reading results"),
        choice("Which is the best set of tests for `is_adult(age)` (18 or over)?", ["17, 18 and 19", "Only 30", "30, 40 and 50", "Only 18"], 0,
               "Test both sides of the boundary.", whys={1: "It would miss a > / >= mistake.", 2: "All far from the boundary.", 3: "It wouldn't notice `return True`."}, topic="What a unit test is"),
        error('''
            import unittest
            case = unittest.TestCase()
            case.assertEqual(2 + 2, 4)
            case.assertEqual("4", 4)
        ''', 3, "The string \"4\" isn't equal to the number 4.", raises="AssertionError", topic="Assertion methods"),
        blanks("Complete the test so it passes and the program prints `True`.", '''
            import unittest
            class TestInt(unittest.TestCase):
                def ___(self):
                    with self.___(ValueError):
                        int("x")
            r = unittest.TestResult()
            unittest.defaultTestLoader.loadTestsFromTestCase(TestInt).run(r)
            print(r.testsRun == 1 and r.wasSuccessful())
        ''', ["test_text", "assertRaises", "check_text", "assertEqual"], ["test_text", "assertRaises"], "The name starts with test; assertRaises expects the error.", expect="True", topic="Assertion methods"),
        match([["setUp", "Runs before every test"], ["tearDown", "Runs after every test"], ["assertIn", "Checks membership"], ["subTest", "Reports each case separately"]],
              prompt="Match each name to what it does.", topic="setUp and tearDown"),
        arrange("Arrange the lines so the program runs one test and prints `1 True`.", ["import unittest", "class TestUpper(unittest.TestCase):", "    def test_upper(self):", "        self.assertEqual(\"a\".upper(), \"A\")", "r = unittest.TestResult()", "unittest.defaultTestLoader.loadTestsFromTestCase(TestUpper).run(r)", "print(r.testsRun, r.wasSuccessful())"],
                "Define the class, collect, run, report.", expect="1 True", topic="Running tests and reading results"),
        write("Write a TestCase called `TestDouble` with one test that `double(4)` is 8 (define `double` too). Run it into a `TestResult` called `r` and print `r.testsRun, r.wasSuccessful()`:\n\n```\n1 True\n```", "1 True", '''
            import unittest

            def double(n):
                return n * 2

            class TestDouble(unittest.TestCase):
                def test_double(self):
                    self.assertEqual(double(4), 8)

            r = unittest.TestResult()
            unittest.defaultTestLoader.loadTestsFromTestCase(TestDouble).run(r)
            print(r.testsRun, r.wasSuccessful())
        ''', "The method name must start with test; use self.assertEqual.", topic="unittest.TestCase"),
    ],
    tasks=[
        ut("easy", "Your first tests", "Write `TestAdd` with two tests for `add`: two positive numbers, and a negative number. Then call `run_tests(TestAdd)`:",
           "def add(a, b):\n    return a + b\n",
           "class TestAdd(unittest.TestCase):\n    def test_positive(self):\n        self.assertEqual(add(2, 3), 5)\n\n    def test_negative(self):\n        self.assertEqual(add(-1, 4), 3)\n\n\nrun_tests(TestAdd)",
           "2 run, 0 failed", [CATCHES("subtracting", "return a + b", "return a - b"), CATCHES("ignoring b", "return a + b", "return a")],
           ["class TestAdd(unittest.TestCase):", "Each method starts with test and uses self.assertEqual."], ["Exactly two test methods."]),
        ut("easy", "The right assertion", "Write `TestFindUser` with three tests: a known id's name (`assertEqual`), an unknown id gives None (`assertIsNone`), and `\"Bo\"` is in `all_names()` (`assertIn`):",
           "USERS = {1: \"Ana\", 2: \"Bo\"}\n\n\ndef find_user(user_id):\n    return USERS.get(user_id)\n\n\ndef all_names():\n    return list(USERS.values())\n",
           "class TestFindUser(unittest.TestCase):\n    def test_known(self):\n        self.assertEqual(find_user(1), \"Ana\")\n\n    def test_unknown(self):\n        self.assertIsNone(find_user(9))\n\n    def test_names(self):\n        self.assertIn(\"Bo\", all_names())\n\n\nrun_tests(TestFindUser)",
           "3 run, 0 failed", [CATCHES("a wrong default", "USERS.get(user_id)", "USERS.get(user_id, '?')"), CATCHES("keys, not names", "list(USERS.values())", "list(USERS)"), CATCHES("always None", "return USERS.get(user_id)", "return None"),
                              T("specific assertions", "[_calls('assertIsNone') >= 1, _calls('assertIn') >= 1]", [True, True], hidden=True)],
           ["self.assertIsNone(find_user(9))", "self.assertIn(item, items)"], ["Use assertEqual, assertIsNone and assertIn."]),
        ut("easy", "Test for errors", "Write `TestWithdraw` with two tests: a normal withdrawal, and that taking too much raises ValueError (use `with self.assertRaises(ValueError):`):",
           "def withdraw(balance, amount):\n    if amount > balance:\n        raise ValueError(\"not enough money\")\n    return balance - amount\n",
           "class TestWithdraw(unittest.TestCase):\n    def test_normal(self):\n        self.assertEqual(withdraw(100, 30), 70)\n\n    def test_too_much(self):\n        with self.assertRaises(ValueError):\n            withdraw(10, 11)\n\n\nrun_tests(TestWithdraw)",
           "2 run, 0 failed", [CATCHES("no error raised", "raise ValueError(\"not enough money\")", "return 0"), CATCHES("wrong error", "raise ValueError(\"not enough money\")", "raise KeyError(\"x\")"), CATCHES("wrong result", "return balance - amount", "return amount")],
           ["Put the call that should fail inside the with block.", "assertRaises fails the test if nothing is raised."], ["Exactly two test methods."]),
        ut("easy", "Edge cases", "Write `TestLeapYear` with four tests covering every rule: 2024 (leap), 2023 (not), 1900 (not: divisible by 100) and 2000 (leap: divisible by 400):",
           "def is_leap(year):\n    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)\n",
           "class TestLeapYear(unittest.TestCase):\n    def test_divisible_by_four(self):\n        self.assertTrue(is_leap(2024))\n\n    def test_ordinary_year(self):\n        self.assertFalse(is_leap(2023))\n\n    def test_century(self):\n        self.assertFalse(is_leap(1900))\n\n    def test_fourth_century(self):\n        self.assertTrue(is_leap(2000))\n\n\nrun_tests(TestLeapYear)",
           "4 run, 0 failed", [CATCHES("no century rule", "year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)", "year % 4 == 0"), CATCHES("no 400 rule", " or year % 400 == 0", ""), CATCHES("always leap", "return year % 4 == 0 and", "return True or")],
           ["assertTrue for leap years, assertFalse for the others.", "One test per rule, named after the rule."], ["Exactly four test methods."]),
        ut("easy", "Floats in tests", "Write `TestSplitBill` with two tests: splitting 10 between 4 is 2.5, and 0.3 between 3 is **almost** 0.1 (use `assertAlmostEqual`):",
           "def split_bill(total, people):\n    return total / people\n",
           "class TestSplitBill(unittest.TestCase):\n    def test_even_split(self):\n        self.assertEqual(split_bill(10, 4), 2.5)\n\n    def test_small_amounts(self):\n        self.assertAlmostEqual(split_bill(0.3, 3), 0.1)\n\n\nrun_tests(TestSplitBill)",
           "2 run, 0 failed", [CATCHES("whole pounds only", "return total / people", "return total // people"), T("almost equal", "_calls('assertAlmostEqual') >= 1", True, hidden=True)],
           ["0.3 / 3 is 0.09999999999999999.", "assertAlmostEqual compares to 7 decimal places."], ["Use assertAlmostEqual for the second test."]),
        ut("intermediate", "Shared set-up", "Write `TestBasket` with a `setUp` that creates `self.basket` holding tea (2.5) and milk (1.5), and three tests: the total, the count after adding an item, and removing an item:",
           "class Basket:\n    def __init__(self):\n        self.items = {}\n\n    def add(self, name, price):\n        self.items[name] = price\n\n    def remove(self, name):\n        del self.items[name]\n\n    def total(self):\n        return sum(self.items.values())\n",
           "class TestBasket(unittest.TestCase):\n    def setUp(self):\n        self.basket = Basket()\n        self.basket.add(\"tea\", 2.5)\n        self.basket.add(\"milk\", 1.5)\n\n    def test_total(self):\n        self.assertEqual(self.basket.total(), 4.0)\n\n    def test_add(self):\n        self.basket.add(\"jam\", 3)\n        self.assertEqual(len(self.basket.items), 3)\n\n    def test_remove(self):\n        self.basket.remove(\"tea\")\n        self.assertEqual(self.basket.items, {\"milk\": 1.5})\n\n\nrun_tests(TestBasket)",
           "3 run, 0 failed", [CATCHES("counting instead of adding", "sum(self.items.values())", "len(self.items)"), CATCHES("remove does nothing", "del self.items[name]", "pass"), CATCHES("add does nothing", "self.items[name] = price", "pass"), T("setUp", "hasattr(TestBasket, 'setUp') and 'setUp' in vars(TestBasket)", True, hidden=True)],
           ["def setUp(self): runs before every test.", "Each test starts with the same two items."], ["Create the basket only in setUp."]),
        ut("intermediate", "A table of cases", "Write `TestShipping` with **one** test that loops over a list of `(weight, expected)` cases using `self.subTest(weight=weight)`. Cover both sides of each boundary:",
           "def shipping(weight):\n    if weight <= 1:\n        return 3\n    if weight <= 10:\n        return 7\n    return 15\n",
           "class TestShipping(unittest.TestCase):\n    def test_prices(self):\n        cases = [(0.5, 3), (1, 3), (1.1, 7), (10, 7), (10.1, 15), (50, 15)]\n        for weight, expected in cases:\n            with self.subTest(weight=weight):\n                self.assertEqual(shipping(weight), expected)\n\n\nrun_tests(TestShipping)",
           "1 run, 0 failed", [CATCHES("< 1", "weight <= 1:", "weight < 1:"), CATCHES("< 10", "weight <= 10:", "weight < 10:"), CATCHES("a wrong price", "return 15", "return 16"), T("subTest", "_calls('subTest') >= 1", True, hidden=True)],
           ["Include exactly 1 and exactly 10.", "with self.subTest(weight=weight): around the assertion."], ["One test method using subTest."]),
        task("intermediate", "Tests first", "In **test-driven development** you write the tests first. Here are the tests: write `slugify(title)` so that they all pass:\n\n```\n3 run, 0 failed\n```",
             requirements=["Don't change the tests."], constraints=MOD,
             starter=RUNNER + "class TestSlugify(unittest.TestCase):\n    def test_words(self):\n        self.assertEqual(slugify(\"Hello World\"), \"hello-world\")\n\n    def test_punctuation(self):\n        self.assertEqual(slugify(\"What's new, Python?\"), \"whats-new-python\")\n\n    def test_spaces(self):\n        self.assertEqual(slugify(\"  too   many  spaces \"), \"too-many-spaces\")\n\n\nrun_tests(TestSlugify)\n",
             solution=RUNNER + "def slugify(title):\n    kept = \"\".join(ch for ch in title.lower() if ch.isalnum() or ch == \" \")\n    return \"-\".join(kept.split())\n\n\nclass TestSlugify(unittest.TestCase):\n    def test_words(self):\n        self.assertEqual(slugify(\"Hello World\"), \"hello-world\")\n\n    def test_punctuation(self):\n        self.assertEqual(slugify(\"What's new, Python?\"), \"whats-new-python\")\n\n    def test_spaces(self):\n        self.assertEqual(slugify(\"  too   many  spaces \"), \"too-many-spaces\")\n\n\nrun_tests(TestSlugify)",
             out="3 run, 0 failed", tests=[T("more", "[slugify('PEP 8!'), slugify(''), slugify('A & B')]", ["pep-8", "", "a-b"], hidden=True)],
             hints=["Keep letters, digits and spaces; drop the rest.", "split() with no arguments removes extra spaces."]),
        ut("intermediate", "A fake for testing", "`welcome` sends an email, but tests must not send real ones. Write a `FakeMailer` whose `send(to, text)` stores `(to, text)` in `self.sent`, and `TestWelcome` with two tests: the message sent to a user, and that nothing is sent when the email is empty:",
           "def welcome(name, email, mailer):\n    if not email:\n        return False\n    mailer.send(email, f\"Welcome, {name}!\")\n    return True\n",
           "class FakeMailer:\n    def __init__(self):\n        self.sent = []\n\n    def send(self, to, text):\n        self.sent.append((to, text))\n\n\nclass TestWelcome(unittest.TestCase):\n    def setUp(self):\n        self.mailer = FakeMailer()\n\n    def test_sends_message(self):\n        self.assertTrue(welcome(\"Ana\", \"ana@example.com\", self.mailer))\n        self.assertEqual(self.mailer.sent, [(\"ana@example.com\", \"Welcome, Ana!\")])\n\n    def test_no_email(self):\n        self.assertFalse(welcome(\"Bo\", \"\", self.mailer))\n        self.assertEqual(self.mailer.sent, [])\n\n\nrun_tests(TestWelcome)",
           "2 run, 0 failed", [CATCHES("nothing sent", "mailer.send(email, f\"Welcome, {name}!\")", "pass"), CATCHES("wrong text", "Welcome, {name}!", "Hi {name}"), CATCHES("no guard", "if not email:", "if False:"), T("fake", "(lambda m: (m.send('a', 'b'), m.sent)[1])(FakeMailer())", [["a", "b"]], hidden=True)],
           ["The fake has the same method as the real mailer but only remembers.", "Check mailer.sent after calling welcome."], ["No real sending: use FakeMailer."]),
        ut("intermediate", "Mock objects", "`unittest.mock.Mock` makes fakes for you. Write `TestNotifyAll` with two tests for `notify_all`, passing `Mock()` as `send`: check `send.call_count` for two users, and `send.assert_called_once_with(\"Ana\", \"Sale!\")` for one:",
           "from unittest.mock import Mock\n\n\ndef notify_all(users, text, send):\n    for user in users:\n        send(user, text)\n    return len(users)\n",
           "class TestNotifyAll(unittest.TestCase):\n    def test_everyone(self):\n        send = Mock()\n        self.assertEqual(notify_all([\"Ana\", \"Bo\"], \"Sale!\", send), 2)\n        self.assertEqual(send.call_count, 2)\n\n    def test_message(self):\n        send = Mock()\n        notify_all([\"Ana\"], \"Sale!\", send)\n        send.assert_called_once_with(\"Ana\", \"Sale!\")\n\n\nrun_tests(TestNotifyAll)",
           "2 run, 0 failed", [CATCHES("swapped arguments", "send(user, text)", "send(text, user)"), CATCHES("sent twice", "send(user, text)", "send(user, text); send(user, text)"), T("uses Mock", "_calls('Mock') >= 2", True, hidden=True)],
           ["send = Mock() can be called with anything.", "A Mock remembers its calls: call_count, assert_called_once_with."], ["Use Mock."]),
        task("advanced", "Write a test reporter", "Write `report_on(case)` that runs a TestCase and returns a dict of test method names (sorted) to `ok`, `FAIL` or `ERROR`:\n\n```\n{'test_error': 'ERROR', 'test_fail': 'FAIL', 'test_ok': 'ok'}\n```",
             requirements=["Use TestResult's failures and errors."], constraints=MOD,
             starter="import unittest\n\n\nclass Sample(unittest.TestCase):\n    def test_ok(self):\n        self.assertEqual(1, 1)\n\n    def test_fail(self):\n        self.assertEqual(1, 2)\n\n    def test_error(self):\n        int(\"x\")\n",
             solution="import unittest\n\n\nclass Sample(unittest.TestCase):\n    def test_ok(self):\n        self.assertEqual(1, 1)\n\n    def test_fail(self):\n        self.assertEqual(1, 2)\n\n    def test_error(self):\n        int(\"x\")\n\n\ndef report_on(case):\n    names = unittest.defaultTestLoader.getTestCaseNames(case)\n    report = {name: \"ok\" for name in sorted(names)}\n    result = unittest.TestResult()\n    unittest.defaultTestLoader.loadTestsFromTestCase(case).run(result)\n    for test, _ in result.failures:\n        report[test.id().split(\".\")[-1]] = \"FAIL\"\n    for test, _ in result.errors:\n        report[test.id().split(\".\")[-1]] = \"ERROR\"\n    return report\n\n\nprint(report_on(Sample))",
             out="{'test_error': 'ERROR', 'test_fail': 'FAIL', 'test_ok': 'ok'}", tests=[T("another", "report_on(type('X', (unittest.TestCase,), {'test_b': lambda self: None, 'test_a': lambda self: self.fail()}))", {"test_a": "FAIL", "test_b": "ok"}, hidden=True)],
             hints=["getTestCaseNames(case) lists the test methods.", "failures and errors hold (test, report) pairs; test.id() ends with the method name."]),
        ut("advanced", "Testing files safely", "Write `TestNotes` that makes a temporary folder in `setUp` (`tempfile.mkdtemp()`), deletes it in `tearDown` (`shutil.rmtree`), and has three tests: saving then loading gives the same notes, loading a missing file gives `[]`, and saving twice replaces the first notes:",
           "import json\nimport shutil\nimport tempfile\nfrom pathlib import Path\n\n\ndef save_notes(path, notes):\n    Path(path).write_text(json.dumps(notes), encoding=\"utf-8\")\n\n\ndef load_notes(path):\n    if not Path(path).exists():\n        return []\n    return json.loads(Path(path).read_text(encoding=\"utf-8\"))\n",
           "class TestNotes(unittest.TestCase):\n    def setUp(self):\n        self.folder = tempfile.mkdtemp()\n        self.path = Path(self.folder) / \"notes.json\"\n\n    def tearDown(self):\n        shutil.rmtree(self.folder)\n\n    def test_round_trip(self):\n        save_notes(self.path, [\"milk\", \"café\"])\n        self.assertEqual(load_notes(self.path), [\"milk\", \"café\"])\n\n    def test_missing_file(self):\n        self.assertEqual(load_notes(self.path), [])\n\n    def test_replaces(self):\n        save_notes(self.path, [\"old\"])\n        save_notes(self.path, [\"new\"])\n        self.assertEqual(load_notes(self.path), [\"new\"])\n\n\nrun_tests(TestNotes)",
           "3 run, 0 failed", [CATCHES("None for a missing file", "        return []\n", "        return None\n"), CATCHES("nothing saved", "json.dumps(notes)", "json.dumps([])"), T("cleans up", "_calls('rmtree') >= 1 and 'tearDown' in vars(TestNotes)", True, hidden=True)],
           ["Keep the folder in self.folder so tearDown can delete it.", "Every test gets a new, empty folder."], ["Use setUp and tearDown."]),
        ut("advanced", "Cover every branch", "Write `TestTicket` so that every branch and boundary of `ticket_price` is tested. Broken versions with any one rule changed must fail. Use exactly five tests:",
           "def ticket_price(age, member=False, day=\"Mon\"):\n    if age < 0:\n        raise ValueError(\"bad age\")\n    if age < 5:\n        return 0\n    price = 6 if age < 16 else 10\n    if member:\n        price -= 2\n    if day == \"Tue\":\n        price /= 2\n    return price\n",
           "class TestTicket(unittest.TestCase):\n    def test_negative_age(self):\n        with self.assertRaises(ValueError):\n            ticket_price(-1)\n\n    def test_age_boundaries(self):\n        for age, expected in [(0, 0), (4, 0), (5, 6), (15, 6), (16, 10)]:\n            with self.subTest(age=age):\n                self.assertEqual(ticket_price(age), expected)\n\n    def test_member(self):\n        self.assertEqual(ticket_price(30, member=True), 8)\n\n    def test_tuesday(self):\n        self.assertEqual(ticket_price(30, day=\"Tue\"), 5)\n\n    def test_member_on_tuesday(self):\n        self.assertEqual(ticket_price(30, member=True, day=\"Tue\"), 4)\n\n\nrun_tests(TestTicket)",
           "5 run, 0 failed", [CATCHES("0 refused", "if age < 0:", "if age <= 0:"), CATCHES("5 is free", "if age < 5:", "if age <= 5:"), CATCHES("16 is a child", "age < 16", "age <= 16"), CATCHES("member discount", "price -= 2", "price -= 1"), CATCHES("Tuesday", "price /= 2", "price /= 1"), CATCHES("no error", "raise ValueError(\"bad age\")", "pass")],
           ["Test ages 0, 4, 5, 15 and 16.", "Use subTest for the boundaries, then one test per discount and one for both."], ["Exactly five test methods."]),
        task("debugging", "Fix: the test that never runs", "Three tests were written but only one runs, because two method names are wrong. Fix the names (the code is fine):\n\n```\n3 run, 0 failed\n```",
             requirements=["Keep all three checks."], constraints=MOD,
             starter=RUNNER + "class TestStrings(unittest.TestCase):\n    def test_upper(self):\n        self.assertEqual(\"a\".upper(), \"A\")\n\n    def check_strip(self):\n        self.assertEqual(\" a \".strip(), \"a\")\n\n    def Test_split(self):\n        self.assertEqual(\"a b\".split(), [\"a\", \"b\"])\n\n\nrun_tests(TestStrings)\n",
             solution=RUNNER + "class TestStrings(unittest.TestCase):\n    def test_upper(self):\n        self.assertEqual(\"a\".upper(), \"A\")\n\n    def test_strip(self):\n        self.assertEqual(\" a \".strip(), \"a\")\n\n    def test_split(self):\n        self.assertEqual(\"a b\".split(), [\"a\", \"b\"])\n\n\nrun_tests(TestStrings)",
             out="3 run, 0 failed", tests=[T("all kept", "_calls('assertEqual')", 3, hidden=True)], hints=["Which names does unittest look for?", "Names are case-sensitive: test, not Test."]),
        task("debugging", "Fix: what the test found", "The tests are right; the code is wrong. Read the failing test and fix `median`:\n\n```\n3 run, 0 failed\n```",
             requirements=["Don't change the tests."], constraints=MOD,
             starter=RUNNER + "def median(numbers):\n    middle = len(numbers) // 2\n    return numbers[middle]\n\n\nclass TestMedian(unittest.TestCase):\n    def test_odd(self):\n        self.assertEqual(median([1, 2, 9]), 2)\n\n    def test_unsorted(self):\n        self.assertEqual(median([9, 1, 2]), 2)\n\n    def test_even(self):\n        self.assertEqual(median([1, 2, 4, 9]), 3)\n\n\nrun_tests(TestMedian)\n",
             solution=RUNNER + "def median(numbers):\n    ordered = sorted(numbers)\n    middle = len(ordered) // 2\n    if len(ordered) % 2 == 0:\n        return (ordered[middle - 1] + ordered[middle]) / 2\n    return ordered[middle]\n\n\nclass TestMedian(unittest.TestCase):\n    def test_odd(self):\n        self.assertEqual(median([1, 2, 9]), 2)\n\n    def test_unsorted(self):\n        self.assertEqual(median([9, 1, 2]), 2)\n\n    def test_even(self):\n        self.assertEqual(median([1, 2, 4, 9]), 3)\n\n\nrun_tests(TestMedian)",
             out="3 run, 0 failed", tests=[T("more", "[median([5]), median([4, 1]), median([3, 3, 1, 1])]", [5, 2.5, 2.0], hidden=True), T("input unchanged", "(lambda n: (median(n), n)[1])([3, 1, 2])", [3, 1, 2], hidden=True)],
             hints=["test_unsorted: the numbers must be sorted first.", "test_even: average the two middle numbers."]),
        task("real-world", "Test cases from a tester", "A tester types cases for `convert(amount, rate)` as `AMOUNT RATE EXPECTED` until `done`. Print `PASS` or `FAIL: expected X, got Y` (compare to 2 decimal places), then the totals:\n\n```\nCase: 10 1.2 12\nPASS\nCase: 5 0.5 3\nFAIL: expected 3.00, got 2.50\nCase: done\n1 passed, 1 failed\n```",
             requirements=["Write run_case(text) returning (passed, message)."], constraints=MOD + INP, stdin="10 1.2 12\n5 0.5 3\ndone\n",
             starter="def convert(amount, rate):\n    return round(amount * rate, 2)\n",
             solution="def convert(amount, rate):\n    return round(amount * rate, 2)\n\n\ndef run_case(text):\n    amount, rate, expected = (float(part) for part in text.split())\n    actual = convert(amount, rate)\n    if abs(actual - expected) < 0.005:\n        return True, \"PASS\"\n    return False, f\"FAIL: expected {expected:.2f}, got {actual:.2f}\"\n\n\npassed = failed = 0\nwhile True:\n    line = input(\"Case: \").strip()\n    if line == \"done\":\n        break\n    ok, message = run_case(line)\n    print(message)\n    if ok:\n        passed += 1\n    else:\n        failed += 1\nprint(f\"{passed} passed, {failed} failed\")",
             out="Case: 10 1.2 12\nPASS\nCase: 5 0.5 3\nFAIL: expected 3.00, got 2.50\nCase: done\n1 passed, 1 failed", sample_lines=2,
             tests=[T("run_case", "[run_case('0.1 3 0.3'), run_case('1 1 2')]", [[True, "PASS"], [False, "FAIL: expected 2.00, got 1.00"]], hidden=True), T("none", "run_program('done\\n').split(chr(10))[-1]", "0 passed, 0 failed", hidden=True)],
             hints=["Compare floats with abs(a - b) < 0.005.", "Count passes and failures as you go."]),
    ],
    challenge=challenge("Intermediate", "Test the password rules",
        "Write `TestPassword` with exactly four tests that pin down every rule of `is_strong`: a good password, one of exactly 7 characters, one with no digit and one with no capital:\n\n```\n4 run, 0 failed\n```",
        requirements=["Broken versions of is_strong must fail your tests."], constraints=UTRULES,
        starter=RUNNER + "def is_strong(password):\n    return (len(password) >= 8\n            and any(ch.isdigit() for ch in password)\n            and any(ch.isupper() for ch in password))\n",
        solution=RUNNER + "def is_strong(password):\n    return (len(password) >= 8\n            and any(ch.isdigit() for ch in password)\n            and any(ch.isupper() for ch in password))\n\n\nclass TestPassword(unittest.TestCase):\n    def test_strong(self):\n        self.assertTrue(is_strong(\"Tiger123\"))\n\n    def test_too_short(self):\n        self.assertFalse(is_strong(\"Tiger12\"))\n\n    def test_no_digit(self):\n        self.assertFalse(is_strong(\"Tigerlily\"))\n\n    def test_no_capital(self):\n        self.assertFalse(is_strong(\"tiger1234\"))\n\n\nrun_tests(TestPassword)",
        out="4 run, 0 failed", tests=[CATCHES("length 7 allowed", "len(password) >= 8", "len(password) >= 7"), CATCHES("no digit rule", "any(ch.isdigit() for ch in password)", "True"), CATCHES("no capital rule", "any(ch.isupper() for ch in password)", "True"), CATCHES("always weak", "return (len(password) >= 8", "return (False")],
        hints=["Each bad password should break exactly one rule.", "Tiger12 has 7 characters, a digit and a capital."]),
)

OPTS = '["-qq", "-p", "no:cacheprovider", "--tb=no", "-o", "console_output_style=classic"]'

L6 = lesson(
    title="pytest",
    minutes=50,
    objectives=[
        "Write tests as plain functions with assert.",
        "Run pytest and read its report.",
        "Test for errors with pytest.raises.",
        "Run one test on many inputs with parametrize.",
        "Share set-up code with fixtures.",
    ],
    intro=P("""
        **pytest** is the testing tool most Python teams choose. Compared with unittest there's less to write: no classes, no special assertion methods, just functions and `assert`. When a test fails, pytest shows the values involved.

        It isn't part of Python: install it with `pip install pytest`. It's already installed on the course's code runner, and it can run your old `unittest` tests too.
    """),
    definition=P("""
        **pytest** is a third-party testing framework. It:

        - **finds** tests by name: functions starting with `test_` in files named `test_*.py`;
        - **runs** them and explains failures by showing the values in the `assert`;
        - gives you tools: `pytest.raises`, `@pytest.mark.parametrize` and **fixtures**.

        ```
        def test_total():
            assert total([2, 3]) == 5
        ```
    """),
    why=P("""
        - **Less code**: a test can be two lines long.
        - **Clear failures**: `assert 6.0 == 7` shows you both sides.
        - **Powerful**: parametrize and fixtures remove repetition from tests.
        - **Popular**: most open-source Python projects use it, with hundreds of plugins.
    """),
    how=P("""
        1. Install it: `python -m pip install pytest`.
        2. Create `test_shop.py` and import the code you're testing.
        3. Write functions named `test_...` that use `assert`.
        4. Type `pytest` in the terminal (`pytest -v` lists every test).
        5. Use `parametrize` for many inputs and fixtures for shared set-up.
    """),
    syntax=dict(
        code=D('''
            import pytest
            from shop import price_with_vat

            @pytest.fixture
            def prices():
                return [10, 20]

            def test_vat(prices):
                assert price_with_vat(prices[0]) == 12

            @pytest.mark.parametrize("price, expected", [(0, 0), (5, 6)])
            def test_many(price, expected):
                assert price_with_vat(price) == expected

            def test_negative():
                with pytest.raises(ValueError):
                    price_with_vat(-1)
        '''),
        notes=[
            "Needed for fixtures, parametrize and raises.",
            "The code being tested lives in its own file.",
            "A fixture...",
            "...prepares something for tests...",
            "...and returns it.",
            "Ask for the fixture by naming it as an argument.",
            "A plain assert.",
            "Run the next test once per pair.",
            "The names match the string above.",
            "Each pair is a separate test.",
            "Testing an error.",
            "This block must raise ValueError...",
            "...or the test fails.",
        ],
    ),
    explanation=[
        dict(heading="Plain assert tests", body=P("""
            A pytest test is a function whose name starts with `test_`, using ordinary `assert`:

            ```
            def test_slug():
                assert slugify("Hello World") == "hello-world"
            ```

            | unittest | pytest |
            |---|---|
            | `self.assertEqual(a, b)` | `assert a == b` |
            | `self.assertIn(x, items)` | `assert x in items` |
            | `self.assertIsNone(x)` | `assert x is None` |
            | `self.assertAlmostEqual(a, b)` | `assert a == pytest.approx(b)` |

            Don't forget the word `assert`: `add(2, 2) == 5` on its own checks nothing.
        """)),
        dict(heading="Running pytest", body=P("""
            | Command | Does |
            |---|---|
            | `pytest` | run every test in the project |
            | `pytest -v` | show each test's name |
            | `pytest test_shop.py::test_vat` | run one test |
            | `pytest -k vat` | run tests whose name contains "vat" |
            | `pytest -x` | stop at the first failure |

            A failure looks like this:

            ```
            >       assert add_tax(5) == 7
            E       assert 6.0 == 7
            E        +  where 6.0 = add_tax(5)
            ```

            The `>` line is what failed; the `E` lines show the real values. In this lesson's examples a program writes the test file and starts pytest with `pytest.main([...])`; normally you'd just type `pytest`.
        """)),
        dict(heading="pytest.raises", body=P("""
            To check that code raises an error:

            ```
            def test_too_much():
                with pytest.raises(ValueError, match="not enough"):
                    withdraw(10, 50)
            ```

            The test fails if nothing is raised, or a different error is. `match` is a regular expression searched for in the message. Keep only the call that should fail inside the `with` block.
        """)),
        dict(heading="Parametrize", body=P("""
            Run the same test with many inputs:

            ```
            @pytest.mark.parametrize("score, grade", [
                (70, "A"),
                (69, "B"),
                (0, "F"),
            ])
            def test_grade(score, grade):
                assert grade_for(score) == grade
            ```

            Each case is a **separate test**, named `test_grade[70-A]` and so on, so one failure doesn't hide the others. Adding a case is adding a line.
        """)),
        dict(heading="Fixtures", body=P("""
            A **fixture** is a function that prepares something. Tests ask for it by using its name as an argument:

            ```
            @pytest.fixture
            def basket():
                basket = Basket()
                yield basket          # the test runs here
                basket.close()        # clean-up afterwards
            ```

            Each test gets a fresh result. Useful built-in fixtures:

            - `tmp_path`: an empty temporary folder (a Path);
            - `capsys`: what the code printed (`capsys.readouterr().out`);
            - `monkeypatch`: change a variable or setting just for this test.

            Fixtures shared by several files go in `conftest.py`.
        """)),
    ],
    examples=[
        example("Plain functions and assert", f'''
            from pathlib import Path
            import pytest

            Path("test_tax.py").write_text("""
            def add_tax(price):
                return round(price * 1.2, 2)

            def test_ten():
                assert add_tax(10) == 12

            def test_zero():
                assert add_tax(0) == 0
            """)
            options = {OPTS}
            code = pytest.main(options + ["test_tax.py"])
            print("exit code", int(code))
        ''', "..\nexit code 0", [
            "To write the test file.",
            "The testing tool.",
            "Save this text as a test file.",
            "The code being tested...",
            "...",
            "A test is just a function...",
            "...with an assert.",
            "Another test...",
            "...for an edge case.",
            "The end of the file.",
            "Short output, no timings.",
            "Like typing: pytest test_tax.py",
            "Two dots: two passes. Exit code 0 means success.",
        ]),
        example("When a test fails", f'''
            from pathlib import Path
            import pytest

            Path("test_age.py").write_text("""
            def is_adult(age):
                return age > 18

            def test_child():
                assert not is_adult(12)

            def test_eighteen():
                assert is_adult(18) == True
            """)
            options = {OPTS}
            code = pytest.main(options + ["test_age.py"])
            print("exit code", int(code))
        ''', ".F\n=========================== short test summary info ============================\nFAILED test_age.py::test_eighteen - assert False == True\nexit code 1", [
            "To write the file.",
            "The testing tool.",
            "The test file.",
            "A bug:",
            "...> should be >=.",
            "Passes...",
            "...12 isn't adult.",
            "Fails...",
            "...at the boundary.",
            "...",
            "Short output.",
            "Run it: one dot, one F.",
            "The summary names the failing test and shows the values; exit code 1 means failures.",
        ]),
        example("Testing errors", '''
            import pytest

            def withdraw(balance, amount):
                if amount > balance:
                    raise ValueError(f"not enough money: {balance}")
                return balance - amount

            def test_too_much():
                with pytest.raises(ValueError, match="not enough"):
                    withdraw(10, 50)

            test_too_much()
            print("test_too_much passed")
            try:
                with pytest.raises(ValueError):
                    withdraw(100, 50)
            except pytest.fail.Exception as failure:
                print(failure)
        ''', "test_too_much passed\nDID NOT RAISE <class 'ValueError'>", [
            "raises comes from pytest.",
            "The code being tested.",
            "Too much?",
            "Refuse, with a message.",
            "...",
            "The test.",
            "Expect this error with this text in it...",
            "...from this call.",
            "A test is a function, so we can call it directly.",
            "No failure: it passed.",
            "What if nothing is raised?",
            "Expect an error...",
            "...from a call that works.",
            "pytest reports a failure...",
            "...saying exactly what didn't happen.",
        ]),
        example("Many cases with parametrize", f'''
            from pathlib import Path
            import pytest

            Path("test_grade.py").write_text("""
            import pytest

            def grade_for(score):
                return "A" if score >= 70 else "B" if score > 50 else "F"

            @pytest.mark.parametrize("score, grade", [(70, "A"), (69, "B"), (50, "B"), (49, "F")])
            def test_grade(score, grade):
                assert grade_for(score) == grade
            """)
            options = {OPTS}
            pytest.main(options + ["test_grade.py"])
        ''', "..F.\n=========================== short test summary info ============================\nFAILED test_grade.py::test_grade[50-B] - AssertionError: assert 'F' == 'B'", [
            "To write the file.",
            "The tool.",
            "The test file.",
            "parametrize needs pytest.",
            "There's a bug at 50...",
            "...> 50 should be >= 50.",
            "Four cases: (score, expected grade).",
            "One test function...",
            "...run four times.",
            "...",
            "Short output.",
            "The name test_grade[50-B] shows exactly which case failed.",
        ]),
        example("Fixtures", f'''
            from pathlib import Path
            import pytest

            Path("test_notes.py").write_text("""
            import pytest

            @pytest.fixture
            def notes():
                return ["milk", "bread"]

            def test_append(notes):
                notes.append("jam")
                assert len(notes) == 3

            def test_fresh(notes):
                assert notes == ["milk", "bread"]

            def test_file(tmp_path, notes):
                path = tmp_path / "notes.txt"
                path.write_text(",".join(notes))
                assert path.read_text() == "milk,bread"
            """)
            options = {OPTS}
            print("exit code", int(pytest.main(options + ["test_notes.py"])))
        ''', "...\nexit code 0", [
            "To write the file.",
            "The tool.",
            "The test file.",
            "Fixtures need pytest.",
            "Mark the function as a fixture.",
            "Its name is how tests ask for it.",
            "What tests receive.",
            "An argument called notes: pytest runs the fixture.",
            "Change the list...",
            "...",
            "This test gets a new list...",
            "...unaffected by the first test.",
            "tmp_path is built in: a temporary folder.",
            "A file inside it...",
            "...",
            "...no mess left behind.",
            "...",
            "Short output.",
            "Three passes.",
        ]),
    ],
    applications=[
        dict(title="Open source", body="Projects from Flask to pandas test themselves with pytest."),
        dict(title="Pull requests", body="GitHub Actions runs pytest on every change and blocks failures."),
        dict(title="Data checks", body="Parametrized tests check many input files or formats."),
        dict(title="Coverage", body="The pytest-cov plugin shows which lines no test runs."),
    ],
    comparison=dict(
        title="unittest and pytest",
        intro="Both are widely used; pytest can run unittest tests too.",
        columns=["", "unittest", "pytest"],
        rows=[
            ["Installation", "built in", "pip install pytest"],
            ["A test is", "a method in a TestCase", "a function"],
            ["Checks", "self.assertEqual(a, b)", "assert a == b"],
            ["Set-up", "setUp / tearDown", "fixtures"],
            ["Many cases", "subTest", "parametrize"],
            ["Errors", "assertRaises", "pytest.raises"],
        ],
    ),
    mistakes=[
        mistake("Forgetting assert", '''
            def test_add():
                add(2, 2) == 5        # checks nothing: always passes
        ''', '''
            def test_add():
                assert add(2, 2) == 4
        ''', "Without assert the comparison is thrown away."),
        mistake("Calling the fixture yourself", '''
            def test_total():
                assert total(basket()) == 5
        ''', '''
            def test_total(basket):
                assert total(basket) == 5
        ''', "Ask for a fixture by naming it as an argument."),
        mistake("Sharing data between tests", '''
            items = []                 # test order now matters
            def test_add():
                items.append(1)
        ''', '''
            @pytest.fixture
            def items():
                return []
        ''', "A fixture gives each test a fresh copy."),
        mistake("Too much inside pytest.raises", '''
            with pytest.raises(ValueError):
                account = make_account()
                account.withdraw(500)
        ''', '''
            account = make_account()
            with pytest.raises(ValueError):
                account.withdraw(500)
        ''', "An unexpected ValueError from the set-up would hide the real problem."),
    ],
    best=[
        "Name tests after behaviour: test_empty_basket_is_free.",
        "Use one parametrized test instead of many copies.",
        "Put shared set-up in fixtures, not global variables.",
        "Use tmp_path for files and pytest.approx for floats.",
        "Check that a new test can fail: break the code and watch it.",
    ],
    summary=[
        "pytest finds test_ functions and checks plain assert statements.",
        "Run pytest in the terminal; failures show the actual values.",
        "pytest.raises checks for errors, with match for the message.",
        "parametrize runs one test on many inputs as separate tests.",
        "Fixtures provide fresh set-up; tmp_path, capsys and monkeypatch are built in.",
    ],
    quiz=[
        output('''
            import pytest
            def test_int():
                with pytest.raises(ValueError):
                    int("x")
                print("raised")
            test_int()
        ''', ["raised", "ValueError", "DID NOT RAISE"], 0, "The error is expected, so the test carries on.",
            whys={1: "pytest.raises catches it.", 2: "int('x') does raise ValueError."}, topic="pytest.raises"),
        output('''
            import pytest
            print(0.1 + 0.2 == 0.3, 0.1 + 0.2 == pytest.approx(0.3))
        ''', ["False True", "True True", "False False"], 0, "approx allows for tiny rounding errors.",
            whys={1: "0.1 + 0.2 is 0.30000000000000004.", 2: "approx makes it equal."}, topic="Plain assert tests"),
        choice("Which function will pytest run as a test in `test_shop.py`?", ["def test_total():", "def total_test():", "def check_total():", "def Total():"], 0,
               "Names must start with test.", whys={1: "test must come first.", 2: "It doesn't start with test.", 3: "It doesn't start with test."}, topic="Running pytest"),
        choice("What does `pytest -k login` do?", ["Runs only tests whose names contain login", "Logs you in", "Deletes login tests", "Stops at the first failure"], 0,
               "-k filters by name.", whys={1: "It's only a filter.", 2: "It selects tests.", 3: "That's -x."}, topic="Running pytest"),
        choice("A parametrized test has 5 cases and one fails. What does pytest report?", ["4 passed, 1 failed", "1 failed", "Nothing", "5 failed"], 0,
               "Each case is a separate test.", whys={1: "The passing cases count too.", 2: "Failures are always reported.", 3: "Only one case failed."}, topic="Parametrize"),
        choice("How does a test get a fixture's value?", ["By naming the fixture as an argument", "By calling the fixture", "By importing it", "With self.fixture"], 0,
               "pytest matches the argument name.", whys={1: "Calling a fixture directly is an error.", 2: "pytest supplies it.", 3: "pytest tests don't need classes."}, topic="Fixtures"),
        error('''
            import pytest
            def double(n):
                return n + n
            assert double(3) == 6
            assert double("3") == 6
        ''', 4, "double('3') is '33', not 6, so this assert fails.", raises="AssertionError", topic="Plain assert tests"),
        blanks("Complete the code so it prints `ok`.", '''
            import pytest
            with pytest.___(KeyError):
                {}["x"]
            ___ 1.1 + 2.2 == pytest.approx(3.3)
            print("ok")
        ''', ["raises", "assert", "error", "check"], ["raises", "assert"], "raises expects the error; assert checks the comparison.", expect="ok", topic="pytest.raises"),
        match([["tmp_path", "A temporary folder"], ["capsys", "What the code printed"], ["monkeypatch", "Change something for one test"], ["conftest.py", "Fixtures shared by several files"]],
              prompt="Match each pytest name to its use.", topic="Fixtures"),
        arrange("Arrange the lines so the test runs and the program prints `passed`.", ["def initials(name):", "    return \"\".join(word[0] for word in name.split())", "def test_initials():", "    assert initials(\"Ada Lovelace\") == \"AL\"", "test_initials()", "print(\"passed\")"],
                "The code, the test, then run it.", expect="passed", topic="Plain assert tests"),
        write("Write `triple(n)` and a pytest-style test `test_triple()` with a plain assert that `triple(3)` is 9. Call the test, then print `passed`:\n\n```\npassed\n```", "passed", '''
            def triple(n):
                return n * 3

            def test_triple():
                assert triple(3) == 9

            test_triple()
            print("passed")
        ''', "A pytest test is an ordinary function with an assert.", topic="Plain assert tests"),
    ],
    tasks=[
        pt("easy", "Plain assert", "Write at least two pytest tests for `initials`: a normal name, and a name in lower case (the initials are capitals).",
           "def initials(name):\n    return \"\".join(word[0].upper() for word in name.split())",
           "def test_two_words():\n    assert initials(\"Ada Lovelace\") == \"AL\"\n\n\ndef test_lower_case():\n    assert initials(\"grace hopper\") == \"GH\"",
           [PASSES(2), CATCHES("no capitals", ".upper()", ""), CATCHES("last letters", "word[0]", "word[-1]")],
           ["def test_something(): with an assert inside.", "assert initials('grace hopper') == 'GH'"], ["At least 2 tests."], imp=False),
        pt("easy", "Expect an error", "Write at least two tests for `parse_age`: a valid age, and that a negative age raises ValueError with `negative` in the message (`match=`).",
           "def parse_age(text):\n    age = int(text)\n    if age < 0:\n        raise ValueError(\"age can't be negative\")\n    return age",
           "def test_valid():\n    assert parse_age(\"42\") == 42\n\n\ndef test_negative():\n    with pytest.raises(ValueError, match=\"negative\"):\n        parse_age(\"-1\")",
           [PASSES(2), CATCHES("no error", "raise ValueError(\"age can't be negative\")", "return 0"), CATCHES("wrong message", "age can't be negative", "oops"), CATCHES("wrong value", "    return age", "    return text")],
           ["with pytest.raises(ValueError, match='negative'):", "Put only the failing call inside the with block."], ["Use pytest.raises with match."]),
        pt("easy", "Many inputs", "Write **one** parametrized test for `size_of` covering at least four cases, including both sides of each boundary.",
           "def size_of(count):\n    if count < 10:\n        return \"small\"\n    if count < 100:\n        return \"medium\"\n    return \"large\"",
           "@pytest.mark.parametrize(\"count, expected\", [\n    (9, \"small\"), (10, \"medium\"), (99, \"medium\"), (100, \"large\"),\n])\ndef test_size(count, expected):\n    assert size_of(count) == expected",
           [PASSES(4), CATCHES("10 is small", "count < 10:", "count <= 10:"), CATCHES("100 is medium", "count < 100:", "count <= 100:"), T("parametrized", "'parametrize' in _SOURCE", True, hidden=True)],
           ["@pytest.mark.parametrize('count, expected', [...])", "Test 9, 10, 99 and 100."], ["Use @pytest.mark.parametrize."]),
        pt("easy", "A fixture", "Write a fixture `scores` that returns `{\"Ana\": 8, \"Bo\": 5}` and at least two tests that use it: `best(scores)` is `Ana`, and `add_point(scores, \"Bo\")` makes Bo's score 6.",
           "def best(scores):\n    return max(scores, key=scores.get)\n\n\ndef add_point(scores, name):\n    scores[name] += 1",
           "@pytest.fixture\ndef scores():\n    return {\"Ana\": 8, \"Bo\": 5}\n\n\ndef test_best(scores):\n    assert best(scores) == \"Ana\"\n\n\ndef test_add_point(scores):\n    add_point(scores, \"Bo\")\n    assert scores[\"Bo\"] == 6",
           [PASSES(2), CATCHES("worst, not best", "return max(", "return min("), CATCHES("two points", "scores[name] += 1", "scores[name] += 2"), T("fixture", "'fixture' in _SOURCE", True, hidden=True)],
           ["@pytest.fixture above def scores():", "Tests take scores as an argument."], ["Use @pytest.fixture."]),
        pt("easy", "Approximately equal", "Write at least two tests for `average` using `pytest.approx` where the result isn't exact, such as the average of 0.1, 0.2 and 0.3.",
           "def average(numbers):\n    return sum(numbers) / len(numbers)",
           "def test_whole_numbers():\n    assert average([2, 4]) == 3\n\n\ndef test_decimals():\n    assert average([0.1, 0.2, 0.3]) == pytest.approx(0.2)",
           [PASSES(2), CATCHES("whole numbers only", "/ len(numbers)", "// len(numbers)"), T("approx", "_calls('approx') >= 1", True, hidden=True)],
           ["assert average([...]) == pytest.approx(0.2)", "The sum 0.1 + 0.2 + 0.3 is 0.6000000000000001."], ["Use pytest.approx."]),
        pt("intermediate", "Temporary files", "Write at least two tests for `count_lines` using the built-in `tmp_path` fixture: a file with three lines, one of them blank (blank lines don't count), and an empty file.",
           "def count_lines(path):\n    with open(path, encoding=\"utf-8\") as file:\n        return sum(1 for line in file if line.strip())",
           "def test_ignores_blank_lines(tmp_path):\n    path = tmp_path / \"notes.txt\"\n    path.write_text(\"one\\n\\ntwo\\n\", encoding=\"utf-8\")\n    assert count_lines(path) == 2\n\n\ndef test_empty_file(tmp_path):\n    path = tmp_path / \"empty.txt\"\n    path.write_text(\"\", encoding=\"utf-8\")\n    assert count_lines(path) == 0",
           [PASSES(2), CATCHES("counts blank lines", " if line.strip()", ""), CATCHES("one too many", "return sum(1 for line", "return 1 + sum(1 for line"), T("tmp_path", "'tmp_path' in _SOURCE", True, hidden=True)],
           ["path = tmp_path / 'notes.txt'", "path.write_text('one\\n\\ntwo\\n')"], ["Use tmp_path."], imp=False),
        pt("intermediate", "Test what's printed", "Write at least two tests for `greet` using `capsys`: `greet(\"Ana\")` prints `Hello, Ana!`, and an empty name prints `Hello, stranger!`.",
           "def greet(name):\n    print(f\"Hello, {name or 'stranger'}!\")",
           "def test_name(capsys):\n    greet(\"Ana\")\n    assert capsys.readouterr().out == \"Hello, Ana!\\n\"\n\n\ndef test_empty_name(capsys):\n    greet(\"\")\n    assert capsys.readouterr().out == \"Hello, stranger!\\n\"",
           [PASSES(2), CATCHES("no default", "{name or 'stranger'}", "{name}"), CATCHES("wrong greeting", "Hello, {", "Hi, {"), T("capsys", "'capsys' in _SOURCE", True, hidden=True)],
           ["Call greet, then read capsys.readouterr().out.", "print adds a newline at the end."], ["Use capsys."], imp=False),
        pt("intermediate", "Change a setting for one test", "`mode()` reads an environment variable. Write at least two tests using `monkeypatch`: with `APP_MODE` set to `test` (`monkeypatch.setenv`), and with it removed (`monkeypatch.delenv(..., raising=False)`), when the answer is `production`.",
           "import os\n\n\ndef mode():\n    return os.environ.get(\"APP_MODE\", \"production\")",
           "def test_from_environment(monkeypatch):\n    monkeypatch.setenv(\"APP_MODE\", \"test\")\n    assert mode() == \"test\"\n\n\ndef test_default(monkeypatch):\n    monkeypatch.delenv(\"APP_MODE\", raising=False)\n    assert mode() == \"production\"",
           [PASSES(2), CATCHES("ignores the variable", "os.environ.get(\"APP_MODE\", \"production\")", "\"production\""), CATCHES("wrong default", "\"APP_MODE\", \"production\")", "\"APP_MODE\", \"debug\")"), T("monkeypatch", "_calls('setenv') >= 1", True, hidden=True)],
           ["monkeypatch.setenv(name, value) is undone after the test.", "raising=False: don't complain if it isn't set."], ["Use monkeypatch."], imp=False),
        pt("intermediate", "FizzBuzz, fully tested", "Write one parametrized test for `fizzbuzz` with at least five cases, so that any change to the rules is noticed.",
           "def fizzbuzz(n):\n    if n % 15 == 0:\n        return \"FizzBuzz\"\n    if n % 3 == 0:\n        return \"Fizz\"\n    if n % 5 == 0:\n        return \"Buzz\"\n    return str(n)",
           "@pytest.mark.parametrize(\"n, expected\", [\n    (1, \"1\"), (3, \"Fizz\"), (5, \"Buzz\"), (15, \"FizzBuzz\"), (30, \"FizzBuzz\"), (7, \"7\"),\n])\ndef test_fizzbuzz(n, expected):\n    assert fizzbuzz(n) == expected",
           [PASSES(5), CATCHES("no FizzBuzz", "n % 15 == 0", "False"), CATCHES("no Fizz", "n % 3 == 0", "False"), CATCHES("no Buzz", "n % 5 == 0", "False"), CATCHES("numbers, not text", "return str(n)", "return n")],
           ["Cover each branch: a plain number, 3, 5 and 15.", "The expected value for 1 is the string '1'."], ["Use parametrize."]),
        pt("intermediate", "Several errors", "Write a parametrized test that checks `parse_time` raises ValueError for at least three bad inputs, and another test for good input.",
           "def parse_time(text):\n    hours, minutes = text.split(\":\")\n    hours, minutes = int(hours), int(minutes)\n    if not (0 <= hours < 24 and 0 <= minutes < 60):\n        raise ValueError(\"out of range\")\n    return hours * 60 + minutes",
           "def test_good():\n    assert parse_time(\"01:30\") == 90\n    assert parse_time(\"23:59\") == 1439\n\n\n@pytest.mark.parametrize(\"text\", [\"24:00\", \"10:60\", \"ten:00\", \"1000\"])\ndef test_bad(text):\n    with pytest.raises(ValueError):\n        parse_time(text)",
           [PASSES(4), CATCHES("24:00 allowed", "hours < 24", "hours <= 24"), CATCHES("10:60 allowed", "minutes < 60", "minutes <= 60"), CATCHES("wrong sum", "hours * 60 + minutes", "hours * 60")],
           ["Test just outside each limit: 24:00 and 10:60.", "parametrize with a single name: 'text'."], ["Use parametrize with pytest.raises."]),
        pt("advanced", "Set up and clean up", "Write a fixture `store` that creates `Store()`, calls `open()`, **yields** it, and calls `close()` afterwards. Write at least two tests with it: saving then reading a value, and that a missing key gives None. Every opened store must be closed.",
           "class Store:\n    log = []\n\n    def __init__(self):\n        self.data = None\n\n    def open(self):\n        self.data = {}\n        Store.log.append(\"open\")\n\n    def close(self):\n        Store.log.append(\"close\")\n\n    def put(self, key, value):\n        self.data[key] = value\n\n    def get(self, key):\n        return self.data.get(key)",
           "@pytest.fixture\ndef store():\n    store = Store()\n    store.open()\n    yield store\n    store.close()\n\n\ndef test_round_trip(store):\n    store.put(\"a\", 1)\n    assert store.get(\"a\") == 1\n\n\ndef test_missing(store):\n    assert store.get(\"nope\") is None",
           [PASSES(2), CATCHES("put does nothing", "self.data[key] = value", "pass"), CATCHES("error for missing", "self.data.get(key)", "self.data[key]"),
            T("closed after each test", "_pytest(_SOURCE + '\\n\\ndef test_zz_closed():\\n    assert Store.log.count(\"open\") == Store.log.count(\"close\") >= 2\\n', 'test_closed.py')['test_zz_closed']", "passed", hidden=True)],
           ["Code after yield runs when the test has finished.", "yield store instead of return store."], ["The fixture uses yield."]),
        pt("advanced", "A factory fixture", "Sometimes tests need several slightly different objects. Write a fixture `make_user` that returns a **function** `make(name=\"Ana\", age=30)` building a user dict, and at least three tests of `can_vote` and `oldest` that use it.",
           "def can_vote(user):\n    return user[\"age\"] >= 18\n\n\ndef oldest(users):\n    return max(users, key=lambda user: user[\"age\"])[\"name\"]",
           "@pytest.fixture\ndef make_user():\n    def make(name=\"Ana\", age=30):\n        return {\"name\": name, \"age\": age}\n    return make\n\n\ndef test_eighteen_can_vote(make_user):\n    assert can_vote(make_user(age=18))\n\n\ndef test_seventeen_cannot(make_user):\n    assert not can_vote(make_user(age=17))\n\n\ndef test_oldest(make_user):\n    assert oldest([make_user(), make_user(\"Bo\", 52), make_user(\"Cy\", 9)]) == \"Bo\"",
           [PASSES(3), CATCHES("18 refused", "user[\"age\"] >= 18", "user[\"age\"] > 18"), CATCHES("17 allowed", "user[\"age\"] >= 18", "user[\"age\"] >= 17"), CATCHES("youngest", "max(users", "min(users"), T("factory", "'make_user' in _SOURCE and 'fixture' in _SOURCE", True, hidden=True)],
           ["The fixture defines an inner function and returns it.", "Tests call make_user(age=17)."], ["The fixture returns a function."]),
        task("advanced", "Code from tests", "These pytest tests describe `to_roman(number)` for 1 to 3999. Write the function so they all pass.",
             requirements=["Don't change the tests."], constraints=MOD, examples=PTEX,
             starter="import pytest\n\n\n@pytest.mark.parametrize(\"number, roman\", [\n    (1, \"I\"), (3, \"III\"), (4, \"IV\"), (9, \"IX\"), (14, \"XIV\"),\n    (40, \"XL\"), (90, \"XC\"), (400, \"CD\"), (1994, \"MCMXCIV\"), (3999, \"MMMCMXCIX\"),\n])\ndef test_roman(number, roman):\n    assert to_roman(number) == roman\n\n\n@pytest.mark.parametrize(\"number\", [0, -5, 4000])\ndef test_out_of_range(number):\n    with pytest.raises(ValueError, match=\"1 to 3999\"):\n        to_roman(number)\n",
             solution="import pytest\n\nNUMERALS = [(1000, \"M\"), (900, \"CM\"), (500, \"D\"), (400, \"CD\"), (100, \"C\"), (90, \"XC\"),\n            (50, \"L\"), (40, \"XL\"), (10, \"X\"), (9, \"IX\"), (5, \"V\"), (4, \"IV\"), (1, \"I\")]\n\n\ndef to_roman(number):\n    if not 1 <= number <= 3999:\n        raise ValueError(\"use 1 to 3999\")\n    result = \"\"\n    for value, letters in NUMERALS:\n        while number >= value:\n            result += letters\n            number -= value\n    return result\n\n\n@pytest.mark.parametrize(\"number, roman\", [\n    (1, \"I\"), (3, \"III\"), (4, \"IV\"), (9, \"IX\"), (14, \"XIV\"),\n    (40, \"XL\"), (90, \"XC\"), (400, \"CD\"), (1994, \"MCMXCIV\"), (3999, \"MMMCMXCIX\"),\n])\ndef test_roman(number, roman):\n    assert to_roman(number) == roman\n\n\n@pytest.mark.parametrize(\"number\", [0, -5, 4000])\ndef test_out_of_range(number):\n    with pytest.raises(ValueError, match=\"1 to 3999\"):\n        to_roman(number)",
             tests=[PASSES(13), T("others", "[to_roman(n) for n in (2, 58, 444, 2026)]", ["II", "LVIII", "CDXLIV", "MMXXVI"], hidden=True), T("message", "'1 to 3999' in (_message(to_roman, 0) or '')", True, hidden=True)],
             hints=["Include the two-letter values such as 900 → CM in your table.", "Take away the biggest value that fits, again and again."]),
        task("debugging", "Fix: the test that checks nothing", "These tests pass even when `total` is broken: one forgets `assert`, the other compares the result with itself. Fix both so they really check that the total of 2 and 3 is 5, and of nothing is 0.",
             requirements=["Keep both tests."], constraints=PTRULES, examples=PTEX,
             starter="def total(numbers):\n    return sum(numbers)\n\n\ndef test_total():\n    total([2, 3]) == 5\n\n\ndef test_empty():\n    assert total([]) == total([])\n",
             solution="def total(numbers):\n    return sum(numbers)\n\n\ndef test_total():\n    assert total([2, 3]) == 5\n\n\ndef test_empty():\n    assert total([]) == 0",
             tests=[PASSES(2), T("test_total checks", "_pytest(_SOURCE.replace('return sum(numbers)', 'return sum(numbers) + 1'), 'test_fix1.py')", {"test_total": "failed", "test_empty": "failed"}, hidden=True)],
             hints=["A comparison without assert is thrown away.", "Write the expected value (0) yourself."]),
        task("debugging", "Fix: tests that affect each other", "The second test fails because both share one global list. Replace the global with a **fixture** called `queue` so every test starts with an empty list.",
             requirements=["Use a fixture; no global list."], constraints=MOD, examples=PTEX,
             starter="import pytest\n\nqueue = []\n\n\ndef join(queue, name):\n    queue.append(name)\n    return len(queue)\n\n\ndef test_first():\n    assert join(queue, \"Ana\") == 1\n\n\ndef test_second():\n    assert join(queue, \"Bo\") == 1\n",
             solution="import pytest\n\n\n@pytest.fixture\ndef queue():\n    return []\n\n\ndef join(queue, name):\n    queue.append(name)\n    return len(queue)\n\n\ndef test_first(queue):\n    assert join(queue, \"Ana\") == 1\n\n\ndef test_second(queue):\n    assert join(queue, \"Bo\") == 1",
             tests=[PASSES(2), T("a fixture", "'fixture' in _SOURCE and 'queue' not in _assigned()", True, hidden=True), CATCHES("join adds twice", "queue.append(name)", "queue.extend([name, name])")],
             hints=["@pytest.fixture above def queue(): return []", "Add queue as an argument to both tests."]),
        pt("real-world", "Test a price parser", "A shop's import tool relies on `parse_price`. Write a full test suite (at least six tests, counting parametrized cases) covering plain prices, the £ sign, commas, spaces, `free`, and errors for empty and negative prices. Seven broken versions must all be caught.",
           "def parse_price(text):\n    \"\"\"Return the price in pence.\"\"\"\n    text = text.strip().lower()\n    if text == \"free\":\n        return 0\n    text = text.replace(\"£\", \"\").replace(\",\", \"\")\n    if not text:\n        raise ValueError(\"no price\")\n    pence = round(float(text) * 100)\n    if pence < 0:\n        raise ValueError(\"negative price\")\n    return pence",
           "@pytest.mark.parametrize(\"text, pence\", [\n    (\"2.50\", 250), (\"£3\", 300), (\"£1,250.99\", 125099), (\"  4.10 \", 410), (\"FREE\", 0), (\"free\", 0), (\"0.29\", 29),\n])\ndef test_good_prices(text, pence):\n    assert parse_price(text) == pence\n\n\ndef test_empty():\n    with pytest.raises(ValueError, match=\"no price\"):\n        parse_price(\"  \")\n\n\ndef test_negative():\n    with pytest.raises(ValueError, match=\"negative\"):\n        parse_price(\"-1\")",
           [PASSES(6), CATCHES("no £", ".replace(\"£\", \"\")", ""), CATCHES("no commas", ".replace(\",\", \"\")", ""), CATCHES("FREE in capitals", ".lower()", ""), CATCHES("free costs 1p", "        return 0", "        return 1"), CATCHES("negatives allowed", "if pence < 0:", "if False:"), CATCHES("empty message", "\"no price\"", "\"?\""), CATCHES("pounds, not pence", "float(text) * 100", "float(text)")],
           ["A parametrized test handles all the good prices.", "Check the messages with match= so each error is the right one."], ["At least 6 tests, using parametrize and pytest.raises."]),
    ],
    challenge=challenge("Intermediate", "Test a stack",
        "Write a pytest suite for `Stack` with a fixture and at least four tests: a new stack is empty, push then pop returns the last item, `peek` doesn't remove it, and popping an empty stack raises IndexError. Broken versions must be caught.",
        requirements=["Use a fixture and pytest.raises."], constraints=PTRULES, examples=PTEX,
        starter="import pytest\n\n\nclass Stack:\n    def __init__(self):\n        self.items = []\n\n    def push(self, item):\n        self.items.append(item)\n\n    def pop(self):\n        if not self.items:\n            raise IndexError(\"empty stack\")\n        return self.items.pop()\n\n    def peek(self):\n        return self.items[-1]\n\n    def __len__(self):\n        return len(self.items)\n",
        solution="import pytest\n\n\nclass Stack:\n    def __init__(self):\n        self.items = []\n\n    def push(self, item):\n        self.items.append(item)\n\n    def pop(self):\n        if not self.items:\n            raise IndexError(\"empty stack\")\n        return self.items.pop()\n\n    def peek(self):\n        return self.items[-1]\n\n    def __len__(self):\n        return len(self.items)\n\n\n@pytest.fixture\ndef stack():\n    return Stack()\n\n\ndef test_new_stack_is_empty(stack):\n    assert len(stack) == 0\n\n\ndef test_last_in_first_out(stack):\n    stack.push(1)\n    stack.push(2)\n    assert stack.pop() == 2\n    assert stack.pop() == 1\n\n\ndef test_peek_keeps_the_item(stack):\n    stack.push(1)\n    stack.push(7)\n    assert stack.peek() == 7\n    assert len(stack) == 2\n\n\ndef test_pop_empty(stack):\n    with pytest.raises(IndexError, match=\"empty stack\"):\n        stack.pop()",
        tests=[PASSES(4), CATCHES("a queue, not a stack", "return self.items.pop()", "return self.items.pop(0)"), CATCHES("peek removes", "return self.items[-1]", "return self.items.pop(-1)"), CATCHES("wrong peek", "return self.items[-1]", "return self.items[0]"), CATCHES("wrong error", "raise IndexError(\"empty stack\")", "return None"), CATCHES("wrong length", "return len(self.items)", "return len(self.items) + 1")],
        hints=["@pytest.fixture def stack(): return Stack()", "After peek, check the length hasn't changed."]),
)

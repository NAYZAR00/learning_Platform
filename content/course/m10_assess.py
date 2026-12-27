"""Module 10 assessments: the exam pool, the practical programming test and the module project.

Each exam attempt draws EXAM_SIZE questions from EXAM, spread across the
lessons; `lesson` says which lesson a question tests (for weak-topic reports)."""
from lib import *

EXAM_SIZE = 20

def q(lesson, question):
    question["lesson"] = lesson
    return question

EXAM = [
    # ---- Lesson 1: Syntax errors
    q(1, choice("When does Python report a syntax error?", ["Before any line of the program runs", "Only when the bad line is reached", "After the program finishes", "Never: it skips the line"], 0,
        "Python checks the whole file's grammar first.",
        whys={1: "That's a runtime error.", 2: "Nothing runs at all.", 3: "Python never skips bad syntax."}, topic="What a syntax error is")),
    q(1, error('''
        age = 14
        if age > 12
            print("teen")
    ''', 1, "The if line is missing its colon.", raises="SyntaxError", topic="Common syntax errors")),
    q(1, error('''
        def greet():
        print("hi")

        greet()
    ''', 1, "The function body must be indented.", raises="IndentationError", topic="Indentation errors")),
    q(1, blanks("Fix the line so it prints `Hello Ana`.", '''
        name = "Ana"
        print("Hello" ___ name___
    ''', [",", ")", "(", ";"], [",", ")"], "A comma between the values and a closing bracket.", expect="Hello Ana", topic="Fixing syntax errors")),
    # ---- Lesson 2: Runtime errors
    q(2, output('''
        print("one")
        print("two")
        x = int("three")
        print("four")
    ''', ["one\ntwo", "one\ntwo\nfour", "Nothing is printed"], 0, "Lines run until the error, then the program stops.",
        whys={1: "The error stops the program before four.", 2: "It's a runtime error, so earlier lines run."}, topic="What a runtime error is")),
    q(2, error('''
        scores = [70, 85, 90]
        print(scores[3])
    ''', 1, "Index 3 doesn't exist: the last index is 2.", raises="IndexError", topic="Common exception types")),
    q(2, error('''
        ages = {"Ana": 14}
        print(ages["Ben"])
    ''', 1, "There's no key \"Ben\".", raises="KeyError", topic="Common exception types")),
    q(2, error('''
        total = "Score: " + 10
        print(total)
    ''', 0, "You can't add text and a number.", raises="TypeError", topic="Common exception types")),
    q(2, match([["ValueError", "int(\"abc\")"], ["ZeroDivisionError", "5 / 0"], ["NameError", "a misspelt variable"], ["IndexError", "[1, 2][9]"]],
        prompt="Match each exception to code that causes it.", topic="Common exception types")),
    # ---- Lesson 3: Logical errors
    q(3, output('''
        def average(a, b):
            return a + b / 2

        print(average(6, 10))
    ''', ["11.0", "8.0", "8"], 0, "Division happens first: 6 + 5.0.",
        whys={1: "That needs brackets: (a + b) / 2.", 2: "/ always gives a float."}, topic="Common logical errors")),
    q(3, output('''
        total = 0
        for n in [2, 4, 6]:
            total = n
        print(total)
    ''', ["6", "12", "0"], 0, "= replaces the value each time.",
        whys={1: "That would need +=.", 2: "total ends as the last value."}, topic="Common logical errors")),
    q(3, choice("Which input is most useful for testing `passed(mark)` where 40 or more passes?", ["40", "75", "100", "10"], 0,
        "Boundaries reveal < versus <= mistakes.",
        whys={1: "A typical value rarely finds the bug.", 2: "Far from the boundary.", 3: "Far from the boundary."}, topic="Testing with known answers")),
    q(3, choice("What makes a logical error hard to find?", ["There's no error message", "Python refuses to run", "The traceback is too long", "It only happens with input()"], 0,
        "The program runs; the answer is just wrong.",
        whys={1: "That's a syntax error.", 2: "There is no traceback.", 3: "It can happen anywhere."}, topic="What a logical error is")),
    # ---- Lesson 4: try-except
    q(4, output('''
        try:
            print("A")
            n = int("x")
            print("B")
        except ValueError:
            print("C")
        print("D")
    ''', ["A\nC\nD", "A\nB\nC\nD", "C\nD"], 0, "The error skips B; the handler prints C; D runs afterwards.",
        whys={1: "B comes after the failing line.", 2: "A runs before the error."}, topic="The try statement")),
    q(4, error('''
        try:
            x = 10 / 0
        except ValueError:
            x = 0
        print(x)
    ''', 1, "ZeroDivisionError doesn't match except ValueError.", raises="ZeroDivisionError", topic="Catching a specific exception")),
    q(4, output('''
        try:
            int("7.5")
        except ValueError as e:
            print(type(e).__name__)
    ''', ["ValueError", "TypeError", "7.5"], 0, "int() can't read a decimal string.",
        whys={1: "The type is fine: it's text.", 2: "The type's name is printed."}, topic="The exception object")),
    q(4, choice("Why should you avoid a bare `except:`?", ["It hides bugs such as typos", "It's a syntax error", "It only catches ValueError", "It runs twice"], 0,
        "It catches everything, including mistakes you need to see.",
        whys={1: "It's valid Python.", 2: "It catches everything.", 3: "It runs once."}, topic="Catching a specific exception")),
    q(4, arrange("Arrange the lines so the program keeps asking until a whole number is typed (input: `x` then `5`), printing `again` then `got 5`.",
        ["for text in [\"x\", \"5\"]:", "    try:", "        n = int(text)", "        print(\"got\", n)", "        break", "    except ValueError:", "        print(\"again\")"],
        "try the conversion; on success print and break; otherwise ask again.", expect="again\ngot 5", topic="Retrying with a loop")),
    # ---- Lesson 5: Multiple exceptions
    q(5, output('''
        for t in ["4", "0", "z"]:
            try:
                print(8 // int(t))
            except ValueError:
                print("V")
            except ZeroDivisionError:
                print("Z")
    ''', ["2\nZ\nV", "2\nV\nZ", "2"], 0, "Each item fails differently or works.",
        whys={1: "\"0\" gives Z; \"z\" gives V.", 2: "The errors are caught, not fatal."}, topic="Several except blocks")),
    q(5, output('''
        try:
            {}["k"]
        except LookupError:
            print("lookup")
        except KeyError:
            print("key")
    ''', ["lookup", "key", "lookup\nkey"], 0, "LookupError is first and is KeyError's parent.",
        whys={1: "The general handler comes first.", 2: "Only one handler runs."}, topic="Order of except blocks")),
    q(5, blanks("Complete the handler so both problems print `missing`.", '''
        data = {"a": [1]}
        for key, i in [("b", 0), ("a", 5)]:
            try:
                print(data[key][i])
            except (___, ___):
                print("missing")
    ''', ["KeyError", "IndexError", "ValueError", "TypeError"], ["KeyError", "IndexError"], "A tuple of both lookup errors.", expect="missing\nmissing", topic="One block for several types")),
    q(5, choice("Which handler catches both `KeyError` and `IndexError`?", ["except LookupError:", "except ArithmeticError:", "except ValueError:", "except NameError:"], 0,
        "LookupError is their parent.",
        whys={1: "That's for maths errors.", 2: "Unrelated.", 3: "Unrelated."}, topic="Exception families")),
    q(5, choice("Where should `except Exception as e:` go among several handlers?", ["Last", "First", "In the middle", "It can't be used with others"], 0,
        "General handlers go after specific ones.",
        whys={1: "It would catch everything first.", 2: "It should be last.", 3: "It can."}, topic="Catching Exception as a last resort")),
    # ---- Lesson 6: else
    q(6, output('''
        try:
            n = int("9")
        except ValueError:
            print("bad")
        else:
            print(n * 2)
    ''', ["18", "bad", "bad\n18"], 0, "No exception, so else runs.",
        whys={1: "\"9\" converts fine.", 2: "except is skipped."}, topic="When else runs")),
    q(6, output('''
        count = 0
        for t in ["1", "a", "2", "3"]:
            try:
                int(t)
            except ValueError:
                pass
            else:
                count += 1
        print(count)
    ''', ["3", "4", "1"], 0, "else runs for the three numbers.",
        whys={1: "\"a\" fails.", 2: "Three succeed."}, topic="The else block")),
    q(6, error('''
        try:
            n = int("0")
        except ZeroDivisionError:
            print("zero")
        else:
            print(5 / n)
    ''', 5, "Errors inside else aren't caught by the handlers above.", raises="ZeroDivisionError", topic="Keeping try small")),
    q(6, choice("What goes in an else block after try-except?", ["Code that should only run when try succeeded", "Code for when an error happened", "Clean-up that always runs", "The risky operation"], 0,
        "else is the success path.",
        whys={1: "That's except.", 2: "That's finally.", 3: "That's try."}, topic="Choosing what goes where")),
    # ---- Lesson 7: finally
    q(7, output('''
        try:
            print(1 / 0)
        except ZeroDivisionError:
            print("zero")
        finally:
            print("end")
    ''', ["zero\nend", "end", "zero"], 0, "The handler runs, then finally.",
        whys={1: "The handler also runs.", 2: "finally always runs."}, topic="finally always runs")),
    q(7, output('''
        def f():
            try:
                return "A"
            finally:
                print("B")

        print(f())
    ''', ["B\nA", "A\nB", "A"], 0, "finally runs before the function returns.",
        whys={1: "finally runs first.", 2: "finally still runs."}, topic="Order of execution")),
    q(7, error('''
        try:
            n = int("ten")
        finally:
            print("done")
    ''', 1, "finally runs, but nothing catches the ValueError.", raises="ValueError", topic="The finally block")),
    q(7, match([["try", "The risky code"], ["except", "Runs for a matching error"], ["else", "Runs when nothing went wrong"], ["finally", "Runs every time"]],
        prompt="Match each block to when it runs.", topic="The full try statement")),
    q(7, choice("What is finally mainly used for?", ["Clean-up that must always happen", "Catching ValueError", "Code that runs only on success", "Hiding errors"], 0,
        "Closing, resetting and logging.",
        whys={1: "That's except.", 2: "That's else.", 3: "finally doesn't stop errors."}, topic="Clean-up jobs")),
    # ---- Lesson 8: raise
    q(8, output('''
        def check(n):
            if n < 0:
                raise ValueError("negative")
            return n

        try:
            print(check(-2))
        except ValueError as e:
            print("Error:", e)
    ''', ["Error: negative", "-2", "negative"], 0, "check raises before returning; the handler prints the message.",
        whys={1: "It raises instead.", 2: "The handler adds \"Error:\"."}, topic="The raise statement")),
    q(8, output('''
        try:
            try:
                int("q")
            except ValueError:
                print("inner")
                raise
        except ValueError:
            print("outer")
    ''', ["inner\nouter", "inner", "outer"], 0, "A bare raise passes the error on.",
        whys={1: "raise sends it to the outer handler.", 2: "The inner handler runs first."}, topic="Re-raising")),
    q(8, error('''
        def set_price(p):
            if p <= 0:
                raise ValueError("price must be positive")
            return p

        set_price(-1)
    ''', 2, "-1 breaks the rule, so the function raises ValueError.", raises="ValueError", topic="Validating arguments")),
    q(8, choice("A function receives `quantity = 0` (an int) but needs at least 1. What should it raise?", ["ValueError", "TypeError", "KeyError", "NameError"], 0,
        "Right type, bad value.",
        whys={1: "The type is fine.", 2: "Nothing is looked up.", 3: "No name is missing."}, topic="Choosing an exception type")),
    # ---- Lesson 9: Custom exceptions
    q(9, output('''
        class EmptyError(Exception):
            pass

        try:
            raise EmptyError("basket is empty")
        except EmptyError as e:
            print(type(e).__name__, "-", e)
    ''', ["EmptyError - basket is empty", "basket is empty", "EmptyError"], 0, "The type name, then the message.",
        whys={1: "The type name is printed too.", 2: "The message is printed too."}, topic="Raising and catching your own")),
    q(9, output('''
        class ShopError(Exception):
            pass

        class StockError(ShopError):
            pass

        try:
            raise StockError("none left")
        except ShopError as e:
            print("shop:", e)
    ''', ["shop: none left", "Nothing is printed", "none left"], 0, "The parent type catches its child.",
        whys={1: "StockError is a kind of ShopError.", 2: "The handler adds \"shop:\"."}, topic="Exception families")),
    q(9, error('''
        class LockedError:
            pass

        raise LockedError("locked")
    ''', 3, "LockedError isn't based on Exception, so it can't be raised.", raises="TypeError", topic="Defining an exception")),
    q(9, blanks("Complete the code so it prints `caught`.", '''
        class NegativeError(___):
            pass

        try:
            ___ NegativeError("-5")
        except ValueError:
            print("caught")
    ''', ["ValueError", "raise", "return", "TypeError"], ["ValueError", "raise"], "Basing it on ValueError lets except ValueError catch it; raise sends it.", expect="caught", topic="Building on built-in exceptions")),
]

TESTRULES = ["Use only what Modules 1 to 10 taught: everything up to functions, plus try, except, else, finally, raise and custom exceptions (`class NameError(Exception): pass`).",
             "Spelling, spaces and capital letters in the output must match exactly.",
             "The prompts must match exactly, including the space after the colon."]

T1 = r'''class CalcError(Exception):
    pass


def calculate(a, op, b):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            raise CalcError("can't divide by zero")
        return a / b
    raise CalcError(f"unknown operator {op}")


lines = 0
answered = 0
while True:
    line = input("Sum: ")
    if line == "done":
        break
    try:
        a_text, op, b_text = line.split()
        a = float(a_text)
        b = float(b_text)
        result = calculate(a, op, b)
    except ValueError:
        print("Bad input:", line)
    except CalcError as e:
        print("Error:", e)
    else:
        answered += 1
        print("=", round(result, 2))
    finally:
        lines += 1
print(f"Lines: {lines}, answered: {answered}")'''

T2 = r'''SIGNUPS = [("ana", "14", "ana@school.org"), ("", "15", "x@y.z"), ("ben", "ten", "ben@school.org"),
           ("cy", "9", "cy@school.org"), ("dee", "16", "dee.school.org"), ("eli", "13", "eli@school.org")]


class SignupError(Exception):
    pass


class BadNameError(SignupError):
    pass


class BadAgeError(SignupError):
    pass


class BadEmailError(SignupError):
    pass


def validate(name, age_text, email):
    if not name:
        raise BadNameError("name is empty")
    try:
        age = int(age_text)
    except ValueError:
        raise BadAgeError(f"age is not a number: {age_text}")
    if not 11 <= age <= 18:
        raise BadAgeError(f"age must be 11-18, got {age}")
    if email.count("@") != 1:
        raise BadEmailError(f"bad email: {email}")
    return {"name": name.title(), "age": age, "email": email}


accepted = []
problems = {}
for name, age_text, email in SIGNUPS:
    try:
        user = validate(name, age_text, email)
    except SignupError as e:
        kind = type(e).__name__
        problems[kind] = problems.get(kind, 0) + 1
        print(f"Rejected ({kind}): {e}")
    else:
        accepted.append(user)
print("Accepted:", ", ".join(u["name"] for u in accepted))
for kind in sorted(problems):
    print(f"{kind}: {problems[kind]}")'''

T3_FIXED = r'''class StockError(Exception):
    pass


class MissingItemError(StockError):
    pass


STOCK = {"pen": 5, "pad": 2}


def remove(item, qty_text):
    if item not in STOCK:
        raise MissingItemError(f"no {item} in stock")
    qty = int(qty_text)
    if qty > STOCK[item]:
        raise StockError(f"only {STOCK[item]} {item} left")
    STOCK[item] -= qty
    return STOCK[item]


done = 0
for item, qty_text in [("pen", "2"), ("ink", "1"), ("pad", "x"), ("pad", "3"), ("pad", "2")]:
    try:
        left = remove(item, qty_text)
    except MissingItemError as e:
        print("Missing:", e)
    except StockError as e:
        print("Stock:", e)
    except ValueError:
        print("Bad quantity:", qty_text)
    else:
        print(f"{item}: {left} left")
    finally:
        done += 1
print("Processed:", done)'''

T3_BROKEN = (T3_FIXED
             .replace('raise StockError(f"only', 'raise (f"only')
             .replace('''    except MissingItemError as e:
        print("Missing:", e)
    except StockError as e:
        print("Stock:", e)''', '''    except StockError as e:
        print("Stock:", e)
    except MissingItemError as e:
        print("Missing:", e)''')
             .replace('''        print(f"{item}: {left} left")
    finally:
        done += 1''', '''        print(f"{item}: {left} left")
        done += 1'''))
assert T3_BROKEN.count("raise (f") == 1 and "finally" not in T3_BROKEN

TEST = [
    task("advanced", "Safe calculator", "Write `calculate(a, op, b)` for `+ - * /` that raises your own `CalcError` with `can't divide by zero` or `unknown operator OP`. Read lines like `6 * 7` until `done`. A line that doesn't split into three parts, or has a number that isn't a number, prints `Bad input: LINE` (both are ValueErrors). A CalcError prints `Error: MESSAGE`. Otherwise print `= RESULT` (rounded to 2 places) in an else block. Count every line in a finally block, then print the totals:\n\n```\nSum: 6 * 7\n= 42.0\nSum: 1 / 0\nError: can't divide by zero\nSum: 2 ^ 3\nError: unknown operator ^\nSum: x + 1\nBad input: x + 1\nSum: 5\nBad input: 5\nSum: 10 / 4\n= 2.5\nSum: done\nLines: 6, answered: 2\n```",
         requirements=["Define CalcError and raise it in calculate.", "Use try, except, else and finally."], constraints=TESTRULES, starter="", stdin="6 * 7\n1 / 0\n2 ^ 3\nx + 1\n5\n10 / 4\ndone\n",
         solution=T1,
         out="Sum: 6 * 7\n= 42.0\nSum: 1 / 0\nError: can't divide by zero\nSum: 2 ^ 3\nError: unknown operator ^\nSum: x + 1\nBad input: x + 1\nSum: 5\nBad input: 5\nSum: 10 / 4\n= 2.5\nSum: done\nLines: 6, answered: 2", sample_lines=2,
         tests=[T("none", "run_program('done\\n')", "Sum: done\nLines: 0, answered: 0", hidden=True),
                T("thirds", "run_program('1 / 3\\n-2 - 0.5\\ndone\\n').split(chr(10))", ["Sum: 1 / 3", "= 0.33", "Sum: -2 - 0.5", "= -2.5", "Sum: done", "Lines: 2, answered: 2"], hidden=True),
                T("calculate", "[calculate(2, '*', 3), _raises(calculate, 1, '/', 0), _message(calculate, 1, '%', 2)]", [6, "CalcError", "unknown operator %"], hidden=True),
                T("custom class", "isinstance(globals().get('CalcError'), type) and issubclass(CalcError, Exception)", True, hidden=True),
                T("all blocks", "any(type(n).__name__ == 'Try' and n.handlers and n.orelse and n.finalbody for n in __import__('ast').walk(_tree()))", True, hidden=True)],
         hints=["Unpack and convert inside the try: both mistakes raise ValueError.", "Put the success message in else and lines += 1 in finally."]),
    task("advanced", "Validate sign-ups", "Define `SignupError` and three children: `BadNameError`, `BadAgeError` and `BadEmailError`. Write `validate(name, age_text, email)` that raises: BadNameError `name is empty`; BadAgeError `age is not a number: TEXT` (turn int()'s ValueError into it) or `age must be 11-18, got AGE`; BadEmailError `bad email: EMAIL` (when the email doesn't have exactly one `@`). Otherwise return `{\"name\": NAME (title case), \"age\": AGE, \"email\": EMAIL}`. Check SIGNUPS with one `except SignupError`, then print the accepted names and the number of each problem, sorted by type name:\n\n```\nRejected (BadNameError): name is empty\nRejected (BadAgeError): age is not a number: ten\nRejected (BadAgeError): age must be 11-18, got 9\nRejected (BadEmailError): bad email: dee.school.org\nAccepted: Ana, Eli\nBadAgeError: 2\nBadEmailError: 1\nBadNameError: 1\n```",
         requirements=["Three children of SignupError, raised in validate.", "One except SignupError handler."], constraints=TESTRULES,
         starter='SIGNUPS = [("ana", "14", "ana@school.org"), ("", "15", "x@y.z"), ("ben", "ten", "ben@school.org"),\n           ("cy", "9", "cy@school.org"), ("dee", "16", "dee.school.org"), ("eli", "13", "eli@school.org")]\n',
         solution=T2,
         out="Rejected (BadNameError): name is empty\nRejected (BadAgeError): age is not a number: ten\nRejected (BadAgeError): age must be 11-18, got 9\nRejected (BadEmailError): bad email: dee.school.org\nAccepted: Ana, Eli\nBadAgeError: 2\nBadEmailError: 1\nBadNameError: 1",
         tests=[T("valid", "validate('zoe ann', '18', 'z@a.b')", {"name": "Zoe Ann", "age": 18, "email": "z@a.b"}, hidden=True),
                T("errors", "[_raises(validate, '', 'x', 'y'), _raises(validate, 'a', '10', 'a@b'), _raises(validate, 'a', '11', 'a@@b'), _raises(validate, 'a', '', 'a@b')]", ["BadNameError", "BadAgeError", "BadEmailError", "BadAgeError"], hidden=True),
                T("messages", "[_message(validate, 'a', '19', 'a@b'), _message(validate, 'a', 'old', 'a@b')]", ["age must be 11-18, got 19", "age is not a number: old"], hidden=True),
                T("family", "all(isinstance(globals().get(n), type) and issubclass(globals()[n], globals().get('SignupError', ())) for n in ['BadNameError', 'BadAgeError', 'BadEmailError'])", True, hidden=True)],
         hints=["Check the name, then the age, then the email.", "type(e).__name__ gives the kind of problem for the counts."]),
    task("advanced", "Repair the stock remover", "This program should remove items from STOCK and report every request. It has three bugs: a missing item is reported as a stock problem (the handlers are in the wrong order), asking for too many items crashes because it raises a string instead of a `StockError`, and `Processed` only counts the successful requests (it should count every one, in a finally block). Fix it so it prints:\n\n```\npen: 3 left\nMissing: no ink in stock\nBad quantity: x\nStock: only 2 pad left\npad: 0 left\nProcessed: 5\n```",
         requirements=["Fix every bug; keep the classes, the function and the messages."], constraints=TESTRULES,
         starter=T3_BROKEN + "\n", solution=T3_FIXED,
         out="pen: 3 left\nMissing: no ink in stock\nBad quantity: x\nStock: only 2 pad left\npad: 0 left\nProcessed: 5",
         tests=[T("raises StockError", "(STOCK.update(pen=1), _raises(remove, 'pen', '4'))[1]", "StockError", hidden=True),
                T("missing", "_raises(remove, 'cap', '1')", "MissingItemError", hidden=True),
                T("finally", "any(type(n).__name__ == 'Try' and n.finalbody for n in __import__('ast').walk(_tree()))", True, hidden=True)],
         hints=["A parent handler before its child catches the child too.", "Only exceptions can be raised; code in finally runs for every request."]),
]

EXPENSES = r'''"""expenses.py: a small expense tracker that handles bad input safely."""

# Settings: the categories we track and the monthly budget
CATEGORIES = ("food", "travel", "fun", "bills")
BUDGET = 100.0


# Our own exceptions: one family for every expense problem
class ExpenseError(Exception):
    pass


class BadAmountError(ExpenseError):
    pass


class UnknownCategoryError(ExpenseError):
    pass


class OverBudgetError(ExpenseError):
    pass


def parse_amount(text):
    """Turn text into a positive amount, or raise BadAmountError."""
    try:
        amount = float(text)
    except ValueError:
        raise BadAmountError(f"not a number: {text}")
    else:
        if amount <= 0:
            raise BadAmountError("amount must be positive")
        return round(amount, 2)


def check_category(name):
    """Return the category in lower case, or raise UnknownCategoryError."""
    name = name.lower()
    if name not in CATEGORIES:
        raise UnknownCategoryError(f"unknown category: {name}")
    return name


def total(expenses, category=None):
    """Add up every expense, or only those in one category."""
    spent = 0
    for expense in expenses:
        if category is None or expense["category"] == category:
            spent += expense["amount"]
    return round(spent, 2)


def add_expense(expenses, text):
    """Check the text after 'add', store the expense and return it."""
    try:
        category, amount_text, note = text.split(maxsplit=2)
    except ValueError:
        raise ExpenseError("use: add CATEGORY AMOUNT NOTE")
    category = check_category(category)
    amount = parse_amount(amount_text)
    left = round(BUDGET - total(expenses), 2)
    # Refuse anything that would take us over the budget
    if amount > left:
        raise OverBudgetError(f"only £{left:.2f} left in the budget")
    expense = {"category": category, "amount": amount, "note": note}
    expenses.append(expense)
    return expense


def show_list(expenses):
    """Print every expense with a number."""
    if not expenses:
        print("No expenses yet")
    for number, expense in enumerate(expenses, start=1):
        print(f"{number}. {expense['category']:<7}£{expense['amount']:>6.2f}  {expense['note']}")


def show_summary(expenses):
    """Print the total for each category used, the total and what's left."""
    print("--- Summary ---")
    for category in CATEGORIES:
        spent = total(expenses, category)
        if spent > 0:
            print(f"{category:<7}£{spent:>6.2f}")
    spent = total(expenses)
    print(f"Total  £{spent:>6.2f}")
    print(f"Left   £{BUDGET - spent:>6.2f}")


def main():
    """Read commands until quit, handling every problem without crashing."""
    expenses = []
    commands = 0
    errors = 0
    print("=== EXPENSE TRACKER ===")
    print(f"Budget: £{BUDGET:.2f}")
    print("Commands: add CATEGORY AMOUNT NOTE, list, undo, summary, quit")
    while True:
        line = input("> ").strip()
        if line == "quit":
            break
        command, _, rest = line.partition(" ")
        try:
            if command == "add":
                expense = add_expense(expenses, rest)
                print(f"Added £{expense['amount']:.2f} for {expense['category']}")
            elif command == "undo":
                removed = expenses.pop()
                print(f"Removed: {removed['note']}")
            elif command == "list":
                show_list(expenses)
            elif command == "summary":
                show_summary(expenses)
            else:
                print("Unknown command")
        except ExpenseError as e:
            errors += 1
            print(f"{type(e).__name__}: {e}")
        except IndexError:
            print("Nothing to undo")
        finally:
            # Count every command, whatever happened
            commands += 1
    show_summary(expenses)
    print(f"Commands: {commands}, problems: {errors}")
    print("Goodbye!")


main()'''

EMPTY_END = ["--- Summary ---", "Total  £  0.00", "Left   £100.00"]

PROJECT = project(
    "Expense tracker",
    "Build a command-line expense tracker that never crashes. The user adds expenses in four categories against a £100 budget, lists them, undoes the last one and sees a summary. Every problem (a bad amount, an unknown category, going over budget, a badly typed command, undoing with nothing to undo) is caught and explained. It brings Module 10 together: try, except, else, finally, raise and a family of custom exceptions.",
    objectives=[
        "Turn bad input into clear, specific error messages instead of crashes.",
        "Raise your own exceptions where your program's rules are broken.",
        "Group related problems in a custom exception family.",
        "Use else for the success path and finally for work that must always happen.",
    ],
    requirements=[
        "Starts with a docstring and has at least three comments; every function has a docstring.",
        "Constants `CATEGORIES = (\"food\", \"travel\", \"fun\", \"bills\")` and `BUDGET = 100.0`.",
        "Custom exceptions: `ExpenseError` (based on Exception) and three children `BadAmountError`, `UnknownCategoryError` and `OverBudgetError`.",
        "`parse_amount(text)` converts with float() in a try block, turns a ValueError into `BadAmountError(\"not a number: TEXT\")`, and in an else block raises `BadAmountError(\"amount must be positive\")` for 0 or less, or returns the amount rounded to 2 places.",
        "`check_category(name)` returns the name in lower case, or raises `UnknownCategoryError(\"unknown category: NAME\")` (lower case).",
        "`total(expenses, category=None)` adds up every expense, or only one category, rounded to 2 places.",
        "`add_expense(expenses, text)` splits `CATEGORY AMOUNT NOTE` (the note may contain spaces; use `split(maxsplit=2)`), raising `ExpenseError(\"use: add CATEGORY AMOUNT NOTE\")` when there are fewer than three parts. It checks the category, then the amount, then raises `OverBudgetError(\"only £L left in the budget\")` (L to 2 places) if the amount is more than what's left. It stores and returns a dictionary with `category`, `amount` and `note`.",
        "`show_list(expenses)` prints `No expenses yet`, or each expense as `N. CATEGORY£AMOUNT  NOTE` with the category left-aligned in 7 characters and the amount right-aligned in 6 with 2 decimals.",
        "`show_summary(expenses)` prints `--- Summary ---`, each category that has spending (in CATEGORIES order) in the same layout, then `Total  £…` and `Left   £…`.",
        "`main()` prints the three header lines, then reads commands with the prompt `> ` until `quit`: `add …`, `undo` (prints `Removed: NOTE`, or `Nothing to undo` by catching the IndexError from pop()), `list`, `summary`, or `Unknown command`.",
        "Any `ExpenseError` prints `TYPE: MESSAGE` and counts as a problem. A `finally` block counts every command (not quit).",
        "On quit it prints the summary, `Commands: C, problems: P` and `Goodbye!`.",
    ],
    features=[
        "Four categories and a fixed budget.",
        "Notes with spaces and case-insensitive categories.",
        "Undo, list and summary commands.",
        "A clear message for every kind of mistake, and a count of problems.",
    ],
    steps=[
        "Create `expenses.py` with the docstring, the constants and the four exception classes.",
        "Write `parse_amount` and `check_category`, and test them with good and bad values.",
        "Write `total` and `add_expense`, raising the right exception for each problem.",
        "Write `show_list` and `show_summary`, checking the column layout.",
        "Write `main()`: the command loop with try, except, else-style success messages and finally, then call `main()` at the end.",
        "Test every error message, undo with nothing to undo, an exact-budget expense and quitting straight away.",
    ],
    expected=D('''
        === EXPENSE TRACKER ===
        Budget: £100.00
        Commands: add CATEGORY AMOUNT NOTE, list, undo, summary, quit
        > add food 12.50 lunch with Sam
        Added £12.50 for food
        > add travel 4.20 bus to town
        Added £4.20 for travel
        > add travel abc taxi
        BadAmountError: not a number: abc
        > add toys 5 kite
        UnknownCategoryError: unknown category: toys
        > add fun -3 refund
        BadAmountError: amount must be positive
        > add bills 90 phone
        OverBudgetError: only £83.30 left in the budget
        > add fun 20
        ExpenseError: use: add CATEGORY AMOUNT NOTE
        > add Fun 20 cinema
        Added £20.00 for fun
        > list
        1. food   £ 12.50  lunch with Sam
        2. travel £  4.20  bus to town
        3. fun    £ 20.00  cinema
        > undo
        Removed: cinema
        > dance
        Unknown command
        > quit
        --- Summary ---
        food   £ 12.50
        travel £  4.20
        Total  £ 16.70
        Left   £ 83.30
        Commands: 11, problems: 5
        Goodbye!
    ''').rstrip("\n"),
    testing=[
        "Run with the sample commands and compare every line with the expected output.",
        "Type `quit` straight away: an empty summary and `Commands: 0, problems: 0`.",
        "Type `undo` with no expenses: `Nothing to undo`, not a crash.",
        "Spend exactly £100, then try to add 0.01: `only £0.00 left in the budget`.",
        "Try `add`, `add food`, `add food x y` and `add pets 3 hamster`: each gives its own message.",
        "Submit: sample tests check the first lines and the line count; hidden tests run other sessions, call your functions and check the structure.",
    ],
    assessment=[
        "Correct output for the sample session (35%).",
        "Correct output for other sessions and correct function results (30%).",
        "try, except, else, finally, raise and the custom exception family used as required (20%).",
        "Docstrings, comments and constants (15%).",
        "Pass mark: all tests pass.",
    ],
    constraints=["Use only what Modules 1 to 10 taught.", "The program must never crash on any input line."],
    stdin="add food 12.50 lunch with Sam\nadd travel 4.20 bus to town\nadd travel abc taxi\nadd toys 5 kite\nadd fun -3 refund\nadd bills 90 phone\nadd fun 20\nadd Fun 20 cinema\nlist\nundo\ndance\nquit\n",
    starter=r'''"""expenses.py: a small expense tracker that handles bad input safely."""

# Settings: the categories we track and the monthly budget
CATEGORIES = ("food", "travel", "fun", "bills")
BUDGET = 100.0


# Our own exceptions: one family for every expense problem
class ExpenseError(Exception):
    pass


# TODO: BadAmountError, UnknownCategoryError and OverBudgetError, based on ExpenseError


def parse_amount(text):
    """Turn text into a positive amount, or raise BadAmountError."""
    # TODO
    pass


def main():
    """Read commands until quit, handling every problem without crashing."""
    print("=== EXPENSE TRACKER ===")
    # TODO


main()
''',
    solution=EXPENSES,
    tests=[T("quit at once", "run_program('quit\\n').split(chr(10))[3:]", ["> quit"] + EMPTY_END + ["Commands: 0, problems: 0", "Goodbye!"], hidden=True),
           T("nothing to undo", "run_program('undo\\nlist\\nquit\\n').split(chr(10))[3:]", ["> undo", "Nothing to undo", "> list", "No expenses yet", "> quit"] + EMPTY_END + ["Commands: 2, problems: 0", "Goodbye!"], hidden=True),
           T("exact budget", "run_program('add bills 100 rent\\nadd FOOD 0.01 gum\\nadd food 0 x\\nadd\\nadd pets 3 hamster\\nquit\\n').split(chr(10))[3:]",
             ["> add bills 100 rent", "Added £100.00 for bills", "> add FOOD 0.01 gum", "OverBudgetError: only £0.00 left in the budget", "> add food 0 x", "BadAmountError: amount must be positive", "> add", "ExpenseError: use: add CATEGORY AMOUNT NOTE", "> add pets 3 hamster", "UnknownCategoryError: unknown category: pets", "> quit", "--- Summary ---", "bills  £100.00", "Total  £100.00", "Left   £  0.00", "Commands: 5, problems: 4", "Goodbye!"], hidden=True),
           T("summary and undo", "run_program('add food 10 a\\nadd fun 5.25 b c\\nadd food 2 d\\nsummary\\nundo\\nundo\\nlist\\nquit\\n').split(chr(10))[3:20]",
             ["> add food 10 a", "Added £10.00 for food", "> add fun 5.25 b c", "Added £5.25 for fun", "> add food 2 d", "Added £2.00 for food", "> summary", "--- Summary ---", "food   £ 12.00", "fun    £  5.25", "Total  £ 17.25", "Left   £ 82.75", "> undo", "Removed: d", "> undo", "Removed: b c", "> list"], hidden=True),
           T("helpers", "[parse_amount('2.499'), _raises(parse_amount, 'x'), _message(parse_amount, 'x'), _raises(parse_amount, '-1'), check_category('TRAVEL'), _message(check_category, 'Pets'), total([{'category': 'fun', 'amount': 1.5}, {'category': 'food', 'amount': 2}]), total([{'category': 'fun', 'amount': 1.5}, {'category': 'food', 'amount': 2}], 'fun')]",
             [2.5, "BadAmountError", "not a number: x", "BadAmountError", "travel", "unknown category: pets", 3.5, 1.5], hidden=True),
           T("add_expense", "[_raises(add_expense, [], 'food 5'), _raises(add_expense, [], 'food 101 big'), _raises(add_expense, [], 'pets 5 cat'), add_expense([], 'Food 3 two words')]",
             ["ExpenseError", "OverBudgetError", "UnknownCategoryError", {"category": "food", "amount": 3.0, "note": "two words"}], hidden=True),
           T("exception family", "all(isinstance(globals().get(n), type) and issubclass(globals()[n], globals().get('ExpenseError', ())) for n in ['BadAmountError', 'UnknownCategoryError', 'OverBudgetError']) and issubclass(ExpenseError, Exception)", True, hidden=True),
           T("starts with a docstring", "isinstance(_tree().body[0], __import__('ast').Expr) and isinstance(_tree().body[0].value.value, str)", True, hidden=True),
           T("three comments", "_comments() >= 3", True, hidden=True),
           T("error handling tools", "_has('Raise') and any(type(n).__name__ == 'Try' and n.orelse for n in __import__('ast').walk(_tree())) and any(type(n).__name__ == 'Try' and n.finalbody for n in __import__('ast').walk(_tree()))", True, hidden=True)],
    hints=["Write and test the exception classes, parse_amount and check_category first.", "In add_expense, let check_category and parse_amount raise: main catches every ExpenseError in one handler.", "expenses.pop() on an empty list raises IndexError: catch it for undo."],
)

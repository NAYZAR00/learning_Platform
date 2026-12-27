"""Module 10, lesson 9: Custom exceptions."""
from lib import *
from m10_l1_2 import ERR, INP, defines
from m10_l3_4 import HAS_TRY

def is_exc(name, parent="Exception"):
    return f"isinstance(globals().get({name!r}), type) and issubclass(globals()[{name!r}], {parent})"

L9 = lesson(
    title="Custom exceptions",
    minutes=40,
    objectives=[
        "Define your own exception type with one line of code.",
        "Raise and catch a custom exception.",
        "Build a small family of related exceptions.",
        "Base a custom exception on a built-in one such as ValueError.",
        "Decide when a custom exception is worth creating.",
    ],
    intro=P("""
        Built-in exceptions describe general problems: a bad value, a missing key. But your program has its own problems: an **empty basket**, an **out-of-stock item**, a **wrong PIN**.

        Giving each one its own exception type makes the code read like a description of your rules, and lets callers catch exactly the problem they care about.
    """),
    definition=P("""
        A **custom exception** is a new exception type you create from `Exception`:

        ```
        class OutOfStockError(Exception):
            pass
        ```

        That one-line `class` statement is all you need for now (you'll learn much more about classes in Module 12). Raise and catch it like any built-in exception:

        ```
        raise OutOfStockError("no apples left")
        ```
    """),
    why=P("""
        - **Clear names**: `except OutOfStockError` says exactly what's being handled.
        - **Precise catching**: your errors aren't mixed up with Python's own `ValueError`s.
        - **Families**: catch one specific problem, or a whole group, as you choose.
    """),
    how=P("""
        1. Define the type: `class NameError...(Exception): pass`. End the name with `Error` by convention.
        2. `raise` it with a message where your rule is broken.
        3. `except` it by name in the caller.

        Because the new type is **based on** `Exception`, it behaves exactly like built-in exceptions: `as e`, `str(e)`, `type(e).__name__`, tracebacks, else and finally all work.

        To make a family, base one custom type on another: `class ShopError(Exception): pass`, then `class OutOfStockError(ShopError): pass`. Catching `ShopError` then catches both.
    """),
    syntax=dict(
        code=D('''
            class OutOfStockError(Exception):
                pass

            def take(stock, item):
                if stock.get(item, 0) == 0:
                    raise OutOfStockError(f"no {item} left")
                stock[item] -= 1

            try:
                take({"apples": 0}, "apples")
            except OutOfStockError as e:
                print("Sorry:", e)
        '''),
        notes=[
            "A new exception type, based on Exception.",
            "Nothing else is needed inside.",
            "A function with a rule.",
            "Is the item out of stock?",
            "Raise our own exception with a message.",
            "Otherwise take one.",
            "Try...",
            "...taking an apple.",
            "Catch our exception by name...",
            "...and show its message.",
        ],
    ),
    explanation=[
        dict(heading="Defining an exception", body=P("""
            ```
            class EmptyBasketError(Exception):
                pass
            ```

            - `class` creates a new type.
            - `(Exception)` means "a kind of Exception".
            - `pass` means "nothing extra".
            - Names use CapitalWords and end in `Error`.
        """)),
        dict(heading="Raising and catching your own", body=P("""
            ```
            try:
                checkout([])
            except EmptyBasketError as e:
                print(e)
            ```

            It works exactly like `ValueError`: the message, `as e`, else and finally all behave the same.
        """)),
        dict(heading="Exception families", body=P("""
            ```
            class BankError(Exception):
                pass

            class InsufficientFundsError(BankError):
                pass

            class AccountLockedError(BankError):
                pass
            ```

            `except BankError` catches both children; `except AccountLockedError` catches only one. Specific handlers still go first.
        """)),
        dict(heading="Building on built-in exceptions", body=P("""
            ```
            class NegativeAmountError(ValueError):
                pass
            ```

            Now `except NegativeAmountError` and `except ValueError` both catch it, so older code that expects a ValueError keeps working.
        """)),
        dict(heading="When to create one", body=P("""
            Create a custom exception when:

            - the problem is part of **your program's rules** (out of stock, locked account)
            - callers need to handle it **differently** from other errors

            Use a built-in when it already fits (a negative quantity is a `ValueError`). Don't create dozens: a few clear types are best.
        """)),
    ],
    examples=[
        example("A first custom exception", '''
            class EmptyBasketError(Exception):
                pass

            def checkout(basket):
                if not basket:
                    raise EmptyBasketError("your basket is empty")
                return sum(basket)

            try:
                checkout([])
            except EmptyBasketError as e:
                print("Can't check out:", e)
        ''', "Can't check out: your basket is empty", [
            "Define the type.",
            "Nothing else inside.",
            "A function with a rule.",
            "Empty basket?",
            "Raise our exception.",
            "Otherwise total it.",
            "Try...",
            "...an empty checkout.",
            "Catch it by name...",
            "...and explain.",
        ]),
        example("It's a real exception", '''
            class PinError(Exception):
                pass

            e = PinError("wrong PIN")
            print(type(e).__name__)
            print(e)
            print(issubclass(PinError, Exception))
        ''', "PinError\nwrong PIN\nTrue", [
            "Define the type.",
            "Nothing else inside.",
            "Create one (without raising it).",
            "Its type name.",
            "Its message.",
            "It's a kind of Exception.",
        ]),
        example("A family of errors", '''
            class BankError(Exception):
                pass

            class InsufficientFundsError(BankError):
                pass

            class AccountLockedError(BankError):
                pass

            for problem in [InsufficientFundsError("balance too low"), AccountLockedError("too many tries")]:
                try:
                    raise problem
                except BankError as e:
                    print(type(e).__name__, "-", e)
        ''', "InsufficientFundsError - balance too low\nAccountLockedError - too many tries", [
            "The parent type.",
            "Nothing else inside.",
            "A child of BankError.",
            "Nothing else inside.",
            "Another child.",
            "Nothing else inside.",
            "Two problems to raise.",
            "Try...",
            "...raising each.",
            "The parent catches both...",
            "...and we report which one it was.",
        ]),
        example("Building on ValueError", '''
            class NegativeAmountError(ValueError):
                pass

            def deposit(balance, amount):
                if amount < 0:
                    raise NegativeAmountError(f"can't deposit {amount}")
                return balance + amount

            try:
                deposit(50, -10)
            except ValueError as e:
                print(type(e).__name__, "caught as ValueError:", e)
        ''', "NegativeAmountError caught as ValueError: can't deposit -10", [
            "A kind of ValueError.",
            "Nothing else inside.",
            "A function with a rule.",
            "Negative?",
            "Raise our specific error.",
            "Otherwise add it.",
            "Try...",
            "...a negative deposit.",
            "Code expecting ValueError still catches it.",
            "The name shows the specific type.",
        ]),
        example("Different handling for different errors", '''
            class OutOfStockError(Exception):
                pass

            class UnknownItemError(Exception):
                pass

            STOCK = {"pen": 2, "pad": 0}

            def buy(item):
                if item not in STOCK:
                    raise UnknownItemError(item)
                if STOCK[item] == 0:
                    raise OutOfStockError(item)
                STOCK[item] -= 1
                return "bought " + item

            for item in ["pen", "pad", "ink"]:
                try:
                    print(buy(item))
                except OutOfStockError as e:
                    print(f"{e}: back next week")
                except UnknownItemError as e:
                    print(f"{e}: we don't sell that")
        ''', "bought pen\npad: back next week\nink: we don't sell that", [
            "One problem...",
            "Nothing else inside.",
            "...and another.",
            "Nothing else inside.",
            "The shop's stock.",
            "Buy one item.",
            "Not sold here?",
            "Raise one type.",
            "None left?",
            "Raise the other.",
            "Take one.",
            "Report success.",
            "Three purchases.",
            "Try...",
            "...each.",
            "Out of stock...",
            "...gets one response.",
            "Unknown...",
            "...gets another.",
        ]),
    ],
    applications=[
        dict(title="Shops", body="OutOfStockError, EmptyBasketError, InvalidCouponError."),
        dict(title="Banking", body="InsufficientFundsError, AccountLockedError."),
        dict(title="Games", body="IllegalMoveError, GameOverError."),
        dict(title="Libraries", body="Packages define their own errors so users can catch them precisely."),
    ],
    comparison=dict(
        title="Built-in or custom?",
        intro="Choosing the exception to raise.",
        columns=["Situation", "Choose", "Example"],
        rows=[
            ["general bad value", "built-in", "`ValueError(\"age can't be negative\")`"],
            ["a rule of your program", "custom", "`OutOfStockError(\"no pens\")`"],
            ["custom, but old code catches ValueError", "custom based on ValueError", "`class NegativeAmountError(ValueError)`"],
            ["several related rules", "a custom family", "`BankError` → `InsufficientFundsError`"],
        ],
    ),
    mistakes=[
        mistake("Forgetting the base type", '''
            class OutOfStockError:
                pass

            raise OutOfStockError("none")     # TypeError
        ''', '''
            class OutOfStockError(Exception):
                pass

            raise OutOfStockError("none")
        ''', "It must be based on Exception to be raised."),
        mistake("Using it before defining it", '''
            raise PinError("wrong")       # NameError
            class PinError(Exception):
                pass
        ''', '''
            class PinError(Exception):
                pass
            raise PinError("wrong")
        ''', "Define exception types at the top of the file."),
        mistake("Parent handler first", '''
            except BankError:
                ...
            except AccountLockedError:    # never reached
                ...
        ''', '''
            except AccountLockedError:
                ...
            except BankError:
                ...
        ''', "Specific types before their parents."),
        mistake("A custom error for everything", '''
            class NumberTooSmallForAgeFieldError(Exception):
                pass
        ''', '''
            raise ValueError("age can't be negative")
        ''', "Use a built-in when it already describes the problem."),
    ],
    best=[
        "End custom exception names with Error.",
        "Base them on Exception (or a fitting built-in like ValueError).",
        "Define them near the top of the file.",
        "Group related ones under a parent.",
        "Always raise them with a helpful message.",
    ],
    summary=[
        "`class MyError(Exception): pass` creates a new exception type.",
        "Raise and catch it like any built-in exception.",
        "A parent type catches all its children.",
        "Basing one on ValueError keeps old handlers working.",
        "Use custom exceptions for your program's own rules.",
    ],
    quiz=[
        output('''
            class EmptyError(Exception):
                pass

            try:
                raise EmptyError("nothing here")
            except EmptyError as e:
                print(e)
        ''', ["nothing here", "EmptyError", "EmptyError: nothing here"], 0, "str(e) is the message.",
            whys={1: "That's the type's name, not the message.", 2: "print(e) shows only the message."}, topic="Raising and catching your own"),
        output('''
            class ShopError(Exception):
                pass

            class StockError(ShopError):
                pass

            try:
                raise StockError("none")
            except ShopError:
                print("shop")
            except StockError:
                print("stock")
        ''', ["shop", "stock", "shop\nstock"], 0, "ShopError is checked first and is StockError's parent.",
            whys={1: "The parent handler comes first.", 2: "Only one handler runs."}, topic="Exception families"),
        output('''
            class NegativeError(ValueError):
                pass

            try:
                raise NegativeError("-5")
            except ValueError:
                print("value")
        ''', ["value", "Nothing is printed", "-5"], 0, "NegativeError is a kind of ValueError.",
            whys={1: "The handler matches the parent type.", 2: "The handler prints \"value\"."}, topic="Building on built-in exceptions"),
        output('''
            class PinError(Exception):
                pass

            print(issubclass(PinError, Exception), issubclass(PinError, ValueError))
        ''', ["True False", "True True", "False False"], 0, "PinError is based on Exception only.",
            whys={1: "It isn't based on ValueError.", 2: "It is based on Exception."}, topic="Defining an exception"),
        choice("Which line defines a custom exception?", ["class LockedError(Exception): pass", "def LockedError(Exception): pass", "LockedError = Exception", "raise LockedError"], 0,
               "A class based on Exception.",
               whys={1: "def defines a function.", 2: "That's just another name for Exception.", 3: "That raises; it doesn't define."}, topic="Defining an exception"),
        choice("When is a custom exception the best choice?", ["For a rule of your own program, like an out-of-stock item", "For any negative number", "Instead of every built-in exception", "Only when printing errors"], 0,
               "Custom exceptions describe your program's own problems.",
               whys={1: "ValueError already fits.", 2: "Built-ins are often right.", 3: "Printing is unrelated."}, topic="When to create one"),
        error('''
            class LockedError:
                pass

            raise LockedError("locked")
        ''', 3, "LockedError isn't based on Exception, so it can't be raised: TypeError.", raises="TypeError", topic="Defining an exception"),
        blanks("Complete the code so it prints `too low`.", '''
            class LowError(___):
                pass

            try:
                raise LowError("too low")
            except ___ as e:
                print(e)
        ''', ["Exception", "LowError", "ValueError", "print"], ["Exception", "LowError"], "Base it on Exception; catch it by name.", expect="too low", topic="Raising and catching your own"),
        match([["class AppError(Exception): pass", "A new exception type"], ["class LoginError(AppError): pass", "A child in a family"], ["class AmountError(ValueError): pass", "Based on a built-in"], ["except AppError:", "Catches the whole family"]],
              prompt="Match each line to its meaning.", topic="Exception families"),
        arrange("Arrange the lines so the program prints `wrong PIN`.", ["class PinError(Exception):", "    pass", "try:", '    raise PinError("wrong PIN")', "except PinError as e:", "    print(e)"],
                "Define the type first, then raise and catch it.", expect="wrong PIN", topic="Raising and catching your own"),
        write('Define `GameOverError` based on Exception, raise it with the message `no lives left`, catch it and print the message.', "no lives left", '''
            class GameOverError(Exception):
                pass

            try:
                raise GameOverError("no lives left")
            except GameOverError as e:
                print(e)
        ''', "class GameOverError(Exception): pass", topic="Defining an exception"),
    ],
    tasks=[
        task("easy", "Your first exception", "Define `EmptyNameError` based on Exception. Raise it with `name is empty`, catch it and print `Error: name is empty`:\n\n```\nError: name is empty\n```",
             requirements=["Define the class; raise and catch it."], constraints=ERR, starter="",
             solution='class EmptyNameError(Exception):\n    pass\n\ntry:\n    raise EmptyNameError("name is empty")\nexcept EmptyNameError as e:\n    print("Error:", e)', out="Error: name is empty",
             tests=[T("class", is_exc("EmptyNameError"), True, hidden=True)], hints=["class EmptyNameError(Exception):\n    pass", "except EmptyNameError as e:"]),
        task("easy", "Raise it from a function", "Define `TooYoungError`. Write `enter(age)` that raises it with `must be 12 or older` when age < 12, else returns `Welcome`:\n\n```\nWelcome\nmust be 12 or older\n```",
             requirements=["Raise TooYoungError in enter."], constraints=ERR, starter="",
             solution='class TooYoungError(Exception):\n    pass\n\ndef enter(age):\n    if age < 12:\n        raise TooYoungError("must be 12 or older")\n    return "Welcome"\n\nprint(enter(14))\ntry:\n    enter(9)\nexcept TooYoungError as e:\n    print(e)', out="Welcome\nmust be 12 or older",
             tests=[T("raises", "[_raises(enter, 11), _raises(enter, 12)]", ["TooYoungError", None], hidden=True), T("class", is_exc("TooYoungError"), True, hidden=True)], hints=["Define the class first.", "if age < 12: raise TooYoungError(...)"]),
        task("easy", "Print the type name", "Define `PinError`. Raise it with `wrong PIN` and print the type name and the message:\n\n```\nPinError: wrong PIN\n```",
             requirements=["Use type(e).__name__."], constraints=ERR, starter="",
             solution='class PinError(Exception):\n    pass\n\ntry:\n    raise PinError("wrong PIN")\nexcept PinError as e:\n    print(f"{type(e).__name__}: {e}")', out="PinError: wrong PIN",
             tests=[T("class", is_exc("PinError"), True, hidden=True)], hints=["type(e).__name__ gives the name.", "f\"{type(e).__name__}: {e}\""]),
        task("easy", "Based on ValueError", "Define `NegativeError` based on ValueError. Write `ensure_positive(n)` that raises it for negatives. Catch it with `except ValueError`:\n\n```\n5\ncaught: -3 is negative\n```",
             requirements=["Base NegativeError on ValueError."], constraints=ERR, starter="",
             solution='class NegativeError(ValueError):\n    pass\n\ndef ensure_positive(n):\n    if n < 0:\n        raise NegativeError(f"{n} is negative")\n    return n\n\nprint(ensure_positive(5))\ntry:\n    ensure_positive(-3)\nexcept ValueError as e:\n    print("caught:", e)', out="5\ncaught: -3 is negative",
             tests=[T("class", is_exc("NegativeError", "ValueError"), True, hidden=True), T("raises", "_raises(ensure_positive, -1)", "NegativeError", hidden=True)], hints=["class NegativeError(ValueError):", "except ValueError still catches it."]),
        task("easy", "Empty basket", "Define `EmptyBasketError`. Write `total(basket)` that raises it with `basket is empty` for an empty list, else returns the sum:\n\n```\n7.5\nbasket is empty\n```",
             requirements=["Raise EmptyBasketError."], constraints=ERR, starter="",
             solution='class EmptyBasketError(Exception):\n    pass\n\ndef total(basket):\n    if not basket:\n        raise EmptyBasketError("basket is empty")\n    return sum(basket)\n\nprint(total([2.5, 5]))\ntry:\n    total([])\nexcept EmptyBasketError as e:\n    print(e)', out="7.5\nbasket is empty",
             tests=[T("raises", "_raises(total, [])", "EmptyBasketError", hidden=True), T("value", "total([1])", 1, hidden=True)], hints=["if not basket:", "raise EmptyBasketError(\"basket is empty\")"]),
        task("intermediate", "Two custom errors", "Define `UnknownItemError` and `OutOfStockError`. Write `buy(item)` using STOCK that raises the right one (message: the item), else decreases the stock and returns `bought ITEM`. Handle each differently:\n\n```\nbought pen\npad: sold out\nink: not sold here\n```",
             requirements=["Two classes, two except blocks."], constraints=ERR, starter='STOCK = {"pen": 3, "pad": 0}\n',
             solution='STOCK = {"pen": 3, "pad": 0}\n\nclass UnknownItemError(Exception):\n    pass\n\nclass OutOfStockError(Exception):\n    pass\n\ndef buy(item):\n    if item not in STOCK:\n        raise UnknownItemError(item)\n    if STOCK[item] == 0:\n        raise OutOfStockError(item)\n    STOCK[item] -= 1\n    return f"bought {item}"\n\nfor item in ["pen", "pad", "ink"]:\n    try:\n        print(buy(item))\n    except OutOfStockError as e:\n        print(f"{e}: sold out")\n    except UnknownItemError as e:\n        print(f"{e}: not sold here")',
             out="bought pen\npad: sold out\nink: not sold here", tests=[T("stock", "(buy('pen'), STOCK['pen'])", ("bought pen", 1), hidden=True), T("raises", "[_raises(buy, 'x'), _raises(buy, 'pad')]", ["UnknownItemError", "OutOfStockError"], hidden=True)], hints=["Check whether the item exists first.", "One except per custom type."]),
        task("intermediate", "A family of errors", "Define `BankError`, and `InsufficientFundsError` and `NegativeAmountError` based on it. Write `withdraw(balance, amount)` that raises them with messages `amount must be positive` and `balance is only B`. Catch both with one `except BankError`:\n\n```\n60\nBankError: amount must be positive\nBankError: balance is only 60\n```\n\n(Print `BankError: ` and the message, whichever child it was.)",
             requirements=["Both children are based on BankError."], constraints=ERR, starter="",
             solution='class BankError(Exception):\n    pass\n\nclass InsufficientFundsError(BankError):\n    pass\n\nclass NegativeAmountError(BankError):\n    pass\n\ndef withdraw(balance, amount):\n    if amount <= 0:\n        raise NegativeAmountError("amount must be positive")\n    if amount > balance:\n        raise InsufficientFundsError(f"balance is only {balance}")\n    return balance - amount\n\nbalance = withdraw(100, 40)\nprint(balance)\nfor amount in [-5, 80]:\n    try:\n        balance = withdraw(balance, amount)\n    except BankError as e:\n        print("BankError:", e)',
             out="60\nBankError: amount must be positive\nBankError: balance is only 60",
             tests=[T("family", f"({is_exc('InsufficientFundsError', 'BankError')}) and ({is_exc('NegativeAmountError', 'BankError')})", True, hidden=True), T("types", "[_raises(withdraw, 10, 0), _raises(withdraw, 10, 11)]", ["NegativeAmountError", "InsufficientFundsError"], hidden=True)],
             hints=["class InsufficientFundsError(BankError):", "except BankError catches both children."]),
        task("intermediate", "Specific then general", "Using the classes given, handle `AccountLockedError` with `Call the bank`, and any other `BankError` with `Problem: MESSAGE`:\n\n```\nProblem: balance too low\nCall the bank\n```",
             requirements=["Specific handler first."], constraints=ERR,
             starter='class BankError(Exception):\n    pass\n\nclass AccountLockedError(BankError):\n    pass\n\nPROBLEMS = [BankError("balance too low"), AccountLockedError("3 wrong PINs")]\n',
             solution='class BankError(Exception):\n    pass\n\nclass AccountLockedError(BankError):\n    pass\n\nPROBLEMS = [BankError("balance too low"), AccountLockedError("3 wrong PINs")]\nfor problem in PROBLEMS:\n    try:\n        raise problem\n    except AccountLockedError:\n        print("Call the bank")\n    except BankError as e:\n        print("Problem:", e)',
             out="Problem: balance too low\nCall the bank", tests=[T("try", HAS_TRY, True, hidden=True)], hints=["raise problem inside try.", "AccountLockedError before BankError."]),
        task("intermediate", "Coupon checker", "Define `CouponError`. Write `apply_coupon(total, code)` using COUPONS (percent off). Raise CouponError for an unknown code (`unknown code: CODE`) or a total under £20 (`spend at least £20`). Return the new total rounded to 2 places:\n\n```\n27.0\nunknown code: FREE\nspend at least £20\n```",
             requirements=["Raise CouponError."], constraints=ERR, starter='COUPONS = {"SAVE10": 10, "HALF": 50}\n',
             solution='COUPONS = {"SAVE10": 10, "HALF": 50}\n\nclass CouponError(Exception):\n    pass\n\ndef apply_coupon(total, code):\n    if code not in COUPONS:\n        raise CouponError(f"unknown code: {code}")\n    if total < 20:\n        raise CouponError("spend at least £20")\n    return round(total * (100 - COUPONS[code]) / 100, 2)\n\nfor total, code in [(30, "SAVE10"), (30, "FREE"), (15, "HALF")]:\n    try:\n        print(apply_coupon(total, code))\n    except CouponError as e:\n        print(e)',
             out="27.0\nunknown code: FREE\nspend at least £20", tests=[T("half", "apply_coupon(20, 'HALF')", 10.0, hidden=True), T("raises", "_raises(apply_coupon, 19.99, 'HALF')", "CouponError", hidden=True)], hints=["Check the code first, then the total.", "total * (100 - percent) / 100"]),
        task("intermediate", "Convert errors", "Define `BadScoreError` based on ValueError. Write `parse_score(text)` that turns int()'s ValueError into `BadScoreError(\"not a number: TEXT\")`, and raises `BadScoreError(\"out of range: N\")` outside 0-10:\n\n```\n7\nnot a number: seven\nout of range: 12\n```",
             requirements=["Raise BadScoreError inside the except block."], constraints=ERR, starter='TEXTS = ["7", "seven", "12"]\n',
             solution='TEXTS = ["7", "seven", "12"]\n\nclass BadScoreError(ValueError):\n    pass\n\ndef parse_score(text):\n    try:\n        n = int(text)\n    except ValueError:\n        raise BadScoreError(f"not a number: {text}")\n    if not 0 <= n <= 10:\n        raise BadScoreError(f"out of range: {n}")\n    return n\n\nfor t in TEXTS:\n    try:\n        print(parse_score(t))\n    except BadScoreError as e:\n        print(e)',
             out="7\nnot a number: seven\nout of range: 12", tests=[T("edges", "[parse_score('0'), parse_score('10'), _raises(parse_score, '-1'), _raises(parse_score, '')]", [0, 10, "BadScoreError", "BadScoreError"], hidden=True)], hints=["Catch int's ValueError and raise your own.", "Check the range after converting."]),
        task("advanced", "Library loans", "Define `LibraryError`, with children `NotInCatalogueError`, `AlreadyOnLoanError` and `LoanLimitError`. Write `lend(title, member)` using BOOKS (title → borrower or None) and LOANS (member → count, max 2). Raise the right error, else lend it and return `TITLE lent to MEMBER`. Run REQUESTS, printing results or `TYPE: MESSAGE`:\n\n```\nDune lent to ana\nAlreadyOnLoanError: Dune is with ana\nEmma lent to ana\nLoanLimitError: ana already has 2 books\nNotInCatalogueError: Ulysses\n```",
             requirements=["Three children of LibraryError; one except LibraryError handler."], constraints=ERR,
             starter='BOOKS = {"Dune": None, "Emma": None, "Kim": None}\nLOANS = {}\nREQUESTS = [("Dune", "ana"), ("Dune", "ben"), ("Emma", "ana"), ("Kim", "ana"), ("Ulysses", "ben")]\n',
             solution='BOOKS = {"Dune": None, "Emma": None, "Kim": None}\nLOANS = {}\nREQUESTS = [("Dune", "ana"), ("Dune", "ben"), ("Emma", "ana"), ("Kim", "ana"), ("Ulysses", "ben")]\n\nclass LibraryError(Exception):\n    pass\n\nclass NotInCatalogueError(LibraryError):\n    pass\n\nclass AlreadyOnLoanError(LibraryError):\n    pass\n\nclass LoanLimitError(LibraryError):\n    pass\n\ndef lend(title, member):\n    if title not in BOOKS:\n        raise NotInCatalogueError(title)\n    if BOOKS[title] is not None:\n        raise AlreadyOnLoanError(f"{title} is with {BOOKS[title]}")\n    if LOANS.get(member, 0) >= 2:\n        raise LoanLimitError(f"{member} already has 2 books")\n    BOOKS[title] = member\n    LOANS[member] = LOANS.get(member, 0) + 1\n    return f"{title} lent to {member}"\n\nfor title, member in REQUESTS:\n    try:\n        print(lend(title, member))\n    except LibraryError as e:\n        print(f"{type(e).__name__}: {e}")',
             out="Dune lent to ana\nAlreadyOnLoanError: Dune is with ana\nEmma lent to ana\nLoanLimitError: ana already has 2 books\nNotInCatalogueError: Ulysses",
             tests=[T("family", f"({is_exc('NotInCatalogueError', 'LibraryError')}) and ({is_exc('AlreadyOnLoanError', 'LibraryError')}) and ({is_exc('LoanLimitError', 'LibraryError')})", True, hidden=True), T("kim", "(lend('Kim', 'ben'), BOOKS['Kim'], LOANS['ben'])", ("Kim lent to ben", "ben", 1), hidden=True)],
             hints=["Three classes based on LibraryError.", "Check the catalogue, then the loan, then the limit."]),
        task("advanced", "Order validator", "Define `OrderError` and children `MissingFieldError`, `BadQuantityError`. Write `validate(order)` for a dictionary: raise MissingFieldError(`missing FIELD`) if `item` or `qty` is missing, BadQuantityError(`qty must be 1-10, got Q`) if qty isn't an int from 1 to 10. Return `OK: QTY x ITEM`. Count each error type:\n\n```\nOK: 2 x pen\nmissing qty\nqty must be 1-10, got 0\nqty must be 1-10, got 'three'\nmissing item\n{'MissingFieldError': 2, 'BadQuantityError': 2}\n```",
             requirements=["Raise the custom errors; count by type name."], constraints=ERR,
             starter='ORDERS = [{"item": "pen", "qty": 2}, {"item": "pad"}, {"item": "ink", "qty": 0}, {"item": "cap", "qty": "three"}, {"qty": 1}]\n',
             solution='ORDERS = [{"item": "pen", "qty": 2}, {"item": "pad"}, {"item": "ink", "qty": 0}, {"item": "cap", "qty": "three"}, {"qty": 1}]\n\nclass OrderError(Exception):\n    pass\n\nclass MissingFieldError(OrderError):\n    pass\n\nclass BadQuantityError(OrderError):\n    pass\n\ndef validate(order):\n    for field in ["item", "qty"]:\n        if field not in order:\n            raise MissingFieldError(f"missing {field}")\n    qty = order["qty"]\n    if not isinstance(qty, int) or not 1 <= qty <= 10:\n        raise BadQuantityError(f"qty must be 1-10, got {qty!r}")\n    return f"OK: {qty} x {order[\'item\']}"\n\ncounts = {}\nfor order in ORDERS:\n    try:\n        print(validate(order))\n    except OrderError as e:\n        print(e)\n        name = type(e).__name__\n        counts[name] = counts.get(name, 0) + 1\nprint(counts)',
             out="OK: 2 x pen\nmissing qty\nqty must be 1-10, got 0\nqty must be 1-10, got 'three'\nmissing item\n{'MissingFieldError': 2, 'BadQuantityError': 2}",
             tests=[T("ten", "validate({'item': 'a', 'qty': 10})", "OK: 10 x a", hidden=True), T("eleven", "_raises(validate, {'item': 'a', 'qty': 11})", "BadQuantityError", hidden=True)], hints=["Check item before qty.", "{qty!r} adds quotes around text."]),
        task("advanced", "Lift controller", "Define `LiftError` and children `NoSuchFloorError` and `OverloadError`. Write `ride(floor, people)` for a lift with floors 0-5 and a limit of 6 people. Raise NoSuchFloorError(`no floor F`) or OverloadError(`P people, limit 6`). Return `Going to floor F`. Read `floor people` lines until `done`, also catching ValueError for bad input (`Type: floor people`):\n\n```\nRequest: 3 4\nGoing to floor 3\nRequest: 9 2\nNoSuchFloorError: no floor 9\nRequest: 2 8\nOverloadError: 8 people, limit 6\nRequest: two 1\nType: floor people\nRequest: done\n```",
             requirements=["Custom errors plus ValueError."], constraints=ERR + INP, starter="", stdin="3 4\n9 2\n2 8\ntwo 1\ndone\n",
             solution='class LiftError(Exception):\n    pass\n\nclass NoSuchFloorError(LiftError):\n    pass\n\nclass OverloadError(LiftError):\n    pass\n\ndef ride(floor, people):\n    if not 0 <= floor <= 5:\n        raise NoSuchFloorError(f"no floor {floor}")\n    if people > 6:\n        raise OverloadError(f"{people} people, limit 6")\n    return f"Going to floor {floor}"\n\nwhile True:\n    line = input("Request: ")\n    if line == "done":\n        break\n    try:\n        floor_text, people_text = line.split()\n        print(ride(int(floor_text), int(people_text)))\n    except LiftError as e:\n        print(f"{type(e).__name__}: {e}")\n    except ValueError:\n        print("Type: floor people")',
             out="Request: 3 4\nGoing to floor 3\nRequest: 9 2\nNoSuchFloorError: no floor 9\nRequest: 2 8\nOverloadError: 8 people, limit 6\nRequest: two 1\nType: floor people\nRequest: done", sample_lines=2,
             tests=[T("edges", "[ride(0, 6), _raises(ride, -1, 1), _raises(ride, 5, 7)]", ["Going to floor 0", "NoSuchFloorError", "OverloadError"], hidden=True)], hints=["Unpack and convert inside the try.", "Separate handlers for LiftError and ValueError."]),
        task("debugging", "Fix: missing base type", "This crashes with TypeError because the class isn't an exception. Fix the class line:\n\n```\nCaught: too hot\n```",
             requirements=["Keep the class name."], constraints=ERR, starter='class TooHotError:\n    pass\n\ntry:\n    raise TooHotError("too hot")\nexcept TooHotError as e:\n    print("Caught:", e)\n',
             solution='class TooHotError(Exception):\n    pass\n\ntry:\n    raise TooHotError("too hot")\nexcept TooHotError as e:\n    print("Caught:", e)', out="Caught: too hot", tests=[T("class", is_exc("TooHotError"), True, hidden=True)], hints=["Only exceptions can be raised.", "class TooHotError(Exception):"]),
        task("debugging", "Fix: unreachable handler", "A locked account should print `Locked: call us`, but the parent handler catches it first. Fix the order:\n\n```\nLocked: call us\n```",
             requirements=["Keep both handlers."], constraints=ERR, starter='class AppError(Exception):\n    pass\n\nclass LockedError(AppError):\n    pass\n\ntry:\n    raise LockedError("call us")\nexcept AppError as e:\n    print("App problem:", e)\nexcept LockedError as e:\n    print("Locked:", e)\n',
             solution='class AppError(Exception):\n    pass\n\nclass LockedError(AppError):\n    pass\n\ntry:\n    raise LockedError("call us")\nexcept LockedError as e:\n    print("Locked:", e)\nexcept AppError as e:\n    print("App problem:", e)', out="Locked: call us", hints=["LockedError is a kind of AppError.", "Specific first."]),
        task("real-world", "Cash machine", "Define `ATMError` and children `WrongPinError`, `CardBlockedError`, `InsufficientFundsError`. PIN is 1234, balance £100. Read lines until `done`: `pin N` or `take N`. Three wrong PINs block the card (every later line raises CardBlockedError: `card blocked`). Taking money needs a correct PIN first (`enter your PIN first`, as WrongPinError), and enough money (`balance is £B`). Print results or `TYPE: MESSAGE`:\n\n```\nATM: take 20\nWrongPinError: enter your PIN first\nATM: pin 1111\nWrongPinError: wrong PIN (2 tries left)\nATM: pin 1234\nPIN accepted\nATM: take 150\nInsufficientFundsError: balance is £100\nATM: take 40\nTake your £40, balance £60\nATM: done\n```",
             requirements=["Three custom children of ATMError."], constraints=ERR + INP, starter="", stdin="take 20\npin 1111\npin 1234\ntake 150\ntake 40\ndone\n",
             solution='class ATMError(Exception):\n    pass\n\nclass WrongPinError(ATMError):\n    pass\n\nclass CardBlockedError(ATMError):\n    pass\n\nclass InsufficientFundsError(ATMError):\n    pass\n\nPIN = 1234\nbalance = 100\ntries = 3\nunlocked = False\n\ndef handle(command, number):\n    global balance, tries, unlocked\n    if tries == 0:\n        raise CardBlockedError("card blocked")\n    if command == "pin":\n        if number == PIN:\n            unlocked = True\n            return "PIN accepted"\n        tries -= 1\n        if tries == 0:\n            raise CardBlockedError("card blocked")\n        raise WrongPinError(f"wrong PIN ({tries} tries left)")\n    if not unlocked:\n        raise WrongPinError("enter your PIN first")\n    if number > balance:\n        raise InsufficientFundsError(f"balance is £{balance}")\n    balance -= number\n    return f"Take your £{number}, balance £{balance}"\n\nwhile True:\n    line = input("ATM: ")\n    if line == "done":\n        break\n    try:\n        command, text = line.split()\n        print(handle(command, int(text)))\n    except ATMError as e:\n        print(f"{type(e).__name__}: {e}")\n    except ValueError:\n        print("Type: pin N or take N")',
             out="ATM: take 20\nWrongPinError: enter your PIN first\nATM: pin 1111\nWrongPinError: wrong PIN (2 tries left)\nATM: pin 1234\nPIN accepted\nATM: take 150\nInsufficientFundsError: balance is £100\nATM: take 40\nTake your £40, balance £60\nATM: done", sample_lines=2,
             tests=[T("blocked", "run_program('pin 1\\npin 2\\npin 3\\npin 1234\\ndone\\n').split(chr(10))[-3:-1]", ["ATM: pin 1234", "CardBlockedError: card blocked"], hidden=True)],
             hints=["Keep the state (balance, tries, unlocked) in globals.", "Check for a blocked card first in every command."]),
    ],
    challenge=challenge("Intermediate", "Temperature guard",
        "Define `TemperatureError` based on ValueError. Write `to_fahrenheit(c)` that raises it with `below absolute zero: C` when c < -273.15, else returns c * 9 / 5 + 32. Convert each value, printing results or the error:\n\n```\n212.0\n-40.0\nbelow absolute zero: -300\n```",
        requirements=["Base TemperatureError on ValueError."], constraints=ERR, starter='TEMPS = [100, -40, -300]\n',
        solution='TEMPS = [100, -40, -300]\n\nclass TemperatureError(ValueError):\n    pass\n\ndef to_fahrenheit(c):\n    if c < -273.15:\n        raise TemperatureError(f"below absolute zero: {c}")\n    return c * 9 / 5 + 32\n\nfor c in TEMPS:\n    try:\n        print(to_fahrenheit(c))\n    except TemperatureError as e:\n        print(e)',
        out="212.0\n-40.0\nbelow absolute zero: -300",
        tests=[T("class", is_exc("TemperatureError", "ValueError"), True, hidden=True), T("raises", "_raises(to_fahrenheit, -274)", "TemperatureError", hidden=True)],
        hints=["class TemperatureError(ValueError):", "Check c < -273.15 first."]),
)

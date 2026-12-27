"""Module 10, lessons 5-6: Multiple exceptions and else."""
from lib import *
from m10_l1_2 import ERR, INP, defines
from m10_l3_4 import HAS_TRY, NO_BARE

HAS_ELSE = "any(type(n).__name__ == 'Try' and n.orelse for n in __import__('ast').walk(_tree()))"
MULTI = "any(type(n).__name__ == 'Try' and len(n.handlers) >= 2 for n in __import__('ast').walk(_tree()))"
TUPLE_EXCEPT = "any(type(n).__name__ == 'ExceptHandler' and type(n.type).__name__ == 'Tuple' for n in __import__('ast').walk(_tree()))"

L5 = lesson(
    title="Multiple exceptions",
    minutes=40,
    objectives=[
        "Handle different exceptions with separate except blocks.",
        "Catch several types in one block with a tuple.",
        "Order except blocks from specific to general.",
        "Use exception families such as LookupError and ArithmeticError.",
        "Use `except Exception` carefully, as a last resort.",
    ],
    intro=P("""
        Real code can fail in more than one way. Converting and dividing user input can raise `ValueError` **or** `ZeroDivisionError`; looking up nested data can raise `KeyError` **or** `IndexError`.

        Each problem deserves its own response, and Python lets you write a handler for each.
    """),
    definition=P("""
        A `try` statement can have **several except blocks**. Python checks them **in order** and runs the first one that matches:

        ```
        try:
            n = int(text)
            print(100 / n)
        except ValueError:
            print("Not a number")
        except ZeroDivisionError:
            print("Can't be zero")
        ```

        A tuple catches several types with one handler: `except (KeyError, IndexError):`.
    """),
    why=P("""
        - **Precise messages**: tell users exactly what went wrong.
        - **Different recovery**: retry for bad input, use a default for missing data.
        - **Fewer surprises**: unexpected exceptions still show up instead of being swallowed.
    """),
    how=P("""
        When an exception happens in the `try` block, Python walks down the except blocks:

        1. Does this block's type match the exception, **or a parent of it**?
        2. The first match runs; the others are skipped.
        3. No match: the exception continues outward (and may crash the program).

        Exceptions form **families**. `KeyError` and `IndexError` are both kinds of `LookupError`; `ZeroDivisionError` is an `ArithmeticError`; almost all are kinds of `Exception`. So put **specific** handlers before **general** ones, or the general one will catch everything first.
    """),
    syntax=dict(
        code=D('''
            data = {"scores": [70, 85]}
            try:
                print(data["scores"][5])
            except KeyError:
                print("No such key")
            except IndexError:
                print("No such position")
        '''),
        notes=[
            "Nested data: a dict holding a list.",
            "Start the risky lookup.",
            "The key exists but index 5 doesn't.",
            "Checked first: doesn't match.",
            "Skipped.",
            "Checked next: matches.",
            "This runs.",
        ],
    ),
    explanation=[
        dict(heading="Several except blocks", body=P("""
            ```
            try:
                ...
            except ValueError:
                ...
            except ZeroDivisionError:
                ...
            ```

            Only **one** handler runs per exception: the first that matches.
        """)),
        dict(heading="One block for several types", body=P("""
            When the response is the same, group the types in a tuple:

            ```
            try:
                value = row[index][key]
            except (IndexError, KeyError):
                value = None
            ```

            `except (A, B) as e:` still gives you the exception, so `type(e).__name__` says which one it was.
        """)),
        dict(heading="Order of except blocks", body=P("""
            ```
            try:
                x = [1, 2][5]
            except LookupError:
                print("general")      # catches IndexError first!
            except IndexError:
                print("specific")     # never reached
            ```

            Put the most specific types first.
        """)),
        dict(heading="Exception families", body=P("""
            | Parent | Includes |
            |---|---|
            | `LookupError` | `KeyError`, `IndexError` |
            | `ArithmeticError` | `ZeroDivisionError`, `OverflowError` |
            | `Exception` | almost everything above |

            `issubclass(KeyError, LookupError)` is `True`.
        """)),
        dict(heading="Catching Exception as a last resort", body=P("""
            ```
            except Exception as e:
                print("Unexpected problem:", type(e).__name__, e)
            ```

            It catches almost any error, which can hide bugs. Use it last, report what happened, and prefer specific types above it.
        """)),
    ],
    examples=[
        example("Two different problems", '''
            def hundred_over(text):
                try:
                    return 100 / int(text)
                except ValueError:
                    return "not a number"
                except ZeroDivisionError:
                    return "can't be zero"

            print(hundred_over("4"))
            print(hundred_over("x"))
            print(hundred_over("0"))
        ''', "25.0\nnot a number\ncan't be zero", [
            "Two things can go wrong here.",
            "Try both steps.",
            "int() or the division may fail.",
            "Bad text...",
            "...gets this message.",
            "Zero...",
            "...gets this one.",
            "Works.",
            "ValueError.",
            "ZeroDivisionError.",
        ]),
        example("A tuple of types", '''
            records = [{"name": "Ana"}, {"name": "Ben"}]
            for i, key in [(0, "name"), (5, "name"), (1, "age")]:
                try:
                    print(records[i][key])
                except (IndexError, KeyError) as e:
                    print("missing:", type(e).__name__)
        ''', "Ana\nmissing: IndexError\nmissing: KeyError", [
            "A list of dictionaries.",
            "Some lookups to try.",
            "Try...",
            "...the nested lookup.",
            "Either kind of miss is handled the same way.",
            "type(e) says which it was.",
        ]),
        example("Exception families", '''
            print(issubclass(KeyError, LookupError))
            print(issubclass(ZeroDivisionError, ArithmeticError))
            try:
                {}["x"]
            except LookupError:
                print("caught by the parent type")
        ''', "True\nTrue\ncaught by the parent type", [
            "KeyError is a kind of LookupError.",
            "ZeroDivisionError is a kind of ArithmeticError.",
            "Try...",
            "...a missing key.",
            "The parent type matches...",
            "...so this runs.",
        ]),
        example("Specific first", '''
            for value in [[1, 2], {"a": 1}]:
                try:
                    value[3]
                except IndexError:
                    print("list too short")
                except LookupError:
                    print("some other lookup problem")
        ''', "list too short\nsome other lookup problem", [
            "A list, then a dictionary.",
            "Try...",
            "...index 3 (or key 3).",
            "Specific: lists.",
            "Handled.",
            "General: catches the KeyError.",
            "Handled.",
        ]),
        example("A last-resort handler", '''
            def safe_run(task):
                try:
                    return task()
                except (ValueError, ZeroDivisionError):
                    return "bad input"
                except Exception as e:
                    return "unexpected: " + type(e).__name__

            print(safe_run(lambda: 1 / 0))
            print(safe_run(lambda: [].pop()))
        ''', "bad input\nunexpected: IndexError", [
            "Runs any function.",
            "Try it.",
            "Call it.",
            "Expected problems...",
            "...get a plain message.",
            "Anything else...",
            "...is reported by name, last.",
            "ZeroDivisionError: expected.",
            "IndexError: unexpected.",
        ]),
    ],
    applications=[
        dict(title="Calculators", body="Bad numbers and division by zero need different messages."),
        dict(title="Nested data", body="Catch KeyError and IndexError together when reading JSON-like data."),
        dict(title="Batch jobs", body="A final `except Exception` logs unexpected failures and moves on."),
        dict(title="APIs", body="Different responses for missing, invalid and forbidden requests."),
    ],
    comparison=dict(
        title="Ways to catch more than one exception",
        intro="Choosing the right shape.",
        columns=["Form", "Use when", "Example"],
        rows=[
            ["Separate blocks", "each needs its own response", "`except ValueError:` ... `except KeyError:`"],
            ["Tuple", "the response is the same", "`except (KeyError, IndexError):`"],
            ["Parent type", "the whole family is handled alike", "`except LookupError:`"],
            ["`Exception`", "last resort, with reporting", "`except Exception as e:`"],
        ],
    ),
    mistakes=[
        mistake("General before specific", '''
            except Exception:
                ...
            except ValueError:      # never reached
                ...
        ''', '''
            except ValueError:
                ...
            except Exception:
                ...
        ''', "The first matching block wins."),
        mistake("Forgetting the tuple brackets", '''
            except KeyError, IndexError:
                ...
        ''', '''
            except (KeyError, IndexError):
                ...
        ''', "Without brackets it's a SyntaxError."),
        mistake("Swallowing everything silently", '''
            except Exception:
                pass
        ''', '''
            except Exception as e:
                print("Unexpected:", type(e).__name__, e)
        ''', "At least report what happened."),
        mistake("One message for different problems", '''
            except (ValueError, ZeroDivisionError):
                print("Error")
        ''', '''
            except ValueError:
                print("Type a number")
            except ZeroDivisionError:
                print("Zero isn't allowed")
        ''', "Tell the user what they can fix."),
    ],
    best=[
        "Order handlers from specific to general.",
        "Use a tuple when the response is identical.",
        "Give each problem a helpful message.",
        "Keep `except Exception` last and report the details.",
        "Never silently `pass` on unexpected errors.",
    ],
    summary=[
        "A try can have several except blocks; the first match runs.",
        "`except (A, B):` catches several types at once.",
        "Parent types catch their whole family.",
        "Specific handlers must come before general ones.",
        "`except Exception` is a last resort.",
    ],
    quiz=[
        output('''
            try:
                x = int("5") / 0
            except ValueError:
                print("V")
            except ZeroDivisionError:
                print("Z")
        ''', ["Z", "V", "V\nZ"], 0, "int(\"5\") works; the division fails.",
            whys={1: "\"5\" converts fine.", 2: "Only one handler runs."}, topic="Several except blocks"),
        output('''
            try:
                [1, 2][9]
            except LookupError:
                print("lookup")
            except IndexError:
                print("index")
        ''', ["lookup", "index", "lookup\nindex"], 0, "LookupError is checked first and is IndexError's parent.",
            whys={1: "The general block comes first.", 2: "Only the first match runs."}, topic="Order of except blocks"),
        output('''
            for v in ["a", "0", "2"]:
                try:
                    print(10 // int(v))
                except (ValueError, ZeroDivisionError) as e:
                    print(type(e).__name__)
        ''', ["ValueError\nZeroDivisionError\n5", "ValueError\n5", "5"], 0, "Each item fails differently or works.",
            whys={1: "\"0\" gives ZeroDivisionError.", 2: "The other two are caught, not skipped."}, topic="One block for several types"),
        output('''
            print(issubclass(IndexError, LookupError), issubclass(KeyError, ArithmeticError))
        ''', ["True False", "True True", "False False"], 0, "IndexError is a LookupError; KeyError isn't arithmetic.",
            whys={1: "KeyError is a LookupError, not an ArithmeticError.", 2: "IndexError is a LookupError."}, topic="Exception families"),
        choice("Which handler catches both `KeyError` and `IndexError`?", ["except LookupError:", "except ArithmeticError:", "except ValueError:", "except TypeError:"], 0,
               "LookupError is their parent.",
               whys={1: "That's for maths errors.", 2: "Not related.", 3: "Not related."}, topic="Exception families"),
        choice("Where should `except Exception:` go among several handlers?", ["Last", "First", "Anywhere", "It can't be combined with others"], 0,
               "General handlers go after specific ones.",
               whys={1: "It would catch everything first.", 2: "Order matters.", 3: "It can be combined."}, topic="Catching Exception as a last resort"),
        error('''
            try:
                print({}["k"])
            except ValueError:
                print("bad value")
            except ZeroDivisionError:
                print("zero")
        ''', 1, "KeyError matches neither handler, so it isn't caught.", raises="KeyError", topic="Several except blocks"),
        blanks("Complete the handler so both lookups are caught.", '''
            data = {"a": [1]}
            for key, i in [("a", 3), ("b", 0)]:
                try:
                    print(data[key][i])
                except (___, ___):
                    print("missing")
        ''', ["IndexError", "KeyError", "ValueError", "TypeError"], ["IndexError", "KeyError"], "A tuple of both lookup errors.", expect="missing\nmissing", topic="One block for several types"),
        match([["except ValueError:", "One specific type"], ["except (KeyError, IndexError):", "Several types, one response"], ["except LookupError:", "A whole family"], ["except Exception as e:", "A last resort"]],
              prompt="Match each handler to what it catches.", topic="Catching Exception as a last resort"),
        arrange("Arrange the lines so the program prints `zero`.", ["try:", "    print(1 / 0)", "except ValueError:", '    print("value")', "except ZeroDivisionError:", '    print("zero")'],
                "try, then both handlers in order.", expect="zero", topic="Order of except blocks"),
        write('Use one try with two except blocks: try `int("x") / 0`, printing `bad number` for ValueError or `zero` for ZeroDivisionError.', "bad number", '''
            try:
                int("x") / 0
            except ValueError:
                print("bad number")
            except ZeroDivisionError:
                print("zero")
        ''', "int(\"x\") fails before the division happens.", topic="Several except blocks"),
    ],
    tasks=[
        task("easy", "Two handlers", "Read a number and print 100 divided by it. Print `Not a number` or `Cannot divide by zero` for the two problems:\n\n```\nNumber: 0\nCannot divide by zero\n```",
             requirements=["Two except blocks."], constraints=ERR + INP, starter="", stdin="0\n",
             solution='try:\n    n = float(input("Number: "))\n    print(100 / n)\nexcept ValueError:\n    print("Not a number")\nexcept ZeroDivisionError:\n    print("Cannot divide by zero")', out="Number: 0\nCannot divide by zero",
             tests=[T("bad", "run_program('x\\n')", "Number: x\nNot a number", hidden=True), T("good", "run_program('8\\n')", "Number: 8\n12.5", hidden=True), T("two", MULTI, True, hidden=True)], hints=["Both steps go in one try.", "One except per problem."]),
        task("easy", "A tuple of types", "Print `CLASS[key][i]` for each lookup, or `missing` if either the key or the index doesn't exist. Use one handler with a tuple:\n\n```\nBen\nmissing\nmissing\n```",
             requirements=["except (KeyError, IndexError):"], constraints=ERR, starter='CLASS = {"9B": ["Ana", "Ben"]}\nLOOKUPS = [("9B", 1), ("9B", 5), ("10A", 0)]\n',
             solution='CLASS = {"9B": ["Ana", "Ben"]}\nLOOKUPS = [("9B", 1), ("9B", 5), ("10A", 0)]\nfor key, i in LOOKUPS:\n    try:\n        print(CLASS[key][i])\n    except (KeyError, IndexError):\n        print("missing")', out="Ben\nmissing\nmissing",
             tests=[T("tuple", TUPLE_EXCEPT, True, hidden=True)], hints=["One try inside the loop.", "except (KeyError, IndexError):"]),
        task("easy", "Catch the family", "Use one `except LookupError` handler to catch both lookups:\n\n```\nlookup failed\nlookup failed\n```",
             requirements=["except LookupError."], constraints=ERR, starter='TRIES = [lambda: [1, 2][7], lambda: {"a": 1}["b"]]\n',
             solution='TRIES = [lambda: [1, 2][7], lambda: {"a": 1}["b"]]\nfor attempt in TRIES:\n    try:\n        attempt()\n    except LookupError:\n        print("lookup failed")', out="lookup failed\nlookup failed",
             tests=[T("family", "'LookupError' in _SOURCE", True, hidden=True)], hints=["IndexError and KeyError are LookupErrors.", "Call attempt() inside the try."]),
        task("easy", "Name the error", "For each function call, print the exception's type name using one handler `except (ValueError, ZeroDivisionError, KeyError) as e`:\n\n```\nValueError\nZeroDivisionError\nKeyError\n```",
             requirements=["Use as e and type(e).__name__."], constraints=ERR, starter='CALLS = [lambda: int("x"), lambda: 1 / 0, lambda: {}["k"]]\n',
             solution='CALLS = [lambda: int("x"), lambda: 1 / 0, lambda: {}["k"]]\nfor call in CALLS:\n    try:\n        call()\n    except (ValueError, ZeroDivisionError, KeyError) as e:\n        print(type(e).__name__)', out="ValueError\nZeroDivisionError\nKeyError",
             tests=[T("tuple", TUPLE_EXCEPT, True, hidden=True)], hints=["except (...) as e:", "type(e).__name__"]),
        task("easy", "Fix the order", "The specific handler never runs. Fix the order:\n\n```\nindex too big\n```",
             requirements=["Keep both handlers."], constraints=ERR, starter='try:\n    [10, 20][4]\nexcept LookupError:\n    print("lookup problem")\nexcept IndexError:\n    print("index too big")\n',
             solution='try:\n    [10, 20][4]\nexcept IndexError:\n    print("index too big")\nexcept LookupError:\n    print("lookup problem")', out="index too big", tests=[T("both", MULTI, True, hidden=True)], hints=["The first matching handler wins.", "Specific before general."]),
        task("intermediate", "Safe nested lookup", "Write `get_score(data, name, test)` that returns `data[name][test]`, `no student` on KeyError, `no such test` on IndexError, or `bad test number` on TypeError (a non-integer index):\n\n```\n74\nno student\nno such test\nbad test number\n```",
             requirements=["Three except blocks."], constraints=ERR, starter='DATA = {"Ana": [82, 74], "Ben": [65]}\n',
             solution='DATA = {"Ana": [82, 74], "Ben": [65]}\n\ndef get_score(data, name, test):\n    try:\n        return data[name][test]\n    except KeyError:\n        return "no student"\n    except IndexError:\n        return "no such test"\n    except TypeError:\n        return "bad test number"\n\nprint(get_score(DATA, "Ana", 1))\nprint(get_score(DATA, "Cy", 0))\nprint(get_score(DATA, "Ben", 3))\nprint(get_score(DATA, "Ben", "1"))',
             out="74\nno student\nno such test\nbad test number", tests=[T("negative", "get_score(DATA, 'Ben', -1)", 65, hidden=True)], hints=["One try, three handlers.", "data[\"Ben\"][\"1\"] raises TypeError."]),
        task("intermediate", "Average from text", "Write `average_of(text)` that averages comma-separated numbers. Return `not a number` for bad values and `nothing to average` for an empty string (which makes a ZeroDivisionError):\n\n```\n4.0\nnot a number\nnothing to average\n```",
             requirements=["Catch both exceptions."], constraints=ERR, starter="",
             solution='def average_of(text):\n    try:\n        nums = [float(p) for p in text.split(",") if p.strip()]\n        return sum(nums) / len(nums)\n    except ValueError:\n        return "not a number"\n    except ZeroDivisionError:\n        return "nothing to average"\n\nprint(average_of("2, 4, 6"))\nprint(average_of("2, x"))\nprint(average_of(""))',
             out="4.0\nnot a number\nnothing to average", tests=[T("one", "average_of('7')", 7.0, hidden=True), T("two", MULTI, True, hidden=True)], hints=["Skip empty pieces with if p.strip().", "An empty list makes len 0."]),
        task("intermediate", "Parse an order", "Write `parse_order(line)` for lines like `pen 3`. Return `(item, qty, total)` using PRICES, or a message: `Type: item quantity` (wrong number of parts, ValueError from unpacking), `Quantity must be a number` (ValueError from int) or `We don't sell ITEM` (KeyError):\n\n```\n('pen', 3, 3.6)\nWe don't sell ink\nQuantity must be a number\nType: item quantity\n```",
             requirements=["Use try-except for all three problems."], constraints=ERR, starter='PRICES = {"pen": 1.2, "pad": 2.5}\n',
             solution='PRICES = {"pen": 1.2, "pad": 2.5}\n\ndef parse_order(line):\n    try:\n        item, qty_text = line.split()\n    except ValueError:\n        return "Type: item quantity"\n    try:\n        qty = int(qty_text)\n        return (item, qty, round(PRICES[item] * qty, 2))\n    except ValueError:\n        return "Quantity must be a number"\n    except KeyError:\n        return f"We don\'t sell {item}"\n\nprint(parse_order("pen 3"))\nprint(parse_order("ink 2"))\nprint(parse_order("pad two"))\nprint(parse_order("pad"))',
             out="('pen', 3, 3.6)\nWe don't sell ink\nQuantity must be a number\nType: item quantity", tests=[T("pad", "parse_order('pad 4')", ("pad", 4, 10.0), hidden=True)], hints=["Unpacking the wrong number of parts raises ValueError.", "A second try for int() and the price lookup."]),
        task("intermediate", "Count the problems", "Run every function in TASKS and count how many raised each type of exception, with one `except Exception as e` handler. Print the counts sorted by name:\n\n```\nKeyError: 1\nValueError: 2\nZeroDivisionError: 1\nOK: 1\n```",
             requirements=["Use except Exception as e."], constraints=ERR, starter='TASKS = [lambda: int("a"), lambda: 5 / 0, lambda: 2 + 2, lambda: float("?"), lambda: {}["x"]]\n',
             solution='TASKS = [lambda: int("a"), lambda: 5 / 0, lambda: 2 + 2, lambda: float("?"), lambda: {}["x"]]\ncounts = {}\nok = 0\nfor task in TASKS:\n    try:\n        task()\n        ok += 1\n    except Exception as e:\n        name = type(e).__name__\n        counts[name] = counts.get(name, 0) + 1\nfor name in sorted(counts):\n    print(f"{name}: {counts[name]}")\nprint("OK:", ok)',
             out="KeyError: 1\nValueError: 2\nZeroDivisionError: 1\nOK: 1", hints=["Count the ones that work in the try.", "A dictionary of counts by type name."]),
        task("intermediate", "Retry with two messages", "Ask for a number of people to split £60 between, until it works. Print `Type a whole number` or `There must be at least one person`:\n\n```\nPeople: two\nType a whole number\nPeople: 0\nThere must be at least one person\nPeople: 4\nEach pays £15.00\n```",
             requirements=["Two except blocks in a loop."], constraints=ERR + INP, starter="", stdin="two\n0\n4\n",
             solution='while True:\n    try:\n        people = int(input("People: "))\n        share = 60 / people\n        break\n    except ValueError:\n        print("Type a whole number")\n    except ZeroDivisionError:\n        print("There must be at least one person")\nprint(f"Each pays £{share:.2f}")',
             out="People: two\nType a whole number\nPeople: 0\nThere must be at least one person\nPeople: 4\nEach pays £15.00", sample_lines=2,
             tests=[T("first", "run_program('3\\n')", "People: 3\nEach pays £20.00", hidden=True), T("two", MULTI, True, hidden=True)], hints=["Divide inside the try so zero is caught.", "break after it works."]),
        task("advanced", "Data cleaner", "Write `clean(rows)` for rows of `[name, age_text]`. Keep valid rows as `(name, age)`. Count problems in a dictionary: `short row` (IndexError), `bad age` (ValueError) and `negative age` (check yourself). Return both:\n\n```\n[('Ana', 14), ('Cy', 13)]\n{'bad age': 1, 'short row': 1, 'negative age': 1}\n```",
             requirements=["Use try-except for IndexError and ValueError."], constraints=ERR, starter='ROWS = [["Ana", "14"], ["Ben", "old"], ["Cy", "13"], ["Dee"], ["Eli", "-2"]]\n',
             solution='ROWS = [["Ana", "14"], ["Ben", "old"], ["Cy", "13"], ["Dee"], ["Eli", "-2"]]\n\ndef clean(rows):\n    good = []\n    problems = {}\n    for row in rows:\n        try:\n            name = row[0]\n            age = int(row[1])\n        except IndexError:\n            problems["short row"] = problems.get("short row", 0) + 1\n            continue\n        except ValueError:\n            problems["bad age"] = problems.get("bad age", 0) + 1\n            continue\n        if age < 0:\n            problems["negative age"] = problems.get("negative age", 0) + 1\n            continue\n        good.append((name, age))\n    return good, problems\n\ngood, problems = clean(ROWS)\nprint(good)\nprint(problems)',
             out="[('Ana', 14), ('Cy', 13)]\n{'bad age': 1, 'short row': 1, 'negative age': 1}", tests=[T("empty", "clean([[]])", ([], {"short row": 1}), hidden=True), T("two", MULTI, True, hidden=True)], hints=["row[1] raises IndexError for a short row.", "int() raises ValueError for bad text."]),
        task("advanced", "Expression evaluator", "Write `evaluate(text)` for `a op b` where op is `+ - * / %`. Return the result, or `bad format`, `bad number`, `divide by zero` or `unknown operator`. Use a dictionary of lambdas and catch ValueError, ZeroDivisionError and KeyError:\n\n```\n17\n2.5\ndivide by zero\nunknown operator\nbad number\nbad format\n```",
             requirements=["Use a dictionary of lambdas and several except blocks."], constraints=ERR, starter="",
             solution='OPS = {\n    "+": lambda a, b: a + b,\n    "-": lambda a, b: a - b,\n    "*": lambda a, b: a * b,\n    "/": lambda a, b: a / b,\n    "%": lambda a, b: a % b,\n}\n\ndef evaluate(text):\n    parts = text.split()\n    if len(parts) != 3:\n        return "bad format"\n    try:\n        a = int(parts[0])\n        b = int(parts[2])\n        return OPS[parts[1]](a, b)\n    except ValueError:\n        return "bad number"\n    except ZeroDivisionError:\n        return "divide by zero"\n    except KeyError:\n        return "unknown operator"\n\nfor t in ["8 + 9", "5 / 2", "4 % 0", "2 ^ 3", "x * 2", "7"]:\n    print(evaluate(t))',
             out="17\n2.5\ndivide by zero\nunknown operator\nbad number\nbad format", tests=[T("neg", "evaluate('-3 * 4')", -12, hidden=True)], hints=["OPS[op] raises KeyError for an unknown operator.", "% by zero also raises ZeroDivisionError."]),
        task("advanced", "Safe batch runner", "Write `run_all(jobs)` that runs each `(name, function)` pair and returns a list of lines: `NAME: ok (RESULT)`, `NAME: bad input (TYPE)` for ValueError or TypeError, or `NAME: failed (TYPE: MESSAGE)` for any other Exception:\n\n```\nadd: ok (5)\nconvert: bad input (ValueError)\nlookup: failed (KeyError: 'z')\nconcat: bad input (TypeError)\n```",
             requirements=["Specific handler first, Exception last."], constraints=ERR, starter='JOBS = [("add", lambda: 2 + 3), ("convert", lambda: int("x")), ("lookup", lambda: {"a": 1}["z"]), ("concat", lambda: "a" + 1)]\n',
             solution='JOBS = [("add", lambda: 2 + 3), ("convert", lambda: int("x")), ("lookup", lambda: {"a": 1}["z"]), ("concat", lambda: "a" + 1)]\n\ndef run_all(jobs):\n    lines = []\n    for name, job in jobs:\n        try:\n            result = job()\n            lines.append(f"{name}: ok ({result})")\n        except (ValueError, TypeError) as e:\n            lines.append(f"{name}: bad input ({type(e).__name__})")\n        except Exception as e:\n            lines.append(f"{name}: failed ({type(e).__name__}: {e})")\n    return lines\n\nfor line in run_all(JOBS):\n    print(line)',
             out="add: ok (5)\nconvert: bad input (ValueError)\nlookup: failed (KeyError: 'z')\nconcat: bad input (TypeError)", tests=[T("zero", "run_all([('d', lambda: 1 / 0)])", ["d: failed (ZeroDivisionError: division by zero)"], hidden=True)], hints=["except (ValueError, TypeError) as e first.", "except Exception as e last."]),
        task("debugging", "Fix: tuple brackets", "This is a SyntaxError. Fix the except line:\n\n```\nnot found\n```",
             requirements=["Keep one handler for both types."], constraints=ERR, starter='try:\n    print({"a": [1]}["a"][3])\nexcept KeyError, IndexError:\n    print("not found")\n',
             solution='try:\n    print({"a": [1]}["a"][3])\nexcept (KeyError, IndexError):\n    print("not found")', out="not found", hints=["Several types go in a tuple.", "except (KeyError, IndexError):"]),
        task("debugging", "Fix: unreachable handler", "Typing 0 should print the zero message, but the general handler catches it first. Fix the order:\n\n```\nDivide by: 0\nZero isn't allowed\n```",
             requirements=["Keep both handlers."], constraints=ERR + INP, starter='try:\n    n = int(input("Divide by: "))\n    print(12 / n)\nexcept ArithmeticError:\n    print("Maths problem")\nexcept ZeroDivisionError:\n    print("Zero isn\'t allowed")\n', stdin="0\n",
             solution='try:\n    n = int(input("Divide by: "))\n    print(12 / n)\nexcept ZeroDivisionError:\n    print("Zero isn\'t allowed")\nexcept ArithmeticError:\n    print("Maths problem")', out="Divide by: 0\nZero isn't allowed",
             tests=[T("good", "run_program('4\\n')", "Divide by: 4\n3.0", hidden=True)], hints=["ZeroDivisionError is an ArithmeticError.", "Specific first."]),
        task("real-world", "Exam results importer", "Read lines `name,subject,mark` until `done`. Store marks in a nested dictionary. Report problems: `Line N: expected 3 fields` (ValueError when unpacking), `Line N: mark must be a number` (ValueError from int) or `Line N: mark must be 0-100`. Then print each student's subjects sorted:\n\n```\nRow: ana,maths,82\nRow: ana,art\nLine 2: expected 3 fields\nRow: ben,maths,x\nLine 3: mark must be a number\nRow: ben,science,74\nRow: cy,maths,140\nLine 5: mark must be 0-100\nRow: done\nAna: maths 82\nBen: science 74\n```",
             requirements=["Use try-except for both ValueErrors."], constraints=ERR + INP, starter="", stdin="ana,maths,82\nana,art\nben,maths,x\nben,science,74\ncy,maths,140\ndone\n",
             solution='results = {}\nline_no = 0\nwhile True:\n    line = input("Row: ")\n    if line == "done":\n        break\n    line_no += 1\n    try:\n        name, subject, mark_text = line.split(",")\n    except ValueError:\n        print(f"Line {line_no}: expected 3 fields")\n        continue\n    try:\n        mark = int(mark_text)\n    except ValueError:\n        print(f"Line {line_no}: mark must be a number")\n        continue\n    if not 0 <= mark <= 100:\n        print(f"Line {line_no}: mark must be 0-100")\n        continue\n    results.setdefault(name.title(), {})[subject] = mark\nfor name in sorted(results):\n    parts = [f"{s} {m}" for s, m in sorted(results[name].items())]\n    print(f"{name}: " + ", ".join(parts))',
             out="Row: ana,maths,82\nRow: ana,art\nLine 2: expected 3 fields\nRow: ben,maths,x\nLine 3: mark must be a number\nRow: ben,science,74\nRow: cy,maths,140\nLine 5: mark must be 0-100\nRow: done\nAna: maths 82\nBen: science 74", sample_lines=2,
             tests=[T("two subjects", "run_program('bo,maths,5\\nbo,art,9\\ndone\\n').split(chr(10))[-1]", "Bo: art 9, maths 5", hidden=True), T("try", HAS_TRY, True, hidden=True)], hints=["Count every line, good or bad.", "results.setdefault(name, {})[subject] = mark"]),
    ],
    challenge=challenge("Intermediate", "Ticket price",
        "Read `age,day` lines until `done`. Prices: under 12 £5, 65+ £6, others £9; Tuesdays are half price. Print `£P` or `Bad line` (wrong number of fields), `Bad age` (not a whole number) or `Bad day` (not in DAYS, KeyError from the lookup):\n\n```\nTicket: 30,tue\n£4.50\nTicket: 8,sat\n£5.00\nTicket: old,mon\nBad age\nTicket: 40,funday\nBad day\nTicket: 40\nBad line\nTicket: done\n```",
        requirements=["Use separate except blocks."], constraints=ERR + INP, starter='DAYS = {"mon": 1, "tue": 0.5, "wed": 1, "thu": 1, "fri": 1, "sat": 1, "sun": 1}\n', stdin="30,tue\n8,sat\nold,mon\n40,funday\n40\ndone\n",
        solution='DAYS = {"mon": 1, "tue": 0.5, "wed": 1, "thu": 1, "fri": 1, "sat": 1, "sun": 1}\n\ndef price(age):\n    if age < 12:\n        return 5\n    if age >= 65:\n        return 6\n    return 9\n\nwhile True:\n    line = input("Ticket: ")\n    if line == "done":\n        break\n    try:\n        age_text, day = line.split(",")\n    except ValueError:\n        print("Bad line")\n        continue\n    try:\n        age = int(age_text)\n        factor = DAYS[day]\n    except ValueError:\n        print("Bad age")\n        continue\n    except KeyError:\n        print("Bad day")\n        continue\n    print(f"£{price(age) * factor:.2f}")',
        out="Ticket: 30,tue\n£4.50\nTicket: 8,sat\n£5.00\nTicket: old,mon\nBad age\nTicket: 40,funday\nBad day\nTicket: 40\nBad line\nTicket: done", sample_lines=2,
        tests=[T("senior", "run_program('70,sun\\ndone\\n').split(chr(10))[1]", "£6.00", hidden=True)],
        hints=["Unpack first, in its own try.", "int() and DAYS[day] in a second try with two handlers."]),
)

L6 = lesson(
    title="else",
    minutes=30,
    objectives=[
        "Add an `else` block to a try statement.",
        "Explain when the else block runs.",
        "Keep the try block small by moving safe code to else.",
        "Use try-except-else in input loops.",
        "Decide what belongs in try, except and else.",
    ],
    intro=P("""
        After a risky line succeeds, you usually want to **use** the result. You could put that code inside the try block too, but then its errors would be caught by your handler by accident.

        The `else` block is the place for "it worked, now carry on".
    """),
    definition=P("""
        A try statement can have an `else` block after its except blocks. It runs **only if the try block raised no exception**:

        ```
        try:
            age = int(text)
        except ValueError:
            print("Not a number")
        else:
            print("Next year you'll be", age + 1)
        ```
    """),
    why=P("""
        - **Small try blocks**: only the risky line is protected.
        - **Honest handlers**: a bug in the follow-up code isn't mistaken for bad input.
        - **Readable flow**: try (attempt), except (problem), else (success).
    """),
    how=P("""
        The order is fixed: `try`, then one or more `except`, then `else`.

        - No exception in try: the except blocks are skipped and **else runs**.
        - An exception that's caught: the handler runs and **else is skipped**.
        - An exception that's not caught: neither runs; it carries on outward.

        Exceptions raised **inside else** are not handled by the except blocks above it.
    """),
    syntax=dict(
        code=D('''
            text = "21"
            try:
                n = int(text)
            except ValueError:
                print("Not a number")
            else:
                print("Double:", n * 2)
        '''),
        notes=[
            "Some input.",
            "Start the risky part.",
            "Only the conversion is protected.",
            "If it fails...",
            "...explain.",
            "If it worked...",
            "...use the result.",
        ],
    ),
    explanation=[
        dict(heading="The else block", body=P("""
            ```
            try:
                risky()
            except SomeError:
                handle()
            else:
                carry_on()
            ```

            `else` comes after all the except blocks and needs at least one except before it.
        """)),
        dict(heading="When else runs", body=P("""
            | What happens in try | except | else |
            |---|---|---|
            | nothing goes wrong | skipped | **runs** |
            | a caught exception | runs | skipped |
            | an uncaught exception | skipped | skipped |
        """)),
        dict(heading="Keeping try small", body=P("""
            Compare:

            ```
            try:
                n = int(text)
                print(10 / n)        # also protected, by accident
            except ValueError:
                ...
            ```

            ```
            try:
                n = int(text)
            except ValueError:
                ...
            else:
                print(10 / n)        # errors here aren't confused with bad input
            ```
        """)),
        dict(heading="else in input loops", body=P("""
            ```
            while True:
                try:
                    age = int(input("Age: "))
                except ValueError:
                    print("Whole numbers only")
                else:
                    break
            ```

            Reads as: try to convert; if that fails, explain; otherwise stop asking.
        """)),
        dict(heading="Choosing what goes where", body=P("""
            - **try**: the operation that might raise the exception you're handling.
            - **except**: what to do when it does.
            - **else**: code that needs the result and should only run on success.
            - **after the statement**: code that runs either way.
        """)),
    ],
    examples=[
        example("Success path", '''
            for text in ["7", "seven"]:
                try:
                    n = int(text)
                except ValueError:
                    print(text, "is not a number")
                else:
                    print(text, "squared is", n * n)
        ''', "7 squared is 49\nseven is not a number", [
            "Two inputs.",
            "Try...",
            "...converting.",
            "Failure...",
            "...message.",
            "Success...",
            "...use the value.",
        ]),
        example("Retry loop with else", '''
            while True:
                try:
                    guess = int(input("Guess: "))
                except ValueError:
                    print("Numbers only")
                else:
                    break
            print("You guessed", guess)
        ''', "Guess: ten\nNumbers only\nGuess: 10\nYou guessed 10", [
            "Keep asking.",
            "Try...",
            "...to read a number.",
            "Bad input...",
            "...explain.",
            "Good input...",
            "...stop the loop.",
            "After the loop.",
        ], stdin="ten\n10\n"),
        example("Only the risky line in try", '''
            prices = {"tea": 1.5, "cake": 2.75}
            for item in ["cake", "pie"]:
                try:
                    price = prices[item]
                except KeyError:
                    print(item, "isn't on the menu")
                else:
                    print(f"{item}: £{price:.2f}, with tip £{price * 1.1:.2f}")
        ''', "cake: £2.75, with tip £3.03\npie isn't on the menu", [
            "A menu.",
            "Two orders.",
            "Try...",
            "...only the lookup.",
            "Missing...",
            "...message.",
            "Found...",
            "...calculate and print.",
        ]),
        example("Counting successes", '''
            raw = ["3", "x", "8", "1.5"]
            good = 0
            for item in raw:
                try:
                    value = int(item)
                except ValueError:
                    continue
                else:
                    good += 1
            print("Whole numbers:", good)
        ''', "Whole numbers: 2", [
            "Mixed data.",
            "A counter.",
            "Each item.",
            "Try...",
            "...converting.",
            "On failure...",
            "...skip to the next item.",
            "On success...",
            "...count it.",
            "3 and 8.",
        ]),
        example("Returning from else", '''
            def parse_percent(text):
                try:
                    value = float(text.rstrip("%"))
                except ValueError:
                    return None
                else:
                    return value / 100

            print(parse_percent("45%"))
            print(parse_percent("lots"))
        ''', "0.45\nNone", [
            "Turn \"45%\" into 0.45.",
            "Try...",
            "...the conversion only.",
            "Failure...",
            "...None.",
            "Success...",
            "...the result.",
            "Works.",
            "Fails.",
        ]),
    ],
    applications=[
        dict(title="Forms", body="Convert in try, save the value in else."),
        dict(title="Lookups", body="Find the record in try, show its details in else."),
        dict(title="Imports of data", body="Parse a row in try, add it to totals in else."),
        dict(title="Games", body="Read a move in try, apply it in else."),
    ],
    comparison=dict(
        title="Code after try: inside, in else, or after?",
        intro="Where should the follow-up code go?",
        columns=["Place", "Runs when", "Its errors caught by except?"],
        rows=[
            ["Inside try", "no error before it", "yes (maybe by accident)"],
            ["In else", "try succeeded", "no"],
            ["After the statement", "always (unless something escaped)", "no"],
        ],
    ),
    mistakes=[
        mistake("else before except", '''
            try:
                n = int(text)
            else:
                print(n)
            except ValueError:
                print("bad")
        ''', '''
            try:
                n = int(text)
            except ValueError:
                print("bad")
            else:
                print(n)
        ''', "The order is try, except, else: SyntaxError otherwise."),
        mistake("Everything in try", '''
            try:
                n = int(text)
                ratio = 10 / n
            except ValueError:
                print("bad")
        ''', '''
            try:
                n = int(text)
            except ValueError:
                print("bad")
            else:
                ratio = 10 / n
        ''', "Only the risky line belongs in try."),
        mistake("Using the value after a failed try", '''
            try:
                n = int(text)
            except ValueError:
                print("bad")
            print(n * 2)          # NameError when it failed
        ''', '''
            try:
                n = int(text)
            except ValueError:
                print("bad")
            else:
                print(n * 2)
        ''', "else only runs when n was set."),
        mistake("Expecting except to catch errors in else", '''
            try:
                n = int("0")
            except ZeroDivisionError:
                print("zero")
            else:
                print(1 / n)          # not caught by the handler above
        ''', '''
            try:
                n = int("0")
                result = 1 / n
            except ZeroDivisionError:
                print("zero")
            else:
                print(result)
        ''', "Code in else isn't protected by the except blocks."),
    ],
    best=[
        "Keep try to the line that can raise.",
        "Put success-only code in else.",
        "Use else + break in input loops.",
        "Remember else's errors aren't caught above it.",
        "Use code after the statement for things that run either way.",
    ],
    summary=[
        "else runs only when try raised no exception.",
        "It comes after all the except blocks.",
        "It keeps try small and handlers honest.",
        "Errors in else aren't caught by those handlers.",
        "Pattern: try (attempt), except (problem), else (success).",
    ],
    quiz=[
        output('''
            try:
                n = int("5")
            except ValueError:
                print("bad")
            else:
                print(n + 1)
        ''', ["6", "bad", "bad\n6"], 0, "The conversion works, so else runs.",
            whys={1: "No exception happened.", 2: "except is skipped on success."}, topic="When else runs"),
        output('''
            try:
                n = int("five")
            except ValueError:
                print("bad")
            else:
                print("good")
            print("end")
        ''', ["bad\nend", "good\nend", "bad\ngood\nend"], 0, "The handler runs; else is skipped; then end.",
            whys={1: "int(\"five\") fails.", 2: "else is skipped after an exception."}, topic="When else runs"),
        output('''
            count = 0
            for t in ["1", "a", "2", "b"]:
                try:
                    int(t)
                except ValueError:
                    pass
                else:
                    count += 1
            print(count)
        ''', ["2", "4", "0"], 0, "else runs for 1 and 2 only.",
            whys={1: "Two items fail.", 2: "Two items succeed."}, topic="The else block"),
        output('''
            def f(text):
                try:
                    v = float(text)
                except ValueError:
                    return "no"
                else:
                    return v * 2

            print(f("1.5"), f("x"))
        ''', ["3.0 no", "no no", "3.0 3.0"], 0, "Success returns from else; failure from except.",
            whys={1: "\"1.5\" converts.", 2: "\"x\" doesn't."}, topic="Choosing what goes where"),
        choice("When does the else block of a try run?", ["When the try block raised no exception", "When an exception was caught", "Always", "Only when there's no except"], 0,
               "else is the success path.",
               whys={1: "Then the handler runs instead.", 2: "That's finally (next lesson).", 3: "else needs an except."}, topic="When else runs"),
        choice("Why move follow-up code from try into else?", ["So its errors aren't caught by mistake", "To make it run first", "Because try can only hold one line", "To make it run even after errors"], 0,
               "Keeping try small keeps handlers accurate.",
               whys={1: "It runs after try.", 2: "try can hold many lines.", 3: "That's finally."}, topic="Keeping try small"),
        error('''
            try:
                n = int("0")
            except ZeroDivisionError:
                print("zero")
            else:
                print(10 / n)
        ''', 5, "Errors in else aren't caught by the handlers above.", raises="ZeroDivisionError", topic="Keeping try small"),
        blanks("Complete the loop so it stops after a valid number.", '''
            for text in ["x", "4"]:
                try:
                    n = int(text)
                ___ ValueError:
                    print("again")
                ___:
                    print("got", n)
                    break
        ''', ["except", "else", "finally", "elif"], ["except", "else"], "except for failure, else for success.", expect="again\ngot 4", topic="else in input loops"),
        match([["try:", "The risky operation"], ["except ValueError:", "What to do if it fails"], ["else:", "What to do if it worked"], ["Code after the statement", "Runs either way"]],
              prompt="Match each part to its role.", topic="Choosing what goes where"),
        arrange("Arrange the lines so the program prints `20`.", ["try:", '    n = int("10")', "except ValueError:", '    print("bad")', "else:", "    print(n * 2)"],
                "try, except, then else.", expect="20", topic="The else block"),
        write('Use try-except-else: convert `"8"` with `int()`; print `bad` on ValueError, otherwise print the number plus 1.', "9", '''
            try:
                n = int("8")
            except ValueError:
                print("bad")
            else:
                print(n + 1)
        ''', "The success code goes in else.", topic="The else block"),
    ],
    tasks=[
        task("easy", "Add an else", "Read a number. Print `Not a number` on failure, otherwise its square, using try-except-else:\n\n```\nNumber: 7\n49\n```",
             requirements=["The square is printed in else."], constraints=ERR + INP, starter="", stdin="7\n",
             solution='try:\n    n = int(input("Number: "))\nexcept ValueError:\n    print("Not a number")\nelse:\n    print(n * n)', out="Number: 7\n49",
             tests=[T("bad", "run_program('x\\n')", "Number: x\nNot a number", hidden=True), T("else", HAS_ELSE, True, hidden=True)], hints=["Only int(input(...)) goes in try.", "else: print(n * n)"]),
        task("easy", "Menu lookup", "Look up the item in MENU. Print `Sorry, no ITEM` on KeyError, otherwise `ITEM costs £P`, in else:\n\n```\nItem: cake\ncake costs £2.75\n```",
             requirements=["Use else."], constraints=ERR + INP, starter='MENU = {"tea": 1.5, "cake": 2.75}\n', stdin="cake\n",
             solution='MENU = {"tea": 1.5, "cake": 2.75}\nitem = input("Item: ")\ntry:\n    price = MENU[item]\nexcept KeyError:\n    print("Sorry, no", item)\nelse:\n    print(f"{item} costs £{price:.2f}")', out="Item: cake\ncake costs £2.75",
             tests=[T("missing", "run_program('pie\\n')", "Item: pie\nSorry, no pie", hidden=True), T("else", HAS_ELSE, True, hidden=True)], hints=["price = MENU[item] in try.", "Print in else."]),
        task("easy", "Count the numbers", "Count how many items convert with `float()`, using else to increase the count:\n\n```\n3\n```",
             requirements=["Count in else."], constraints=ERR, starter='ITEMS = ["2", "x", "3.5", "", "-1"]\n',
             solution='ITEMS = ["2", "x", "3.5", "", "-1"]\ncount = 0\nfor item in ITEMS:\n    try:\n        float(item)\n    except ValueError:\n        pass\n    else:\n        count += 1\nprint(count)', out="3", tests=[T("else", HAS_ELSE, True, hidden=True)], hints=["pass in except does nothing.", "count += 1 in else."]),
        task("easy", "Retry with else", "Ask for a whole number until one is typed, using `else: break`, then print it:\n\n```\nCount: lots\nWhole numbers only\nCount: 12\nCount is 12\n```",
             requirements=["break in else."], constraints=ERR + INP, starter="", stdin="lots\n12\n",
             solution='while True:\n    try:\n        count = int(input("Count: "))\n    except ValueError:\n        print("Whole numbers only")\n    else:\n        break\nprint("Count is", count)', out="Count: lots\nWhole numbers only\nCount: 12\nCount is 12", sample_lines=2,
             tests=[T("else", HAS_ELSE, True, hidden=True)], hints=["while True with try inside.", "else: break"]),
        task("easy", "Function with else", "Write `half(text)` that returns float(text) / 2, or `None` if it doesn't convert. Return from else:\n\n```\n2.5\nNone\n```",
             requirements=["return in else."], constraints=ERR, starter="",
             solution='def half(text):\n    try:\n        value = float(text)\n    except ValueError:\n        return None\n    else:\n        return value / 2\n\nprint(half("5"))\nprint(half("five"))', out="2.5\nNone",
             tests=[T("neg", "half('-3')", -1.5, hidden=True), T("else", HAS_ELSE, True, hidden=True)], hints=["Only float(text) in try.", "else: return value / 2"]),
        task("intermediate", "Move it to else", "The try block is too big: a typo-free line is protected by accident. Move everything after the conversion into an else block:\n\n```\nTemperature: 20\n68.0F\nWarm\n```",
             requirements=["Only the conversion stays in try."], constraints=ERR + INP, stdin="20\n",
             starter='try:\n    c = float(input("Temperature: "))\n    f = c * 9 / 5 + 32\n    print(f"{f}F")\n    if c >= 18:\n        print("Warm")\n    else:\n        print("Cold")\nexcept ValueError:\n    print("Type a number")\n',
             solution='try:\n    c = float(input("Temperature: "))\nexcept ValueError:\n    print("Type a number")\nelse:\n    f = c * 9 / 5 + 32\n    print(f"{f}F")\n    if c >= 18:\n        print("Warm")\n    else:\n        print("Cold")',
             out="Temperature: 20\n68.0F\nWarm", tests=[T("small try", "all(len(n.body) == 1 for n in __import__('ast').walk(_tree()) if type(n).__name__ == 'Try')", True, hidden=True), T("else", HAS_ELSE, True, hidden=True), T("cold", "run_program('5\\n').split(chr(10))[-1]", "Cold", hidden=True)],
             hints=["The try block should hold one line.", "Indent the rest under else:"]),
        task("intermediate", "Totals with else", "Read prices until `done`. Bad ones print `Skipped: X`; good ones are added in else, which also prints the running total:\n\n```\nPrice: 2.50\nRunning total: £2.50\nPrice: free\nSkipped: free\nPrice: 4\nRunning total: £6.50\nPrice: done\n```",
             requirements=["Add and print in else."], constraints=ERR + INP, starter="", stdin="2.50\nfree\n4\ndone\n",
             solution='total = 0\nwhile True:\n    text = input("Price: ")\n    if text == "done":\n        break\n    try:\n        price = float(text)\n    except ValueError:\n        print("Skipped:", text)\n    else:\n        total += price\n        print(f"Running total: £{total:.2f}")',
             out="Price: 2.50\nRunning total: £2.50\nPrice: free\nSkipped: free\nPrice: 4\nRunning total: £6.50\nPrice: done", sample_lines=2, tests=[T("else", HAS_ELSE, True, hidden=True)], hints=["float(text) in try.", "Add and print in else."]),
        task("intermediate", "Parse percentages", "Write `parse_percent(text)` that accepts `45%` or `45`, returns a fraction (0.45), and returns `None` for bad text. Values outside 0-100 return `None` too (check in else):\n\n```\n0.45\n0.07\nNone\nNone\n```",
             requirements=["Range check in else."], constraints=ERR, starter="",
             solution='def parse_percent(text):\n    try:\n        value = float(text.strip().rstrip("%"))\n    except ValueError:\n        return None\n    else:\n        if 0 <= value <= 100:\n            return value / 100\n        return None\n\nprint(parse_percent("45%"))\nprint(parse_percent("7"))\nprint(parse_percent("lots"))\nprint(parse_percent("120%"))',
             out="0.45\n0.07\nNone\nNone", tests=[T("edges", "[parse_percent('0'), parse_percent('100%'), parse_percent('-1')]", [0.0, 1.0, None], hidden=True), T("else", HAS_ELSE, True, hidden=True)], hints=["rstrip(\"%\") removes a trailing %.", "Check the range in else."]),
        task("intermediate", "Student finder", "Write `describe(name)` that looks the name up in STUDENTS. On KeyError return `No student called NAME`; in else return `NAME is in FORM, average A` (1 decimal):\n\n```\nAna is in 9B, average 80.0\nNo student called Zed\n```",
             requirements=["Only the lookup in try."], constraints=ERR, starter='STUDENTS = {"Ana": ("9B", [70, 90]), "Ben": ("10A", [55])}\n',
             solution='STUDENTS = {"Ana": ("9B", [70, 90]), "Ben": ("10A", [55])}\n\ndef describe(name):\n    try:\n        form, marks = STUDENTS[name]\n    except KeyError:\n        return f"No student called {name}"\n    else:\n        return f"{name} is in {form}, average {sum(marks) / len(marks):.1f}"\n\nprint(describe("Ana"))\nprint(describe("Zed"))',
             out="Ana is in 9B, average 80.0\nNo student called Zed", tests=[T("ben", "describe('Ben')", "Ben is in 10A, average 55.0", hidden=True), T("else", HAS_ELSE, True, hidden=True)], hints=["form, marks = STUDENTS[name] in try.", "Build the sentence in else."]),
        task("intermediate", "Two-step input", "Ask for a whole number of items, retrying until valid (else + break). Then ask for a price the same way (float). Print the total:\n\n```\nItems: three\nWhole numbers only\nItems: 3\nPrice: £2\nNumbers only\nPrice: 2.5\nTotal: £7.50\n```",
             requirements=["Two loops, each with else: break."], constraints=ERR + INP, starter="", stdin="three\n3\n£2\n2.5\n",
             solution='while True:\n    try:\n        items = int(input("Items: "))\n    except ValueError:\n        print("Whole numbers only")\n    else:\n        break\nwhile True:\n    try:\n        price = float(input("Price: "))\n    except ValueError:\n        print("Numbers only")\n    else:\n        break\nprint(f"Total: £{items * price:.2f}")',
             out="Items: three\nWhole numbers only\nItems: 3\nPrice: £2\nNumbers only\nPrice: 2.5\nTotal: £7.50", sample_lines=2, tests=[T("direct", "run_program('2\\n1\\n')", "Items: 2\nPrice: 1\nTotal: £2.00", hidden=True)], hints=["Write one loop, then copy it.", "else: break in both."]),
        task("advanced", "Score file summary", "Write `summarise(lines)` for `name:score` strings. Unpack and convert in try (ValueError for both); in else, add valid scores. Return `(count, best_name, average)` (average to 1 decimal) or `None` if nothing is valid:\n\n```\n(3, 'Cy', 76.7)\nNone\n```",
             requirements=["Accumulate in else."], constraints=ERR, starter='LINES = ["Ana:72", "Ben", "Cy:91", "Dee:sixty", "Eli:67"]\n',
             solution='LINES = ["Ana:72", "Ben", "Cy:91", "Dee:sixty", "Eli:67"]\n\ndef summarise(lines):\n    scores = {}\n    for line in lines:\n        try:\n            name, text = line.split(":")\n            score = int(text)\n        except ValueError:\n            continue\n        else:\n            scores[name] = score\n    if not scores:\n        return None\n    best = max(scores, key=lambda n: scores[n])\n    return len(scores), best, round(sum(scores.values()) / len(scores), 1)\n\nprint(summarise(LINES))\nprint(summarise(["x"]))',
             out="(3, 'Cy', 76.7)\nNone", tests=[T("one", "summarise(['Zoe:5'])", (1, "Zoe", 5.0), hidden=True), T("else", HAS_ELSE, True, hidden=True)], hints=["Both the unpacking and int() raise ValueError.", "max(scores, key=...) finds the best name."]),
        task("advanced", "Quantity updater", "Read `item change` lines (like `apples -3`) until `done`, updating STOCK. Problems: `Bad line` (ValueError unpacking), `Bad number` (ValueError from int), `Unknown item` (KeyError). In else, apply the change, refusing to go below zero (`Not enough ITEM`), and print the new level:\n\n```\nChange: apples -3\napples: 7\nChange: pears 5\nUnknown item\nChange: apples -20\nNot enough apples\nChange: kiwis x\nBad number\nChange: done\n```",
             requirements=["Apply the change in else."], constraints=ERR + INP, starter='STOCK = {"apples": 10, "kiwis": 4}\n', stdin="apples -3\npears 5\napples -20\nkiwis x\ndone\n",
             solution='STOCK = {"apples": 10, "kiwis": 4}\n\nwhile True:\n    line = input("Change: ")\n    if line == "done":\n        break\n    try:\n        item, text = line.split()\n    except ValueError:\n        print("Bad line")\n        continue\n    try:\n        change = int(text)\n        current = STOCK[item]\n    except ValueError:\n        print("Bad number")\n    except KeyError:\n        print("Unknown item")\n    else:\n        if current + change < 0:\n            print("Not enough", item)\n        else:\n            STOCK[item] = current + change\n            print(f"{item}: {STOCK[item]}")',
             out="Change: apples -3\napples: 7\nChange: pears 5\nUnknown item\nChange: apples -20\nNot enough apples\nChange: kiwis x\nBad number\nChange: done", sample_lines=2,
             tests=[T("bad line", "run_program('apples\\ndone\\n').split(chr(10))[1]", "Bad line", hidden=True), T("else", HAS_ELSE, True, hidden=True)], hints=["int(text) and STOCK[item] in one try with two handlers.", "Check and apply in else."]),
        task("advanced", "Grade converter", "Write `letter(text)` that converts a mark (text) to a letter: A 70+, B 60+, C 50+, F otherwise. Return `invalid` if it isn't a whole number or is outside 0-100. Read marks until `done`:\n\n```\nMark: 72\nA\nMark: 49\nF\nMark: 101\ninvalid\nMark: sixty\ninvalid\nMark: done\n```",
             requirements=["Use try-except-else in letter."], constraints=ERR + INP, starter="", stdin="72\n49\n101\nsixty\ndone\n",
             solution='def letter(text):\n    try:\n        mark = int(text)\n    except ValueError:\n        return "invalid"\n    else:\n        if not 0 <= mark <= 100:\n            return "invalid"\n        if mark >= 70:\n            return "A"\n        if mark >= 60:\n            return "B"\n        if mark >= 50:\n            return "C"\n        return "F"\n\nwhile True:\n    text = input("Mark: ")\n    if text == "done":\n        break\n    print(letter(text))',
             out="Mark: 72\nA\nMark: 49\nF\nMark: 101\ninvalid\nMark: sixty\ninvalid\nMark: done", sample_lines=2,
             tests=[T("bands", "[letter('70'), letter('60'), letter('50'), letter('0'), letter('-1'), letter('')]", ["A", "B", "C", "F", "invalid", "invalid"], hidden=True), T("else", HAS_ELSE, True, hidden=True)], hints=["Convert in try; grade in else.", "Check the range first in else."]),
        task("debugging", "Fix: else in the wrong place", "This is a SyntaxError: else must come after except. Fix the order:\n\n```\n15\n```",
             requirements=["Keep try, except and else."], constraints=ERR, starter='try:\n    n = int("5")\nelse:\n    print(n * 3)\nexcept ValueError:\n    print("bad")\n',
             solution='try:\n    n = int("5")\nexcept ValueError:\n    print("bad")\nelse:\n    print(n * 3)', out="15", tests=[T("else", HAS_ELSE, True, hidden=True)], hints=["The order is try, except, else.", "Move the else block to the end."]),
        task("debugging", "Fix: NameError after a failure", "After bad input the last line raises NameError. Move it into an else block so it only runs on success:\n\n```\nWidth: wide\nNumbers only\n```",
             requirements=["Use else."], constraints=ERR + INP, starter='try:\n    width = float(input("Width: "))\nexcept ValueError:\n    print("Numbers only")\nprint("Area:", width * width)\n', stdin="wide\n",
             solution='try:\n    width = float(input("Width: "))\nexcept ValueError:\n    print("Numbers only")\nelse:\n    print("Area:", width * width)', out="Width: wide\nNumbers only",
             tests=[T("good", "run_program('3\\n')", "Width: 3\nArea: 9.0", hidden=True), T("else", HAS_ELSE, True, hidden=True)], hints=["width isn't set when float() fails.", "else: print(...)"]),
        task("real-world", "Booking system", "Read `name seats` lines until `done`. Bad lines print `Type: name seats`; bad numbers print `Seats must be a number`. In else, book the seats if there are enough (`Booked N for NAME, LEFT left`) or print `Only LEFT left`. Seats start at 10, and 0 or fewer seats prints `Book at least 1`:\n\n```\nBooking: ana 4\nBooked 4 for Ana, 6 left\nBooking: ben 8\nOnly 6 left\nBooking: cy two\nSeats must be a number\nBooking: dee 0\nBook at least 1\nBooking: cy 6\nBooked 6 for Cy, 0 left\nBooking: done\n```",
             requirements=["Book in else."], constraints=ERR + INP, starter="", stdin="ana 4\nben 8\ncy two\ndee 0\ncy 6\ndone\n",
             solution='left = 10\nwhile True:\n    line = input("Booking: ")\n    if line == "done":\n        break\n    try:\n        name, text = line.split()\n    except ValueError:\n        print("Type: name seats")\n        continue\n    try:\n        seats = int(text)\n    except ValueError:\n        print("Seats must be a number")\n    else:\n        if seats < 1:\n            print("Book at least 1")\n        elif seats > left:\n            print(f"Only {left} left")\n        else:\n            left -= seats\n            print(f"Booked {seats} for {name.title()}, {left} left")',
             out="Booking: ana 4\nBooked 4 for Ana, 6 left\nBooking: ben 8\nOnly 6 left\nBooking: cy two\nSeats must be a number\nBooking: dee 0\nBook at least 1\nBooking: cy 6\nBooked 6 for Cy, 0 left\nBooking: done", sample_lines=2,
             tests=[T("bad line", "run_program('ana\\ndone\\n').split(chr(10))[1]", "Type: name seats", hidden=True), T("else", HAS_ELSE, True, hidden=True)], hints=["Two try blocks: unpack, then convert.", "Check and book in else."]),
    ],
    challenge=challenge("Intermediate", "Safe averages",
        "Write `average(text)` for space-separated numbers. Convert in try; in else, return the average rounded to 2 places, or `empty` when there are no numbers. Bad numbers return `bad: X` (the first bad word):\n\n```\n3.5\nempty\nbad: two\n```",
        requirements=["Use try-except-else."], constraints=ERR, starter="",
        solution='def average(text):\n    nums = []\n    for word in text.split():\n        try:\n            value = float(word)\n        except ValueError:\n            return f"bad: {word}"\n        else:\n            nums.append(value)\n    if not nums:\n        return "empty"\n    return round(sum(nums) / len(nums), 2)\n\nprint(average("2 5"))\nprint(average("   "))\nprint(average("1 two 3"))',
        out="3.5\nempty\nbad: two",
        tests=[T("one", "average('7')", 7.0, hidden=True), T("thirds", "average('1 1 2')", 1.33, hidden=True), T("else", HAS_ELSE, True, hidden=True)],
        hints=["Convert one word at a time.", "Append in else."]),
)

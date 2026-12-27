"""Module 09, lessons 9-10: **kwargs and Lambda functions."""
from lib import *
from m09_l1_2 import FN, INP, defines

HAS_KWARGS = "any(type(n).__name__ == 'FunctionDef' and n.args.kwarg for n in __import__('ast').walk(_tree()))"
HAS_LAMBDA = "_has('Lambda')"

L9 = lesson(
    title="**kwargs",
    minutes=35,
    objectives=[
        "Accept any number of keyword arguments with `**kwargs`.",
        "Use `kwargs` as a dictionary inside the function.",
        "Combine regular parameters, `*args` and `**kwargs` in the right order.",
        "Unpack a dictionary into keyword arguments with `**` at the call.",
        "Choose between fixed keyword parameters and **kwargs.",
    ],
    intro=P("""
        `*args` collects extra **positional** arguments. Its partner `**kwargs` collects extra **keyword** arguments: `name=value` pairs you didn't list in the header.

        It's how functions accept open-ended options, such as the attributes of a profile, settings for a report or fields of a record.
    """),
    definition=P("""
        A parameter written with two stars, `**kwargs`, collects all extra keyword arguments into a **dictionary**:

        ```
        def profile(**info):
            print(info)

        profile(name="Ana", age=14)   # {'name': 'Ana', 'age': 14}
        profile()                     # {}
        ```

        Keys are the argument names (as strings); values are what was passed.
    """),
    why=P("""
        - **Open-ended options**: callers can pass any settings they need.
        - **Records**: build dictionaries with readable calls.
        - **Passing options on**: forward a whole dictionary of settings with `**settings`.
    """),
    how=P("""
        Python fills parameters in this order:

        1. regular positional parameters;
        2. `*args` takes leftover positional values;
        3. named keyword parameters;
        4. `**kwargs` takes leftover keyword values.

        So the full header order is `def f(a, b=0, *args, option=1, **kwargs)`. `**kwargs` must be **last**.

        At a call, `**d` does the opposite: `f(**{"a": 1, "b": 2})` is the same as `f(a=1, b=2)`.
    """),
    syntax=dict(
        code=D('''
            def make_card(name, **details):
                lines = [name.upper()]
                for key, value in details.items():
                    lines.append(f"{key}: {value}")
                return "\\n".join(lines)

            print(make_card("Ana", age=14, form="9B"))
        '''),
        notes=[
            "One required parameter, then any keywords.",
            "Start the card.",
            "details is a dictionary.",
            "One line per entry.",
            "Join the lines.",
            "age and form go into details.",
        ],
    ),
    explanation=[
        dict(heading="Collecting keyword arguments", body=P("""
            ```
            def show(**kwargs):
                print(kwargs)

            show(colour="red", size=3)   # {'colour': 'red', 'size': 3}
            ```

            Always a dictionary, in the order the arguments were given.
        """)),
        dict(heading="Using the dictionary", body=P("""
            ```
            def describe(**info):
                for key, value in info.items():
                    print(f"{key} = {value}")
                if "age" in info:
                    print("Age given")
                city = info.get("city", "unknown")
            ```

            Everything from the dictionaries lesson works: `.items()`, `in`, `.get()`.
        """)),
        dict(heading="Combining parameter kinds", body=P("""
            ```
            def log(level, *messages, sep=" ", **extra):
                ...

            log("INFO", "Started", "server", sep="-", port=8080, user="ana")
            # level="INFO", messages=("Started", "server"), sep="-",
            # extra={"port": 8080, "user": "ana"}
            ```

            Order: regular, `*args`, keyword-only, `**kwargs`.
        """)),
        dict(heading="Unpacking a dictionary", body=P("""
            ```
            def greet(name, greeting):
                return f"{greeting}, {name}!"

            data = {"name": "Ben", "greeting": "Hi"}
            print(greet(**data))      # Hi, Ben!
            ```

            The keys must match parameter names (unless the function takes **kwargs).
        """)),
        dict(heading="When to use **kwargs", body=P("""
            If you know the options, **name them** (`def order(drink, size="medium")`): it's clearer and typos are caught. Use `**kwargs` when the set of names is genuinely open, such as building a record or passing options through to another function.
        """)),
    ],
    examples=[
        example("Collecting into a dictionary", '''
            def profile(**info):
                return info

            print(profile(name="Ana", age=14))
            print(profile())
        ''', "{'name': 'Ana', 'age': 14}\n{}", [
            "Any keyword arguments.",
            "info is a dictionary.",
            "Two entries.",
            "Empty dictionary.",
        ]),
        example("Looping over kwargs", '''
            def describe(**info):
                for key, value in info.items():
                    print(f"{key}: {value}")

            describe(pet="cat", name="Tom", age=3)
        ''', "pet: cat\nname: Tom\nage: 3", [
            "Collect them.",
            "Loop over the pairs.",
            "One line each.",
            "In the order given.",
        ]),
        example("Required parameter plus kwargs", '''
            def make_card(name, **details):
                print(name.upper())
                for key in sorted(details):
                    print(f"  {key}: {details[key]}")

            make_card("Ben", form="10A", age=15)
        ''', "BEN\n  age: 15\n  form: 10A", [
            "name is required.",
            "Print it.",
            "Sorted keys.",
            "Indented details.",
            "age and form go into details.",
        ]),
        example("Unpacking a dictionary", '''
            def greet(name, greeting="Hello"):
                return f"{greeting}, {name}!"

            options = {"name": "Cy", "greeting": "Welcome"}
            print(greet(**options))
        ''', "Welcome, Cy!", [
            "Two parameters.",
            "Build the greeting.",
            "A dictionary with matching keys.",
            "** turns it into keyword arguments.",
        ]),
        example("Every kind together", '''
            def report(title, *rows, sep=", ", **meta):
                print(title + ":", sep.join(rows))
                for key, value in meta.items():
                    print(f"[{key}={value}]")

            report("Fruit", "apple", "pear", sep=" & ", by="Ana")
        ''', "Fruit: apple & pear\n[by=Ana]", [
            "Regular, *args, keyword-only, **kwargs.",
            "Use title, rows and sep.",
            "Then the extra options.",
            "Print each.",
            "Each argument finds its place.",
        ]),
    ],
    applications=[
        dict(title="Records", body="`make_student(name, **fields)` for any extra fields."),
        dict(title="Settings", body="`configure(**options)` for flexible settings."),
        dict(title="HTML builders", body="`tag(\"a\", \"Home\", href=\"/\", id=\"nav\")`."),
        dict(title="Forwarding", body="`save(data, **settings)` passed from a settings dictionary."),
    ],
    comparison=dict(
        title="*args versus **kwargs",
        intro="Collecting extra arguments.",
        columns=["", "`*args`", "`**kwargs`"],
        rows=[
            ["Collects", "positional values", "keyword values"],
            ["Inside, it is", "a tuple", "a dictionary"],
            ["Call example", "`f(1, 2, 3)`", "`f(a=1, b=2)`"],
            ["Unpack at call", "`f(*lst)`", "`f(**dct)`"],
        ],
    ),
    mistakes=[
        mistake("**kwargs not last", '''
            def f(**kwargs, *args):
                ...
        ''', '''
            def f(*args, **kwargs):
                ...
        ''', "**kwargs must be the final parameter: SyntaxError."),
        mistake("Passing a dictionary without **", '''
            def profile(**info):
                return info
            profile({"name": "Ana"})     # TypeError
        ''', '''
            def profile(**info):
                return info
            profile(**{"name": "Ana"})
        ''', "Without ** the dictionary is a positional argument."),
        mistake("Indexing a key that may be missing", '''
            def show(**opts):
                print(opts["colour"])     # KeyError if not passed
        ''', '''
            def show(**opts):
                print(opts.get("colour", "none"))
        ''', "Use .get() with a default for optional keys."),
        mistake("Using **kwargs for known options", '''
            def order(drink, **opts):
                size = opts.get("size", "medium")
        ''', '''
            def order(drink, size="medium"):
                ...
        ''', "Named parameters are clearer and catch typos."),
    ],
    best=[
        "Name it `**kwargs` or something clearer (`**options`, `**fields`).",
        "Use `.get()` for keys that might be missing.",
        "Keep the order: regular, *args, keyword-only, **kwargs.",
        "Prefer named parameters when you know the options.",
        "Unpack settings dictionaries with `**`.",
    ],
    summary=[
        "`**kwargs` collects extra keyword arguments into a dictionary.",
        "It can be empty.",
        "It must be the last parameter.",
        "`**dict` at a call spreads it into keyword arguments.",
        "Use it for open-ended options; name known ones.",
    ],
    quiz=[
        output('''
            def f(**kw):
                return len(kw)

            print(f(a=1, b=2), f())
        ''', ["2 0", "1 0", "An error"], 0, "Two keyword arguments, then none.",
            whys={1: "Each keyword is one entry.", 2: "An empty call gives {}."}, topic="Collecting keyword arguments"),
        output('''
            def f(name, **extra):
                print(name, extra)

            f("Ana", age=14)
        ''', ["Ana {'age': 14}", "Ana (14,)", "{'name': 'Ana', 'age': 14}"], 0, "name takes Ana; age goes into extra.",
            whys={1: "**extra is a dictionary.", 2: "name is filled first and isn't in extra."}, topic="Combining parameter kinds"),
        output('''
            def greet(name, word):
                return word + " " + name

            d = {"word": "Hi", "name": "Bo"}
            print(greet(**d))
        ''', ["Hi Bo", "Bo Hi", "An error"], 0, "Keys match parameter names, so order doesn't matter.",
            whys={1: "word comes first in the return.", 2: "The keys match the parameters."}, topic="Unpacking a dictionary"),
        output('''
            def show(**opts):
                return opts.get("colour", "none")

            print(show(size=2), show(colour="red"))
        ''', ["none red", "red red", "An error"], 0, ".get gives the default when colour isn't there.",
            whys={1: "The first call has no colour.", 2: ".get never raises KeyError."}, topic="Using the dictionary"),
        choice("Inside `def f(**kwargs):`, what type is `kwargs`?", ["dict", "tuple", "list", "set"], 0,
               "**kwargs is always a dictionary.",
               whys={1: "That's *args.", 2: "It's a dictionary.", 3: "It's a dictionary of names to values."}, topic="Collecting keyword arguments"),
        error('''
            def profile(**info):
                return info

            print(profile({"name": "Ana"}))
        ''', 3, "A dictionary passed without ** is a positional argument, and profile takes none.", raises="TypeError", topic="Unpacking a dictionary"),
        blanks("Complete the code so it prints `{'x': 1}`.", '''
            def f(___opts):
                return opts

            print(f(x=___))
        ''', ["**", "*", "1", "x"], ["**", "1"], "Two stars collect keywords.", expect="{'x': 1}", topic="Collecting keyword arguments"),
        match([["*args", "Extra positional values as a tuple"], ["**kwargs", "Extra keyword values as a dict"], ["f(*lst)", "Spread a list"], ["f(**dct)", "Spread a dictionary"]],
              prompt="Match each piece of syntax to its meaning.", topic="Combining parameter kinds"),
        arrange("Arrange the lines so the program prints `a=1`.", ["def show(**kw):", "    for k, v in kw.items():", '        print(f"{k}={v}")', "show(a=1)"],
                "Collect, loop, print, call.", expect="a=1", topic="Using the dictionary"),
        write("Define `count_options(**opts)` returning how many options were passed, then print `count_options(a=1, b=2, c=3)`.", "3", '''
            def count_options(**opts):
                return len(opts)

            print(count_options(a=1, b=2, c=3))
        ''', "def count_options(**opts):\n    return len(opts)\n\nprint(count_options(a=1, b=2, c=3))", topic="Collecting keyword arguments"),
    ],
    tasks=[
        task("easy", "Collect them", "Define `profile(**info)` that returns the dictionary. Print `profile(name=\"Ana\", age=14)`:\n\n```\n{'name': 'Ana', 'age': 14}\n```",
             requirements=["Use **info."], constraints=FN, starter="",
             solution='def profile(**info):\n    return info\n\nprint(profile(name="Ana", age=14))', out="{'name': 'Ana', 'age': 14}",
             tests=[T("empty", "profile()", {}, hidden=True), T("kwargs", HAS_KWARGS, True, hidden=True)], hints=["def profile(**info):", "return info"]),
        task("easy", "How many options?", "Define `count(**opts)` returning how many keyword arguments it got:\n\n```\n2\n0\n```",
             requirements=["Use len."], constraints=FN, starter="",
             solution='def count(**opts):\n    return len(opts)\n\nprint(count(a=1, b=2))\nprint(count())', out="2\n0",
             tests=[T("value", "count(x=1, y=2, z=3)", 3, hidden=True)], hints=["opts is a dictionary.", "len(opts)"]),
        task("easy", "Print each option", "Define `show(**opts)` that prints each `key: value`. Call it with colour and size:\n\n```\ncolour: red\nsize: 3\n```",
             requirements=["Loop over .items()."], constraints=FN, starter="",
             solution='def show(**opts):\n    for key, value in opts.items():\n        print(f"{key}: {value}")\n\nshow(colour="red", size=3)', out="colour: red\nsize: 3",
             tests=[T("output", "output_of(show, a=1)", "a: 1", hidden=True)], hints=["for key, value in opts.items():", "f\"{key}: {value}\""]),
        task("easy", "Spread a dictionary", "Call `greet` with the dictionary using `**`:\n\n```\nMorning, Dee!\n```",
             requirements=["Use **SETTINGS."], constraints=FN, starter='SETTINGS = {"name": "Dee", "word": "Morning"}\n\ndef greet(name, word):\n    return f"{word}, {name}!"\n',
             solution='SETTINGS = {"name": "Dee", "word": "Morning"}\n\ndef greet(name, word):\n    return f"{word}, {name}!"\n\nprint(greet(**SETTINGS))', out="Morning, Dee!", tests=[T("star", "'**SETTINGS' in _SOURCE", True, hidden=True)], hints=["** spreads a dictionary.", "greet(**SETTINGS)"]),
        task("easy", "Optional colour", "Define `paint(**opts)` returning `Painted COLOUR`, with `white` when no colour is given:\n\n```\nPainted blue\nPainted white\n```",
             requirements=["Use .get()."], constraints=FN, starter="",
             solution='def paint(**opts):\n    return "Painted " + opts.get("colour", "white")\n\nprint(paint(colour="blue"))\nprint(paint(size=2))', out="Painted blue\nPainted white",
             tests=[T("default", "paint()", "Painted white", hidden=True)], hints=["opts.get(\"colour\", \"white\")", "Return the text."]),
        task("intermediate", "Student card", "Define `card(name, **details)` returning the name in capitals, then each detail sorted by key as `  key: value`:\n\n```\nANA\n  age: 14\n  form: 9B\n  house: Oak\n```",
             requirements=["Sort the keys."], constraints=FN, starter="",
             solution='def card(name, **details):\n    lines = [name.upper()]\n    for key in sorted(details):\n        lines.append(f"  {key}: {details[key]}")\n    return "\\n".join(lines)\n\nprint(card("Ana", form="9B", house="Oak", age=14))', out="ANA\n  age: 14\n  form: 9B\n  house: Oak",
             tests=[T("none", "card('bo')", "BO", hidden=True)], hints=["sorted(details) gives the keys in order.", "\"\\n\".join(lines)"]),
        task("intermediate", "HTML tag", "Define `tag(name, text, **attrs)` returning an HTML tag with attributes:\n\n```\n<a href=\"/home\" id=\"nav\">Home</a>\n<p>Hi</p>\n```",
             requirements=["Attributes in the order given."], constraints=FN, starter="",
             solution='def tag(name, text, **attrs):\n    parts = [name]\n    for key, value in attrs.items():\n        parts.append(f\'{key}="{value}"\')\n    return f"<{\' \'.join(parts)}>{text}</{name}>"\n\nprint(tag("a", "Home", href="/home", id="nav"))\nprint(tag("p", "Hi"))',
             out="<a href=\"/home\" id=\"nav\">Home</a>\n<p>Hi</p>",
             tests=[T("one", "tag('b', 'x', title='t')", '<b title="t">x</b>', hidden=True)], hints=["Build key=\"value\" strings.", "Join with spaces after the tag name."]),
        task("intermediate", "Merge settings", "Define `settings(**overrides)` returning DEFAULTS updated with the overrides (without changing DEFAULTS). Print two results:\n\n```\n{'theme': 'light', 'size': 12, 'sound': True}\n{'theme': 'dark', 'size': 12, 'sound': False}\n```",
             requirements=["Don't change DEFAULTS."], constraints=FN, starter='DEFAULTS = {"theme": "light", "size": 12, "sound": True}\n',
             solution='DEFAULTS = {"theme": "light", "size": 12, "sound": True}\n\ndef settings(**overrides):\n    result = DEFAULTS.copy()\n    result.update(overrides)\n    return result\n\nprint(settings())\nprint(settings(theme="dark", sound=False))', out="{'theme': 'light', 'size': 12, 'sound': True}\n{'theme': 'dark', 'size': 12, 'sound': False}",
             tests=[T("unchanged", "(settings(size=20), DEFAULTS['size'])[1]", 12, hidden=True)], hints=["DEFAULTS.copy()", ".update(overrides)"]),
        task("intermediate", "Filter records", "Define `find(records, **criteria)` returning the names of records matching **all** criteria:\n\n```\n['Ana', 'Cy']\n['Cy']\n```",
             requirements=["Works for any number of criteria."], constraints=FN, starter='PEOPLE = [\n    {"name": "Ana", "form": "9B", "club": "chess"},\n    {"name": "Ben", "form": "10A", "club": "chess"},\n    {"name": "Cy", "form": "9B", "club": "art"},\n]\n',
             solution='PEOPLE = [\n    {"name": "Ana", "form": "9B", "club": "chess"},\n    {"name": "Ben", "form": "10A", "club": "chess"},\n    {"name": "Cy", "form": "9B", "club": "art"},\n]\n\ndef find(records, **criteria):\n    names = []\n    for record in records:\n        if all([record.get(k) == v for k, v in criteria.items()]):\n            names.append(record["name"])\n    return names\n\nprint(find(PEOPLE, form="9B"))\nprint(find(PEOPLE, form="9B", club="art"))', out="['Ana', 'Cy']\n['Cy']",
             tests=[T("none", "len(find(PEOPLE))", 3, hidden=True), T("missing", "find(PEOPLE, form='7Z')", [], hidden=True)], hints=["all([...]) is True if every check is True.", "record.get(k) == v"]),
        task("intermediate", "Format a record", "Define `record_line(**fields)` returning `key=value` pairs joined by `; `, keys sorted. Read pairs like `age=14` until `done`, building a dictionary, then print the line using `**`:\n\n```\nField: name=Ana\nField: age=14\nField: done\nage=14; name=Ana\n```",
             requirements=["Call with **fields."], constraints=FN + INP, starter="", stdin="name=Ana\nage=14\ndone\n",
             solution='def record_line(**fields):\n    return "; ".join([f"{k}={fields[k]}" for k in sorted(fields)])\n\nfields = {}\nwhile True:\n    line = input("Field: ")\n    if line == "done":\n        break\n    key, value = line.split("=")\n    fields[key] = value\nprint(record_line(**fields))',
             out="Field: name=Ana\nField: age=14\nField: done\nage=14; name=Ana", sample_lines=2,
             tests=[T("empty", "record_line()", "", hidden=True)], hints=["Split each line on =.", "record_line(**fields)"]),
        task("advanced", "Order builder", "Define `build_order(item, *extras, qty=1, **notes)` returning a summary: the quantity and item, then any extras after ` + `, then any notes in brackets:\n\n```\n2 x burger + cheese, bacon (table: 4, rush: yes)\n1 x salad\n```",
             requirements=["Use *extras, a keyword-only qty and **notes."], constraints=FN, starter="",
             solution='def build_order(item, *extras, qty=1, **notes):\n    text = f"{qty} x {item}"\n    if extras:\n        text += " + " + ", ".join(extras)\n    if notes:\n        text += " (" + ", ".join([f"{k}: {v}" for k, v in notes.items()]) + ")"\n    return text\n\nprint(build_order("burger", "cheese", "bacon", qty=2, table=4, rush="yes"))\nprint(build_order("salad"))',
             out="2 x burger + cheese, bacon (table: 4, rush: yes)\n1 x salad",
             tests=[T("notes only", "build_order('tea', note='hot')", "1 x tea (note: hot)", hidden=True)], hints=["The header is item, *extras, qty=1, **notes.", "Add each part only if it's not empty."]),
        task("advanced", "Pass options through", "Define `fancy(text, **style)` that calls the provided `box(text, border, padding)` with `**style` and returns the result in capitals. Print `fancy(\"hey\", padding=2)` and `fancy(\"ok\", border=\"#\", padding=0)`:\n\n```\n*********\n*  HEY  *\n*********\n####\n#OK#\n####\n```",
             requirements=["Forward the options with **style."], constraints=FN,
             starter='def box(text, border="*", padding=1):\n    inner = " " * padding + text + " " * padding\n    edge = border * (len(inner) + 2)\n    return f"{edge}\\n{border}{inner}{border}\\n{edge}"\n',
             solution='def box(text, border="*", padding=1):\n    inner = " " * padding + text + " " * padding\n    edge = border * (len(inner) + 2)\n    return f"{edge}\\n{border}{inner}{border}\\n{edge}"\n\ndef fancy(text, **style):\n    return box(text, **style).upper()\n\nprint(fancy("hey", padding=2))\nprint(fancy("ok", border="#", padding=0))',
             out="*********\n*  HEY  *\n*********\n####\n#OK#\n####",
             tests=[T("default", "fancy('a')", "*****\n* A *\n*****", hidden=True), T("forward", "'**style' in _SOURCE.split('def fancy')[1]", True, hidden=True)], hints=["box(text, **style)", ".upper() the result."]),
        task("advanced", "Inventory update", "Define `restock(stock, **amounts)` that adds each amount to the stock dictionary (new items start at 0) and returns the names of items that were new, sorted:\n\n```\n['kiwi']\n{'apple': 8, 'pear': 2, 'kiwi': 4}\n```",
             requirements=["Change the dictionary passed in."], constraints=FN, starter='STOCK = {"apple": 5, "pear": 2}\n',
             solution='STOCK = {"apple": 5, "pear": 2}\n\ndef restock(stock, **amounts):\n    new = []\n    for item, qty in amounts.items():\n        if item not in stock:\n            new.append(item)\n            stock[item] = 0\n        stock[item] += qty\n    return sorted(new)\n\nprint(restock(STOCK, apple=3, kiwi=4))\nprint(STOCK)', out="['kiwi']\n{'apple': 8, 'pear': 2, 'kiwi': 4}",
             tests=[T("none", "restock({})", [], hidden=True), T("two new", "restock({}, b=1, a=1)", ["a", "b"], hidden=True)], hints=["Check `item not in stock` first.", "stock[item] += qty"]),
        task("debugging", "Fix: dictionary without stars", "This raises a TypeError. Fix the call:\n\n```\n{'name': 'Eli', 'age': 12}\n```",
             requirements=["Keep the function."], constraints=FN, starter='def profile(**info):\n    return info\n\ndata = {"name": "Eli", "age": 12}\nprint(profile(data))\n',
             solution='def profile(**info):\n    return info\n\ndata = {"name": "Eli", "age": 12}\nprint(profile(**data))', out="{'name': 'Eli', 'age': 12}", hints=["The dictionary needs to be spread.", "profile(**data)"]),
        task("debugging", "Fix: missing key", "`label()` crashes with KeyError when no colour is given. Make it use `black`:\n\n```\nred label\nblack label\n```",
             requirements=["Keep **opts."], constraints=FN, starter='def label(**opts):\n    return opts["colour"] + " label"\n\nprint(label(colour="red"))\nprint(label())\n',
             solution='def label(**opts):\n    return opts.get("colour", "black") + " label"\n\nprint(label(colour="red"))\nprint(label())', out="red label\nblack label", hints=["Use .get with a default.", "opts.get(\"colour\", \"black\")"]),
        task("real-world", "Event invitations", "Define `invite(name, event, **details)` returning an invitation: a greeting line, the event line, then each detail as `- Key: value` (key in title case, underscores as spaces). Read guests until `done` and print an invitation for each, using `**EVENT`:\n\n```\nGuest: Ana\nDear Ana,\nYou're invited to the Science Fair.\n- Date: 12 March\n- Start time: 6pm\n- Room: Hall\nGuest: done\n```",
             requirements=["Spread EVENT with **."], constraints=FN + INP, starter='EVENT = {"date": "12 March", "start_time": "6pm", "room": "Hall"}\n', stdin="Ana\ndone\n",
             solution='EVENT = {"date": "12 March", "start_time": "6pm", "room": "Hall"}\n\ndef invite(name, event, **details):\n    lines = [f"Dear {name},", f"You\'re invited to the {event}."]\n    for key, value in details.items():\n        lines.append(f"- {key.replace(\'_\', \' \').capitalize()}: {value}")\n    return "\\n".join(lines)\n\nwhile True:\n    name = input("Guest: ")\n    if name == "done":\n        break\n    print(invite(name, "Science Fair", **EVENT))',
             out="Guest: Ana\nDear Ana,\nYou're invited to the Science Fair.\n- Date: 12 March\n- Start time: 6pm\n- Room: Hall\nGuest: done", sample_lines=2,
             tests=[T("no details", "invite('Bo', 'Party')", "Dear Bo,\nYou're invited to the Party.", hidden=True)], hints=["key.replace('_', ' ').capitalize()", "invite(name, \"Science Fair\", **EVENT)"]),
    ],
    challenge=challenge("Intermediate", "Query string",
        "Define `query(base, **params)` returning a web address with the parameters sorted by key, spaces replaced by `+`, and `?`/`&` between them. No parameters means just the base:\n\n```\nsite.test/search?page=2&q=red+shoes\nsite.test/home\n```",
        requirements=["Use **params."], constraints=FN, starter="",
        solution='def query(base, **params):\n    if not params:\n        return base\n    pairs = [f"{k}={str(params[k]).replace(\' \', \'+\')}" for k in sorted(params)]\n    return base + "?" + "&".join(pairs)\n\nprint(query("site.test/search", q="red shoes", page=2))\nprint(query("site.test/home"))',
        out="site.test/search?page=2&q=red+shoes\nsite.test/home",
        tests=[T("one", "query('a', x='1 2')", "a?x=1+2", hidden=True)],
        hints=["sorted(params) gives the keys.", "\"&\".join(pairs)"]),
)

L10 = lesson(
    title="Lambda functions",
    minutes=35,
    objectives=[
        "Write small anonymous functions with `lambda`.",
        "Pass a lambda as the `key` of `sorted`, `min` and `max`.",
        "Use lambdas with `map` and `filter`.",
        "Know a lambda's limits: one expression, no statements.",
        "Decide between a lambda and a `def` function.",
    ],
    intro=P("""
        Sometimes you need a tiny function just once, for example to tell `sorted` to sort students by mark. Writing a whole `def` for that feels heavy.

        A **lambda** is a one-line function you write right where it's needed.
    """),
    definition=P("""
        A **lambda function** is a small anonymous function made of one expression:

        ```
        lambda parameters: expression
        ```

        It returns the expression's value automatically:

        ```
        double = lambda n: n * 2
        double(5)      # 10
        ```

        That's equivalent to `def double(n): return n * 2`.
    """),
    why=P("""
        - **Sorting and choosing**: `sorted(people, key=lambda p: p["age"])`.
        - **Short throwaway logic**: no need to name a function used once.
        - **Functions are values**: you can pass any function, including a lambda, into another function.
    """),
    how=P("""
        Write `lambda`, the parameters (no brackets), a colon, then **one expression**. No `return`, no `if` statements, no loops; a conditional expression (`a if cond else b`) is fine.

        Functions in Python are values: `sorted`, `min`, `max`, `map` and `filter` all accept a function and call it for each item. A lambda is just a quick way to write that function inline.

        - `sorted(items, key=f)`: sort by `f(item)`.
        - `max(items, key=f)`: the item with the biggest `f(item)`.
        - `map(f, items)`: `f` applied to each item.
        - `filter(f, items)`: items where `f(item)` is True.

        `map` and `filter` give lazy objects; wrap them in `list()` to see the results.
    """),
    syntax=dict(
        code=D('''
            students = [("Ana", 85), ("Ben", 70), ("Cy", 91)]

            by_mark = sorted(students, key=lambda s: s[1])
            best = max(students, key=lambda s: s[1])
            print(by_mark)
            print(best)
        '''),
        notes=[
            "A list of (name, mark) tuples.",
            "Sort by the mark (index 1).",
            "The tuple with the highest mark.",
            "Show both.",
            "",
        ],
    ),
    explanation=[
        dict(heading="Lambda syntax", body=P("""
            ```
            square = lambda x: x * x
            add = lambda a, b: a + b
            hello = lambda: "hi"
            ```

            Parameters work like normal ones, including defaults: `lambda x, n=2: x ** n`.
        """)),
        dict(heading="Lambdas as sort keys", body=P("""
            ```
            words = ["kiwi", "Fig", "banana"]
            sorted(words, key=lambda w: w.lower())
            sorted(words, key=lambda w: len(w))
            sorted(people, key=lambda p: (p["form"], p["name"]))   # two levels
            ```

            The key function turns each item into the value to compare.
        """)),
        dict(heading="map and filter", body=P("""
            ```
            nums = [1, 2, 3, 4]
            list(map(lambda n: n * 10, nums))        # [10, 20, 30, 40]
            list(filter(lambda n: n % 2 == 0, nums)) # [2, 4]
            ```

            List comprehensions often say the same thing more clearly: `[n * 10 for n in nums]`.
        """)),
        dict(heading="Limits of lambdas", body=P("""
            One expression only:

            ```
            lambda n: "even" if n % 2 == 0 else "odd"   # fine (expression)
            lambda n: print(n); return n                # SyntaxError
            ```

            No docstrings, no loops, no assignments.
        """)),
        dict(heading="Lambda or def?", body=P("""
            | Use a lambda | Use def |
            |---|---|
            | Short, used once | Used several times |
            | Passed straight to sorted/max/map | Needs a name and docstring |
            | One expression | Several steps |

            Style guides advise **not** assigning lambdas to names (`f = lambda ...`); use `def` instead.
        """)),
    ],
    examples=[
        example("A first lambda", '''
            square = lambda x: x * x
            add = lambda a, b: a + b
            print(square(6))
            print(add(2, 3))
        ''', "36\n5", [
            "One parameter.",
            "Two parameters.",
            "Call it like any function.",
            "Returns the sum.",
        ]),
        example("Sorting by a key", '''
            words = ["banana", "Fig", "kiwi", "apple"]
            print(sorted(words))
            print(sorted(words, key=lambda w: w.lower()))
            print(sorted(words, key=lambda w: len(w)))
        ''', "['Fig', 'apple', 'banana', 'kiwi']\n['apple', 'banana', 'Fig', 'kiwi']\n['Fig', 'kiwi', 'apple', 'banana']", [
            "Mixed case.",
            "Capitals sort first by default.",
            "Ignore case.",
            "By length.",
        ]),
        example("Max and min with a key", '''
            students = [("Ana", 85), ("Ben", 70), ("Cy", 91)]
            best = max(students, key=lambda s: s[1])
            worst = min(students, key=lambda s: s[1])
            print(best[0], worst[0])
        ''', "Cy Ben", [
            "Name and mark.",
            "Compare by mark.",
            "Lowest mark.",
            "Just the names.",
        ]),
        example("map and filter", '''
            prices = [4.0, 12.5, 7.25, 20.0]
            with_vat = list(map(lambda p: round(p * 1.2, 2), prices))
            cheap = list(filter(lambda p: p < 10, prices))
            print(with_vat)
            print(cheap)
        ''', "[4.8, 15.0, 8.7, 24.0]\n[4.0, 7.25]", [
            "Some prices.",
            "Apply a lambda to each.",
            "Keep only some.",
            "Transformed.",
            "Filtered.",
        ]),
        example("Sorting dictionaries", '''
            people = [
                {"name": "Ana", "age": 14},
                {"name": "Ben", "age": 12},
                {"name": "Cy", "age": 14},
            ]
            for p in sorted(people, key=lambda p: (-p["age"], p["name"])):
                print(p["name"], p["age"])
        ''', "Ana 14\nCy 14\nBen 12", [
            "A list of records.",
            "",
            "",
            "",
            "",
            "Oldest first, then by name.",
            "Print each.",
        ]),
    ],
    applications=[
        dict(title="Leaderboards", body="`sorted(players, key=lambda p: p[\"score\"], reverse=True)`."),
        dict(title="Shopping", body="`min(offers, key=lambda o: o[\"price\"])`."),
        dict(title="Data cleaning", body="`list(map(lambda s: s.strip(), lines))`."),
        dict(title="Filtering", body="`list(filter(lambda u: u[\"active\"], users))`."),
    ],
    comparison=dict(
        title="Lambda versus def",
        intro="The same squaring function.",
        columns=["", "`lambda x: x * x`", "`def square(x): return x * x`"],
        rows=[
            ["Name", "none (anonymous)", "square"],
            ["Body", "one expression", "any statements"],
            ["return", "automatic", "written"],
            ["Best for", "keys and one-off use", "reusable functions"],
        ],
    ),
    mistakes=[
        mistake("Writing return in a lambda", '''
            f = lambda x: return x * 2
        ''', '''
            f = lambda x: x * 2
        ''', "The expression is returned automatically: SyntaxError."),
        mistake("Calling the function instead of passing it", '''
            sorted(words, key=len())
        ''', '''
            sorted(words, key=len)
        ''', "Pass the function itself, without brackets."),
        mistake("Forgetting list() around map", '''
            print(map(lambda n: n * 2, [1, 2]))
        ''', '''
            print(list(map(lambda n: n * 2, [1, 2])))
        ''', "map gives a lazy object, not a list."),
        mistake("Long, unreadable lambdas", '''
            key=lambda p: p["score"] * 2 + (10 if p["bonus"] else 0) - len(p["name"])
        ''', '''
            def rank(p):
                bonus = 10 if p["bonus"] else 0
                return p["score"] * 2 + bonus - len(p["name"])
        ''', "If it doesn't read easily on one line, use def."),
    ],
    best=[
        "Use lambdas for short keys and one-off functions.",
        "Use def for anything reused or longer than one simple expression.",
        "Pass functions without brackets: `key=len`.",
        "Prefer list comprehensions over map/filter when clearer.",
        "Return a tuple from a key for multi-level sorting.",
    ],
    summary=[
        "`lambda params: expression` makes a small anonymous function.",
        "It returns the expression automatically.",
        "Use it as `key=` for sorted, min and max.",
        "map applies a function; filter keeps items where it's True.",
        "One expression only; use def for more.",
    ],
    quiz=[
        output('''
            f = lambda a, b: a * b + 1
            print(f(3, 4))
        ''', ["13", "15", "12"], 0, "3 * 4 + 1.",
            whys={1: "* happens before +.", 2: "Don't forget the + 1."}, topic="Lambda syntax"),
        output('''
            words = ["ccc", "a", "bb"]
            print(sorted(words, key=lambda w: len(w)))
        ''', ["['a', 'bb', 'ccc']", "['ccc', 'bb', 'a']", "['a', 'ccc', 'bb']"], 0, "Sorted by length, shortest first.",
            whys={1: "Ascending unless reverse=True.", 2: "The key is length, not position."}, topic="Lambdas as sort keys"),
        output('''
            nums = [1, 2, 3, 4, 5]
            print(list(filter(lambda n: n > 2, nums)))
        ''', ["[3, 4, 5]", "[False, False, True, True, True]", "[1, 2]"], 0, "filter keeps items where the lambda is True.",
            whys={1: "That would be map.", 2: "Those are the ones removed."}, topic="map and filter"),
        output('''
            pairs = [("x", 3), ("y", 1), ("z", 2)]
            print(min(pairs, key=lambda p: p[1])[0])
        ''', ["y", "x", "1"], 0, "The pair with the smallest second item is (y, 1).",
            whys={1: "The key compares p[1].", 2: "[0] takes the letter."}, topic="Lambdas as sort keys"),
        choice("Which is a valid lambda?", ["lambda x: x + 1", "lambda x: return x + 1", "lambda(x): x + 1", "lambda x { x + 1 }"], 0,
               "lambda, parameters, colon, expression.",
               whys={1: "No return keyword.", 2: "No brackets around parameters.", 3: "Python uses a colon, not braces."}, topic="Limits of lambdas"),
        error('''
            nums = [3, 1, 2]
            double = lambda n: n * 2
            print(sorted(nums, key=double()))
        ''', 2, "double() is called with no argument; pass double without brackets.", raises="TypeError", topic="Lambda or def?"),
        blanks("Complete the code so it prints `[2, 4, 6]`.", '''
            nums = [1, 2, 3]
            print(list(___(lambda n: n * 2, nums)))
        ''', ["map", "filter", "sorted", "lambda"], ["map"], "map applies the lambda to each item.", expect="[2, 4, 6]", topic="map and filter"),
        match([["sorted(x, key=f)", "Order by f(item)"], ["max(x, key=f)", "Item with the biggest f(item)"], ["map(f, x)", "f applied to every item"], ["filter(f, x)", "Items where f(item) is True"]],
              prompt="Match each call to what it does.", topic="map and filter"),
        arrange("Arrange the lines so the program prints `['Bo', 'Ana']`.", ['names = ["Ana", "Bo"]', "by_length = sorted(names, key=lambda n: len(n))", "print(by_length)"],
                "Make the list, sort by length, print.", expect="['Bo', 'Ana']", topic="Lambdas as sort keys"),
        write("Print the word in `[\"pear\", \"fig\", \"banana\"]` with the most letters, using `max` with a lambda key.", "banana", '''
            words = ["pear", "fig", "banana"]
            print(max(words, key=lambda w: len(w)))
        ''', 'words = ["pear", "fig", "banana"]\nprint(max(words, key=lambda w: len(w)))', topic="Lambdas as sort keys"),
    ],
    tasks=[
        task("easy", "A first lambda", "Store a lambda in `triple` that multiplies by 3, and print `triple(7)`:\n\n```\n21\n```",
             requirements=["Use lambda."], constraints=FN, starter="",
             solution="triple = lambda n: n * 3\nprint(triple(7))", out="21",
             tests=[T("value", "triple(-2)", -6, hidden=True), T("lambda", HAS_LAMBDA, True, hidden=True)], hints=["lambda n: n * 3", "Call it like a function."]),
        task("easy", "Sort by length", "Print WORDS sorted by length using a lambda key:\n\n```\n['fig', 'kiwi', 'apple', 'banana']\n```",
             requirements=["Use key=lambda."], constraints=FN, starter='WORDS = ["banana", "fig", "apple", "kiwi"]\n',
             solution='WORDS = ["banana", "fig", "apple", "kiwi"]\nprint(sorted(WORDS, key=lambda w: len(w)))', out="['fig', 'kiwi', 'apple', 'banana']", tests=[T("lambda", HAS_LAMBDA, True, hidden=True)], hints=["key=lambda w: len(w)", "sorted returns a new list."]),
        task("easy", "Best student", "Print the name of the student with the highest mark using `max` and a lambda:\n\n```\nCy\n```",
             requirements=["Use max with key=lambda."], constraints=FN, starter='STUDENTS = [("Ana", 85), ("Ben", 70), ("Cy", 91)]\n',
             solution='STUDENTS = [("Ana", 85), ("Ben", 70), ("Cy", 91)]\nprint(max(STUDENTS, key=lambda s: s[1])[0])', out="Cy", tests=[T("lambda", HAS_LAMBDA, True, hidden=True)], hints=["key=lambda s: s[1]", "[0] for the name."]),
        task("easy", "Double them", "Use `map` and a lambda to double every number:\n\n```\n[2, 8, 18]\n```",
             requirements=["Use map."], constraints=FN, starter="NUMS = [1, 4, 9]\n",
             solution="NUMS = [1, 4, 9]\nprint(list(map(lambda n: n * 2, NUMS)))", out="[2, 8, 18]", tests=[T("map", "_calls('map')", 1, hidden=True)], hints=["map(lambda n: n * 2, NUMS)", "Wrap it in list()."]),
        task("easy", "Keep the evens", "Use `filter` and a lambda to keep the even numbers:\n\n```\n[4, 10, 2]\n```",
             requirements=["Use filter."], constraints=FN, starter="NUMS = [3, 4, 7, 10, 2]\n",
             solution="NUMS = [3, 4, 7, 10, 2]\nprint(list(filter(lambda n: n % 2 == 0, NUMS)))", out="[4, 10, 2]", tests=[T("filter", "_calls('filter')", 1, hidden=True)], hints=["lambda n: n % 2 == 0", "list(filter(...))"]),
        task("intermediate", "Case-insensitive sort", "Read words and print them sorted ignoring case:\n\n```\nWords: pear Apple fig Banana\nApple Banana fig pear\n```",
             requirements=["Use a lambda key."], constraints=FN + INP, starter="", stdin="pear Apple fig Banana\n",
             solution='words = input("Words: ").split()\nprint(" ".join(sorted(words, key=lambda w: w.lower())))', out="Words: pear Apple fig Banana\nApple Banana fig pear",
             tests=[T("other", "run_program('b A c\\n').split(chr(10))[-1]", "A b c", hidden=True)], hints=["key=lambda w: w.lower()", "\" \".join(...)"]),
        task("intermediate", "Leaderboard", "Print the players sorted by score, highest first, then by name for ties:\n\n```\n1. Cy 30\n2. Ana 25\n3. Dee 25\n4. Ben 10\n```",
             requirements=["One sorted call with a tuple key."], constraints=FN, starter='PLAYERS = {"Ana": 25, "Ben": 10, "Cy": 30, "Dee": 25}\n',
             solution='PLAYERS = {"Ana": 25, "Ben": 10, "Cy": 30, "Dee": 25}\nranked = sorted(PLAYERS.items(), key=lambda p: (-p[1], p[0]))\nfor i, (name, score) in enumerate(ranked, start=1):\n    print(f"{i}. {name} {score}")', out="1. Cy 30\n2. Ana 25\n3. Dee 25\n4. Ben 10",
             tests=[T("lambda", HAS_LAMBDA, True, hidden=True)], hints=["key=lambda p: (-p[1], p[0])", "enumerate(..., start=1)"]),
        task("intermediate", "Cheapest offer", "Print the cheapest and most expensive offers with `min`/`max` and lambdas:\n\n```\nCheapest: ShopB £8.50\nDearest: ShopC £12.00\n```",
             requirements=["Use key=lambda."], constraints=FN, starter='OFFERS = [{"shop": "ShopA", "price": 9.99}, {"shop": "ShopB", "price": 8.5}, {"shop": "ShopC", "price": 12.0}]\n',
             solution='OFFERS = [{"shop": "ShopA", "price": 9.99}, {"shop": "ShopB", "price": 8.5}, {"shop": "ShopC", "price": 12.0}]\ncheap = min(OFFERS, key=lambda o: o["price"])\ndear = max(OFFERS, key=lambda o: o["price"])\nprint(f"Cheapest: {cheap[\'shop\']} £{cheap[\'price\']:.2f}")\nprint(f"Dearest: {dear[\'shop\']} £{dear[\'price\']:.2f}")', out="Cheapest: ShopB £8.50\nDearest: ShopC £12.00", hints=["key=lambda o: o[\"price\"]", ":.2f"]),
        task("intermediate", "Clean the input", "Read comma-separated names and use `map` with a lambda to strip spaces and capitalise each:\n\n```\nNames:  ana , BEN,cy\n['Ana', 'Ben', 'Cy']\n```",
             requirements=["Use map with a lambda."], constraints=FN + INP, starter="", stdin=" ana , BEN,cy\n",
             solution='raw = input("Names: ")\nprint(list(map(lambda s: s.strip().capitalize(), raw.split(","))))', out="Names:  ana , BEN,cy\n['Ana', 'Ben', 'Cy']",
             tests=[T("map", "_calls('map')", 1, hidden=True)], hints=["raw.split(\",\")", "s.strip().capitalize()"]),
        task("intermediate", "Pass a function", "Define `apply_all(func, items)` returning a list of `func(item)`. Use it with a lambda and with the built-in `len`:\n\n```\n[1, 4, 9]\n[3, 5]\n```",
             requirements=["apply_all takes a function as an argument."], constraints=FN, starter="",
             solution='def apply_all(func, items):\n    return [func(item) for item in items]\n\nprint(apply_all(lambda n: n * n, [1, 2, 3]))\nprint(apply_all(len, ["fig", "apple"]))', out="[1, 4, 9]\n[3, 5]",
             tests=[T("value", "apply_all(str.upper, ['a'])", ["A"], hidden=True)], hints=["func(item) calls whatever function was passed.", "Pass len without brackets."]),
        task("advanced", "Sort records by several fields", "Print STUDENTS sorted by form, then by mark (highest first), then by name:\n\n```\n10A Ben 70\n9B Cy 91\n9B Ana 85\n9B Eli 85\n```",
             requirements=["One sorted call."], constraints=FN, starter='STUDENTS = [\n    {"name": "Ana", "form": "9B", "mark": 85},\n    {"name": "Ben", "form": "10A", "mark": 70},\n    {"name": "Cy", "form": "9B", "mark": 91},\n    {"name": "Eli", "form": "9B", "mark": 85},\n]\n',
             solution='STUDENTS = [\n    {"name": "Ana", "form": "9B", "mark": 85},\n    {"name": "Ben", "form": "10A", "mark": 70},\n    {"name": "Cy", "form": "9B", "mark": 91},\n    {"name": "Eli", "form": "9B", "mark": 85},\n]\nfor s in sorted(STUDENTS, key=lambda s: (s["form"], -s["mark"], s["name"])):\n    print(s["form"], s["name"], s["mark"])',
             out="10A Ben 70\n9B Cy 91\n9B Ana 85\n9B Eli 85", tests=[T("one sort", "_calls('sorted')", 1, hidden=True)], hints=["A tuple key: (form, -mark, name).", "\"10A\" < \"9B\" as strings."]),
        task("advanced", "Grade mapper", "Use `map` with a lambda containing a conditional expression to turn marks into `pass`/`fail` (50+), then count the passes with `filter`:\n\n```\n['pass', 'fail', 'pass', 'fail']\nPasses: 2\n```",
             requirements=["Use map and filter."], constraints=FN, starter="MARKS = [72, 41, 50, 49]\n",
             solution='MARKS = [72, 41, 50, 49]\nresults = list(map(lambda m: "pass" if m >= 50 else "fail", MARKS))\nprint(results)\nprint("Passes:", len(list(filter(lambda m: m >= 50, MARKS))))', out="['pass', 'fail', 'pass', 'fail']\nPasses: 2",
             tests=[T("both", "_calls('map') >= 1 and _calls('filter') >= 1", True, hidden=True)], hints=["\"pass\" if m >= 50 else \"fail\"", "len(list(filter(...)))"]),
        task("advanced", "Menu of operations", "Store lambdas in a dictionary OPS for `+`, `-`, `*` and `/`. Read lines like `6 * 7` until `done` and print the result, or `Unknown operator`:\n\n```\nSum: 6 * 7\n42\nSum: 9 / 2\n4.5\nSum: 2 ^ 3\nUnknown operator\nSum: done\n```",
             requirements=["Look up the lambda in the dictionary."], constraints=FN + INP, starter="", stdin="6 * 7\n9 / 2\n2 ^ 3\ndone\n",
             solution='OPS = {\n    "+": lambda a, b: a + b,\n    "-": lambda a, b: a - b,\n    "*": lambda a, b: a * b,\n    "/": lambda a, b: a / b,\n}\n\nwhile True:\n    line = input("Sum: ")\n    if line == "done":\n        break\n    a, op, b = line.split()\n    if op in OPS:\n        print(OPS[op](int(a), int(b)))\n    else:\n        print("Unknown operator")',
             out="Sum: 6 * 7\n42\nSum: 9 / 2\n4.5\nSum: 2 ^ 3\nUnknown operator\nSum: done", sample_lines=2,
             tests=[T("ops", "OPS['-'](5, 8)", -3, hidden=True)], hints=["OPS[op] is a function.", "OPS[op](int(a), int(b))"]),
        task("debugging", "Fix: return in a lambda", "This is a SyntaxError. Fix the lambda:\n\n```\n[1, 4, 9]\n```",
             requirements=["Keep the lambda."], constraints=FN, starter="square = lambda x: return x * x\nprint([square(n) for n in [1, 2, 3]])\n",
             solution="square = lambda x: x * x\nprint([square(n) for n in [1, 2, 3]])", out="[1, 4, 9]", hints=["Lambdas return automatically.", "Remove return."]),
        task("debugging", "Fix: calling the key", "This raises a TypeError. Fix the sorted call:\n\n```\n['a', 'ccc', 'bbbb']\n```",
             requirements=["Keep the lambda."], constraints=FN, starter='size = lambda w: len(w)\nprint(sorted(["bbbb", "a", "ccc"], key=size()))\n',
             solution='size = lambda w: len(w)\nprint(sorted(["bbbb", "a", "ccc"], key=size))', out="['a', 'ccc', 'bbbb']", hints=["Pass the function, don't call it.", "key=size"]),
        task("real-world", "Product catalogue", "Read `name price rating` lines until `done`. Then print the products sorted by the option chosen (`price`, `rating` or `name`). Rating is highest first; the others lowest first:\n\n```\nProduct: lamp 24.99 4.2\nProduct: desk 89.00 4.8\nProduct: chair 45.50 3.9\nProduct: done\nSort by: rating\ndesk £89.00 (4.8)\nlamp £24.99 (4.2)\nchair £45.50 (3.9)\n```",
             requirements=["Choose a lambda key from a dictionary."], constraints=FN + INP, starter="", stdin="lamp 24.99 4.2\ndesk 89.00 4.8\nchair 45.50 3.9\ndone\nrating\n",
             solution='KEYS = {\n    "price": lambda p: p[1],\n    "rating": lambda p: -p[2],\n    "name": lambda p: p[0],\n}\n\nproducts = []\nwhile True:\n    line = input("Product: ")\n    if line == "done":\n        break\n    name, price, rating = line.split()\n    products.append((name, float(price), float(rating)))\nchoice = input("Sort by: ")\nfor name, price, rating in sorted(products, key=KEYS[choice]):\n    print(f"{name} £{price:.2f} ({rating})")',
             out="Product: lamp 24.99 4.2\nProduct: desk 89.00 4.8\nProduct: chair 45.50 3.9\nProduct: done\nSort by: rating\ndesk £89.00 (4.8)\nlamp £24.99 (4.2)\nchair £45.50 (3.9)", sample_lines=5,
             tests=[T("price", "run_program('b 2 1\\na 1 5\\ndone\\nprice\\n').split(chr(10))[-2]", "a £1.00 (5.0)", hidden=True), T("name", "run_program('b 2 1\\na 1 5\\ndone\\nname\\n').split(chr(10))[-1]", "b £2.00 (1.0)", hidden=True)], hints=["Store tuples (name, price, rating).", "Negate the rating to sort highest first."]),
    ],
    challenge=challenge("Intermediate", "Function maker",
        "Define `make_multiplier(n)` that **returns a lambda** multiplying its argument by n. Use it to make `double` and `triple` and print:\n\n```\n10\n15\n[3, 6, 9]\n```",
        requirements=["Return a lambda from a function."], constraints=FN, starter="",
        solution='def make_multiplier(n):\n    return lambda x: x * n\n\ndouble = make_multiplier(2)\ntriple = make_multiplier(3)\nprint(double(5))\nprint(triple(5))\nprint(list(map(triple, [1, 2, 3])))',
        out="10\n15\n[3, 6, 9]",
        tests=[T("other", "make_multiplier(10)(4)", 40, hidden=True)],
        hints=["return lambda x: x * n", "The lambda remembers n."]),
)

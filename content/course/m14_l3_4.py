"""Module 14, lessons 3-4: Decorators and Closures."""
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD

L3 = lesson(
    title="Decorators",
    minutes=45,
    objectives=[
        "Treat functions as values: store them, pass them and return them.",
        "Write a function that wraps another function.",
        "Apply a decorator with the `@` syntax.",
        "Write decorators that work with any arguments, using `*args`, `**kwargs` and `functools.wraps`.",
        "Write a decorator that takes its own arguments.",
    ],
    intro=P("""
        Suppose you want ten functions to print a log line whenever they run. Copying the same `print` into all ten is tedious and easy to get wrong.

        A **decorator** adds behaviour to a function without changing the function's own code. You write the extra behaviour once, then put `@log` above any function that needs it. Web frameworks, testing tools and Python itself (`@property`, `@dataclass`) use decorators everywhere.
    """),
    definition=P("""
        A **decorator** is a function that takes a function and returns a new function, usually one that calls the original with something extra before or after:

        ```
        def shout(func):
            def wrapper():
                return func().upper() + "!"
            return wrapper

        @shout                 # the same as: greet = shout(greet)
        def greet():
            return "hello"

        greet()                # 'HELLO!'
        ```
    """),
    why=P("""
        - **No repetition**: logging, timing, checking and retrying are written once.
        - **Clean functions**: each function keeps only its own job.
        - **Easy to switch on and off**: add or remove one `@` line.
    """),
    how=P("""
        1. Write `def decorator(func):`.
        2. Inside it, write `def wrapper(*args, **kwargs):` that does the extra work and calls `func(*args, **kwargs)`.
        3. Return the wrapper's result from inside the wrapper, and return `wrapper` from the decorator.
        4. Put `@functools.wraps(func)` above the wrapper to keep the original name and docstring.
        5. Apply it with `@decorator` above a function.
    """),
    syntax=dict(
        code=D('''
            import functools

            def announce(func):
                @functools.wraps(func)
                def wrapper(*args, **kwargs):
                    print("Calling", func.__name__)
                    return func(*args, **kwargs)
                return wrapper

            @announce
            def add(a, b):
                return a + b

            print(add(2, 3))
        '''),
        notes=[
            "For wraps.",
            "A decorator takes a function.",
            "Copy the original's name and docstring onto the wrapper.",
            "The wrapper accepts any arguments.",
            "The extra behaviour.",
            "Call the original and pass its result back.",
            "Hand back the new function.",
            "Decorate add: add = announce(add).",
            "An ordinary function.",
            "Its job.",
            "Calling add, then 5.",
        ],
    ),
    explanation=[
        dict(heading="Functions are objects", body=P("""
            A function name is just a variable that refers to a function object:

            ```
            def hello():
                return "hi"

            say = hello          # no brackets: the function itself
            say()                # 'hi'
            def twice(f):
                return f() + f()
            twice(hello)         # 'hihi'
            ```

            Functions can be stored, passed to other functions and returned from them.
        """)),
        dict(heading="Wrapping a function", body=P("""
            A function can define a new function inside it and return it:

            ```
            def loud(func):
                def wrapper():
                    print("Before")
                    result = func()
                    print("After")
                    return result
                return wrapper

            hello = loud(hello)   # hello is now the wrapper
            ```

            The wrapper remembers which `func` it wraps (the next lesson explains how).
        """)),
        dict(heading="The @ syntax", body=P("""
            ```
            @loud
            def hello():
                return "hi"
            ```

            means exactly `hello = loud(hello)`, written just above the definition. Several decorators stack: the one nearest the function is applied first.
        """)),
        dict(heading="*args, **kwargs and functools.wraps", body=P("""
            To wrap any function, the wrapper must accept and pass on any arguments:

            ```
            def wrapper(*args, **kwargs):
                return func(*args, **kwargs)
            ```

            Without `@functools.wraps(func)`, the decorated function's `__name__` becomes `"wrapper"` and its docstring disappears.
        """)),
        dict(heading="Decorators with arguments", body=P("""
            `@repeat(3)` needs one more layer: a function that takes the arguments and **returns a decorator**:

            ```
            def repeat(times):
                def decorator(func):
                    @functools.wraps(func)
                    def wrapper(*args, **kwargs):
                        for _ in range(times):
                            result = func(*args, **kwargs)
                        return result
                    return wrapper
                return decorator
            ```
        """)),
    ],
    examples=[
        example("Functions as values", '''
            def double(n):
                return n * 2

            def apply(func, value):
                return func(value)

            f = double
            print(f(5), apply(double, 7), double.__name__)
        ''', "10 14 double", [
            "An ordinary function.",
            "Its job.",
            "A function that takes a function.",
            "Call whatever it was given.",
            "Store the function, no brackets.",
            "Call it through the new name, pass it, read its name.",
        ]),
        example("Wrapping by hand", '''
            def loud(func):
                def wrapper():
                    print("Before")
                    result = func()
                    print("After")
                    return result
                return wrapper

            def hello():
                return "hi"

            hello = loud(hello)
            print(hello())
        ''', "Before\nAfter\nhi", [
            "A decorator.",
            "The new function.",
            "Extra behaviour first.",
            "Call the original.",
            "Extra behaviour after.",
            "Pass the result on.",
            "Return the wrapper.",
            "An ordinary function.",
            "Its job.",
            "Replace hello with the wrapped version.",
            "The wrapper runs, then the result is printed.",
        ]),
        example("The @ syntax", '''
            def shout(func):
                def wrapper():
                    return func().upper() + "!"
                return wrapper

            @shout
            def greet():
                return "good morning"

            print(greet())
        ''', "GOOD MORNING!", [
            "A decorator.",
            "The wrapper...",
            "...changes the result.",
            "Return it.",
            "Same as greet = shout(greet).",
            "The function being decorated.",
            "Its own job is unchanged.",
            "Calls the wrapper.",
        ]),
        example("Any arguments, keeping the name", '''
            import functools

            def log(func):
                @functools.wraps(func)
                def wrapper(*args, **kwargs):
                    result = func(*args, **kwargs)
                    print(f"{func.__name__}{args} -> {result}")
                    return result
                return wrapper

            @log
            def area(w, h):
                return w * h

            area(3, 4)
            print(area.__name__)
        ''', "area(3, 4) -> 12\narea", [
            "For wraps.",
            "A logging decorator.",
            "Keep the original's name.",
            "Accept any arguments.",
            "Pass them all on.",
            "Log the call.",
            "Return the real result.",
            "Return the wrapper.",
            "Decorate.",
            "Two arguments.",
            "Its job.",
            "The log line is printed.",
            "wraps kept the name.",
        ]),
        example("A decorator with an argument", '''
            import functools

            def repeat(times):
                def decorator(func):
                    @functools.wraps(func)
                    def wrapper(*args, **kwargs):
                        for _ in range(times):
                            func(*args, **kwargs)
                    return wrapper
                return decorator

            @repeat(3)
            def cheer(name):
                print("Go", name)

            cheer("Ana")
        ''', "Go Ana\nGo Ana\nGo Ana", [
            "For wraps.",
            "Takes the decorator's argument...",
            "...and returns the real decorator.",
            "Keep the name.",
            "The wrapper.",
            "Repeat the call.",
            "Call the original.",
            "Return the wrapper.",
            "Return the decorator.",
            "repeat(3) runs first, giving a decorator.",
            "The function.",
            "Its job.",
            "Runs three times.",
        ]),
    ],
    applications=[
        dict(title="Logging and timing", body="@log or @timer on any function you want to watch."),
        dict(title="Checking", body="@require_login in web apps; @validate to check arguments."),
        dict(title="Caching", body="@functools.cache remembers results of slow functions."),
        dict(title="Python itself", body="@property, @staticmethod, @abstractmethod and @dataclass."),
    ],
    comparison=dict(
        title="Decorator layers",
        intro="How many nested functions each kind needs.",
        columns=["Kind", "Used as", "Layers"],
        rows=[
            ["Simple decorator", "@log", "decorator → wrapper"],
            ["Decorator with arguments", "@repeat(3)", "factory → decorator → wrapper"],
            ["Applied by hand", "f = log(f)", "same as @log"],
        ],
    ),
    mistakes=[
        mistake("Calling the function instead of passing it", '''
            hello = loud(hello())      # passes 'hi', not the function
        ''', '''
            hello = loud(hello)
        ''', "Pass the function itself, without brackets."),
        mistake("Forgetting to return the result", '''
            def wrapper(*args, **kwargs):
                func(*args, **kwargs)  # the decorated function returns None
        ''', '''
            def wrapper(*args, **kwargs):
                return func(*args, **kwargs)
        ''', "The wrapper must pass the original's result back."),
        mistake("Forgetting to return the wrapper", '''
            def log(func):
                def wrapper(): ...
                                       # returns None: the function disappears
        ''', '''
            def log(func):
                def wrapper(): ...
                return wrapper
        ''', "The decorator must return the new function."),
        mistake("A wrapper with no parameters", '''
            def wrapper():
                return func()          # TypeError when called with arguments
        ''', '''
            def wrapper(*args, **kwargs):
                return func(*args, **kwargs)
        ''', "Use *args and **kwargs so any function can be wrapped."),
    ],
    best=[
        "Always use *args, **kwargs in general-purpose wrappers.",
        "Always add @functools.wraps(func).",
        "Return the original's result from the wrapper.",
        "Keep each decorator to one job.",
        "Name decorators after what they add: log, timer, retry.",
    ],
    summary=[
        "Functions are objects: they can be stored, passed and returned.",
        "A decorator takes a function and returns a wrapper around it.",
        "@decorator above a function means f = decorator(f).",
        "*args, **kwargs and functools.wraps make decorators work for any function.",
        "Decorators with arguments add one more layer.",
    ],
    quiz=[
        output('''
            def twice(func):
                def wrapper(x):
                    return func(func(x))
                return wrapper
            @twice
            def add3(n):
                return n + 3
            print(add3(1))
        ''', ["7", "4", "10"], 0, "The wrapper calls add3 twice: 1 + 3 + 3.",
            whys={1: "The wrapper applies it twice.", 2: "Each call adds 3."}, topic="The @ syntax"),
        output('''
            def tag(func):
                def wrapper():
                    return "<b>" + func() + "</b>"
                return wrapper
            def hi():
                return "hi"
            hi = tag(hi)
            print(hi())
        ''', ["<b>hi</b>", "hi", "<b></b>"], 0, "hi now refers to the wrapper.",
            whys={1: "hi was replaced by the wrapper.", 2: "The wrapper calls the original."}, topic="Wrapping a function"),
        output('''
            import functools
            def plain(func):
                def wrapper(*args):
                    return func(*args)
                return wrapper
            def kept(func):
                @functools.wraps(func)
                def wrapper(*args):
                    return func(*args)
                return wrapper
            @plain
            def a(): pass
            @kept
            def b(): pass
            print(a.__name__, b.__name__)
        ''', ["wrapper b", "a b", "wrapper wrapper"], 0, "Only wraps copies the original name.",
            whys={1: "plain doesn't use wraps.", 2: "kept uses wraps."}, topic="*args, **kwargs and functools.wraps"),
        output('''
            def times(n):
                def deco(func):
                    def wrapper():
                        return func() * n
                    return wrapper
                return deco
            @times(3)
            def ha():
                return "ha"
            print(ha())
        ''', ["hahaha", "ha", "ha3"], 0, "times(3) makes a decorator that repeats the text 3 times.",
            whys={1: "The result is multiplied by 3.", 2: "* repeats a string."}, topic="Decorators with arguments"),
        choice("What does `@log` above `def f():` mean?", ["f = log(f)", "f = log()", "log = f(log)", "f() is called once, then log"], 0,
               "The decorator replaces f with what it returns.", whys={1: "log is given f.", 2: "The other way round.", 3: "Nothing is called yet."}, topic="The @ syntax"),
        choice("What is printed by `f = len` then `print(f(\"abc\"))`?", ["3", "len", "An error: you can't store a function", "abc"], 0,
               "Functions are values; f now refers to len.", whys={1: "f is called.", 2: "Functions can be stored.", 3: "len counts the letters."}, topic="Functions are objects"),
        error('''
            def log(func):
                def wrapper():
                    print("calling")
                    return func()
                return wrapper
            @log
            def add(a, b):
                return a + b
            print(add(1, 2))
        ''', 8, "The wrapper takes no arguments, but add is called with two.", raises="TypeError", topic="*args, **kwargs and functools.wraps"),
        blanks("Complete the decorator so the program prints `Start` then `5`.", '''
            def start(func):
                def wrapper(*args, **kwargs):
                    print("Start")
                    return func(*args, **kwargs)
                return ___
            ___
            def add(a, b):
                return a + b
            print(add(2, 3))
        ''', ["wrapper", "@start", "func", "start()"], ["wrapper", "@start"], "Return the wrapper; apply with @start.", expect="Start\n5", topic="Wrapping a function"),
        match([["def deco(func):", "Takes the function to decorate"], ["def wrapper(*args, **kwargs):", "The new function"], ["return func(*args, **kwargs)", "Calls the original"], ["@functools.wraps(func)", "Keeps the original's name"]],
              prompt="Match each line of a decorator to its job.", topic="*args, **kwargs and functools.wraps"),
        arrange("Arrange the lines so the program prints `HI`.", ["def upper(func):", "    def wrapper():", "        return func().upper()", "    return wrapper", "@upper", "def hi():", '    return "hi"', "print(hi())"],
                "Decorator, then the decorated function, then the call.", expect="HI", topic="The @ syntax"),
        write("Write a decorator `exclaim` that adds `!` to the end of the text a function returns, and use it on `def name(): return \"Ana\"`. Print `name()`: `Ana!`.", "Ana!", '''
            def exclaim(func):
                def wrapper():
                    return func() + "!"
                return wrapper

            @exclaim
            def name():
                return "Ana"

            print(name())
        ''', "The wrapper returns func() + \"!\"", topic="Wrapping a function"),
    ],
    tasks=[
        task("easy", "Pass a function", "Write `apply_all(func, values)` that returns a list of func applied to each value. Use it with `str.upper` and `len`:\n\n```\n['RED', 'BLUE']\n[3, 4]\n```",
             requirements=["Pass the functions without brackets."], constraints=MOD, starter='WORDS = ["red", "blue"]\n',
             solution='def apply_all(func, values):\n    return [func(v) for v in values]\n\n\nWORDS = ["red", "blue"]\nprint(apply_all(str.upper, WORDS))\nprint(apply_all(len, WORDS))', out="['RED', 'BLUE']\n[3, 4]",
             tests=[T("apply_all", "apply_all(abs, [-1, 2])", [1, 2], hidden=True)], hints=["func(v) calls whatever function was passed.", "apply_all(len, WORDS)"]),
        task("easy", "Before and after", "Write a decorator `banner` whose wrapper prints `=====` before and after calling the function. Decorate `hello`:\n\n```\n=====\nHello!\n=====\n```",
             requirements=["Use @banner."], constraints=MOD, starter='def hello():\n    print("Hello!")\n',
             solution='def banner(func):\n    def wrapper():\n        print("=====")\n        func()\n        print("=====")\n    return wrapper\n\n\n@banner\ndef hello():\n    print("Hello!")\n\n\nhello()', out="=====\nHello!\n=====",
             tests=[T("decorator", "'@banner' in _SOURCE and output_of(banner(lambda: print('x'))) == '=====\\nx\\n====='", True, hidden=True)], hints=["def wrapper(): ... func() ...", "return wrapper; put @banner above hello."]),
        task("easy", "Shout it", "Write a decorator `shout` that upper-cases the text the function returns and adds `!`. Decorate both functions:\n\n```\nHELLO THERE!\nGOODBYE!\n```",
             requirements=["The wrapper returns the new text."], constraints=MOD, starter='def greet():\n    return "hello there"\n\n\ndef farewell():\n    return "goodbye"\n',
             solution='def shout(func):\n    def wrapper():\n        return func().upper() + "!"\n    return wrapper\n\n\n@shout\ndef greet():\n    return "hello there"\n\n\n@shout\ndef farewell():\n    return "goodbye"\n\n\nprint(greet())\nprint(farewell())', out="HELLO THERE!\nGOODBYE!",
             tests=[T("shout", "shout(lambda: 'ok')()", "OK!", hidden=True)], hints=["return func().upper() + \"!\"", "Decorate both functions."]),
        task("easy", "Apply by hand", "Without the @ syntax, wrap `tidy` with the `strip_result` decorator by assignment:\n\n```\n[hello]\n```",
             requirements=["Don't use @."], constraints=MOD, starter='def strip_result(func):\n    def wrapper(text):\n        return func(text).strip()\n    return wrapper\n\n\ndef tidy(text):\n    return text.lower()\n\n\n',
             solution='def strip_result(func):\n    def wrapper(text):\n        return func(text).strip()\n    return wrapper\n\n\ndef tidy(text):\n    return text.lower()\n\n\ntidy = strip_result(tidy)\nprint(f"[{tidy(\'  HELLO \')}]")', out="[hello]",
             tests=[T("no @", "'@' not in _SOURCE and tidy(' A ') == 'a'", True, hidden=True)], hints=["tidy = strip_result(tidy)", "Then call tidy as usual."]),
        task("easy", "Any arguments", "Write a decorator `announce` whose wrapper takes `*args, **kwargs`, prints `Running NAME`, and returns the function's result:\n\n```\nRunning add\n7\nRunning greet\nHi, Ana\n```",
             requirements=["Use func.__name__."], constraints=MOD, starter='def add(a, b):\n    return a + b\n\n\ndef greet(name, greeting="Hi"):\n    return f"{greeting}, {name}"\n',
             solution='def announce(func):\n    def wrapper(*args, **kwargs):\n        print("Running", func.__name__)\n        return func(*args, **kwargs)\n    return wrapper\n\n\n@announce\ndef add(a, b):\n    return a + b\n\n\n@announce\ndef greet(name, greeting="Hi"):\n    return f"{greeting}, {name}"\n\n\nprint(add(3, 4))\nprint(greet("Ana"))',
             out="Running add\n7\nRunning greet\nHi, Ana", tests=[T("kwargs", "greet('Bo', greeting='Yo')", "Yo, Bo", hidden=True)], hints=["def wrapper(*args, **kwargs):", "return func(*args, **kwargs)"]),
        task("intermediate", "Keep the name", "Add `functools.wraps` to the `log` decorator so the decorated function keeps its name and docstring:\n\n```\nlog: area(3, 4)\n12\narea\nWork out a rectangle's area.\n```",
             requirements=["Use @functools.wraps(func)."], constraints=MOD, starter='import functools\n\n\ndef log(func):\n    def wrapper(*args, **kwargs):\n        print(f"log: {func.__name__}{args}")\n        return func(*args, **kwargs)\n    return wrapper\n\n\n@log\ndef area(w, h):\n    """Work out a rectangle\'s area."""\n    return w * h\n\n\nprint(area(3, 4))\nprint(area.__name__)\nprint(area.__doc__)\n',
             solution='import functools\n\n\ndef log(func):\n    @functools.wraps(func)\n    def wrapper(*args, **kwargs):\n        print(f"log: {func.__name__}{args}")\n        return func(*args, **kwargs)\n    return wrapper\n\n\n@log\ndef area(w, h):\n    """Work out a rectangle\'s area."""\n    return w * h\n\n\nprint(area(3, 4))\nprint(area.__name__)\nprint(area.__doc__)',
             out="log: area(3, 4)\n12\narea\nWork out a rectangle's area.", hints=["Put @functools.wraps(func) right above def wrapper.", "It copies __name__ and __doc__."]),
        task("intermediate", "Call counter", "Write a decorator `counted` that keeps a count of calls in an attribute `wrapper.calls` (starting at 0). Call the decorated function three times:\n\n```\nhi\nhi\nhi\nCalled 3 times\n```",
             requirements=["Store the count on the wrapper function."], constraints=MOD, starter='def say_hi():\n    print("hi")\n',
             solution='import functools\n\n\ndef counted(func):\n    @functools.wraps(func)\n    def wrapper(*args, **kwargs):\n        wrapper.calls += 1\n        return func(*args, **kwargs)\n    wrapper.calls = 0\n    return wrapper\n\n\n@counted\ndef say_hi():\n    print("hi")\n\n\nfor _ in range(3):\n    say_hi()\nprint(f"Called {say_hi.calls} times")',
             out="hi\nhi\nhi\nCalled 3 times", tests=[T("separate counts", "(lambda f, g: (f(), f(), g(), [f.calls, g.calls])[3])(counted(lambda: 1), counted(lambda: 2))", [2, 1], hidden=True)], hints=["Functions can have attributes: wrapper.calls = 0.", "Add 1 inside the wrapper."]),
        task("intermediate", "Check positive", "Write a decorator `positive` that raises `ValueError(\"arguments must be positive\")` if any positional argument is a number ≤ 0, otherwise calls the function:\n\n```\n12\nError: arguments must be positive\n```",
             requirements=["Check args in the wrapper before calling."], constraints=MOD, starter='def area(w, h):\n    return w * h\n',
             solution='import functools\n\n\ndef positive(func):\n    @functools.wraps(func)\n    def wrapper(*args, **kwargs):\n        if any(a <= 0 for a in args):\n            raise ValueError("arguments must be positive")\n        return func(*args, **kwargs)\n    return wrapper\n\n\n@positive\ndef area(w, h):\n    return w * h\n\n\nprint(area(3, 4))\ntry:\n    area(3, -1)\nexcept ValueError as e:\n    print("Error:", e)',
             out="12\nError: arguments must be positive", tests=[T("zero", "_raises(area, 0, 5)", "ValueError", hidden=True)], hints=["any(a <= 0 for a in args)", "Raise before calling func."]),
        task("intermediate", "Stacked decorators", "Write `bold` (wraps the text in `**`) and `italic` (wraps it in `_`). Stack both on `title()` so it prints:\n\n```\n**_Report_**\n```",
             requirements=["Use two @ lines; think about which is applied first."], constraints=MOD, starter='def title():\n    return "Report"\n',
             solution='def bold(func):\n    def wrapper():\n        return "**" + func() + "**"\n    return wrapper\n\n\ndef italic(func):\n    def wrapper():\n        return "_" + func() + "_"\n    return wrapper\n\n\n@bold\n@italic\ndef title():\n    return "Report"\n\n\nprint(title())',
             out="**_Report_**", tests=[T("both", "[bold(lambda: 'x')(), italic(lambda: 'x')()]", ["**x**", "_x_"], hidden=True)], hints=["The decorator nearest the function is applied first.", "@bold on top, @italic below."]),
        task("intermediate", "Repeat n times", "Write a decorator with an argument, `repeat(times)`, that calls the function that many times and returns a list of the results:\n\n```\n['roll', 'roll', 'roll']\n['Hi, Bo', 'Hi, Bo']\n```",
             requirements=["Three layers: repeat → decorator → wrapper."], constraints=MOD, starter='',
             solution='import functools\n\n\ndef repeat(times):\n    def decorator(func):\n        @functools.wraps(func)\n        def wrapper(*args, **kwargs):\n            return [func(*args, **kwargs) for _ in range(times)]\n        return wrapper\n    return decorator\n\n\n@repeat(3)\ndef roll():\n    return "roll"\n\n\n@repeat(2)\ndef greet(name):\n    return f"Hi, {name}"\n\n\nprint(roll())\nprint(greet("Bo"))',
             out="['roll', 'roll', 'roll']\n['Hi, Bo', 'Hi, Bo']", tests=[T("repeat", "repeat(4)(lambda x: x * 2)(5)", [10, 10, 10, 10], hidden=True)], hints=["repeat returns decorator; decorator returns wrapper.", "A list comprehension calls func times times."]),
        task("advanced", "Retry", "Write `retry(attempts)`, a decorator that calls the function again when it raises ValueError, up to attempts times in total, printing `Attempt N failed: MESSAGE` each time; if every attempt fails it raises the last error. `flaky` fails twice, then works:\n\n```\nAttempt 1 failed: not ready\nAttempt 2 failed: not ready\nConnected\nAttempt 1 failed: always broken\nAttempt 2 failed: always broken\nGave up: always broken\n```",
             requirements=["Re-raise the last error with raise."], constraints=MOD, starter='STATE = {"tries": 0}\n\n\ndef flaky():\n    STATE["tries"] += 1\n    if STATE["tries"] < 3:\n        raise ValueError("not ready")\n    return "Connected"\n\n\ndef broken():\n    raise ValueError("always broken")\n',
             solution='import functools\n\nSTATE = {"tries": 0}\n\n\ndef retry(attempts):\n    def decorator(func):\n        @functools.wraps(func)\n        def wrapper(*args, **kwargs):\n            for n in range(1, attempts + 1):\n                try:\n                    return func(*args, **kwargs)\n                except ValueError as e:\n                    print(f"Attempt {n} failed: {e}")\n                    if n == attempts:\n                        raise\n        return wrapper\n    return decorator\n\n\n@retry(3)\ndef flaky():\n    STATE["tries"] += 1\n    if STATE["tries"] < 3:\n        raise ValueError("not ready")\n    return "Connected"\n\n\n@retry(2)\ndef broken():\n    raise ValueError("always broken")\n\n\nprint(flaky())\ntry:\n    broken()\nexcept ValueError as e:\n    print("Gave up:", e)',
             out="Attempt 1 failed: not ready\nAttempt 2 failed: not ready\nConnected\nAttempt 1 failed: always broken\nAttempt 2 failed: always broken\nGave up: always broken", tests=[T("success first time", "output_of(lambda: print(retry(5)(lambda: 'ok')()))", "ok", hidden=True)], hints=["Loop over the attempt numbers with try/except inside.", "A bare raise inside except re-raises the error."]),
        task("advanced", "Memo cache", "Write a decorator `memo` that stores each result in a dictionary keyed by the arguments, so slow calls happen only once. `slow_square` prints `computing N` when it really runs:\n\n```\ncomputing 4\n16\n16\ncomputing 5\n25\nCached: 2\n```",
             requirements=["Keep the dictionary on the wrapper as wrapper.cache."], constraints=MOD, starter='def slow_square(n):\n    print("computing", n)\n    return n * n\n',
             solution='import functools\n\n\ndef memo(func):\n    @functools.wraps(func)\n    def wrapper(*args):\n        if args not in wrapper.cache:\n            wrapper.cache[args] = func(*args)\n        return wrapper.cache[args]\n    wrapper.cache = {}\n    return wrapper\n\n\n@memo\ndef slow_square(n):\n    print("computing", n)\n    return n * n\n\n\nprint(slow_square(4))\nprint(slow_square(4))\nprint(slow_square(5))\nprint("Cached:", len(slow_square.cache))',
             out="computing 4\n16\n16\ncomputing 5\n25\nCached: 2", tests=[T("two args", "(lambda f: (f(2, 3), f(2, 3), len(f.cache)))(memo(lambda a, b: a ** b))", [8, 8, 1], hidden=True)], hints=["The args tuple can be a dictionary key.", "Only call func if args isn't in the cache."]),
        task("advanced", "Type check", "Write `accepts(*types)`, a decorator that raises `TypeError(\"argument N must be TYPE\")` (N counted from 1) if a positional argument isn't an instance of its type:\n\n```\nAna is 12\nError: argument 2 must be int\nError: argument 1 must be str\n```",
             requirements=["Use zip and isinstance."], constraints=MOD, starter='',
             solution='import functools\n\n\ndef accepts(*types):\n    def decorator(func):\n        @functools.wraps(func)\n        def wrapper(*args, **kwargs):\n            for n, (arg, kind) in enumerate(zip(args, types), start=1):\n                if not isinstance(arg, kind):\n                    raise TypeError(f"argument {n} must be {kind.__name__}")\n            return func(*args, **kwargs)\n        return wrapper\n    return decorator\n\n\n@accepts(str, int)\ndef describe(name, age):\n    return f"{name} is {age}"\n\n\nprint(describe("Ana", 12))\nfor args in [("Bo", "ten"), (5, 5)]:\n    try:\n        describe(*args)\n    except TypeError as e:\n        print("Error:", e)',
             out="Ana is 12\nError: argument 2 must be int\nError: argument 1 must be str", tests=[T("float", "_raises(accepts(float)(lambda x: x), 1)", "TypeError", hidden=True)], hints=["enumerate(zip(args, types), start=1)", "kind.__name__ gives the type's name."]),
        task("debugging", "Fix: lost result", "The decorated function returns None because the wrapper doesn't return the result. Fix it:\n\n```\nCalculating...\n9\n```",
             requirements=["Keep the decorator."], constraints=MOD, starter='def busy(func):\n    def wrapper(*args, **kwargs):\n        print("Calculating...")\n        func(*args, **kwargs)\n    return wrapper\n\n\n@busy\ndef square(n):\n    return n * n\n\n\nprint(square(3))\n',
             solution='def busy(func):\n    def wrapper(*args, **kwargs):\n        print("Calculating...")\n        return func(*args, **kwargs)\n    return wrapper\n\n\n@busy\ndef square(n):\n    return n * n\n\n\nprint(square(3))', out="Calculating...\n9", hints=["The wrapper's return value is what callers get.", "return func(*args, **kwargs)"]),
        task("debugging", "Fix: missing arguments", "The wrapper takes no parameters, so calling `add(2, 5)` fails, and the decorator forgets to return the wrapper. Fix both:\n\n```\n[add]\n7\n```",
             requirements=["Use *args and **kwargs."], constraints=MOD, starter='def tag(func):\n    def wrapper():\n        print(f"[{func.__name__}]")\n        return func()\n\n\n@tag\ndef add(a, b):\n    return a + b\n\n\nprint(add(2, 5))\n',
             solution='def tag(func):\n    def wrapper(*args, **kwargs):\n        print(f"[{func.__name__}]")\n        return func(*args, **kwargs)\n    return wrapper\n\n\n@tag\ndef add(a, b):\n    return a + b\n\n\nprint(add(2, 5))', out="[add]\n7", hints=["def wrapper(*args, **kwargs):", "The decorator must return wrapper."]),
        task("real-world", "Login required", "Write a decorator `login_required` for functions whose first argument is a user dictionary: if `user[\"logged_in\"]` is False it returns `Please log in first` instead of calling the function. Read user names until `done` (users in USERS; others print `Unknown user`) and show each one's account page:\n\n```\nUser: ana\nWelcome back, Ana. Balance: £120\nUser: bo\nPlease log in first\nUser: zed\nUnknown user\nUser: done\n```",
             requirements=["The account function itself has no login check."], constraints=MOD + INP, stdin="ana\nbo\nzed\ndone\n", starter='USERS = {"ana": {"name": "Ana", "logged_in": True, "balance": 120}, "bo": {"name": "Bo", "logged_in": False, "balance": 55}}\n',
             solution='import functools\n\nUSERS = {"ana": {"name": "Ana", "logged_in": True, "balance": 120}, "bo": {"name": "Bo", "logged_in": False, "balance": 55}}\n\n\ndef login_required(func):\n    @functools.wraps(func)\n    def wrapper(user, *args, **kwargs):\n        if not user["logged_in"]:\n            return "Please log in first"\n        return func(user, *args, **kwargs)\n    return wrapper\n\n\n@login_required\ndef account_page(user):\n    return f"Welcome back, {user[\'name\']}. Balance: £{user[\'balance\']}"\n\n\nwhile True:\n    name = input("User: ")\n    if name == "done":\n        break\n    if name not in USERS:\n        print("Unknown user")\n    else:\n        print(account_page(USERS[name]))',
             out="User: ana\nWelcome back, Ana. Balance: £120\nUser: bo\nPlease log in first\nUser: zed\nUnknown user\nUser: done", sample_lines=2,
             tests=[T("decorator", "login_required(lambda u: 'ok')({'logged_in': True}) == 'ok' and login_required(lambda u: 'ok')({'logged_in': False}) == 'Please log in first'", True, hidden=True)], hints=["The wrapper takes user as its first parameter.", "Return the message instead of calling func."]),
    ],
    challenge=challenge("Intermediate", "Timer label",
        "Write a decorator with an argument, `labelled(label)`, that prints `[LABEL] start` before and `[LABEL] end` after the call, and returns the result:\n\n```\n[maths] start\n[maths] end\n120\n```",
        requirements=["Use functools.wraps."], constraints=MOD, starter="",
        solution='import functools\n\n\ndef labelled(label):\n    def decorator(func):\n        @functools.wraps(func)\n        def wrapper(*args, **kwargs):\n            print(f"[{label}] start")\n            result = func(*args, **kwargs)\n            print(f"[{label}] end")\n            return result\n        return wrapper\n    return decorator\n\n\n@labelled("maths")\ndef factorial(n):\n    total = 1\n    for i in range(2, n + 1):\n        total *= i\n    return total\n\n\nprint(factorial(5))',
        out="[maths] start\n[maths] end\n120", tests=[T("name kept", "factorial.__name__", "factorial", hidden=True)],
        hints=["Save the result, print end, then return it.", "Three layers: labelled → decorator → wrapper."]),
)


L4 = lesson(
    title="Closures",
    minutes=40,
    objectives=[
        "Write functions inside functions.",
        "Explain what a closure is and what it remembers.",
        "Change an enclosing variable with `nonlocal`.",
        "Build function factories that make customised functions.",
        "Choose between a closure and a class.",
    ],
    intro=P("""
        In the last lesson, each decorator's wrapper used `func`, even after the decorator had finished running. How does the wrapper still know what `func` was?

        The answer is a **closure**: an inner function that remembers the variables around it when it was made. Closures let you build small, customised functions, and they're the engine inside every decorator.
    """),
    definition=P("""
        A **closure** is an inner function that keeps access to variables from the function that created it, even after that function has returned:

        ```
        def make_multiplier(n):
            def multiply(x):
                return x * n      # n comes from the enclosing function
            return multiply

        triple = make_multiplier(3)
        triple(5)                 # 15: triple still remembers n = 3
        ```
    """),
    why=P("""
        - **Custom functions on demand**: make `triple`, `double`, `add_tax` from one factory.
        - **Private state**: a counter that nothing else can change.
        - **Understanding decorators**: wrappers are closures over `func`.
    """),
    how=P("""
        1. Define an inner function inside an outer one.
        2. Let the inner function use the outer function's variables or parameters.
        3. Return the inner function (without calling it).
        4. Call the returned function later: it still sees those variables.
        5. To **change** an enclosing variable, declare it `nonlocal` in the inner function.
    """),
    syntax=dict(
        code=D('''
            def make_counter():
                count = 0
                def counter():
                    nonlocal count
                    count += 1
                    return count
                return counter

            tick = make_counter()
            tick()
            print(tick())
        '''),
        notes=[
            "The outer function.",
            "A variable the closure will remember.",
            "The inner function.",
            "Allow changing the enclosing count.",
            "Change it.",
            "Return the new value.",
            "Return the function itself.",
            "tick is a closure with its own count.",
            "1",
            "2",
        ],
    ),
    explanation=[
        dict(heading="Nested functions", body=P("""
            A function can be defined inside another. The inner one only exists while the outer runs, unless it's returned:

            ```
            def outer():
                def helper(x):
                    return x * 2
                return helper(5)
            ```

            The inner function can **read** the outer function's variables.
        """)),
        dict(heading="What a closure is", body=P("""
            When an inner function that uses outer variables is returned, it carries those variables with it:

            ```
            def greeter(greeting):
                def greet(name):
                    return f"{greeting}, {name}"
                return greet

            hi = greeter("Hi")
            hello = greeter("Hello")
            hi("Ana"), hello("Ana")     # ('Hi, Ana', 'Hello, Ana')
            ```

            Each call to `greeter` makes a new closure with its own `greeting`.
        """)),
        dict(heading="nonlocal", body=P("""
            Assigning to a name inside a function makes it local. To change the enclosing function's variable instead, say `nonlocal`:

            ```
            def make_counter():
                count = 0
                def counter():
                    nonlocal count
                    count += 1
                    return count
                return counter
            ```

            Without `nonlocal`, `count += 1` raises `UnboundLocalError`. (Changing a list's contents, like `items.append(x)`, needs no nonlocal.)
        """)),
        dict(heading="Function factories", body=P("""
            A **factory** is a function that builds and returns other functions:

            ```
            def make_tax(rate):
                def add_tax(price):
                    return round(price * (1 + rate), 2)
                return add_tax

            uk = make_tax(0.20)
            uk(10)      # 12.0
            ```
        """)),
        dict(heading="Closures versus classes", body=P("""
            A closure with state is like a tiny object with one method. Use:

            - a **closure** for one small behaviour with a little state (a counter, a multiplier);
            - a **class** when there are several methods or attributes others need to read.

            ```
            tick = make_counter()        # closure
            c = Counter(); c.add()       # class
            ```
        """)),
    ],
    examples=[
        example("An inner function reads outer variables", '''
            def describe(name):
                greeting = "Hello"
                def line():
                    return f"{greeting}, {name}!"
                return line()

            print(describe("Ana"))
        ''', "Hello, Ana!", [
            "The outer function.",
            "A local variable.",
            "An inner function...",
            "...that reads both outer names.",
            "Call it and return the text.",
            "Use the outer function.",
        ]),
        example("A closure remembers", '''
            def make_multiplier(n):
                def multiply(x):
                    return x * n
                return multiply

            double = make_multiplier(2)
            triple = make_multiplier(3)
            print(double(10), triple(10))
        ''', "20 30", [
            "A factory.",
            "The inner function...",
            "...uses n from outside.",
            "Return it uncalled.",
            "One closure with n = 2.",
            "Another with n = 3.",
            "Each remembers its own n.",
        ]),
        example("Changing state with nonlocal", '''
            def make_counter():
                count = 0
                def counter():
                    nonlocal count
                    count += 1
                    return count
                return counter

            a = make_counter()
            b = make_counter()
            a()
            a()
            print(a(), b())
        ''', "3 1", [
            "A factory.",
            "State for the closure.",
            "The inner function.",
            "Change the outer count.",
            "Add one.",
            "Return it.",
            "Return the function.",
            "One counter.",
            "Another, separate.",
            "1",
            "2",
            "a is at 3; b has its own count.",
        ]),
        example("A function factory", '''
            def make_tax(rate):
                def add_tax(price):
                    return round(price * (1 + rate), 2)
                return add_tax

            uk = make_tax(0.20)
            low = make_tax(0.05)
            print(uk(10), low(10), uk(2.5))
        ''', "12.0 10.5 3.0", [
            "A factory taking a rate.",
            "The function it builds...",
            "...uses that rate.",
            "Return it.",
            "A 20% version.",
            "A 5% version.",
            "Each remembers its rate.",
        ]),
        example("Closure or class", '''
            def make_total():
                items = []
                def add(price):
                    items.append(price)
                    return sum(items)
                return add

            class Total:
                def __init__(self):
                    self.items = []
                def add(self, price):
                    self.items.append(price)
                    return sum(self.items)

            f = make_total()
            t = Total()
            f(2)
            t.add(2)
            print(f(3), t.add(3), t.items)
        ''', "5 5 [2, 3]", [
            "A closure version.",
            "Its private state.",
            "The one behaviour.",
            "Changing a list needs no nonlocal.",
            "The running total.",
            "Return the function.",
            "A class version.",
            "Constructor.",
            "State as an attribute.",
            "The method.",
            "Same change.",
            "Same total.",
            "A closure.",
            "An object.",
            "Add 2 with the closure...",
            "...and with the object.",
            "Same answers; only the class lets others read the items.",
        ]),
    ],
    applications=[
        dict(title="Decorators", body="Every wrapper is a closure over the function it wraps."),
        dict(title="Custom calculators", body="make_tax(rate), make_discount(percent), make_converter(factor)."),
        dict(title="Callbacks", body="A button handler that remembers which button it belongs to."),
        dict(title="Counters and IDs", body="A private counter nothing else can reset."),
    ],
    comparison=dict(
        title="Closure versus class",
        intro="Two ways to keep state with behaviour.",
        columns=["", "Closure", "Class"],
        rows=[
            ["Good for", "one small behaviour", "several methods and attributes"],
            ["State", "enclosing variables (hidden)", "attributes (visible)"],
            ["Changing state", "nonlocal (or mutate a list)", "self.attribute = ..."],
            ["Lines of code", "few", "more, but clearer when it grows"],
        ],
    ),
    mistakes=[
        mistake("Changing an enclosing variable without nonlocal", '''
            def counter():
                count += 1       # UnboundLocalError
        ''', '''
            def counter():
                nonlocal count
                count += 1
        ''', "Assignment makes a name local unless declared nonlocal."),
        mistake("Returning the call instead of the function", '''
            return multiply(x)   # NameError, or a number instead of a function
        ''', '''
            return multiply
        ''', "A factory returns the inner function itself."),
        mistake("Closures in a loop all seeing the last value", '''
            funcs = [lambda: i for i in range(3)]
            [f() for f in funcs]          # [2, 2, 2]
        ''', '''
            funcs = [lambda i=i: i for i in range(3)]   # or a factory
        ''', "Closures see the variable, not its value at the time."),
        mistake("Using global instead of nonlocal", '''
            def counter():
                global count     # the module's count, not the factory's
        ''', '''
            def counter():
                nonlocal count
        ''', "nonlocal refers to the enclosing function's variable."),
    ],
    best=[
        "Use factories to make families of similar functions.",
        "Keep closures small; switch to a class when they grow.",
        "Use nonlocal only when you need to reassign.",
        "Name factories make_something.",
        "Remember: each factory call makes fresh, separate state.",
    ],
    summary=[
        "Functions can be defined inside functions.",
        "A closure remembers the enclosing function's variables.",
        "nonlocal lets an inner function reassign an enclosing variable.",
        "Function factories return customised functions.",
        "Closures suit small behaviours; classes suit bigger ones.",
    ],
    quiz=[
        output('''
            def make_adder(n):
                def add(x):
                    return x + n
                return add
            plus5 = make_adder(5)
            plus1 = make_adder(1)
            print(plus5(10), plus1(10))
        ''', ["15 11", "15 15", "11 11"], 0, "Each closure remembers its own n.",
            whys={1: "plus1 has n = 1.", 2: "plus5 has n = 5."}, topic="What a closure is"),
        output('''
            def make_counter():
                n = 0
                def count():
                    nonlocal n
                    n += 2
                    return n
                return count
            c = make_counter()
            c()
            print(c(), make_counter()())
        ''', ["4 2", "2 2", "4 4"], 0, "c keeps its own n; a new counter starts again.",
            whys={1: "c was already called once.", 2: "A new factory call has fresh state."}, topic="nonlocal"),
        output('''
            def outer():
                x = "outer"
                def inner():
                    return x.upper()
                return inner()
            print(outer())
        ''', ["OUTER", "outer", "NameError"], 0, "Inner functions can read outer variables.",
            whys={1: "inner upper-cases it.", 2: "x is visible inside inner."}, topic="Nested functions"),
        output('''
            def make_tag(tag):
                def wrap(text):
                    return f"<{tag}>{text}</{tag}>"
                return wrap
            b = make_tag("b")
            print(b("hi"))
        ''', ["<b>hi</b>", "<tag>hi</tag>", "<hi>b</hi>"], 0, "The factory builds a function for one tag.",
            whys={1: "tag is replaced by its value.", 2: "The text goes inside."}, topic="Function factories"),
        choice("What does a closure remember?", ["Variables from the function that created it", "Every global variable's value at the time", "Nothing: it's an ordinary function", "Only its own parameters"], 0,
               "It keeps the enclosing scope alive.", whys={1: "Only names it uses from the enclosing function.", 2: "That's the point of closures.", 3: "It also keeps enclosing variables."}, topic="What a closure is"),
        choice("When is a class usually better than a closure?", ["When there are several methods or attributes others need", "When there is one tiny behaviour", "When you want fewer lines", "Never"], 0,
               "Classes scale better.", whys={1: "That suits a closure.", 2: "Closures are shorter.", 3: "Both have their place."}, topic="Closures versus classes"),
        error('''
            def make_counter():
                count = 0
                def counter():
                    count += 1
                    return count
                return counter
            make_counter()()
        ''', 3, "count is assigned in counter, so it's local there; nonlocal is missing.", raises="UnboundLocalError", topic="nonlocal"),
        blanks("Complete the code so it prints `1 2`.", '''
            def make_counter():
                n = 0
                def count():
                    ___ n
                    n += 1
                    return n
                return ___
            c = make_counter()
            print(c(), c())
        ''', ["nonlocal", "count", "global", "count()"], ["nonlocal", "count"], "nonlocal n; return the function uncalled.", expect="1 2", topic="nonlocal"),
        match([["def outer(): def inner(): ...", "A nested function"], ["return inner", "Returns the closure"], ["nonlocal total", "Lets inner reassign an outer variable"], ["make_tax(0.2)", "Calls a factory"]],
              prompt="Match each piece to what it does.", topic="Function factories"),
        arrange("Arrange the lines so the program prints `10`.", ["def make_multiplier(n):", "    def multiply(x):", "        return x * n", "    return multiply", "double = make_multiplier(2)", "print(double(5))"],
                "Factory, inner function, return it, then use it.", expect="10", topic="Function factories"),
        write("Write a factory `make_power(p)` returning a function that raises its argument to the power p. Print `make_power(3)(2)`: `8`.", "8", '''
            def make_power(p):
                def power(x):
                    return x ** p
                return power

            print(make_power(3)(2))
        ''', "def power(x): return x ** p; return power", topic="Function factories"),
    ],
    tasks=[
        task("easy", "Inner helper", "Write `format_total(prices)` containing an inner function `pounds(x)` that formats a number as `£X.XX`. Return the total formatted:\n\n```\n£7.45\n```",
             requirements=["pounds is defined inside format_total."], constraints=MOD, starter="PRICES = [1.5, 2.75, 3.2]\n",
             solution='def format_total(prices):\n    def pounds(x):\n        return f"£{x:.2f}"\n    return pounds(sum(prices))\n\n\nPRICES = [1.5, 2.75, 3.2]\nprint(format_total(PRICES))', out="£7.45",
             tests=[T("inner", "'pounds' not in globals() and format_total([1]) == '£1.00'", True, hidden=True)], hints=["Define pounds inside format_total.", "return pounds(sum(prices))"]),
        task("easy", "Multipliers", "Write a factory `make_multiplier(n)` and use it to make `double` and `triple`:\n\n```\n14 21\n```",
             requirements=["Return the inner function."], constraints=MOD, starter="",
             solution='def make_multiplier(n):\n    def multiply(x):\n        return x * n\n    return multiply\n\n\ndouble = make_multiplier(2)\ntriple = make_multiplier(3)\nprint(double(7), triple(7))', out="14 21",
             tests=[T("factory", "make_multiplier(10)(4)", 40, hidden=True)], hints=["def multiply(x): return x * n", "return multiply (no brackets)."]),
        task("easy", "Greeters", "Write a factory `greeter(greeting)` and make `hi` and `welcome` greeters:\n\n```\nHi, Ana!\nWelcome, Bo!\n```",
             requirements=["Each greeter remembers its greeting."], constraints=MOD, starter="",
             solution='def greeter(greeting):\n    def greet(name):\n        return f"{greeting}, {name}!"\n    return greet\n\n\nhi = greeter("Hi")\nwelcome = greeter("Welcome")\nprint(hi("Ana"))\nprint(welcome("Bo"))', out="Hi, Ana!\nWelcome, Bo!",
             tests=[T("greeter", "greeter('Yo')('Cy')", "Yo, Cy!", hidden=True)], hints=["The inner function uses greeting from outside.", "Return the inner function."]),
        task("easy", "Counter", "Write `make_counter()` returning a function that counts up by one each call, using nonlocal:\n\n```\n1 2 3\n1\n```",
             requirements=["Use nonlocal."], constraints=MOD, starter="",
             solution='def make_counter():\n    count = 0\n    def counter():\n        nonlocal count\n        count += 1\n        return count\n    return counter\n\n\ntick = make_counter()\nprint(tick(), tick(), tick())\nprint(make_counter()())', out="1 2 3\n1",
             tests=[T("nonlocal", "'nonlocal' in _SOURCE", True, hidden=True)], hints=["count = 0 in the outer function.", "nonlocal count before count += 1."]),
        task("easy", "Tax calculators", "Write `make_tax(rate)` and make calculators for 20% and 5%. Print each price with both:\n\n```\n10.0: 12.0 / 10.5\n4.99: 5.99 / 5.24\n```",
             requirements=["Round to 2 places."], constraints=MOD, starter="PRICES = [10.0, 4.99]\n",
             solution='def make_tax(rate):\n    def add_tax(price):\n        return round(price * (1 + rate), 2)\n    return add_tax\n\n\nPRICES = [10.0, 4.99]\nvat = make_tax(0.20)\nlow = make_tax(0.05)\nfor p in PRICES:\n    print(f"{p}: {vat(p)} / {low(p)}")', out="10.0: 12.0 / 10.5\n4.99: 5.99 / 5.24",
             tests=[T("tax", "make_tax(0.1)(100)", 110.0, hidden=True)], hints=["round(price * (1 + rate), 2)", "Two calls to the factory."]),
        task("intermediate", "Running average", "Write `make_averager()` returning a function that takes a number and returns the average of every number given so far:\n\n```\n10.0\n15.0\n20.0\n```",
             requirements=["Keep the numbers in a list in the enclosing function."], constraints=MOD, starter="",
             solution='def make_averager():\n    numbers = []\n    def average(n):\n        numbers.append(n)\n        return sum(numbers) / len(numbers)\n    return average\n\n\navg = make_averager()\nfor n in [10, 20, 30]:\n    print(avg(n))', out="10.0\n15.0\n20.0",
             tests=[T("separate", "(lambda a, b: (a(4), a(8), b(1))[1:])(make_averager(), make_averager())", [6.0, 1.0], hidden=True)], hints=["numbers.append needs no nonlocal.", "sum / len."]),
        task("intermediate", "Bank balance", "Write `make_account(balance)` returning a function `change(amount)` that adds amount (negative to withdraw), refuses changes that would go below 0 (returning `Refused`), and otherwise returns the new balance:\n\n```\n130\n80\nRefused\n80\n```",
             requirements=["Use nonlocal balance."], constraints=MOD, starter="",
             solution='def make_account(balance):\n    def change(amount):\n        nonlocal balance\n        if balance + amount < 0:\n            return "Refused"\n        balance += amount\n        return balance\n    return change\n\n\nacc = make_account(100)\nprint(acc(30))\nprint(acc(-50))\nprint(acc(-100))\nprint(acc(0))', out="130\n80\nRefused\n80",
             tests=[T("account", "(lambda a: [a(-6), a(-5)])(make_account(5))", ["Refused", 0], hidden=True)], hints=["The parameter balance is the closure's state.", "nonlocal balance before changing it."]),
        task("intermediate", "Discount factory", "Write `make_discount(percent, minimum=0)` returning a function that takes a total and applies the discount only if total ≥ minimum. Make two discounts and print the results:\n\n```\n18.0\n45.0\n90.0\n```",
             requirements=["Round to 2 places."], constraints=MOD, starter="",
             solution='def make_discount(percent, minimum=0):\n    def apply(total):\n        if total < minimum:\n            return total\n        return round(total * (100 - percent) / 100, 2)\n    return apply\n\n\nten_off = make_discount(10)\nbig_spender = make_discount(10, minimum=50)\nprint(ten_off(20))\nprint(big_spender(45.0))\nprint(big_spender(100))', out="18.0\n45.0\n90.0",
             tests=[T("discount", "[make_discount(50)(9), make_discount(50, 10)(9)]", [4.5, 9], hidden=True)], hints=["Compare with minimum first.", "total * (100 - percent) / 100"]),
        task("intermediate", "ID maker", "Write `make_ids(prefix)` returning a function that gives `PREFIX1`, `PREFIX2`, … on each call. Make one for books and one for members:\n\n```\nB1 B2 M1 B3\n```",
             requirements=["Each maker has its own count."], constraints=MOD, starter="",
             solution='def make_ids(prefix):\n    n = 0\n    def next_id():\n        nonlocal n\n        n += 1\n        return f"{prefix}{n}"\n    return next_id\n\n\nbook_id = make_ids("B")\nmember_id = make_ids("M")\nprint(book_id(), book_id(), member_id(), book_id())', out="B1 B2 M1 B3",
             tests=[T("ids", "(lambda f: [f(), f()])(make_ids('X'))", ["X1", "X2"], hidden=True)], hints=["nonlocal n", "f\"{prefix}{n}\""]),
        task("intermediate", "Loop trap", "This loop builds three functions, but they all print the last value. Fix it with a factory `make_printer(word)` so each function remembers its own word:\n\n```\nred\ngreen\nblue\n```",
             requirements=["Use a factory function."], constraints=MOD, starter='printers = []\nfor word in ["red", "green", "blue"]:\n    def show():\n        print(word)\n    printers.append(show)\nfor p in printers:\n    p()\n',
             solution='def make_printer(word):\n    def show():\n        print(word)\n    return show\n\n\nprinters = []\nfor word in ["red", "green", "blue"]:\n    printers.append(make_printer(word))\nfor p in printers:\n    p()', out="red\ngreen\nblue",
             tests=[T("factory", "output_of(make_printer('x'))", "x", hidden=True)], hints=["Each factory call has its own word.", "printers.append(make_printer(word))"]),
        task("advanced", "Rate limiter", "Write `make_limiter(limit)` returning `allow(user)`, which returns True for each user's first limit calls and False after that. Run the requests:\n\n```\nana: allowed\nana: allowed\nbo: allowed\nana: blocked\nbo: allowed\nUsage: {'ana': 3, 'bo': 2}\n```",
             requirements=["Keep a dictionary of counts in the closure; also count blocked calls."], constraints=MOD, starter='REQUESTS = ["ana", "ana", "bo", "ana", "bo"]\n',
             solution='def make_limiter(limit):\n    counts = {}\n    def allow(user):\n        counts[user] = counts.get(user, 0) + 1\n        return counts[user] <= limit\n    allow.counts = counts\n    return allow\n\n\nREQUESTS = ["ana", "ana", "bo", "ana", "bo"]\nallow = make_limiter(2)\nfor user in REQUESTS:\n    print(f"{user}: {\'allowed\' if allow(user) else \'blocked\'}")\nprint("Usage:", allow.counts)',
             out="ana: allowed\nana: allowed\nbo: allowed\nana: blocked\nbo: allowed\nUsage: {'ana': 3, 'bo': 2}", tests=[T("limiter", "(lambda a: [a('x'), a('x'), a('y')])(make_limiter(1))", [True, False, True], hidden=True)], hints=["counts.get(user, 0) + 1", "Expose the dictionary as allow.counts for the report."]),
        task("advanced", "Undo stack", "Write `make_editor()` that returns two functions, `type_text(s)` and `undo()`, sharing one list of pieces. Both return the current text; undo on empty text returns it unchanged. Print each result in brackets:\n\n```\n[Hello]\n[Hello world]\n[Hello world!]\n[Hello world]\n[Hello]\n[]\n[]\n```",
             requirements=["Return the two functions as a pair."], constraints=MOD, starter="",
             solution='def make_editor():\n    pieces = []\n    def type_text(s):\n        pieces.append(s)\n        return "".join(pieces)\n    def undo():\n        if pieces:\n            pieces.pop()\n        return "".join(pieces)\n    return type_text, undo\n\n\ntype_text, undo = make_editor()\nfor text in [type_text("Hello"), type_text(" world"), type_text("!"), undo(), undo(), undo(), undo()]:\n    print(f"[{text}]")',
             out="[Hello]\n[Hello world]\n[Hello world!]\n[Hello world]\n[Hello]\n[]\n[]", tests=[T("separate editors", "(lambda e1, e2: (e1[0]('a'), e2[0]('b'), e1[1]()))(make_editor(), make_editor())", ["a", "b", ""], hidden=True)], hints=["Both inner functions use the same pieces list.", "return type_text, undo"]),
        task("advanced", "Unit converters", "Write `make_converter(factor, offset=0, unit=\"\")` returning a function that returns `VALUE UNIT` with value × factor + offset rounded to 1 place. Build converters from a dictionary and convert each request:\n\n```\n10 km = 6.2 miles\n100 C = 212.0 F\n3 kg = 6.6 lb\n```",
             requirements=["Store the converter functions in a dictionary."], constraints=MOD, starter='REQUESTS = [("km", 10), ("C", 100), ("kg", 3)]\n',
             solution='def make_converter(factor, offset=0, unit=""):\n    def convert(value):\n        return f"{round(value * factor + offset, 1)} {unit}"\n    return convert\n\n\nCONVERTERS = {"km": make_converter(0.621371, unit="miles"), "C": make_converter(9 / 5, 32, "F"), "kg": make_converter(2.20462, unit="lb")}\nREQUESTS = [("km", 10), ("C", 100), ("kg", 3)]\nfor unit, value in REQUESTS:\n    print(f"{value} {unit} = {CONVERTERS[unit](value)}")',
             out="10 km = 6.2 miles\n100 C = 212.0 F\n3 kg = 6.6 lb", tests=[T("converter", "make_converter(2, 1, 'x')(3)", "7 x", hidden=True)], hints=["round(value * factor + offset, 1)", "A dictionary of closures."]),
        task("debugging", "Fix: missing nonlocal", "`count` can't be changed inside `click` without nonlocal. Fix it:\n\n```\nClicks: 1\nClicks: 2\n```",
             requirements=["Keep the closure."], constraints=MOD, starter='def make_clicker():\n    count = 0\n    def click():\n        count += 1\n        return f"Clicks: {count}"\n    return click\n\n\nclick = make_clicker()\nprint(click())\nprint(click())\n',
             solution='def make_clicker():\n    count = 0\n    def click():\n        nonlocal count\n        count += 1\n        return f"Clicks: {count}"\n    return click\n\n\nclick = make_clicker()\nprint(click())\nprint(click())', out="Clicks: 1\nClicks: 2", hints=["The error is UnboundLocalError.", "nonlocal count"]),
        task("debugging", "Fix: returned the call", "The factory returns the result of calling the inner function instead of the function. Fix it:\n\n```\n25 100\n```",
             requirements=["Keep the factory."], constraints=MOD, starter='def make_square_plus(n):\n    def square_plus(x):\n        return x * x + n\n    return square_plus(0)\n\n\nplus0 = make_square_plus(0)\nplus75 = make_square_plus(75)\nprint(plus0(5), plus75(5))\n',
             solution='def make_square_plus(n):\n    def square_plus(x):\n        return x * x + n\n    return square_plus\n\n\nplus0 = make_square_plus(0)\nplus75 = make_square_plus(75)\nprint(plus0(5), plus75(5))', out="25 100", hints=["A factory returns the function itself.", "Remove the brackets."]),
        task("real-world", "Price list in currencies", "Write `make_formatter(symbol, rate)` returning a function that converts a GBP price and formats it as `SYMBOLX.XX`. Ask for a currency code (GBP, EUR or USD; others print `Unknown currency` and ask again) and print the menu in it:\n\n```\nCurrency: YEN\nUnknown currency\nCurrency: EUR\nTea: €1.74\nCake: €3.19\nSoup: €3.71\n```",
             requirements=["Rates: GBP 1, EUR 1.16, USD 1.27; keep the formatters in a dictionary."], constraints=MOD + INP, stdin="YEN\nEUR\n", starter='MENU = [("Tea", 1.5), ("Cake", 2.75), ("Soup", 3.2)]\n',
             solution='def make_formatter(symbol, rate):\n    def fmt(price):\n        return f"{symbol}{price * rate:.2f}"\n    return fmt\n\n\nMENU = [("Tea", 1.5), ("Cake", 2.75), ("Soup", 3.2)]\nFORMATTERS = {"GBP": make_formatter("£", 1), "EUR": make_formatter("€", 1.16), "USD": make_formatter("$", 1.27)}\nwhile True:\n    code = input("Currency: ").strip().upper()\n    if code in FORMATTERS:\n        break\n    print("Unknown currency")\nfor item, price in MENU:\n    print(f"{item}: {FORMATTERS[code](price)}")',
             out="Currency: YEN\nUnknown currency\nCurrency: EUR\nTea: €1.74\nCake: €3.19\nSoup: €3.71", sample_lines=2,
             tests=[T("usd", "run_program('usd\\n').split(chr(10))[1:]", ["Tea: $1.91", "Cake: $3.49", "Soup: $4.06"], hidden=True), T("factory", "make_formatter('#', 2)(1.5)", "#3.00", hidden=True)], hints=["Each formatter remembers its symbol and rate.", "Loop until the code is in the dictionary."]),
    ],
    challenge=challenge("Intermediate", "Score keeper",
        "Write `make_scorer()` returning `add(points)`, which adds points and returns the score so far and the best single score as a pair. Use nonlocal for the best:\n\n```\n(5, 5)\n(12, 7)\n(15, 7)\n```",
        requirements=["Two enclosing variables."], constraints=MOD, starter="",
        solution='def make_scorer():\n    total = 0\n    best = 0\n    def add(points):\n        nonlocal total, best\n        total += points\n        best = max(best, points)\n        return total, best\n    return add\n\n\nadd = make_scorer()\nfor p in [5, 7, 3]:\n    print(add(p))',
        out="(5, 5)\n(12, 7)\n(15, 7)", tests=[T("scorer", "(lambda a: [list(a(2)), list(a(9))])(make_scorer())", [[2, 2], [11, 9]], hidden=True)],
        hints=["nonlocal total, best", "best = max(best, points)"]),
)

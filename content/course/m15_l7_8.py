"""Module 15, lessons 7-8: Stacks and Queues."""
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD

L7 = lesson(
    title="Stacks",
    minutes=45,
    objectives=[
        "Explain the last-in, first-out (LIFO) rule.",
        "Use a Python list as a stack with append and pop.",
        "Push, pop, peek and check whether a stack is empty.",
        "Write a Stack class with a clear interface.",
        "Use stacks to undo actions, match brackets and reverse things.",
    ],
    intro=P("""
        Think of a pile of plates. You put a clean plate on top, and you take the top plate off. The last plate you added is the first one you use.

        A **stack** is a data structure that works exactly like that pile. It's simple, but it's behind undo buttons, the browser's back button, bracket checking in code editors, and Python's own function calls.
    """),
    definition=P("""
        A **stack** is a collection where items are added and removed at the same end, the **top**. This is called **LIFO**: last in, first out.

        | Operation | Meaning | Python list |
        |---|---|---|
        | push | add to the top | `stack.append(x)` |
        | pop | remove and return the top | `stack.pop()` |
        | peek | look at the top | `stack[-1]` |
        | is empty | nothing left? | `not stack` |
    """),
    why=P("""
        - **Undo and back**: the most recent action is the one you reverse first.
        - **Nesting**: brackets, HTML tags and function calls open and close in LIFO order.
        - **Fast**: push and pop at the end of a list are O(1).
    """),
    how=P("""
        1. Start with an empty list: `stack = []`.
        2. Push with `append(x)`; the end of the list is the top.
        3. Pop with `pop()`, which removes and returns the top.
        4. Check `if stack:` before popping or peeking, or you'll get an IndexError.
        5. Wrap it in a class when you want a clear, safe interface.
    """),
    syntax=dict(
        code=D('''
            stack = []
            stack.append("a")
            stack.append("b")
            stack.append("c")
            print(stack[-1])
            print(stack.pop(), stack.pop())
            print(stack, len(stack))
        '''),
        notes=[
            "An empty stack.",
            "Push a.",
            "Push b.",
            "Push c: now on top.",
            "Peek: c.",
            "Pop twice: c then b.",
            "['a'] 1: only a is left.",
        ],
    ),
    explanation=[
        dict(heading="Last in, first out", body=P("""
            Pushing 1, 2, 3 and then popping three times gives 3, 2, 1: the reverse order.

            ```
            push 1   [1]
            push 2   [1, 2]
            push 3   [1, 2, 3]
            pop      [1, 2]     → 3
            pop      [1]        → 2
            ```

            You can only reach the top item. To get to the bottom one, you pop everything above it first.
        """)),
        dict(heading="A stack with a list", body=P("""
            A Python list makes a good stack **if you use its end** as the top:

            - `append` and `pop()` at the end are O(1);
            - `insert(0, x)` and `pop(0)` at the front are O(n), because every other item has to move.

            So always push and pop at the end.
        """)),
        dict(heading="Stack operations", body=P("""
            ```
            stack.append(x)            # push
            top = stack.pop()          # pop
            top = stack[-1]            # peek (doesn't remove)
            if not stack: ...          # empty?
            len(stack)                 # size
            ```

            Popping or peeking an empty list raises IndexError, so check first.
        """)),
        dict(heading="A Stack class", body=P("""
            A class hides the list and gives the operations clear names:

            ```
            class Stack:
                def __init__(self):
                    self._items = []
                def push(self, item):
                    self._items.append(item)
                def pop(self):
                    if not self._items:
                        raise IndexError("pop from empty stack")
                    return self._items.pop()
                def peek(self):
                    return self._items[-1] if self._items else None
                def is_empty(self):
                    return not self._items
                def __len__(self):
                    return len(self._items)
            ```

            Code using it can't accidentally insert into the middle.
        """)),
        dict(heading="Uses of stacks", body=P("""
            | Problem | How a stack helps |
            |---|---|
            | Undo | push each action; undo pops the latest |
            | Back button | push each page you leave |
            | Matching brackets | push each opener; each closer must match the top |
            | Reversing | push everything, then pop everything |
            | Function calls | Python keeps a **call stack** of waiting functions |
        """)),
    ],
    examples=[
        example("Push and pop", '''
            stack = []
            for item in ["red", "green", "blue"]:
                stack.append(item)
                print("push", item, stack)
            while stack:
                print("pop", stack.pop())
        ''', "push red ['red']\npush green ['red', 'green']\npush blue ['red', 'green', 'blue']\npop blue\npop green\npop red", [
            "Empty.",
            "Three items.",
            "Push each one.",
            "Show the stack.",
            "Until it's empty...",
            "...pop: the reverse order.",
        ]),
        example("Reverse a word", '''
            def reverse(text):
                stack = list(text)
                result = ""
                while stack:
                    result += stack.pop()
                return result

            print(reverse("stack"), reverse("level"))
        ''', "kcats level", [
            "Reverse with a stack.",
            "Push every letter.",
            "Build the answer.",
            "While letters remain...",
            "...take the top one.",
            "Reversed text.",
            "level is a palindrome.",
        ]),
        example("Balanced brackets", '''
            PAIRS = {")": "(", "]": "[", "}": "{"}

            def balanced(text):
                stack = []
                for ch in text:
                    if ch in "([{":
                        stack.append(ch)
                    elif ch in PAIRS:
                        if not stack or stack.pop() != PAIRS[ch]:
                            return False
                return not stack

            for s in ["(a[b]{c})", "(]", "((x)", "f(x) + g[y]"]:
                print(s, balanced(s))
        ''', "(a[b]{c}) True\n(] False\n((x) False\nf(x) + g[y] True", [
            "Each closer and its opener.",
            "Check the brackets.",
            "Openers waiting to be closed.",
            "Each character.",
            "An opener?",
            "Push it.",
            "A closer?",
            "It must match the latest opener.",
            "Mismatch.",
            "Balanced only if nothing is left open.",
            "Four tests.",
            "Show each result.",
        ]),
        example("Undo", '''
            text = []
            history = []

            def type_word(word):
                text.append(word)
                history.append(word)

            def undo():
                if history:
                    history.pop()
                    text.pop()

            for w in ["Hello", "big", "world"]:
                type_word(w)
            undo()
            type_word("there")
            print(" ".join(text), history)
        ''', "Hello big there ['Hello', 'big', 'there']", [
            "The document.",
            "The undo stack.",
            "Typing a word...",
            "...adds it to the text...",
            "...and remembers it.",
            "Undo...",
            "...if there's anything to undo...",
            "...forgets the latest action...",
            "...and reverses it.",
            "Type three words.",
            "Each one.",
            "Undo world.",
            "Type a new word.",
            "The result.",
        ]),
        example("A Stack class", '''
            class Stack:
                def __init__(self):
                    self._items = []

                def push(self, item):
                    self._items.append(item)

                def pop(self):
                    if not self._items:
                        raise IndexError("pop from empty stack")
                    return self._items.pop()

                def peek(self):
                    return self._items[-1] if self._items else None

                def __len__(self):
                    return len(self._items)

            s = Stack()
            s.push(10)
            s.push(20)
            print(s.peek(), len(s), s.pop(), s.pop(), s.peek())
        ''', "20 2 20 10 None", [
            "A stack type.",
            "Set up...",
            "...a hidden list.",
            "Push...",
            "...on the end.",
            "Pop...",
            "...an empty stack?",
            "Say so clearly.",
            "Take the top.",
            "Peek...",
            "...or None if empty.",
            "Size...",
            "...for len().",
            "Make one.",
            "Push 10.",
            "Push 20.",
            "Peek, size, pop, pop, peek on empty.",
        ]),
    ],
    applications=[
        dict(title="Editors", body="Undo and redo are two stacks."),
        dict(title="Browsers", body="The back button pops the last page."),
        dict(title="Compilers", body="Checking brackets and evaluating expressions."),
        dict(title="Python itself", body="The call stack in every traceback."),
    ],
    comparison=dict(
        title="Stack operations and their cost",
        intro="With a Python list, using the end as the top.",
        columns=["Operation", "Code", "Cost"],
        rows=[
            ["push", "stack.append(x)", "O(1)"],
            ["pop", "stack.pop()", "O(1)"],
            ["peek", "stack[-1]", "O(1)"],
            ["is empty", "not stack", "O(1)"],
            ["push at the front (avoid)", "stack.insert(0, x)", "O(n)"],
        ],
    ),
    mistakes=[
        mistake("Popping an empty stack", '''
            top = stack.pop()      # IndexError if empty
        ''', '''
            if stack:
                top = stack.pop()
        ''', "Check before popping or peeking."),
        mistake("Using the front as the top", '''
            stack.insert(0, x)
            stack.pop(0)           # O(n) each time
        ''', '''
            stack.append(x)
            stack.pop()            # O(1)
        ''', "Push and pop at the end of the list."),
        mistake("Peeking with pop()", '''
            top = stack.pop()      # removes it!
        ''', '''
            top = stack[-1]        # just looks
        ''', "Peeking shouldn't change the stack."),
        mistake("Forgetting leftovers in bracket checks", '''
            return True            # "((" would pass
        ''', '''
            return not stack       # nothing may be left open
        ''', "Unclosed openers mean the text isn't balanced."),
    ],
    best=[
        "Use the end of a list as the top.",
        "Check for an empty stack before pop or peek.",
        "Use stack[-1] to peek without removing.",
        "Wrap the list in a class for a clear interface.",
        "Reach for a stack whenever things nest or need undoing.",
    ],
    summary=[
        "A stack is last in, first out.",
        "append pushes and pop() pops, both O(1).",
        "stack[-1] peeks; not stack checks for empty.",
        "A Stack class hides the list behind clear methods.",
        "Stacks power undo, back buttons and bracket matching.",
    ],
    quiz=[
        output('''
            s = []
            s.append(1)
            s.append(2)
            s.append(3)
            print(s.pop(), s.pop(), s)
        ''', ["3 2 [1]", "1 2 [3]", "3 2 [1, 2, 3]"], 0, "pop takes from the top: the last item pushed.",
            whys={1: "That's first in, first out.", 2: "pop removes the items."}, topic="Last in, first out"),
        output('''
            s = ["a", "b"]
            print(s[-1], len(s))
        ''', ["b 2", "b 1", "a 2"], 0, "Peeking with [-1] doesn't remove the item.",
            whys={1: "Peeking doesn't remove.", 2: "The top is the end of the list."}, topic="Stack operations"),
        output('''
            stack = list("abc")
            out = ""
            while stack:
                out += stack.pop()
            print(out)
        ''', ["cba", "abc", "c"], 0, "Popping everything reverses the order.",
            whys={1: "Popping comes from the end.", 2: "The loop pops until empty."}, topic="Uses of stacks"),
        output('''
            stack = []
            for ch in "(()":
                if ch == "(":
                    stack.append(ch)
                else:
                    stack.pop()
            print(len(stack))
        ''', ["1", "0", "3"], 0, "One opener is still waiting for its closer.",
            whys={1: "Only one closer was seen.", 2: "The closer popped one opener."}, topic="Uses of stacks"),
        choice("Which list operations make the fastest stack?", ["append and pop()", "insert(0, x) and pop(0)", "append and pop(0)", "insert(0, x) and pop()"], 0,
               "Both work at the end of the list in O(1).", whys={1: "The front is O(n).", 2: "That's a queue, and pop(0) is O(n).", 3: "insert(0, x) is O(n) and mixes ends."}, topic="A stack with a list"),
        choice("What does LIFO mean?", ["The last item added is the first removed", "The first item added is the first removed", "Items come out in sorted order", "Items can be removed from anywhere"], 0,
               "Last in, first out.", whys={1: "That's FIFO, a queue.", 2: "That's a priority queue.", 3: "A stack only allows the top."}, topic="Last in, first out"),
        error('''
            stack = [5]
            stack.pop()
            print(stack.pop())
        ''', 2, "The stack is empty by the second pop.", raises="IndexError", topic="Stack operations"),
        blanks("Complete the Stack class so the program prints `9 None`.", '''
            class Stack:
                def __init__(self):
                    self._items = []
                def push(self, x):
                    self._items.___(x)
                def peek(self):
                    return self._items[___] if self._items else None
            s = Stack()
            s.push(9)
            print(s.peek(), Stack().peek())
        ''', ["append", "-1", "insert", "0"], ["append", "-1"], "Push on the end; peek at the end.", expect="9 None", topic="A Stack class"),
        match([["push", "stack.append(x)"], ["pop", "stack.pop()"], ["peek", "stack[-1]"], ["is empty", "not stack"]],
              prompt="Match each stack operation to its list code.", topic="Stack operations"),
        arrange("Arrange the lines so the program undoes the last action and prints `['draw']`.", ["history = []", 'history.append("draw")', 'history.append("erase")', "history.pop()", "print(history)"],
                "Push two actions, pop one.", expect="['draw']", topic="Uses of stacks"),
        write("Use a stack to check `\"([])\"` and `\"([)]\"` for balanced brackets and print `True False`.", "True False", '''
            def balanced(text):
                pairs = {")": "(", "]": "["}
                stack = []
                for ch in text:
                    if ch in "([":
                        stack.append(ch)
                    elif not stack or stack.pop() != pairs[ch]:
                        return False
                return not stack

            print(balanced("([])"), balanced("([)]"))
        ''', "Push openers; each closer must match the popped opener.", topic="Uses of stacks"),
    ],
    tasks=[
        task("easy", "Push and pop", "Push the numbers 1 to 5 onto a stack, then pop and print them until it's empty:\n\n```\n5\n4\n3\n2\n1\n```",
             requirements=["Use append and pop."], constraints=MOD, starter="",
             solution="stack = []\nfor n in range(1, 6):\n    stack.append(n)\nwhile stack:\n    print(stack.pop())", out="5\n4\n3\n2\n1",
             tests=[T("pop", "_calls('pop') >= 1", True, hidden=True)], hints=["append each number.", "while stack: print(stack.pop())"]),
        task("easy", "Reverse with a stack", "Write `reverse(text)` that pushes each character onto a stack and pops them into a new string:\n\n```\nnohtyP\nracecar\n```",
             requirements=["Don't use slicing or reversed()."], constraints=MOD, starter="",
             solution='def reverse(text):\n    stack = []\n    for ch in text:\n        stack.append(ch)\n    result = ""\n    while stack:\n        result += stack.pop()\n    return result\n\n\nprint(reverse("Python"))\nprint(reverse("racecar"))', out="nohtyP\nracecar",
             tests=[T("empty", "[reverse(''), reverse('ab')]", ["", "ba"], hidden=True), T("no slice", "'[::-1]' not in _SOURCE and _calls('reversed') == 0", True, hidden=True)], hints=["Push every character.", "Pop until empty."]),
        task("easy", "Peek safely", "Write `peek(stack)` that returns the top item without removing it, or None for an empty stack:\n\n```\nc\n['a', 'b', 'c']\nNone\n```",
             requirements=["Don't call pop."], constraints=MOD, starter="",
             solution="def peek(stack):\n    return stack[-1] if stack else None\n\n\nitems = ['a', 'b', 'c']\nprint(peek(items))\nprint(items)\nprint(peek([]))", out="c\n['a', 'b', 'c']\nNone",
             tests=[T("one", "peek([0])", 0, hidden=True), T("no pop", "_calls('pop') == 0", True, hidden=True)], hints=["stack[-1] is the top.", "Check if stack is empty first."]),
        task("easy", "Browser history", "Simulate a back button: visiting a page pushes the current page onto `history`; `back()` pops the previous page. Print the current page after each step:\n\n```\nhome\nnews\nsport\nnews\nweather\nnews\nhome\n```",
             requirements=["Use a list as the stack."], constraints=MOD, starter='current = "home"\nhistory = []\n',
             solution='current = "home"\nhistory = []\n\n\ndef visit(page):\n    global current\n    history.append(current)\n    current = page\n\n\ndef back():\n    global current\n    if history:\n        current = history.pop()\n\n\nprint(current)\nfor action in ["news", "sport", "BACK", "weather", "BACK", "BACK"]:\n    if action == "BACK":\n        back()\n    else:\n        visit(action)\n    print(current)',
             out="home\nnews\nsport\nnews\nweather\nnews\nhome", tests=[T("empty back", "(history.clear(), back(), current)[2]", "home", hidden=True)], hints=["visit pushes the current page first.", "back pops the previous page into current."]),
        task("easy", "Count the depth", "Write `max_depth(text)` that uses a stack of `(` brackets to find the deepest nesting:\n\n```\n3\n0\n1\n```",
             requirements=["Push on (, pop on )."], constraints=MOD, starter="",
             solution="def max_depth(text):\n    stack = []\n    deepest = 0\n    for ch in text:\n        if ch == '(':\n            stack.append(ch)\n            deepest = max(deepest, len(stack))\n        elif ch == ')':\n            stack.pop()\n    return deepest\n\n\nprint(max_depth('(a(b(c))d)'))\nprint(max_depth('abc'))\nprint(max_depth('()()'))", out="3\n0\n1",
             tests=[T("nested", "max_depth('((()))(())')", 3, hidden=True)], hints=["After each push, compare len(stack) with the deepest so far.", "Pop on )."]),
        task("intermediate", "Balanced brackets", "Write `balanced(text)` that checks `()`, `[]` and `{}` with a stack and ignores other characters:\n\n```\n{[()]} True\n([)] False\n((a) False\nprint(x[0]) True\n```",
             requirements=["Return False as soon as a closer doesn't match."], constraints=MOD, starter='TESTS = ["{[()]}", "([)]", "((a)", "print(x[0])"]\n',
             solution='TESTS = ["{[()]}", "([)]", "((a)", "print(x[0])"]\nPAIRS = {")": "(", "]": "[", "}": "{"}\n\n\ndef balanced(text):\n    stack = []\n    for ch in text:\n        if ch in "([{":\n            stack.append(ch)\n        elif ch in PAIRS:\n            if not stack or stack.pop() != PAIRS[ch]:\n                return False\n    return not stack\n\n\nfor t in TESTS:\n    print(t, balanced(t))',
             out="{[()]} True\n([)] False\n((a) False\nprint(x[0]) True", tests=[T("edges", "[balanced(''), balanced(')'), balanced('}{')]", [True, False, False], hidden=True)], hints=["A dictionary maps each closer to its opener.", "Return not stack at the end."]),
        task("intermediate", "Stack class", "Write a `Stack` class with `push`, `pop` (raising IndexError with `empty stack` when empty), `peek` (None when empty), `is_empty` and `__len__`:\n\n```\n3 30\n30 20\n1 False\nempty stack\n```",
             requirements=["Keep the items in a list attribute."], constraints=MOD, starter="",
             solution='class Stack:\n    def __init__(self):\n        self._items = []\n\n    def push(self, item):\n        self._items.append(item)\n\n    def pop(self):\n        if not self._items:\n            raise IndexError("empty stack")\n        return self._items.pop()\n\n    def peek(self):\n        return self._items[-1] if self._items else None\n\n    def is_empty(self):\n        return not self._items\n\n    def __len__(self):\n        return len(self._items)\n\n\ns = Stack()\nfor n in [10, 20, 30]:\n    s.push(n)\nprint(len(s), s.peek())\nprint(s.pop(), s.pop())\nprint(len(s), s.is_empty())\ns.pop()\ntry:\n    s.pop()\nexcept IndexError as e:\n    print(e)',
             out="3 30\n30 20\n1 False\nempty stack", tests=[T("fresh", "[Stack().peek(), Stack().is_empty(), len(Stack())]", [None, True, 0], hidden=True), T("raises", "_raises(Stack().pop)", "IndexError", hidden=True)], hints=["self._items = [] in __init__.", "raise IndexError(\"empty stack\")"]),
        task("intermediate", "Undo and redo", "Keep two stacks. `do(action)` pushes onto undo and clears redo; `undo()` moves the latest action to redo; `redo()` moves it back. Print the done actions after each step:\n\n```\n['type']\n['type', 'bold']\n['type']\n['type', 'bold']\n['type']\n['type', 'paste']\nredo empty: True\n```",
             requirements=["A new action clears the redo stack."], constraints=MOD, starter="undo_stack = []\nredo_stack = []\n",
             solution='undo_stack = []\nredo_stack = []\n\n\ndef do(action):\n    undo_stack.append(action)\n    redo_stack.clear()\n\n\ndef undo():\n    if undo_stack:\n        redo_stack.append(undo_stack.pop())\n\n\ndef redo():\n    if redo_stack:\n        undo_stack.append(redo_stack.pop())\n\n\nfor step in ["type", "bold", "UNDO", "REDO", "UNDO", "paste"]:\n    if step == "UNDO":\n        undo()\n    elif step == "REDO":\n        redo()\n    else:\n        do(step)\n    print(undo_stack)\nprint("redo empty:", not redo_stack)',
             out="['type']\n['type', 'bold']\n['type']\n['type', 'bold']\n['type']\n['type', 'paste']\nredo empty: True", tests=[T("safe", "(undo_stack.clear(), redo_stack.clear(), undo(), redo(), undo_stack)[4]", [], hidden=True)], hints=["undo pops from undo_stack and pushes onto redo_stack.", "do clears redo_stack."]),
        task("intermediate", "Postfix calculator", "In postfix notation the operator comes after its numbers: `3 4 +` means 3 + 4. Write `evaluate(expr)` with a stack: push numbers; for an operator, pop two numbers, apply it and push the result:\n\n```\n7\n14\n2.5\n```",
             requirements=["Support + - * /."], constraints=MOD, starter="",
             solution='def evaluate(expr):\n    stack = []\n    for token in expr.split():\n        if token in "+-*/":\n            b = stack.pop()\n            a = stack.pop()\n            if token == "+":\n                stack.append(a + b)\n            elif token == "-":\n                stack.append(a - b)\n            elif token == "*":\n                stack.append(a * b)\n            else:\n                stack.append(a / b)\n        else:\n            stack.append(int(token))\n    return stack.pop()\n\n\nprint(evaluate("3 4 +"))\nprint(evaluate("5 1 2 + 4 * + 3 -"))\nprint(evaluate("10 4 /"))',
             out="7\n14\n2.5", tests=[T("minus order", "evaluate('9 2 -')", 7, hidden=True)], hints=["Pop b first, then a: a - b, a / b.", "Push the result back."]),
        task("intermediate", "Remove adjacent duplicates", "Write `squash(text)` that repeatedly removes pairs of equal neighbouring letters using a stack: if a letter equals the top, pop; otherwise push:\n\n```\nca\nabc\n(empty)\n```",
             requirements=["One pass with a stack."], constraints=MOD, starter="",
             solution='def squash(text):\n    stack = []\n    for ch in text:\n        if stack and stack[-1] == ch:\n            stack.pop()\n        else:\n            stack.append(ch)\n    return "".join(stack)\n\n\nfor word in ["abbaca", "abc", "aabb"]:\n    print(squash(word) or "(empty)")',
             out="ca\nabc\n(empty)", tests=[T("chain", "squash('abccba')", "", hidden=True)], hints=["Compare with stack[-1].", "\"\".join(stack) at the end."]),
        task("advanced", "Tag checker", "Write `check_tags(html)` that checks simple HTML tags like `<b>` and `</b>` are properly nested, using a stack of open tag names. Return `OK` or a message:\n\n```\nOK\nexpected </i> but found </b>\nunclosed <p>\nunexpected </div>\n```",
             requirements=["Find tags with a loop over text.split('<')."], constraints=MOD, starter='TESTS = ["<p><b>hi</b></p>", "<b><i>x</b></i>", "<p>text", "hello</div>"]\n',
             solution='TESTS = ["<p><b>hi</b></p>", "<b><i>x</b></i>", "<p>text", "hello</div>"]\n\n\ndef check_tags(html):\n    stack = []\n    for part in html.split("<")[1:]:\n        tag = part.split(">")[0]\n        if tag.startswith("/"):\n            name = tag[1:]\n            if not stack:\n                return f"unexpected </{name}>"\n            top = stack.pop()\n            if top != name:\n                return f"expected </{top}> but found </{name}>"\n        else:\n            stack.append(tag)\n    if stack:\n        return f"unclosed <{stack[-1]}>"\n    return "OK"\n\n\nfor t in TESTS:\n    print(check_tags(t))',
             out="OK\nexpected </i> but found </b>\nunclosed <p>\nunexpected </div>", tests=[T("more", "[check_tags(''), check_tags('<a><b></b><c></c></a>')]", ["OK", "OK"], hidden=True)], hints=["Each part after a < starts with a tag name up to >.", "Closing tags start with /."]),
        task("advanced", "Min stack", "Write a `MinStack` class whose `push`, `pop` and `get_min` are all O(1). Keep a second stack holding the minimum at each level:\n\n```\n3\n1\n1\n3\n```",
             requirements=["Don't call min() on the whole stack."], constraints=MOD, starter="",
             solution="class MinStack:\n    def __init__(self):\n        self.items = []\n        self.mins = []\n\n    def push(self, x):\n        self.items.append(x)\n        self.mins.append(x if not self.mins else min(x, self.mins[-1]))\n\n    def pop(self):\n        self.mins.pop()\n        return self.items.pop()\n\n    def get_min(self):\n        return self.mins[-1]\n\n\ns = MinStack()\ns.push(5)\ns.push(3)\nprint(s.get_min())\ns.push(7)\ns.push(1)\nprint(s.get_min())\nprint(s.pop())\nprint(s.get_min())",
             out="3\n1\n1\n3", tests=[T("dupes", "(lambda s: (s.push(2), s.push(2), s.pop(), s.get_min())[3])(MinStack())", 2, hidden=True), T("no full min", "'min(self.items)' not in _SOURCE", True, hidden=True)], hints=["mins[-1] is always the current minimum.", "Push and pop both stacks together."]),
        task("advanced", "Walk a maze with a stack", "Find a path from S to E in the grid using a stack (depth-first): push the start, then repeatedly pop a cell, skip it if seen, and push its open neighbours (up, down, left, right, in that order). Print the number of cells visited before E is reached and whether E was found:\n\n```\nFound E: True\n```",
             requirements=["Use a list as the stack; walls are #."], constraints=MOD, starter='MAZE = ["S.#", "..#", "#.E"]\n',
             solution='MAZE = ["S.#", "..#", "#.E"]\n\n\ndef find_exit(maze):\n    stack = [(0, 0)]\n    seen = set()\n    while stack:\n        r, c = stack.pop()\n        if (r, c) in seen:\n            continue\n        seen.add((r, c))\n        if maze[r][c] == "E":\n            return True\n        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:\n            nr, nc = r + dr, c + dc\n            if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]) and maze[nr][nc] != "#":\n                stack.append((nr, nc))\n    return False\n\n\nprint("Found E:", find_exit(MAZE))',
             out="Found E: True", tests=[T("blocked", "find_exit(['S#', '#E'])", False, hidden=True), T("open", "find_exit(['S..', '...', '..E'])", True, hidden=True)], hints=["Keep a set of seen cells.", "Check the neighbour is inside the grid and not a wall."]),
        task("debugging", "Fix: popping an empty stack", "The undo function crashes when there's nothing to undo. Make it print `Nothing to undo` instead:\n\n```\nUndid: save\nNothing to undo\n```",
             requirements=["Check before popping."], constraints=MOD, starter='history = ["save"]\n\n\ndef undo():\n    print("Undid:", history.pop())\n\n\nundo()\nundo()\n',
             solution='history = ["save"]\n\n\ndef undo():\n    if history:\n        print("Undid:", history.pop())\n    else:\n        print("Nothing to undo")\n\n\nundo()\nundo()', out="Undid: save\nNothing to undo", hints=["An empty list is falsy.", "if history: ... else: ..."]),
        task("debugging", "Fix: unclosed brackets pass", "The bracket checker says `((x)` is balanced because it returns True without checking for leftovers. Fix it:\n\n```\n(x) True\n((x) False\n```",
             requirements=["Keep the loop."], constraints=MOD, starter='def balanced(text):\n    stack = []\n    for ch in text:\n        if ch == "(":\n            stack.append(ch)\n        elif ch == ")":\n            if not stack:\n                return False\n            stack.pop()\n    return True\n\n\nfor t in ["(x)", "((x)"]:\n    print(t, balanced(t))\n',
             solution='def balanced(text):\n    stack = []\n    for ch in text:\n        if ch == "(":\n            stack.append(ch)\n        elif ch == ")":\n            if not stack:\n                return False\n            stack.pop()\n    return not stack\n\n\nfor t in ["(x)", "((x)"]:\n    print(t, balanced(t))', out="(x) True\n((x) False", hints=["Openers left on the stack were never closed.", "return not stack"]),
        task("real-world", "Text editor with undo", "Read commands until `quit`: `add WORD` adds a word, `undo` removes the last added word (or prints `Nothing to undo`), `show` prints the text. Use a stack:\n\n```\n> add Hello\n> add there\n> show\nHello there\n> undo\n> undo\n> undo\nNothing to undo\n> add Hi\n> show\nHi\n> quit\n```",
             requirements=["Unknown commands print `Unknown command`."], constraints=MOD + INP, stdin="add Hello\nadd there\nshow\nundo\nundo\nundo\nadd Hi\nshow\nquit\n", starter="",
             solution='words = []\nwhile True:\n    command = input("> ").strip()\n    if command == "quit":\n        break\n    if command.startswith("add "):\n        words.append(command[4:])\n    elif command == "undo":\n        if words:\n            words.pop()\n        else:\n            print("Nothing to undo")\n    elif command == "show":\n        print(" ".join(words))\n    else:\n        print("Unknown command")',
             out="> add Hello\n> add there\n> show\nHello there\n> undo\n> undo\n> undo\nNothing to undo\n> add Hi\n> show\nHi\n> quit", sample_lines=4,
             tests=[T("unknown", "run_program('jump\\nquit\\n').split(chr(10))[1]", "Unknown command", hidden=True)], hints=["command[4:] is the word after add .", "words.pop() undoes the last add."]),
    ],
    challenge=challenge("Intermediate", "Simplify a path",
        "Write `simplify(path)` that uses a stack to tidy a folder path: skip empty parts and `.`, pop for `..`, push other names:\n\n```\n/home/docs\n/\n/a/c\n```",
        requirements=["Return a path starting with /."], constraints=MOD, starter="",
        solution='def simplify(path):\n    stack = []\n    for part in path.split("/"):\n        if part in ("", "."):\n            continue\n        if part == "..":\n            if stack:\n                stack.pop()\n        else:\n            stack.append(part)\n    return "/" + "/".join(stack)\n\n\nprint(simplify("/home/./user/../docs/"))\nprint(simplify("/../"))\nprint(simplify("/a//b/../c"))',
        out="/home/docs\n/\n/a/c", tests=[T("more", "simplify('/x/y/z/../../w')", "/x/w", hidden=True)],
        hints=["split(\"/\") gives the parts.", "\"..\" pops if the stack isn't empty."]),
)


L8 = lesson(
    title="Queues",
    minutes=45,
    objectives=[
        "Explain the first-in, first-out (FIFO) rule.",
        "Use collections.deque for fast queues.",
        "Write a Queue class with enqueue and dequeue.",
        "Use heapq to build a priority queue.",
        "Choose a queue for tasks, buffers and simulations.",
    ],
    intro=P("""
        A queue at a shop is fair: the first person to arrive is the first to be served. New people join at the back.

        A **queue** data structure works the same way. Print jobs, messages, customer support tickets and requests to a web server all wait in queues. Python gives you `collections.deque` for fast queues and `heapq` for queues where some items jump ahead.
    """),
    definition=P("""
        A **queue** adds items at the **back** and removes them from the **front**. This is **FIFO**: first in, first out.

        | Operation | Meaning | deque |
        |---|---|---|
        | enqueue | join the back | `q.append(x)` |
        | dequeue | leave the front | `q.popleft()` |
        | front | look at the next item | `q[0]` |
        | is empty | nobody waiting? | `not q` |
    """),
    why=P("""
        - **Fairness**: tasks are handled in the order they arrive.
        - **Buffers**: a fast producer and a slow consumer can work at different speeds.
        - **Searching**: breadth-first search explores a graph level by level with a queue.
    """),
    how=P("""
        1. `from collections import deque` and make `q = deque()`.
        2. Enqueue with `q.append(x)`.
        3. Dequeue with `q.popleft()`: O(1), unlike `list.pop(0)`, which is O(n).
        4. Check `if q:` before dequeuing.
        5. For "most urgent first", use `heapq.heappush` and `heapq.heappop`.
    """),
    syntax=dict(
        code=D('''
            from collections import deque

            q = deque()
            q.append("Ana")
            q.append("Bo")
            q.append("Cy")
            print(q.popleft(), q[0], len(q))
        '''),
        notes=[
            "A fast double-ended queue.",
            "An empty queue.",
            "Ana joins.",
            "Bo joins behind.",
            "Cy joins at the back.",
            "Ana Bo 2: Ana is served first; Bo is next.",
        ],
    ),
    explanation=[
        dict(heading="First in, first out", body=P("""
            Enqueuing 1, 2, 3 and then dequeuing three times gives 1, 2, 3: the **same** order.

            ```
            enqueue 1   [1]
            enqueue 2   [1, 2]
            enqueue 3   [1, 2, 3]
            dequeue     [2, 3]     → 1
            dequeue     [3]        → 2
            ```

            Compare a stack, which would give 3 first.
        """)),
        dict(heading="collections.deque", body=P("""
            A list is a poor queue: `pop(0)` moves every other item along, so it's O(n). A **deque** ("deck", double-ended queue) is O(1) at both ends:

            ```
            from collections import deque
            q = deque([1, 2, 3])
            q.append(4)          # back
            q.popleft()          # front: 1
            q.appendleft(0)      # front
            q.pop()              # back: 4
            ```

            `deque(maxlen=3)` keeps only the newest 3 items, which is handy for "the last few" readings.
        """)),
        dict(heading="A Queue class", body=P("""
            ```
            class Queue:
                def __init__(self):
                    self._items = deque()
                def enqueue(self, item):
                    self._items.append(item)
                def dequeue(self):
                    if not self._items:
                        raise IndexError("dequeue from empty queue")
                    return self._items.popleft()
                def __len__(self):
                    return len(self._items)
            ```

            The class only allows queue operations, so nobody can jump the line.
        """)),
        dict(heading="Priority queues with heapq", body=P("""
            Sometimes the most **urgent** item should go first. A **priority queue** always gives back the smallest item. `heapq` keeps a list arranged as a **heap**:

            ```
            import heapq
            tasks = []
            heapq.heappush(tasks, (2, "email"))
            heapq.heappush(tasks, (1, "fire!"))
            heapq.heappop(tasks)     # (1, 'fire!')
            ```

            Push and pop are O(log n). Use `(priority, item)` tuples; a lower number means more urgent.
        """)),
        dict(heading="Uses of queues", body=P("""
            | Use | Queue type |
            |---|---|
            | Print jobs, support tickets | FIFO queue |
            | Breadth-first search | FIFO queue |
            | Last N readings | `deque(maxlen=N)` |
            | Hospital triage, task schedulers | priority queue |
            | Round-robin turns | dequeue, then enqueue again |
        """)),
    ],
    examples=[
        example("A deque as a queue", '''
            from collections import deque

            q = deque()
            for person in ["Ana", "Bo", "Cy"]:
                q.append(person)
                print("joined:", person, list(q))
            while q:
                print("served:", q.popleft())
        ''', "joined: Ana ['Ana']\njoined: Bo ['Ana', 'Bo']\njoined: Cy ['Ana', 'Bo', 'Cy']\nserved: Ana\nserved: Bo\nserved: Cy", [
            "Import it.",
            "Empty queue.",
            "Three people.",
            "Join the back.",
            "Show the queue.",
            "Until empty...",
            "...serve from the front: same order.",
        ]),
        example("Stack versus queue", '''
            from collections import deque

            stack = [1, 2, 3]
            queue = deque([1, 2, 3])
            print(stack.pop(), stack.pop())
            print(queue.popleft(), queue.popleft())
        ''', "3 2\n1 2", [
            "Import it.",
            "A stack.",
            "A queue with the same items.",
            "Stack: newest first.",
            "Queue: oldest first.",
        ]),
        example("Last three readings", '''
            from collections import deque

            recent = deque(maxlen=3)
            for temp in [18, 19, 21, 24, 22]:
                recent.append(temp)
                print(list(recent), round(sum(recent) / len(recent), 1))
        ''', "[18] 18.0\n[18, 19] 18.5\n[18, 19, 21] 19.3\n[19, 21, 24] 21.3\n[21, 24, 22] 22.3", [
            "Import it.",
            "Keep at most three.",
            "Five readings.",
            "The oldest drops out automatically.",
            "A moving average.",
        ]),
        example("Priority queue", '''
            import heapq

            jobs = []
            heapq.heappush(jobs, (3, "tidy desk"))
            heapq.heappush(jobs, (1, "fix server"))
            heapq.heappush(jobs, (2, "reply to boss"))
            while jobs:
                priority, job = heapq.heappop(jobs)
                print(priority, job)
        ''', "1 fix server\n2 reply to boss\n3 tidy desk", [
            "Import it.",
            "A heap is just a list.",
            "Low priority.",
            "Most urgent.",
            "Medium.",
            "Until empty...",
            "...take the smallest priority...",
            "...first.",
        ]),
        example("Round robin", '''
            from collections import deque

            players = deque(["Ana", "Bo", "Cy"])
            for turn in range(5):
                player = players.popleft()
                print(f"turn {turn + 1}: {player}")
                players.append(player)
        ''', "turn 1: Ana\nturn 2: Bo\nturn 3: Cy\nturn 4: Ana\nturn 5: Bo", [
            "Import it.",
            "Players in order.",
            "Five turns.",
            "The front player goes...",
            "...takes a turn...",
            "...and rejoins the back.",
        ]),
    ],
    applications=[
        dict(title="Printers and servers", body="Jobs and requests are handled in arrival order."),
        dict(title="Games", body="Turn order with a round-robin queue."),
        dict(title="Schedulers", body="Priority queues run the most urgent task first."),
        dict(title="Search", body="Breadth-first search uses a queue to explore level by level."),
    ],
    comparison=dict(
        title="Stack, queue and priority queue",
        intro="Which item comes out next.",
        columns=["Structure", "Removes", "Python", "Cost"],
        rows=[
            ["Stack", "the newest", "list append / pop()", "O(1)"],
            ["Queue", "the oldest", "deque append / popleft()", "O(1)"],
            ["Priority queue", "the smallest", "heapq heappush / heappop", "O(log n)"],
            ["List as queue (avoid)", "the oldest", "list append / pop(0)", "O(n)"],
        ],
    ),
    mistakes=[
        mistake("Using list.pop(0) for a queue", '''
            q = [1, 2, 3]
            q.pop(0)              # O(n): shifts everything
        ''', '''
            q = deque([1, 2, 3])
            q.popleft()           # O(1)
        ''', "Use a deque for queues."),
        mistake("Dequeuing an empty queue", '''
            q.popleft()           # IndexError if empty
        ''', '''
            if q:
                q.popleft()
        ''', "Check first."),
        mistake("Popping the wrong end", '''
            q.append(x)
            q.pop()               # that's a stack!
        ''', '''
            q.append(x)
            q.popleft()
        ''', "Join the back, leave from the front."),
        mistake("Expecting heapq's list to be sorted", '''
            heapq.heappush(h, 5); heapq.heappush(h, 1); heapq.heappush(h, 3)
            print(h)              # not necessarily sorted
        ''', '''
            while h:
                print(heapq.heappop(h))   # comes out in order
        ''', "Only h[0] is guaranteed to be the smallest."),
    ],
    best=[
        "Use collections.deque for FIFO queues.",
        "Enqueue with append, dequeue with popleft.",
        "Use deque(maxlen=N) to keep the latest N items.",
        "Use heapq with (priority, item) tuples for priority queues.",
        "Check the queue isn't empty before dequeuing.",
    ],
    summary=[
        "A queue is first in, first out.",
        "deque gives O(1) append and popleft.",
        "A Queue class allows only queue operations.",
        "heapq gives the smallest item first in O(log n).",
        "Queues handle tasks, buffers, turns and searches.",
    ],
    quiz=[
        output('''
            from collections import deque
            q = deque([1, 2])
            q.append(3)
            print(q.popleft(), q.popleft(), list(q))
        ''', ["1 2 [3]", "3 2 [1]", "1 2 [1, 2, 3]"], 0, "A queue serves the oldest item first.",
            whys={1: "That's a stack.", 2: "popleft removes items."}, topic="First in, first out"),
        output('''
            from collections import deque
            d = deque(maxlen=2)
            for x in [5, 6, 7]:
                d.append(x)
            print(list(d))
        ''', ["[6, 7]", "[5, 6]", "[5, 6, 7]"], 0, "With maxlen=2 the oldest item drops out.",
            whys={1: "The newest items are kept.", 2: "Only two fit."}, topic="collections.deque"),
        output('''
            import heapq
            h = []
            for x in [4, 1, 3]:
                heapq.heappush(h, x)
            print(heapq.heappop(h), heapq.heappop(h))
        ''', ["1 3", "4 1", "1 4"], 0, "heappop always gives the smallest item left.",
            whys={1: "It's not insertion order.", 2: "3 is smaller than 4."}, topic="Priority queues with heapq"),
        output('''
            from collections import deque
            q = deque(["a", "b", "c"])
            q.append(q.popleft())
            print("".join(q))
        ''', ["bca", "cab", "abc"], 0, "The front item moved to the back: round robin.",
            whys={1: "Only one item moved, from the front.", 2: "a moved to the back."}, topic="Uses of queues"),
        choice("Why is `deque.popleft()` better than `list.pop(0)` for a queue?", ["It's O(1); pop(0) is O(n)", "It sorts the items", "It never raises an error", "It uses less memory for small lists"], 0,
               "pop(0) shifts every other item along.", whys={1: "Neither sorts.", 2: "Both raise IndexError when empty.", 3: "Speed is the point."}, topic="collections.deque"),
        choice("Which structure gives back the most urgent task first?", ["A priority queue", "A stack", "A FIFO queue", "A set"], 0,
               "It always returns the item with the smallest priority number.", whys={1: "A stack gives the newest.", 2: "A queue gives the oldest.", 3: "Sets have no order."}, topic="Priority queues with heapq"),
        error('''
            from collections import deque
            q = deque()
            q.append(1)
            q.popleft()
            q.popleft()
        ''', 4, "The queue is empty by the second popleft.", raises="IndexError", topic="A Queue class"),
        blanks("Complete the code so it serves customers in arrival order and prints `Ana Bo`.", '''
            from collections import ___
            q = deque()
            q.append("Ana")
            q.append("Bo")
            print(q.popleft(), q.___())
        ''', ["deque", "popleft", "Queue", "pop"], ["deque", "popleft"], "deque with popleft serves from the front.", expect="Ana Bo", topic="collections.deque"),
        match([["q.append(x)", "Join the back"], ["q.popleft()", "Leave from the front"], ["q[0]", "Look at the next item"], ["heapq.heappop(h)", "Take the smallest item"]],
              prompt="Match each operation to its meaning.", topic="collections.deque"),
        arrange("Arrange the lines so the program processes the most urgent job and prints `(1, 'fire')`.", ["import heapq", "jobs = []", 'heapq.heappush(jobs, (5, "email"))', 'heapq.heappush(jobs, (1, "fire"))', "print(heapq.heappop(jobs))"],
                "Import, empty heap, push two, pop the smallest.", expect="(1, 'fire')", topic="Priority queues with heapq"),
        write("Use a deque to give 4 turns to `[\"Ana\", \"Bo\", \"Cy\"]` in round-robin order and print the players as a list: `['Ana', 'Bo', 'Cy', 'Ana']`.", "['Ana', 'Bo', 'Cy', 'Ana']", '''
            from collections import deque

            players = deque(["Ana", "Bo", "Cy"])
            turns = []
            for _ in range(4):
                p = players.popleft()
                turns.append(p)
                players.append(p)
            print(turns)
        ''', "popleft, then append the same player.", topic="Uses of queues"),
    ],
    tasks=[
        task("easy", "Serve the queue", "Put the customers in a deque and serve them in order, printing each:\n\n```\nServing Ana\nServing Bo\nServing Cy\nQueue empty\n```",
             requirements=["Use popleft."], constraints=MOD, starter='from collections import deque\n\nCUSTOMERS = ["Ana", "Bo", "Cy"]\n',
             solution='from collections import deque\n\nCUSTOMERS = ["Ana", "Bo", "Cy"]\nq = deque(CUSTOMERS)\nwhile q:\n    print("Serving", q.popleft())\nprint("Queue empty")', out="Serving Ana\nServing Bo\nServing Cy\nQueue empty",
             tests=[T("popleft", "_calls('popleft') >= 1", True, hidden=True)], hints=["q = deque(CUSTOMERS)", "while q: q.popleft()"]),
        task("easy", "Join and leave", "Process the events: a name joins the queue, `NEXT` serves the front person (or prints `nobody waiting`). Print what happens:\n\n```\nAna joins\nBo joins\nserved Ana\nCy joins\nserved Bo\nserved Cy\nnobody waiting\n```",
             requirements=["Use a deque."], constraints=MOD, starter='from collections import deque\n\nEVENTS = ["Ana", "Bo", "NEXT", "Cy", "NEXT", "NEXT", "NEXT"]\n',
             solution='from collections import deque\n\nEVENTS = ["Ana", "Bo", "NEXT", "Cy", "NEXT", "NEXT", "NEXT"]\nq = deque()\nfor event in EVENTS:\n    if event == "NEXT":\n        print(f"served {q.popleft()}" if q else "nobody waiting")\n    else:\n        q.append(event)\n        print(f"{event} joins")',
             out="Ana joins\nBo joins\nserved Ana\nCy joins\nserved Bo\nserved Cy\nnobody waiting", tests=[T("deque", "_calls('deque') >= 1", True, hidden=True)], hints=["NEXT means popleft.", "Check q isn't empty first."]),
        task("easy", "Recent messages", "Keep only the last 3 messages with `deque(maxlen=3)` and print them after all have arrived:\n\n```\n['see you', 'at 6', 'bring snacks']\n```",
             requirements=["Use maxlen."], constraints=MOD, starter='from collections import deque\n\nMESSAGES = ["hi", "how are you", "see you", "at 6", "bring snacks"]\n',
             solution='from collections import deque\n\nMESSAGES = ["hi", "how are you", "see you", "at 6", "bring snacks"]\nrecent = deque(maxlen=3)\nfor m in MESSAGES:\n    recent.append(m)\nprint(list(recent))', out="['see you', 'at 6', 'bring snacks']",
             tests=[T("maxlen", "'maxlen' in _SOURCE", True, hidden=True)], hints=["deque(maxlen=3)", "Old items drop out by themselves."]),
        task("easy", "Priority jobs", "Push the jobs onto a heap with heapq and process them most urgent first (lowest number):\n\n```\n1: server down\n2: customer call\n4: update docs\n5: order snacks\n```",
             requirements=["Use heappush and heappop."], constraints=MOD, starter='import heapq\n\nJOBS = [(4, "update docs"), (1, "server down"), (5, "order snacks"), (2, "customer call")]\n',
             solution='import heapq\n\nJOBS = [(4, "update docs"), (1, "server down"), (5, "order snacks"), (2, "customer call")]\nheap = []\nfor job in JOBS:\n    heapq.heappush(heap, job)\nwhile heap:\n    priority, name = heapq.heappop(heap)\n    print(f"{priority}: {name}")',
             out="1: server down\n2: customer call\n4: update docs\n5: order snacks", tests=[T("heap", "_calls('heappop') >= 1 and _calls('sorted') == 0", True, hidden=True)], hints=["heapq.heappush(heap, job)", "heappop gives the smallest tuple."]),
        task("easy", "Round robin", "Give 7 turns to the players in round-robin order using a deque:\n\n```\nAna Bo Cy Dee Ana Bo Cy\n```",
             requirements=["popleft, then append."], constraints=MOD, starter='from collections import deque\n\nPLAYERS = ["Ana", "Bo", "Cy", "Dee"]\n',
             solution='from collections import deque\n\nPLAYERS = ["Ana", "Bo", "Cy", "Dee"]\nq = deque(PLAYERS)\nturns = []\nfor _ in range(7):\n    player = q.popleft()\n    turns.append(player)\n    q.append(player)\nprint(" ".join(turns))', out="Ana Bo Cy Dee Ana Bo Cy",
             tests=[T("popleft", "_calls('popleft') >= 1", True, hidden=True)], hints=["The player who just played goes to the back.", "Collect the names, then join them."]),
        task("intermediate", "Queue class", "Write a `Queue` class backed by a deque with `enqueue`, `dequeue` (raising IndexError `empty queue`), `front` (None when empty), `is_empty` and `__len__`:\n\n```\n3 a\na b\n1 c\nempty queue\n```",
             requirements=["Use a deque attribute."], constraints=MOD, starter="from collections import deque\n",
             solution='from collections import deque\n\n\nclass Queue:\n    def __init__(self):\n        self._items = deque()\n\n    def enqueue(self, item):\n        self._items.append(item)\n\n    def dequeue(self):\n        if not self._items:\n            raise IndexError("empty queue")\n        return self._items.popleft()\n\n    def front(self):\n        return self._items[0] if self._items else None\n\n    def is_empty(self):\n        return not self._items\n\n    def __len__(self):\n        return len(self._items)\n\n\nq = Queue()\nfor x in "abc":\n    q.enqueue(x)\nprint(len(q), q.front())\nprint(q.dequeue(), q.dequeue())\nprint(len(q), q.front())\nq.dequeue()\ntry:\n    q.dequeue()\nexcept IndexError as e:\n    print(e)',
             out="3 a\na b\n1 c\nempty queue", tests=[T("fresh", "[Queue().front(), Queue().is_empty(), len(Queue())]", [None, True, 0], hidden=True), T("raises", "_raises(Queue().dequeue)", "IndexError", hidden=True)], hints=["self._items = deque()", "dequeue uses popleft."]),
        task("intermediate", "Moving average", "Write `moving_averages(readings, size)` that returns the average of the last `size` readings after each reading (rounded to 1 decimal), using deque(maxlen=size):\n\n```\n[10.0, 15.0, 20.0, 30.0, 40.0]\n```",
             requirements=["Use a deque."], constraints=MOD, starter="from collections import deque\n",
             solution="from collections import deque\n\n\ndef moving_averages(readings, size):\n    window = deque(maxlen=size)\n    result = []\n    for r in readings:\n        window.append(r)\n        result.append(round(sum(window) / len(window), 1))\n    return result\n\n\nprint(moving_averages([10, 20, 30, 40, 50], 3))",
             out="[10.0, 15.0, 20.0, 30.0, 40.0]", tests=[T("size 1", "moving_averages([3, 5], 1)", [3.0, 5.0], hidden=True)], hints=["The window keeps only the last size readings.", "Average the window after each append."]),
        task("intermediate", "Hot potato", "Players stand in a circle. Each round the potato is passed `passes` times (front to back), then the player holding it is out. Write `hot_potato(names, passes)` returning the winner, printing who is out:\n\n```\nout: Cy\nout: Bo\nout: Dee\nwinner: Ana\n```",
             requirements=["Use a deque."], constraints=MOD, starter="from collections import deque\n",
             solution='from collections import deque\n\n\ndef hot_potato(names, passes):\n    q = deque(names)\n    while len(q) > 1:\n        for _ in range(passes):\n            q.append(q.popleft())\n        print("out:", q.popleft())\n    return q[0]\n\n\nprint("winner:", hot_potato(["Ana", "Bo", "Cy", "Dee"], 2))',
             out="out: Cy\nout: Bo\nout: Dee\nwinner: Ana", tests=[T("one", "hot_potato(['Solo'], 3)", "Solo", hidden=True)], hints=["Passing moves the front player to the back.", "Then popleft removes the holder."]),
        task("intermediate", "Ticket system", "Support tickets have a priority (1 = urgent). Ties are served in arrival order, so push `(priority, number, text)` with an increasing number. Print the serving order:\n\n```\n#2 (1) site down\n#4 (1) payment failing\n#1 (2) password reset\n#3 (3) typo on page\n```",
             requirements=["Use heapq."], constraints=MOD, starter='import heapq\n\nTICKETS = [(2, "password reset"), (1, "site down"), (3, "typo on page"), (1, "payment failing")]\n',
             solution='import heapq\n\nTICKETS = [(2, "password reset"), (1, "site down"), (3, "typo on page"), (1, "payment failing")]\nheap = []\nfor number, (priority, text) in enumerate(TICKETS, start=1):\n    heapq.heappush(heap, (priority, number, text))\nwhile heap:\n    priority, number, text = heapq.heappop(heap)\n    print(f"#{number} ({priority}) {text}")',
             out="#2 (1) site down\n#4 (1) payment failing\n#1 (2) password reset\n#3 (3) typo on page", tests=[T("heap", "_calls('heappush') >= 1", True, hidden=True)], hints=["enumerate(TICKETS, start=1) gives the arrival numbers.", "Tuples compare item by item."]),
        task("intermediate", "Two-stack queue", "Build a queue from two stacks (lists): `enqueue` pushes onto `inbox`; `dequeue` pops from `outbox`, first moving everything from inbox to outbox when outbox is empty. Each item moves at most twice, so it's O(1) on average:\n\n```\n1 2\n3 4\n```",
             requirements=["Only append and pop() on the lists."], constraints=MOD, starter="",
             solution="class TwoStackQueue:\n    def __init__(self):\n        self.inbox = []\n        self.outbox = []\n\n    def enqueue(self, x):\n        self.inbox.append(x)\n\n    def dequeue(self):\n        if not self.outbox:\n            while self.inbox:\n                self.outbox.append(self.inbox.pop())\n        return self.outbox.pop()\n\n\nq = TwoStackQueue()\nq.enqueue(1)\nq.enqueue(2)\nq.enqueue(3)\nprint(q.dequeue(), q.dequeue())\nq.enqueue(4)\nprint(q.dequeue(), q.dequeue())",
             out="1 2\n3 4", tests=[T("order", "(lambda q: ([q.enqueue(x) for x in 'abc'], [q.dequeue() for _ in range(3)])[1])(TwoStackQueue())", ["a", "b", "c"], hidden=True), T("no pop0", "'pop(0)' not in _SOURCE and 'import' not in _SOURCE", True, hidden=True)], hints=["Moving inbox to outbox reverses the order.", "Only refill outbox when it's empty."]),
        task("advanced", "Checkout simulation", "Customers arrive at given minutes and each needs some minutes at the single till. Simulate minute by minute with a deque and print when each customer starts and finishes:\n\n```\nAna: starts 0, done 3\nBo: starts 3, done 5\nCy: starts 5, done 6\nDee: starts 8, done 12\n```",
             requirements=["Customers are served in arrival order."], constraints=MOD, starter='from collections import deque\n\n# (name, arrives at minute, minutes needed)\nCUSTOMERS = [("Ana", 0, 3), ("Bo", 1, 2), ("Cy", 2, 1), ("Dee", 8, 4)]\n',
             solution='from collections import deque\n\n# (name, arrives at minute, minutes needed)\nCUSTOMERS = [("Ana", 0, 3), ("Bo", 1, 2), ("Cy", 2, 1), ("Dee", 8, 4)]\n\n\ndef simulate(customers):\n    q = deque(customers)\n    clock = 0\n    log = []\n    while q:\n        name, arrives, needs = q.popleft()\n        start = max(clock, arrives)\n        clock = start + needs\n        log.append((name, start, clock))\n    return log\n\n\nfor name, start, done in simulate(CUSTOMERS):\n    print(f"{name}: starts {start}, done {done}")',
             out="Ana: starts 0, done 3\nBo: starts 3, done 5\nCy: starts 5, done 6\nDee: starts 8, done 12", tests=[T("gap", "[list(x) for x in simulate([('A', 5, 1)])]", [["A", 5, 6]], hidden=True)], hints=["A customer starts at the later of: the till being free, or arriving.", "The till is free again at start + needs."]),
        task("advanced", "Merge sorted lists", "Use heapq to merge several sorted lists into one sorted list: push the first item of each list as `(value, list_index, item_index)`, pop the smallest, then push the next item from the same list:\n\n```\n[1, 2, 3, 4, 5, 6, 7, 8, 9]\n```",
             requirements=["Don't call sorted()."], constraints=MOD, starter="import heapq\n\nLISTS = [[1, 4, 7], [2, 5, 8], [3, 6, 9]]\n",
             solution="import heapq\n\nLISTS = [[1, 4, 7], [2, 5, 8], [3, 6, 9]]\n\n\ndef merge_lists(lists):\n    heap = []\n    for i, lst in enumerate(lists):\n        if lst:\n            heapq.heappush(heap, (lst[0], i, 0))\n    result = []\n    while heap:\n        value, i, j = heapq.heappop(heap)\n        result.append(value)\n        if j + 1 < len(lists[i]):\n            heapq.heappush(heap, (lists[i][j + 1], i, j + 1))\n    return result\n\n\nprint(merge_lists(LISTS))",
             out="[1, 2, 3, 4, 5, 6, 7, 8, 9]", tests=[T("uneven", "merge_lists([[5], [], [1, 2, 10]])", [1, 2, 5, 10], hidden=True), T("no sort", "_calls('sorted') == 0 and '.sort(' not in _SOURCE", True, hidden=True)], hints=["The heap holds one item from each list.", "After popping from list i, push its next item."]),
        task("advanced", "Fewest moves on a grid", "Use a queue (breadth-first) to find the fewest steps from S to E, moving up, down, left or right and avoiding `#`. Store `(row, col, steps)` in the queue:\n\n```\nFewest steps: 5\n```",
             requirements=["Return -1 if E can't be reached."], constraints=MOD, starter='from collections import deque\n\nGRID = ["S..#", ".#..", "...#", "#.E."]\n',
             solution='from collections import deque\n\nGRID = ["S..#", ".#..", "...#", "#.E."]\n\n\ndef fewest_steps(grid):\n    q = deque([(0, 0, 0)])\n    seen = {(0, 0)}\n    while q:\n        r, c, steps = q.popleft()\n        if grid[r][c] == "E":\n            return steps\n        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:\n            nr, nc = r + dr, c + dc\n            if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] != "#" and (nr, nc) not in seen:\n                seen.add((nr, nc))\n                q.append((nr, nc, steps + 1))\n    return -1\n\n\nprint("Fewest steps:", fewest_steps(GRID))',
             out="Fewest steps: 5", tests=[T("blocked", "fewest_steps(['S#', '#E'])", -1, hidden=True), T("line", "fewest_steps(['S..E'])", 3, hidden=True)], hints=["Mark cells as seen when you add them to the queue.", "The first time you reach E is the shortest."]),
        task("debugging", "Fix: served in the wrong order", "The queue serves the newest customer first because it pops from the wrong end. Fix it:\n\n```\nAna\nBo\nCy\n```",
             requirements=["Keep the deque."], constraints=MOD, starter='from collections import deque\n\nq = deque(["Ana", "Bo", "Cy"])\nwhile q:\n    print(q.pop())\n',
             solution='from collections import deque\n\nq = deque(["Ana", "Bo", "Cy"])\nwhile q:\n    print(q.popleft())', out="Ana\nBo\nCy", hints=["pop() takes from the back.", "popleft() takes from the front."]),
        task("debugging", "Fix: slow list queue", "This queue uses `list.pop(0)`, which is O(n). Rewrite it with a deque (same output):\n\n```\njob1\njob2\njob3\n```",
             requirements=["No pop(0)."], constraints=MOD, starter='jobs = ["job1", "job2", "job3"]\nwhile jobs:\n    print(jobs.pop(0))\n',
             solution='from collections import deque\n\njobs = deque(["job1", "job2", "job3"])\nwhile jobs:\n    print(jobs.popleft())', out="job1\njob2\njob3",
             tests=[T("deque", "'pop(0)' not in _SOURCE and _calls('popleft') >= 1", True, hidden=True)], hints=["from collections import deque", "popleft() instead of pop(0)."]),
        task("real-world", "Print queue", "Read commands until `quit`: `print NAME PAGES` adds a job, `run` prints the next job (or `No jobs`), `status` shows the number of jobs and pages waiting:\n\n```\n> print report 12\n> print photo 1\n> status\n2 jobs, 13 pages\n> run\nPrinting report (12 pages)\n> run\nPrinting photo (1 pages)\n> run\nNo jobs\n> quit\n```",
             requirements=["Use a deque; bad commands print `Unknown command`."], constraints=MOD + INP, stdin="print report 12\nprint photo 1\nstatus\nrun\nrun\nrun\nquit\n", starter="from collections import deque\n",
             solution='from collections import deque\n\njobs = deque()\nwhile True:\n    parts = input("> ").split()\n    if parts == ["quit"]:\n        break\n    if len(parts) == 3 and parts[0] == "print" and parts[2].isdigit():\n        jobs.append((parts[1], int(parts[2])))\n    elif parts == ["run"]:\n        if jobs:\n            name, pages = jobs.popleft()\n            print(f"Printing {name} ({pages} pages)")\n        else:\n            print("No jobs")\n    elif parts == ["status"]:\n        print(f"{len(jobs)} jobs, {sum(p for _, p in jobs)} pages")\n    else:\n        print("Unknown command")',
             out="> print report 12\n> print photo 1\n> status\n2 jobs, 13 pages\n> run\nPrinting report (12 pages)\n> run\nPrinting photo (1 pages)\n> run\nNo jobs\n> quit", sample_lines=4,
             tests=[T("bad", "run_program('print x\\nquit\\n').split(chr(10))[1]", "Unknown command", hidden=True), T("empty status", "run_program('status\\nquit\\n').split(chr(10))[1]", "0 jobs, 0 pages", hidden=True)], hints=["Split each command into words.", "popleft gives the oldest job."]),
    ],
    challenge=challenge("Intermediate", "Recent call counter",
        "Write `RecentCounter` with `ping(t)` that records a request at time t (in increasing order) and returns how many requests happened in the last 3000 ms, including t. Use a deque and drop old times from the front:\n\n```\n[1, 2, 3, 3]\n```",
        requirements=["Drop times older than t - 3000."], constraints=MOD, starter="from collections import deque\n",
        solution="from collections import deque\n\n\nclass RecentCounter:\n    def __init__(self):\n        self.times = deque()\n\n    def ping(self, t):\n        self.times.append(t)\n        while self.times[0] < t - 3000:\n            self.times.popleft()\n        return len(self.times)\n\n\nc = RecentCounter()\nprint([c.ping(t) for t in [1, 100, 3001, 3002]])",
        out="[1, 2, 3, 3]", tests=[T("gap", "(lambda c: [c.ping(t) for t in [0, 5000, 5001]])(RecentCounter())", [1, 1, 2], hidden=True)],
        hints=["Append t, then popleft while the front is too old.", "The answer is the deque's length."]),
)

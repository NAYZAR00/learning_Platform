"""Module 15, lessons 9-10: Linked lists and Trees."""
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD

NODE = "class Node:\n    def __init__(self, value, next=None):\n        self.value = value\n        self.next = next\n"
TNODE = "class TreeNode:\n    def __init__(self, value, left=None, right=None):\n        self.value = value\n        self.left = left\n        self.right = right\n"

import textwrap
NODE_B = textwrap.indent(NODE, " " * 12)
TNODE_B = textwrap.indent(TNODE, " " * 12)

L9 = lesson(
    title="Linked lists",
    minutes=50,
    objectives=[
        "Describe nodes and the links between them.",
        "Build a singly linked list from Node objects.",
        "Traverse a linked list to print, count and search it.",
        "Insert and remove nodes at the front and in the middle.",
        "Compare linked lists with Python lists.",
    ],
    intro=P("""
        A Python list keeps its items side by side in memory, like seats in a row. A **linked list** is more like a treasure hunt: each clue tells you where the next one is.

        Linked lists are rarely the best choice in everyday Python, but they're the foundation of many other structures (queues, trees, graphs), and building one teaches you to think in **references**: variables that point at objects.
    """),
    definition=P("""
        A **linked list** is a chain of **nodes**. Each node holds a value and a reference to the next node; the last node's `next` is `None`. The list is reached through its first node, the **head**:

        ```
        class Node:
            def __init__(self, value, next=None):
                self.value = value
                self.next = next

        head = Node(1, Node(2, Node(3)))     # 1 -> 2 -> 3 -> None
        ```
    """),
    why=P("""
        - **Cheap inserts at the front**: O(1), with no items to shift.
        - **Building block**: deques, trees and graphs all use nodes and links.
        - **Thinking in references**: essential for understanding how Python objects work.
    """),
    how=P("""
        1. Write a `Node` class with `value` and `next`.
        2. Keep a variable `head` pointing at the first node.
        3. To visit every node, start at head and follow `next` until it's None.
        4. To insert at the front, make a new node whose next is the old head.
        5. To remove a node, make the node before it skip over it.
    """),
    syntax=dict(
        code=D('''
            class Node:
                def __init__(self, value, next=None):
                    self.value = value
                    self.next = next

            head = Node("a", Node("b", Node("c")))
            current = head
            while current is not None:
                print(current.value)
                current = current.next
        '''),
        notes=[
            "A node...",
            "...made with a value and an optional next node.",
            "Its data.",
            "The link to the next node (None at the end).",
            "Three linked nodes: a -> b -> c.",
            "Start at the head.",
            "Until we fall off the end...",
            "...use this node's value...",
            "...and move along the link.",
        ],
    ),
    explanation=[
        dict(heading="Nodes and links", body=P("""
            ```
            head
             |
            [ 1 | -]--> [ 2 | -]--> [ 3 | None]
            ```

            Each box is a `Node`: a value and a `next` reference. Nodes can live anywhere in memory; the links hold them together. Lose the reference to the head and you lose the whole list.
        """)),
        dict(heading="Building a linked list", body=P("""
            Build from the end backwards, or add to the front:

            ```
            head = None
            for value in [3, 2, 1]:
                head = Node(value, head)     # 1 -> 2 -> 3
            ```

            A `LinkedList` class usually wraps `head` and a size, with methods like `push_front`, `append` and `__iter__`.
        """)),
        dict(heading="Traversing a list", body=P("""
            The basic loop visits every node:

            ```
            current = head
            while current:
                ...                       # use current.value
                current = current.next
            ```

            Counting, summing, searching and printing all use this loop. Finding item number k takes k steps, so indexing is **O(n)**, not O(1) as with a Python list.
        """)),
        dict(heading="Inserting and removing", body=P("""
            ```
            # insert at the front: O(1)
            head = Node(0, head)

            # insert after a node: O(1) once you have the node
            node.next = Node(99, node.next)

            # remove the node after `node`
            node.next = node.next.next
            ```

            Removing the **head** is a special case: `head = head.next`. Always check for None before following a link.
        """)),
        dict(heading="Linked lists versus Python lists", body=P("""
            | Operation | Python list | Linked list |
            |---|---|---|
            | Get item k | O(1) | O(n) |
            | Add/remove at the front | O(n) | O(1) |
            | Add at the end | O(1) | O(n), or O(1) with a tail reference |
            | Insert after a known node | O(n) | O(1) |

            In Python, use a list or a deque for real work; write linked lists to understand them and the structures built from them.
        """)),
    ],
    examples=[
        example("Three nodes", NODE_B + '''
            third = Node(30)
            second = Node(20, third)
            head = Node(10, second)
            print(head.value, head.next.value, head.next.next.value, head.next.next.next)
        ''', "10 20 30 None", [
            "A node class.",
            "Takes a value and the next node.",
            "Its value.",
            "Its link.",
            "The last node: next is None.",
            "Points at third.",
            "Points at second.",
            "Follow the links one by one.",
        ]),
        example("Printing a list", NODE_B + '''
            def show(head):
                parts = []
                current = head
                while current:
                    parts.append(str(current.value))
                    current = current.next
                return " -> ".join(parts + ["None"])

            head = None
            for v in [3, 2, 1]:
                head = Node(v, head)
            print(show(head))
        ''', "1 -> 2 -> 3 -> None", [
            "A node class.",
            "Takes a value and the next node.",
            "Its value.",
            "Its link.",
            "Turn a list into text.",
            "Collect the values.",
            "Start at the head.",
            "Until the end...",
            "...take the value...",
            "...and move on.",
            "Join with arrows.",
            "An empty list.",
            "Add to the front three times...",
            "...so 3 ends up last.",
            "Show it.",
        ]),
        example("Length and search", NODE_B + '''
            def length(head):
                count = 0
                while head:
                    count += 1
                    head = head.next
                return count

            def contains(head, target):
                while head:
                    if head.value == target:
                        return True
                    head = head.next
                return False

            nums = Node(4, Node(8, Node(15)))
            print(length(nums), contains(nums, 8), contains(nums, 9))
        ''', "3 True False", [
            "A node class.",
            "Takes a value and the next node.",
            "Its value.",
            "Its link.",
            "Count the nodes.",
            "Start at zero.",
            "Each node...",
            "...counts one...",
            "...then move on (head is a local variable).",
            "The total.",
            "Linear search.",
            "Each node.",
            "A match?",
            "Found.",
            "Move on.",
            "Not there.",
            "4 -> 8 -> 15.",
            "Length 3, 8 found, 9 missing.",
        ]),
        example("Insert and remove", NODE_B + '''
            def to_list(head):
                out = []
                while head:
                    out.append(head.value)
                    head = head.next
                return out

            head = Node("a", Node("c"))
            head.next = Node("b", head.next)
            print(to_list(head))
            head.next = head.next.next
            print(to_list(head))
            head = head.next
            print(to_list(head))
        ''', "['a', 'b', 'c']\n['a', 'c']\n['c']", [
            "A node class.",
            "Takes a value and the next node.",
            "Its value.",
            "Its link.",
            "Values as a Python list.",
            "Collect...",
            "...every node's...",
            "...value...",
            "...in order.",
            "The result.",
            "a -> c.",
            "Insert b after a.",
            "a -> b -> c.",
            "Remove b: a skips over it.",
            "a -> c.",
            "Remove the head.",
            "Only c is left.",
        ]),
        example("A LinkedList class", NODE_B + '''
            class LinkedList:
                def __init__(self):
                    self.head = None
                    self.size = 0

                def push_front(self, value):
                    self.head = Node(value, self.head)
                    self.size += 1

                def __iter__(self):
                    current = self.head
                    while current:
                        yield current.value
                        current = current.next

            ll = LinkedList()
            for word in ["world", "hello"]:
                ll.push_front(word)
            print(list(ll), ll.size)
        ''', "['hello', 'world'] 2", [
            "A node class.",
            "Takes a value and the next node.",
            "Its value.",
            "Its link.",
            "A wrapper class.",
            "Set up...",
            "...an empty list...",
            "...with a size.",
            "Add to the front...",
            "...in O(1)...",
            "...and count it.",
            "Make it iterable...",
            "...from the head...",
            "...to the end...",
            "...yielding each value...",
            "...and moving on.",
            "Make one.",
            "Push two words.",
            "Each to the front.",
            "Iterating works with list().",
        ]),
    ],
    applications=[
        dict(title="Deques", body="Python's deque is built from linked blocks."),
        dict(title="Undo history", body="Each state links to the previous one."),
        dict(title="Music playlists", body="Each song links to the next (and previous)."),
        dict(title="Trees and graphs", body="Nodes with links to several other nodes."),
    ],
    comparison=dict(
        title="Python list versus linked list",
        intro="Costs of common operations.",
        columns=["Operation", "Python list", "Linked list"],
        rows=[
            ["Read item k", "O(1)", "O(n)"],
            ["Insert at the front", "O(n)", "O(1)"],
            ["Remove from the front", "O(n)", "O(1)"],
            ["Insert after a node you have", "O(n)", "O(1)"],
            ["Search", "O(n)", "O(n)"],
        ],
    ),
    mistakes=[
        mistake("Losing the head", '''
            while head:
                head = head.next     # the list is gone afterwards
        ''', '''
            current = head
            while current:
                current = current.next
        ''', "Walk with a separate variable."),
        mistake("Following None", '''
            head.next.next.value     # AttributeError if too short
        ''', '''
            if head and head.next and head.next.next:
                print(head.next.next.value)
        ''', "Check each link before following it."),
        mistake("Forgetting to update the link order", '''
            node.next = Node(99)         # loses the rest of the list
        ''', '''
            node.next = Node(99, node.next)
        ''', "The new node must point at the old next."),
        mistake("Removing the head like other nodes", '''
            prev.next = target.next      # there's no prev for the head
        ''', '''
            if head.value == target:
                head = head.next
        ''', "The head needs its own case."),
    ],
    best=[
        "Traverse with a separate current variable.",
        "Check for None before following a link.",
        "Handle the empty list and the head as special cases.",
        "Wrap the head in a class with clear methods.",
        "Use Python lists and deques for real programs.",
    ],
    summary=[
        "A linked list is a chain of nodes, each with a value and a next link.",
        "The head is the first node; the last node's next is None.",
        "Traversal follows next from the head until None.",
        "Inserting or removing at the front is O(1).",
        "Reading item k is O(n), unlike a Python list.",
    ],
    quiz=[
        output(NODE_B + '''
            head = Node(1, Node(2, Node(3)))
            print(head.next.value, head.next.next.next)
        ''', ["2 None", "1 3", "2 3"], 0, "head.next is the 2 node; three steps along is the end.",
            whys={1: "head.next is the second node.", 2: "After 3 comes None."}, topic="Nodes and links"),
        output(NODE_B + '''
            head = None
            for v in "abc":
                head = Node(v, head)
            print(head.value)
        ''', ["c", "a", "None"], 0, "Each new node goes in front, so the last one added is the head.",
            whys={1: "a was pushed first, so it's at the end.", 2: "head points at a node."}, topic="Building a linked list"),
        output(NODE_B + '''
            head = Node(5, Node(6, Node(7)))
            total = 0
            current = head
            while current:
                total += current.value
                current = current.next
            print(total)
        ''', ["18", "5", "7"], 0, "The loop visits every node: 5 + 6 + 7.",
            whys={1: "It doesn't stop at the head.", 2: "It adds, not just the last."}, topic="Traversing a list"),
        output(NODE_B + '''
            head = Node("x", Node("y", Node("z")))
            head.next = head.next.next
            print(head.value, head.next.value)
        ''', ["x z", "x y", "y z"], 0, "x now skips over y.",
            whys={1: "y was removed.", 2: "The head is still x."}, topic="Inserting and removing"),
        choice("What is the cost of reading item k of a linked list?", ["O(n)", "O(1)", "O(log n)", "O(n²)"], 0,
               "You have to follow k links from the head.", whys={1: "That's a Python list.", 2: "There's no halving.", 3: "One pass is enough."}, topic="Linked lists versus Python lists"),
        choice("Which operation is faster on a linked list than on a Python list?", ["Inserting at the front", "Reading item k", "Sorting", "Finding the length with len()"], 0,
               "A new head is O(1); a Python list must shift everything.", whys={1: "That's O(n) for a linked list.", 2: "Not faster.", 3: "len() of a list is O(1)."}, topic="Linked lists versus Python lists"),
        error(NODE_B + '''
            head = Node(1, Node(2))
            print(head.next.next.value)
        ''', 6, "head.next.next is None, which has no value attribute.", raises="AttributeError", topic="Traversing a list"),
        blanks("Complete the code to insert 15 between 10 and 20, printing `15 20`.", NODE_B + '''
            head = Node(10, Node(20))
            head.___ = Node(15, head.next)
            print(head.next.value, head.next.___.value)
        ''', ["next", "next", "value", "head"], ["next", "next"], "The new node points at the old next.", expect="15 20", topic="Inserting and removing"),
        match([["head", "The first node"], ["node.next", "The link to the following node"], ["None", "The end of the list"], ["head = Node(x, head)", "Insert at the front"]],
              prompt="Match each part to its meaning.", topic="Nodes and links"),
        arrange("Arrange the lines so the program defines a node, links three of them and prints `3`.", ["class Node:", "    def __init__(self, value, next=None):", "        self.value, self.next = value, next", "head = Node(1, Node(2, Node(3)))", "print(head.next.next.value)"],
                "Class first, then build, then follow two links.", expect="3", topic="Nodes and links"),
        write("Using the Node class, build the list 4 -> 5 -> 6 and print its values joined by spaces: `4 5 6`.", "4 5 6", NODE_B + '''
            head = Node(4, Node(5, Node(6)))
            values = []
            current = head
            while current:
                values.append(str(current.value))
                current = current.next
            print(" ".join(values))
        ''', "Walk from the head and collect the values.", topic="Building a linked list"),
    ],
    tasks=[
        task("easy", "Build and print", "Using Node, build the list `3 -> 1 -> 4` and write `show(head)` that returns it as text:\n\n```\n3 -> 1 -> 4 -> None\nNone\n```",
             requirements=["Follow the next links."], constraints=MOD, starter=NODE,
             solution=NODE + '\n\ndef show(head):\n    parts = []\n    current = head\n    while current:\n        parts.append(str(current.value))\n        current = current.next\n    return " -> ".join(parts + ["None"])\n\n\nhead = Node(3, Node(1, Node(4)))\nprint(show(head))\nprint(show(None))',
             out="3 -> 1 -> 4 -> None\nNone", tests=[T("one", "show(Node('x'))", "x -> None", hidden=True)], hints=["Collect each value as text.", "Add \"None\" at the end."]),
        task("easy", "Count the nodes", "Write `length(head)` that counts the nodes:\n\n```\n4\n0\n```",
             requirements=["Don't convert to a Python list."], constraints=MOD, starter=NODE + "\nHEAD = Node('a', Node('b', Node('c', Node('d'))))\n",
             solution=NODE + "\nHEAD = Node('a', Node('b', Node('c', Node('d'))))\n\n\ndef length(head):\n    count = 0\n    current = head\n    while current:\n        count += 1\n        current = current.next\n    return count\n\n\nprint(length(HEAD))\nprint(length(None))",
             out="4\n0", tests=[T("one", "length(Node(1))", 1, hidden=True)], hints=["Start at 0.", "Add 1 per node."]),
        task("easy", "Sum the values", "Write `total(head)` returning the sum of the values:\n\n```\n60\n```",
             requirements=["Traverse the links."], constraints=MOD, starter=NODE + "\nHEAD = Node(10, Node(20, Node(30)))\n",
             solution=NODE + "\nHEAD = Node(10, Node(20, Node(30)))\n\n\ndef total(head):\n    result = 0\n    current = head\n    while current:\n        result += current.value\n        current = current.next\n    return result\n\n\nprint(total(HEAD))", out="60",
             tests=[T("empty", "[total(None), total(Node(-5))]", [0, -5], hidden=True)], hints=["Keep a running total.", "Move along with current = current.next."]),
        task("easy", "Push to the front", "Start with an empty list (`head = None`) and add the words to the front one by one, then print the values with `to_list(head)`:\n\n```\n['c', 'b', 'a']\n```",
             requirements=["head = Node(word, head)."], constraints=MOD, starter=NODE + "\nWORDS = ['a', 'b', 'c']\n",
             solution=NODE + "\nWORDS = ['a', 'b', 'c']\n\n\ndef to_list(head):\n    out = []\n    while head:\n        out.append(head.value)\n        head = head.next\n    return out\n\n\nhead = None\nfor word in WORDS:\n    head = Node(word, head)\nprint(to_list(head))",
             out="['c', 'b', 'a']", tests=[T("to_list", "to_list(Node(1, Node(2)))", [1, 2], hidden=True)], hints=["The new node's next is the old head.", "Each new word becomes the head."]),
        task("easy", "Find a value", "Write `find(head, target)` that returns the position of the first node holding target, or -1:\n\n```\n2\n-1\n0\n```",
             requirements=["Count positions from 0."], constraints=MOD, starter=NODE + "\nHEAD = Node('red', Node('green', Node('blue')))\n",
             solution=NODE + "\nHEAD = Node('red', Node('green', Node('blue')))\n\n\ndef find(head, target):\n    position = 0\n    current = head\n    while current:\n        if current.value == target:\n            return position\n        position += 1\n        current = current.next\n    return -1\n\n\nprint(find(HEAD, 'blue'))\nprint(find(HEAD, 'pink'))\nprint(find(HEAD, 'red'))",
             out="2\n-1\n0", tests=[T("empty", "find(None, 1)", -1, hidden=True)], hints=["Keep a position counter.", "Return -1 after the loop."]),
        task("intermediate", "Append at the end", "Write `append(head, value)` that adds a node at the end and returns the head (which may be new if the list was empty):\n\n```\n[1, 2, 3]\n[9]\n```",
             requirements=["Walk to the last node."], constraints=MOD, starter=NODE + "\n\ndef to_list(head):\n    out = []\n    while head:\n        out.append(head.value)\n        head = head.next\n    return out\n",
             solution=NODE + "\n\ndef to_list(head):\n    out = []\n    while head:\n        out.append(head.value)\n        head = head.next\n    return out\n\n\ndef append(head, value):\n    new = Node(value)\n    if head is None:\n        return new\n    current = head\n    while current.next:\n        current = current.next\n    current.next = new\n    return head\n\n\nhead = Node(1, Node(2))\nhead = append(head, 3)\nprint(to_list(head))\nprint(to_list(append(None, 9)))",
             out="[1, 2, 3]\n[9]", tests=[T("chain", "to_list(append(append(None, 'a'), 'b'))", ["a", "b"], hidden=True)], hints=["Stop when current.next is None.", "An empty list returns the new node."]),
        task("intermediate", "Remove a value", "Write `remove(head, target)` that removes the first node holding target and returns the (possibly new) head:\n\n```\n[1, 3]\n[2, 3]\n[1, 2, 3]\n```",
             requirements=["Handle removing the head."], constraints=MOD, starter=NODE + "\n\ndef to_list(head):\n    out = []\n    while head:\n        out.append(head.value)\n        head = head.next\n    return out\n\n\ndef make():\n    return Node(1, Node(2, Node(3)))\n",
             solution=NODE + "\n\ndef to_list(head):\n    out = []\n    while head:\n        out.append(head.value)\n        head = head.next\n    return out\n\n\ndef make():\n    return Node(1, Node(2, Node(3)))\n\n\ndef remove(head, target):\n    if head is None:\n        return None\n    if head.value == target:\n        return head.next\n    current = head\n    while current.next:\n        if current.next.value == target:\n            current.next = current.next.next\n            break\n        current = current.next\n    return head\n\n\nprint(to_list(remove(make(), 2)))\nprint(to_list(remove(make(), 1)))\nprint(to_list(remove(make(), 9)))",
             out="[1, 3]\n[2, 3]\n[1, 2, 3]", tests=[T("edges", "[to_list(remove(None, 1)), to_list(remove(make(), 3)), to_list(remove(Node(5), 5))]", [[], [1, 2], []], hidden=True)], hints=["If the head matches, return head.next.", "Otherwise look at current.next and skip over it."]),
        task("intermediate", "Reverse a linked list", "Write `reverse(head)` that reverses the links in place (no new nodes) and returns the new head:\n\n```\n[4, 3, 2, 1]\n[]\n```",
             requirements=["Use previous, current and next variables."], constraints=MOD, starter=NODE + "\n\ndef to_list(head):\n    out = []\n    while head:\n        out.append(head.value)\n        head = head.next\n    return out\n",
             solution=NODE + "\n\ndef to_list(head):\n    out = []\n    while head:\n        out.append(head.value)\n        head = head.next\n    return out\n\n\ndef reverse(head):\n    previous = None\n    current = head\n    while current:\n        following = current.next\n        current.next = previous\n        previous = current\n        current = following\n    return previous\n\n\nprint(to_list(reverse(Node(1, Node(2, Node(3, Node(4)))))))\nprint(to_list(reverse(None)))",
             out="[4, 3, 2, 1]\n[]", tests=[T("same nodes", "(lambda a: reverse(Node(0, a)) is a)(Node(1))", True, hidden=True), T("one", "to_list(reverse(Node(7)))", [7], hidden=True)], hints=["Save current.next before changing it.", "Point current.next back at previous."]),
        task("intermediate", "From a Python list", "Write `from_list(values)` that builds a linked list from a Python list (in the same order) and returns the head. Show it with `to_list`:\n\n```\n['x', 'y', 'z']\nNone\n```",
             requirements=["Build from the end backwards."], constraints=MOD, starter=NODE + "\n\ndef to_list(head):\n    out = []\n    while head:\n        out.append(head.value)\n        head = head.next\n    return out\n",
             solution=NODE + "\n\ndef to_list(head):\n    out = []\n    while head:\n        out.append(head.value)\n        head = head.next\n    return out\n\n\ndef from_list(values):\n    head = None\n    for value in reversed(values):\n        head = Node(value, head)\n    return head\n\n\nprint(to_list(from_list(['x', 'y', 'z'])))\nprint(from_list([]))",
             out="['x', 'y', 'z']\nNone", tests=[T("round trip", "to_list(from_list(list(range(5))))", [0, 1, 2, 3, 4], hidden=True)], hints=["Push to the front, starting from the last value.", "reversed(values)"]),
        task("intermediate", "Middle node", "Write `middle(head)` that finds the middle value in one pass with two pointers: `slow` moves one step and `fast` two steps; when fast reaches the end, slow is in the middle (the second middle for even lengths):\n\n```\n3\n4\n```",
             requirements=["One pass, no length count."], constraints=MOD, starter=NODE,
             solution=NODE + "\n\ndef middle(head):\n    slow = fast = head\n    while fast and fast.next:\n        slow = slow.next\n        fast = fast.next.next\n    return slow.value\n\n\nprint(middle(Node(1, Node(2, Node(3, Node(4, Node(5)))))))\nprint(middle(Node(1, Node(2, Node(3, Node(4, Node(5, Node(6))))))))",
             out="3\n4", tests=[T("small", "[middle(Node(9)), middle(Node(1, Node(2)))]", [9, 2], hidden=True)], hints=["while fast and fast.next:", "slow ends in the middle."]),
        task("advanced", "LinkedList class", "Write a `LinkedList` class with `push_front`, `append` (keep a `tail` reference so it's O(1)), `pop_front` (IndexError `empty list` when empty), `__len__`, `__iter__` and `__str__` (`a -> b -> None`):\n\n```\nzero -> one -> two -> None\n3\nzero\none -> two -> None\n```",
             requirements=["append must not walk the list."], constraints=MOD, starter=NODE,
             solution=NODE + '\n\nclass LinkedList:\n    def __init__(self):\n        self.head = None\n        self.tail = None\n        self.size = 0\n\n    def push_front(self, value):\n        self.head = Node(value, self.head)\n        if self.tail is None:\n            self.tail = self.head\n        self.size += 1\n\n    def append(self, value):\n        node = Node(value)\n        if self.tail is None:\n            self.head = self.tail = node\n        else:\n            self.tail.next = node\n            self.tail = node\n        self.size += 1\n\n    def pop_front(self):\n        if self.head is None:\n            raise IndexError("empty list")\n        value = self.head.value\n        self.head = self.head.next\n        if self.head is None:\n            self.tail = None\n        self.size -= 1\n        return value\n\n    def __len__(self):\n        return self.size\n\n    def __iter__(self):\n        current = self.head\n        while current:\n            yield current.value\n            current = current.next\n\n    def __str__(self):\n        return " -> ".join([str(v) for v in self] + ["None"])\n\n\nll = LinkedList()\nll.append("one")\nll.append("two")\nll.push_front("zero")\nprint(ll)\nprint(len(ll))\nprint(ll.pop_front())\nprint(ll)',
             out="zero -> one -> two -> None\n3\nzero\none -> two -> None", tests=[T("drain", "(lambda l: (l.append(1), l.pop_front(), l.append(2), list(l), len(l))[3:])(LinkedList())", [[2], 1], hidden=True), T("raises", "_raises(LinkedList().pop_front)", "IndexError", hidden=True)], hints=["Update tail when the list goes from empty to one item.", "When pop_front empties the list, tail must become None too."]),
        task("advanced", "Detect a loop", "A broken list can loop back on itself. Write `has_cycle(head)` using two pointers (slow moves 1, fast moves 2): if they ever meet, there's a cycle:\n\n```\nFalse\nTrue\n```",
             requirements=["O(1) extra space: no set."], constraints=MOD, starter=NODE,
             solution=NODE + "\n\ndef has_cycle(head):\n    slow = fast = head\n    while fast and fast.next:\n        slow = slow.next\n        fast = fast.next.next\n        if slow is fast:\n            return True\n    return False\n\n\nstraight = Node(1, Node(2, Node(3)))\nprint(has_cycle(straight))\nlooped = Node(1, Node(2, Node(3)))\nlooped.next.next.next = looped.next\nprint(has_cycle(looped))",
             out="False\nTrue", tests=[T("small", "[has_cycle(None), has_cycle(Node(1))]", [False, False], hidden=True), T("self", "(lambda n: (setattr(n, 'next', n), has_cycle(n))[1])(Node(0))", True, hidden=True), T("no set", "_calls('set') == 0", True, hidden=True)], hints=["Compare the nodes with is.", "Stop when fast reaches the end."]),
        task("advanced", "Merge two sorted linked lists", "Write `merge(a, b)` that merges two sorted linked lists into one sorted linked list by relinking the nodes (use a dummy start node):\n\n```\n[1, 2, 3, 4, 5, 6]\n[7]\n```",
             requirements=["Don't make a Python list of the values."], constraints=MOD, starter=NODE + "\n\ndef to_list(head):\n    out = []\n    while head:\n        out.append(head.value)\n        head = head.next\n    return out\n",
             solution=NODE + "\n\ndef to_list(head):\n    out = []\n    while head:\n        out.append(head.value)\n        head = head.next\n    return out\n\n\ndef merge(a, b):\n    dummy = Node(None)\n    tail = dummy\n    while a and b:\n        if a.value <= b.value:\n            tail.next = a\n            a = a.next\n        else:\n            tail.next = b\n            b = b.next\n        tail = tail.next\n    tail.next = a if a else b\n    return dummy.next\n\n\nprint(to_list(merge(Node(1, Node(3, Node(5))), Node(2, Node(4, Node(6))))))\nprint(to_list(merge(None, Node(7))))",
             out="[1, 2, 3, 4, 5, 6]\n[7]", tests=[T("uneven", "to_list(merge(Node(1, Node(9)), Node(2, Node(3, Node(4)))))", [1, 2, 3, 4, 9], hidden=True)], hints=["The dummy node avoids a special case for the first item.", "Attach whatever is left at the end."]),
        task("debugging", "Fix: the list disappears", "`show` moves `head` itself, which is fine, but the main code walks the list with `head` and then tries to print it again. Use a separate variable:\n\n```\n6\n1 -> 2 -> 3\n```",
             requirements=["Keep head pointing at the first node."], constraints=MOD, starter=NODE + '\nhead = Node(1, Node(2, Node(3)))\ntotal = 0\nwhile head:\n    total += head.value\n    head = head.next\nprint(total)\n\nparts = []\nnode = head\nwhile node:\n    parts.append(str(node.value))\n    node = node.next\nprint(" -> ".join(parts))\n',
             solution=NODE + '\nhead = Node(1, Node(2, Node(3)))\ntotal = 0\ncurrent = head\nwhile current:\n    total += current.value\n    current = current.next\nprint(total)\n\nparts = []\nnode = head\nwhile node:\n    parts.append(str(node.value))\n    node = node.next\nprint(" -> ".join(parts))', out="6\n1 -> 2 -> 3", hints=["After the first loop, head is None.", "Walk with current = head instead."]),
        task("debugging", "Fix: insert loses the rest", "Inserting after the first node cuts off the rest of the list. Fix the insert:\n\n```\n['a', 'b', 'c', 'd']\n```",
             requirements=["Keep the to_list helper."], constraints=MOD, starter=NODE + "\n\ndef to_list(head):\n    out = []\n    while head:\n        out.append(head.value)\n        head = head.next\n    return out\n\n\nhead = Node('a', Node('c', Node('d')))\nhead.next = Node('b')\nprint(to_list(head))\n",
             solution=NODE + "\n\ndef to_list(head):\n    out = []\n    while head:\n        out.append(head.value)\n        head = head.next\n    return out\n\n\nhead = Node('a', Node('c', Node('d')))\nhead.next = Node('b', head.next)\nprint(to_list(head))", out="['a', 'b', 'c', 'd']", hints=["The new node needs to point at the old next.", "Node('b', head.next)"]),
        task("real-world", "Playlist", "Build a playlist as a linked list. Read commands until `quit`: `add SONG` appends, `play` prints the song at the front and removes it (or `Playlist empty`), `list` prints the songs joined with ` | `:\n\n```\n> add Sunrise\n> add Ocean Drive\n> list\nSunrise | Ocean Drive\n> play\nNow playing: Sunrise\n> play\nNow playing: Ocean Drive\n> play\nPlaylist empty\n> quit\n```",
             requirements=["Use Node objects with head and tail."], constraints=MOD + INP, stdin="add Sunrise\nadd Ocean Drive\nlist\nplay\nplay\nplay\nquit\n", starter=NODE,
             solution=NODE + '\nhead = tail = None\nwhile True:\n    command = input("> ").strip()\n    if command == "quit":\n        break\n    if command.startswith("add "):\n        node = Node(command[4:])\n        if tail is None:\n            head = tail = node\n        else:\n            tail.next = node\n            tail = node\n    elif command == "play":\n        if head is None:\n            print("Playlist empty")\n        else:\n            print("Now playing:", head.value)\n            head = head.next\n            if head is None:\n                tail = None\n    elif command == "list":\n        songs = []\n        current = head\n        while current:\n            songs.append(current.value)\n            current = current.next\n        print(" | ".join(songs) if songs else "Playlist empty")\n    else:\n        print("Unknown command")',
             out="> add Sunrise\n> add Ocean Drive\n> list\nSunrise | Ocean Drive\n> play\nNow playing: Sunrise\n> play\nNow playing: Ocean Drive\n> play\nPlaylist empty\n> quit", sample_lines=4,
             tests=[T("refill", "run_program('add A\\nplay\\nadd B\\nlist\\nquit\\n').split(chr(10))[-2]", "B", hidden=True), T("nodes", "_calls('Node') >= 1", True, hidden=True)], hints=["Keep head and tail variables.", "When the last song is played, set tail to None too."]),
    ],
    challenge=challenge("Intermediate", "Nth from the end",
        "Write `nth_from_end(head, n)` that returns the value n places from the end (1 = last) in one pass: move a `lead` pointer n steps ahead, then move both until lead falls off the end. Return None if the list is too short:\n\n```\n4\n1\nNone\n```",
        requirements=["One pass."], constraints=MOD, starter=NODE,
        solution=NODE + "\n\ndef nth_from_end(head, n):\n    lead = head\n    for _ in range(n):\n        if lead is None:\n            return None\n        lead = lead.next\n    trail = head\n    while lead:\n        lead = lead.next\n        trail = trail.next\n    return trail.value\n\n\nnums = Node(1, Node(2, Node(3, Node(4, Node(5)))))\nprint(nth_from_end(nums, 2))\nprint(nth_from_end(nums, 5))\nprint(nth_from_end(nums, 6))",
        out="4\n1\nNone", tests=[T("last", "nth_from_end(Node(7, Node(8)), 1)", 8, hidden=True)],
        hints=["The gap between lead and trail stays n.", "When lead is None, trail is n from the end."]),
)


L10 = lesson(
    title="Trees",
    minutes=55,
    objectives=[
        "Use tree vocabulary: root, child, leaf, height.",
        "Build binary trees from nodes with left and right links.",
        "Insert into and search a binary search tree.",
        "Traverse a tree in pre-order, in-order and post-order.",
        "Treat nested data such as folders and JSON as trees.",
    ],
    intro=P("""
        Folders inside folders, a family tree, the chapters and sections of a book, a tournament bracket: these are all **trees**. Each thing can have several things below it, but only one above.

        Trees are where recursion really shines: a tree is a node plus some smaller trees, so most tree code is a short recursive function. You'll also meet the **binary search tree**, which keeps data sorted and can be searched like binary search.
    """),
    definition=P("""
        A **tree** is a set of nodes connected so that each node has one **parent** (except the top node, the **root**) and any number of **children**. A **binary tree** allows at most two children, `left` and `right`:

        ```
        class TreeNode:
            def __init__(self, value, left=None, right=None):
                self.value = value
                self.left = left
                self.right = right
        ```
    """),
    why=P("""
        - **Hierarchies**: files, menus, organisation charts and HTML pages are trees.
        - **Fast search**: a balanced binary search tree finds items in O(log n).
        - **Recursion practice**: every subtree is a smaller tree.
    """),
    how=P("""
        1. Make nodes with a value and links to children.
        2. Write recursive functions: handle `None` (an empty tree), then combine the answers from the children.
        3. In a binary search tree, smaller values go left and larger values go right.
        4. Pick a traversal order: pre-order (node first), in-order (left, node, right), post-order (node last).
    """),
    syntax=dict(
        code=D('''
            class TreeNode:
                def __init__(self, value, left=None, right=None):
                    self.value = value
                    self.left = left
                    self.right = right

            def size(node):
                if node is None:
                    return 0
                return 1 + size(node.left) + size(node.right)

            root = TreeNode(8, TreeNode(3, TreeNode(1)), TreeNode(10))
            print(size(root))
        '''),
        notes=[
            "A tree node...",
            "...with a value and up to two children.",
            "Its data.",
            "The left subtree (or None).",
            "The right subtree (or None).",
            "Count the nodes...",
            "...an empty tree...",
            "...has none.",
            "Otherwise: this node plus both subtrees.",
            "8 with children 3 and 10; 3 has child 1.",
            "4",
        ],
    ),
    explanation=[
        dict(heading="Tree vocabulary", body=P("""
            ```
                    8          ← root
                   / \\
                  3   10       ← children of 8
                 / \\    \\
                1   6    14    ← 1, 6 and 14 are leaves
            ```

            | Word | Meaning |
            |---|---|
            | root | the top node |
            | parent / child | a node and the nodes directly below it |
            | leaf | a node with no children |
            | subtree | a node and everything below it |
            | height | the number of levels (here 3) |
        """)),
        dict(heading="Binary trees", body=P("""
            Each node has `left` and `right`, either of which may be None. Build them from the bottom up:

            ```
            root = TreeNode(8,
                       TreeNode(3, TreeNode(1), TreeNode(6)),
                       TreeNode(10, None, TreeNode(14)))
            ```

            Recursive functions follow one pattern: return a value for `None`, otherwise combine the results for `node.left` and `node.right`.
        """)),
        dict(heading="Binary search trees", body=P("""
            A **binary search tree (BST)** keeps this rule at every node: everything in the left subtree is smaller, everything in the right subtree is larger.

            ```
            def insert(node, value):
                if node is None:
                    return TreeNode(value)
                if value < node.value:
                    node.left = insert(node.left, value)
                else:
                    node.right = insert(node.right, value)
                return node
            ```

            Searching goes left or right at each step, like binary search: O(log n) if the tree is balanced, but O(n) if values were inserted in sorted order (the tree becomes a chain).
        """)),
        dict(heading="Tree traversal", body=P("""
            | Order | Visit | For the tree above |
            |---|---|---|
            | Pre-order | node, left, right | 8 3 1 6 10 14 |
            | In-order | left, node, right | 1 3 6 8 10 14 |
            | Post-order | left, right, node | 1 6 3 14 10 8 |
            | Level order | row by row (a queue) | 8 3 10 1 6 14 |

            In-order traversal of a BST gives the values **sorted**.
        """)),
        dict(heading="Nested data as trees", body=P("""
            Trees don't need a special class. Nested dictionaries and lists are trees too:

            ```
            folders = {"docs": {"cv.pdf": 120, "notes": {"a.txt": 4}}, "photo.jpg": 900}

            def total_size(item):
                if isinstance(item, dict):
                    return sum(total_size(child) for child in item.values())
                return item
            ```

            JSON from web APIs, HTML pages and file systems are all walked the same way.
        """)),
    ],
    examples=[
        example("Building a tree", TNODE_B + '''
            root = TreeNode("A",
                            TreeNode("B", TreeNode("D"), TreeNode("E")),
                            TreeNode("C"))
            print(root.value, root.left.value, root.right.value)
            print(root.left.left.value, root.left.right.value, root.right.left)
        ''', "A B C\nD E None", [
            "A tree node.",
            "Takes a value and two optional children.",
            "Its value.",
            "Left child.",
            "Right child.",
            "The root A...",
            "...with B (which has D and E)...",
            "...and C.",
            "The root and its children.",
            "B's children; C has none.",
        ]),
        example("Size, height and leaves", TNODE_B + '''
            def height(node):
                if node is None:
                    return 0
                return 1 + max(height(node.left), height(node.right))

            def leaves(node):
                if node is None:
                    return []
                if node.left is None and node.right is None:
                    return [node.value]
                return leaves(node.left) + leaves(node.right)

            root = TreeNode(8, TreeNode(3, TreeNode(1), TreeNode(6)), TreeNode(10, None, TreeNode(14)))
            print(height(root), leaves(root))
        ''', "3 [1, 6, 14]", [
            "A tree node.",
            "Takes a value and two optional children.",
            "Its value.",
            "Left child.",
            "Right child.",
            "Height...",
            "...of an empty tree...",
            "...is 0.",
            "This level plus the taller subtree.",
            "Leaf values...",
            "...an empty tree...",
            "...has none.",
            "No children?",
            "A leaf.",
            "Collect from both sides.",
            "The example tree.",
            "Three levels; three leaves.",
        ]),
        example("Three traversals", TNODE_B + '''
            def pre(n):
                return [n.value] + pre(n.left) + pre(n.right) if n else []

            def ino(n):
                return ino(n.left) + [n.value] + ino(n.right) if n else []

            def post(n):
                return post(n.left) + post(n.right) + [n.value] if n else []

            root = TreeNode(8, TreeNode(3, TreeNode(1), TreeNode(6)), TreeNode(10))
            print(pre(root))
            print(ino(root))
            print(post(root))
        ''', "[8, 3, 1, 6, 10]\n[1, 3, 6, 8, 10]\n[1, 6, 3, 10, 8]", [
            "A tree node.",
            "Takes a value and two optional children.",
            "Its value.",
            "Left child.",
            "Right child.",
            "Pre-order...",
            "...node, left, right.",
            "In-order...",
            "...left, node, right.",
            "Post-order...",
            "...left, right, node.",
            "A small tree.",
            "Root first.",
            "Sorted, because it's a BST.",
            "Root last.",
        ]),
        example("A binary search tree", TNODE_B + '''
            def insert(node, value):
                if node is None:
                    return TreeNode(value)
                if value < node.value:
                    node.left = insert(node.left, value)
                else:
                    node.right = insert(node.right, value)
                return node

            def contains(node, value):
                while node:
                    if value == node.value:
                        return True
                    node = node.left if value < node.value else node.right
                return False

            root = None
            for v in [50, 30, 70, 20, 40, 60]:
                root = insert(root, v)
            print(root.left.value, root.left.right.value, contains(root, 60), contains(root, 65))
        ''', "30 40 True False", [
            "A tree node.",
            "Takes a value and two optional children.",
            "Its value.",
            "Left child.",
            "Right child.",
            "Insert...",
            "...into an empty spot...",
            "...as a new node.",
            "Smaller...",
            "...goes left.",
            "Otherwise...",
            "...right.",
            "Return the (possibly new) subtree.",
            "Search...",
            "...down the tree.",
            "Found?",
            "Yes.",
            "Go left or right.",
            "Fell off the bottom.",
            "Start empty.",
            "Insert six values.",
            "Each one.",
            "30 is left of 50; 40 is right of 30.",
        ]),
        example("Folders as a tree", '''
            folders = {
                "docs": {"cv.pdf": 120, "notes": {"a.txt": 4, "b.txt": 6}},
                "photo.jpg": 900,
            }

            def total_size(item):
                if isinstance(item, dict):
                    return sum(total_size(child) for child in item.values())
                return item

            def show(item, indent=0):
                for name, child in item.items():
                    print("  " * indent + name)
                    if isinstance(child, dict):
                        show(child, indent + 1)

            print(total_size(folders))
            show(folders)
        ''', "1030\ndocs\n  cv.pdf\n  notes\n    a.txt\n    b.txt\nphoto.jpg", [
            "Folders are dicts...",
            "...files are sizes.",
            "Another file.",
            "The end of the tree.",
            "Total size...",
            "...of a folder...",
            "...is the sum of its children.",
            "A file is its own size.",
            "Print the tree...",
            "...each entry...",
            "...indented by depth...",
            "...and, for a folder...",
            "...its contents one level deeper.",
            "120 + 4 + 6 + 900.",
            "The indented listing.",
        ]),
    ],
    applications=[
        dict(title="File systems", body="Folders and files form a tree."),
        dict(title="Web pages", body="HTML elements nest inside each other: the DOM tree."),
        dict(title="Databases", body="Indexes use balanced search trees."),
        dict(title="Decisions", body="Decision trees in games and machine learning."),
    ],
    comparison=dict(
        title="Tree traversals",
        intro="For a binary search tree.",
        columns=["Traversal", "Order", "Typical use"],
        rows=[
            ["Pre-order", "node, left, right", "copying a tree, printing folders"],
            ["In-order", "left, node, right", "sorted output from a BST"],
            ["Post-order", "left, right, node", "folder sizes, deleting a tree"],
            ["Level order", "row by row", "shortest paths, printing by level"],
        ],
    ),
    mistakes=[
        mistake("No base case for None", '''
            def size(node):
                return 1 + size(node.left) + size(node.right)   # crashes at a leaf
        ''', '''
            def size(node):
                if node is None:
                    return 0
                return 1 + size(node.left) + size(node.right)
        ''', "An empty subtree is the base case."),
        mistake("Forgetting to return the node in insert", '''
            def insert(node, value):
                ...
                node.left = insert(node.left, value)
                # no return: the tree becomes None
        ''', '''
                return node
        ''', "The caller stores the returned subtree."),
        mistake("Breaking the BST rule", '''
            node.left = TreeNode(99)      # bigger than node.value
        ''', '''
            root = insert(root, 99)       # goes where it belongs
        ''', "Always insert through the function."),
        mistake("Inserting sorted data into a BST", '''
            for v in range(1000):
                root = insert(root, v)    # a 1000-long chain: O(n) search
        ''', '''
            # shuffle first, or use a balanced tree or bisect on a list
        ''', "Sorted input makes an unbalanced tree."),
    ],
    best=[
        "Start every recursive tree function with the None case.",
        "Return the subtree from insert functions.",
        "Use in-order traversal for sorted output from a BST.",
        "Use a queue for level-order traversal.",
        "Treat nested dicts and lists as trees and walk them recursively.",
    ],
    summary=[
        "A tree has a root, and each node has children; leaves have none.",
        "A binary tree node has left and right links.",
        "A BST keeps smaller values left and larger values right.",
        "Pre-order, in-order and post-order visit nodes in different orders.",
        "Nested data like folders and JSON can be processed as trees.",
    ],
    quiz=[
        output(TNODE_B + '''
            def size(n):
                return 0 if n is None else 1 + size(n.left) + size(n.right)
            root = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))
            print(size(root))
        ''', ["4", "3", "2"], 0, "Four nodes: 1, 2, 4 and 3.",
            whys={1: "Don't forget the leaf 4.", 2: "Count every node, not levels."}, topic="Binary trees"),
        output(TNODE_B + '''
            def ino(n):
                return ino(n.left) + [n.value] + ino(n.right) if n else []
            root = TreeNode(5, TreeNode(2), TreeNode(9, TreeNode(7)))
            print(ino(root))
        ''', ["[2, 5, 7, 9]", "[5, 2, 9, 7]", "[2, 7, 9, 5]"], 0, "In-order is left, node, right: sorted for a BST.",
            whys={1: "That's pre-order.", 2: "That's post-order."}, topic="Tree traversal"),
        output(TNODE_B + '''
            def height(n):
                return 0 if n is None else 1 + max(height(n.left), height(n.right))
            print(height(TreeNode(1, TreeNode(2, TreeNode(3)))), height(None))
        ''', ["3 0", "2 0", "3 1"], 0, "A chain of three nodes has three levels; an empty tree has none.",
            whys={1: "Count the nodes on the longest path.", 2: "None is an empty tree: height 0."}, topic="Tree vocabulary"),
        output('''
            tree = {"a": {"b": 1, "c": {"d": 2}}, "e": 3}
            def total(t):
                return sum(total(v) for v in t.values()) if isinstance(t, dict) else t
            print(total(tree))
        ''', ["6", "3", "1"], 0, "Recursion adds every number at every depth: 1 + 2 + 3.",
            whys={1: "It goes into nested dicts.", 2: "It adds all the leaves."}, topic="Nested data as trees"),
        choice("In a binary search tree, where are values smaller than a node?", ["In its left subtree", "In its right subtree", "Above it", "Anywhere"], 0,
               "Left is smaller, right is larger, at every node.", whys={1: "Right is larger.", 2: "The parent can be bigger or smaller.", 3: "The BST rule fixes where they go."}, topic="Binary search trees"),
        choice("What is a leaf?", ["A node with no children", "The top node", "A node with two children", "An empty tree"], 0,
               "Leaves are at the bottom.", whys={1: "That's the root.", 2: "Leaves have none.", 3: "A leaf is a real node."}, topic="Tree vocabulary"),
        error(TNODE_B + '''
            def size(n):
                return 1 + size(n.left) + size(n.right)
            size(TreeNode(1))
        ''', 7, "There's no base case, so size(None) tries None.left.", raises="AttributeError", topic="Binary trees"),
        blanks("Complete the BST insert so the program prints `3 9`.", TNODE_B + '''
            def insert(node, v):
                if node is None:
                    return TreeNode(v)
                if v < node.value:
                    node.___ = insert(node.left, v)
                else:
                    node.right = insert(node.right, v)
                ___ node
            root = insert(insert(insert(None, 5), 3), 9)
            print(root.left.value, root.right.value)
        ''', ["left", "return", "right", "yield"], ["left", "return"], "Smaller goes left; return the subtree.", expect="3 9", topic="Binary search trees"),
        match([["Pre-order", "node, left, right"], ["In-order", "left, node, right"], ["Post-order", "left, right, node"], ["Level order", "row by row with a queue"]],
              prompt="Match each traversal to its order.", topic="Tree traversal"),
        arrange("Arrange the lines so the program counts the files (leaves) in a nested folder dictionary and prints `3`.", ["def leaves(t):", "    if not isinstance(t, dict):", "        return 1", "    return sum(leaves(c) for c in t.values())", 'print(leaves({"a": 1, "b": {"c": 2, "d": 3}}))'],
                "Base case, recursive case, then call it.", expect="3", topic="Nested data as trees"),
        write("Using TreeNode, write `tree_sum(n)` and print the sum of `TreeNode(4, TreeNode(2), TreeNode(6, TreeNode(5)))`: `17`.", "17", TNODE_B + '''
            def tree_sum(n):
                if n is None:
                    return 0
                return n.value + tree_sum(n.left) + tree_sum(n.right)

            print(tree_sum(TreeNode(4, TreeNode(2), TreeNode(6, TreeNode(5)))))
        ''', "0 for None; otherwise the value plus both subtrees.", topic="Binary trees"),
    ],
    tasks=[
        task("easy", "Build a tree", "Using TreeNode, build this tree and print the values asked for:\n\n```\n    10\n   /  \\\n  5    15\n /       \\\n2         20\n```\n\nOutput:\n\n```\n10 5 15\n2 20\n```",
             requirements=["Print root, children, then grandchildren."], constraints=MOD, starter=TNODE,
             solution=TNODE + "\nroot = TreeNode(10, TreeNode(5, TreeNode(2)), TreeNode(15, None, TreeNode(20)))\nprint(root.value, root.left.value, root.right.value)\nprint(root.left.left.value, root.right.right.value)",
             out="10 5 15\n2 20", tests=[T("shape", "[root.left.right, root.right.left]", [None, None], hidden=True)], hints=["Build from the leaves up.", "TreeNode(15, None, TreeNode(20))"]),
        task("easy", "Count the nodes", "Write a recursive `size(node)`:\n\n```\n5\n0\n```",
             requirements=["Recursion with a None base case."], constraints=MOD, starter=TNODE + "\nROOT = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))\n",
             solution=TNODE + "\nROOT = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))\n\n\ndef size(node):\n    if node is None:\n        return 0\n    return 1 + size(node.left) + size(node.right)\n\n\nprint(size(ROOT))\nprint(size(None))",
             out="5\n0", tests=[T("leaf", "size(TreeNode(9))", 1, hidden=True), T("recursive", "_calls('size') >= 3", True, hidden=True)], hints=["0 for None.", "1 + size(left) + size(right)"]),
        task("easy", "Tree height", "Write a recursive `height(node)` (an empty tree has height 0):\n\n```\n3\n1\n```",
             requirements=["Use max()."], constraints=MOD, starter=TNODE + "\nROOT = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))\n",
             solution=TNODE + "\nROOT = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))\n\n\ndef height(node):\n    if node is None:\n        return 0\n    return 1 + max(height(node.left), height(node.right))\n\n\nprint(height(ROOT))\nprint(height(TreeNode('x')))",
             out="3\n1", tests=[T("empty", "height(None)", 0, hidden=True)], hints=["0 for None.", "1 + the taller side."]),
        task("easy", "Sum and maximum", "Write `tree_sum(node)` and `tree_max(node)` (None for an empty tree):\n\n```\n36\n12\n```",
             requirements=["Both recursive."], constraints=MOD, starter=TNODE + "\nROOT = TreeNode(7, TreeNode(12, TreeNode(3)), TreeNode(5, TreeNode(9)))\n",
             solution=TNODE + "\nROOT = TreeNode(7, TreeNode(12, TreeNode(3)), TreeNode(5, TreeNode(9)))\n\n\ndef tree_sum(node):\n    if node is None:\n        return 0\n    return node.value + tree_sum(node.left) + tree_sum(node.right)\n\n\ndef tree_max(node):\n    if node is None:\n        return None\n    best = node.value\n    for child in (node.left, node.right):\n        m = tree_max(child)\n        if m is not None and m > best:\n            best = m\n    return best\n\n\nprint(tree_sum(ROOT))\nprint(tree_max(ROOT))",
             out="36\n12", tests=[T("edges", "[tree_sum(None), tree_max(None), tree_max(TreeNode(-4))]", [0, None, -4], hidden=True)], hints=["tree_max compares the node with both subtrees' maximums.", "Skip None results."]),
        task("easy", "List the leaves", "Write `leaves(node)` returning the leaf values from left to right:\n\n```\n['D', 'E', 'F']\n```",
             requirements=["A leaf has no children."], constraints=MOD, starter=TNODE + "\nROOT = TreeNode('A', TreeNode('B', TreeNode('D'), TreeNode('E')), TreeNode('C', None, TreeNode('F')))\n",
             solution=TNODE + "\nROOT = TreeNode('A', TreeNode('B', TreeNode('D'), TreeNode('E')), TreeNode('C', None, TreeNode('F')))\n\n\ndef leaves(node):\n    if node is None:\n        return []\n    if node.left is None and node.right is None:\n        return [node.value]\n    return leaves(node.left) + leaves(node.right)\n\n\nprint(leaves(ROOT))",
             out="['D', 'E', 'F']", tests=[T("single", "leaves(TreeNode(1))", [1], hidden=True)], hints=["[] for None.", "Combine left leaves + right leaves."]),
        task("intermediate", "Three traversals", "Write `preorder`, `inorder` and `postorder` returning lists of values:\n\n```\n[4, 2, 1, 3, 6, 7]\n[1, 2, 3, 4, 6, 7]\n[1, 3, 2, 7, 6, 4]\n```",
             requirements=["Each one recursive."], constraints=MOD, starter=TNODE + "\nROOT = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(6, None, TreeNode(7)))\n",
             solution=TNODE + "\nROOT = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(6, None, TreeNode(7)))\n\n\ndef preorder(n):\n    if n is None:\n        return []\n    return [n.value] + preorder(n.left) + preorder(n.right)\n\n\ndef inorder(n):\n    if n is None:\n        return []\n    return inorder(n.left) + [n.value] + inorder(n.right)\n\n\ndef postorder(n):\n    if n is None:\n        return []\n    return postorder(n.left) + postorder(n.right) + [n.value]\n\n\nprint(preorder(ROOT))\nprint(inorder(ROOT))\nprint(postorder(ROOT))",
             out="[4, 2, 1, 3, 6, 7]\n[1, 2, 3, 4, 6, 7]\n[1, 3, 2, 7, 6, 4]", tests=[T("small", "[preorder(TreeNode(1, TreeNode(2))), postorder(TreeNode(1, TreeNode(2)))]", [[1, 2], [2, 1]], hidden=True)], hints=["Where the node's value goes decides the order.", "Pre: first; in: middle; post: last."]),
        task("intermediate", "BST insert", "Write `insert(node, value)` for a binary search tree and build one from VALUES. Print the in-order traversal and the root's children:\n\n```\n[1, 3, 4, 6, 7, 8, 10, 13, 14]\n3 10\n```",
             requirements=["Return the subtree."], constraints=MOD, starter=TNODE + "\nVALUES = [8, 3, 10, 1, 6, 14, 4, 7, 13]\n\n\ndef inorder(n):\n    return inorder(n.left) + [n.value] + inorder(n.right) if n else []\n",
             solution=TNODE + "\nVALUES = [8, 3, 10, 1, 6, 14, 4, 7, 13]\n\n\ndef inorder(n):\n    return inorder(n.left) + [n.value] + inorder(n.right) if n else []\n\n\ndef insert(node, value):\n    if node is None:\n        return TreeNode(value)\n    if value < node.value:\n        node.left = insert(node.left, value)\n    else:\n        node.right = insert(node.right, value)\n    return node\n\n\nroot = None\nfor v in VALUES:\n    root = insert(root, v)\nprint(inorder(root))\nprint(root.left.value, root.right.value)",
             out="[1, 3, 4, 6, 7, 8, 10, 13, 14]\n3 10", tests=[T("other", "inorder(insert(insert(insert(None, 'm'), 'a'), 'z'))", ["a", "m", "z"], hidden=True)], hints=["Smaller goes left, otherwise right.", "Always return node."]),
        task("intermediate", "BST search", "Write `search(node, value)` that returns the path of values visited, ending with the value if found, or `None` at the end if not (no recursion: use a loop):\n\n```\n[8, 3, 6, 7]\n[8, 10, 14, 13, None]\n```",
             requirements=["Go left or right at each node."], constraints=MOD, starter=TNODE + "\nROOT = TreeNode(8, TreeNode(3, TreeNode(1), TreeNode(6, TreeNode(4), TreeNode(7))), TreeNode(10, None, TreeNode(14, TreeNode(13))))\n",
             solution=TNODE + "\nROOT = TreeNode(8, TreeNode(3, TreeNode(1), TreeNode(6, TreeNode(4), TreeNode(7))), TreeNode(10, None, TreeNode(14, TreeNode(13))))\n\n\ndef search(node, value):\n    path = []\n    while node:\n        path.append(node.value)\n        if value == node.value:\n            return path\n        node = node.left if value < node.value else node.right\n    path.append(None)\n    return path\n\n\nprint(search(ROOT, 7))\nprint(search(ROOT, 12))",
             out="[8, 3, 6, 7]\n[8, 10, 14, 13, None]", tests=[T("root", "search(ROOT, 8)", [8], hidden=True), T("loop", "_has('While')", True, hidden=True)], hints=["Record each value you visit.", "Append None if you fall off the tree."]),
        task("intermediate", "Folder sizes", "FOLDERS is nested dictionaries (folders) and numbers (file sizes in KB). Write `total_size(item)` and `count_files(item)`, both recursive:\n\n```\nTotal: 1425 KB\nFiles: 5\n```",
             requirements=["Use isinstance(item, dict)."], constraints=MOD, starter='FOLDERS = {"music": {"song.mp3": 400, "live": {"gig.mp3": 600}}, "notes.txt": 5, "pics": {"a.png": 220, "b.png": 200}}\n',
             solution='FOLDERS = {"music": {"song.mp3": 400, "live": {"gig.mp3": 600}}, "notes.txt": 5, "pics": {"a.png": 220, "b.png": 200}}\n\n\ndef total_size(item):\n    if isinstance(item, dict):\n        return sum(total_size(child) for child in item.values())\n    return item\n\n\ndef count_files(item):\n    if isinstance(item, dict):\n        return sum(count_files(child) for child in item.values())\n    return 1\n\n\nprint(f"Total: {total_size(FOLDERS)} KB")\nprint("Files:", count_files(FOLDERS))',
             out="Total: 1425 KB\nFiles: 5", tests=[T("empty", "[total_size({}), count_files({'x': {}})]", [0, 0], hidden=True)], hints=["A folder adds up its children.", "A file counts as 1."]),
        task("intermediate", "Print a folder tree", "Write `show(item, indent=0)` that prints each name indented by 2 spaces per level, adding `/` after folder names:\n\n```\nsrc/\n  main.py\n  utils/\n    io.py\nREADME.md\n```",
             requirements=["Recursive."], constraints=MOD, starter='TREE = {"src": {"main.py": 3, "utils": {"io.py": 1}}, "README.md": 2}\n',
             solution='TREE = {"src": {"main.py": 3, "utils": {"io.py": 1}}, "README.md": 2}\n\n\ndef show(item, indent=0):\n    for name, child in item.items():\n        if isinstance(child, dict):\n            print("  " * indent + name + "/")\n            show(child, indent + 1)\n        else:\n            print("  " * indent + name)\n\n\nshow(TREE)',
             out="src/\n  main.py\n  utils/\n    io.py\nREADME.md", tests=[T("other", "output_of(lambda: show({'a': {'b': {'c': 1}}}))", "a/\n  b/\n    c", hidden=True)], hints=["\"  \" * indent", "Call show(child, indent + 1) for folders."]),
        task("advanced", "Level order", "Write `levels(root)` that returns the values level by level, using a deque (breadth-first):\n\n```\n[[1], [2, 3], [4, 5, 6]]\n[]\n```",
             requirements=["No recursion."], constraints=MOD, starter=TNODE + "\nfrom collections import deque\n\nROOT = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3, TreeNode(5), TreeNode(6)))\n",
             solution=TNODE + "\nfrom collections import deque\n\nROOT = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3, TreeNode(5), TreeNode(6)))\n\n\ndef levels(root):\n    if root is None:\n        return []\n    result = []\n    q = deque([root])\n    while q:\n        level = []\n        for _ in range(len(q)):\n            node = q.popleft()\n            level.append(node.value)\n            for child in (node.left, node.right):\n                if child:\n                    q.append(child)\n        result.append(level)\n    return result\n\n\nprint(levels(ROOT))\nprint(levels(None))",
             out="[[1], [2, 3], [4, 5, 6]]\n[]", tests=[T("chain", "levels(TreeNode(1, None, TreeNode(2, TreeNode(3))))", [[1], [2], [3]], hidden=True), T("queue", "_calls('popleft') >= 1", True, hidden=True)], hints=["Process len(q) nodes per level.", "Add each node's children to the back of the queue."]),
        task("advanced", "Is it a valid BST?", "Write `is_bst(node, low=None, high=None)` that checks the BST rule for the **whole** subtree, passing down the allowed range:\n\n```\nTrue\nFalse\n```",
             requirements=["Recursive with limits."], constraints=MOD, starter=TNODE + "\nGOOD = TreeNode(8, TreeNode(3, TreeNode(1), TreeNode(6)), TreeNode(10))\nBAD = TreeNode(8, TreeNode(3, TreeNode(1), TreeNode(9)), TreeNode(10))\n",
             solution=TNODE + "\nGOOD = TreeNode(8, TreeNode(3, TreeNode(1), TreeNode(6)), TreeNode(10))\nBAD = TreeNode(8, TreeNode(3, TreeNode(1), TreeNode(9)), TreeNode(10))\n\n\ndef is_bst(node, low=None, high=None):\n    if node is None:\n        return True\n    if low is not None and node.value <= low:\n        return False\n    if high is not None and node.value >= high:\n        return False\n    return is_bst(node.left, low, node.value) and is_bst(node.right, node.value, high)\n\n\nprint(is_bst(GOOD))\nprint(is_bst(BAD))",
             out="True\nFalse", tests=[T("more", "[is_bst(None), is_bst(TreeNode(2, TreeNode(3))), is_bst(TreeNode(2, None, TreeNode(3)))]", [True, False, True], hidden=True)], hints=["9 is bigger than 3 but must be smaller than 8.", "Going left lowers the high limit; going right raises the low limit."]),
        task("advanced", "Find in nested JSON", "Write `find_paths(data, key)` that searches nested dictionaries and lists and returns the path to every value stored under `key`, as strings like `user.address.city`; list positions appear as numbers:\n\n```\n['user.address.city', 'orders.0.city', 'orders.1.city']\n```",
             requirements=["Recursive; handle dicts and lists."], constraints=MOD, starter='DATA = {"user": {"name": "Ana", "address": {"city": "Leeds"}}, "orders": [{"id": 1, "city": "York"}, {"id": 2, "city": "Hull"}]}\n',
             solution='DATA = {"user": {"name": "Ana", "address": {"city": "Leeds"}}, "orders": [{"id": 1, "city": "York"}, {"id": 2, "city": "Hull"}]}\n\n\ndef find_paths(data, key, prefix=""):\n    paths = []\n    if isinstance(data, dict):\n        items = data.items()\n    elif isinstance(data, list):\n        items = enumerate(data)\n    else:\n        return paths\n    for k, value in items:\n        path = f"{prefix}.{k}" if prefix else str(k)\n        if k == key:\n            paths.append(path)\n        paths.extend(find_paths(value, key, path))\n    return paths\n\n\nprint(find_paths(DATA, "city"))',
             out="['user.address.city', 'orders.0.city', 'orders.1.city']", tests=[T("none", "find_paths(DATA, 'zip')", [], hidden=True), T("name", "find_paths(DATA, 'name')", ["user.name"], hidden=True)], hints=["Treat a list like a dict whose keys are positions: enumerate.", "Build the path as you go down."]),
        task("debugging", "Fix: crash at the leaves", "`count` has no base case, so it crashes on None. Fix it:\n\n```\n3\n```",
             requirements=["Keep it recursive."], constraints=MOD, starter=TNODE + "\n\ndef count(node):\n    return 1 + count(node.left) + count(node.right)\n\n\nprint(count(TreeNode(1, TreeNode(2), TreeNode(3))))\n",
             solution=TNODE + "\n\ndef count(node):\n    if node is None:\n        return 0\n    return 1 + count(node.left) + count(node.right)\n\n\nprint(count(TreeNode(1, TreeNode(2), TreeNode(3))))", out="3", hints=["What should count(None) be?", "Add if node is None: return 0."]),
        task("debugging", "Fix: insert loses the tree", "The insert function doesn't return the node, so the tree becomes None. Fix it:\n\n```\n[2, 5, 8]\n```",
             requirements=["Keep the structure."], constraints=MOD, starter=TNODE + "\n\ndef insert(node, value):\n    if node is None:\n        return TreeNode(value)\n    if value < node.value:\n        node.left = insert(node.left, value)\n    else:\n        node.right = insert(node.right, value)\n\n\ndef inorder(n):\n    return inorder(n.left) + [n.value] + inorder(n.right) if n else []\n\n\nroot = None\nfor v in [5, 2, 8]:\n    root = insert(root, v)\nprint(inorder(root))\n",
             solution=TNODE + "\n\ndef insert(node, value):\n    if node is None:\n        return TreeNode(value)\n    if value < node.value:\n        node.left = insert(node.left, value)\n    else:\n        node.right = insert(node.right, value)\n    return node\n\n\ndef inorder(n):\n    return inorder(n.left) + [n.value] + inorder(n.right) if n else []\n\n\nroot = None\nfor v in [5, 2, 8]:\n    root = insert(root, v)\nprint(inorder(root))", out="[2, 5, 8]", hints=["The function returns None when it falls off the end.", "Add return node at the end."]),
        task("real-world", "Company chart", "The company is a tree of dictionaries: each person has a `name`, a `role` and a list of `reports`. Read names until `done` and print each person's chain of managers up to the top (or `Not found`), then print the size of the company:\n\n```\nName: Cy\nCy -> Bo -> Ana\nName: Ana\nAna\nName: Zed\nNot found\nName: done\nPeople: 5\n```",
             requirements=["Write path_to(person, name) recursively, returning a list or None."], constraints=MOD + INP, stdin="Cy\nAna\nZed\ndone\n",
             starter='ORG = {"name": "Ana", "role": "CEO", "reports": [\n    {"name": "Bo", "role": "CTO", "reports": [\n        {"name": "Cy", "role": "Dev", "reports": []},\n        {"name": "Dee", "role": "Dev", "reports": []}]},\n    {"name": "Eve", "role": "CFO", "reports": []}]}\n',
             solution='ORG = {"name": "Ana", "role": "CEO", "reports": [\n    {"name": "Bo", "role": "CTO", "reports": [\n        {"name": "Cy", "role": "Dev", "reports": []},\n        {"name": "Dee", "role": "Dev", "reports": []}]},\n    {"name": "Eve", "role": "CFO", "reports": []}]}\n\n\ndef path_to(person, name):\n    if person["name"] == name:\n        return [name]\n    for report in person["reports"]:\n        path = path_to(report, name)\n        if path:\n            return [person["name"]] + path\n    return None\n\n\ndef count(person):\n    return 1 + sum(count(r) for r in person["reports"])\n\n\nwhile True:\n    name = input("Name: ").strip()\n    if name == "done":\n        break\n    path = path_to(ORG, name)\n    print(" -> ".join(reversed(path)) if path else "Not found")\nprint("People:", count(ORG))',
             out="Name: Cy\nCy -> Bo -> Ana\nName: Ana\nAna\nName: Zed\nNot found\nName: done\nPeople: 5", sample_lines=2,
             tests=[T("path", "path_to(ORG, 'Dee')", ["Ana", "Bo", "Dee"], hidden=True), T("eve", "run_program('Eve\\ndone\\n').split(chr(10))[1]", "Eve -> Ana", hidden=True)], hints=["path_to returns a list from the top down to the person.", "Reverse it to print from the person up."]),
    ],
    challenge=challenge("Intermediate", "Mirror a tree",
        "Write `mirror(node)` that swaps every node's left and right children (in place) and returns the root. Check with an in-order traversal:\n\n```\n[1, 2, 3, 4, 6]\n[6, 4, 3, 2, 1]\n```",
        requirements=["Recursive."], constraints=MOD, starter=TNODE + "\n\ndef inorder(n):\n    return inorder(n.left) + [n.value] + inorder(n.right) if n else []\n",
        solution=TNODE + "\n\ndef inorder(n):\n    return inorder(n.left) + [n.value] + inorder(n.right) if n else []\n\n\ndef mirror(node):\n    if node is None:\n        return None\n    node.left, node.right = mirror(node.right), mirror(node.left)\n    return node\n\n\nroot = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(6))\nprint(inorder(root))\nprint(inorder(mirror(root)))",
        out="[1, 2, 3, 4, 6]\n[6, 4, 3, 2, 1]", tests=[T("none", "mirror(None)", None, hidden=True), T("single", "inorder(mirror(TreeNode(1, TreeNode(0))))", [1, 0], hidden=True)],
        hints=["Mirror both subtrees, then swap them.", "Return node."]),
)

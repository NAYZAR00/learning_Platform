"""Module 15 assessments: the exam pool, the practical programming test and the module project.

Each exam attempt draws EXAM_SIZE questions from EXAM, spread across the
lessons; `lesson` says which lesson a question tests (for weak-topic reports)."""
from lib import *

EXAM_SIZE = 20

def q(lesson, question):
    question["lesson"] = lesson
    return question

EXAM = [
    # ---- Lesson 1: Big O notation
    q(1, output('''
        n = 4
        steps = 0
        for i in range(n):
            for j in range(n):
                steps += 1
        print(steps)
    ''', ["16", "8", "4"], 0, "A loop inside a loop runs n × n times: O(n²).",
        whys={1: "The loops multiply, they don't add.", 2: "The inner loop runs n times for every i."}, topic="Counting steps")),
    q(1, choice("An algorithm takes 3n + 10 steps. What is its Big O?", ["O(n)", "O(3n + 10)", "O(1)", "O(n²)"], 0,
        "Drop the constants and keep the fastest-growing term.", whys={1: "Big O drops constants.", 2: "The steps grow with n.", 3: "There's no n² term."}, topic="Dropping constants")),
    q(1, match([["O(1)", "Constant: the same work for any n"], ["O(log n)", "Halving the problem each step"], ["O(n)", "One pass over the data"], ["O(n²)", "Every pair of items"]],
        prompt="Match each growth rate to its description.", topic="Common growth rates")),
    # ---- Lesson 2: Time complexity
    q(2, output('''
        n = 64
        count = 0
        while n > 1:
            n //= 2
            count += 1
        print(count)
    ''', ["6", "32", "64"], 0, "Halving 64 reaches 1 after 6 steps: O(log n).",
        whys={1: "It halves each time, not once.", 2: "It doesn't count down one at a time."}, topic="O(log n): halving")),
    q(2, choice("What is the average cost of `x in my_list` for a list of n items?", ["O(n)", "O(1)", "O(log n)", "O(n²)"], 0,
        "A list is searched item by item.", whys={1: "That's a set or dict.", 2: "That needs a sorted list and binary search.", 3: "Each item is checked once."}, topic="Built-in operation costs")),
    q(2, arrange("Arrange the lines so the program counts every pair of different items in a list of 4 and prints `6`.", ["items = [1, 2, 3, 4]", "pairs = 0", "for i in range(len(items)):", "    for j in range(i + 1, len(items)):", "        pairs += 1", "print(pairs)"],
        "The inner loop starts after i.", expect="6", topic="Nested loops and O(n²)")),
    # ---- Lesson 3: Space complexity
    q(3, output('''
        a = [3, 1, 2]
        b = sorted(a)
        a.reverse()
        print(a, b)
    ''', ["[2, 1, 3] [1, 2, 3]", "[1, 2, 3] [1, 2, 3]", "[3, 2, 1] [1, 2, 3]"], 0, "sorted() makes a copy; reverse() changes a in place.",
        whys={1: "sorted() doesn't change a.", 2: "reverse() reverses the current order, it doesn't sort."}, topic="In place versus copies")),
    q(3, choice("What extra space does `len(set(items)) < len(items)` use?", ["O(n)", "O(1)", "O(log n)", "O(n²)"], 0,
        "The set can hold up to n items: memory traded for speed.", whys={1: "The set grows with the input.", 2: "Nothing is halved.", 3: "One entry per item, not per pair."}, topic="Trading space for time")),
    q(3, error('''
        scores = [7, 3, 9]
        ordered = scores.sort()
        print(ordered[0])
    ''', 2, "sort() works in place and returns None.", raises="TypeError", topic="In place versus copies")),
    # ---- Lesson 4: Linear search
    q(4, output('''
        def search(items, target):
            for i, item in enumerate(items):
                if item == target:
                    return i
            return -1
        print(search(["a", "b", "a"], "a"), search(["a", "b"], "z"))
    ''', ["0 -1", "2 -1", "0 None"], 0, "It returns the first match, or -1 after checking everything.",
        whys={1: "It stops at the first match.", 2: "The function returns -1."}, topic="Writing linear search")),
    q(4, choice("When does linear search do the most work?", ["When the target is last or missing", "When the target is first", "When the list is sorted", "Never: it always takes one step"], 0,
        "It has to check all n items.", whys={1: "That's the best case.", 2: "Order doesn't help linear search.", 3: "It checks items one at a time."}, topic="Cost of linear search")),
    q(4, error('''
        names = ["Ana", "Bo"]
        print(names.index("Bo"))
        print(names.index("Zed"))
    ''', 2, "index raises ValueError for a missing item.", raises="ValueError", topic="Writing linear search")),
    # ---- Lesson 5: Binary search
    q(5, output('''
        items = [3, 8, 15, 23, 42, 57]
        low, high = 0, len(items) - 1
        steps = 0
        while low <= high:
            mid = (low + high) // 2
            steps += 1
            if items[mid] == 42:
                break
            if items[mid] < 42:
                low = mid + 1
            else:
                high = mid - 1
        print(mid, steps)
    ''', ["4 2", "4 3", "5 2"], 0, "mid 2 (15) is too small, then mid 4 is 42.",
        whys={1: "It finds 42 on the second look.", 2: "42 is at index 4."}, topic="How binary search works")),
    q(5, choice("What happens if you binary search an unsorted list?", ["It may give a wrong answer without any error", "Python raises an error", "It sorts the list first", "It always works"], 0,
        "It throws away halves based on order, so it can discard the target.", whys={1: "No error is raised.", 2: "It doesn't sort.", 3: "It relies on sorted data."}, topic="Sorted data")),
    q(5, blanks("Complete the code so it prints `2 [10, 20, 25, 30]`.", '''
        import bisect
        items = [10, 20, 30]
        print(bisect.___(items, 25), end=" ")
        bisect.___(items, 25)
        print(items)
    ''', ["bisect_left", "insort", "index", "append"], ["bisect_left", "insort"], "bisect_left gives the position; insort inserts keeping the order.", expect="2 [10, 20, 25, 30]", topic="The bisect module")),
    # ---- Lesson 6: Sorting algorithms
    q(6, output('''
        items = [4, 2, 5, 1]
        for i in range(len(items) - 1):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
        print(items)
    ''', ["[2, 4, 1, 5]", "[1, 2, 4, 5]", "[2, 4, 5, 1]"], 0, "One bubble pass moves the largest to the end.",
        whys={1: "One pass isn't enough to sort it.", 2: "5 and 1 are swapped too."}, topic="Bubble sort")),
    q(6, output('''
        people = [("Cy", 30), ("Ana", 25), ("Bo", 30)]
        print([name for name, age in sorted(people, key=lambda p: p[1])])
    ''', ["['Ana', 'Cy', 'Bo']", "['Ana', 'Bo', 'Cy']", "['Cy', 'Bo', 'Ana']"], 0, "Sorted by age; Cy and Bo keep their order because the sort is stable.",
        whys={1: "Only the age is compared, so the tie keeps its original order.", 2: "That's descending order."}, topic="sorted(), stability and keys")),
    q(6, choice("Why is merge sort faster than bubble sort on large lists?", ["It is O(n log n) instead of O(n²)", "It uses no extra memory", "It only works on numbers", "It skips half the items"], 0,
        "Splitting in half gives log n levels of n work each.", whys={1: "Merge sort needs O(n) extra space.", 2: "It works on anything comparable.", 3: "It sorts every item."}, topic="Merge sort")),
    # ---- Lesson 7: Stacks
    q(7, output('''
        stack = []
        for word in ["a", "b", "c"]:
            stack.append(word)
        stack.pop()
        stack.append("d")
        print(stack.pop(), stack)
    ''', ["d ['a', 'b']", "c ['a', 'b', 'd']", "a ['b', 'd']"], 0, "The last item pushed is popped first.",
        whys={1: "c was already popped.", 2: "A stack takes from the top, not the bottom."}, topic="Last in, first out")),
    q(7, error('''
        history = ["open"]
        history.pop()
        last = history[-1]
    ''', 2, "The stack is empty, so there's no top item.", raises="IndexError", topic="Stack operations")),
    q(7, match([["Undo button", "Pop the latest action"], ["Bracket checking", "Push openers, pop on closers"], ["Reversing", "Push everything, then pop everything"], ["Function calls", "The call stack"]],
        prompt="Match each use to how a stack helps.", topic="Uses of stacks")),
    # ---- Lesson 8: Queues
    q(8, output('''
        from collections import deque
        q = deque(["Ana", "Bo"])
        q.append("Cy")
        q.popleft()
        q.append("Dee")
        print(list(q))
    ''', ["['Bo', 'Cy', 'Dee']", "['Ana', 'Bo', 'Cy']", "['Ana', 'Cy', 'Dee']"], 0, "Ana leaves from the front; Cy and Dee join the back.",
        whys={1: "popleft removed Ana.", 2: "The front item leaves first."}, topic="First in, first out")),
    q(8, output('''
        import heapq
        jobs = []
        for job in [(3, "c"), (1, "a"), (2, "b")]:
            heapq.heappush(jobs, job)
        print(heapq.heappop(jobs)[1], len(jobs))
    ''', ["a 2", "c 2", "a 3"], 0, "heappop gives the smallest priority.",
        whys={1: "It's not first in, first out.", 2: "heappop removes the item."}, topic="Priority queues with heapq")),
    q(8, choice("Why use `deque.popleft()` instead of `list.pop(0)` for a queue?", ["popleft is O(1); pop(0) is O(n)", "pop(0) doesn't exist", "popleft sorts the queue", "There is no difference"], 0,
        "pop(0) shifts every other item.", whys={1: "It exists but is slow.", 2: "Neither sorts.", 3: "Speed differs."}, topic="collections.deque")),
    # ---- Lesson 9: Linked lists
    q(9, output('''
        class Node:
            def __init__(self, value, next=None):
                self.value = value
                self.next = next
        head = Node(1, Node(2, Node(3)))
        head = Node(0, head)
        values = []
        while head:
            values.append(head.value)
            head = head.next
        print(values)
    ''', ["[0, 1, 2, 3]", "[1, 2, 3, 0]", "[1, 2, 3]"], 0, "The new node becomes the head, in front of the rest.",
        whys={1: "It's added at the front.", 2: "The new head is visited first."}, topic="Inserting and removing")),
    q(9, choice("What does reading the 1000th item of a linked list cost?", ["O(n): follow the links one by one", "O(1)", "O(log n)", "Nothing: it's stored at the head"], 0,
        "There's no index to jump to.", whys={1: "That's a Python list.", 2: "There's no halving.", 3: "Only the first node is at the head."}, topic="Linked lists versus Python lists")),
    q(9, error('''
        class Node:
            def __init__(self, value, next=None):
                self.value = value
                self.next = next
        head = Node("a")
        print(head.next.value)
    ''', 5, "head.next is None, which has no value.", raises="AttributeError", topic="Traversing a list")),
    # ---- Lesson 10: Trees
    q(10, output('''
        class T:
            def __init__(self, v, left=None, right=None):
                self.v, self.left, self.right = v, left, right
        def pre(n):
            return [n.v] + pre(n.left) + pre(n.right) if n else []
        print(pre(T(1, T(2, T(4)), T(3))))
    ''', ["[1, 2, 4, 3]", "[4, 2, 1, 3]", "[4, 2, 3, 1]"], 0, "Pre-order visits the node, then left, then right.",
        whys={1: "That's in-order.", 2: "That's post-order."}, topic="Tree traversal")),
    q(10, choice("In a binary search tree, where does a value bigger than the root go?", ["Into the right subtree", "Into the left subtree", "It becomes the new root", "Anywhere"], 0,
        "Smaller goes left, bigger goes right.", whys={1: "Left is for smaller values.", 2: "The root stays the same.", 3: "The BST rule decides."}, topic="Binary search trees")),
    q(10, output('''
        folders = {"a": {"b": {}, "c": {"d": {}}}}
        def depth(f):
            return 1 + max([depth(c) for c in f.values()], default=0)
        print(depth(folders))
    ''', ["4", "3", "2"], 0, "Four levels: the outer dict, a, c and d.",
        whys={1: "Count the outer dictionary too.", 2: "d is nested inside c."}, topic="Nested data as trees")),
    # ---- Lesson 11: Hash tables
    q(11, output('''
        buckets = [[] for _ in range(3)]
        for key in [4, 7, 9, 10]:
            buckets[key % 3].append(key)
        print(buckets)
    ''', ["[[9], [4, 7, 10], []]", "[[4], [7], [9, 10]]", "[[9], [4, 10], [7]]"], 0, "4, 7 and 10 all leave remainder 1: collisions.",
        whys={1: "The bucket is key % 3.", 2: "7 % 3 is 1."}, topic="Buckets and collisions")),
    q(11, error('''
        seen = set()
        seen.add((1, 2))
        seen.add([3, 4])
    ''', 2, "Lists are mutable, so they can't be hashed.", raises="TypeError", topic="Hashable keys")),
    q(11, choice("Why is looking up a key in a dict O(1) on average?", ["The key's hash points straight to its bucket", "Dicts are sorted", "Dicts are small", "Python checks every key very fast"], 0,
        "Hashing avoids searching.", whys={1: "Dicts keep insertion order, not sorted order.", 2: "Size doesn't matter.", 3: "That would be O(n)."}, topic="What hashing is")),
    # ---- Lesson 12: Graph fundamentals
    q(12, output('''
        from collections import deque
        g = {"A": ["B", "C"], "B": ["D"], "C": ["D", "E"], "D": [], "E": []}
        seen, q, order = {"A"}, deque(["A"]), []
        while q:
            v = q.popleft()
            order.append(v)
            for n in g[v]:
                if n not in seen:
                    seen.add(n)
                    q.append(n)
        print("".join(order))
    ''', ["ABCDE", "ABDCE", "ACEBD"], 0, "BFS visits A, then B and C, then D and E.",
        whys={1: "That's depth-first order.", 2: "Neighbours are visited in list order."}, topic="Breadth-first search")),
    q(12, choice("Which search gives the route with the fewest edges in an unweighted graph?", ["Breadth-first search", "Depth-first search", "Binary search", "Linear search"], 0,
        "BFS reaches vertices in order of distance.", whys={1: "DFS may find a longer route first.", 2: "That's for sorted lists.", 3: "That's for lists."}, topic="Shortest paths in unweighted graphs")),
    q(12, blanks("Complete the code so the undirected graph prints `['A', 'C']`.", '''
        graph = {}
        for a, b in [("A", "B"), ("B", "C")]:
            graph.___(a, []).append(b)
            graph.setdefault(b, []).___(a)
        print(graph["B"])
    ''', ["setdefault", "append", "get", "add"], ["setdefault", "append"], "Each edge is stored at both ends.", expect="['A', 'C']", topic="Adjacency lists")),
    # ---- Lesson 13: Recursion
    q(13, output('''
        calls = 0
        memo = {}
        def fib(n):
            global calls
            calls += 1
            if n < 2:
                return n
            if n not in memo:
                memo[n] = fib(n - 1) + fib(n - 2)
            return memo[n]
        print(fib(10), len(memo))
    ''', ["55 9", "55 10", "89 9"], 0, "fib(10) is 55; values 2 to 10 are stored.",
        whys={1: "fib(0) and fib(1) are base cases and aren't stored.", 2: "fib(10) is 55."}, topic="Memoization")),
    q(13, choice("What does a backtracking search do after exploring a choice?", ["Undoes the choice before trying the next", "Keeps every choice forever", "Sorts the choices", "Stops at the first choice"], 0,
        "Choose, explore, un-choose.", whys={1: "Choices must be undone.", 2: "Sorting isn't part of it.", 3: "It tries every option that might work."}, topic="Backtracking")),
    q(13, error('''
        def total(items):
            return items[0] + total(items[1:])
        print(total([1, 2, 3]))
    ''', 1, "With no base case, total([]) tries items[0] on an empty list.", raises="IndexError", topic="Recursion recap")),
    q(13, arrange("Arrange the lines so the program finds the largest item by divide and conquer and prints `8`.", ["def biggest(items):", "    if len(items) == 1:", "        return items[0]", "    mid = len(items) // 2", "    return max(biggest(items[:mid]), biggest(items[mid:]))", "print(biggest([5, 8, 2, 7]))"],
        "Base case, split, combine.", expect="8", topic="Divide and conquer")),
]

TESTRULES = ["Use only what Modules 1 to 15 taught: everything up to advanced Python, plus Big O, searching, sorting, stacks, queues, linked lists, trees, hash tables, graphs and recursion.",
             "Use the class, function and file names given: the tests call them directly.",
             "Spelling, spaces and capital letters in the output must match exactly."]

T1 = r'''LINES = ["Ana 31:20", "Bo 29:05", "bad", "Cy 29:05", "Dee 35:40", "Eve 27:58", "Fin 3x:00", "Gus 28:61"]


def parse(line):
    """Return (name, seconds) for a line like 'Ana 31:20', or None if it is not valid."""
    parts = line.split()
    if len(parts) != 2:
        return None
    name, time = parts
    minutes, colon, seconds = time.partition(":")
    if not (colon and minutes.isdigit() and seconds.isdigit() and len(seconds) == 2 and int(seconds) < 60):
        return None
    return name, int(minutes) * 60 + int(seconds)


def merge_sort(items, key):
    """Return a new list sorted by key(item), keeping equal items in their original order."""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    return merged + left[i:] + right[j:]


def count_faster(times, limit):
    """Count the times (sorted, smallest first) that are less than limit, using binary search."""
    low, high = 0, len(times)
    while low < high:
        mid = (low + high) // 2
        if times[mid] < limit:
            low = mid + 1
        else:
            high = mid
    return low


def clock(seconds):
    """Turn seconds into M:SS."""
    return f"{seconds // 60}:{seconds % 60:02d}"


runners = []
for line in LINES:
    runner = parse(line)
    if runner is None:
        print("Skipped:", line)
    else:
        runners.append(runner)
ranked = merge_sort(runners, key=lambda r: (r[1], r[0]))
for place, (name, seconds) in enumerate(ranked, start=1):
    print(f"{place}. {name} {clock(seconds)}")
times = [seconds for _, seconds in ranked]
for limit in ["30:00", "29:05", "40:00"]:
    print(f"Under {limit}: {count_faster(times, parse('x ' + limit)[1])}")'''
T2 = r'''import heapq
from collections import deque

ROADS = [("Depot", "Mill"), ("Mill", "Farm"), ("Depot", "Bridge"), ("Bridge", "Farm"), ("Farm", "Lake"), ("Castle", "Tower")]
# (priority, place, item): priority 1 is the most urgent
ORDERS = [(2, "Lake", "fish food"), (1, "Farm", "seeds"), (3, "Tower", "flags"), (1, "Mill", "flour"), (2, "Depot", "boxes")]


def build_graph(roads):
    """Return an adjacency list (dict of lists) for two-way roads."""
    graph = {}
    for a, b in roads:
        graph.setdefault(a, []).append(b)
        graph.setdefault(b, []).append(a)
    return graph


def shortest_route(graph, start, goal):
    """Return the list of places on a route with the fewest roads, or None."""
    parent = {start: None}
    queue = deque([start])
    while queue:
        place = queue.popleft()
        if place == goal:
            route = []
            while place is not None:
                route.append(place)
                place = parent[place]
            return route[::-1]
        for nxt in graph.get(place, []):
            if nxt not in parent:
                parent[nxt] = place
                queue.append(nxt)
    return None


def plan(graph, orders, start="Depot"):
    """Deliver the orders most urgent first (ties in the order given) and return how many were delivered."""
    heap = []
    for number, (priority, place, item) in enumerate(orders):
        heapq.heappush(heap, (priority, number, place, item))
    delivered = 0
    while heap:
        priority, _, place, item = heapq.heappop(heap)
        route = shortest_route(graph, start, place)
        if route is None:
            print(f"{item} (priority {priority}): no route to {place}")
            continue
        roads = len(route) - 1
        print(f"{item} (priority {priority}): {' -> '.join(route)} ({roads} road{'' if roads == 1 else 's'})")
        delivered += 1
    return delivered


GRAPH = build_graph(ROADS)
done = plan(GRAPH, ORDERS)
print(f"Delivered {done} of {len(ORDERS)} orders")'''
T3_FIXED = r'''from collections import deque


class Stack:
    """A last-in, first-out stack."""

    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop()

    def is_empty(self):
        return not self.items


def balanced(text):
    """Return True if every ( and [ is closed in the right order."""
    pairs = {")": "(", "]": "["}
    stack = Stack()
    for ch in text:
        if ch in "([":
            stack.push(ch)
        elif ch in pairs:
            if stack.is_empty() or stack.pop() != pairs[ch]:
                return False
    return stack.is_empty()


def binary_search(items, target):
    """Return the index of target in the sorted list, or -1."""
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def reachable(graph, start):
    """Return the sorted list of places reachable from start (breadth-first)."""
    seen = {start}
    queue = deque([start])
    while queue:
        place = queue.popleft()
        for nxt in graph[place]:
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return sorted(seen)


print(balanced("([])"), balanced("(]"), balanced("(("))
print(binary_search([2, 4, 6, 8, 10], 10), binary_search([2, 4, 6, 8, 10], 5))
print(reachable({"A": ["B"], "B": ["A", "C"], "C": ["B", "D"], "D": ["C"], "E": []}, "A"))'''

T3_BROKEN = (T3_FIXED.replace("    return stack.is_empty()\n", "    return True\n")
             .replace("    while low <= high:\n", "    while low < high:\n")
             .replace("        for nxt in graph[place]:\n", "        for nxt in graph[start]:\n"))
assert T3_BROKEN.count("return True\n") == 1 and "while low < high" in T3_BROKEN and "graph[start]" in T3_BROKEN

RACE = 'LINES = ["Ana 31:20", "Bo 29:05", "bad", "Cy 29:05", "Dee 35:40", "Eve 27:58", "Fin 3x:00", "Gus 28:61"]\n'
NETWORK = ('ROADS = [("Depot", "Mill"), ("Mill", "Farm"), ("Depot", "Bridge"), ("Bridge", "Farm"), ("Farm", "Lake"), ("Castle", "Tower")]\n'
           '# (priority, place, item): priority 1 is the most urgent\n'
           'ORDERS = [(2, "Lake", "fish food"), (1, "Farm", "seeds"), (3, "Tower", "flags"), (1, "Mill", "flour"), (2, "Depot", "boxes")]\n')

TEST = [
    task("advanced", "Race results", "Each line of LINES is `NAME M:SS`. Write `parse(line)` returning `(name, seconds)`, or None unless the line has exactly two parts and the time is minutes, a colon and exactly two digits of seconds below 60. Write your own **stable** `merge_sort(items, key)` that returns a new list, and `count_faster(times, limit)` that counts, by **binary search** on a sorted list of seconds, how many times are less than limit. Print the skipped lines, the results ranked by time (ties by name) as `PLACE. NAME M:SS`, and how many runners were under each of `30:00`, `29:05` and `40:00`:\n\n```\nSkipped: bad\nSkipped: Fin 3x:00\nSkipped: Gus 28:61\n1. Eve 27:58\n2. Bo 29:05\n3. Cy 29:05\n4. Ana 31:20\n5. Dee 35:40\nUnder 30:00: 3\nUnder 29:05: 1\nUnder 40:00: 5\n```",
         requirements=["Don't use sorted(), sort(), min(), max() or bisect.", "Define parse, merge_sort and count_faster."], constraints=TESTRULES,
         starter=RACE, solution=T1,
         out="Skipped: bad\nSkipped: Fin 3x:00\nSkipped: Gus 28:61\n1. Eve 27:58\n2. Bo 29:05\n3. Cy 29:05\n4. Ana 31:20\n5. Dee 35:40\nUnder 30:00: 3\nUnder 29:05: 1\nUnder 40:00: 5",
         tests=[T("parse", "[parse('Zed 0:05'), parse('Zed 12:5'), parse('Zed 12:60'), parse('Zed 1205'), parse('Zed 1:00 x'), parse('Zed a:10')]", [["Zed", 5], None, None, None, None, None], hidden=True),
                T("stable sort", "[merge_sort([('b', 2), ('a', 1), ('c', 2), ('d', 1)], key=lambda p: p[1]), merge_sort([], key=abs), merge_sort([3, -1, 2], key=abs)]", [[["a", 1], ["d", 1], ["b", 2], ["c", 2]], [], [-1, 2, 3]], hidden=True),
                T("count_faster", "[count_faster([1, 3, 3, 5], 3), count_faster([1, 3, 3, 5], 4), count_faster([], 9), count_faster(list(range(1000)), 999)]", [1, 3, 0, 999], hidden=True),
                T("no shortcuts", "_calls('sorted') == 0 and '.sort(' not in _SOURCE and 'bisect' not in _SOURCE and _calls('min') == 0 and _calls('max') == 0", True, hidden=True)],
         hints=["Compare key(left[i]) <= key(right[j]) so equal items keep their order.", "count_faster is the 'insert position' search: keep low < high and set high = mid when times[mid] >= limit."]),
    task("advanced", "Delivery planner", "Write `build_graph(roads)` returning an adjacency list for two-way roads, `shortest_route(graph, start, goal)` returning the list of places on a route with the fewest roads (breadth-first search) or None, and `plan(graph, orders, start=\"Depot\")` that pushes every order onto a **heapq** priority queue (lower number first; ties in the order given), delivers them one by one printing `ITEM (priority P): A -> B (N roads)` (`1 road`) or `ITEM (priority P): no route to PLACE`, and returns how many were delivered. Then print the total:\n\n```\nseeds (priority 1): Depot -> Mill -> Farm (2 roads)\nflour (priority 1): Depot -> Mill (1 road)\nfish food (priority 2): Depot -> Mill -> Farm -> Lake (3 roads)\nboxes (priority 2): Depot (0 roads)\nflags (priority 3): no route to Tower\nDelivered 4 of 5 orders\n```",
         requirements=["Use collections.deque for the search and heapq for the orders.", "Define build_graph, shortest_route and plan."], constraints=TESTRULES,
         starter="import heapq\nfrom collections import deque\n\n" + NETWORK, solution=T2,
         out="seeds (priority 1): Depot -> Mill -> Farm (2 roads)\nflour (priority 1): Depot -> Mill (1 road)\nfish food (priority 2): Depot -> Mill -> Farm -> Lake (3 roads)\nboxes (priority 2): Depot (0 roads)\nflags (priority 3): no route to Tower\nDelivered 4 of 5 orders",
         tests=[T("graph", "build_graph([('a', 'b'), ('b', 'c')])", {"a": ["b"], "b": ["a", "c"], "c": ["b"]}, hidden=True),
                T("routes", "(lambda g: [shortest_route(g, 'Lake', 'Bridge'), shortest_route(g, 'Mill', 'Mill'), shortest_route(g, 'Depot', 'Nowhere'), shortest_route(g, 'Tower', 'Castle')])(build_graph(ROADS))",
                  [["Lake", "Farm", "Bridge"], ["Mill"], None, ["Tower", "Castle"]], hidden=True),
                T("plan", "(lambda g: output_of(lambda: print(plan(g, [(5, 'Farm', 'x'), (5, 'Lake', 'y'), (1, 'Bridge', 'z')], start='Bridge'))))(build_graph(ROADS))",
                  "z (priority 1): Bridge (0 roads)\nx (priority 5): Bridge -> Farm (1 road)\ny (priority 5): Bridge -> Farm -> Lake (2 roads)\n3", hidden=True),
                T("tools", "_calls('heappush') >= 1 and _calls('heappop') >= 1 and _calls('popleft') >= 1", True, hidden=True)],
         hints=["Push (priority, number, place, item) so ties are broken by the order number.", "Keep a parent dictionary in the search, then walk back from the goal and reverse."]),
    task("advanced", "Repair the data structures", "This program has a `Stack` class used by `balanced`, a `binary_search` and a breadth-first `reachable`. It has three bugs: `balanced` says unclosed brackets are fine, `binary_search` misses the last item in the search range, and `reachable` only ever looks at the start's neighbours. Fix it so it prints:\n\n```\nTrue False False\n4 -1\n['A', 'B', 'C', 'D']\n```",
         requirements=["Fix every bug; keep the class and the three functions."], constraints=TESTRULES,
         starter=T3_BROKEN + "\n", solution=T3_FIXED,
         out="True False False\n4 -1\n['A', 'B', 'C', 'D']",
         tests=[T("balanced", "[balanced(''), balanced('[('), balanced('([)]'), balanced('a[b(c)d]e')]", [True, False, False, True], hidden=True),
                T("binary search", "[binary_search([5], 5), binary_search([1, 3], 3), binary_search([1, 3], 1), binary_search([], 4), binary_search(list(range(0, 100, 2)), 98)]", [0, 1, 0, -1, 49], hidden=True),
                T("reachable", "[reachable({1: [2], 2: [3], 3: [4], 4: []}, 1), reachable({'x': []}, 'x')]", [[1, 2, 3, 4], ["x"]], hidden=True),
                T("stack", "(lambda s: (s.push(1), s.push(2), [s.pop(), s.is_empty(), s.pop(), s.is_empty()])[2])(Stack())", [2, False, 1, True], hidden=True)],
         hints=["Try balanced('((') by hand: what should be left on the stack?", "A range of one item still needs checking; and each place's own neighbours must be explored."]),
]

VIZ = r'''"""viz.py: a text-based algorithm visualizer that shows sorting and searching step by step."""
import json
from dataclasses import dataclass
from pathlib import Path

DATA_FILE = "viz.json"
SAMPLE = [5, 3, 8, 1, 9, 2]
COMPLEXITY = {"bubble": "O(n²)", "insertion": "O(n²)", "selection": "O(n²)", "merge": "O(n log n)"}
HELP = "Commands: data N N ..., show, sort bubble|insertion|selection|merge, search linear|binary N, compare, history, save, help, quit"


@dataclass
class Stats:
    """Counts the work an algorithm does."""
    comparisons: int = 0
    moves: int = 0


def fmt(values: list) -> str:
    """Return the values as one line separated by spaces."""
    return " ".join(str(v) for v in values)


def bars(values: list) -> list:
    """Return one bar line per value, like '  5 | #####'."""
    return [f"{v:>3} | {'#' * v}" for v in values]


def bubble_sort(values: list, stats: Stats):
    """Yield the list after each pass of bubble sort, stopping early when a pass makes no swaps."""
    items = list(values)
    for end in range(len(items) - 1, 0, -1):
        swapped = False
        for i in range(end):
            stats.comparisons += 1
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
                stats.moves += 1
                swapped = True
        yield list(items)
        # No swaps means the list is already sorted, so stop early
        if not swapped:
            break


def insertion_sort(values: list, stats: Stats):
    """Yield the list after each item is inserted into the sorted part."""
    items = list(values)
    for i in range(1, len(items)):
        current = items[i]
        j = i - 1
        while j >= 0:
            stats.comparisons += 1
            if items[j] <= current:
                break
            items[j + 1] = items[j]
            stats.moves += 1
            j -= 1
        items[j + 1] = current
        yield list(items)


def selection_sort(values: list, stats: Stats):
    """Yield the list after each smallest remaining item is swapped into place."""
    items = list(values)
    for i in range(len(items) - 1):
        smallest = i
        for j in range(i + 1, len(items)):
            stats.comparisons += 1
            if items[j] < items[smallest]:
                smallest = j
        if smallest != i:
            items[i], items[smallest] = items[smallest], items[i]
            stats.moves += 1
        yield list(items)


def merge_sort(values: list, stats: Stats):
    """Yield the list after each round of bottom-up merge sort (runs of 1, 2, 4, ...)."""
    items = list(values)
    width = 1
    while width < len(items):
        for low in range(0, len(items), 2 * width):
            mid = min(low + width, len(items))
            high = min(low + 2 * width, len(items))
            left, right = items[low:mid], items[mid:high]
            merged = []
            i = j = 0
            # Take the smaller front item until one side runs out
            while i < len(left) and j < len(right):
                stats.comparisons += 1
                if left[i] <= right[j]:
                    merged.append(left[i])
                    i += 1
                else:
                    merged.append(right[j])
                    j += 1
            merged += left[i:] + right[j:]
            items[low:high] = merged
            stats.moves += len(merged)
        yield list(items)
        width *= 2


SORTS = {"bubble": bubble_sort, "insertion": insertion_sort, "selection": selection_sort, "merge": merge_sort}


def linear_search(values: list, target: int) -> tuple:
    """Return (index or -1, step lines) for a linear search."""
    steps = []
    for i, v in enumerate(values):
        steps.append(f"check index {i}: {v}")
        if v == target:
            return i, steps
    return -1, steps


def binary_search(values: list, target: int) -> tuple:
    """Return (index or -1, step lines) for a binary search on a sorted list."""
    steps = []
    low, high = 0, len(values) - 1
    while low <= high:
        mid = (low + high) // 2
        value = values[mid]
        if value == target:
            steps.append(f"low {low}, high {high}, mid {mid}: {value} found")
            return mid, steps
        if value < target:
            steps.append(f"low {low}, high {high}, mid {mid}: {value} < {target}, go right")
            low = mid + 1
        else:
            steps.append(f"low {low}, high {high}, mid {mid}: {value} > {target}, go left")
            high = mid - 1
    return -1, steps


class Visualizer:
    """Holds the current data and a history of runs."""

    def __init__(self, data: list = None):
        """Start with the given data (or the sample data) and no history."""
        self.data = list(data) if data else list(SAMPLE)
        self.history = []

    def set_data(self, words: list) -> str:
        """Replace the data from text values; raise ValueError for bad input."""
        if not 2 <= len(words) <= 15:
            raise ValueError("Give between 2 and 15 values")
        if not all(w.isdigit() and 1 <= int(w) <= 30 for w in words):
            raise ValueError("Values must be whole numbers from 1 to 30")
        self.data = [int(w) for w in words]
        return f"Data set: {fmt(self.data)}"

    def sort_lines(self, name: str) -> list:
        """Run a sort and return its steps and summary; the data itself is not changed."""
        if name not in SORTS:
            raise ValueError(f"Unknown sort: {name} (choose {', '.join(SORTS)})")
        stats = Stats()
        lines = [f"start: {fmt(self.data)}"]
        for number, state in enumerate(SORTS[name](self.data, stats), start=1):
            lines.append(f"step {number}: {fmt(state)}")
        lines.append(f"{name} sort: {stats.comparisons} comparisons, {stats.moves} moves")
        self.history.append(f"{name} sort on {len(self.data)} values: {stats.comparisons} comparisons")
        return lines

    def search_lines(self, kind: str, target: int) -> list:
        """Run a linear or binary search and return its steps and result."""
        if kind == "linear":
            values, lines = self.data, []
        else:
            values = sorted(self.data)
            lines = [f"sorted: {fmt(values)}"]
        search = linear_search if kind == "linear" else binary_search
        index, steps = search(values, target)
        lines += steps
        where = "" if kind == "linear" else " of the sorted data"
        if index == -1:
            lines.append(f"{target} not found after {len(steps)} checks")
        else:
            lines.append(f"Found {target} at index {index}{where} after {len(steps)} checks")
        self.history.append(f"{kind} search for {target}: {len(steps)} checks")
        return lines

    def compare_lines(self) -> list:
        """Return a table comparing every sort on the current data."""
        lines = [f"{'Algorithm':<10} {'Big O':<11} {'Comparisons':>11} {'Moves':>6}"]
        results = {}
        for name, sort in SORTS.items():
            stats = Stats()
            for _ in sort(self.data, stats):
                pass
            results[name] = stats.comparisons
            lines.append(f"{name:<10} {COMPLEXITY[name]:<11} {stats.comparisons:>11} {stats.moves:>6}")
        lines.append(f"Fewest comparisons: {min(results, key=results.get)}")
        return lines

    def history_lines(self) -> list:
        """Return the numbered history, or a message if it is empty."""
        if not self.history:
            return ["No runs yet"]
        return [f"{i}. {entry}" for i, entry in enumerate(self.history, start=1)]

    def save(self, filename: str = DATA_FILE) -> None:
        """Write the data and history to a JSON file."""
        Path(filename).write_text(json.dumps({"data": self.data, "history": self.history}, indent=2), encoding="utf-8")

    def load(self, filename: str = DATA_FILE) -> bool:
        """Read the data and history from a JSON file; return False if there is none."""
        path = Path(filename)
        if not path.exists():
            return False
        saved = json.loads(path.read_text(encoding="utf-8"))
        self.data = saved["data"]
        self.history = saved["history"]
        return True


def main() -> None:
    """Run the command loop."""
    viz = Visualizer()
    print("=== ALGORITHM VISUALIZER ===")
    # Carry on from the last saved session if there is one
    if viz.load():
        print(f"Loaded {len(viz.data)} values and {len(viz.history)} runs")
    else:
        print(f"Using sample data: {fmt(viz.data)}")
    print(HELP)
    while True:
        words = input("> ").split()
        if not words:
            continue
        command, args = words[0].lower(), words[1:]
        if command == "quit":
            print("Goodbye!")
            break
        try:
            # Each command prints a list of lines, or a ValueError message
            if command == "data":
                print(viz.set_data(args))
            elif command == "show" and not args:
                print("\n".join(bars(viz.data)))
            elif command == "sort" and len(args) == 1:
                print("\n".join(viz.sort_lines(args[0].lower())))
            elif command == "search":
                if len(args) != 2 or args[0].lower() not in ("linear", "binary"):
                    print("Usage: search linear|binary NUMBER")
                elif not args[1].isdigit():
                    print(f"Invalid number: {args[1]}")
                else:
                    print("\n".join(viz.search_lines(args[0].lower(), int(args[1]))))
            elif command == "compare" and not args:
                print("\n".join(viz.compare_lines()))
            elif command == "history" and not args:
                print("\n".join(viz.history_lines()))
            elif command == "save" and not args:
                viz.save()
                print(f"Saved to {DATA_FILE}")
            elif command == "help":
                print(HELP)
            else:
                print("Unknown command (type help)")
        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()'''

HELP = "Commands: data N N ..., show, sort bubble|insertion|selection|merge, search linear|binary N, compare, history, save, help, quit"
HEAD = ["=== ALGORITHM VISUALIZER ===", "Using sample data: 5 3 8 1 9 2", HELP]
RESET = "(__import__('os').remove('viz.json') if __import__('os').path.exists('viz.json') else None)"

ISGEN = "__import__('inspect').isgeneratorfunction"

SESSION = "history\nshow\nsort bubble\nsort merge\nsort quick\nsearch linear 9\nsearch binary 9\nsearch binary 4\nsearch jump 3\ncompare\ndata 4 99 1\ndata 7 2 6\nSORT SELECTION\nhistory\nsave\ndance\nquit\n"


def lines_after(session, start=3):
    """Test expression: delete the saved file, run a session and return its lines from `start`."""
    return f"({RESET}, run_program({session!r}))[1].split(chr(10))[{start}:]"


PROJECT = project(
    "Algorithm visualizer",
    "Build a text-based algorithm visualizer that shows four sorting algorithms and two searches working step by step on a small list of numbers, counts their comparisons, compares them side by side, keeps a history of runs and saves it to a JSON file. It brings Module 15 together: Big O, linear and binary search, bubble, insertion, selection and merge sort written as generators, and dictionaries of functions.",
    objectives=[
        "Write sorting algorithms as generators that yield each step.",
        "Count comparisons and moves to see Big O in action.",
        "Trace linear and binary search one check at a time.",
        "Organise a program around a class, a dataclass and a dictionary of functions, and save state as JSON.",
    ],
    requirements=[
        "Starts with a docstring and has at least three comments; every class and function has a docstring.",
        "Imports `json`, `dataclass` and `Path`. Constants: `DATA_FILE = \"viz.json\"`, `SAMPLE = [5, 3, 8, 1, 9, 2]`, `COMPLEXITY` (bubble, insertion and selection `O(n²)`, merge `O(n log n)`) and `HELP`, the help line shown below.",
        "`Stats` is a dataclass with `comparisons` and `moves`, both 0 by default. `fmt(values)` joins the values with spaces; `bars(values)` returns one line per value: the value right-aligned in 3 characters, ` | ` and that many `#`.",
        "`bubble_sort`, `insertion_sort`, `selection_sort` and `merge_sort` each take `(values, stats)`, never change `values`, and are **generators** that yield a copy of the list after each step: each bubble pass (stopping after a pass with no swaps), each insertion, each selection position (`n - 1` steps) and each bottom-up merge round (runs of 1, 2, 4...). Every comparison of two items adds 1 to `stats.comparisons`; a swap, a shift or (in merge sort) each item written back adds 1 to `stats.moves`. `SORTS` maps the four names to the functions, in that order.",
        "`linear_search(values, target)` and `binary_search(values, target)` return `(index or -1, steps)`: the steps are `check index I: V`, and `low L, high H, mid M: V found` / `V < T, go right` / `V > T, go left`.",
        "`Visualizer(data=None)` has `data` (a copy of data, or of SAMPLE) and `history` (a list). `set_data(words)` needs 2 to 15 words that are whole numbers from 1 to 30 (otherwise ValueError `Give between 2 and 15 values` or `Values must be whole numbers from 1 to 30`) and returns `Data set: ...`. `sort_lines(name)` (ValueError `Unknown sort: NAME (choose bubble, insertion, selection, merge)`), `search_lines(kind, target)`, `compare_lines()` and `history_lines()` return lists of lines as shown. Sorts and searches add `NAME sort on N values: C comparisons` or `KIND search for T: N checks` to the history. `save(filename)` writes `{\"data\": ..., \"history\": ...}` with indent=2; `load(filename)` reads it and returns True, or returns False without a file.",
        "A binary search runs on a sorted copy, shown first as `sorted: ...`. The result line is `Found T at index I after N checks` (adding ` of the sorted data` for binary search) or `T not found after N checks`. The compare table has the columns `Algorithm` (10 wide), `Big O` (11 wide), `Comparisons` (right-aligned, 11 wide) and `Moves` (right-aligned, 6 wide), separated by single spaces, then `Fewest comparisons: NAME` (the first on a tie).",
        "`main()` prints `=== ALGORITHM VISUALIZER ===`, then `Loaded N values and R runs` or `Using sample data: ...`, then the help line, and reads commands after `> ` until `quit` (`Goodbye!`). Blank lines are ignored and command words are not case-sensitive. `search` needs `linear` or `binary` and a number (`Usage: search linear|binary NUMBER`, `Invalid number: X`); ValueError messages are printed as they are; anything else prints `Unknown command (type help)`. `save` prints `Saved to viz.json`. The menu starts only through `if __name__ == \"__main__\": main()`.",
    ],
    features=[
        "Bar charts of the current data.",
        "Four sorting algorithms shown step by step with comparison and move counts.",
        "Linear and binary search traced one check at a time.",
        "A comparison table with Big O, a history of runs, and saving to viz.json.",
    ],
    steps=[
        "Create `viz.py` with the docstring, imports, constants, Stats, fmt and bars.",
        "Write bubble_sort as a generator and try it: `for state in bubble_sort([3, 1, 2], Stats()): print(state)`.",
        "Write the other three sorts the same way, then build SORTS.",
        "Write linear_search and binary_search returning their step lines.",
        "Write the Visualizer class, testing each method in a few lines.",
        "Write the command loop in main(), then finish with `if __name__ == \"__main__\": main()`.",
        "Delete viz.json, run the sample session and compare every line.",
    ],
    expected=D('''
        === ALGORITHM VISUALIZER ===
        Using sample data: 5 3 8 1 9 2
        Commands: data N N ..., show, sort bubble|insertion|selection|merge, search linear|binary N, compare, history, save, help, quit
        > history
        No runs yet
        > show
          5 | #####
          3 | ###
          8 | ########
          1 | #
          9 | #########
          2 | ##
        > sort bubble
        start: 5 3 8 1 9 2
        step 1: 3 5 1 8 2 9
        step 2: 3 1 5 2 8 9
        step 3: 1 3 2 5 8 9
        step 4: 1 2 3 5 8 9
        step 5: 1 2 3 5 8 9
        bubble sort: 15 comparisons, 8 moves
        > sort merge
        start: 5 3 8 1 9 2
        step 1: 3 5 1 8 2 9
        step 2: 1 3 5 8 2 9
        step 3: 1 2 3 5 8 9
        merge sort: 11 comparisons, 18 moves
        > sort quick
        Unknown sort: quick (choose bubble, insertion, selection, merge)
        > search linear 9
        check index 0: 5
        check index 1: 3
        check index 2: 8
        check index 3: 1
        check index 4: 9
        Found 9 at index 4 after 5 checks
        > search binary 9
        sorted: 1 2 3 5 8 9
        low 0, high 5, mid 2: 3 < 9, go right
        low 3, high 5, mid 4: 8 < 9, go right
        low 5, high 5, mid 5: 9 found
        Found 9 at index 5 of the sorted data after 3 checks
        > search binary 4
        sorted: 1 2 3 5 8 9
        low 0, high 5, mid 2: 3 < 4, go right
        low 3, high 5, mid 4: 8 > 4, go left
        low 3, high 3, mid 3: 5 > 4, go left
        4 not found after 3 checks
        > search jump 3
        Usage: search linear|binary NUMBER
        > compare
        Algorithm  Big O       Comparisons  Moves
        bubble     O(n²)                15      8
        insertion  O(n²)                11      8
        selection  O(n²)                15      4
        merge      O(n log n)           11     18
        Fewest comparisons: insertion
        > data 4 99 1
        Values must be whole numbers from 1 to 30
        > data 7 2 6
        Data set: 7 2 6
        > SORT SELECTION
        start: 7 2 6
        step 1: 2 7 6
        step 2: 2 6 7
        selection sort: 3 comparisons, 2 moves
        > history
        1. bubble sort on 6 values: 15 comparisons
        2. merge sort on 6 values: 11 comparisons
        3. linear search for 9: 5 checks
        4. binary search for 9: 3 checks
        5. binary search for 4: 3 checks
        6. selection sort on 3 values: 3 comparisons
        > save
        Saved to viz.json
        > dance
        Unknown command (type help)
        > quit
        Goodbye!
    ''').rstrip("\n"),
    testing=[
        "Delete viz.json, run the sample commands and compare every line with the expected output.",
        "Run it again: it should say `Loaded 3 values and 6 runs` and keep the history.",
        "Try each sort on already sorted and reversed data and check the counts make sense for its Big O.",
        "Import your module from another program and use the functions directly: the menu must not start.",
        "Submit: sample tests check the first lines and the line count; hidden tests run other sessions, read viz.json and call your functions directly.",
    ],
    assessment=[
        "Correct output for the sample session (30%).",
        "Correct output for other sessions, including saving and loading (30%).",
        "The sorting generators, searches and Visualizer methods behave as described when used directly (25%).",
        "Docstrings, comments and the __main__ check (15%).",
        "Pass mark: all tests pass.",
    ],
    constraints=["Use only what Modules 1 to 15 taught.", "Write the sorting and searching yourself: no sorted() or sort() inside the sorting functions."],
    stdin=SESSION,
    starter=r'''"""viz.py: a text-based algorithm visualizer that shows sorting and searching step by step."""
import json
from dataclasses import dataclass
from pathlib import Path

DATA_FILE = "viz.json"
SAMPLE = [5, 3, 8, 1, 9, 2]
COMPLEXITY = {"bubble": "O(n²)", "insertion": "O(n²)", "selection": "O(n²)", "merge": "O(n log n)"}
HELP = "Commands: data N N ..., show, sort bubble|insertion|selection|merge, search linear|binary N, compare, history, save, help, quit"


@dataclass
class Stats:
    """Counts the work an algorithm does."""
    comparisons: int = 0
    moves: int = 0


def fmt(values: list) -> str:
    """Return the values as one line separated by spaces."""
    # TODO


def bars(values: list) -> list:
    """Return one bar line per value, like '  5 | #####'."""
    # TODO


def bubble_sort(values: list, stats: Stats):
    """Yield the list after each pass of bubble sort, stopping early when a pass makes no swaps."""
    # TODO: work on a copy, count comparisons and swaps, yield list(items) after each pass
    yield from ()


def insertion_sort(values: list, stats: Stats):
    """Yield the list after each item is inserted into the sorted part."""
    yield from ()


def selection_sort(values: list, stats: Stats):
    """Yield the list after each smallest remaining item is swapped into place."""
    yield from ()


def merge_sort(values: list, stats: Stats):
    """Yield the list after each round of bottom-up merge sort (runs of 1, 2, 4, ...)."""
    yield from ()


SORTS = {"bubble": bubble_sort, "insertion": insertion_sort, "selection": selection_sort, "merge": merge_sort}


def linear_search(values: list, target: int) -> tuple:
    """Return (index or -1, step lines) for a linear search."""
    return -1, []


def binary_search(values: list, target: int) -> tuple:
    """Return (index or -1, step lines) for a binary search on a sorted list."""
    return -1, []


class Visualizer:
    """Holds the current data and a history of runs."""

    def __init__(self, data: list = None):
        """Start with the given data (or the sample data) and no history."""
        self.data = list(data) if data else list(SAMPLE)
        self.history = []

    # TODO: set_data, sort_lines, search_lines, compare_lines, history_lines, save and load


def main() -> None:
    """Run the command loop."""
    print("=== ALGORITHM VISUALIZER ===")
    # TODO


if __name__ == "__main__":
    main()''',
    solution=VIZ,
    tests=[T("quit at once", f"({RESET}, run_program('quit\\n'))[1].split(chr(10))", HEAD + ["> quit", "Goodbye!"], hidden=True),
           T("insertion and selection", lines_after("data 4 3 2 1\nsort insertion\nsort selection\nshow\nquit\n"),
             ["> data 4 3 2 1", "Data set: 4 3 2 1", "> sort insertion", "start: 4 3 2 1", "step 1: 3 4 2 1", "step 2: 2 3 4 1", "step 3: 1 2 3 4", "insertion sort: 6 comparisons, 6 moves",
              "> sort selection", "start: 4 3 2 1", "step 1: 1 3 2 4", "step 2: 1 2 3 4", "step 3: 1 2 3 4", "selection sort: 6 comparisons, 2 moves", "> show", "  4 | ####", "  3 | ###", "  2 | ##", "  1 | #", "> quit", "Goodbye!"], hidden=True),
           T("sorted data and searches", lines_after("data 1 2 3\nsort bubble\nsort MERGE\nsearch linear 3\nsearch Binary 1\nsearch linear 7\nsearch binary\nsort\nquit\n"),
             ["> data 1 2 3", "Data set: 1 2 3", "> sort bubble", "start: 1 2 3", "step 1: 1 2 3", "bubble sort: 2 comparisons, 0 moves", "> sort MERGE", "start: 1 2 3", "step 1: 1 2 3", "step 2: 1 2 3", "merge sort: 3 comparisons, 6 moves",
              "> search linear 3", "check index 0: 1", "check index 1: 2", "check index 2: 3", "Found 3 at index 2 after 3 checks", "> search Binary 1", "sorted: 1 2 3", "low 0, high 2, mid 1: 2 > 1, go left", "low 0, high 0, mid 0: 1 found", "Found 1 at index 0 of the sorted data after 2 checks",
              "> search linear 7", "check index 0: 1", "check index 1: 2", "check index 2: 3", "7 not found after 3 checks", "> search binary", "Usage: search linear|binary NUMBER", "> sort", "Unknown command (type help)", "> quit", "Goodbye!"], hidden=True),
           T("bad data", lines_after("data\ndata 0 5\ndata 3 x\ndata 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16\ndata 30 1\nhelp\nquit\n"),
             ["> data", "Give between 2 and 15 values", "> data 0 5", "Values must be whole numbers from 1 to 30", "> data 3 x", "Values must be whole numbers from 1 to 30", "> data 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16", "Give between 2 and 15 values",
              "> data 30 1", "Data set: 30 1", "> help", HELP, "> quit", "Goodbye!"], hidden=True),
           T("kept between runs", f"({RESET}, run_program('data 9 8\\nsort bubble\\nsave\\nquit\\n'), run_program('history\\nshow\\nquit\\n'))[2].split(chr(10))[1:]",
             ["Loaded 2 values and 1 runs", HELP, "> history", "1. bubble sort on 2 values: 1 comparisons", "> show", "  9 | #########", "  8 | ########", "> quit", "Goodbye!"], hidden=True),
           T("viz.json", f"({RESET}, run_program('data 2 1\\nsearch linear 1\\nsave\\nquit\\n'), __import__('json').loads(_file('viz.json')))[2]",
             {"data": [2, 1], "history": ["linear search for 1: 2 checks"]}, hidden=True),
           T("only saved when asked", f"({RESET}, run_program('data 3 4\\nquit\\n'), run_program('quit\\n'))[2].split(chr(10))[1]", "Using sample data: 5 3 8 1 9 2", hidden=True),
           T("sort generators", "(lambda s: [[list(f([3, 1, 2], Stats())) for f in SORTS.values()], list(SORTS), " + ISGEN + "(merge_sort), (list(bubble_sort([2, 1, 3], s)), s.comparisons, s.moves)[1:]])(Stats())",
             [[[[1, 2, 3], [1, 2, 3]], [[1, 3, 2], [1, 2, 3]], [[1, 3, 2], [1, 2, 3]], [[1, 3, 2], [1, 2, 3]]], ["bubble", "insertion", "selection", "merge"], True, [3, 1]], hidden=True),
           T("inputs unchanged and counts", "(lambda data: [[(lambda s: (list(f(data, s)), s.comparisons)[1])(Stats()) for f in SORTS.values()], data])([6, 5, 4, 3, 2, 1])",
             [[15, 15, 15, 7], [6, 5, 4, 3, 2, 1]], hidden=True),
           T("searches and helpers", "[linear_search([4, 5], 5), binary_search([1, 3, 5, 7], 6), fmt([1, 22]), bars([1, 10])]",
             [[1, ["check index 0: 4", "check index 1: 5"]], [-1, ["low 0, high 3, mid 1: 3 < 6, go right", "low 2, high 3, mid 2: 5 < 6, go right", "low 3, high 3, mid 3: 7 > 6, go left"]], "1 22", ["  1 | #", " 10 | ##########"]], hidden=True),
           T("visualizer in code", "(lambda v: [v.set_data(['3', '1']), v.compare_lines(), _raises(v.sort_lines, 'quick'), v.history_lines(), v.search_lines('binary', 3)[-1], v.history_lines()])(Visualizer())",
             ["Data set: 3 1", ["Algorithm  Big O       Comparisons  Moves", "bubble     O(n²)                 1      1", "insertion  O(n²)                 1      1", "selection  O(n²)                 1      1", "merge      O(n log n)            1      2", "Fewest comparisons: bubble"],
              "ValueError", ["No runs yet"], "Found 3 at index 1 of the sorted data after 2 checks", ["1. binary search for 3: 2 checks"]], hidden=True),
           T("starts with a docstring", "isinstance(_tree().body[0], __import__('ast').Expr) and isinstance(_tree().body[0].value.value, str)", True, hidden=True),
           T("three comments", "_comments() >= 3", True, hidden=True),
           T("__main__ check and modules", "'__main__' in _SOURCE and {'json', 'dataclasses', 'pathlib'} <= _imported() and all(isinstance(globals().get(n), type) for n in ['Stats', 'Visualizer'])", True, hidden=True)],
    hints=["Write one sort and test it on its own before the others: `list(bubble_sort([3, 1, 2], Stats()))`.", "In the generators, work on `items = list(values)` and `yield list(items)` so each step is its own copy.", "compare_lines can reuse the generators: run each one to the end with a for loop that does nothing."],
)

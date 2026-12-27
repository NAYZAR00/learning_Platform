"""Module 06 assessments: the exam pool, the practical programming test and the module project.

Each exam attempt draws EXAM_SIZE questions from EXAM, spread across the
lessons; `lesson` says which lesson a question tests (for weak-topic reports)."""
from lib import *

EXAM_SIZE = 20

def q(lesson, question):
    question["lesson"] = lesson
    return question

EXAM = [
    # ---- Lesson 1: Boolean expressions
    q(1, output('''
        a, b = 5, 0
        print(b != 0 and a / b > 1)
    ''', ["False", "An error", "True"], 0, "b != 0 is False, so the division never runs.",
        whys={1: "and short-circuits before dividing.", 2: "The first part is False."}, topic="and, or, not")),
    q(1, output('''
        print(1 < 3 < 2)
    ''', ["False", "True", "An error"], 0, "1 < 3 is true but 3 < 2 is false.",
        whys={1: "Both links of the chain must hold.", 2: "Chained comparisons are valid."}, topic="Comparisons")),
    q(1, output('''
        print(bool([]), bool([0]))
    ''', ["False True", "False False", "True True"], 0, "An empty list is falsy; a list with an item is truthy, whatever the item.",
        whys={1: "[0] has one item.", 2: "[] is empty."}, topic="Truthy and falsy")),
    q(1, choice("Which is the same as `not (x > 5 and y)`?", ["x <= 5 or not y", "x <= 5 and not y", "x > 5 or not y", "not x > 5 and y"], 0,
        "De Morgan: negate each part and swap and for or.",
        whys={1: "and must become or.", 2: "x > 5 must be negated.", 3: "y must be negated and and becomes or."}, topic="De Morgan's laws")),
    q(1, output('''
        colour = "green"
        print(colour == "red" or "blue")
    ''', ["blue", "False", "True"], 0, "The comparison is False, so or returns its right side: the string \"blue\".",
        whys={1: "or returns the second value when the first is falsy.", 2: "or returns a value, not a fresh True."}, topic="and, or, not")),
    q(1, blanks("Complete the code so `can_vote` is True for ages 18 and over who are registered.", '''
        age = 18
        registered = True
        can_vote = age ___ 18 ___ registered
        print(can_vote)
    ''', [">=", "and", ">", "or"], [">=", "and"], "18 counts, and both must hold.", expect="True", topic="Naming conditions")),
    # ---- Lesson 2: if
    q(2, output('''
        x = 10
        if x > 5:
            x = x - 5
        if x > 5:
            x = x - 5
        print(x)
    ''', ["5", "0", "10"], 0, "First if: 10 becomes 5. Second if: 5 > 5 is False.",
        whys={1: "The second condition is checked with the new x.", 2: "The first if changes x."}, topic="Several ifs")),
    q(2, output('''
        items = []
        if items:
            print("has items")
        print(len(items))
    ''', ["0", "has items\n0", "has items"], 0, "An empty list is falsy.",
        whys={1: "[] is falsy, so the block is skipped.", 2: "len is printed outside the block."}, topic="Truthy conditions")),
    q(2, error('''
        n = 3
        if n > 2:
        print("big")
    ''', 2, "The block must be indented.", raises="IndentationError", topic="Indentation")),
    q(2, output('''
        price = 20
        member = False
        if member:
            price = price - 5
            print("Discount!")
        print(price)
    ''', ["20", "15", "Discount!\n15"], 0, "member is False, so both indented lines are skipped.",
        whys={1: "The discount line is inside the block.", 2: "The block doesn't run."}, topic="Updating values in an if")),
    q(2, choice("Where does an if block end?", ["At the first line indented less than the block", "After exactly one line", "At the next blank line", "At the end of the file"], 0,
        "Indentation defines blocks.",
        whys={1: "A block can have many lines.", 2: "Blank lines don't matter.", 3: "Un-indented lines end it."}, topic="Indentation")),
    q(2, arrange("Arrange the lines so the program prints `Low` then `Done`.", ["battery = 10", "if battery < 20:", '    print("Low")', 'print("Done")'],
        "Condition, indented block, then the line after it.", expect="Low\nDone", topic="Condition, colon, block")),
    # ---- Lesson 3: if-else
    q(3, output('''
        n = 0
        if n:
            print("truthy")
        else:
            print("falsy")
    ''', ["falsy", "truthy", "0"], 0, "0 is falsy.",
        whys={1: "0 is falsy.", 2: "The value isn't printed."}, topic="Exactly one branch")),
    q(3, output('''
        t = "abc"
        if t.isdigit():
            n = int(t)
        else:
            n = -1
        print(n)
    ''', ["-1", "An error", "abc"], 0, "Not digits, so the else sets n to -1.",
        whys={1: "int() is never called.", 2: "n is set to -1."}, topic="Validation with else")),
    q(3, output('''
        x = 7
        if x % 2 == 0:
            kind = "even"
        else:
            kind = "odd"
        print(x, kind)
    ''', ["7 odd", "7 even", "An error"], 0, "kind is set in the else branch.",
        whys={1: "7 % 2 is 1.", 2: "kind is always set."}, topic="Setting values in both branches")),
    q(3, choice("Why prefer if-else to two opposite ifs?", ["The condition is written once and can't leave gaps", "It runs both branches", "It's the only way to use else", "Two ifs are a syntax error"], 0,
        "One condition, exactly one branch.",
        whys={1: "Only one branch ever runs.", 2: "That's circular.", 3: "Two ifs are allowed."}, topic="Exactly one branch")),
    q(3, error('''
        x = 1
        if x > 0:
            print("pos")
        else x <= 0:
            print("not pos")
    ''', 3, "else never takes a condition.", raises="SyntaxError", topic="Exactly one branch")),
    q(3, output('''
        score = 50
        if score > 50:
            print("A")
        else:
            print("B")
        print("C")
    ''', ["B\nC", "A\nC", "C"], 0, "50 > 50 is False, then C always prints.",
        whys={1: "50 isn't above 50.", 2: "One branch always runs."}, topic="Code after the statement")),
    # ---- Lesson 4: if-elif-else
    q(4, output('''
        s = 85
        if s >= 50:
            print("C")
        elif s >= 80:
            print("A")
        else:
            print("F")
    ''', ["C", "A", "C\nA"], 0, "The first true branch wins, even though the order is wrong.",
        whys={1: "s >= 50 is checked first and is True.", 2: "Only one branch runs."}, topic="First true branch wins")),
    q(4, output('''
        t = 15
        if t < 10:
            print("cold")
        elif t < 20:
            print("mild")
        elif t < 30:
            print("warm")
    ''', ["mild", "warm", "mild\nwarm"], 0, "15 < 20 is the first true condition.",
        whys={1: "An earlier branch is true.", 2: "Only one branch runs."}, topic="Ordering ranges")),
    q(4, output('''
        n = 3
        if n > 5:
            print("big")
        elif n > 4:
            print("medium")
        print("end")
    ''', ["end", "medium\nend", "big\nend"], 0, "No branch is true and there's no else.",
        whys={1: "3 isn't above 4.", 2: "3 isn't above 5."}, topic="With or without else")),
    q(4, output('''
        n = 20
        if n > 10:
            print("A")
        if n > 15:
            print("B")
        elif n > 5:
            print("C")
    ''', ["A\nB", "A", "A\nB\nC"], 0, "The first if is separate; in the second statement B wins.",
        whys={1: "The second statement is checked too.", 2: "C is in the same chain as B."}, topic="elif chain or separate ifs?")),
    q(4, error('''
        x = 2
        if x > 3:
            print("big")
        else if x > 1:
            print("mid")
    ''', 3, "Python spells it elif.", raises="SyntaxError", topic="First true branch wins")),
    q(4, match([["if", "First condition"], ["elif", "Next condition, only if earlier ones failed"], ["else", "No condition was true"], ["Separate if", "Checked no matter what"]],
        prompt="Match each part to when it's checked or runs.", topic="elif chain or separate ifs?")),
    # ---- Lesson 5: Nested conditions
    q(5, output('''
        a, b = False, True
        if a:
            if b:
                print("both")
        else:
            print("not a")
    ''', ["not a", "both", "Nothing is printed"], 0, "a is False, so the outer else runs.",
        whys={1: "The outer condition is False.", 2: "The outer else runs."}, topic="Tracing nested code")),
    q(5, output('''
        x = 8
        if x > 5:
            if x > 10:
                print("A")
            else:
                print("B")
        else:
            print("C")
    ''', ["B", "A", "C"], 0, "Outer true, inner false.",
        whys={1: "8 isn't above 10.", 2: "8 is above 5."}, topic="Tracing nested code")),
    q(5, choice("`if a:` contains only `if b:` with a block. What's the flat version?", ["if a and b:", "if a or b:", "if a:\\nelif b:", "if not a and b:"], 0,
        "Both must be true.",
        whys={1: "or needs only one.", 2: "elif runs when a is False.", 3: "That reverses a."}, topic="Flattening with and")),
    q(5, output('''
        logged_in = False
        admin = True
        if logged_in:
            if admin:
                print("admin")
        else:
            print("login")
    ''', ["login", "admin", "admin\nlogin"], 0, "Not logged in, so admin is never checked.",
        whys={1: "The outer condition is False.", 2: "Only the outer else runs."}, topic="When nesting is right")),
    q(5, blanks("Complete the flat version of `else:` containing only `if x > 0:`.", '''
        x = 3
        if x > 10:
            print("big")
        ___ x > 0:
            print("small")
    ''', ["elif", "else", "if", "and"], ["elif"], "else: if becomes elif.", expect="small", topic="Flattening with elif")),
    q(5, output('''
        t = "x"
        if not t.isdigit():
            print("bad")
        elif int(t) > 9:
            print("big")
        else:
            print("ok")
    ''', ["bad", "An error", "ok"], 0, "The problem case is handled first, so int() is never reached.",
        whys={1: "int(t) is never evaluated.", 2: "The first condition is True."}, topic="Check problems first")),
    # ---- Lesson 6: Ternary operators
    q(6, output('''
        n = 1
        print(f"{n} file{'s' if n != 1 else ''}")
    ''', ["1 file", "1 files", "1 file''"], 0, "n is 1, so the empty string is chosen.",
        whys={1: "The s is only for n != 1.", 2: "The quotes aren't printed."}, topic="In f-strings and prints")),
    q(6, output('''
        x = -2
        print(-x if x < 0 else x)
    ''', ["2", "-2", "An error"], 0, "x < 0, so -x is chosen: 2.",
        whys={1: "The condition is True, so -x is used.", 2: "This is a valid ternary."}, topic="Reading a ternary")),
    q(6, output('''
        c = 0
        print(10 // c if c else "n/a")
    ''', ["n/a", "An error", "0"], 0, "c is falsy, so the division is never evaluated.",
        whys={1: "The left side isn't evaluated.", 2: "The else value is \"n/a\"."}, topic="Only one side runs")),
    q(6, choice("Which is NOT a good use of a ternary?", ["Running several statements in each branch", "Choosing a plural ending", "Choosing a default name", "Choosing between two prices"], 0,
        "Ternaries choose values; use if-else for actions.",
        whys={1: "That's a typical use.", 2: "That's a typical use.", 3: "That's a typical use."}, topic="When not to use it")),
    q(6, error('''
        age = 20
        label = "adult" if age >= 18
        print(label)
    ''', 1, "A ternary needs an else.", raises="SyntaxError", topic="Statement versus expression")),
    # ---- Lesson 7: match-case
    q(7, output('''
        cmd = "quit"
        match cmd:
            case "start":
                print("go")
            case "stop" | "quit":
                print("halt")
            case _:
                print("?")
    ''', ["halt", "?", "go"], 0, "\"quit\" is one of the alternatives.",
        whys={1: "A specific case matched first.", 2: "\"quit\" isn't \"start\"."}, topic="Literal cases")),
    q(7, output('''
        n = 5
        match n:
            case x if x > 3:
                print("big", x)
            case _:
                print("small")
    ''', ["big 5", "small", "big x"], 0, "x captures 5 and the guard is true.",
        whys={1: "The guard is true.", 2: "x holds the value 5."}, topic="Guards")),
    q(7, output('''
        TARGET = 3
        n = 9
        match n:
            case TARGET:
                print("hit", TARGET)
    ''', ["hit 9", "Nothing is printed", "hit 3"], 0, "A plain name captures: it matches 9 and stores it in TARGET.",
        whys={1: "A capture pattern matches anything.", 2: "TARGET is overwritten with 9."}, topic="Capture names and constants")),
    q(7, output('''
        words = "go west".split()
        match words:
            case ["go", d]:
                print("to", d)
            case _:
                print("?")
    ''', ["to west", "?", "to go"], 0, "A two-item list starting with \"go\".",
        whys={1: "The shape matches.", 2: "d captures the second word."}, topic="Capture names and constants")),
    q(7, choice("When is an elif chain better than match?", ["For numeric ranges like score >= 70", "For a menu of fixed options", "For matching a list's shape", "For several alternatives with |"], 0,
        "Ranges read more clearly as elif conditions.",
        whys={1: "That's where match shines.", 2: "Only match can do that neatly.", 3: "match has | for that."}, topic="match or elif?")),
]

TESTRULES = ["Use only what Modules 1 to 6 taught: everything up to strings, plus `if`, `elif`, `else`, nesting, ternaries and `match`. No loops.",
             "Spelling, spaces and capital letters in the output must match exactly.",
             "The prompts must match exactly, including the space after the colon."]

TEST = [
    task("advanced", "Library fine", "Ask for the days a book is late and the member type (`child`, `adult` or `senior`, any case). Children pay 10p a day, adults 25p, seniors nothing. Fines are capped at £5.00. Print `No fine` when nothing is owed, `Unknown member type` for other types, otherwise the fine, adding ` (capped)` when the cap applied:\n\n```\nDays late: 7\nMember type: Adult\nFine: £1.75\n```",
         requirements=["Use an elif chain for the rate and a ternary for the cap."], constraints=TESTRULES, starter="CAP = 5.00\n", stdin="7\nAdult\n",
         solution='CAP = 5.00\ndays = int(input("Days late: "))\nkind = input("Member type: ").strip().lower()\nif kind == "child":\n    rate = 0.10\nelif kind == "adult":\n    rate = 0.25\nelif kind == "senior":\n    rate = 0.0\nelse:\n    rate = None\nif rate is None:\n    print("Unknown member type")\nelse:\n    fine = days * rate if days > 0 else 0\n    capped = fine > CAP\n    fine = CAP if capped else fine\n    if fine == 0:\n        print("No fine")\n    else:\n        print(f"Fine: £{fine:.2f}" + (" (capped)" if capped else ""))',
         out="Days late: 7\nMember type: Adult\nFine: £1.75", sample_lines=2,
         tests=[T("capped", "run_program('30\\nadult\\n')", "Days late: 30\nMember type: adult\nFine: £5.00 (capped)", hidden=True),
                T("senior", "run_program('12\\nSENIOR\\n')", "Days late: 12\nMember type: SENIOR\nNo fine", hidden=True),
                T("on time", "run_program('0\\nchild\\n')", "Days late: 0\nMember type: child\nNo fine", hidden=True),
                T("child", "run_program('9\\nchild\\n')", "Days late: 9\nMember type: child\nFine: £0.90", hidden=True),
                T("unknown", "run_program('3\\nteacher\\n')", "Days late: 3\nMember type: teacher\nUnknown member type", hidden=True),
                T("uses a ternary", "_has('IfExp')", True, hidden=True)],
         hints=["Pick the rate with elif.", "fine = CAP if capped else fine"]),
    task("advanced", "Command parser", "Read a command, split it into words, and use `match` on the list: `add A B` prints the sum of two whole numbers, `double N` prints twice N, `help` prints the command list, an empty line prints `Type a command`, and anything else prints `Unknown command`. Use guards so `add` and `double` only accept digits:\n\n```\n> add 4 5\n9\n```",
         requirements=["Use sequence patterns with guards."], constraints=TESTRULES, starter="", stdin="add 4 5\n",
         solution='words = input("> ").strip().lower().split()\nmatch words:\n    case ["add", a, b] if a.isdigit() and b.isdigit():\n        print(int(a) + int(b))\n    case ["double", n] if n.isdigit():\n        print(int(n) * 2)\n    case ["help"]:\n        print("Commands: add A B, double N, help")\n    case []:\n        print("Type a command")\n    case _:\n        print("Unknown command")',
         out="> add 4 5\n9",
         tests=[T("double", "run_program('DOUBLE 21\\n')", "> DOUBLE 21\n42", hidden=True), T("help", "run_program('help\\n')", "> help\nCommands: add A B, double N, help", hidden=True),
                T("empty", "run_program('\\n')", "> \nType a command", hidden=True), T("bad add", "run_program('add 4 x\\n')", "> add 4 x\nUnknown command", hidden=True),
                T("uses match", "_has('Match')", True, hidden=True)],
         hints=["case [\"add\", a, b] if a.isdigit() and b.isdigit():", "case []: matches an empty list."]),
    task("advanced", "Repair the discount calculator", "Orders of £100 or more get 20% off, £50 or more 10% off, and the code `VIP` (any case) adds another 5%. The program has three bugs: the bands are in the wrong order, a comparison uses `=`, and the code isn't made case-insensitive. Fix it so it prints:\n\n```\nCode: vip\nTotal (£): 120\nDiscount: 25%\nTo pay: £90.00\n```",
         requirements=["Fix every bug; keep the structure."], constraints=TESTRULES, stdin="vip\n120\n",
         starter='code = input("Code: ")\ntotal = float(input("Total (£): "))\nif total >= 50:\n    discount = 0.10\nelif total >= 100:\n    discount = 0.20\nelse:\n    discount = 0\nif code = "VIP":\n    discount = discount + 0.05\nprint(f"Discount: {discount:.0%}")\nprint(f"To pay: £{total * (1 - discount):.2f}")\n',
         solution='code = input("Code: ").strip().upper()\ntotal = float(input("Total (£): "))\nif total >= 100:\n    discount = 0.20\nelif total >= 50:\n    discount = 0.10\nelse:\n    discount = 0\nif code == "VIP":\n    discount = discount + 0.05\nprint(f"Discount: {discount:.0%}")\nprint(f"To pay: £{total * (1 - discount):.2f}")',
         out="Code: vip\nTotal (£): 120\nDiscount: 25%\nTo pay: £90.00", sample_lines=2,
         tests=[T("middle band", "run_program('\\n60\\n')", "Code: \nTotal (£): 60\nDiscount: 10%\nTo pay: £54.00", hidden=True),
                T("small VIP", "run_program('VIP\\n20\\n')", "Code: VIP\nTotal (£): 20\nDiscount: 5%\nTo pay: £19.00", hidden=True)],
         hints=["Highest band first.", "== compares; .upper() the code."]),
]

PROJECT = project(
    "Cinema ticket desk",
    "Build the ticket desk for a cinema: it asks four questions, checks the answers, works out the ticket type and price, applies a day-of-the-week deal and a film-format extra, and prints a neat ticket. It uses everything from Module 6: boolean expressions, if, if-else, if-elif-else, nesting, ternaries and match-case.",
    objectives=[
        "Validate every answer before using it.",
        "Choose a ticket type with an elif chain and a nested student check.",
        "Use match-case for the day and the film format.",
        "Use ternaries for small two-way choices.",
    ],
    requirements=[
        "Starts with a docstring and has at least three comments.",
        "Constants `WIDTH = 30`, `DAYS` (`mon` to `sun`) and `FORMATS` (`2d`, `3d`, `imax`).",
        "Asks for age, student, day and format with the prompts shown below; the answers are case-insensitive.",
        "Prints a title ` CINEMA TICKET DESK ` centred in `WIDTH` with `=` fill, between `=` borders, and a closing border.",
        "If the age isn't a whole number, prints `Sorry, the age must be a whole number`; if the day or format isn't known, prints `Sorry, check the day and format`.",
        "Ticket types: under 3 Infant £0.00; under 16 Child £7.50; 65 and over Senior £8.00; otherwise Adult £11.00, or Student £9.00 for students (a nested if).",
        "Day (use `match`): Tuesday is half price; Saturday and Sunday add £1.50 (but infants stay free, using a ternary); other days are Standard (+£0.00).",
        "Format (use `match`): 3D adds £2.00, IMAX £4.50, 2D nothing.",
        "No loops. The output matches the expected output exactly, for any input.",
    ],
    features=[
        "Four questions with validation.",
        "Five ticket types.",
        "Day deals and format extras.",
        "A bordered ticket with a total.",
    ],
    steps=[
        "Create `cinema.py`: a docstring and the constants.",
        "Ask the four questions, tidying each answer with `.strip()` and `.lower()`.",
        "Print the title block.",
        "Handle the two problem cases first with `if`/`elif`, then do the real work in `else`.",
        "Inside `else`, choose the ticket type and base price with an elif chain; nest the student check in the adult branch.",
        "Use `match day:` to set the day change and its text, and `match fmt:` for the format extra.",
        "Choose `+` or `-` for the day line with a ternary, then print the ticket lines and the total.",
        "Test every ticket type, Tuesday, a weekend, each format and both error messages.",
    ],
    expected=D('''
        Age: 34
        Student (yes/no): yes
        Day (mon-sun): Sat
        Format (2D/3D/IMAX): 3d
        ==============================
        ===== CINEMA TICKET DESK =====
        ==============================
        Ticket: Student
        Base price: £9.00
        Day: Weekend +£1.50
        Format: 3D +£2.00
        ------------------------------
        Total: £12.50
        ==============================
    ''').rstrip("\n"),
    testing=[
        "Run with `34`, `yes`, `Sat`, `3d` and compare every line with the expected output.",
        "Try a child on Tuesday in 2D: the day line shows `Tuesday half price -£3.75`.",
        "Try an infant at the weekend: the day line shows `+£0.00`.",
        "Try `ten` as the age and `funday` as the day: each gives its own message between the borders.",
        "Submit: sample tests check the first lines and the line count; hidden tests run your program with other answers and check its structure.",
    ],
    assessment=[
        "Correct output for the sample input (40%).",
        "Correct output for other inputs, including invalid answers (25%).",
        "if/elif/else, nesting, ternaries and match used as required (20%).",
        "Docstring, comments, constants and clean layout (15%).",
        "Pass mark: all tests pass.",
    ],
    constraints=["Use only what Modules 1 to 6 taught (no loops)."],
    stdin="34\nyes\nSat\n3d\n",
    starter='"""cinema.py: a cinema ticket desk that prices one ticket."""\n\n# Constants\nWIDTH = 30\nDAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]\nFORMATS = ["2d", "3d", "imax"]\n\n# Your code here\n',
    solution='''"""cinema.py: a cinema ticket desk that prices one ticket."""

# Constants
WIDTH = 30
DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
FORMATS = ["2d", "3d", "imax"]

# Questions
age_text = input("Age: ").strip()
student = input("Student (yes/no): ").strip().lower() == "yes"
day = input("Day (mon-sun): ").strip().lower()
fmt = input("Format (2D/3D/IMAX): ").strip().lower()
border = "=" * WIDTH

print(border)
print(f"{' CINEMA TICKET DESK ':=^{WIDTH}}")
print(border)

# Check every answer before using it
if not age_text.isdigit():
    print("Sorry, the age must be a whole number")
elif day not in DAYS or fmt not in FORMATS:
    print("Sorry, check the day and format")
else:
    age = int(age_text)

    # Ticket type and base price; students only matter for adults
    if age < 3:
        ticket, base = "Infant", 0.0
    elif age < 16:
        ticket, base = "Child", 7.5
    elif age >= 65:
        ticket, base = "Senior", 8.0
    else:
        if student:
            ticket, base = "Student", 9.0
        else:
            ticket, base = "Adult", 11.0

    # Day of the week
    match day:
        case "tue":
            day_change = -base / 2
            day_text = "Tuesday half price"
        case "sat" | "sun":
            day_change = 1.5 if base > 0 else 0.0
            day_text = "Weekend"
        case _:
            day_change = 0.0
            day_text = "Standard"

    # Film format
    match fmt:
        case "3d":
            extra = 2.0
        case "imax":
            extra = 4.5
        case _:
            extra = 0.0

    total = base + day_change + extra
    sign = "+" if day_change >= 0 else "-"
    print("Ticket:", ticket)
    print(f"Base price: £{base:.2f}")
    print(f"Day: {day_text} {sign}£{abs(day_change):.2f}")
    print(f"Format: {fmt.upper()} +£{extra:.2f}")
    print("-" * WIDTH)
    print(f"Total: £{total:.2f}")

print(border)''',
    tests=[T("child on Tuesday", "run_program('10\\nno\\ntue\\n2D\\n').split(chr(10))[7:]",
             ["Ticket: Child", "Base price: £7.50", "Day: Tuesday half price -£3.75", "Format: 2D +£0.00", "------------------------------", "Total: £3.75", "=============================="], hidden=True),
           T("infant at the weekend", "run_program('2\\nno\\nsun\\nimax\\n').split(chr(10))[7:]",
             ["Ticket: Infant", "Base price: £0.00", "Day: Weekend +£0.00", "Format: IMAX +£4.50", "------------------------------", "Total: £4.50", "=============================="], hidden=True),
           T("senior midweek", "run_program('70\\nyes\\nwed\\n2d\\n').split(chr(10))[7:10]", ["Ticket: Senior", "Base price: £8.00", "Day: Standard +£0.00"], hidden=True),
           T("adult", "run_program('30\\nno\\nmon\\n3D\\n').split(chr(10))[7:]",
             ["Ticket: Adult", "Base price: £11.00", "Day: Standard +£0.00", "Format: 3D +£2.00", "------------------------------", "Total: £13.00", "=============================="], hidden=True),
           T("bad age", "run_program('ten\\nno\\nmon\\n2d\\n').split(chr(10))[7:]", ["Sorry, the age must be a whole number", "=============================="], hidden=True),
           T("bad day", "run_program('30\\nno\\nfunday\\n2d\\n').split(chr(10))[7:]", ["Sorry, check the day and format", "=============================="], hidden=True),
           T("starts with a docstring", "isinstance(_tree().body[0], __import__('ast').Expr) and isinstance(_tree().body[0].value.value, str)", True, hidden=True),
           T("three comments", "_comments() >= 3", True, hidden=True),
           T("uses match and a ternary", "_has('Match') and _has('IfExp')", True, hidden=True),
           T("no loops", "_has('For') or _has('While')", False, hidden=True)],
    hints=["Problems first: if not age_text.isdigit(): ... elif ...: ... else:", "match day: case \"sat\" | \"sun\":", "sign = \"+\" if day_change >= 0 else \"-\""],
)

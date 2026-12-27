# Python Academy lesson content: units u14 (Databases and APIs), u15
# (Statistics and Gradient Descent) and u16 (Exploring Data).
# Checked by verify_lessons.py. The ids are fixed; the unit numbers shown to
# learners come from backend/data/academy.json.
from lessons_u1_3 import arrange, blanks, choice, error, match, output, write

L = {}

SHOP = '''import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE books (title TEXT, price REAL, year INTEGER)")
db.executemany("INSERT INTO books VALUES (?, ?, ?)",
    [("Dune", 9.5, 1965), ("Emma", 7.0, 1815), ("Holes", 6.5, 1998)])
'''

# ============================== u14: Databases and APIs ==============================

L["u14-l1"] = dict(
    objective="Ask a database questions with SELECT, WHERE and ORDER BY.",
    explain=[
        "A database keeps data in tables, like sheets in a spreadsheet: each **column** has a name and a type, each **row** is one record. Unlike a list, the data stays when your program ends, and many programs can use it at once.",
        "You talk to it in SQL. `SELECT title, price FROM books` reads two columns, and `SELECT *` reads all of them. `WHERE price < 8` keeps matching rows, and `ORDER BY price DESC` sorts from high to low.",
        "SQL can also count and add up: `SELECT COUNT(*) FROM books` or `SELECT AVG(price) FROM books`. In SQL, one `=` compares, and text goes in single quotes.",
    ],
    example=SHOP + 'for row in db.execute("SELECT title, price FROM books WHERE price < 8 ORDER BY price"):\n    print(row)',
    exercises=[
        match([["SELECT", "Which columns to read"], ["FROM", "Which table"], ["WHERE", "Which rows to keep"], ["ORDER BY", "How to sort"], ["COUNT(*)", "How many rows"]]),
        choice("Which query finds books that cost more than 8?",
               ["SELECT * FROM books WHERE price > 8", "SELECT books WHERE price > 8", "FROM books SELECT price > 8", "SELECT * FROM books IF price > 8"],
               explain="The order is always SELECT, FROM, WHERE."),
        output(SHOP + 'print(db.execute("SELECT title FROM books ORDER BY year").fetchall()[0])', ["('Emma',)", "('Dune',)", "Emma"],
               explain="Sorted by year, 1815 comes first. Each row is a tuple, even with one column."),
        output(SHOP + 'print(db.execute("SELECT COUNT(*) FROM books WHERE price < 8").fetchone()[0])', ["2", "3", "7.0"],
               explain="Emma (7.0) and Holes (6.5) cost less than 8."),
        blanks("Fill the gaps to list the newest books first.", "SELECT title ___ books ORDER BY year ___", ["FROM", "IN", "DESC", "ASC"], ["FROM", "DESC"],
               explain="`DESC` sorts from the largest value to the smallest. The default is `ASC`, the other way round."),
        error('import sqlite3\ndb = sqlite3.connect(":memory:")\ndb.execute("CREATE TABLE pets (name TEXT)")\nprint(db.execute("SELECT age FROM pets").fetchall())', 3,
              "The table has no column called `age`, only `name`.", raises="OperationalError"),
        write("Set `query` to SQL that reads the `title` of every book from after 1900, cheapest first.",
              SHOP + '\nquery = ""\n',
              'check("titles", lambda: [r[0] for r in db.execute(query)], ["Holes", "Dune"])\ncheck("uses WHERE", lambda: "WHERE" in query.upper(), True)\n',
              SHOP + '\nquery = "SELECT title FROM books WHERE year > 1900 ORDER BY price"\n',
              "Start with `SELECT title FROM books`, then add `WHERE year > 1900` and `ORDER BY price`."),
    ],
)

L["u14-l2"] = dict(
    objective="Create tables and add, change and delete rows from Python with sqlite3.",
    explain=[
        "SQLite is a small database that lives in one file, and Python's `sqlite3` module comes built in. `sqlite3.connect(\"shop.db\")` opens the file, or makes it. The name `\":memory:\"` gives a temporary database, handy for practice and tests.",
        "`db.execute(...)` runs one statement. `CREATE TABLE` makes a table, `INSERT INTO` adds a row, `UPDATE` changes rows and `DELETE` removes them. Without a `WHERE`, UPDATE and DELETE touch **every** row.",
        "Changes are saved only when you call `db.commit()`. Writing `with db:` commits for you when the block succeeds, and undoes everything if an error happens inside it.",
    ],
    example='import sqlite3\n\ndb = sqlite3.connect(":memory:")\nwith db:\n    db.execute("CREATE TABLE tasks (name TEXT, done INTEGER)")\n    db.execute("INSERT INTO tasks VALUES (\'Water plants\', 0)")\n    db.execute("INSERT INTO tasks VALUES (\'Buy milk\', 0)")\n    db.execute("UPDATE tasks SET done = 1 WHERE name = \'Buy milk\'")\nprint(db.execute("SELECT * FROM tasks").fetchall())',
    exercises=[
        match([["CREATE TABLE", "Makes a new table"], ["INSERT INTO", "Adds a row"], ["UPDATE", "Changes rows"], ["DELETE FROM", "Removes rows"], ["commit()", "Saves the changes"]]),
        choice("What does `DELETE FROM tasks` do?", ["Removes every row of the table", "Removes the first row", "Removes the table itself", "Nothing: it needs a WHERE"],
               explain="Without a WHERE, every row goes. The empty table stays."),
        arrange("Put the lines in order to save a row and read it back.",
                ["import sqlite3", 'db = sqlite3.connect(":memory:")', 'db.execute("CREATE TABLE t (n INTEGER)")', 'db.execute("INSERT INTO t VALUES (5)")', 'print(db.execute("SELECT n FROM t").fetchone())'],
                explain="Connect, make the table, add the row, then read it.", expect="(5,)"),
        output('import sqlite3\ndb = sqlite3.connect(":memory:")\ndb.execute("CREATE TABLE t (n INTEGER)")\nfor i in range(4):\n    db.execute("INSERT INTO t VALUES (?)", (i,))\ndb.execute("DELETE FROM t WHERE n > 1")\nprint(db.execute("SELECT COUNT(*) FROM t").fetchone()[0])', ["2", "4", "0"],
               explain="The rows 2 and 3 are removed, so 0 and 1 are left."),
        choice("Your program adds rows, but they're gone the next time it runs. What did you probably forget?", ["To commit the changes", "To sort the rows", "To name the columns", "To close the editor"],
               explain="Without `commit()` or `with db:`, the changes are thrown away when the connection closes."),
        error('import sqlite3\ndb = sqlite3.connect(":memory:")\ndb.execute("CREATE TABLE t (a TEXT, b TEXT)")\ndb.execute("INSERT INTO t VALUES (\'x\')")', 3,
              "The table has two columns, but only one value is given.", raises="OperationalError"),
        write("Write `add_score(db, name, points)`: add a row to the `scores` table (columns `name` and `points`), and return how many rows the table has now.",
              'import sqlite3\ndb = sqlite3.connect(":memory:")\ndb.execute("CREATE TABLE scores (name TEXT, points INTEGER)")\n\ndef add_score(db, name, points):\n    pass\n',
              'check("first row", lambda: add_score(db, "Ana", 10), 1)\ncheck("second row", lambda: add_score(db, "Bo", 7), 2)\ncheck("saved values", lambda: db.execute("SELECT * FROM scores").fetchall(), [("Ana", 10), ("Bo", 7)])\n',
              'import sqlite3\ndb = sqlite3.connect(":memory:")\ndb.execute("CREATE TABLE scores (name TEXT, points INTEGER)")\n\ndef add_score(db, name, points):\n    with db:\n        db.execute("INSERT INTO scores VALUES (?, ?)", (name, points))\n    return db.execute("SELECT COUNT(*) FROM scores").fetchone()[0]\n',
              '`db.execute("INSERT INTO scores VALUES (?, ?)", (name, points))` adds the row. Then read `SELECT COUNT(*) FROM scores`.'),
    ],
)

L["u14-l3"] = dict(
    objective="Put values into SQL safely, and combine two tables with a JOIN.",
    explain=[
        "Never build SQL with f-strings from what someone typed. A name like `x' OR '1'='1` can turn your question into a different one. This attack is called **SQL injection**.",
        "Put a `?` where each value goes and pass the values separately: `db.execute(\"SELECT * FROM users WHERE name = ?\", (name,))`. The database then treats them as plain values, whatever they contain. One value still needs a tuple, so keep the comma.",
        "Tables point at each other with ids. `JOIN` puts matching rows side by side: `SELECT orders.item, users.name FROM orders JOIN users ON orders.user_id = users.id`. `GROUP BY` then lets you count or add up per person.",
    ],
    example='import sqlite3\ndb = sqlite3.connect(":memory:")\ndb.executescript("""\nCREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT);\nCREATE TABLE orders (user_id INTEGER, item TEXT);\nINSERT INTO users VALUES (1, \'Ana\'), (2, \'Bo\');\nINSERT INTO orders VALUES (1, \'Pen\'), (1, \'Cup\'), (2, \'Hat\');\n""")\nsql = """SELECT users.name, COUNT(*) FROM orders\nJOIN users ON orders.user_id = users.id\nGROUP BY users.name"""\nfor row in db.execute(sql):\n    print(row)',
    exercises=[
        choice("Which line is safe when `name` comes from a user?",
               ['db.execute("SELECT * FROM users WHERE name = ?", (name,))', 'db.execute(f"SELECT * FROM users WHERE name = \'{name}\'")', 'db.execute("SELECT * FROM users WHERE name = " + name)', 'db.execute("SELECT * FROM users WHERE name = %s" % name)'],
               explain="Only the `?` keeps the value apart from the SQL."),
        output('name = "x\' OR \'1\'=\'1"\nprint(f"SELECT * FROM users WHERE name = \'{name}\'")', ["SELECT * FROM users WHERE name = 'x' OR '1'='1'", "SELECT * FROM users WHERE name = 'x'", "SELECT * FROM users WHERE name = '?'"],
               explain="The typed text has become part of the query. `'1'='1'` is always true, so every user would be returned."),
        choice("What does `JOIN users ON orders.user_id = users.id` do?", ["Pairs each order with the user it belongs to", "Adds the orders to the users table", "Deletes orders without a user", "Sorts orders by user"],
               explain="Rows are matched where the ids are equal. Neither table is changed."),
        blanks("Fill the gaps to insert a value safely.", 'db.execute("INSERT INTO users (name) VALUES (___)", (name___))', ["?", ",", "name", ")"], ["?", ","],
               explain="`?` marks the place, and `(name,)` is a tuple with one value."),
        error('import sqlite3\ndb = sqlite3.connect(":memory:")\ndb.execute("CREATE TABLE users (name TEXT)")\ndb.execute("INSERT INTO users VALUES (?)", ("Ana"))', 3,
              "`(\"Ana\")` is only text in brackets, so its 3 letters count as 3 values. Write `(\"Ana\",)`.", raises="ProgrammingError"),
        match([["?", "Place for a value"], ["JOIN … ON", "Pairs rows of two tables"], ["GROUP BY", "One result per group"], ["PRIMARY KEY", "Unique id of a row"]]),
        write("Write `total_for(db, name)`: the sum of `amount` in `orders` for the user with that name. Use `?`, and return 0 when there are no orders.",
              'import sqlite3\ndb = sqlite3.connect(":memory:")\ndb.executescript("""\nCREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT);\nCREATE TABLE orders (user_id INTEGER, amount INTEGER);\nINSERT INTO users VALUES (1, \'Ana\'), (2, \'Bo\');\nINSERT INTO orders VALUES (1, 30), (1, 12), (2, 5);\n""")\n\ndef total_for(db, name):\n    pass\n',
              'check("Ana", lambda: total_for(db, "Ana"), 42)\ncheck("nobody", lambda: total_for(db, "Zed"), 0)\ncheck("safe from injection", lambda: total_for(db, "x\' OR \'1\'=\'1"), 0, hidden=True)\n',
              'import sqlite3\ndb = sqlite3.connect(":memory:")\ndb.executescript("""\nCREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT);\nCREATE TABLE orders (user_id INTEGER, amount INTEGER);\nINSERT INTO users VALUES (1, \'Ana\'), (2, \'Bo\');\nINSERT INTO orders VALUES (1, 30), (1, 12), (2, 5);\n""")\n\ndef total_for(db, name):\n    row = db.execute("""SELECT SUM(amount) FROM orders\n        JOIN users ON orders.user_id = users.id WHERE users.name = ?""", (name,)).fetchone()\n    return row[0] or 0\n',
              "Join the two tables, add `WHERE users.name = ?`, and read `SUM(amount)`. With no rows the sum is `None`, so return `row[0] or 0`."),
    ],
)

L["u14-l4"] = dict(
    objective="Read the answers of web APIs and handle the ways a request can fail.",
    explain=[
        "An **API** lets your program ask another one for data over the web. You send a request to an address, such as `https://api.example.com/weather?city=Oslo`, and usually get **JSON** back: text that looks like Python dictionaries and lists.",
        "`json.loads(text)` turns JSON into Python data, and `json.dumps(data)` turns data into JSON. JSON writes `true`, `false` and `null` where Python has `True`, `False` and `None`.",
        "Every answer has a **status code**: 200 means OK, 404 not found, 401 not signed in, 429 too many requests, and 500 or above a problem on the server. Check it before using the data, and set a timeout so your program never waits for ever.",
    ],
    example='import json\n\ntext = \'{"city": "Oslo", "temp": -3, "snow": true, "wind": null}\'\ndata = json.loads(text)\nprint(data["city"], data["temp"])\nprint(data["snow"], data["wind"])\nprint(json.dumps({"ok": True, "items": [1, 2]}))',
    exercises=[
        match([["200", "OK"], ["404", "Not found"], ["429", "Too many requests"], ["500", "Problem on the server"], ["401", "Not signed in"]]),
        output('import json\ndata = json.loads(\'{"tags": ["a", "b"], "ok": true}\')\nprint(data["tags"][1], data["ok"])', ["b True", "a true", "b true"],
               explain="JSON's `true` becomes Python's `True`, and lists count from 0."),
        output('import json\nprint(json.dumps({"n": None, "x": 1.5}))', ['{"n": null, "x": 1.5}', "{'n': None, 'x': 1.5}", '{"n": "None", "x": "1.5"}'],
               explain="`None` is written as `null`, and JSON always uses double quotes."),
        choice("An API answers with 429. What should your program do?", ["Wait a little, then try again", "Try again at once, many times", "Read the data as usual", "Delete the address"],
               explain="You sent too many requests. Trying again straight away makes it worse."),
        error('import json\ntext = "{\'name\': \'Ana\'}"\ndata = json.loads(text)\nprint(data["name"])', 2, "JSON needs double quotes around text, so this can't be read.", raises="JSONDecodeError"),
        choice("Where should a secret API key live?", ["In an environment variable, outside the code", "At the top of the script", "In the address you share", "In a comment"],
               explain="Code gets shared and copied. `os.environ[\"API_KEY\"]` keeps the key out of it."),
        write("Write `temperature(status, body)`: return the number under `\"temp\"` in the JSON text `body` when `status` is 200. Return `None` for any other status or when `\"temp\"` is missing.",
              "import json\n\ndef temperature(status, body):\n    pass\n",
              'check("OK", lambda: temperature(200, \'{"temp": 21}\'), 21)\ncheck("not found", lambda: temperature(404, "Not found"), None)\ncheck("no temp", lambda: temperature(200, "{}"), None, hidden=True)\ncheck("zero degrees", lambda: temperature(200, \'{"temp": 0}\'), 0, hidden=True)\n',
              'import json\n\ndef temperature(status, body):\n    if status != 200:\n        return None\n    return json.loads(body).get("temp")\n',
              "Check `status != 200` first: an error page may not be JSON at all. `.get(\"temp\")` gives `None` when the key is missing."),
    ],
)

L["u14-c"] = dict(
    objective="Take the JSON answer of an API and save it in a database, without doubles.",
    explain=[
        "This is what many real programs do all day: fetch, check, store. `INSERT OR REPLACE` updates the row when the primary key already exists, so running the program twice doesn't store anything twice.",
        "The table `cities` has the columns `name` (the primary key) and `temp`. Skip every item without a `\"temp\"`.",
    ],
    example='import sqlite3\ndb = sqlite3.connect(":memory:")\ndb.execute("CREATE TABLE cities (name TEXT PRIMARY KEY, temp REAL)")\ndb.execute("INSERT OR REPLACE INTO cities VALUES (?, ?)", ("Oslo", -3))\ndb.execute("INSERT OR REPLACE INTO cities VALUES (?, ?)", ("Oslo", 1))\nprint(db.execute("SELECT * FROM cities").fetchall())',
    exercises=[
        write("Write `save(db, body)`: `body` is JSON such as `[{\"name\": \"Oslo\", \"temp\": 1}]`. Store each item in `cities` and return how many items were stored.",
              'import json\nimport sqlite3\ndb = sqlite3.connect(":memory:")\ndb.execute("CREATE TABLE cities (name TEXT PRIMARY KEY, temp REAL)")\n\ndef save(db, body):\n    pass\n',
              'check("two cities", lambda: save(db, \'[{"name": "Oslo", "temp": 1}, {"name": "Rome", "temp": 15}]\'), 2)\ncheck("skips a missing temp", lambda: save(db, \'[{"name": "Bern"}, {"name": "Oslo", "temp": 4}]\'), 1)\n'
              'check("no doubles", lambda: db.execute("SELECT name, temp FROM cities ORDER BY name").fetchall(), [("Oslo", 4.0), ("Rome", 15.0)])\ncheck("empty list", lambda: save(db, "[]"), 0, hidden=True)\ncheck("zero is a temperature", lambda: save(db, \'[{"name": "Kyiv", "temp": 0}]\'), 1, hidden=True)\n',
              'import json\nimport sqlite3\ndb = sqlite3.connect(":memory:")\ndb.execute("CREATE TABLE cities (name TEXT PRIMARY KEY, temp REAL)")\n\ndef save(db, body):\n    rows = [(c["name"], c["temp"]) for c in json.loads(body) if "temp" in c]\n    with db:\n        db.executemany("INSERT OR REPLACE INTO cities VALUES (?, ?)", rows)\n    return len(rows)\n',
              "Build a list of `(name, temp)` tuples for the items that have `\"temp\"`, then use `executemany` with two `?`."),
    ],
)

# ============================== u15: Statistics and Gradient Descent ==============================

L["u15-l1"] = dict(
    objective="Describe a list of numbers with its mean, median and standard deviation.",
    explain=[
        "The **mean** is the total divided by the count. The **median** is the middle value once they're sorted. One huge value pulls the mean a long way but hardly moves the median, so incomes and house prices are usually given as medians.",
        "Two classes can both average 70 while one has marks from 68 to 72 and the other from 40 to 100. The **variance** measures that spread: the mean of the squared distances from the mean. Its square root, the **standard deviation**, is in the same unit as the data.",
        "A **z-score**, `(x - mean) / std`, says how many standard deviations a value is from the mean. Models often learn faster when every column is turned into z-scores first.",
    ],
    example="import statistics as st\n\nmarks = [60, 70, 70, 80, 95]\nprint(st.mean(marks), st.median(marks))\nprint(round(st.pstdev(marks), 2))\nz = (95 - st.mean(marks)) / st.pstdev(marks)\nprint(round(z, 2))",
    exercises=[
        output("data = [2, 4, 9]\nprint(sum(data) / len(data))", ["5.0", "4", "15"], explain="The total is 15 and there are 3 values. 4 is the median."),
        output("import statistics\nprint(statistics.median([1, 3, 100]))", ["3", "34.67", "100"], explain="The middle value is 3, however large the last one is."),
        choice("Nine people earn 2,000 a month and one earns 100,000. Which number describes a typical person?", ["The median", "The mean", "The largest value", "The sum"],
               explain="The mean is 11,800, which nobody earns. The median is 2,000."),
        output("data = [1, 3, 5]\nm = sum(data) / 3\nprint(round(sum((x - m) ** 2 for x in data) / 3, 2))", ["2.67", "0.0", "8.0"], explain="The distances are -2, 0 and 2. Their squares add up to 8, and 8 / 3 is 2.67."),
        match([["Mean", "Total divided by count"], ["Median", "Middle value"], ["Standard deviation", "Typical distance from the mean"], ["z-score", "Distance from the mean in standard deviations"]]),
        choice("Every value in a list is 7. What is the standard deviation?", ["0", "7", "1", "49"], explain="Nothing is any distance from the mean."),
        write("Write `z_scores(values)`: a list with the z-score of each value, rounded to 2 decimal places. Don't use a library. The values are never all equal.",
              "def z_scores(values):\n    pass\n",
              'check("[1, 3, 5]", lambda: z_scores([1, 3, 5]), [-1.22, 0.0, 1.22])\ncheck("two values", lambda: z_scores([10, 20]), [-1.0, 1.0])\ncheck("negative values", lambda: z_scores([-2, 0, 0, 2]), [-1.41, 0.0, 0.0, 1.41], hidden=True)\n',
              "def z_scores(values):\n    m = sum(values) / len(values)\n    std = (sum((x - m) ** 2 for x in values) / len(values)) ** 0.5\n    return [round((x - m) / std, 2) for x in values]\n",
              "First the mean `m`, then `std = (sum((x - m) ** 2 for x in values) / len(values)) ** 0.5`, then one division per value."),
    ],
)

L["u15-l2"] = dict(
    objective="Multiply matrices, and see what makes an eigenvector special.",
    explain=[
        "`A @ B` multiplies matrices in NumPy: each cell is the dot product of a row of A and a column of B. The inner sizes must match, so (2, 3) @ (3, 4) gives (2, 4). `A * B` is different: it multiplies cell by cell.",
        "`A.T` swaps rows and columns. The **inverse** undoes a matrix: `np.linalg.inv(A) @ A` is the identity matrix, with ones on the diagonal and zeros elsewhere.",
        "Multiplying by a matrix usually turns a vector. An **eigenvector** is one that keeps its direction and is only stretched, and its **eigenvalue** says by how much: `A @ v == value * v`. The eigenvectors of a dataset point along its main directions of spread. That is how PCA squeezes many columns into a few.",
    ],
    example="import numpy as np\n\nA = np.array([[2, 0], [0, 3]])\nv = np.array([1, 0])\nprint(A @ v)            # still points the same way\nprint(A @ np.array([1, 1]))  # turned\nvalues, vectors = np.linalg.eig(A)\nprint(values.tolist())",
    exercises=[
        output("import numpy as np\nA = np.array([[1, 2], [3, 4]])\nprint((A @ np.array([1, 1])).tolist())", ["[3, 7]", "[4, 6]", "[[1, 2], [3, 4]]"], explain="Each row is added up: 1 + 2 and 3 + 4."),
        choice("A has shape (2, 3) and B has shape (3, 5). What is the shape of `A @ B`?", ["(2, 5)", "(3, 3)", "(5, 2)", "They can't be multiplied"], explain="The inner 3s match and disappear. The outer sizes stay."),
        output("import numpy as np\nA = np.array([[1, 2, 3], [4, 5, 6]])\nprint(A.T.shape)", ["(3, 2)", "(2, 3)", "6"], explain="`T` swaps rows and columns."),
        error("import numpy as np\nA = np.ones((2, 3))\nB = np.ones((2, 3))\nprint(A @ B)", 3, "The inner sizes are 3 and 2, so they don't match. `A @ B.T` would work.", raises="ValueError"),
        choice("`A @ v` gives `[6, 3]` for `v = [2, 1]`. Is v an eigenvector of A?", ["Yes, with eigenvalue 3", "Yes, with eigenvalue 2", "No, the result is different from v", "No, v has to be [1, 0]"],
               explain="`[6, 3]` is 3 times `[2, 1]`: same direction, three times as long."),
        match([["A @ B", "Matrix multiplication"], ["A * B", "Multiplies cell by cell"], ["A.T", "Rows and columns swapped"], ["np.linalg.inv(A)", "The matrix that undoes A"], ["Eigenvector", "Only stretched, not turned"]]),
        write("Write `eigenvalue(A, v)`: if `A @ v` is a multiple of `v`, return that number as a float. Otherwise return `None`. No value in `v` is 0.",
              "import numpy as np\n\ndef eigenvalue(A, v):\n    pass\n",
              'check("stretched 3 times", lambda: eigenvalue(np.array([[2, 1], [1, 2]]), np.array([1, 1])), 3.0)\ncheck("turned", lambda: eigenvalue(np.array([[2, 1], [1, 2]]), np.array([1, 2])), None)\ncheck("other direction", lambda: eigenvalue(np.array([[2, 1], [1, 2]]), np.array([1, -1])), 1.0, hidden=True)\n',
              "import numpy as np\n\ndef eigenvalue(A, v):\n    ratio = (A @ v) / v\n    return float(ratio[0]) if np.allclose(ratio, ratio[0]) else None\n",
              "Divide: `ratio = (A @ v) / v`. When every number in `ratio` is the same (`np.allclose(ratio, ratio[0])`), that number is the eigenvalue."),
    ],
)

L["u15-l3"] = dict(
    objective="Use partial derivatives and the chain rule to see how a change travels through a calculation.",
    explain=[
        "With several inputs, take one at a time. The **partial derivative** of f by x says how fast f changes when only x moves. For `f = x**2 + 3*y` it is `2*x` by x, and `3` by y. All of them together are the **gradient**, which points in the direction where f grows fastest.",
        "When one calculation feeds the next, multiply the rates. If y changes 3 times as fast as x, and z changes 2 times as fast as y, then z changes 6 times as fast as x. This is the **chain rule**.",
        "For `z = (3*x + 1)**2`, call the inside y. Then z changes by `2*y` per y and y changes by `3` per x, so the derivative is `2*y*3`. Neural networks learn by doing exactly this, layer after layer.",
    ],
    example="def f(x):\n    return (3 * x + 1) ** 2\n\nx, h = 2, 1e-6\ny = 3 * x + 1\nprint(2 * y * 3)                               # chain rule\nprint(round((f(x + h) - f(x - h)) / (2 * h), 3))  # measured",
    exercises=[
        choice("f = 5*x + y**2. What is the partial derivative by x?", ["5", "5*x", "2*y", "5 + 2*y"], explain="y is held still, so `y**2` doesn't change. Only `5*x` does, 5 for every 1."),
        choice("y changes 4 times as fast as x, and z changes 5 times as fast as y. How fast does z change with x?", ["20 times", "9 times", "1.25 times", "5 times"], explain="Rates along a chain are multiplied: 4 * 5."),
        output("x = 1\ny = 2 * x + 3\nprint(2 * y * 2)", ["20", "10", "4"], prompt="This works out the derivative of (2*x + 3)**2. What does it print?", explain="y is 5. The outside gives `2*y` = 10, times the inside rate 2."),
        blanks("Fill the gaps: the derivative of (4*x)**2 by the chain rule.", "x = 3\ny = 4 * x\nprint(___ * y * ___)", ["2", "4", "3", "8"], ["2", "4"], explain="`y**2` changes by `2*y`, and `4*x` changes by 4.", expect="96"),
        output("def f(x, y):\n    return x * y\n\nh = 0.001\nprint(round((f(2 + h, 5) - f(2, 5)) / h, 2))", ["5.0", "2.0", "10.0"], explain="Only x moves. `x * 5` changes by 5 for every 1."),
        match([["Partial derivative", "Only one input moves"], ["Gradient", "All the partial derivatives"], ["Chain rule", "Multiply the rates"], ["Derivative of 0", "Flat: no change here"]]),
        write("Write `gradient(f, x, y)`: measure both partial derivatives of `f` at that point with a step of `h = 1e-5` in both directions, and return them as a tuple rounded to 3 decimal places.",
              "def gradient(f, x, y):\n    pass\n",
              'check("x**2 + 3*y", lambda: gradient(lambda x, y: x ** 2 + 3 * y, 2, 1), (4.0, 3.0))\ncheck("x * y", lambda: gradient(lambda x, y: x * y, 2, 5), (5.0, 2.0))\ncheck("another point", lambda: gradient(lambda x, y: x * y ** 2, 1, 3), (9.0, 6.0), hidden=True)\n',
              "def gradient(f, x, y):\n    h = 1e-5\n    dx = (f(x + h, y) - f(x - h, y)) / (2 * h)\n    dy = (f(x, y + h) - f(x, y - h)) / (2 * h)\n    return round(dx, 3), round(dy, 3)\n",
              "For x: `(f(x + h, y) - f(x - h, y)) / (2 * h)`. Do the same for y, keeping x still."),
    ],
)

L["u15-l4"] = dict(
    objective="Find the lowest point of a function by walking downhill, the way models are trained.",
    explain=[
        "Training a model means finding the numbers that make its error as small as possible. Picture the error as a landscape: you stand somewhere in fog and can only feel the slope under your feet. So you step downhill, again and again. That is **gradient descent**.",
        "One step is `x = x - rate * slope`. A positive slope means uphill to the right, so you go left, and the minus sign takes care of it. Near the bottom the slope is almost 0, so the steps get smaller by themselves.",
        "The **learning rate** sets the step size. Too small, and it takes for ever. Too large, and you jump over the valley and end up higher than before. It's the first setting to change when training goes wrong.",
    ],
    example="def slope(x):          # of (x - 3) ** 2\n    return 2 * (x - 3)\n\nx = 10\nfor step in range(5):\n    x = x - 0.3 * slope(x)\n    print(round(x, 3))",
    exercises=[
        output("x = 5\nslope = 2 * x\nprint(x - 0.1 * slope)", ["4.0", "6.0", "-5"], explain="The slope of `x**2` at 5 is 10. One step of 0.1 * 10 goes from 5 to 4."),
        choice("The slope at your position is -4. Which way does gradient descent move x?", ["Up: x gets larger", "Down: x gets smaller", "It stays where it is", "Straight to 0"], explain="Minus a negative number is plus. The ground falls to the right, so you go right."),
        choice("The error jumps up and down and keeps growing. What do you try first?", ["A smaller learning rate", "A larger learning rate", "More steps", "Fewer data"], explain="The steps are so large that they jump over the valley."),
        output("x = 1.0\nfor _ in range(3):\n    x = x - 1.0 * (2 * x)\n    print(x)", ["-1.0\n1.0\n-1.0", "0.0\n0.0\n0.0", "0.5\n0.25\n0.125"], explain="With a rate of 1.0 each step lands on the other side, equally far away. It never gets to 0."),
        arrange("Put the training loop in order.", ["w = 0.0", "for step in range(20):", "    slope = 2 * (w - 4)", "    w = w - 0.25 * slope", "print(round(w, 2))"],
                explain="Start somewhere, then repeat: find the slope, take a step.", expect="4.0"),
        match([["Slope", "Which way is uphill, and how steep"], ["Learning rate", "Size of the steps"], ["Minimum", "Lowest point, slope 0"], ["Loss", "The error to make small"]]),
        write("Write `descend(slope, x, rate, steps)`: take that many steps of gradient descent from `x`, where `slope` is a function, and return the last `x` rounded to 3 decimal places.",
              "def descend(slope, x, rate, steps):\n    pass\n",
              'check("finds 3", lambda: descend(lambda x: 2 * (x - 3), 10, 0.1, 100), 3.0)\ncheck("one step", lambda: descend(lambda x: 2 * x, 5, 0.1, 1), 4.0)\ncheck("no steps", lambda: descend(lambda x: 2 * x, 5, 0.1, 0), 5, hidden=True)\ncheck("from the left", lambda: descend(lambda x: 2 * (x + 1), -9, 0.25, 40), -1.0, hidden=True)\n',
              "def descend(slope, x, rate, steps):\n    for _ in range(steps):\n        x = x - rate * slope(x)\n    return round(x, 3)\n",
              "Inside `for _ in range(steps):` write `x = x - rate * slope(x)`."),
    ],
)

L["u15-c"] = dict(
    objective="Teach a line to fit points with gradient descent: your first model trained by hand.",
    explain=[
        "The model is `guess = w * x`. The error is the mean of `(w * x - y) ** 2` over all points. By the chain rule its slope is the mean of `2 * (w * x - y) * x`.",
        "Start at `w = 0`, take 200 steps with a learning rate of 0.05, and return `w` rounded to 2 decimal places.",
    ],
    example="xs, ys, w = [1, 2], [2, 4], 0\nslope = sum(2 * (w * x - y) * x for x, y in zip(xs, ys)) / len(xs)\nprint(slope)          # negative: w should grow\nprint(w - 0.05 * slope)",
    exercises=[
        write("Write `fit(xs, ys)`.",
              "def fit(xs, ys):\n    pass\n",
              'check("y = 2x", lambda: fit([1, 2, 3], [2, 4, 6]), 2.0)\ncheck("y = -x", lambda: fit([1, 2], [-1, -2]), -1.0)\ncheck("points not on a line", lambda: fit([1, 2, 3], [2, 3, 7]), 2.07, hidden=True)\ncheck("flat", lambda: fit([1, 2, 3], [0, 0, 0]), 0.0, hidden=True)\n',
              "def fit(xs, ys):\n    w = 0.0\n    for _ in range(200):\n        slope = sum(2 * (w * x - y) * x for x, y in zip(xs, ys)) / len(xs)\n        w = w - 0.05 * slope\n    return round(w, 2)\n",
              "Copy the two lines from the example into a loop of 200 steps."),
    ],
)

# ============================== u16: Exploring Data ==============================

SALES = 'import pandas as pd\ndf = pd.DataFrame({\n    "shop": ["A", "A", "B", "B", "B"],\n    "item": ["tea", "cake", "tea", "tea", "cake"],\n    "sold": [10, 4, 7, 3, 6],\n})\n'

L["u16-l1"] = dict(
    objective="Answer questions such as \"how much per shop?\" with groupby.",
    explain=[
        "Most questions about data are about groups: sales per shop, marks per class. `df.groupby(\"shop\")[\"sold\"].sum()` splits the rows by shop, adds up each part, and puts the results together.",
        "Swap `sum` for `mean`, `count`, `max` or `min`. For several at once, use `.agg([\"sum\", \"mean\"])`. Group by two columns with a list: `df.groupby([\"shop\", \"item\"])`.",
        "`pivot_table` shows the same thing as a grid: `df.pivot_table(index=\"shop\", columns=\"item\", values=\"sold\", aggfunc=\"sum\")` has a row per shop and a column per item. And `df[\"shop\"].value_counts()` counts the rows of each group.",
    ],
    example=SALES + 'print(df.groupby("shop")["sold"].sum())\nprint(df.pivot_table(index="shop", columns="item", values="sold", aggfunc="sum"))',
    exercises=[
        output(SALES + 'print(df.groupby("shop")["sold"].sum().to_dict())', ["{'A': 14, 'B': 16}", "{'A': 10, 'B': 7}", "{'tea': 20, 'cake': 10}"], explain="Shop A sold 10 + 4, shop B 7 + 3 + 6."),
        output(SALES + 'print(df["item"].value_counts()["tea"])', ["3", "20", "2"], explain="`value_counts` counts rows. It doesn't add up what was sold."),
        blanks("Fill the gaps to get the average sold per item.", SALES + 'print(df.___("item")["sold"].___().to_dict())', ["groupby", "mean", "sort", "sum"], ["groupby", "mean"], explain="Split by item, then take the mean of each part.", expect="{'cake': 5.0, 'tea': 6.666666666666667}"),
        choice("You want one row per shop and one column per month. What fits best?", ["pivot_table", "value_counts", "dropna", "sort_values"], explain="A pivot table spreads one column out across the top."),
        error('import pandas as pd\ndf = pd.DataFrame({"shop": ["A", "B"], "sold": [1, 2]})\nprint(df.groupby("store")["sold"].sum())', 2, "The column is called `shop`, not `store`.", raises="KeyError"),
        match([["groupby(\"shop\")", "Splits the rows by shop"], [".sum()", "Adds up each group"], [".agg([...])", "Several results at once"], ["pivot_table", "Groups as a grid"]]),
        write("From `df`, set `best_shop` to the shop that sold the most in total, and `tea_mean` to the average `sold` of the tea rows, rounded to 2 decimal places.",
              SALES, 'check("best_shop", lambda: best_shop, "B")\ncheck("tea_mean", lambda: float(tea_mean), 6.67)\n',
              SALES + 'best_shop = df.groupby("shop")["sold"].sum().idxmax()\ntea_mean = round(df[df["item"] == "tea"]["sold"].mean(), 2)\n',
              "`.idxmax()` after a groupby sum gives the name of the group with the largest value. For the tea, filter the rows first."),
    ],
)

L["u16-l2"] = dict(
    objective="See how values are spread, and find the ones that don't belong.",
    explain=[
        "`df[\"price\"].describe()` gives the count, mean, spread, smallest and largest value, and the quartiles. The quartiles cut the sorted values into four equal parts, so half of all values lie between the 25% and the 75% mark.",
        "A **histogram** shows the shape: one hill, two hills, or a long tail to one side. Two hills often mean two kinds of things have been mixed together, such as children's and adults' heights.",
        "An **outlier** lies far from the rest. A common rule marks values more than 1.5 times the middle half's width (the **IQR**) beyond the quartiles. Then find out why. A price of 9999 may be a typing mistake, or it may be your best customer, so never delete it without looking.",
    ],
    example='import pandas as pd\n\ns = pd.Series([12, 14, 15, 15, 16, 18, 95])\nq1, q3 = s.quantile(0.25), s.quantile(0.75)\niqr = q3 - q1\nprint(q1, q3, iqr)\nprint(s[(s < q1 - 1.5 * iqr) | (s > q3 + 1.5 * iqr)].tolist())',
    exercises=[
        output("import pandas as pd\ns = pd.Series([1, 2, 3, 4, 5])\nprint(s.quantile(0.5))", ["3.0", "2.0", "0.5"], explain="The 50% mark is the median."),
        choice("A histogram of heights shows two hills. What's the likely reason?", ["Two groups are mixed together", "The data has no outliers", "The heights are wrong", "There are too few colours"], explain="Look for a column that separates them, such as age."),
        choice("One order is 100 times larger than any other. What do you do first?", ["Find out whether it's a mistake", "Delete it", "Replace it with the mean", "Ignore it"], explain="It could be an error or the most important row you have."),
        output("import pandas as pd\ns = pd.Series([10, 12, 14, 16])\nq1, q3 = s.quantile(0.25), s.quantile(0.75)\nprint(q3 - q1)", ["3.0", "6", "4.0"], explain="The quartiles are 11.5 and 14.5, so the middle half is 3 wide."),
        match([["describe()", "Summary of a column"], ["Quartile", "Cuts the values into quarters"], ["IQR", "Width of the middle half"], ["Outlier", "A value far from the rest"], ["Histogram", "Shape of the values"]]),
        blanks("Fill the gaps to keep only values inside the normal range.", "import pandas as pd\ns = pd.Series([5, 6, 7, 50])\nlow, high = 0, 20\nprint(s[(s >= low) ___ (s <= high)].___())", ["&", "and", "tolist", "list"], ["&", "tolist"], explain="Pandas conditions are joined with `&`, each in its own brackets.", expect="[5, 6, 7]"),
        write("Write `outliers(values)`: a list of the values more than 1.5 × IQR below the first quartile or above the third, in their original order. Use pandas.",
              "import pandas as pd\n\ndef outliers(values):\n    pass\n",
              'check("one high value", lambda: outliers([12, 14, 15, 15, 16, 18, 95]), [95])\ncheck("none", lambda: outliers([1, 2, 3, 4]), [])\ncheck("both sides", lambda: outliers([-60, 10, 11, 12, 13, 14, 90]), [-60, 90], hidden=True)\n',
              "import pandas as pd\n\ndef outliers(values):\n    s = pd.Series(values)\n    q1, q3 = s.quantile(0.25), s.quantile(0.75)\n    far = 1.5 * (q3 - q1)\n    return s[(s < q1 - far) | (s > q3 + far)].tolist()\n",
              "The example has every step. Put it in a function and return the last list."),
    ],
)

L["u16-l3"] = dict(
    objective="Measure how two columns move together, without mistaking it for a cause.",
    explain=[
        "**Correlation** is a number from -1 to 1. Near 1, both columns rise together. Near -1, one rises while the other falls. Near 0, there's no straight-line pattern. `df[\"a\"].corr(df[\"b\"])` gives it for two columns, and `df.corr(numeric_only=True)` for all of them.",
        "Always draw the scatter plot too. A perfect curve can have a correlation of 0, and a single outlier can create a high one from nothing.",
        "Correlation is **not** cause. Ice cream sales and drownings rise together because of a third thing: hot weather. To claim a cause you need an experiment, or at least a good look at what else changed.",
    ],
    example='import pandas as pd\n\ndf = pd.DataFrame({\n    "hours": [1, 2, 3, 4, 5],\n    "score": [50, 58, 69, 74, 85],\n    "games": [9, 8, 5, 4, 1],\n})\nprint(round(df["hours"].corr(df["score"]), 2))\nprint(round(df["hours"].corr(df["games"]), 2))',
    exercises=[
        output('import pandas as pd\na = pd.Series([1, 2, 3])\nb = pd.Series([10, 20, 30])\nprint(round(a.corr(b), 1))', ["1.0", "10.0", "0.0"], explain="They rise together in a perfectly straight line."),
        output('import pandas as pd\na = pd.Series([1, 2, 3])\nb = pd.Series([6, 4, 2])\nprint(round(a.corr(b), 1))', ["-1.0", "1.0", "-2.0"], explain="One rises while the other falls, in a straight line. It can't go below -1."),
        choice("Towns with more fire engines have more fires. What explains this best?", ["Bigger towns have more of both", "Fire engines cause fires", "Fires cause fire engines to appear at once", "It must be a mistake"], explain="Size is the hidden third thing."),
        choice("The correlation of two columns is 0. What do you know?", ["There's no straight-line pattern", "They have nothing to do with each other", "One column is empty", "They are the same"], explain="They could still follow a curve, so look at the plot."),
        match([["0.95", "Rise together, almost in a line"], ["-0.9", "One rises, the other falls"], ["0.02", "No straight-line pattern"], ["Scatter plot", "Shows what the number hides"]]),
        blanks("Fill the gap to get every pair of columns at once.", 'import pandas as pd\ndf = pd.DataFrame({"a": [1, 2, 3], "b": [2, 4, 6]})\nprint(df.___().loc["a", "b"].round(1))', ["corr", "mean", "pairs"], ["corr"], explain="`df.corr()` is a table with every column against every other.", expect="1.0"),
        write("Write `strongest(df, target)`: the name of the other column whose correlation with `target` is strongest, whether positive or negative. Every column holds numbers.",
              "import pandas as pd\n\ndef strongest(df, target):\n    pass\n",
              'check("negative counts too", lambda: strongest(pd.DataFrame({"y": [1, 2, 3, 4], "a": [1, 3, 2, 4], "b": [9, 7, 5, 3]}), "y"), "b")\ncheck("positive", lambda: strongest(pd.DataFrame({"a": [2, 4, 6, 9], "y": [1, 2, 3, 4], "b": [1, 5, 2, 3]}), "y"), "a")\n',
              "import pandas as pd\n\ndef strongest(df, target):\n    return df.corr()[target].drop(target).abs().idxmax()\n",
              "`df.corr()[target]` is one column of the table. Drop the target itself, take `.abs()`, then `.idxmax()`."),
    ],
)

L["u16-l4"] = dict(
    objective="Explore a new dataset in a fixed order, from first look to finding.",
    explain=[
        "**Exploratory data analysis** means getting to know the data before you model it. A good order: look at a few rows (`head`), check size and types (`shape`, `dtypes`), count the gaps (`isna().sum()`), look at each column alone, and only then at pairs.",
        "Data often lives in several tables. `orders.merge(customers, on=\"customer_id\", how=\"left\")` adds the customer's columns to each order. With `how=\"left\"` every order stays, even without a match; the default keeps only matches.",
        "Finish with a sentence, not a chart: \"Weekend orders are 30% larger, mostly because of one shop.\" Name the numbers behind it and what could be wrong with them. Then someone can act on it.",
    ],
    example='import pandas as pd\n\norders = pd.DataFrame({"customer_id": [1, 2, 2, 9], "total": [20, 35, 15, 50]})\ncustomers = pd.DataFrame({"customer_id": [1, 2], "city": ["Oslo", "Rome"]})\nall_rows = orders.merge(customers, on="customer_id", how="left")\nprint(all_rows)\nprint(all_rows["city"].isna().sum(), "order without a customer")',
    exercises=[
        arrange("Put the steps of exploring a new table in order.", ["df.head()  # what a row looks like", "df.isna().sum()  # what is missing", 'df["price"].describe()  # one column alone', "df.corr(numeric_only=True)  # columns together"],
                explain="From the whole table, to its gaps, to single columns, to pairs."),
        output('import pandas as pd\na = pd.DataFrame({"id": [1, 2, 3]})\nb = pd.DataFrame({"id": [2, 3, 4], "x": [5, 6, 7]})\nprint(len(a.merge(b, on="id")))', ["2", "3", "4"], explain="By default only ids found in both tables stay: 2 and 3."),
        output('import pandas as pd\na = pd.DataFrame({"id": [1, 2, 3]})\nb = pd.DataFrame({"id": [2, 3, 4], "x": [5, 6, 7]})\nprint(a.merge(b, on="id", how="left")["x"].isna().sum())', ["1", "0", "2"], explain="All of a stays. The id 1 has no match, so its x is missing."),
        choice("Which finding is the most useful?", ["Rainy days bring 20% fewer orders, based on 90 days", "The chart goes up and down", "The data has 12 columns", "Orders are interesting"], explain="It says what, how much, and how sure you can be."),
        choice("After a merge, your table has more rows than before. What happened?", ["An id appears more than once in the other table", "Pandas made a mistake", "Some values were missing", "The columns were sorted"], explain="Each match becomes a row. Check for repeated ids before you add anything up."),
        match([["head()", "First look at the rows"], ["dtypes", "Type of each column"], ["isna().sum()", "Gaps per column"], ["merge()", "Joins two tables"], ["how=\"left\"", "Keeps every row of the first table"]]),
        write("Write `sales_by_city(orders, customers)`: join on `customer_id`, then return a dictionary with the sum of `total` per `city`. Orders without a known customer don't count.",
              'import pandas as pd\norders = pd.DataFrame({"customer_id": [1, 2, 2, 9], "total": [20, 35, 15, 50]})\ncustomers = pd.DataFrame({"customer_id": [1, 2], "city": ["Oslo", "Rome"]})\n\ndef sales_by_city(orders, customers):\n    pass\n',
              'check("two cities", lambda: sales_by_city(orders, customers), {"Oslo": 20, "Rome": 50})\ncheck("shared city", lambda: sales_by_city(orders, pd.DataFrame({"customer_id": [1, 2, 9], "city": ["Oslo", "Rome", "Oslo"]})), {"Oslo": 70, "Rome": 50}, hidden=True)\n',
              'import pandas as pd\norders = pd.DataFrame({"customer_id": [1, 2, 2, 9], "total": [20, 35, 15, 50]})\ncustomers = pd.DataFrame({"customer_id": [1, 2], "city": ["Oslo", "Rome"]})\n\ndef sales_by_city(orders, customers):\n    both = orders.merge(customers, on="customer_id")\n    return both.groupby("city")["total"].sum().to_dict()\n',
              "`merge` keeps only matches by default. Then `groupby(\"city\")[\"total\"].sum().to_dict()`."),
    ],
)

L["u16-c"] = dict(
    objective="Write the report you'd want first for any dataset: one line of facts per column.",
    explain=[
        "For each column, report the number of missing values and the number of different values. For columns of numbers, add the mean, rounded to 1 decimal place. For the others, `mean` is `None`.",
        "`pd.api.types.is_numeric_dtype(df[name])` tells you whether a column holds numbers. `nunique()` counts different values and leaves out missing ones.",
    ],
    example='import pandas as pd\ndf = pd.DataFrame({"age": [30, None, 50], "city": ["Oslo", "Oslo", None]})\nprint(df["age"].isna().sum(), df["age"].nunique(), df["age"].mean())\nprint(pd.api.types.is_numeric_dtype(df["city"]))',
    exercises=[
        write("Write `report(df)`: a dictionary such as `{\"age\": {\"missing\": 1, \"different\": 2, \"mean\": 40.0}}`.",
              "import pandas as pd\n\ndef report(df):\n    pass\n",
              'check("numbers", lambda: report(pd.DataFrame({"age": [30, None, 50]})), {"age": {"missing": 1, "different": 2, "mean": 40.0}})\ncheck("text", lambda: report(pd.DataFrame({"city": ["Oslo", "Oslo", None]})), {"city": {"missing": 1, "different": 1, "mean": None}})\n'
              'check("two columns", lambda: report(pd.DataFrame({"a": [1, 2, 2], "b": ["x", "y", "z"]})), {"a": {"missing": 0, "different": 2, "mean": 1.7}, "b": {"missing": 0, "different": 3, "mean": None}}, hidden=True)\n',
              'import pandas as pd\n\ndef report(df):\n    out = {}\n    for name in df.columns:\n        col = df[name]\n        number = pd.api.types.is_numeric_dtype(col)\n        out[name] = {\n            "missing": int(col.isna().sum()),\n            "different": int(col.nunique()),\n            "mean": round(float(col.mean()), 1) if number else None,\n        }\n    return out\n',
              "Loop over `df.columns` and build one small dictionary per column. Turn NumPy numbers into plain ones with `int()` and `float()`."),
    ],
)

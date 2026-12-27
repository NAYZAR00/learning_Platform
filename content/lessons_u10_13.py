# Python Academy lesson content, units 10-13. Checked by verify_lessons.py.
# Units 10 and 11 use NumPy, pandas and scikit-learn, which the browser's
# Python (Pyodide) loads by itself; run the checker there for those lessons.
from lessons_u1_3 import arrange, blanks, choice, error, match, output, write

L = {}

# ============================== Unit 10: Data Science ==============================

L["u10-l1"] = dict(
    objective="Do maths on whole columns of numbers at once with NumPy arrays.",
    explain=[
        "NumPy is the number-crunching library under almost all data science in Python. Its main type is the array: `np.array([1, 2, 3])`.",
        "Maths on an array applies to every item at once, no loop needed: `a * 2` doubles each item and `a + b` adds two arrays item by item. This is called vectorisation, and it's much faster than a Python loop.",
        "Arrays have handy methods like `a.sum()`, `a.mean()` and `a.max()`. A condition gives a mask of True/False values, and `a[a > 2]` keeps only the matching items.",
    ],
    example="import numpy as np\n\na = np.array([1, 2, 3, 4])\nb = np.array([10, 20, 30, 40])\nprint(a * 2)\nprint(a + b)\nprint(a.sum(), a.mean())\nprint(a > 2)\nprint(a[a > 2])\nprint(np.arange(5))",
    exercises=[
        output("import numpy as np\na = np.array([1, 2, 3])\nprint(a * 10)", ["[10 20 30]", "[1, 2, 3, 1, 2, 3, ...]", "[10, 20, 30]"],
               explain="Each item is multiplied. NumPy prints arrays without commas."),
        output("import numpy as np\na = np.array([1, 2, 3])\nb = np.array([4, 5, 6])\nprint(a + b)", ["[5 7 9]", "[1 2 3 4 5 6]", "21"],
               explain="Arrays add item by item, unlike lists, which join."),
        output("import numpy as np\nscores = np.array([70, 80, 90])\nprint(scores.mean())", ["80.0", "240", "80"],
               explain="The mean is the total divided by the count: 240 / 3."),
        output("import numpy as np\na = np.array([5, 12, 3, 20])\nprint(a[a > 4])", ["[ 5 12 20]", "[12 20]", "[True True False True]"],
               explain="The mask keeps every item greater than 4. NumPy pads numbers so they line up."),
        blanks("Fill the gap to get the largest temperature.", "import numpy as np\ntemps = np.array([18, 25, 21])\nprint(temps.___())", ["max", "top", "biggest"], ["max"],
               explain="`max()` gives the largest item.", expect="25"),
        match([["np.array([...])", "Makes an array"], ["a * 2", "Doubles every item"], ["a.mean()", "Average of the items"], ["a[a > 0]", "Keeps the positive items"], ["np.arange(5)", "0 to 4 as an array"]]),
        error("import numpy as np\na = np.array([1, 2, 3])\nb = np.array([1, 2])\nprint(a + b)", 3, "The arrays have different lengths (3 and 2), so NumPy can't add them item by item.", raises="ValueError"),
        write("Using NumPy, set `fahrenheit` to an array with every value in `celsius` converted (× 9 / 5 + 32), and `hot` to how many are above 80°F. No loops.",
              "import numpy as np\ncelsius = np.array([10, 25, 30, 35])\n",
              'check("fahrenheit", lambda: fahrenheit.tolist(), [50.0, 77.0, 86.0, 95.0])\ncheck("hot", lambda: int(hot), 2)\ncheck("no loop", lambda: "for " not in _CODE and "while " not in _CODE, True)\n'
              'check("computed from celsius", lambda: bool((fahrenheit == celsius * 9 / 5 + 32).all()), True, hidden=True)\n',
              "import numpy as np\ncelsius = np.array([10, 25, 30, 35])\nfahrenheit = celsius * 9 / 5 + 32\nhot = (fahrenheit > 80).sum()\n",
              "`celsius * 9 / 5 + 32` converts them all. `(fahrenheit > 80).sum()` counts the Trues."),
    ],
)

L["u10-l2"] = dict(
    objective="Load and explore a table of data with a pandas DataFrame.",
    explain=[
        "pandas is the spreadsheet of Python. A **DataFrame** is a table with named columns; each column is a **Series**. `pd.DataFrame({\"name\": [...], \"age\": [...]})` builds one from a dictionary, and `pd.read_csv(\"file.csv\")` loads one from a file.",
        "`df.shape` gives (rows, columns). `df[\"age\"]` picks a column, and column methods like `.mean()` and `.max()` work like NumPy's.",
        "Filter rows with a condition: `df[df[\"age\"] > 30]`. Sort with `df.sort_values(\"age\")`, and look at the first rows with `df.head()`.",
    ],
    example='import pandas as pd\n\ndf = pd.DataFrame({\n    "name": ["Ana", "Bo", "Cy", "Di"],\n    "age": [34, 25, 41, 29],\n    "city": ["Paris", "Oslo", "Paris", "Rome"],\n})\nprint(df)\nprint(df.shape)\nprint(df["age"].mean())\nprint(df[df["age"] > 30]["name"].tolist())\nprint(df["city"].value_counts()["Paris"])',
    exercises=[
        output('import pandas as pd\ndf = pd.DataFrame({"a": [1, 2, 3], "b": [4, 5, 6]})\nprint(df.shape)', ["(3, 2)", "(2, 3)", "6"],
               explain="3 rows and 2 columns."),
        output('import pandas as pd\ndf = pd.DataFrame({"price": [10, 20, 30]})\nprint(df["price"].sum())', ["60", "30", "[10, 20, 30]"],
               explain="Column methods work on the whole column."),
        output('import pandas as pd\ndf = pd.DataFrame({"name": ["Ana", "Bo", "Cy"], "age": [34, 25, 41]})\nprint(df[df["age"] > 30]["name"].tolist())', ["['Ana', 'Cy']", "['Bo']", "['Ana', 'Bo', 'Cy']"],
               explain="The condition keeps the rows where age is over 30."),
        output('import pandas as pd\ndf = pd.DataFrame({"name": ["Ana", "Bo", "Cy"], "age": [34, 25, 41]})\nprint(df.sort_values("age")["name"].tolist())', ["['Bo', 'Ana', 'Cy']", "['Cy', 'Ana', 'Bo']", "['Ana', 'Bo', 'Cy']"],
               explain="Sorted from youngest to oldest."),
        blanks("Fill the gap to list the column names.", 'import pandas as pd\ndf = pd.DataFrame({"x": [1], "y": [2]})\nprint(list(df.___))', ["columns", "names", "keys_"], ["columns"],
               explain="`df.columns` holds the column names.", expect="['x', 'y']"),
        match([["DataFrame", "A whole table"], ["Series", "One column"], ["df.shape", "(rows, columns)"], ["df[df.x > 0]", "Keeps matching rows"], ["pd.read_csv()", "Loads a table from a file"]]),
        error('import pandas as pd\ndf = pd.DataFrame({"Name": ["Ana"], "Age": [34]})\nprint(df["age"])', 2, "Column names are case-sensitive: the column is `\"Age\"`, not `\"age\"`.", raises="KeyError"),
        write("From `df`, set `avg_paris` to the average salary of people in Paris, and `top` to the name of the highest earner.",
              'import pandas as pd\ndf = pd.DataFrame({\n    "name": ["Ana", "Bo", "Cy", "Di"],\n    "city": ["Paris", "Oslo", "Paris", "Rome"],\n    "salary": [52000, 61000, 48000, 75000],\n})\n',
              'check("avg_paris", lambda: float(avg_paris), 50000.0)\ncheck("top", lambda: top, "Di")\n',
              'import pandas as pd\ndf = pd.DataFrame({\n    "name": ["Ana", "Bo", "Cy", "Di"],\n    "city": ["Paris", "Oslo", "Paris", "Rome"],\n    "salary": [52000, 61000, 48000, 75000],\n})\navg_paris = df[df["city"] == "Paris"]["salary"].mean()\ntop = df.sort_values("salary")["name"].tolist()[-1]\n',
              'Filter with `df[df["city"] == "Paris"]`, then take `["salary"].mean()`. For the top earner, sort by salary and take the last name.'),
    ],
)

L["u10-l3"] = dict(
    objective="Find and fix missing values, duplicates and messy text in a dataset.",
    explain=[
        "Real data is messy. Missing values show up as `NaN` (not a number). `df.isna().sum()` counts them in each column.",
        "You can drop rows with gaps (`df.dropna()`) or fill them in, for example with the column's average: `df[\"age\"].fillna(df[\"age\"].mean())`. Dropping loses data; filling guesses it. Choose on purpose.",
        "`df.drop_duplicates()` removes repeated rows. Text often needs tidying: `df[\"city\"].str.strip().str.lower()` removes stray spaces and evens out capitals, so \" Paris\" and \"paris\" count as the same city.",
    ],
    example='import pandas as pd\n\ndf = pd.DataFrame({\n    "city": [" Paris", "paris", "Oslo", "Oslo"],\n    "age": [30, None, 40, 40],\n})\nprint(df.isna().sum()["age"])\ndf["age"] = df["age"].fillna(df["age"].mean())\ndf["city"] = df["city"].str.strip().str.lower()\nprint(df)\nprint(len(df.drop_duplicates()))',
    exercises=[
        output('import pandas as pd\ndf = pd.DataFrame({"x": [1, None, 3, None]})\nprint(df["x"].isna().sum())', ["2", "4", "0"], explain="Two values are missing."),
        output('import pandas as pd\ndf = pd.DataFrame({"x": [1, None, 3]})\nprint(len(df.dropna()))', ["2", "3", "1"], explain="The row with the gap is dropped, leaving 2."),
        output('import pandas as pd\ndf = pd.DataFrame({"x": [2.0, None, 4.0]})\nprint(df["x"].fillna(df["x"].mean()).tolist())', ["[2.0, 3.0, 4.0]", "[2.0, 0.0, 4.0]", "[2.0, 4.0]"],
               explain="The mean of the known values is 3, and it fills the gap."),
        output('import pandas as pd\ndf = pd.DataFrame({"a": [1, 1, 2], "b": ["x", "x", "y"]})\nprint(len(df.drop_duplicates()))', ["2", "3", "1"], explain="The first two rows are identical, so one is removed."),
        blanks("Fill the gaps so all three spellings become the same city.", 'import pandas as pd\ns = pd.Series([" Rome", "rome ", "ROME"])\nprint(s.str.___().str.___().unique().tolist())',
               ["strip", "lower", "upper", "title"], ["strip", "lower"], explain="Remove the spaces, then make the case the same.", expect="['rome']"),
        match([["NaN", "A missing value"], ["isna()", "Finds missing values"], ["dropna()", "Removes rows with gaps"], ["fillna(v)", "Fills gaps with v"], ["drop_duplicates()", "Removes repeated rows"]]),
        choice("A column of ages has 2 missing values out of 10,000. What's usually reasonable?", ["Fill them with the median or mean, or drop those rows", "Delete the whole column", "Replace them with 0", "Stop the analysis"],
               explain="With so few gaps, either way barely changes the data. Filling with 0 would distort the average age."),
        write("Clean `df`: tidy the `city` column (strip spaces, lower case), fill missing `score` values with the column's mean, then remove duplicate rows. Store the result in `clean`.",
              'import pandas as pd\ndf = pd.DataFrame({\n    "city": ["Oslo", " oslo", "Rome", "Rome"],\n    "score": [80.0, 80.0, None, 60.0],\n})\n',
              'check("cities", lambda: clean["city"].tolist(), ["oslo", "rome", "rome"])\ncheck("no gaps", lambda: int(clean["score"].isna().sum()), 0)\n'
              'check("filled with the mean", lambda: clean["score"].tolist(), [80.0, 220 / 3, 60.0])\n',
              'import pandas as pd\ndf = pd.DataFrame({\n    "city": ["Oslo", " oslo", "Rome", "Rome"],\n    "score": [80.0, 80.0, None, 60.0],\n})\nclean = df.copy()\nclean["city"] = clean["city"].str.strip().str.lower()\nclean["score"] = clean["score"].fillna(clean["score"].mean())\nclean = clean.drop_duplicates()\n',
              "Work on `clean = df.copy()`. Tidy the city text, fill the score with its mean, then `drop_duplicates()` last, once the two Oslo rows match."),
    ],
)

L["u10-l4"] = dict(
    objective="Choose the right chart for your data, and draw a simple one.",
    explain=[
        "Charts make patterns visible. A **bar chart** compares categories, a **line chart** shows change over time, a **scatter plot** shows how two numbers relate, and a **histogram** shows how values are spread.",
        "In Python, charts are usually drawn with matplotlib: `plt.bar(names, values)`, `plt.plot(days, temps)` or `plt.scatter(x, y)`, then `plt.show()`. pandas can plot directly too: `df.plot()`.",
        "Every chart needs a clear title and labelled axes. Here we draw charts out of text, which works anywhere and shows what a bar chart really is: lengths proportional to values.",
    ],
    example='sales = {"Mon": 3, "Tue": 7, "Wed": 5}\nfor day, n in sales.items():\n    print(f"{day} {\'#\' * n} {n}")',
    exercises=[
        choice("Which chart best shows a company's monthly revenue over two years?", ["Line chart", "Pie chart", "Scatter plot", "Histogram"], explain="Change over time is what line charts are for."),
        choice("Which chart shows whether taller people tend to weigh more?", ["Scatter plot", "Bar chart", "Line chart", "Pie chart"], explain="A scatter plot shows how two numbers relate."),
        choice("You have the exam scores of 500 students. Which chart shows how they're spread out?", ["Histogram", "Line chart", "Scatter plot", "A table"], explain="A histogram groups values into ranges and counts each."),
        match([["Bar chart", "Compares categories"], ["Line chart", "Change over time"], ["Scatter plot", "Two numbers together"], ["Histogram", "Spread of values"]]),
        output('for name, n in [("A", 2), ("B", 4)]:\n    print(name, "*" * n)', ["A **\nB ****", "A 2\nB 4", "A ******"], explain="`\"*\" * n` repeats the star n times."),
        blanks("Fill the gap to draw a line chart with matplotlib.", "import matplotlib.pyplot as plt\nplt.___([1, 2, 3], [5, 3, 6])\nplt.show()", ["plot", "bar", "line"], ["plot"],
               explain="`plt.plot` draws a line chart; `plt.bar` draws bars."),
        choice("What does every good chart need?", ["A title and labelled axes", "At least five colours", "3D effects", "A pie shape"], explain="Without labels, readers have to guess what they're looking at."),
        write("Write `text_chart(data)` that takes a dictionary and returns a list of lines like `\"Mon | ### 3\"`, one per key, with one `#` per unit.",
              "def text_chart(data):\n    pass\n",
              'check("two days", lambda: text_chart({"Mon": 3, "Tue": 1}), ["Mon | ### 3", "Tue | # 1"])\ncheck("zero", lambda: text_chart({"Sun": 0}), ["Sun |  0"], hidden=True)\n',
              'def text_chart(data):\n    return [f"{k} | {\'#\' * v} {v}" for k, v in data.items()]\n',
              'For each key and value, build `f"{k} | {\'#\' * v} {v}"`.'),
    ],
)

L["u10-c"] = dict(
    objective="Rescale numbers to the 0–1 range, a common step before training a model.",
    explain=[
        "Min-max scaling maps the smallest value to 0 and the largest to 1: `(x - min) / (max - min)`. It stops big numbers (like salaries) drowning out small ones (like ages) in a model.",
        "Return a plain list, rounded to 3 decimal places. If all values are equal, return all zeros instead of dividing by zero.",
    ],
    example="values = [10, 20, 30]\nprint(min(values), max(values))",
    exercises=[
        write("Write `min_max(values)`.",
              "def min_max(values):\n    pass\n",
              'check("[10, 20, 30]", lambda: min_max([10, 20, 30]), [0.0, 0.5, 1.0])\ncheck("[5, 1, 3]", lambda: min_max([5, 1, 3]), [1.0, 0.0, 0.5])\n'
              'check("thirds", lambda: min_max([0, 1, 3]), [0.0, 0.333, 1.0], hidden=True)\ncheck("all equal", lambda: min_max([4, 4]), [0.0, 0.0], hidden=True)\n'
              'check("negative values", lambda: min_max([-10, 0, 10]), [0.0, 0.5, 1.0], hidden=True)\n',
              "def min_max(values):\n    lo, hi = min(values), max(values)\n    if hi == lo:\n        return [0.0 for _ in values]\n    return [round((x - lo) / (hi - lo), 3) for x in values]\n",
              "Find `lo = min(values)` and `hi = max(values)`. Handle `hi == lo` first, then round each `(x - lo) / (hi - lo)`."),
    ],
)

# ============================== Unit 11: Machine Learning ==============================

L["u11-l1"] = dict(
    objective="Train your first model with scikit-learn and understand supervised learning.",
    explain=[
        "In supervised learning you show a model examples with the right answers. The inputs are **features** (called `X`) and the answers are **labels** (called `y`). The model learns a rule that maps X to y.",
        "Predicting a number (a house price) is **regression**. Predicting a category (spam or not) is **classification**.",
        "scikit-learn models all work the same way: make one, `model.fit(X, y)` to learn, then `model.predict(new_X)`. X is a list of rows, so even one feature is written `[[1], [2], [3]]`.",
    ],
    example="from sklearn.linear_model import LinearRegression\n\nX = [[1], [2], [3], [4]]   # hours studied\ny = [52, 61, 70, 79]       # exam score\nmodel = LinearRegression()\nmodel.fit(X, y)\nprint(round(model.predict([[5]])[0], 1))\nprint(round(model.coef_[0], 1), round(model.intercept_, 1))",
    exercises=[
        match([["Features (X)", "The inputs"], ["Labels (y)", "The right answers"], ["fit()", "Learns from examples"], ["predict()", "Answers new questions"]]),
        choice("Predicting tomorrow's temperature in °C is…", ["Regression", "Classification", "Clustering", "Sorting"], explain="The answer is a number on a scale."),
        choice("Deciding whether a photo shows a cat or a dog is…", ["Classification", "Regression", "Reinforcement", "Compression"], explain="The answer is one of a few categories."),
        output("from sklearn.linear_model import LinearRegression\nmodel = LinearRegression()\nmodel.fit([[1], [2], [3]], [2, 4, 6])\nprint(round(float(model.predict([[10]])[0])))", ["20", "10", "6"],
               explain="The model learned y = 2x, so 10 gives 20."),
        output("from sklearn.tree import DecisionTreeClassifier\nX = [[1], [2], [8], [9]]\ny = [\"small\", \"small\", \"big\", \"big\"]\nmodel = DecisionTreeClassifier().fit(X, y)\nprint(model.predict([[7]])[0])", ["big", "small", "7"],
               explain="7 is much closer to the big examples, so the tree splits it that way."),
        blanks("Fill the gaps to train and use the model.", "from sklearn.linear_model import LinearRegression\nm = LinearRegression()\nm.___([[0], [1]], [1, 3])\nprint(round(float(m.___([[2]])[0])))",
               ["fit", "predict", "train", "guess"], ["fit", "predict"], explain="`fit` learns, `predict` answers.", expect="5"),
        error("from sklearn.linear_model import LinearRegression\nmodel = LinearRegression()\nmodel.fit([1, 2, 3], [2, 4, 6])", 2, "X must be a list of rows: `[[1], [2], [3]]`, even when there's only one feature.", raises="ValueError"),
        write("Train a `LinearRegression` on `sizes` (square metres) and `prices`, then set `guess` to its predicted price for 100 m², rounded to a whole number.",
              "from sklearn.linear_model import LinearRegression\nsizes = [[50], [70], [90], [120]]\nprices = [150000, 210000, 270000, 360000]\n",
              'check("guess", lambda: guess, 300000)\ncheck("uses fit", lambda: ".fit(" in _CODE, True)\n',
              "from sklearn.linear_model import LinearRegression\nsizes = [[50], [70], [90], [120]]\nprices = [150000, 210000, 270000, 360000]\nmodel = LinearRegression()\nmodel.fit(sizes, prices)\nguess = round(float(model.predict([[100]])[0]))\n",
              "Make a model, `fit(sizes, prices)`, then `round(float(model.predict([[100]])[0]))`."),
    ],
)

L["u11-l2"] = dict(
    objective="Measure a model fairly by testing it on data it has never seen.",
    explain=[
        "A model that's tested on its own training data is like a student who marks their own homework with the answer sheet. To know how it will do on new data, hold some data back.",
        "`train_test_split(X, y, test_size=0.25)` shuffles the rows and keeps 25% aside. You `fit` on the training part and `score` on the test part.",
        "`random_state=0` makes the shuffle the same every run, so results can be repeated. Never let test data leak into training, or the score will look better than reality.",
    ],
    example="from sklearn.model_selection import train_test_split\nfrom sklearn.neighbors import KNeighborsClassifier\nfrom sklearn.datasets import load_iris\n\nX, y = load_iris(return_X_y=True)\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=0)\nprint(len(X_train), len(X_test))\nmodel = KNeighborsClassifier().fit(X_train, y_train)\nprint(round(model.score(X_test, y_test), 2))",
    exercises=[
        output("from sklearn.model_selection import train_test_split\nX = list(range(20))\ntrain, test = train_test_split(X, test_size=0.25, random_state=0)\nprint(len(train), len(test))", ["15 5", "5 15", "20 20"],
               explain="25% of 20 rows is 5 for testing; 15 remain for training."),
        choice("Why test on data the model hasn't seen?", ["To estimate how it will do on new, real data", "Because testing on training data is slower", "Scikit-learn requires it", "To use less memory"],
               explain="The point of a model is to work on new examples."),
        choice("A model scores 100% on its training data and 60% on its test data. What's most likely happening?", ["It memorised the training data", "The test data is wrong", "It is perfect", "The split was too large"],
               explain="A big gap between training and test scores is the classic sign of overfitting, coming up next."),
        match([["Training set", "Data the model learns from"], ["Test set", "Held back to check it"], ["test_size=0.2", "20% kept for testing"], ["random_state", "Makes the shuffle repeatable"]]),
        blanks("Fill the gap so 30% of the data is kept for testing.", "from sklearn.model_selection import train_test_split\nX = list(range(10))\ntr, te = train_test_split(X, ___=0.3, random_state=1)\nprint(len(te))",
               ["test_size", "train_size", "split"], ["test_size"], explain="`test_size` is the share held back.", expect="3"),
        arrange("Order the steps of a fair evaluation.", ["X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0)", "model = KNeighborsClassifier()", "model.fit(X_train, y_train)", "print(model.score(X_test, y_test) > 0.8)"],
                explain="Split first, train on the training part, score on the test part.", expect=None),
        choice("You scale your data using the min and max of the **whole** dataset, then split. What's the problem?", ["Information from the test set leaked into training", "Nothing", "Scaling should be skipped", "The split will fail"],
               explain="Fit any preparation steps on the training data only, then apply them to the test data."),
        write("Split `X, y` with `test_size=0.25` and `random_state=0`, train a `DecisionTreeClassifier(random_state=0)` on the training part, and set `accuracy` to its score on the test part.",
              "from sklearn.datasets import load_iris\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.tree import DecisionTreeClassifier\nX, y = load_iris(return_X_y=True)\n",
              'check("test set size", lambda: len(X_test), 38)\ncheck("accuracy is high", lambda: accuracy > 0.9, True)\ncheck("scored on the test set", lambda: "X_test" in _CODE.split("score(")[-1], True)\n',
              "from sklearn.datasets import load_iris\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.tree import DecisionTreeClassifier\nX, y = load_iris(return_X_y=True)\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=0)\nmodel = DecisionTreeClassifier(random_state=0).fit(X_train, y_train)\naccuracy = model.score(X_test, y_test)\n",
              "`X_train, X_test, y_train, y_test = train_test_split(...)`, then fit on the train parts and `score(X_test, y_test)`."),
    ],
)

L["u11-l3"] = dict(
    objective="Judge a classifier with accuracy, precision and recall.",
    explain=[
        "**Accuracy** is the share of predictions that are right. It can mislead: if only 1% of emails are spam, a model that always says \"not spam\" is 99% accurate and useless.",
        "**Precision**: of the items the model flagged, how many really were positive? **Recall**: of all the real positives, how many did the model catch?",
        "Counting the four outcomes (true positives, false positives, true negatives, false negatives) gives you every metric. A medical test wants high recall; a spam filter wants high precision so real mail isn't lost.",
    ],
    example="actual    = [1, 1, 0, 0, 1, 0]\npredicted = [1, 0, 0, 1, 1, 0]\ntp = sum(a == 1 and p == 1 for a, p in zip(actual, predicted))\nfp = sum(a == 0 and p == 1 for a, p in zip(actual, predicted))\nfn = sum(a == 1 and p == 0 for a, p in zip(actual, predicted))\nprint(\"accuracy\", sum(a == p for a, p in zip(actual, predicted)) / len(actual))\nprint(\"precision\", tp / (tp + fp))\nprint(\"recall\", round(tp / (tp + fn), 3))",
    exercises=[
        output("actual = [1, 0, 1, 1]\npred = [1, 0, 0, 1]\nprint(sum(a == p for a, p in zip(actual, pred)) / len(actual))", ["0.75", "0.5", "3"], explain="3 of 4 predictions are right."),
        choice("A model flags 10 emails as spam; 8 of them really are. What is its precision?", ["0.8", "0.2", "8", "It depends on recall"], explain="Precision = right flags ÷ all flags = 8 / 10."),
        choice("There are 20 sick patients and a test finds 15 of them. What is its recall?", ["0.75", "0.25", "15", "0.15"], explain="Recall = caught ÷ all real positives = 15 / 20."),
        choice("Only 1 in 100 transactions is fraud. A model always says \"not fraud\". Its accuracy is…", ["99%, yet it catches no fraud", "1%", "50%", "0%"], explain="That's why accuracy alone can't be trusted on unbalanced data."),
        output("from sklearn.metrics import accuracy_score, recall_score\ny_true = [1, 1, 0, 0]\ny_pred = [1, 0, 0, 0]\nprint(accuracy_score(y_true, y_pred), recall_score(y_true, y_pred))", ["0.75 0.5", "0.5 0.75", "0.75 1.0"],
               explain="3 of 4 right; 1 of the 2 real positives caught."),
        match([["Accuracy", "Share of all predictions that are right"], ["Precision", "Flagged items that were right"], ["Recall", "Real positives that were caught"], ["False negative", "A positive the model missed"]]),
        choice("A cancer screening test should above all have high…", ["Recall: miss as few real cases as possible", "Precision: never raise a false alarm", "Speed", "Accuracy, whatever the balance"],
               explain="Missing a real case is far worse than a follow-up check that turns out fine."),
        write("Write `precision_recall(actual, predicted)` that returns a tuple `(precision, recall)`, each rounded to 2 decimal places. Use 0.0 when a value would divide by zero.",
              "def precision_recall(actual, predicted):\n    pass\n",
              'check("example", lambda: precision_recall([1, 1, 0, 0, 1], [1, 0, 0, 1, 1]), (0.67, 0.67))\ncheck("perfect", lambda: precision_recall([1, 0], [1, 0]), (1.0, 1.0))\n'
              'check("never predicts positive", lambda: precision_recall([1, 0], [0, 0]), (0.0, 0.0), hidden=True)\n',
              "def precision_recall(actual, predicted):\n    tp = sum(a == 1 and p == 1 for a, p in zip(actual, predicted))\n    fp = sum(a == 0 and p == 1 for a, p in zip(actual, predicted))\n    fn = sum(a == 1 and p == 0 for a, p in zip(actual, predicted))\n    precision = tp / (tp + fp) if tp + fp else 0.0\n    recall = tp / (tp + fn) if tp + fn else 0.0\n    return round(precision, 2), round(recall, 2)\n",
              "Count tp, fp and fn with `zip`. precision = tp / (tp + fp), recall = tp / (tp + fn), guarding against zero."),
    ],
)

L["u11-l4"] = dict(
    objective="Spot overfitting and underfitting, and know how to fix them.",
    explain=[
        "**Overfitting** is memorising instead of learning: the model fits the training data's noise, scores brilliantly on it and poorly on new data. **Underfitting** is the opposite: the model is too simple to capture the pattern, so it does badly on both.",
        "Compare the training score with the test score. A big gap means overfitting; both low means underfitting.",
        "Fixes for overfitting: more data, a simpler model (like a shallower tree with `max_depth`), or regularisation. Fixes for underfitting: a more powerful model or better features.",
    ],
    example="from sklearn.datasets import load_breast_cancer\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.tree import DecisionTreeClassifier\n\nX, y = load_breast_cancer(return_X_y=True)\nX_tr, X_te, y_tr, y_te = train_test_split(X, y, random_state=0)\nfor depth in [1, 3, None]:\n    m = DecisionTreeClassifier(max_depth=depth, random_state=0).fit(X_tr, y_tr)\n    print(depth, round(m.score(X_tr, y_tr), 2), round(m.score(X_te, y_te), 2))",
    exercises=[
        choice("Training score 0.99, test score 0.70. What's the diagnosis?", ["Overfitting", "Underfitting", "A good fit", "A bug in the test set"], explain="A large gap means it memorised the training data."),
        choice("Training score 0.55, test score 0.53. What's the diagnosis?", ["Underfitting", "Overfitting", "A perfect fit", "Data leakage"], explain="Both are low: the model is too simple for the pattern."),
        choice("Which change usually reduces overfitting in a decision tree?", ["Limit its max_depth", "Make it deeper", "Train on fewer rows", "Test on the training set"], explain="A shallower tree can't memorise as much detail."),
        match([["Overfitting", "Great on training, poor on new data"], ["Underfitting", "Poor on both"], ["More data", "Helps against overfitting"], ["Regularisation", "Penalises over-complex models"]]),
        output("train, test = 0.98, 0.72\ngap = train - test\nprint(\"overfit\" if gap > 0.1 else \"ok\")", ["overfit", "ok", "0.26"], explain="The gap is 0.26, well over 0.1."),
        blanks("Fill the gap to limit the tree to 3 levels.", "from sklearn.tree import DecisionTreeClassifier\nm = DecisionTreeClassifier(___=3)\nprint(m.max_depth)", ["max_depth", "depth", "levels"], ["max_depth"],
               explain="`max_depth` caps how many questions the tree can ask in a row.", expect="3"),
        choice("A straight line is fitted to data that clearly curves. This is an example of…", ["Underfitting", "Overfitting", "Leakage", "Regularisation"], explain="A straight line is too simple to follow a curve."),
        write("Write `diagnose(train_score, test_score)` that returns `\"underfit\"` if both scores are below 0.7, `\"overfit\"` if the train score is more than 0.1 above the test score, and `\"good\"` otherwise.",
              "def diagnose(train_score, test_score):\n    pass\n",
              'check("overfit", lambda: diagnose(0.99, 0.75), "overfit")\ncheck("underfit", lambda: diagnose(0.6, 0.58), "underfit")\ncheck("good", lambda: diagnose(0.91, 0.88), "good")\n'
              'check("low and gapped counts as underfit", lambda: diagnose(0.69, 0.4), "underfit", hidden=True)\n',
              'def diagnose(train_score, test_score):\n    if train_score < 0.7 and test_score < 0.7:\n        return "underfit"\n    if train_score - test_score > 0.1:\n        return "overfit"\n    return "good"\n',
              "Check underfitting first, then the gap, then return \"good\"."),
    ],
)

L["u11-c"] = dict(
    objective="Build the k-nearest neighbours classifier from scratch.",
    explain=[
        "k-nearest neighbours (kNN) is the simplest classifier: to label a new point, find the `k` training points closest to it and take the most common label among them.",
        "Write `knn_predict(points, labels, query, k)`. Use straight-line distance. If there's a tie in the vote, pick the label of the single nearest point. Don't use scikit-learn.",
    ],
    example="from collections import Counter\nprint(Counter([\"a\", \"b\", \"a\"]).most_common(1))",
    exercises=[
        write("Write `knn_predict(points, labels, query, k)`.",
              "import math\n\ndef knn_predict(points, labels, query, k):\n    pass\n",
              '_P = [[1, 1], [1, 2], [2, 1], [8, 8], [8, 9], [9, 8]]\n_Y = ["red", "red", "red", "blue", "blue", "blue"]\n'
              'check("near the reds", lambda: knn_predict(_P, _Y, [2, 2], 3), "red")\ncheck("near the blues", lambda: knn_predict(_P, _Y, [7, 7], 3), "blue")\n'
              'check("k = 1", lambda: knn_predict(_P, _Y, [5, 5.5], 1), "blue", hidden=True)\n'
              'check("tie goes to the nearest", lambda: knn_predict([[0], [3], [10]], ["a", "b", "c"], [1], 2), "a", hidden=True)\n'
              'check("no sklearn", lambda: "sklearn" not in _CODE, True, hidden=True)\n',
              "import math\n\ndef knn_predict(points, labels, query, k):\n    ranked = sorted(zip(points, labels), key=lambda pl: math.dist(pl[0], query))\n    nearest = [label for _, label in ranked[:k]]\n    best = max(nearest.count(l) for l in nearest)\n    for label in nearest:\n        if nearest.count(label) == best:\n            return label\n",
              "Sort the (point, label) pairs by `math.dist(point, query)`, keep the first k labels, and return the most common, checking them nearest-first so ties go to the nearest."),
    ],
)

# ============================== Unit 12: Deep Learning ==============================

L["u12-l1"] = dict(
    objective="See how an artificial neuron and a layer of neurons turn inputs into outputs.",
    explain=[
        "An artificial neuron multiplies each input by a **weight**, adds them up, adds a **bias**, and passes the result through an activation function. The weights say how much each input matters.",
        "A **layer** is several neurons looking at the same inputs, each with its own weights. A layer with 3 inputs and 2 neurons has a 2×3 grid of weights, which is the matrix-times-vector from unit 9.",
        "A neural network stacks layers: the outputs of one become the inputs of the next. \"Deep\" learning just means many layers. Training is finding good weights.",
    ],
    example="def neuron(inputs, weights, bias):\n    return sum(x * w for x, w in zip(inputs, weights)) + bias\n\ninputs = [1.0, 2.0, 3.0]\nprint(neuron(inputs, [0.5, -1.0, 2.0], 1.0))\n\nlayer = [([0.5, -1.0, 2.0], 1.0), ([1.0, 1.0, 1.0], 0.0)]\nprint([neuron(inputs, w, b) for w, b in layer])",
    exercises=[
        output("inputs = [2, 3]\nweights = [4, 1]\nbias = 5\nprint(sum(x * w for x, w in zip(inputs, weights)) + bias)", ["16", "14", "11"], explain="2×4 + 3×1 + 5 = 16."),
        output("x = [1, 1]\nlayer = [[1, 2], [3, 4], [0, 1]]\nprint([sum(a * b for a, b in zip(w, x)) for w in layer])", ["[3, 7, 1]", "[4, 6]", "11"], explain="One output per neuron: three neurons, three numbers."),
        choice("What does a weight control?", ["How much an input affects the neuron", "How many layers there are", "The learning rate", "The number of inputs"], explain="A big weight means that input matters a lot; negative means it pushes the other way."),
        choice("A layer has 4 inputs and 3 neurons. How many weights does it have (not counting biases)?", ["12", "7", "4", "3"], explain="Each of the 3 neurons has one weight per input: 3 × 4."),
        match([["Weight", "Importance of an input"], ["Bias", "A constant added to the sum"], ["Layer", "Neurons that share inputs"], ["Deep network", "Many stacked layers"]]),
        blanks("Fill the gap so the neuron adds its bias.", "def neuron(xs, ws, b):\n    return sum(x * w for x, w in zip(xs, ws)) ___ b\n\nprint(neuron([1, 2], [3, 4], 10))", ["+", "*", "-"], ["+"],
               explain="The bias is added after the weighted sum.", expect="21"),
        output("def layer(x, weights, biases):\n    return [sum(a * b for a, b in zip(w, x)) + bias for w, bias in zip(weights, biases)]\n\nh = layer([1, 2], [[1, 0], [0, 1]], [0, 0])\nprint(layer(h, [[1, 1]], [1]))", ["[4]", "[3]", "[1, 2]"],
               explain="The first layer passes [1, 2] through; the second adds them and its bias: 1 + 2 + 1."),
        write("Write `dense(x, weights, biases)` that returns one output per neuron: each neuron's weighted sum of `x` plus its bias.",
              "def dense(x, weights, biases):\n    pass\n",
              'check("two neurons", lambda: dense([1, 2], [[1, 1], [2, -1]], [0, 5]), [3, 5])\ncheck("one neuron", lambda: dense([3], [[2]], [1]), [7])\n'
              'check("three inputs", lambda: dense([1, 0, 2], [[1, 1, 1]], [-3]), [0], hidden=True)\n',
              "def dense(x, weights, biases):\n    return [sum(a * w for a, w in zip(x, row)) + b for row, b in zip(weights, biases)]\n",
              "Loop over `zip(weights, biases)`; for each, `sum(a * w for a, w in zip(x, row)) + b`."),
    ],
)

L["u12-l2"] = dict(
    objective="Understand activation functions and why networks need them.",
    explain=[
        "Without activation functions, stacking layers would be pointless: layers of weighted sums still add up to one big weighted sum, a straight line. Activations bend the line, so networks can learn curves.",
        "**ReLU** is the most common: `max(0, x)`. Negative values become 0, positive ones pass through. **Sigmoid**, `1 / (1 + e^-x)`, squashes any number into 0 to 1, handy for probabilities.",
        "**tanh** squashes into −1 to 1. Output layers often use sigmoid (yes/no) or softmax (choose one of many), which is this unit's challenge.",
    ],
    example="import math\n\ndef relu(x):\n    return max(0, x)\n\ndef sigmoid(x):\n    return 1 / (1 + math.exp(-x))\n\nfor x in [-2, 0, 2]:\n    print(x, relu(x), round(sigmoid(x), 3), round(math.tanh(x), 3))",
    exercises=[
        output("def relu(x):\n    return max(0, x)\n\nprint([relu(x) for x in [-3, 0, 5]])", ["[0, 0, 5]", "[-3, 0, 5]", "[3, 0, 5]"], explain="Negatives become 0; positives pass through."),
        output("import math\nprint(1 / (1 + math.exp(0)))", ["0.5", "1.0", "0.0"], explain="Sigmoid of 0 is exactly halfway: 1 / (1 + 1)."),
        choice("What range does sigmoid output?", ["Between 0 and 1", "Between −1 and 1", "0 or positive", "Any number"], explain="That's why it's used for probabilities."),
        choice("Why do neural networks need activation functions?", ["Without them, all the layers collapse into one straight-line model", "They make training slower but safer", "They store the weights", "They count the layers"],
               explain="Non-linear activations let networks learn curved patterns."),
        match([["ReLU", "max(0, x)"], ["Sigmoid", "Squashes to 0…1"], ["tanh", "Squashes to −1…1"], ["Softmax", "Turns scores into probabilities"]]),
        blanks("Fill the gap so this is ReLU.", "def relu(x):\n    return ___(0, x)\n\nprint(relu(-4), relu(4))", ["max", "min", "abs"], ["max"], explain="ReLU keeps the bigger of 0 and x.", expect="0 4"),
        output("import math\nbig = 1 / (1 + math.exp(-10))\nprint(big > 0.99)", ["True", "False", "1"], explain="Large inputs push sigmoid very close to 1."),
        write("Write `leaky_relu(x, slope=0.01)`: like ReLU, but negative inputs are multiplied by `slope` instead of becoming 0.",
              "def leaky_relu(x, slope=0.01):\n    pass\n",
              'check("positive", lambda: leaky_relu(5), 5)\ncheck("negative", lambda: leaky_relu(-100), -1.0)\ncheck("custom slope", lambda: leaky_relu(-2, 0.5), -1.0)\ncheck("zero", lambda: leaky_relu(0), 0, hidden=True)\n',
              "def leaky_relu(x, slope=0.01):\n    return x if x > 0 else x * slope\n",
              "Return `x` when it's positive, otherwise `x * slope`."),
    ],
)

L["u12-l3"] = dict(
    objective="See how backpropagation works out which way to nudge each weight.",
    explain=[
        "A **loss** measures how wrong the network is, for example the squared error `(prediction - target)²`. Training means making the loss smaller.",
        "**Backpropagation** uses the chain rule to find the gradient of the loss with respect to every weight: how much the loss would change if that weight changed a little. It works backwards from the output, layer by layer.",
        "For one neuron `pred = w * x`, the loss `(w*x - t)²` has gradient `2 * (w*x - t) * x`. Then gradient descent updates `w = w - rate * gradient`, as in unit 9.",
    ],
    example="x, target = 2.0, 10.0\nw = 1.0\npred = w * x\nloss = (pred - target) ** 2\ngrad = 2 * (pred - target) * x\nprint(pred, loss, grad)\nw = w - 0.05 * grad\nprint(w, (w * x - target) ** 2)",
    exercises=[
        output("pred, target = 7, 10\nprint((pred - target) ** 2)", ["9", "-3", "3"], explain="The error is −3, and squaring makes it 9."),
        output("w, x, t = 1.0, 3.0, 9.0\ngrad = 2 * (w * x - t) * x\nprint(grad)", ["-36.0", "36.0", "-6.0"], explain="2 × (3 − 9) × 3 = −36. Negative means increasing w lowers the loss."),
        choice("The gradient for a weight is negative. To reduce the loss, the weight should…", ["Increase", "Decrease", "Stay the same", "Become zero"], explain="We step against the gradient: w − rate × (negative) makes w bigger."),
        choice("What does backpropagation calculate?", ["The gradient of the loss for every weight", "The network's predictions", "The training data", "The best number of layers"], explain="Forward pass makes predictions; backward pass finds the gradients."),
        match([["Loss", "How wrong the prediction is"], ["Gradient", "Direction and size of change"], ["Chain rule", "Multiplies slopes through layers"], ["Forward pass", "Inputs to prediction"], ["Backward pass", "Loss back to every weight"]]),
        output("w, x, t = 1.0, 2.0, 6.0\nfor step in range(3):\n    grad = 2 * (w * x - t) * x\n    w = w - 0.1 * grad\nprint(round(w, 3))", ["2.984", "3.0", "1.0"],
               explain="Each step moves w towards 3, where 3 × 2 = 6, getting closer every time."),
        blanks("Fill the gap so the weight moves against the gradient.", "w, grad = 2.0, 4.0\nw = w ___ 0.5 * grad\nprint(w)", ["-", "+", "*"], ["-"], explain="Gradient descent subtracts.", expect="0.0"),
        write("Write `train_weight(x, target, w, rate, steps)` that repeats `steps` gradient descent updates on the loss `(w*x - target)²` and returns the final `w`, rounded to 3 places.",
              "def train_weight(x, target, w, rate, steps):\n    pass\n",
              'check("learns 3", lambda: train_weight(2.0, 6.0, 0.0, 0.1, 50), 3.0)\ncheck("learns -2", lambda: train_weight(1.0, -2.0, 5.0, 0.2, 100), -2.0)\n'
              'check("zero steps", lambda: train_weight(1.0, 4.0, 1.5, 0.1, 0), 1.5, hidden=True)\n',
              "def train_weight(x, target, w, rate, steps):\n    for _ in range(steps):\n        grad = 2 * (w * x - target) * x\n        w = w - rate * grad\n    return round(w, 3)\n",
              "Loop `steps` times: `grad = 2 * (w * x - target) * x`, then `w = w - rate * grad`."),
    ],
)

L["u12-l4"] = dict(
    objective="Put it together: a training loop that learns from data, epoch after epoch.",
    explain=[
        "A training loop repeats: predict, measure the loss, compute gradients, update the weights. One pass over all the training data is an **epoch**.",
        "Watch the loss: it should go down. If it goes up or jumps around, the learning rate is probably too big; if it falls painfully slowly, too small.",
        "Libraries like PyTorch run exactly this loop for millions of weights, working out the gradients automatically. Here we train a neuron with a weight and a bias to learn y = 2x + 1.",
    ],
    example="data = [(0, 1), (1, 3), (2, 5), (3, 7)]\nw, b, rate = 0.0, 0.0, 0.05\nfor epoch in range(201):\n    loss = 0\n    for x, y in data:\n        err = (w * x + b) - y\n        loss += err ** 2\n        w -= rate * 2 * err * x\n        b -= rate * 2 * err\n    if epoch % 50 == 0:\n        print(epoch, round(loss, 4))\nprint(round(w, 2), round(b, 2))",
    exercises=[
        match([["Epoch", "One pass over all the data"], ["Learning rate", "Size of each update"], ["Loss going down", "The model is learning"], ["Loss exploding", "Learning rate too big"]]),
        choice("The loss gets bigger every epoch. What should you try first?", ["Lower the learning rate", "Train for more epochs", "Add more layers", "Remove the bias"], explain="Steps that are too big overshoot the minimum and grow."),
        arrange("Order the steps inside one training step.", ["pred = w * x + b", "err = pred - y", "w -= rate * 2 * err * x", "b -= rate * 2 * err"],
                explain="Predict, measure the error, then update the weights using it.", expect=None),
        output("losses = [9.0, 4.1, 2.2, 1.1]\nprint(all(a > b for a, b in zip(losses, losses[1:])))", ["True", "False", "4"], explain="Each loss is smaller than the one before, so training is working."),
        output("w, rate = 0.0, 0.1\nfor epoch in range(2):\n    err = w * 1 - 1\n    w -= rate * 2 * err\nprint(round(w, 2))", ["0.36", "0.2", "1.0"], explain="First update: 0 + 0.2 = 0.2. Second: 0.2 − 0.1 × 2 × (−0.8) = 0.36."),
        choice("What does a framework like PyTorch do for you?", ["Computes the gradients automatically", "Chooses your data", "Guarantees the model is accurate", "Removes the need for a loss"], explain="Automatic differentiation is the big time-saver."),
        blanks("Fill the gap so the loop runs 100 epochs.", "w = 0.0\nfor epoch in ___(100):\n    w = w - 0.1 * 2 * (w - 5)\nprint(round(w, 2))", ["range", "len", "list"], ["range"], explain="`range(100)` repeats 100 times.", expect="5.0"),
        write("Train `w` and `b` on `data` (it follows y = 3x − 2) with the loop shown in the example: `rate` 0.02 and 500 epochs. Then set `w` and `b` to their final values rounded to 1 decimal place.",
              "data = [(0, -2), (1, 1), (2, 4), (3, 7)]\nw, b = 0.0, 0.0\n",
              'check("w", lambda: w, 3.0)\ncheck("b", lambda: b, -2.0)\ncheck("uses a loop", lambda: "for " in _CODE, True)\n'
              'check("other data", lambda: (rerun(data=[(0, 1), (1, 2), (2, 3)])["w"], rerun(data=[(0, 1), (1, 2), (2, 3)])["b"]), (1.0, 1.0), hidden=True)\n',
              "data = [(0, -2), (1, 1), (2, 4), (3, 7)]\nw, b = 0.0, 0.0\nfor epoch in range(500):\n    for x, y in data:\n        err = (w * x + b) - y\n        w -= 0.02 * 2 * err * x\n        b -= 0.02 * 2 * err\nw, b = round(w, 1), round(b, 1)\n",
              "For each epoch and each (x, y): `err = (w * x + b) - y`, then update w and b. Round them at the end."),
    ],
)

L["u12-c"] = dict(
    objective="Implement softmax, the output layer of every classifier and language model.",
    explain=[
        "Softmax turns a list of scores into probabilities that add up to 1: `exp(score) / sum of exp(all scores)`. Bigger scores get bigger shares.",
        "Big scores like 1000 overflow `math.exp`. The standard trick is to subtract the largest score from every score first, which doesn't change the result. Round each value to 3 places.",
    ],
    example="import math\nprint(math.exp(0), round(math.exp(1), 3))",
    exercises=[
        write("Write `softmax(scores)`.",
              "import math\n\ndef softmax(scores):\n    pass\n",
              'check("equal scores", lambda: softmax([1, 1]), [0.5, 0.5])\ncheck("three scores", lambda: softmax([2, 1, 0.1]), [0.659, 0.242, 0.099])\n'
              'check("adds to 1", lambda: round(sum(softmax([5, 3, 9, 1])), 2), 1.0)\n'
              'check("huge scores", lambda: softmax([1000, 1000]), [0.5, 0.5], hidden=True)\ncheck("one score", lambda: softmax([7]), [1.0], hidden=True)\n',
              "import math\n\ndef softmax(scores):\n    top = max(scores)\n    exps = [math.exp(s - top) for s in scores]\n    total = sum(exps)\n    return [round(e / total, 3) for e in exps]\n",
              "Subtract `max(scores)` from each score, `math.exp` each, divide by their sum, and round."),
    ],
)

# ============================== Unit 13: Generative AI ==============================

L["u13-l1"] = dict(
    objective="Understand tokens: the pieces of text a language model reads and writes.",
    explain=[
        "Language models don't see letters or whole words: they see **tokens**, chunks of text that are often a word or part of one. \"unbelievable\" might be split into \"un\", \"believ\" and \"able\".",
        "Each token has an ID number from the model's **vocabulary**. The model reads a list of IDs and predicts the next one, again and again, to write text.",
        "Models have a **context window**: the most tokens they can consider at once. Prices and speed are measured in tokens too, so counting them matters. In English, a token is roughly ¾ of a word on average.",
    ],
    example='text = "the cat sat on the mat"\ntokens = text.split()\nvocab = {}\nfor t in tokens:\n    if t not in vocab:\n        vocab[t] = len(vocab)\nids = [vocab[t] for t in tokens]\nprint(tokens)\nprint(vocab)\nprint(ids)',
    exercises=[
        output('print(len("I love Python".split()))', ["3", "13", "1"], explain="Splitting on spaces gives 3 word-tokens."),
        output('vocab = {"hi": 0, "there": 1, "friend": 2}\nprint([vocab[w] for w in "hi friend".split()])', ["[0, 2]", "[0, 1]", "['hi', 'friend']"], explain="Each token is replaced by its ID."),
        output('words = "to be or not to be".split()\nprint(len(set(words)))', ["4", "6", "2"], explain="The distinct tokens are to, be, or, not."),
        choice("What does a language model actually predict?", ["The next token", "The whole answer at once", "The user's intent only", "Grammar rules"], explain="Text is generated one token at a time."),
        choice("A model has a context window of 8,000 tokens. What does that limit?", ["How much text it can consider at once", "How many users it has", "The size of its vocabulary", "How fast it types"], explain="Prompt plus answer must fit in the window."),
        match([["Token", "A chunk of text"], ["Vocabulary", "Every token the model knows"], ["Token ID", "A token's number"], ["Context window", "Max tokens at once"]]),
        blanks("Fill the gap to turn IDs back into text.", 'vocab = ["the", "dog", "runs"]\nids = [0, 1, 2]\nprint(" ".___([vocab[i] for i in ids]))', ["join", "split", "add"], ["join"],
               explain="`\" \".join` glues the tokens back together.", expect="the dog runs"),
        write("Write `encode(text, vocab)` that splits `text` on spaces and returns the list of IDs, using the ID of `\"<unk>\"` for words not in `vocab`.",
              "def encode(text, vocab):\n    pass\n",
              '_V = {"<unk>": 0, "i": 1, "like": 2, "tea": 3}\ncheck("known words", lambda: encode("i like tea", _V), [1, 2, 3])\ncheck("unknown word", lambda: encode("i like coffee", _V), [1, 2, 0])\n'
              'check("empty", lambda: encode("", _V), [], hidden=True)\n',
              'def encode(text, vocab):\n    return [vocab.get(w, vocab["<unk>"]) for w in text.split()]\n',
              'Use `vocab.get(word, vocab["<unk>"])` for each word in `text.split()`.'),
    ],
)

L["u13-l2"] = dict(
    objective="See how attention lets each word look at the words that matter to it.",
    explain=[
        "In \"The animal didn't cross the street because **it** was tired\", the model must work out that \"it\" means the animal. **Attention** lets each token look at every other token and decide which ones matter.",
        "Each token gets a **query** vector (what am I looking for?) and a **key** vector (what do I contain?). The score between two tokens is the dot product of one's query and the other's key. Softmax turns the scores into weights that add up to 1.",
        "The token's new meaning is the weighted average of the others' **value** vectors. Transformers, the design behind today's language models, run many of these attention \"heads\" in parallel, in every layer.",
    ],
    example="import math\n\ndef softmax(xs):\n    e = [math.exp(x - max(xs)) for x in xs]\n    return [v / sum(e) for v in e]\n\nquery = [1, 0]\nkeys = {\"animal\": [2, 0], \"street\": [0, 2], \"tired\": [1, 1]}\nscores = [sum(q * k for q, k in zip(query, key)) for key in keys.values()]\nweights = softmax(scores)\nfor word, w in zip(keys, weights):\n    print(word, round(w, 2))",
    exercises=[
        output("q = [1, 2]\nk = [3, 1]\nprint(sum(a * b for a, b in zip(q, k)))", ["5", "7", "[3, 2]"], explain="The attention score is a dot product: 1×3 + 2×1."),
        output("weights = [0.7, 0.2, 0.1]\nvalues = [10, 20, 30]\nprint(round(sum(w * v for w, v in zip(weights, values)), 1))", ["14.0", "20.0", "60.0"],
               explain="A weighted average: 7 + 4 + 3. Mostly the first value, because it got most of the attention."),
        choice("In attention, what do the softmax weights add up to?", ["1", "The number of tokens", "0", "It varies"], explain="They're shares of attention, like percentages."),
        match([["Query", "What a token is looking for"], ["Key", "What a token offers"], ["Value", "The information passed along"], ["Attention weight", "How much to focus on a token"]]),
        choice("Two tokens have query·key scores of 5 and 1. After softmax, which gets more attention?", ["The one scoring 5", "The one scoring 1", "They get equal attention", "Neither"], explain="Higher scores get bigger weights."),
        choice("What design do modern large language models use?", ["The transformer, built on attention", "Decision trees", "k-nearest neighbours", "Linear regression"], explain="\"Attention Is All You Need\" introduced it in 2017."),
        blanks("Fill the gap so the scores become weights that add up to 1.", "import math\nscores = [2.0, 2.0]\ne = [math.exp(s) for s in scores]\nweights = [x / ___(e) for x in e]\nprint(weights)",
               ["sum", "max", "len"], ["sum"], explain="Dividing by the total makes them add to 1.", expect="[0.5, 0.5]"),
        write("Write `attend(query, keys, values)`: score each key against the query with a dot product, softmax the scores, and return the weighted average of the values, rounded to 2 places.",
              "import math\n\ndef attend(query, keys, values):\n    pass\n",
              'check("equal scores", lambda: attend([1, 0], [[1, 0], [1, 0]], [10, 20]), 15.0)\ncheck("strong match", lambda: attend([10, 0], [[1, 0], [0, 1]], [100, 0]), 100.0)\n'
              'check("mixed", lambda: attend([1, 1], [[1, 0], [0, 0]], [4, 0]), 2.92, hidden=True)\n',
              "import math\n\ndef attend(query, keys, values):\n    scores = [sum(q * k for q, k in zip(query, key)) for key in keys]\n    top = max(scores)\n    exps = [math.exp(s - top) for s in scores]\n    weights = [e / sum(exps) for e in exps]\n    return round(sum(w * v for w, v in zip(weights, values)), 2)\n",
              "Dot each key with the query, softmax the scores (subtract the max first), then sum weight × value."),
    ],
)

L["u13-l3"] = dict(
    objective="Represent meaning as numbers with embeddings, and find similar items.",
    explain=[
        "An **embedding** is a vector that captures meaning: words, sentences or images with similar meanings get vectors that point in similar directions.",
        "Similarity is usually measured with **cosine similarity** (unit 9): 1 means the same direction, around 0 means unrelated.",
        "Embeddings power semantic search (\"find documents about this\"), recommendations and the retrieval step of RAG. Real embeddings have hundreds of dimensions; we'll use tiny 3-number ones.",
    ],
    example='import math\n\ndef cosine(a, b):\n    dot = sum(x * y for x, y in zip(a, b))\n    return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))\n\nemb = {\n    "cat":   [0.9, 0.1, 0.0],\n    "kitten": [0.85, 0.2, 0.0],\n    "car":   [0.0, 0.1, 0.95],\n}\nprint(round(cosine(emb["cat"], emb["kitten"]), 3))\nprint(round(cosine(emb["cat"], emb["car"]), 3))',
    exercises=[
        choice("What does an embedding capture?", ["Meaning, as a vector of numbers", "The spelling of a word", "How long a text is", "Which language it's in only"], explain="Similar meanings end up close together."),
        choice("Two sentence embeddings have a cosine similarity of 0.95. They are probably…", ["About the same thing", "Opposites", "Unrelated", "The same length"], explain="Close to 1 means pointing the same way: similar meaning."),
        output("a = [1, 0]\nb = [0, 1]\nprint(sum(x * y for x, y in zip(a, b)))", ["0", "1", "2"], explain="The dot product is 0: these directions are unrelated."),
        output('emb = {"dog": [1, 0], "puppy": [0.9, 0.1], "rock": [0, 1]}\nq = emb["dog"]\nscores = {w: sum(a * b for a, b in zip(q, v)) for w, v in emb.items() if w != "dog"}\nprint(max(scores, key=scores.get))', ["puppy", "rock", "dog"],
               explain="\"puppy\" points almost the same way as \"dog\"."),
        match([["Embedding", "A meaning vector"], ["Cosine similarity", "How alike two directions are"], ["Semantic search", "Finding by meaning, not keywords"], ["Dimension", "One number in the vector"]]),
        choice("Why can semantic search find \"cheap flights\" when you type \"low-cost airfare\"?", ["Their embeddings are close, though the words differ", "It matches the letters", "It guesses randomly", "It translates them"], explain="Keyword search would miss it; embedding search doesn't."),
        blanks("Fill the gap to rank words from most to least similar.", 'scores = {"a": 0.2, "b": 0.9, "c": 0.5}\nprint(sorted(scores, key=scores.get, ___=True))', ["reverse", "desc", "max"], ["reverse"],
               explain="Highest similarity first.", expect="['b', 'c', 'a']"),
        write("Write `nearest(word, emb, k)` that returns the `k` other words in `emb` most similar to `word` by cosine similarity, most similar first.",
              "import math\n\ndef nearest(word, emb, k):\n    pass\n",
              '_E = {"king": [0.9, 0.8, 0.1], "queen": [0.88, 0.82, 0.15], "prince": [0.8, 0.7, 0.2], "apple": [0.1, 0.0, 0.9], "pear": [0.15, 0.05, 0.85]}\n'
              'check("king", lambda: nearest("king", _E, 2), ["queen", "prince"])\ncheck("apple", lambda: nearest("apple", _E, 1), ["pear"])\n'
              'check("not itself", lambda: "king" not in nearest("king", _E, 4), True, hidden=True)\n',
              "import math\n\ndef nearest(word, emb, k):\n    def cos(a, b):\n        dot = sum(x * y for x, y in zip(a, b))\n        return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))\n    others = [w for w in emb if w != word]\n    return sorted(others, key=lambda w: cos(emb[word], emb[w]), reverse=True)[:k]\n",
              "Write a small cosine helper, leave `word` itself out, sort the rest by similarity (reverse=True) and slice `[:k]`."),
    ],
)

L["u13-l4"] = dict(
    objective="Get better answers from language models with clear prompts and retrieval (RAG).",
    explain=[
        "A good prompt is specific: say who the answer is for, what format you want, and give the context and an example if you can. Vague prompts get vague answers.",
        "Models only know what was in their training data. **Retrieval-augmented generation (RAG)** fixes that: search your own documents for the passages most relevant to the question, put them in the prompt, and ask the model to answer from them.",
        "RAG cuts down on made-up answers (hallucinations) and lets the model cite its sources. The retrieval step usually uses embeddings; here we'll score passages by shared words to see the idea.",
    ],
    example='docs = {\n    "refunds": "refunds are paid within 14 days of a return",\n    "shipping": "orders ship within 2 days by courier",\n}\nquestion = "how many days until refunds are paid"\nq = set(question.split())\nbest = max(docs, key=lambda d: len(q & set(docs[d].split())))\nprompt = f"Answer using only this context.\\nContext: {docs[best]}\\nQuestion: {question}"\nprint(prompt)',
    exercises=[
        choice("Which prompt will probably get the most useful answer?", ["\"Explain recursion to a 12-year-old in 3 short sentences, with one everyday example.\"", "\"Recursion?\"", "\"Tell me stuff about code.\"", "\"Explain everything about programming.\""],
               explain="It says who it's for, how long, and what to include."),
        choice("What problem does RAG mainly solve?", ["The model doesn't know your private or recent information", "The model is too slow", "Prompts are too short", "Tokens are too expensive"], explain="Retrieval brings the right facts into the prompt."),
        match([["Prompt", "The instructions and context you send"], ["Hallucination", "A confident but made-up answer"], ["Retrieval", "Finding relevant passages"], ["RAG", "Retrieve, then generate from them"]]),
        output('q = set("when do stores open".split())\nd = set("stores open at 9".split())\nprint(len(q & d))', ["2", "4", "0"], explain="The shared words are \"stores\" and \"open\"."),
        arrange("Order the steps of a RAG pipeline.", ["question = 'what is the refund window'", "passages = search(question)", "prompt = build_prompt(passages, question)", "answer = model(prompt)"],
                explain="Ask, retrieve, build the prompt with the passages, then generate.", expect=None),
        choice("Why tell the model \"answer only from the context; say if it isn't there\"?", ["It reduces made-up answers", "It makes the answer longer", "It's required by the API", "It speeds up retrieval"], explain="It gives the model permission to say \"I don't know\"."),
        blanks("Fill the gap to find the words two sets share.", 'a = {"red", "blue"}\nb = {"blue", "green"}\nprint(a ___ b)', ["&", "|", "+"], ["&"], explain="`&` is set intersection.", expect="{'blue'}"),
        write("Write `retrieve(question, docs, k)` that returns the names of the `k` documents sharing the most lower-case words with the question, best first. On a tie, keep the documents' original order.",
              "def retrieve(question, docs, k):\n    pass\n",
              '_D = {"returns": "you can return items within 30 days", "hours": "the store opens at 9 and closes at 6", "gift": "gift cards never expire"}\n'
              'check("returns", lambda: retrieve("How many days to return items?", _D, 1), ["returns"])\ncheck("opening", lambda: retrieve("When does the store open", _D, 2)[0], "hours")\n'
              'check("ignores case", lambda: retrieve("GIFT CARDS", _D, 1), ["gift"], hidden=True)\n',
              "def retrieve(question, docs, k):\n    q = set(question.lower().replace(\"?\", \"\").split())\n    return sorted(docs, key=lambda d: -len(q & set(docs[d].lower().split())))[:k]\n",
              "Turn the question into a set of lower-case words (drop the `?`), score each doc by `len(q & set(words))`, sort best first and slice `[:k]`."),
    ],
)

L["u13-c"] = dict(
    objective="Build the search step of a RAG system: rank documents by embedding similarity.",
    explain=[
        "`search(query_vec, docs, k)` gets a query embedding and a dictionary of document names to embeddings. Return the names of the `k` documents with the highest cosine similarity, best first.",
        "Skip documents whose embedding is all zeros (they'd divide by zero). Don't use any libraries other than `math`.",
    ],
    example="import math\nprint(math.sqrt(1 + 4 + 4))",
    exercises=[
        write("Write `search(query_vec, docs, k)`.",
              "import math\n\ndef search(query_vec, docs, k):\n    pass\n",
              '_D = {"pasta recipe": [0.9, 0.1, 0.0], "pizza tips": [0.8, 0.3, 0.1], "car repair": [0.0, 0.2, 0.9], "empty": [0, 0, 0]}\n'
              'check("food query", lambda: search([1, 0.2, 0], _D, 2), ["pasta recipe", "pizza tips"])\ncheck("car query", lambda: search([0, 0, 1], _D, 1), ["car repair"])\n'
              'check("skips zero vectors", lambda: "empty" not in search([1, 1, 1], _D, 4), True, hidden=True)\n'
              'check("k bigger than docs", lambda: len(search([1, 0, 0], _D, 10)), 3, hidden=True)\n',
              "import math\n\ndef search(query_vec, docs, k):\n    def norm(v):\n        return math.sqrt(sum(x * x for x in v))\n    scored = []\n    for name, vec in docs.items():\n        if norm(vec) == 0:\n            continue\n        sim = sum(a * b for a, b in zip(query_vec, vec)) / (norm(query_vec) * norm(vec))\n        scored.append((sim, name))\n    scored.sort(reverse=True)\n    return [name for _, name in scored[:k]]\n",
              "Compute the cosine for each doc (skip zero-length vectors), sort by similarity, highest first, and return the first k names."),
    ],
)

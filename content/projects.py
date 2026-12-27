"""Real-world projects. Checked by verify_projects.py, which writes
backend/data/projects.json.

Each project: id, title, difficulty (easy 40 XP, medium 60, hard 100), the
short facts for its card (text, area, hours, needs = path units to finish
first), the brief, and tests in the format of practice.py.
"""
from practice import D, R, T

P = []

# ---------------------------------------------------------------- 1. Automation

P.append(dict(
    id="pj-automation", title="Folder tidier", difficulty="easy", area="Python Automation", hours=2, needs=["u5", "u6"],
    text="A script that sorts a messy downloads folder by file type, and never overwrites a file.",
    description="Your downloads folder is full of photos, reports and songs, all mixed up. Write the program that puts each file into the right subfolder. "
                "The tests build real folders with real files, so a mistake would lose something: that's why the rule about names matters.",
    objectives=["Turn a boring job into a script.", "Work with real files through `pathlib`.", "Handle the awkward cases before they lose someone's data."],
    features=["Sorts files by their ending.", "Keeps both files when two have the same name.", "Reports what it did."],
    steps=["Write `folder_for(name)`: look up the ending in `FOLDERS`, whatever its capitals.",
           "Write `free_name(name, taken)`: add ` (1)`, ` (2)` and so on before the ending until the name is free.",
           "Write `tidy(folder)`: go through the files, make the subfolder when it's missing, and move each file.",
           "Count the moved files per subfolder and return the counts."],
    expected='tidy("Downloads")\n{"Pictures": 2, "Documents": 1, "Other": 1}',
    testing=["Try a file without an ending.", "Try `photo.JPG` and `photo.jpg`.", "Run it twice: the second run should move nothing."],
    assessment=["All sample and hidden tests pass.", "No file is ever overwritten."],
    requirements=["`folder_for(name)` returns the subfolder for a file name, or `\"Other\"` when the ending is unknown or missing. Capitals don't matter.",
                  "`free_name(name, taken)` returns `name` if it isn't in `taken`. Otherwise it returns the first free one of `name (1)`, `name (2)`…, with the number before the ending: `a (1).txt`.",
                  "`tidy(folder)` moves every file directly inside `folder` into its subfolder, and leaves folders alone.",
                  "`tidy` returns a dictionary with the number of files moved into each subfolder."],
    examples=[dict(input='folder_for("trip.JPG")', output="'Pictures'", explain="Capitals in the ending don't matter."),
              dict(input='free_name("a.txt", {"a.txt", "a (1).txt"})', output="'a (2).txt'", explain="The first two names are taken.")],
    constraints=["Only the standard library."],
    starter=D('''
        from pathlib import Path

        FOLDERS = {
            ".jpg": "Pictures", ".png": "Pictures",
            ".pdf": "Documents", ".txt": "Documents",
            ".mp3": "Music",
        }

        def folder_for(name):
            pass

        def free_name(name, taken):
            pass

        def tidy(folder):
            pass
    '''),
    solution=D('''
        from pathlib import Path

        FOLDERS = {
            ".jpg": "Pictures", ".png": "Pictures",
            ".pdf": "Documents", ".txt": "Documents",
            ".mp3": "Music",
        }

        def folder_for(name):
            return FOLDERS.get(Path(name).suffix.lower(), "Other")

        def free_name(name, taken):
            path, new, n = Path(name), name, 0
            while new in taken:
                n += 1
                new = f"{path.stem} ({n}){path.suffix}"
            return new

        def tidy(folder):
            moved = {}
            files = sorted(p for p in Path(folder).iterdir() if p.is_file())
            for file in files:
                kind = folder_for(file.name)
                target = Path(folder) / kind
                target.mkdir(exist_ok=True)
                name = free_name(file.name, {p.name for p in target.iterdir()})
                file.rename(target / name)
                moved[kind] = moved.get(kind, 0) + 1
            return moved
    '''),
    hints=["`Path(\"a.txt\")` has a `.stem` (`a`) and a `.suffix` (`.txt`).",
           "In `free_name`, count up in a `while new in taken:` loop.",
           "In `tidy`, make a list of the files first. Then `target.mkdir(exist_ok=True)` and `file.rename(target / name)`."],
    hidden_setup=D('''
        import tempfile as _tf
        from pathlib import Path as _P
        def _make(names, subs=()):
            d = _P(_tf.mkdtemp())
            for s in subs:
                f = d / s
                f.parent.mkdir(exist_ok=True)
                f.write_text("old")
            for n in names:
                (d / n).write_text("new " + n)
            return d
        def _tree(d):
            return sorted(str(p.relative_to(d)) for p in d.rglob("*") if p.is_file())
        def _tidied(names, subs=()):
            d = _make(names, subs)
            counts = tidy(d)
            return counts, _tree(d)
        def _twice(names):
            d = _make(names)
            tidy(d)
            return tidy(d), len(_tree(d))
        def _keeps_old():
            d = _make(["a.txt"], ["Documents/a.txt"])
            tidy(d)
            return sorted(p.read_text() for p in (d / "Documents").iterdir())
    '''),
    tests=[T("picture", 'folder_for("trip.JPG")', "'Pictures'"), T("unknown ending", 'folder_for("data.xyz")', "'Other'"),
           T("free already", 'free_name("a.txt", {"b.txt"})', "'a.txt'"), T("two are taken", 'free_name("a.txt", {"a.txt", "a (1).txt"})', "'a (2).txt'"),
           T("no ending", 'folder_for("README")', "'Other'", hidden=True), T("name without an ending", 'free_name("notes", {"notes"})', "'notes (1)'", hidden=True),
           T("sorts a real folder", '_tidied(["a.jpg", "b.PNG", "c.pdf", "d"])', "({'Pictures': 2, 'Documents': 1, 'Other': 1}, ['Documents/c.pdf', 'Other/d', 'Pictures/a.jpg', 'Pictures/b.PNG'])", hidden=True),
           T("keeps both files", "_keeps_old()", "['new a.txt', 'old']", hidden=True),
           T("a second run moves nothing", '_twice(["a.jpg", "b.txt"])', "({}, 2)", hidden=True),
           T("empty folder", "_tidied([])", "({}, [])", hidden=True)],
))

# ---------------------------------------------------------------- 2. Data analysis

P.append(dict(
    id="pj-sales", title="Shop sales report", difficulty="medium", area="Data Analysis", hours=3, needs=["u10", "u16"],
    text="Clean a messy export from a shop, and answer the owner's questions with pandas.",
    description="A shop owner sends you the export of the till. Product names are typed in five different ways, some rows appear twice and some prices are missing. "
                "They want to know what sells, which month was best, and how much each customer brings in.",
    objectives=["Turn a messy table into one you can trust.", "Answer business questions with `groupby`.", "Return results that another program can use."],
    features=["A cleaning step used by every question.", "Best products and income per month.", "One table that is ready to share."],
    steps=["Write `clean(df)` and look at the result before you go on.", "Write `top_products(df, n)` on top of `clean`.", "Write `monthly(df)`: the month is the first 7 characters of the date.",
           "Write `best_month(df)` using `monthly`."],
    expected="top_products(df, 2)\n[('tea', 41.0), ('cake', 18.0)]\nbest_month(df)\n'2026-02'",
    testing=["Compare the number of rows before and after cleaning.", "Check one product by hand."],
    assessment=["All sample and hidden tests pass.", "The table you were given is never changed."],
    requirements=["`clean(df)` returns a new table: rows without a `price` removed, `product` in small letters without spaces around it, then double rows removed, and a new column `income` = `price * units`.",
                  "`top_products(df, n)` returns the n products with the highest total income, as a list of `(product, income)` with income rounded to 2 decimal places. Products with the same income are in alphabetical order.",
                  "`monthly(df)` returns a dictionary such as `{\"2026-01\": 12.5}`, in order of month.",
                  "`best_month(df)` returns the month with the highest income, or `None` when no row is left after cleaning.",
                  "The three questions take the messy table and clean it themselves."],
    examples=[dict(input="best_month(df)", output="'2026-02'", explain="`df` is the small table in the setup below.")],
    constraints=["Use pandas. Don't change the table you receive."],
    starter=D('''
        import pandas as pd

        def clean(df):
            pass

        def top_products(df, n):
            pass

        def monthly(df):
            pass

        def best_month(df):
            pass
    '''),
    solution=D('''
        import pandas as pd

        def clean(df):
            out = df.dropna(subset=["price"]).copy()
            out["product"] = out["product"].str.strip().str.lower()
            out = out.drop_duplicates()
            out["income"] = out["price"] * out["units"]
            return out

        def top_products(df, n):
            totals = clean(df).groupby("product")["income"].sum()
            pairs = sorted(totals.items(), key=lambda p: (-p[1], p[0]))
            return [(name, round(float(income), 2)) for name, income in pairs[:n]]

        def monthly(df):
            rows = clean(df)
            totals = rows.groupby(rows["date"].str[:7])["income"].sum()
            return {month: round(float(income), 2) for month, income in totals.items()}

        def best_month(df):
            months = monthly(df)
            return max(months, key=months.get) if months else None
    '''),
    hints=["`df.dropna(subset=[\"price\"]).copy()` gives you a table of your own to work on.",
           "Tidy the names **before** `drop_duplicates()`, or \" Tea\" and \"tea\" count as different rows.",
           "Sort with `key=lambda p: (-p[1], p[0])`: highest income first, then the name."],
    setup=D('''
        import pandas as pd
        df = pd.DataFrame({
            "date": ["2026-01-05", "2026-01-05", "2026-02-10", "2026-02-11", "2026-02-12"],
            "product": ["Tea", " tea ", "TEA", "cake", "Pen"],
            "price": [2.5, 2.5, 3.0, 4.5, None],
            "units": [2, 2, 12, 4, 1],
        })
    '''),
    hidden_setup=D('''
        _empty = pd.DataFrame({"date": ["2026-01-01"], "product": ["x"], "price": [None], "units": [1]})
        _tie = pd.DataFrame({"date": ["2025-12-31", "2026-01-01", "2026-01-02"], "product": ["b", "a", "c"], "price": [1.0, 2.0, 0.25], "units": [2, 1, 3]})
        def _unchanged():
            before = df.copy()
            clean(df); top_products(df, 1); monthly(df)
            return bool(df.equals(before)), len(clean(df))
    '''),
    tests=[T("rows left after cleaning", "len(clean(df))", "3"), T("income column", 'clean(df)["income"].tolist()', "[5.0, 36.0, 18.0]"),
           T("top two", "top_products(df, 2)", "[('tea', 41.0), ('cake', 18.0)]"), T("per month", "monthly(df)", "{'2026-01': 5.0, '2026-02': 54.0}"),
           T("best month", "best_month(df)", "'2026-02'"),
           T("equal income is alphabetical", "top_products(_tie, 3)", "[('a', 2.0), ('b', 2.0), ('c', 0.75)]", hidden=True),
           T("n larger than the list", "len(top_products(df, 99))", "2", hidden=True), T("your table is unchanged", "_unchanged()", "(True, 3)", hidden=True),
           T("nothing left", "(best_month(_empty), monthly(_empty), top_products(_empty, 3))", "(None, {}, [])", hidden=True),
           T("order of months", "list(monthly(_tie))", "['2025-12', '2026-01']", hidden=True)],
))

# ---------------------------------------------------------------- 3. Machine learning

P.append(dict(
    id="pj-prices", title="House price predictor", difficulty="medium", area="Machine Learning", hours=4, needs=["u11", "u17"],
    text="Train a regression model from scratch and prove that it beats a simple guess.",
    description="An estate agent wants a first price for new flats. Build the whole path in NumPy: split the data, scale it, train a linear model with gradient descent, and measure it on flats it has never seen. "
                "A model is only worth something if it beats the simplest guess, so you'll compare it with that.",
    objectives=["Build a training pipeline without a ready-made model.", "Keep test data out of training.", "Compare a model with a baseline."],
    features=["The same split every time, thanks to a seed.", "Scaling learned from the training data only.", "An honest report."],
    steps=["Write `split`: shuffle the row numbers with `np.random.default_rng(seed).permutation(len(X))`, and use the first part for testing.",
           "Write `train`: scale the columns, then run gradient descent on the weights and the intercept.",
           "Write `predict` with the scaling that `train` saved.",
           "Write `report`: compare the error of your model with always guessing the mean price of the training data."],
    expected='report(X, y)\n{"model": 4.1, "baseline": 52.8, "better": True}',
    testing=["Try data where the price is exactly `3 * size + 10`: the error should be close to 0.", "Change the seed and see how much the result moves."],
    assessment=["All sample and hidden tests pass.", "The model's error is far below the baseline's."],
    requirements=["`split(X, y, share, seed)` returns `X_train, X_test, y_train, y_test`. The test part has `int(len(X) * share)` rows, no row is lost and none is in both parts.",
                  "`train(X, y)` returns a dictionary with at least `w`, `b`, `mean` and `std`. Scaling uses the mean and standard deviation of the columns of `X`.",
                  "`predict(model, X)` returns one price per row.",
                  "`report(X, y)` splits with a share of 0.25 and seed 0, and returns the mean absolute errors on the test part as `model` and `baseline` (rounded to 1 decimal place) and `better` (True or False)."],
    examples=[dict(input="predict(train(X, y), X[:1])", output="array([…])", explain="One row in, one price out.")],
    constraints=["NumPy only: no scikit-learn.", "`X` is an array of shape (rows, columns). No column has the same value everywhere."],
    starter=D('''
        import numpy as np

        def split(X, y, share=0.25, seed=0):
            pass

        def train(X, y):
            pass

        def predict(model, X):
            pass

        def report(X, y):
            pass
    '''),
    solution=D('''
        import numpy as np

        def split(X, y, share=0.25, seed=0):
            order = np.random.default_rng(seed).permutation(len(X))
            n = int(len(X) * share)
            test, rest = order[:n], order[n:]
            return X[rest], X[test], y[rest], y[test]

        def train(X, y):
            mean, std = X.mean(axis=0), X.std(axis=0)
            Z = (X - mean) / std
            w, b = np.zeros(X.shape[1]), 0.0
            for _ in range(2000):
                error = Z @ w + b - y
                w = w - 0.1 * 2 * (Z.T @ error) / len(y)
                b = b - 0.1 * 2 * error.mean()
            return {"w": w, "b": b, "mean": mean, "std": std}

        def predict(model, X):
            return (X - model["mean"]) / model["std"] @ model["w"] + model["b"]

        def report(X, y):
            X_train, X_test, y_train, y_test = split(X, y, 0.25, 0)
            model = train(X_train, y_train)
            mine = np.abs(predict(model, X_test) - y_test).mean()
            simple = np.abs(y_train.mean() - y_test).mean()
            return {"model": round(float(mine), 1), "baseline": round(float(simple), 1), "better": bool(mine < simple)}
    '''),
    hints=["Scale first: `Z = (X - X.mean(axis=0)) / X.std(axis=0)`. Without it, gradient descent on sizes of 100 or more runs away.",
           "The slope for the weights is `2 * Z.T @ error / len(y)`, and for the intercept `2 * error.mean()`. A rate of 0.1 and 2,000 steps are plenty.",
           "`predict` has to use the mean and std saved in the model, never those of the new data."],
    setup=D('''
        import numpy as np
        _g = np.random.default_rng(3)
        X = np.column_stack([_g.uniform(30, 150, 200), _g.integers(1, 6, 200)])   # size, rooms
        y = 3 * X[:, 0] + 12 * X[:, 1] + 40 + _g.normal(0, 5, 200)                 # price in thousands
    '''),
    hidden_setup=D('''
        def _split_ok():
            a, b, c, d = split(X, y, 0.25, 1)
            back = sorted(np.concatenate([a[:, 0], b[:, 0]]).tolist()) == sorted(X[:, 0].tolist())
            pairs = all(y[np.where(X[:, 0] == r[0])[0][0]] == v for r, v in zip(b, d))
            return len(a), len(b), back, bool(pairs)
        _L = np.array([[1.0], [2.0], [3.0], [4.0]])
        _t = np.array([13.0, 16.0, 19.0, 22.0])
        def _uses_saved():
            m = train(X, y)
            both = predict(m, X[:5])
            return bool(np.allclose(both[0], predict(m, X[:1])[0]))
    '''),
    tests=[T("sizes of the split", "[len(p) for p in split(X, y, 0.25, 0)]", "[150, 50, 150, 50]"),
           T("straight line", "predict(train(_L, _t), np.array([[10.0]])).round(2).tolist()", "[40.0]"),
           T("beats the baseline", 'report(X, y)["better"]', "True"),
           T("nothing lost in the split", "_split_ok()", "(150, 50, True, True)", hidden=True),
           T("error under 6", 'report(X, y)["model"] < 6', "True", hidden=True), T("honest baseline", '80 < report(X, y)["baseline"] < 110', "True", hidden=True),
           T("same seed, same split", "bool((split(X, y, 0.25, 5)[1] == split(X, y, 0.25, 5)[1]).all())", "True", hidden=True),
           T("uses the saved scaling", "_uses_saved()", "True", hidden=True)],
))

# ---------------------------------------------------------------- 4. Chatbot

P.append(dict(
    id="pj-chatbot", title="Help desk chatbot", difficulty="medium", area="AI Chatbot", hours=4, needs=["u7", "u13"],
    text="A chatbot that answers from your own documents, remembers names, and admits when it doesn't know.",
    description="A small company gets the same questions every day. Build the bot that answers them from a list of prepared answers. It works without any AI service, "
                "yet it has the parts of a real assistant: understanding, memory, search, and a safe way out when nothing fits. Swap the search for a language model later and the rest stays.",
    objectives=["Design a class with a memory.", "Find the best answer by comparing words.", "Fail politely instead of guessing."],
    features=["Remembers the user's name.", "Finds an answer even when the question is worded differently.", "Hands over to a person after two misses in a row."],
    steps=["Write `words(text)`: small letters, no punctuation, without the words in `STOP`.", "Write `find(question)`: the entry that shares the largest share of its words with the question.",
           "Write `reply(text)`: first check for a name, then search, then fall back.", "Keep the conversation in `history`."],
    expected='bot.reply("My name is Ana")\n"Nice to meet you, Ana!"\nbot.reply("how can I reset a password?")\n"Ana, open Settings and choose Reset password."',
    testing=["Ask the same thing in three ways.", "Ask something that has nothing to do with the company."],
    assessment=["All sample and hidden tests pass.", "Two bots never share a memory."],
    requirements=["`ChatBot(faq)` takes a dictionary of questions and answers.",
                  "`reply(\"My name is ana\")` returns `\"Nice to meet you, Ana!\"` and remembers the name with a capital first letter. Capitals in the message don't matter.",
                  "For other messages, score each question of the FAQ: shared words divided by the number of words in the FAQ question. Use the answer with the best score, if it's at least 0.5. The first one wins a tie.",
                  "When the name is known, the answer starts with it: `\"Ana, \"` and then the answer with a small first letter.",
                  "When nothing fits, return `\"I'm not sure. Can you say it differently?\"`. After two misses in a row, return `\"Let me connect you to a person.\"` from then on, until an answer is found.",
                  "`history` is a list of `(message, answer)` pairs."],
    examples=[dict(input='bot.reply("Tell me a joke")', output="\"I'm not sure. Can you say it differently?\"", explain="No question in the FAQ shares half of its words.")],
    constraints=["Only the standard library."],
    starter=D('''
        import re

        STOP = {"a", "the", "i", "my", "do", "is", "to", "how", "what", "can", "you", "me", "your", "are"}

        def words(text):
            pass

        class ChatBot:
            def __init__(self, faq):
                pass

            def find(self, question):
                pass

            def reply(self, text):
                pass
    '''),
    solution=D('''
        import re

        STOP = {"a", "the", "i", "my", "do", "is", "to", "how", "what", "can", "you", "me", "your", "are"}

        def words(text):
            return set(re.findall(r"[a-z0-9]+", text.lower())) - STOP

        class ChatBot:
            def __init__(self, faq):
                self.faq = faq
                self.name = None
                self.misses = 0
                self.history = []

            def find(self, question):
                asked = words(question)
                best, top = None, 0
                for q, answer in self.faq.items():
                    need = words(q)
                    score = len(asked & need) / len(need) if need else 0
                    if score >= 0.5 and score > top:
                        best, top = answer, score
                return best

            def reply(self, text):
                answer = self._answer(text)
                self.history.append((text, answer))
                return answer

            def _answer(self, text):
                met = re.search(r"my name is (\\w+)", text, re.I)
                if met:
                    self.name = met[1].capitalize()
                    return f"Nice to meet you, {self.name}!"
                found = self.find(text)
                if found is None:
                    self.misses += 1
                    if self.misses > 2:
                        return "Let me connect you to a person."
                    return "I'm not sure. Can you say it differently?"
                self.misses = 0
                if self.name:
                    return f"{self.name}, {found[0].lower()}{found[1:]}"
                return found
    '''),
    hints=["`re.search(r\"my name is (\\w+)\", text, re.I)` finds the name whatever the capitals; the name is in group 1.",
           "Keep `best` and `top` while you go through the FAQ, and replace them only when a score is higher.",
           "Count misses in `self.misses`. Set it back to 0 when an answer is found. The third miss in a row is the first one that connects to a person."],
    setup=D('''
        faq = {
            "How do I reset my password?": "Open Settings and choose Reset password.",
            "What are your opening hours?": "We are open from 9 to 17.",
            "How long does shipping take?": "Shipping takes three days.",
        }
    '''),
    hidden_setup=D('''
        def _talk(*lines):
            bot = ChatBot(faq)
            return [bot.reply(l) for l in lines]
        def _apart():
            a, b = ChatBot(faq), ChatBot(faq)
            a.reply("my name is Bo"); b.reply("opening hours")
            return a.name, b.name, len(a.history), b.history
    '''),
    tests=[T("finds an answer", 'ChatBot(faq).reply("reset the password please")', "'Open Settings and choose Reset password.'"),
           T("learns the name", 'ChatBot(faq).reply("MY NAME IS ana")', "'Nice to meet you, Ana!'"),
           T("words", 'sorted(words("How do I reset the Password?"))', "['password', 'reset']"),
           T("doesn't know", 'ChatBot(faq).reply("Tell me a joke")', '"I\'m not sure. Can you say it differently?"'),
           T("uses the name", '_talk("my name is bo", "shipping take long?")[1]', "'Bo, shipping takes three days.'", hidden=True),
           T("hands over", '_talk("x", "y", "z", "w")[1:]', '["I\'m not sure. Can you say it differently?", "Let me connect you to a person.", "Let me connect you to a person."]', hidden=True),
           T("an answer starts the count again", '_talk("x", "y", "opening hours", "z")[3]', '"I\'m not sure. Can you say it differently?"', hidden=True),
           T("half of the words is enough", 'ChatBot(faq).reply("hours?")', "'We are open from 9 to 17.'", hidden=True),
           T("memories are apart", "_apart()", "('Bo', None, 1, [('opening hours', 'We are open from 9 to 17.')])", hidden=True),
           T("empty message", '_talk("")', '["I\'m not sure. Can you say it differently?"]', hidden=True)],
))

# ---------------------------------------------------------------- 5. Image classification

P.append(dict(
    id="pj-digits", title="Handwritten digit reader", difficulty="hard", area="Image Classification", hours=5, needs=["u12", "u18"],
    text="Train a network in NumPy that reads handwritten digits it has never seen, with over 90% right.",
    description="1,797 small pictures of handwritten digits, 8 × 8 pixels each, come with the sandbox. Write a classifier in plain NumPy: one layer with a weight for every pixel and digit, softmax, and gradient descent. "
                "The tests train it on part of the pictures and check it on the rest.",
    objectives=["Train a classifier for ten classes.", "Write softmax and its slope yourself.", "Find out which digits get mixed up."],
    features=["Learns from pictures in a few seconds.", "Gives a probability for each digit.", "Shows its mistakes in a confusion matrix."],
    steps=["Write `softmax`: subtract the largest score of each row before `np.exp`.", "Write `one_hot`: a row of zeros with a single 1 at the right digit.",
           "Write `train`: the slope of the weights is `X.T @ (probabilities - one_hot) / rows`.", "Write `predict` and `confusion`."],
    expected="accuracy on new pictures: 0.95",
    testing=["Check that each row of `softmax` adds up to 1.", "Look at the confusion matrix: which digits look alike?"],
    assessment=["All sample and hidden tests pass.", "At least 90% of the new pictures are read correctly."],
    requirements=["`softmax(scores)` works on each row, and very large scores don't give `nan`.", "`one_hot(y, classes)` returns an array of shape (rows, classes).",
                  "`train(X, y)` returns a model. Pixels are numbers from 0 to 16 and `y` holds the digits 0 to 9.", "`predict(model, X)` returns the most likely digit of each row.",
                  "`confusion(real, guess)` returns a 10 × 10 table of counts: rows are the real digits, columns the guesses.",
                  "Training on 1,300 pictures must reach at least 90% on the others, within the time limit."],
    examples=[dict(input="one_hot(np.array([1, 0]), 3)", output="array([[0., 1., 0.], [1., 0., 0.]])", explain="One row per answer.")],
    constraints=["NumPy only: no scikit-learn models.", "10 seconds for everything together."],
    starter=D('''
        import numpy as np

        def softmax(scores):
            pass

        def one_hot(y, classes):
            pass

        def train(X, y):
            pass

        def predict(model, X):
            pass

        def confusion(real, guess):
            pass
    '''),
    solution=D('''
        import numpy as np

        def softmax(scores):
            e = np.exp(scores - scores.max(axis=1, keepdims=True))
            return e / e.sum(axis=1, keepdims=True)

        def one_hot(y, classes):
            return np.eye(classes)[y]

        def train(X, y):
            X = X / 16
            W, b = np.zeros((X.shape[1], 10)), np.zeros(10)
            T = one_hot(y, 10)
            for _ in range(400):
                error = softmax(X @ W + b) - T
                W -= 0.5 * X.T @ error / len(X)
                b -= 0.5 * error.mean(axis=0)
            return W, b

        def predict(model, X):
            W, b = model
            return (X / 16 @ W + b).argmax(axis=1)

        def confusion(real, guess):
            table = np.zeros((10, 10), dtype=int)
            np.add.at(table, (real, guess), 1)
            return table
    '''),
    hints=["`np.eye(classes)[y]` picks one row of the identity matrix for each answer.",
           "Divide the pixels by 16, in `train` and in `predict`. Then a rate of 0.5 and 400 steps are enough.",
           "Inside the loop: `error = softmax(X @ W + b) - one_hot(y, 10)`, then `W -= rate * X.T @ error / len(X)`."],
    setup=D('''
        import numpy as np
        from sklearn.datasets import load_digits
        _d = load_digits()
        X_train, y_train, X_new, y_new = _d.data[:1300], _d.target[:1300], _d.data[1300:], _d.target[1300:]
    '''),
    hidden_setup=D('''
        _m = []
        def _model():
            if not _m:
                _m.append(train(X_train.copy(), y_train.copy()))
            return _m[0]
    '''),
    time_limit=10,
    tests=[T("softmax adds up to 1", "softmax(np.array([[1., 2.], [0., 0.]])).sum(axis=1).round(6).tolist()", "[1.0, 1.0]"),
           T("one row per answer", "one_hot(np.array([1, 0]), 3).tolist()", "[[0.0, 1.0, 0.0], [1.0, 0.0, 0.0]]"),
           T("knows its training pictures", "bool((predict(train(X_train, y_train), X_train) == y_train).mean() > 0.9)", "True"),
           T("huge scores", "softmax(np.array([[1000., 0.]])).round(3).tolist()", "[[1.0, 0.0]]", hidden=True),
           T("90% of new pictures", "bool((predict(_model(), X_new) == y_new).mean() >= 0.9)", "True", hidden=True),
           T("whole numbers from 0 to 9", "sorted(set(np.asarray(predict(_model(), X_new)).tolist())) == list(range(10))", "True", hidden=True),
           T("confusion matrix", "(lambda c: (np.asarray(c).shape, int(np.asarray(c)[3][5]), int(np.asarray(c).sum())))(confusion(np.array([3, 3, 3, 1]), np.array([5, 5, 3, 1])))", "((10, 10), 2, 4)", hidden=True)],
))

# ---------------------------------------------------------------- 6. Capstone

P.append(dict(
    id="pj-capstone", title="Support ticket assistant", difficulty="hard", area="Final Capstone Project", hours=8, needs=["u14", "u17", "u19"],
    text="Everything together: read data, store it, train a model, test it, and answer customers.",
    description="Build the engine behind a support team. Tickets arrive as JSON. Your program cleans them, stores them in a database, learns from old tickets which team each one belongs to, sends new ones the right way, and reports how well it does. "
                "It needs files of data, SQL, statistics, machine learning and good design, just like the real thing.",
    objectives=["Connect data, database and model in one program.", "Train a text classifier (naive Bayes) from scratch.", "Send unsure cases to a person."],
    features=["Survives broken input.", "Stores tickets without doubles.", "Explains its performance with numbers."],
    steps=["`load`: read one JSON object per line and skip lines that are broken or incomplete.",
           "`Store`: a table with the primary key `id`. `INSERT OR REPLACE` avoids doubles.",
           "`Router.fit`: count the tickets per team, and each word per team.",
           "`Router.predict`: add up the logarithms of the probabilities, and turn them into a share with softmax.",
           "`evaluate`: train on one part, test on the other, and count.",
           "`handle`: put it all together for new tickets."],
    expected='handle(store, router, \'{"id": 9, "text": "I want my money back"}\')\n{"billing": 1}',
    testing=["Send a line that isn't JSON.", "Send the same ticket twice.", "Send a ticket with words the model has never seen."],
    assessment=["All sample and hidden tests pass.", "New words, empty texts and broken lines don't stop it.", "You can explain every part to someone else."],
    requirements=["`tokens(text)` returns the list of words in small letters: runs of a to z.",
                  "`load(text)` returns a list of tickets (dictionaries) from text with one JSON object per line. Skip lines that aren't valid JSON objects, and those without `id` or `text`.",
                  "`Store()` opens a database in memory. `add(ticket)` saves the `id`, `text` and `team` (`None` when missing) and replaces a ticket with the same id. `count()` returns a dictionary with the number of tickets per team.",
                  "`Router().fit(tickets)` learns from tickets with a `team`, and returns the router. `predict(text)` returns `(team, confidence)` with the confidence between 0 and 1. Use add-one smoothing: (count of the word in the team + 1) / (words in the team + size of the vocabulary). Ignore words that no training ticket has.",
                  "`evaluate(router, tickets)` returns the share of tickets sent to the right team, rounded to 2 decimal places, or `None` for an empty list.",
                  "`handle(store, router, text, sure=0.6)` loads new tickets, gives each the predicted team, or `\"person\"` when the confidence is below `sure`, saves them, and returns the number of tickets per team in this batch."],
    examples=[dict(input='load(\'{"id": 1, "text": "Hi"}\\noops\')', output="[{'id': 1, 'text': 'Hi'}]", explain="The second line isn't JSON.")],
    constraints=["Only the standard library."],
    starter=D('''
        import json
        import math
        import re
        import sqlite3
        from collections import Counter

        def tokens(text):
            pass

        def load(text):
            pass

        class Store:
            def __init__(self):
                pass

            def add(self, ticket):
                pass

            def count(self):
                pass

        class Router:
            def fit(self, tickets):
                pass

            def predict(self, text):
                pass

        def evaluate(router, tickets):
            pass

        def handle(store, router, text, sure=0.6):
            pass
    '''),
    solution=D('''
        import json
        import math
        import re
        import sqlite3
        from collections import Counter

        def tokens(text):
            return re.findall(r"[a-z]+", text.lower())

        def load(text):
            out = []
            for line in text.splitlines():
                try:
                    ticket = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if isinstance(ticket, dict) and "id" in ticket and "text" in ticket:
                    out.append(ticket)
            return out

        class Store:
            def __init__(self):
                self.db = sqlite3.connect(":memory:")
                self.db.execute("CREATE TABLE tickets (id INTEGER PRIMARY KEY, text TEXT, team TEXT)")

            def add(self, ticket):
                with self.db:
                    self.db.execute("INSERT OR REPLACE INTO tickets VALUES (?, ?, ?)",
                                    (ticket["id"], ticket["text"], ticket.get("team")))

            def count(self):
                return dict(self.db.execute("SELECT team, COUNT(*) FROM tickets GROUP BY team"))

        class Router:
            def fit(self, tickets):
                known = [t for t in tickets if t.get("team")]
                self.teams = Counter(t["team"] for t in known)
                self.words = {team: Counter() for team in self.teams}
                for t in known:
                    self.words[t["team"]].update(tokens(t["text"]))
                self.vocabulary = set().union(*self.words.values())
                return self

            def predict(self, text):
                total = sum(self.teams.values())
                scores = {}
                for team, n in self.teams.items():
                    size = sum(self.words[team].values()) + len(self.vocabulary)
                    score = math.log(n / total)
                    for w in tokens(text):
                        if w in self.vocabulary:
                            score += math.log((self.words[team][w] + 1) / size)
                    scores[team] = score
                best = max(scores, key=scores.get)
                share = 1 / sum(math.exp(s - scores[best]) for s in scores.values())
                return best, share

        def evaluate(router, tickets):
            if not tickets:
                return None
            right = sum(router.predict(t["text"])[0] == t["team"] for t in tickets)
            return round(right / len(tickets), 2)

        def handle(store, router, text, sure=0.6):
            sent = Counter()
            for ticket in load(text):
                team, confidence = router.predict(ticket["text"])
                ticket["team"] = team if confidence >= sure else "person"
                store.add(ticket)
                sent[ticket["team"]] += 1
            return dict(sent)
    '''),
    hints=["Work from top to bottom and run the sample tests after each part. `json.JSONDecodeError` is what a broken line raises.",
           "For each team: start with `math.log(tickets of the team / all tickets)`, then add `math.log((count + 1) / (words in the team + vocabulary))` for each known word.",
           "Turn the scores into a confidence with `1 / sum(math.exp(s - best) for s in scores)`, where `best` is the highest score."],
    setup=D('''
        old = [
            {"id": 1, "text": "My card was charged twice", "team": "billing"},
            {"id": 2, "text": "Please send the invoice again, the charge is wrong", "team": "billing"},
            {"id": 3, "text": "I want my money back", "team": "billing"},
            {"id": 4, "text": "The app crashes when I log in", "team": "tech"},
            {"id": 5, "text": "Login button does nothing, the app is frozen", "team": "tech"},
            {"id": 6, "text": "Error message after the update", "team": "tech"},
        ]
    '''),
    hidden_setup=D('''
        def _store(*tickets):
            s = Store()
            for t in tickets:
                s.add(t)
            return s
        def _batch(text, **kw):
            s = Store()
            return handle(s, Router().fit(old), text, **kw), s.count()
        _new = [{"text": "charged for the wrong invoice", "team": "billing"}, {"text": "the app shows an error", "team": "tech"}, {"text": "crashes after login", "team": "tech"}, {"text": "money", "team": "tech"}]
    '''),
    tests=[T("words of a text", 'tokens("Hi, I\'m Bo!")', "['hi', 'i', 'm', 'bo']"), T("skips a broken line", 'load(\'{"id": 1, "text": "Hi"}\\noops\')', "[{'id': 1, 'text': 'Hi'}]"),
           T("no doubles", '_store({"id": 1, "text": "a", "team": "tech"}, {"id": 1, "text": "b", "team": "billing"}).count()', "{'billing': 1}"),
           T("right team", 'Router().fit(old).predict("I was charged twice")[0]', "'billing'"),
           T("sends a new ticket", '_batch(\'{"id": 9, "text": "I want my money back"}\')', "({'billing': 1}, {'billing': 1})"),
           T("skips incomplete tickets", 'load(\'{"id": 1}\\n[1, 2]\\n\\n5\\n{"id": 2, "text": ""}\')', "[{'id': 2, 'text': ''}]", hidden=True),
           T("a ticket without a team", '_store({"id": 1, "text": "a"}).count()', "{None: 1}", hidden=True),
           T("exact confidence", 'round(Router().fit(old).predict("app")[1], 3)', "0.746", hidden=True),
           T("unknown words change nothing", 'round(Router().fit(old).predict("zebra")[1], 3)', "0.5", hidden=True),
           T("learns only from marked tickets", 'Router().fit(old + [{"id": 7, "text": "x"}]).predict("app error")[0]', "'tech'", hidden=True),
           T("score", "(evaluate(Router().fit(old), _new), evaluate(Router().fit(old), []))", "(0.75, None)", hidden=True),
           T("unsure goes to a person", '_batch(\'{"id": 1, "text": "zebra"}\\n{"id": 2, "text": "app error"}\')', "({'person': 1, 'tech': 1}, {'person': 1, 'tech': 1})", hidden=True),
           T("stricter limit", '_batch(\'{"id": 1, "text": "app"}\', sure=0.99)[0]', "{'person': 1}", hidden=True)],
))

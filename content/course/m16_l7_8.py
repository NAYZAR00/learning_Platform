"""Module 16, lessons 7-8: Git and GitHub, Project structure."""
from lib import *
from m11_l1_2 import INP
from m12_l1_2 import MOD


def S(s):
    """Task code written with real line breaks."""
    return D(s).rstrip("\n")


WRITE = '''import importlib
import sys
from pathlib import Path


def write_files(files):
    """Save {path: text} and let Python import from this folder."""
    for name, text in files.items():
        path = Path(name)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    if "." not in sys.path:
        sys.path.insert(0, ".")
    importlib.invalidate_caches()


'''

L7 = lesson(
    title="Git and GitHub",
    minutes=50,
    objectives=[
        "Explain what version control does and what a commit is.",
        "Use the everyday workflow: status, add, commit, log.",
        "Create branches and merge them, and resolve conflicts.",
        "Keep generated files and secrets out of a repository with .gitignore.",
        "Share work on GitHub with push, pull and pull requests.",
    ],
    intro=P("""
        `essay_final.docx`, `essay_final2.docx`, `essay_REALLY_final.docx`... **Version control** replaces that with a proper history: every saved version, who made it, when and why. **Git** is the version control system almost every software team uses, and **GitHub** is the most popular website for sharing Git projects.

        Git is a command-line program, so try this lesson's commands in a terminal on your own computer. The exercises here use Python to work with Git's ideas and its output, which shows you how it works inside.
    """),
    definition=P("""
        - A **repository** (repo) is a project folder whose history Git records.
        - A **commit** is a saved snapshot of the project with a message, an author, a time and a link to its **parent** commit. Its ID is a hash such as `a1b2c3d`.
        - A **branch** is a movable name for a commit, giving you a separate line of work.
        - A **remote** is a copy of the repository somewhere else, usually on GitHub.
    """),
    why=P("""
        - **Undo**: go back to any committed version.
        - **Understand**: see what changed, when and why.
        - **Experiment**: try ideas on a branch without breaking what works.
        - **Work together**: many people can change one project and combine the results.
    """),
    how=P("""
        1. Start: `git init` in a new project, or `git clone URL` for an existing one.
        2. Make a branch: `git switch -c add-search`.
        3. Edit, check with `git status` and `git diff`, stage with `git add`.
        4. Commit: `git commit -m "Add search by title"`.
        5. Push the branch and open a **pull request** on GitHub so others can review it.
    """),
    syntax=dict(
        code=D('''
            git clone https://github.com/you/shop.git
            git switch -c fix-vat
            git status
            git add prices.py test_prices.py
            git commit -m "Fix VAT rounding for small prices"
            git push -u origin fix-vat
            git switch main
            git pull
        '''),
        notes=[
            "Copy a repository from GitHub to your computer.",
            "Create a branch and move to it.",
            "What has changed? What is staged?",
            "Stage the files for the next commit.",
            "Save a snapshot with a message.",
            "Send the branch to GitHub (origin is the usual name for the remote).",
            "Go back to the main branch.",
            "Fetch and merge what others have done.",
        ],
    ),
    explanation=[
        dict(heading="Commits and snapshots", body=P("""
            Each commit stores a snapshot of your files plus a link to the commit before it, so history is a chain (really a **graph**, as in Module 15):

            ```
            a1b2c3d <- 9f8e7d6 <- 5c4b3a2   (main)
            ```

            IDs are **hashes** of the content, so changing anything in a commit gives a different ID. You usually see just the first 7 characters.

            Write messages in the imperative, as if finishing "this commit will...": `Fix login error on empty password`. Keep the first line to about 50 characters.
        """)),
        dict(heading="The basic workflow", body=P("""
            A change passes through three places:

            | Place | How it gets there |
            |---|---|
            | **Working folder** | you edit a file |
            | **Staging area** | `git add file` chooses it for the next commit |
            | **Repository** | `git commit` saves what is staged |

            | Command | Shows or does |
            |---|---|
            | `git status` | changed, staged and untracked files |
            | `git diff` | the exact lines changed |
            | `git log --oneline` | the history, one line each |
            | `git restore file` | throws away unstaged changes to a file (can't be undone!) |
            | `git revert ID` | a new commit that undoes an old one |

            Commit small, complete steps: one idea per commit.
        """)),
        dict(heading="Branches and merging", body=P("""
            ```
            git switch -c dark-mode     # create a branch and move to it
            ...edit and commit...
            git switch main
            git merge dark-mode         # bring the work into main
            ```

            If main hasn't moved, Git just moves it forward (a **fast-forward**). Otherwise it makes a merge commit with two parents.

            When both branches changed the same lines, you get a **conflict** and Git marks the place:

            ```
            <<<<<<< HEAD
            VAT = 0.2
            =======
            VAT = 0.25
            >>>>>>> new-rate
            ```

            Edit the file to what it should be, delete the three marker lines, then `git add` and `git commit`.
        """)),
        dict(heading="Ignoring files", body=P("""
            A `.gitignore` file lists what Git should leave alone:

            ```
            __pycache__/
            .venv/
            *.log
            .env
            ```

            Ignore files that are **generated** (caches, builds), **personal** (editor settings) or **secret** (passwords, API keys).

            A secret that was committed stays in the history even after you delete the file. If it was ever pushed, treat it as stolen: **replace the key first**, then clean up. Also, `.gitignore` has no effect on files Git already tracks; use `git rm --cached file` for those.
        """)),
        dict(heading="GitHub and pull requests", body=P("""
            **Git** is the tool; **GitHub** is a website that hosts repositories and adds teamwork around them.

            1. `git push` sends your branch to GitHub.
            2. Open a **pull request** (PR): "please merge this branch".
            3. Tests run automatically (GitHub Actions) and teammates **review** the changes.
            4. When it's approved, the PR is merged into `main`.

            **Issues** track bugs and ideas; writing `Fixes #42` in a PR closes issue 42 when it's merged. To contribute to someone else's project, **fork** it (make your own copy), push there and open a PR. A good `README.md` explains what the project is and how to run it.
        """)),
    ],
    examples=[
        example("How Git names content", '''
            import hashlib

            def blob_id(text):
                data = text.encode("utf-8")
                header = f"blob {len(data)}\\0".encode()
                return hashlib.sha1(header + data).hexdigest()

            print(blob_id("hello\\n"))
            print(blob_id("hello\\n") == blob_id("hello\\n"))
            print(blob_id("hello!\\n")[:7] == blob_id("hello\\n")[:7])
        ''', "ce013625030ba8dba906f756967f9e9ca394464a\nTrue\nFalse", [
            "Hash functions.",
            "The ID Git gives a file's content.",
            "Files are bytes.",
            "Git puts a short header first.",
            "The SHA-1 hash as text.",
            "The same ID as `git hash-object` gives for this file.",
            "Same content, same ID: stored only once.",
            "One extra character: a completely different ID.",
        ]),
        example("History is a chain of commits", '''
            commits = {
                "5c4b3a2": ("Fix VAT rounding", "9f8e7d6"),
                "9f8e7d6": ("Add basket", "a1b2c3d"),
                "a1b2c3d": ("First version", None),
            }

            current = "5c4b3a2"
            while current:
                message, parent = commits[current]
                print(current, message)
                current = parent
        ''', "5c4b3a2 Fix VAT rounding\n9f8e7d6 Add basket\na1b2c3d First version", [
            "Each commit has a message and a parent.",
            "The newest...",
            "...the one before...",
            "...and the first, with no parent.",
            "...",
            "Start where the branch points.",
            "Until there's no parent...",
            "...look the commit up...",
            "...show it...",
            "...and step back. This is what git log --oneline does.",
        ]),
        example("Reading git status", '''
            status = [" M prices.py", "M  basket.py", "A  search.py", "?? notes.txt"]

            for line in status:
                staged, unstaged, name = line[0], line[1], line[3:]
                if line.startswith("??"):
                    print(f"{name}: untracked")
                elif staged != " ":
                    print(f"{name}: staged")
                else:
                    print(f"{name}: changed, not staged")
        ''', "prices.py: changed, not staged\nbasket.py: staged\nsearch.py: staged\nnotes.txt: untracked", [
            "The output of `git status --porcelain`, made for programs to read.",
            "Each line...",
            "...has two status letters, a space and the file name.",
            "Two question marks: Git has never seen it.",
            "...",
            "A letter in the first column...",
            "...means it will be in the next commit.",
            "Only the second column...",
            "...means edited but not added.",
        ]),
        example("Branches are just names", '''
            parents = {"c1": None, "c2": "c1"}
            branches = {"main": "c2"}

            branches["dark-mode"] = branches["main"]
            parents["c3"] = branches["dark-mode"]
            branches["dark-mode"] = "c3"
            print(branches)

            branches["main"] = branches["dark-mode"]
            print(branches)
        ''', "{'main': 'c2', 'dark-mode': 'c3'}\n{'main': 'c3', 'dark-mode': 'c3'}", [
            "Two commits so far.",
            "main points to the newest.",
            "git switch -c dark-mode: a new name for the same commit.",
            "git commit: a new commit whose parent is the old one...",
            "...and only the current branch moves.",
            "main hasn't changed.",
            "git merge dark-mode: main moves forward (a fast-forward).",
            "Both names now point to c3.",
        ]),
        example("Which files are ignored?", '''
            from fnmatch import fnmatch

            patterns = ["*.log", "__pycache__/", ".env"]

            def is_ignored(path):
                parts = path.split("/")
                for pattern in patterns:
                    if pattern.endswith("/"):
                        if pattern.rstrip("/") in parts[:-1]:
                            return True
                    elif fnmatch(parts[-1], pattern):
                        return True
                return False

            for path in ["app.py", "logs/today.log", "__pycache__/app.pyc", ".env"]:
                print(path, is_ignored(path))
        ''', "app.py False\nlogs/today.log True\n__pycache__/app.pyc True\n.env True", [
            "Matches names against patterns with *.",
            "A small .gitignore.",
            "A simplified version of Git's rules.",
            "Folders and the file name.",
            "Try each pattern.",
            "A pattern ending in / means a folder...",
            "...anywhere above the file...",
            "...ignores everything inside.",
            "Otherwise compare the file name...",
            "...and ignore a match.",
            "No pattern matched: Git will notice this file.",
            "Four files...",
            "...only app.py should be committed.",
        ]),
    ],
    applications=[
        dict(title="Every software team", body="Changes are made on branches, reviewed in pull requests and merged."),
        dict(title="Open source", body="Anyone can fork a project and suggest an improvement."),
        dict(title="Your portfolio", body="Employers look at GitHub profiles to see real work."),
        dict(title="Automation", body="A push can run tests, build and deploy the application."),
    ],
    comparison=dict(
        title="Git and GitHub",
        intro="They're often confused, but they're different things.",
        columns=["", "Git", "GitHub"],
        rows=[
            ["What it is", "a program on your computer", "a website"],
            ["Works offline", "yes", "no"],
            ["Job", "records history, branches, merges", "hosts repos, reviews, issues"],
            ["Alternatives", "Mercurial, Subversion", "GitLab, Bitbucket"],
        ],
    ),
    mistakes=[
        mistake("Vague commit messages", '''
            git commit -m "stuff"
        ''', '''
            git commit -m "Fix crash when the basket is empty"
        ''', "Your future self reads these messages to find a change."),
        mistake("Committing secrets", '''
            git add .            # includes .env with your API key
        ''', '''
            echo ".env" >> .gitignore
            git status           # check what will be added
            git add app.py
        ''', "A pushed secret must be replaced, not just deleted."),
        mistake("Working directly on main", '''
            git switch main
            # ...a week of half-finished changes
        ''', '''
            git switch -c new-checkout
        ''', "Branches keep main working for everyone."),
        mistake("Leaving conflict markers in the file", '''
            <<<<<<< HEAD
            VAT = 0.2
            =======
            VAT = 0.25
            >>>>>>> new-rate
        ''', '''
            VAT = 0.25
        ''', "Choose the right content and delete all three marker lines."),
    ],
    best=[
        "Commit small, complete steps with clear messages.",
        "Run git status and git diff before every commit.",
        "Do each piece of work on its own branch.",
        "Add a .gitignore before the first commit; never commit secrets.",
        "Pull often, so conflicts stay small.",
    ],
    summary=[
        "Git records snapshots called commits, each linked to its parent.",
        "Edit, git add, git commit: working folder, staging area, repository.",
        "Branches are movable names; merging combines them, sometimes with conflicts to resolve.",
        ".gitignore keeps generated files and secrets out.",
        "GitHub hosts repositories and adds pull requests, reviews and issues.",
    ],
    quiz=[
        output('''
            parents = {"c3": "c2", "c2": "c1", "c1": None}
            log = []
            c = "c3"
            while c:
                log.append(c)
                c = parents[c]
            print(log)
        ''', ["['c3', 'c2', 'c1']", "['c1', 'c2', 'c3']", "['c3']"], 0, "Follow the parent links from the newest commit back.",
            whys={1: "Git's log starts at the newest.", 2: "The loop continues until there's no parent."}, topic="Commits and snapshots"),
        output('''
            branches = {"main": "c1"}
            branches["fix"] = branches["main"]
            branches["fix"] = "c2"
            print(branches["main"], branches["fix"])
        ''', ["c1 c2", "c2 c2", "c1 c1"], 0, "A commit on fix moves only fix.",
            whys={1: "main moves when you merge.", 2: "fix moved to c2."}, topic="Branches and merging"),
        choice("What does `git add prices.py` do?", ["Stages the file for the next commit", "Saves a commit", "Uploads the file to GitHub", "Creates the file"], 0,
               "It chooses what the next commit will contain.", whys={1: "That's git commit.", 2: "That's git push.", 3: "It must already exist."}, topic="The basic workflow"),
        choice("You pushed an API key to a public repository. What do you do first?", ["Replace (revoke) the key", "Delete the file and commit", "Add it to .gitignore", "Rename the repository"], 0,
               "It's in the history and may already be copied.", whys={1: "The key stays in the history.", 2: "That doesn't remove what's committed.", 3: "The key is still exposed."}, topic="Ignoring files"),
        choice("What is a pull request?", ["A request to review and merge a branch", "A command that downloads a repo", "A bug report", "A backup"], 0,
               "Teammates review the changes before they reach main.", whys={1: "That's git clone or git pull.", 2: "That's an issue.", 3: "Pushing makes a copy, but that isn't a PR."}, topic="GitHub and pull requests"),
        choice("Which is the best commit message?", ["Fix total when a price is zero", "changes", "Fixed some stuff in a few of the files today", "asdf"], 0,
               "Short, specific and imperative.", whys={1: "It says nothing.", 2: "Vague: which stuff?", 3: "Meaningless."}, topic="Commits and snapshots"),
        error('''
            commits = {"a1": None, "b2": "a1"}
            print(commits["b2"])
            print(commits["c3"])
        ''', 2, "There's no commit c3, like asking Git for an unknown ID.", raises="KeyError", topic="Commits and snapshots"),
        blanks("Complete the commands, in the order you'd use them, so the program prints `git add app.py, git commit`.", '''
            steps = ["git ___ app.py", "git ___"]
            print(", ".join(steps))
        ''', ["add", "commit", "push", "clone"], ["add", "commit"], "Stage first, then commit.", expect="git add app.py, git commit", topic="The basic workflow"),
        match([["git clone", "Copy a repository to your computer"], ["git switch -c", "Create a branch and move to it"], ["git push", "Send commits to the remote"], ["git log", "Show the history"]],
              prompt="Match each command to what it does.", topic="GitHub and pull requests"),
        arrange("Arrange the lines so the program lists the ignored files and prints `['a.log']`.", ["from fnmatch import fnmatch", "files = [\"a.log\", \"app.py\"]", "ignored = [f for f in files if fnmatch(f, \"*.log\")]", "print(ignored)"],
                "Import, data, filter, print.", expect="['a.log']", topic="Ignoring files"),
        write("The text has conflict markers. Print only the lines that aren't markers (they start with `<<<<<<<`, `=======` or `>>>>>>>`):\n\n```\na = 1\nb = 2\n```", "a = 1\nb = 2", '''
            lines = ["<<<<<<< HEAD", "a = 1", "=======", "b = 2", ">>>>>>> other"]
            for line in lines:
                if not line.startswith(("<<<<<<<", "=======", ">>>>>>>")):
                    print(line)
        ''', "startswith accepts a tuple of prefixes.", starter='lines = ["<<<<<<< HEAD", "a = 1", "=======", "b = 2", ">>>>>>> other"]\n', topic="Branches and merging"),
    ],
    tasks=[
        task("easy", "Check a commit message", "Write `message_problems(message)` returning a list of problems, in this order: `too long` (over 50 characters), `start with a capital`, `no full stop at the end`:\n\n```\n[]\n['start with a capital', 'no full stop at the end']\n['too long']\n```",
             requirements=["Return an empty list for a good message."], constraints=MOD, starter="",
             solution=S('''
                 def message_problems(message):
                     problems = []
                     if len(message) > 50:
                         problems.append("too long")
                     if not message[:1].isupper():
                         problems.append("start with a capital")
                     if message.endswith("."):
                         problems.append("no full stop at the end")
                     return problems


                 print(message_problems("Fix total when a price is zero"))
                 print(message_problems("fixed it."))
                 print(message_problems("Change the way the basket works out totals for members"))
             '''), out="[]\n['start with a capital', 'no full stop at the end']\n['too long']",
             tests=[T("edges", "[message_problems('A' * 50), message_problems('')]", [[], ["start with a capital"]], hidden=True)],
             hints=["message[:1] is safe for an empty message.", "Append each problem to a list."]),
        task("easy", "Read the log", "Write `parse_log(text)` that turns `git log --oneline` output into a list of `(id, message)` tuples:\n\n```\n5c4b3a2 | Fix VAT rounding\n9f8e7d6 | Add basket\n2 commits\n```",
             requirements=["Split each line once."], constraints=MOD, starter='LOG = "5c4b3a2 Fix VAT rounding\\n9f8e7d6 Add basket"\n',
             solution=S('''
                 LOG = "5c4b3a2 Fix VAT rounding\\n9f8e7d6 Add basket"


                 def parse_log(text):
                     return [tuple(line.split(" ", 1)) for line in text.splitlines()]


                 commits = parse_log(LOG)
                 for commit_id, message in commits:
                     print(commit_id, "|", message)
                 print(len(commits), "commits")
             '''), out="5c4b3a2 | Fix VAT rounding\n9f8e7d6 | Add basket\n2 commits",
             tests=[T("one", "[parse_log('abc1234 Tidy up the docs'), parse_log('')]", [[["abc1234", "Tidy up the docs"]], []], hidden=True)],
             hints=["line.split(' ', 1) splits at the first space only.", "splitlines() of an empty text is an empty list."]),
        task("easy", "Sort out the status", "Write `status_summary(lines)` for `git status --porcelain` lines, returning a dict with lists `staged` (a letter in column 1), `changed` (a letter in column 2) and `untracked` (`??`). A file can be both staged and changed:\n\n```\n{'staged': ['basket.py', 'cart.py'], 'changed': ['prices.py', 'cart.py'], 'untracked': ['notes.txt']}\n```",
             requirements=["The file name starts at index 3."], constraints=MOD, starter='STATUS = [" M prices.py", "M  basket.py", "?? notes.txt", "MM cart.py"]\n',
             solution=S('''
                 STATUS = [" M prices.py", "M  basket.py", "?? notes.txt", "MM cart.py"]


                 def status_summary(lines):
                     summary = {"staged": [], "changed": [], "untracked": []}
                     for line in lines:
                         name = line[3:]
                         if line.startswith("??"):
                             summary["untracked"].append(name)
                             continue
                         if line[0] != " ":
                             summary["staged"].append(name)
                         if line[1] != " ":
                             summary["changed"].append(name)
                     return summary


                 print(status_summary(STATUS))
             '''), out="{'staged': ['basket.py', 'cart.py'], 'changed': ['prices.py', 'cart.py'], 'untracked': ['notes.txt']}",
             tests=[T("clean", "status_summary([])", {"staged": [], "changed": [], "untracked": []}, hidden=True), T("deleted", "status_summary(['D  old.py'])['staged']", ["old.py"], hidden=True)],
             hints=["Deal with ?? first.", "Check line[0] and line[1] separately."]),
        task("easy", "Branch names", "Write `branch_name(kind, issue, title)` that makes names like `fix/42-login-page-crash`: lower case, words joined by `-`, punctuation removed:\n\n```\nfix/42-login-page-crash\nfeature/7-dark-mode\n```",
             requirements=["Keep only letters, digits and spaces from the title."], constraints=MOD, starter="",
             solution=S('''
                 def branch_name(kind, issue, title):
                     kept = "".join(ch for ch in title.lower() if ch.isalnum() or ch == " ")
                     return f"{kind}/{issue}-{'-'.join(kept.split())}"


                 print(branch_name("fix", 42, "Login page: crash!"))
                 print(branch_name("feature", 7, "Dark  mode"))
             '''), out="fix/42-login-page-crash\nfeature/7-dark-mode",
             tests=[T("more", "branch_name('docs', 101, \"What's new in v2?\")", "docs/101-whats-new-in-v2", hidden=True)],
             hints=["Filter the characters, then split() and join.", "split() without arguments ignores extra spaces."]),
        task("easy", "Staging", "Model the staging area. Write `add(name)` (moves a file from CHANGED to STAGED; ignores unknown names) and `commit(message)` (returns the files committed, sorted, and empties STAGED):\n\n```\n['a.py', 'b.py']\n[]\n{'notes.txt'}\n```",
             requirements=["Use the two sets."], constraints=MOD, starter='CHANGED = {"a.py", "b.py", "notes.txt"}\nSTAGED = set()\n',
             solution=S('''
                 CHANGED = {"a.py", "b.py", "notes.txt"}
                 STAGED = set()


                 def add(name):
                     if name in CHANGED:
                         CHANGED.remove(name)
                         STAGED.add(name)


                 def commit(message):
                     files = sorted(STAGED)
                     STAGED.clear()
                     return files


                 add("b.py")
                 add("a.py")
                 add("missing.py")
                 print(commit("Add a and b"))
                 print(commit("Nothing staged"))
                 print(CHANGED)
             '''), out="['a.py', 'b.py']\n[]\n{'notes.txt'}",
             tests=[T("again", "(CHANGED.add('z.py'), add('z.py'), commit('z'), 'z.py' in CHANGED)[2:]", [["z.py"], False], hidden=True)],
             hints=["Sort the staged files before clearing the set.", "Only move names that are in CHANGED."]),
        task("intermediate", "Git's file IDs", "Git's ID for a file is the SHA-1 of `blob SIZE\\0` followed by the content (SIZE in **bytes**). Write `blob_id(text)` and `short(blob)` (the first 7 characters):\n\n```\nce013625030ba8dba906f756967f9e9ca394464a\ne69de29\n```",
             requirements=["Encode the text as UTF-8 before measuring it."], constraints=MOD, starter="import hashlib\n",
             solution=S('''
                 import hashlib


                 def blob_id(text):
                     data = text.encode("utf-8")
                     return hashlib.sha1(b"blob %d\\0" % len(data) + data).hexdigest()


                 def short(blob):
                     return blob[:7]


                 print(blob_id("hello\\n"))
                 print(short(blob_id("")))
             '''), out="ce013625030ba8dba906f756967f9e9ca394464a\ne69de29",
             tests=[T("bytes, not characters", "blob_id('café') == __import__('hashlib').sha1(b'blob 5' + bytes(1) + 'café'.encode()).hexdigest()", True, hidden=True)],
             hints=["len(text.encode()) can be more than len(text).", "The header ends with a zero byte: \\0."]),
        task("intermediate", "A .gitignore checker", "Write `is_ignored(path, patterns)`: a pattern ending in `/` ignores everything in a folder of that name (at any depth); other patterns are compared with the file name using `fnmatch`. Print the files Git would see:\n\n```\napp.py\nsrc/login.py\nREADME.md\n```",
             requirements=["Use fnmatch."], constraints=MOD,
             starter='from fnmatch import fnmatch\n\nPATTERNS = ["*.log", ".venv/", "__pycache__/", ".env"]\nFILES = ["app.py", "debug.log", ".env", "src/login.py", "src/__pycache__/login.pyc", ".venv/bin/python", "README.md"]\n',
             solution=S('''
                 from fnmatch import fnmatch

                 PATTERNS = ["*.log", ".venv/", "__pycache__/", ".env"]
                 FILES = ["app.py", "debug.log", ".env", "src/login.py", "src/__pycache__/login.pyc", ".venv/bin/python", "README.md"]


                 def is_ignored(path, patterns):
                     *folders, name = path.split("/")
                     for pattern in patterns:
                         if pattern.endswith("/"):
                             if pattern[:-1] in folders:
                                 return True
                         elif fnmatch(name, pattern):
                             return True
                     return False


                 for path in FILES:
                     if not is_ignored(path, PATTERNS):
                         print(path)
             '''), out="app.py\nsrc/login.py\nREADME.md",
             tests=[T("more", "[is_ignored('build', ['build/']), is_ignored('x/build/y.txt', ['build/']), is_ignored('a.py', []), is_ignored('d/x.tmp', ['*.tmp'])]", [False, True, False, True], hidden=True)],
             hints=["*folders, name = path.split('/')", "A file called build isn't a folder, so 'build/' doesn't match it."]),
        task("intermediate", "A tiny repository", "Write a class `Repo` with `commit(message)` (returns the new ID: `c1`, `c2`, ...) and `log()` (messages with IDs, newest first). Each commit stores its parent, and `log` must follow the parent links:\n\n```\nc3 Add search\nc2 Add basket\nc1 First version\n```",
             requirements=["Store commits as {id: (message, parent)}."], constraints=MOD, starter="",
             solution=S('''
                 class Repo:
                     def __init__(self):
                         self.commits = {}
                         self.head = None

                     def commit(self, message):
                         commit_id = f"c{len(self.commits) + 1}"
                         self.commits[commit_id] = (message, self.head)
                         self.head = commit_id
                         return commit_id

                     def log(self):
                         lines = []
                         current = self.head
                         while current:
                             message, parent = self.commits[current]
                             lines.append(f"{current} {message}")
                             current = parent
                         return lines


                 repo = Repo()
                 for message in ["First version", "Add basket", "Add search"]:
                     repo.commit(message)
                 print("\\n".join(repo.log()))
             '''), out="c3 Add search\nc2 Add basket\nc1 First version",
             tests=[T("empty", "Repo().log()", [], hidden=True), T("parents", "(lambda r: (r.commit('a'), r.commit('b'), r.commits)[2])(Repo())", {"c1": ["a", None], "c2": ["b", "c1"]}, hidden=True),
                    T("follows links", "(lambda r: (r.commit('a'), r.commit('b'), setattr(r, 'head', 'c1'), r.log())[3])(Repo())", ["c1 a"], hidden=True)],
             hints=["The new commit's parent is the current head.", "In log, start at head and move to the parent until it's None."]),
        task("intermediate", "How big is the change?", "Use `difflib.ndiff` to write `diff_stat(old, new)` returning `(added, removed)` line counts, and print the changed lines too:\n\n```\n- VAT = 0.2\n+ VAT = 0.25\n+ FEE = 3\n(2, 1)\n```",
             requirements=["Lines starting with '+ ' were added and '- ' removed."], constraints=MOD, starter='import difflib\n\nOLD = "import math\\nVAT = 0.2\\nprint(1)"\nNEW = "import math\\nVAT = 0.25\\nFEE = 3\\nprint(1)"\n',
             solution=S('''
                 import difflib

                 OLD = "import math\\nVAT = 0.2\\nprint(1)"
                 NEW = "import math\\nVAT = 0.25\\nFEE = 3\\nprint(1)"


                 def changes(old, new):
                     lines = difflib.ndiff(old.splitlines(), new.splitlines())
                     return [line for line in lines if line.startswith(("+ ", "- "))]


                 def diff_stat(old, new):
                     lines = changes(old, new)
                     added = sum(line.startswith("+ ") for line in lines)
                     return added, len(lines) - added


                 for line in changes(OLD, NEW):
                     print(line)
                 print(diff_stat(OLD, NEW))
             '''), out="- VAT = 0.2\n+ VAT = 0.25\n+ FEE = 3\n(2, 1)",
             tests=[T("more", "[diff_stat('a', 'a'), diff_stat('', 'x\\ny'), diff_stat('a\\nb', 'b')]", [[0, 0], [2, 0], [0, 1]], hidden=True)],
             hints=["ndiff also gives '? ' hint lines: skip them.", "startswith accepts a tuple."]),
        task("intermediate", "Write the changelog", "Many teams start messages with a type: `feat: ...`, `fix: ...`. Write `changelog(messages)` returning lines grouped under `Features` and `Fixes` (skip empty groups and other types):\n\n```\nFeatures\n- dark mode\n- search\nFixes\n- crash on empty basket\n```",
             requirements=["Keep the order within each group."], constraints=MOD, starter='MESSAGES = ["feat: dark mode", "fix: crash on empty basket", "docs: update README", "feat: search"]\n',
             solution=S('''
                 MESSAGES = ["feat: dark mode", "fix: crash on empty basket", "docs: update README", "feat: search"]
                 TITLES = {"feat": "Features", "fix": "Fixes"}


                 def changelog(messages):
                     lines = []
                     for kind, title in TITLES.items():
                         prefix = kind + ": "
                         items = [m.removeprefix(prefix) for m in messages if m.startswith(prefix)]
                         if items:
                             lines.append(title)
                             lines += [f"- {item}" for item in items]
                     return lines


                 print("\\n".join(changelog(MESSAGES)))
             '''), out="Features\n- dark mode\n- search\nFixes\n- crash on empty basket",
             tests=[T("skip empty", "[changelog(['fix: a: b']), changelog(['docs: x'])]", [["Fixes", "- a: b"], []], hidden=True)],
             hints=["Loop over the two types, not the messages.", "removeprefix keeps any other ': ' in the message."]),
        task("advanced", "Branches and fast-forward merges", "Write `Repo` with `commit()`, `branch(name)` (create and switch), `switch(name)` and `merge(name)`. A merge returns `already up to date` (the other branch is in our history), `fast-forward` (our commit is in theirs: move our branch) or `needs a merge commit`:\n\n```\nfast-forward\nalready up to date\nneeds a merge commit\n{'main': 'c3', 'search': 'c2'}\n```",
             requirements=["Start on branch main with commit c1."], constraints=MOD, starter="",
             solution=S('''
                 class Repo:
                     def __init__(self):
                         self.parents = {"c1": None}
                         self.branches = {"main": "c1"}
                         self.current = "main"

                     def commit(self):
                         new = f"c{len(self.parents) + 1}"
                         self.parents[new] = self.branches[self.current]
                         self.branches[self.current] = new
                         return new

                     def branch(self, name):
                         self.branches[name] = self.branches[self.current]
                         self.current = name

                     def switch(self, name):
                         self.current = name

                     def history(self, commit):
                         found = []
                         while commit:
                             found.append(commit)
                             commit = self.parents[commit]
                         return found

                     def merge(self, name):
                         ours = self.branches[self.current]
                         theirs = self.branches[name]
                         if theirs in self.history(ours):
                             return "already up to date"
                         if ours in self.history(theirs):
                             self.branches[self.current] = theirs
                             return "fast-forward"
                         return "needs a merge commit"


                 repo = Repo()
                 repo.branch("search")
                 repo.commit()
                 repo.switch("main")
                 print(repo.merge("search"))
                 print(repo.merge("search"))
                 repo.commit()
                 branches = dict(repo.branches)
                 repo.switch("search")
                 repo.commit()
                 print(repo.merge("main"))
                 print(branches)
             '''), out="fast-forward\nalready up to date\nneeds a merge commit\n{'main': 'c3', 'search': 'c2'}",
             tests=[T("diverged", "(lambda r: (r.branch('x'), r.commit(), r.switch('main'), r.commit(), r.merge('x'), r.branches)[4:])(Repo())", ["needs a merge commit", {"main": "c3", "x": "c2"}], hidden=True),
                    T("behind", "(lambda r: (r.branch('x'), r.switch('main'), r.commit(), r.merge('x'))[3])(Repo())", "already up to date", hidden=True)],
             hints=["history(commit) follows the parents back to the start.", "Check 'theirs in our history' before the fast-forward."]),
        task("advanced", "Find the merge base", "To merge two branches Git finds their **merge base**: the newest commit both histories share. Commits here can have several parents. Write `merge_base(parents, a, b)` returning the shared ancestor closest to `a` (breadth-first search):\n\n```\nc2\nc4\nNone\n```",
             requirements=["A commit counts as its own ancestor."], constraints=MOD,
             starter='from collections import deque\n\nPARENTS = {"c1": [], "c2": ["c1"], "c3": ["c2"], "c4": ["c2"], "c5": ["c3", "c4"], "c6": ["c4"], "x1": []}\n',
             solution=S('''
                 from collections import deque

                 PARENTS = {"c1": [], "c2": ["c1"], "c3": ["c2"], "c4": ["c2"], "c5": ["c3", "c4"], "c6": ["c4"], "x1": []}


                 def ancestors(parents, start):
                     """Return start and its ancestors, nearest first."""
                     order = [start]
                     queue = deque([start])
                     while queue:
                         for parent in parents[queue.popleft()]:
                             if parent not in order:
                                 order.append(parent)
                                 queue.append(parent)
                     return order


                 def merge_base(parents, a, b):
                     shared = set(ancestors(parents, b))
                     for commit in ancestors(parents, a):
                         if commit in shared:
                             return commit
                     return None


                 print(merge_base(PARENTS, "c3", "c4"))
                 print(merge_base(PARENTS, "c5", "c6"))
                 print(merge_base(PARENTS, "c5", "x1"))
             '''), out="c2\nc4\nNone",
             tests=[T("same line", "[merge_base(PARENTS, 'c4', 'c1'), merge_base(PARENTS, 'c2', 'c5'), merge_base(PARENTS, 'c3', 'c3')]", ["c1", "c2", "c3"], hidden=True)],
             hints=["Collect all of b's ancestors in a set.", "Walk a's ancestors nearest first and return the first shared one."]),
        task("advanced", "A three-way merge", "Write `merge(base, ours, theirs)` for `{file: text}` dicts. If only one side changed a file, take that side (a missing file means deleted); if both made the same change, take it; otherwise it's a conflict. Return `(merged, conflicts)` with conflicts sorted; leave conflicted files out of merged:\n\n```\n{'a.py': 'new a', 'c.py': 'c', 'd.py': 'added'}\n['e.py']\n```",
             requirements=["Compare each side with the base."], constraints=MOD,
             starter='BASE = {"a.py": "a", "b.py": "b", "c.py": "c", "e.py": "e"}\nOURS = {"a.py": "new a", "b.py": "b", "c.py": "c", "e.py": "e1"}\nTHEIRS = {"a.py": "a", "c.py": "c", "d.py": "added", "e.py": "e2"}\n',
             solution=S('''
                 BASE = {"a.py": "a", "b.py": "b", "c.py": "c", "e.py": "e"}
                 OURS = {"a.py": "new a", "b.py": "b", "c.py": "c", "e.py": "e1"}
                 THEIRS = {"a.py": "a", "c.py": "c", "d.py": "added", "e.py": "e2"}


                 def merge(base, ours, theirs):
                     merged = {}
                     conflicts = []
                     for name in sorted(base.keys() | ours.keys() | theirs.keys()):
                         old, mine, other = base.get(name), ours.get(name), theirs.get(name)
                         if mine == other or other == old:
                             result = mine
                         elif mine == old:
                             result = other
                         else:
                             conflicts.append(name)
                             continue
                         if result is not None:
                             merged[name] = result
                     return merged, conflicts


                 merged, conflicts = merge(BASE, OURS, THEIRS)
                 print(merged)
                 print(conflicts)
             '''), out="{'a.py': 'new a', 'c.py': 'c', 'd.py': 'added'}\n['e.py']",
             tests=[T("same change", "merge({'a': '1'}, {'a': '2'}, {'a': '2'})", [{"a": "2"}, []], hidden=True), T("delete against edit", "merge({'a': '1'}, {}, {'a': '2'})", [{}, ["a"]], hidden=True), T("both add", "merge({}, {'n': 'x'}, {'n': 'y'})", [{}, ["n"]], hidden=True)],
             hints=["dict.get(name) gives None for a deleted or missing file.", "If theirs equals the base, only we changed it."]),
        task("debugging", "Fix: conflict markers left behind", "Someone committed this file with a merge conflict still in it, so Python can't even read it. Resolve it: keep the **new** VAT rate (0.25) and **both** functions, and delete the markers:\n\n```\n125.0\n90.0\n```",
             requirements=["No marker lines left."], constraints=MOD,
             starter='<<<<<<< HEAD\nVAT = 0.2\n=======\nVAT = 0.25\n>>>>>>> new-rate\n\n\n<<<<<<< HEAD\ndef with_vat(price):\n    return price * (1 + VAT)\n=======\ndef member_price(price):\n    return price * 0.9\n>>>>>>> members\n\n\nprint(with_vat(100))\nprint(member_price(100))\n',
             solution='VAT = 0.25\n\n\ndef with_vat(price):\n    return price * (1 + VAT)\n\n\ndef member_price(price):\n    return price * 0.9\n\n\nprint(with_vat(100))\nprint(member_price(100))',
             out="125.0\n90.0", tests=[T("the rate", "VAT", 0.25, hidden=True), T("no markers", "'<<<<' not in _SOURCE and '>>>>' not in _SOURCE and '====' not in _SOURCE", True, hidden=True)],
             hints=["The part above ======= is one branch, below is the other.", "In the second conflict both functions are needed."]),
        task("debugging", "Fix: ignoring too much", "This check uses `in`, so the pattern `log` also ignores `login.py`. Fix `is_ignored` to compare the **file name** with the pattern using `fnmatch`:\n\n```\n['login.py', 'src/catalogue.py']\n```",
             requirements=["Change the patterns to real ones: *.log and .env."], constraints=MOD,
             starter='from fnmatch import fnmatch\n\nPATTERNS = ["log", ".env"]\nFILES = ["login.py", "app.log", "src/catalogue.py", ".env", "logs/old.log"]\n\n\ndef is_ignored(path):\n    return any(pattern in path for pattern in PATTERNS)\n\n\nprint([path for path in FILES if not is_ignored(path)])\n',
             solution='from fnmatch import fnmatch\n\nPATTERNS = ["*.log", ".env"]\nFILES = ["login.py", "app.log", "src/catalogue.py", ".env", "logs/old.log"]\n\n\ndef is_ignored(path):\n    name = path.split("/")[-1]\n    return any(fnmatch(name, pattern) for pattern in PATTERNS)\n\n\nprint([path for path in FILES if not is_ignored(path)])',
             out="['login.py', 'src/catalogue.py']", tests=[T("more", "[is_ignored('dialogs.py'), is_ignored('a/b.log'), is_ignored('my.environment')]", [False, True, False], hidden=True)],
             hints=["'log' in 'catalogue.py' is True.", "fnmatch(name, '*.log') only matches names ending in .log."]),
        task("real-world", "A mini Git", "Write a simulator that reads commands until `quit`: `edit FILE`, `add FILE`, `status`, `commit MESSAGE` and `log`. IDs are `c1`, `c2`, ...; errors are shown as below:\n\n```\n$ edit app.py\n$ status\nchanged: app.py\n$ commit Too early\nnothing staged\n$ add app.py\n$ status\nstaged: app.py\n$ commit First version\nc1 First version (1 file)\n$ status\nclean\n$ log\nc1 First version\n$ quit\n```",
             requirements=["status lists staged files, then changed ones (each sorted, comma-separated), or clean.", "add of an unchanged file prints `no changes in FILE`; anything else prints `unknown command`.", "Use `1 file` but `2 files`; log is newest first."],
             constraints=MOD + INP, stdin="edit app.py\nstatus\ncommit Too early\nadd app.py\nstatus\ncommit First version\nstatus\nlog\nquit\n", starter="",
             solution=S('''
                 changed = set()
                 staged = set()
                 commits = []


                 def status_lines():
                     lines = []
                     if staged:
                         lines.append("staged: " + ", ".join(sorted(staged)))
                     if changed:
                         lines.append("changed: " + ", ".join(sorted(changed)))
                     return lines or ["clean"]


                 def commit(message):
                     if not staged:
                         return "nothing staged"
                     count = len(staged)
                     staged.clear()
                     commits.append(f"c{len(commits) + 1} {message}")
                     return f"{commits[-1]} ({count} file{'' if count == 1 else 's'})"


                 while True:
                     command, _, rest = input("$ ").strip().partition(" ")
                     if command == "quit":
                         break
                     if command == "edit" and rest:
                         changed.add(rest)
                     elif command == "add" and rest:
                         if rest in changed:
                             changed.remove(rest)
                             staged.add(rest)
                         else:
                             print(f"no changes in {rest}")
                     elif command == "status":
                         print("\\n".join(status_lines()))
                     elif command == "commit" and rest:
                         print(commit(rest))
                     elif command == "log":
                         for line in reversed(commits):
                             print(line)
                     else:
                         print("unknown command")
             '''), out="$ edit app.py\n$ status\nchanged: app.py\n$ commit Too early\nnothing staged\n$ add app.py\n$ status\nstaged: app.py\n$ commit First version\nc1 First version (1 file)\n$ status\nclean\n$ log\nc1 First version\n$ quit", sample_lines=3,
             tests=[T("two files", "run_program('edit b\\nedit a\\nadd b\\nstatus\\nadd a\\ncommit Both\\nadd a\\nedit c\\nadd c\\ncommit Next one\\nlog\\npush\\nquit\\n').split(chr(10))",
                      ["$ edit b", "$ edit a", "$ add b", "$ status", "staged: b", "changed: a", "$ add a", "$ commit Both", "c1 Both (2 files)", "$ add a", "no changes in a", "$ edit c", "$ add c", "$ commit Next one", "c2 Next one (1 file)", "$ log", "c2 Next one", "c1 Both", "$ push", "unknown command", "$ quit"], hidden=True)],
             hints=["partition(' ') splits a line into the command and the rest.", "Use one set for changed files and one for staged files."]),
    ],
    challenge=challenge("Intermediate", "Who did what?",
        "`git shortlog -s` counts commits per author. From lines `ID|AUTHOR|MESSAGE`, print each author's number of commits (most first, ties by name) and their latest message (the log is newest first):\n\n```\n2 Ana: Fix rounding\n2 Bo: Add search\n1 Cy: First version\n```",
        requirements=["Split each line at most twice: messages may contain |."], constraints=MOD, starter='LOG = ["f6|Bo|Add search", "e5|Ana|Fix rounding", "d4|Ana|Add a|b option", "c3|Bo|Add basket", "a1|Cy|First version"]\n',
        solution=S('''
            LOG = ["f6|Bo|Add search", "e5|Ana|Fix rounding", "d4|Ana|Add a|b option", "c3|Bo|Add basket", "a1|Cy|First version"]


            def shortlog(lines):
                counts = {}
                latest = {}
                for line in lines:
                    _, author, message = line.split("|", 2)
                    counts[author] = counts.get(author, 0) + 1
                    latest.setdefault(author, message)
                order = sorted(counts, key=lambda name: (-counts[name], name))
                return [f"{counts[name]} {name}: {latest[name]}" for name in order]


            print("\\n".join(shortlog(LOG)))
        '''), out="2 Ana: Fix rounding\n2 Bo: Add search\n1 Cy: First version",
        tests=[T("pipes", "shortlog(['1|Di|Use a|b', '2|Al|x', '3|Al|y'])", ["2 Al: x", "1 Di: Use a|b"], hidden=True)],
        hints=["split('|', 2) gives exactly three parts.", "setdefault keeps the first (newest) message."]),
)

L8 = lesson(
    title="Project structure",
    minutes=45,
    objectives=[
        "Explain why larger programs are split into files and folders.",
        "Lay out a project with source, tests and documentation.",
        "Create packages and import between modules.",
        "Give a project a clear entry point.",
        "Keep configuration and data separate from code.",
    ],
    intro=P("""
        A 50-line script can live in one file. A 5,000-line application can't: nobody could find anything. Professional Python projects follow a **common layout**, so anyone who opens one knows where the code, the tests and the instructions are.

        You made modules and packages in Module 12. Now you'll put them together into a complete project.
    """),
    definition=P("""
        A project's **structure** is how its files and folders are organised. A typical layout:

        ```
        shop/                    the project folder (a Git repository)
        ├── README.md            what it is and how to run it
        ├── pyproject.toml       name, version, dependencies
        ├── .gitignore
        ├── src/
        │   └── shop/            the package
        │       ├── __init__.py
        │       ├── __main__.py  entry point: python -m shop
        │       ├── basket.py
        │       └── prices.py
        └── tests/
            └── test_prices.py
        ```
    """),
    why=P("""
        - **Finding things**: each file has one clear subject.
        - **Teamwork**: people can work on different files without conflicts.
        - **Testing and reuse**: small modules can be imported and tested on their own.
        - **Tools**: pytest, pip and editors expect the usual layout.
    """),
    how=P("""
        1. Make a project folder with a README, a `.gitignore` and a `pyproject.toml`.
        2. Put the code in a package, one subject per module.
        3. Put tests in `tests/`, one `test_*.py` file per module.
        4. Start the program from a `main()` function in one obvious place.
        5. Read settings from configuration, not from numbers scattered in the code.
    """),
    syntax=dict(
        code=D('''
            # src/shop/__main__.py
            import sys

            from shop.basket import Basket
            from shop.prices import load_prices

            def main(argv=None):
                args = sys.argv[1:] if argv is None else argv
                basket = Basket(load_prices(args[0]))
                print(basket.total())
                return 0

            if __name__ == "__main__":
                sys.exit(main())
        '''),
        notes=[
            "The file python -m shop runs.",
            "For the arguments and the exit code.",
            "Absolute imports: package.module...",
            "...say exactly where each name comes from.",
            "One main function starts everything.",
            "Tests can pass their own arguments.",
            "The work is done by other modules.",
            "...",
            "0 means success.",
            "Only when run, not when imported.",
            "The return value becomes the exit code.",
        ],
    ),
    explanation=[
        dict(heading="Why structure matters", body=P("""
            Split a file when it covers **more than one subject**, not when it reaches some number of lines. Good signs:

            - you can describe each module in one sentence without "and";
            - related things change together, in the same file;
            - modules at the bottom (like `prices.py`) don't import the ones above them (like the menu).

            Avoid a giant `utils.py`: it becomes a drawer for everything. Don't over-organise either: a small script is fine as a single file, and you can split it later.
        """)),
        dict(heading="A standard layout", body=P("""
            | Path | Holds |
            |---|---|
            | `README.md` | what the project does, how to install and run it |
            | `pyproject.toml` | name, version, dependencies, tool settings |
            | `src/package/` | the code |
            | `tests/` | the tests, mirroring the code's modules |
            | `docs/` | longer documentation |
            | `.gitignore` | what Git should skip |

            The `src/` folder is optional; many projects put the package directly in the project folder. With `src/`, tests use the **installed** package (`pip install -e .`), which catches packaging mistakes.
        """)),
        dict(heading="Packages and imports", body=P("""
            A folder with an `__init__.py` is a package. The dots in an import follow the folders:

            ```
            from shop.prices import with_vat     # absolute (preferred)
            from .prices import with_vat         # relative: same package
            ```

            `__init__.py` can offer the package's main names, so users can write `from shop import Basket`:

            ```
            # shop/__init__.py
            from shop.basket import Basket
            ```

            If two modules import each other you get a **circular import**. Move what they share into a third module that both import.
        """)),
        dict(heading="Entry points", body=P("""
            Every program needs one obvious place to start:

            - `if __name__ == "__main__":` for a single file;
            - `__main__.py` so that `python -m shop` works for a package;
            - a command defined in `pyproject.toml`, so users just type `shop`:

            ```
            [project.scripts]
            shop = "shop.__main__:main"
            ```

            Put the work in `main()`, let it take its arguments, and return an **exit code**: 0 for success, anything else for failure. Then tests can call `main(["--help"])` directly.
        """)),
        dict(heading="Configuration and data files", body=P("""
            Settings that change between computers (database address, debug mode, keys) don't belong in the code. A common order, where later ones win:

            1. **defaults** in the code;
            2. a **configuration file** (TOML or JSON);
            3. **environment variables**, which are also the usual place for secrets.

            Find data files relative to the module, not the folder the user happens to be in:

            ```
            DATA = Path(__file__).parent / "data"
            prices = DATA / "prices.csv"
            ```
        """)),
    ],
    examples=[
        example("Creating a project layout", '''
            from pathlib import Path

            files = ["README.md", "pyproject.toml", "src/shop/__init__.py", "src/shop/prices.py", "tests/test_prices.py"]
            root = Path("shop_project")
            for name in files:
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.touch()

            for path in sorted(root.rglob("*")):
                depth = len(path.relative_to(root).parts) - 1
                print("  " * depth + path.name + ("/" if path.is_dir() else ""))
        ''', "README.md\npyproject.toml\nsrc/\n  shop/\n    __init__.py\n    prices.py\ntests/\n  test_prices.py", [
            "For paths and folders.",
            "The files of a small project.",
            "The project folder.",
            "Each file...",
            "...gets its full path...",
            "...its folders...",
            "...and is created empty.",
            "Everything inside the project...",
            "...how deep it is...",
            "...printed as a tree.",
        ]),
        example("A package with two modules", '''
            import sys
            from pathlib import Path

            package = Path("corner_shop")
            package.mkdir(exist_ok=True)
            (package / "prices.py").write_text("VAT = 0.2\\ndef with_vat(price):\\n    return price * (1 + VAT)\\n")
            (package / "basket.py").write_text("from corner_shop.prices import with_vat\\ndef total(prices):\\n    return sum(with_vat(p) for p in prices)\\n")
            (package / "__init__.py").write_text("from corner_shop.basket import total\\n")
            sys.path.insert(0, ".")

            import corner_shop
            from corner_shop.prices import VAT
            print(corner_shop.total([10, 20]), VAT)
        ''', "36.0 0.2", [
            "To let Python find the package here.",
            "To write the files.",
            "The package folder.",
            "...",
            "One module about prices.",
            "One about baskets, which imports the first.",
            "__init__.py offers the main function to users.",
            "Look for packages in this folder.",
            "Import the package...",
            "...or a name from one module.",
            "total comes straight from the package.",
        ]),
        example("python -m with __main__.py", '''
            import runpy
            import sys
            from pathlib import Path

            package = Path("greeter_app")
            package.mkdir(exist_ok=True)
            (package / "__init__.py").write_text("")
            (package / "words.py").write_text("def hello(name):\\n    return f'Hello, {name}!'\\n")
            (package / "__main__.py").write_text("from greeter_app.words import hello\\nprint(hello('Ana'))\\n")
            sys.path.insert(0, ".")
            runpy.run_module("greeter_app", run_name="__main__")
        ''', "Hello, Ana!", [
            "Runs a module, as python -m does.",
            "...",
            "...",
            "The package folder.",
            "...",
            "An empty __init__.py makes it a package.",
            "The module that does the work.",
            "The entry point only connects things.",
            "Find it in this folder.",
            "The same as typing: python -m greeter_app",
        ]),
        example("A main function you can test", '''
            def main(argv):
                if len(argv) != 2:
                    print("usage: add A B")
                    return 2
                try:
                    a, b = int(argv[0]), int(argv[1])
                except ValueError:
                    print("A and B must be whole numbers")
                    return 1
                print(a + b)
                return 0

            for argv in [["2", "3"], ["2"], ["2", "x"]]:
                print("exit code", main(argv))
        ''', "5\nexit code 0\nusage: add A B\nexit code 2\nA and B must be whole numbers\nexit code 1", [
            "The arguments come in as a list.",
            "Wrong number of arguments?",
            "Show how to use it...",
            "...and return 2, the usual code for this.",
            "Read the numbers...",
            "...",
            "...or explain...",
            "...what was wrong.",
            "Any code but 0 means failure.",
            "The result.",
            "Success.",
            "Call main directly, as a test would.",
            "No terminal needed.",
        ]),
        example("Defaults, file, environment", '''
            import os
            import tomllib

            defaults = {"port": 8000, "debug": False, "name": "shop"}
            config_file = """
            port = 9000
            name = "corner shop"
            """
            os.environ["SHOP_PORT"] = "9999"

            settings = defaults | tomllib.loads(config_file)
            if "SHOP_PORT" in os.environ:
                settings["port"] = int(os.environ["SHOP_PORT"])
            print(settings)
        ''', "{'port': 9999, 'debug': False, 'name': 'corner shop'}", [
            "For environment variables.",
            "Reads TOML (Python 3.11+).",
            "1. Defaults for every setting.",
            "2. The text of a configuration file...",
            "...changes the port...",
            "...and the name.",
            "...",
            "3. Normally set outside the program.",
            "The file's values replace the defaults.",
            "The environment wins...",
            "...but is always text, so convert it.",
            "debug from the defaults, name from the file, port from the environment.",
        ]),
    ],
    applications=[
        dict(title="Web applications", body="Django and FastAPI projects split routes, models and settings into modules."),
        dict(title="Libraries", body="Packages on PyPI follow this layout so pip can install them."),
        dict(title="Command-line tools", body="An entry point in pyproject.toml gives users a real command."),
        dict(title="Data projects", body="Separate folders for data, notebooks, code and reports."),
    ],
    comparison=dict(
        title="Script, module, package, project",
        intro="How a program grows.",
        columns=["Stage", "Looks like", "Good for"],
        rows=[
            ["Script", "one .py file you run", "small one-off jobs"],
            ["Module", "a .py file you import", "reusing functions"],
            ["Package", "a folder of modules with __init__.py", "a larger subject"],
            ["Project", "package + tests + README + pyproject.toml", "anything you share or maintain"],
        ],
    ),
    mistakes=[
        mistake("Code that runs on import", '''
            # prices.py
            print("Testing...", with_vat(10))
        ''', '''
            # prices.py
            if __name__ == "__main__":
                print("Testing...", with_vat(10))
        ''', "Importing a module should only define things."),
        mistake("Circular imports", '''
            # basket.py:  from shop.prices import with_vat
            # prices.py:  from shop.basket import Basket
        ''', '''
            # models.py holds what both need; basket and prices import it
        ''', "Move the shared part into a third module."),
        mistake("Paths that depend on where you run it", '''
            open("data/prices.csv")
        ''', '''
            open(Path(__file__).parent / "data" / "prices.csv")
        ''', "The current folder changes; the module's folder doesn't."),
        mistake("Settings and secrets in the code", '''
            API_KEY = "sk-12345"
        ''', '''
            API_KEY = os.environ["SHOP_API_KEY"]
        ''', "Secrets belong in the environment, never in Git."),
    ],
    best=[
        "Follow the standard layout: package, tests, README, pyproject.toml.",
        "Give each module one subject you can state in a sentence.",
        "Prefer absolute imports, and keep low-level modules free of high-level ones.",
        "Start programs from a main() that takes arguments and returns an exit code.",
        "Read settings from files or the environment, with defaults in the code.",
    ],
    summary=[
        "A common structure makes projects easy to understand and test.",
        "Code goes in a package, tests in tests/, instructions in README.md.",
        "Dotted imports follow the folders; __init__.py makes a package.",
        "__main__.py lets python -m run a package; main() returns an exit code.",
        "Settings come from defaults, then a file, then the environment.",
    ],
    quiz=[
        output('''
            defaults = {"port": 8000, "debug": False}
            from_file = {"debug": True}
            settings = defaults | from_file
            print(settings["port"], settings["debug"])
        ''', ["8000 True", "8000 False", "None True"], 0, "The file's value replaces the default; the rest stay.",
            whys={1: "The right-hand dict wins.", 2: "port keeps its default."}, topic="Configuration and data files"),
        output('''
            from pathlib import Path
            module = Path("src/shop/prices.py")
            print(module.stem, module.parent.name)
            print(module.parent / "data" / "prices.csv")
        ''', ["prices shop\nsrc/shop/data/prices.csv", "prices.py shop\nsrc/data/prices.csv", "prices src\nshop/data/prices.csv"], 0, "stem drops .py; the data folder is next to the module.",
            whys={1: "stem has no extension.", 2: "The parent folder is shop."}, topic="Configuration and data files"),
        choice("Where do tests normally go?", ["In a tests/ folder, in files named test_*.py", "In README.md", "In __init__.py", "In the .git folder"], 0,
               "pytest looks for test_*.py files.", whys={1: "That's documentation.", 2: "That sets up the package.", 3: "Never edit .git yourself."}, topic="A standard layout"),
        choice("Which file does `python -m shop` run?", ["shop/__main__.py", "shop/__init__.py only", "shop/main.txt", "README.md"], 0,
               "__main__.py is a package's entry point.", whys={1: "That's imported first, but isn't the entry point.", 2: "It must be Python.", 3: "That's documentation."}, topic="Entry points"),
        choice("`orders.py` and `customers.py` import each other and crash. What's the best fix?", ["Move what they share into a third module", "Merge the whole project into one file", "Import inside a try/except: pass", "Rename the files"], 0,
               "Then both import the shared module, with no circle.", whys={1: "You'd lose the structure.", 2: "That hides the problem.", 3: "The circle would remain."}, topic="Packages and imports"),
        choice("When should you split a module in two?", ["When it covers more than one subject", "At exactly 100 lines", "Never", "When it has a class"], 0,
               "Split by subject, not by length.", whys={1: "No fixed number is right.", 2: "Big files get hard to work with.", 3: "Classes and functions can share a module."}, topic="Why structure matters"),
        error('''
            import sys
            from pathlib import Path
            print(Path("src").name)
            from shop_that_does_not_exist import Basket
        ''', 3, "Python can't find a module or package with that name.", raises="ModuleNotFoundError", topic="Packages and imports"),
        blanks("Complete the entry point so it prints `done 0`.", '''
            def main(argv):
                print("done", end=" ")
                ___ 0

            if __name__ == "___":
                print(main([]))
        ''', ["return", "__main__", "print", "main"], ["return", "__main__"], "main returns an exit code; the check is for __main__.", expect="done 0", topic="Entry points"),
        match([["README.md", "What the project is and how to run it"], ["pyproject.toml", "Name, version and dependencies"], ["__init__.py", "Makes a folder a package"], ["tests/", "Code that checks the code"]],
              prompt="Match each part of a project to its job.", topic="A standard layout"),
        arrange("Arrange the lines so the program prints `Hi Ana` and the function can also be imported without printing.", ["def greet(name):", "    return f\"Hi {name}\"", "def main():", "    print(greet(\"Ana\"))", "if __name__ == \"__main__\":", "    main()"],
                "Functions first, then main, then the guarded call.", expect="Hi Ana", topic="Entry points"),
        write("Turn the path `src/shop/tools/dates.py` into its import name: drop `src` and `.py` and join with dots:\n\n```\nshop.tools.dates\n```", "shop.tools.dates", '''
            from pathlib import Path

            path = Path("src/shop/tools/dates.py")
            print(".".join(path.with_suffix("").parts[1:]))
        ''', "path.with_suffix('').parts is a tuple of the pieces.", starter='from pathlib import Path\n\npath = Path("src/shop/tools/dates.py")\n', topic="Packages and imports"),
    ],
    tasks=[
        task("easy", "From path to module name", "Write `module_name(path)` that gives the import name of a file under `src/`; an `__init__.py` gives its package's name:\n\n```\nshop.basket\nshop.tools.dates\nshop\n```",
             requirements=["Use pathlib."], constraints=MOD, starter="from pathlib import Path\n",
             solution=S('''
                 from pathlib import Path


                 def module_name(path):
                     parts = list(Path(path).with_suffix("").parts[1:])
                     if parts[-1] == "__init__":
                         parts.pop()
                     return ".".join(parts)


                 for path in ["src/shop/basket.py", "src/shop/tools/dates.py", "src/shop/__init__.py"]:
                     print(module_name(path))
             '''), out="shop.basket\nshop.tools.dates\nshop",
             tests=[T("nested package", "module_name('src/a/b/__init__.py')", "a.b", hidden=True)],
             hints=["parts[1:] drops src.", "Remove a last part of __init__."]),
        task("easy", "Where does it go?", "Write `place(filename)` giving the folder for a file in a project whose package is `shop`: `test_*.py` → `tests`, other `.py` → `src/shop`, `README.md`, `pyproject.toml` and `.gitignore` → `.` (the top), other `.md` → `docs`, anything else → `src/shop/data`:\n\n```\ntests/test_prices.py\nsrc/shop/prices.py\n./README.md\ndocs/guide.md\nsrc/shop/data/prices.csv\n```",
             requirements=["Return only the folder."], constraints=MOD, starter="",
             solution=S('''
                 TOP = {"README.md", "pyproject.toml", ".gitignore"}


                 def place(filename):
                     if filename in TOP:
                         return "."
                     if filename.endswith(".py"):
                         return "tests" if filename.startswith("test_") else "src/shop"
                     if filename.endswith(".md"):
                         return "docs"
                     return "src/shop/data"


                 for name in ["test_prices.py", "prices.py", "README.md", "guide.md", "prices.csv"]:
                     print(f"{place(name)}/{name}")
             '''), out="tests/test_prices.py\nsrc/shop/prices.py\n./README.md\ndocs/guide.md\nsrc/shop/data/prices.csv",
             tests=[T("more", "[place('.gitignore'), place('latest_prices.py'), place('test_data.csv')]", [".", "src/shop", "src/shop/data"], hidden=True)],
             hints=["Check the special top-level files first.", "Only .py files starting with test_ are tests."]),
        task("easy", "Create a project", "Write `create_project(name)` that makes a folder `name` holding `README.md` (with the text `# NAME`), `src/NAME/__init__.py` (empty) and `tests/test_NAME.py` (empty). Print the files it contains, sorted:\n\n```\nREADME.md\nsrc/diary/__init__.py\ntests/test_diary.py\n# diary\n```",
             requirements=["Create missing folders with mkdir(parents=True, exist_ok=True)."], constraints=MOD, starter="from pathlib import Path\n",
             solution=S('''
                 from pathlib import Path


                 def create_project(name):
                     root = Path(name)
                     files = {
                         "README.md": f"# {name}",
                         f"src/{name}/__init__.py": "",
                         f"tests/test_{name}.py": "",
                     }
                     for path, text in files.items():
                         full = root / path
                         full.parent.mkdir(parents=True, exist_ok=True)
                         full.write_text(text, encoding="utf-8")
                     return root


                 root = create_project("diary")
                 for path in sorted(root.rglob("*")):
                     if path.is_file():
                         print(path.relative_to(root))
                 print((root / "README.md").read_text(encoding="utf-8"))
             '''), out="README.md\nsrc/diary/__init__.py\ntests/test_diary.py\n# diary",
             tests=[T("another", "(create_project('zed'), _file('zed/README.md'), _file('zed/src/zed/__init__.py'), _file('zed/tests/test_zed.py'))[1:]", ["# zed", "", ""], hidden=True)],
             hints=["A dictionary of path → text keeps it short.", "full.parent.mkdir(parents=True, exist_ok=True) before writing."]),
        task("easy", "A main with exit codes", "Write `main(argv)` for a `double` command: with one whole number it prints the double and returns 0; with the wrong number of arguments it prints `usage: double NUMBER` and returns 2; with something else it prints `not a number: X` and returns 1:\n\n```\n42\n0\nusage: double NUMBER\n2\nnot a number: x\n1\n```",
             requirements=["Return the exit code; don't call sys.exit."], constraints=MOD, starter="",
             solution=S('''
                 def main(argv):
                     if len(argv) != 1:
                         print("usage: double NUMBER")
                         return 2
                     try:
                         number = int(argv[0])
                     except ValueError:
                         print(f"not a number: {argv[0]}")
                         return 1
                     print(number * 2)
                     return 0


                 if __name__ == "__main__":
                     for arguments in [["21"], [], ["x"]]:
                         print(main(arguments))
             '''), out="42\n0\nusage: double NUMBER\n2\nnot a number: x\n1",
             tests=[T("codes", "(lambda codes: codes)([main(a) for a in (['-3'], ['1', '2'], ['2.5'])])", [0, 2, 1], hidden=True), T("output", "output_of(main, ['-3'])", "-6", hidden=True), T("guard", "'__main__' in _SOURCE", True, hidden=True)],
             hints=["Check len(argv) first.", "Catch ValueError around int()."]),
        task("easy", "Defaults and overrides", "Write `load_settings(overrides)` that returns DEFAULTS updated with the overrides, without changing DEFAULTS, and raises `KeyError` for a setting that isn't in DEFAULTS:\n\n```\n{'port': 9000, 'debug': False}\n{'port': 8000, 'debug': False}\n'unknown setting: colour'\n```",
             requirements=["raise KeyError(f'unknown setting: {name}')"], constraints=MOD, starter='DEFAULTS = {"port": 8000, "debug": False}\n',
             solution=S('''
                 DEFAULTS = {"port": 8000, "debug": False}


                 def load_settings(overrides):
                     for name in overrides:
                         if name not in DEFAULTS:
                             raise KeyError(f"unknown setting: {name}")
                     return DEFAULTS | overrides


                 print(load_settings({"port": 9000}))
                 print(DEFAULTS)
                 try:
                     load_settings({"colour": "red"})
                 except KeyError as error:
                     print(error)
             '''), out="{'port': 9000, 'debug': False}\n{'port': 8000, 'debug': False}\n'unknown setting: colour'",
             tests=[T("copy", "(load_settings({}).update(port=1), DEFAULTS['port'])[1]", 8000, hidden=True)],
             hints=["DEFAULTS | overrides makes a new dict.", "Printing a KeyError shows its message in quotes."]),
        task("intermediate", "Build a package", "Fill in FILES to make the package `bakery`: `bakery/prices.py` with `price_of(item)` (bun 80, loaf 250, in pence), `bakery/orders.py` with `order_total(items)` that **imports** price_of, and `bakery/__init__.py` offering `order_total`:\n\n```\n410\n80\n```",
             requirements=["Three files; no function defined twice."], constraints=MOD,
             starter=WRITE + 'FILES = {\n    "bakery/__init__.py": "",\n}\n\nwrite_files(FILES)\nimport bakery\nfrom bakery.prices import price_of\n\nprint(bakery.order_total(["bun", "loaf", "bun"]))\nprint(price_of("bun"))\n',
             solution=WRITE + 'FILES = {\n    "bakery/__init__.py": "from bakery.orders import order_total\\n",\n    "bakery/prices.py": """PRICES = {"bun": 80, "loaf": 250}\n\n\ndef price_of(item):\n    return PRICES[item]\n""",\n    "bakery/orders.py": """from bakery.prices import price_of\n\n\ndef order_total(items):\n    return sum(price_of(item) for item in items)\n""",\n}\n\nwrite_files(FILES)\nimport bakery\nfrom bakery.prices import price_of\n\nprint(bakery.order_total(["bun", "loaf", "bun"]))\nprint(price_of("bun"))',
             out="410\n80", tests=[T("where it's defined", "[bakery.order_total.__module__, price_of.__module__]", ["bakery.orders", "bakery.prices"], hidden=True), T("empty order", "bakery.order_total([])", 0, hidden=True)],
             hints=["The text of each file goes in a triple-quoted string.", "In orders.py: from bakery.prices import price_of"]),
        task("intermediate", "Make it runnable", "Add `quizapp/__main__.py` to FILES so that `python -m quizapp` prints the result of `score_line(3, 4)`. `runpy` runs it the same way:\n\n```\nimported quietly\nYou scored 3/4 (75%)\n```",
             requirements=["Importing quizapp.scores must print nothing.", "__main__.py imports score_line."], constraints=MOD,
             starter=WRITE + 'FILES = {\n    "quizapp/__init__.py": "",\n    "quizapp/scores.py": """def score_line(right, total):\n    return f"You scored {right}/{total} ({right * 100 // total}%)"\n""",\n}\n\nwrite_files(FILES)\nimport runpy\n\nimport quizapp.scores\n\nprint("imported quietly")\nrunpy.run_module("quizapp", run_name="__main__")\n',
             solution=WRITE + 'FILES = {\n    "quizapp/__init__.py": "",\n    "quizapp/scores.py": """def score_line(right, total):\n    return f"You scored {right}/{total} ({right * 100 // total}%)"\n""",\n    "quizapp/__main__.py": """from quizapp.scores import score_line\n\n\ndef main():\n    print(score_line(3, 4))\n\n\nif __name__ == "__main__":\n    main()\n""",\n}\n\nwrite_files(FILES)\nimport runpy\n\nimport quizapp.scores\n\nprint("imported quietly")\nrunpy.run_module("quizapp", run_name="__main__")',
             out="imported quietly\nYou scored 3/4 (75%)", tests=[T("imports it", "'score_line' in (_file('quizapp/__main__.py') or '') and 'import' in _file('quizapp/__main__.py')", True, hidden=True)],
             hints=["The file must be called __main__.py.", "from quizapp.scores import score_line, then print the result."]),
        task("intermediate", "A command line with argparse", "Write `main(argv)` using `argparse`: a positional `name`, `--times` (int, default 1) and `--loud` (a flag that prints in capitals). Return 0:\n\n```\nHello, Ana\nHELLO, BO\nHELLO, BO\n0\n```",
             requirements=["Use argparse.ArgumentParser and parse_args(argv)."], constraints=MOD, starter="import argparse\n",
             solution=S('''
                 import argparse


                 def main(argv):
                     parser = argparse.ArgumentParser(prog="hello")
                     parser.add_argument("name")
                     parser.add_argument("--times", type=int, default=1)
                     parser.add_argument("--loud", action="store_true")
                     args = parser.parse_args(argv)
                     line = f"Hello, {args.name}"
                     if args.loud:
                         line = line.upper()
                     for _ in range(args.times):
                         print(line)
                     return 0


                 if __name__ == "__main__":
                     main(["Ana"])
                     print(main(["Bo", "--times", "2", "--loud"]))
             '''), out="Hello, Ana\nHELLO, BO\nHELLO, BO\n0",
             tests=[T("order doesn't matter", "output_of(main, ['--loud', 'cy'])", "HELLO, CY", hidden=True), T("argparse", "_calls('add_argument')", 3, hidden=True)],
             hints=["type=int converts --times for you.", "action='store_true' makes a flag."]),
        task("intermediate", "Find data next to the code", "Write `data_path(module_file, name)` that returns the path of `data/NAME` in the module's own folder, and `load_lines(module_file, name)` that reads it, returning `[]` if it doesn't exist:\n\n```\nsrc/shop/data/fruit.txt\n['apple', 'pear']\n[]\n```",
             requirements=["Use Path(module_file).parent."], constraints=MOD,
             starter='from pathlib import Path\n\nPath("src/shop/data").mkdir(parents=True, exist_ok=True)\nPath("src/shop/data/fruit.txt").write_text("apple\\npear\\n")\nMODULE = "src/shop/stock.py"  # what __file__ would be inside stock.py\n',
             solution=S('''
                 from pathlib import Path

                 Path("src/shop/data").mkdir(parents=True, exist_ok=True)
                 Path("src/shop/data/fruit.txt").write_text("apple\\npear\\n")
                 MODULE = "src/shop/stock.py"  # what __file__ would be inside stock.py


                 def data_path(module_file, name):
                     return Path(module_file).parent / "data" / name


                 def load_lines(module_file, name):
                     path = data_path(module_file, name)
                     if not path.exists():
                         return []
                     return path.read_text(encoding="utf-8").splitlines()


                 print(data_path(MODULE, "fruit.txt"))
                 print(load_lines(MODULE, "fruit.txt"))
                 print(load_lines(MODULE, "veg.txt"))
             '''), out="src/shop/data/fruit.txt\n['apple', 'pear']\n[]",
             tests=[T("another module", "str(data_path('/opt/app/main.py', 'x.csv'))", "/opt/app/data/x.csv", hidden=True)],
             hints=["Path(module_file).parent / 'data' / name", "Check path.exists() before reading."]),
        task("intermediate", "Settings from three places", "Write `load_settings(toml_text, environ)`: start with DEFAULTS, apply the TOML text, then variables named `APP_` + the setting in capitals. Environment values are text: convert them to the default's type (for bools, `1` and `true` mean True):\n\n```\n{'port': 9999, 'debug': True, 'name': 'corner shop'}\n```",
             requirements=["Use tomllib.loads."], constraints=MOD, starter='import tomllib\n\nDEFAULTS = {"port": 8000, "debug": False, "name": "shop"}\n',
             solution=S('''
                 import tomllib

                 DEFAULTS = {"port": 8000, "debug": False, "name": "shop"}


                 def convert(text, default):
                     if isinstance(default, bool):
                         return text.lower() in ("1", "true")
                     return type(default)(text)


                 def load_settings(toml_text, environ):
                     settings = DEFAULTS | tomllib.loads(toml_text)
                     for name, default in DEFAULTS.items():
                         variable = "APP_" + name.upper()
                         if variable in environ:
                             settings[name] = convert(environ[variable], default)
                     return settings


                 print(load_settings('port = 9000\\nname = "corner shop"', {"APP_PORT": "9999", "APP_DEBUG": "true", "HOME": "/home/ana"}))
             '''), out="{'port': 9999, 'debug': True, 'name': 'corner shop'}",
             tests=[T("defaults", "load_settings('', {})", {"port": 8000, "debug": False, "name": "shop"}, hidden=True), T("false", "load_settings('debug = true', {'APP_DEBUG': '0', 'APP_NAME': 'x'})", {"port": 8000, "debug": False, "name": "x"}, hidden=True)],
             hints=["bool('False') is True, so handle bools separately.", "Check bool before int: isinstance(True, int) is also True."]),
        task("advanced", "Find circular imports", "Given which modules import which, write `find_cycle(imports)` returning one circle as a list that starts and ends with the same module, or None (depth-first search, trying modules in order):\n\n```\norders -> customers -> discounts -> orders\nNone\n```",
             requirements=["Imports of modules outside the project are ignored."], constraints=MOD,
             starter='IMPORTS = {\n    "main": ["orders"],\n    "orders": ["prices", "customers", "json"],\n    "customers": ["discounts"],\n    "discounts": ["orders"],\n    "prices": [],\n}\n',
             solution=S('''
                 IMPORTS = {
                     "main": ["orders"],
                     "orders": ["prices", "customers", "json"],
                     "customers": ["discounts"],
                     "discounts": ["orders"],
                     "prices": [],
                 }


                 def find_cycle(imports):
                     finished = set()

                     def visit(module, path):
                         if module in path:
                             return path[path.index(module):] + [module]
                         if module in finished or module not in imports:
                             return None
                         for other in imports[module]:
                             cycle = visit(other, path + [module])
                             if cycle:
                                 return cycle
                         finished.add(module)
                         return None

                     for module in imports:
                         cycle = visit(module, [])
                         if cycle:
                             return cycle
                     return None


                 print(" -> ".join(find_cycle(IMPORTS)))
                 print(find_cycle({"a": ["b", "c"], "b": ["c"], "c": []}))
             '''), out="orders -> customers -> discounts -> orders\nNone",
             tests=[T("two modules", "find_cycle({'x': ['y'], 'y': ['x']})", ["x", "y", "x"], hidden=True), T("itself", "find_cycle({'a': ['a']})", ["a", "a"], hidden=True)],
             hints=["Keep the path of modules you're inside.", "Meeting a module already on the path is a circle."]),
        task("advanced", "Audit a project", "Write `audit(paths)` that returns the problems with a project's file list, in this order: `missing README.md`, `missing pyproject.toml`, then for each folder under `src/` that directly holds `.py` files but no `__init__.py`: `no __init__.py in FOLDER`, then for each module without a test (`tests/test_NAME.py`; skip `__init__` and `__main__`): `no test for NAME`. Sort within each kind:\n\n```\nmissing pyproject.toml\nno __init__.py in src/shop/tools\nno test for basket\nno test for dates\n```",
             requirements=["Use pathlib or string methods."], constraints=MOD,
             starter='PATHS = ["README.md", "src/shop/__init__.py", "src/shop/__main__.py", "src/shop/basket.py", "src/shop/prices.py", "src/shop/tools/dates.py", "tests/test_prices.py"]\n',
             solution=S('''
                 from pathlib import PurePosixPath

                 PATHS = ["README.md", "src/shop/__init__.py", "src/shop/__main__.py", "src/shop/basket.py", "src/shop/prices.py", "src/shop/tools/dates.py", "tests/test_prices.py"]


                 def audit(paths):
                     files = set(paths)
                     problems = [f"missing {name}" for name in ("README.md", "pyproject.toml") if name not in files]
                     modules = [PurePosixPath(p) for p in paths if p.startswith("src/") and p.endswith(".py")]
                     folders = sorted({str(m.parent) for m in modules if str(m.parent) != "src"})
                     problems += [f"no __init__.py in {f}" for f in folders if f"{f}/__init__.py" not in files]
                     names = sorted(m.stem for m in modules if m.stem not in ("__init__", "__main__"))
                     problems += [f"no test for {n}" for n in names if f"tests/test_{n}.py" not in files]
                     return problems


                 print("\\n".join(audit(PATHS)))
             '''), out="missing pyproject.toml\nno __init__.py in src/shop/tools\nno test for basket\nno test for dates",
             tests=[T("good project", "audit(['README.md', 'pyproject.toml', 'src/a/__init__.py', 'src/a/b.py', 'tests/test_b.py'])", [], hidden=True), T("empty", "audit([])", ["missing README.md", "missing pyproject.toml"], hidden=True)],
             hints=["PurePosixPath gives .parent and .stem without touching the disk.", "Collect the folders in a set, then sort."]),
        task("advanced", "Split a script into modules", "A long script marks its future files with lines like `# file: tax/rates.py`. Write `split_script(text)` returning `{path: code}` (each file's code stripped, ending with one newline), save the files with `write_files` and use the package:\n\n```\n['tax/__init__.py', 'tax/rates.py', 'tax/bills.py']\n120.0\n```",
             requirements=["Lines before the first marker are ignored."], constraints=MOD,
             starter=WRITE + 'SCRIPT = """# A script that grew too big\n# file: tax/__init__.py\n# file: tax/rates.py\n\nRATE = 0.2\n\n# file: tax/bills.py\nfrom tax.rates import RATE\n\n\ndef bill(amount):\n    return amount * (1 + RATE)\n"""\n',
             solution=WRITE + 'SCRIPT = """# A script that grew too big\n# file: tax/__init__.py\n# file: tax/rates.py\n\nRATE = 0.2\n\n# file: tax/bills.py\nfrom tax.rates import RATE\n\n\ndef bill(amount):\n    return amount * (1 + RATE)\n"""\nMARKER = "# file: "\n\n\ndef split_script(text):\n    files = {}\n    current = None\n    for line in text.splitlines():\n        if line.startswith(MARKER):\n            current = line.removeprefix(MARKER).strip()\n            files[current] = []\n        elif current:\n            files[current].append(line)\n    return {path: "\\n".join(lines).strip() + "\\n" for path, lines in files.items()}\n\n\nfiles = split_script(SCRIPT)\nprint(list(files))\nwrite_files(files)\nfrom tax.bills import bill\n\nprint(bill(100))',
             out="['tax/__init__.py', 'tax/rates.py', 'tax/bills.py']\n120.0",
             tests=[T("split", "split_script('x = 1\\n# file: a.py\\n\\ny = 2\\n\\n# file: b.py\\nz = 3')", {"a.py": "y = 2\n", "b.py": "z = 3\n"}, hidden=True), T("saved", "_file('tax/rates.py')", "RATE = 0.2\n", hidden=True)],
             hints=["Remember the current file while looping over the lines.", "Join the lines and strip() at the end."]),
        task("debugging", "Fix: a circular import", "`library/books.py` and `library/loans.py` import each other, so the program crashes. Move `MAX_LOANS` into a new file `library/settings.py` that both import:\n\n```\n3 True\nAna can borrow 2 more\n```",
             requirements=["books.py and loans.py must not import each other."], constraints=MOD,
             starter=WRITE + 'FILES = {\n    "library/__init__.py": "",\n    "library/books.py": """from library.loans import left\n\nMAX_LOANS = 3\n\n\ndef describe(name, borrowed):\n    return f"{name} can borrow {left(borrowed)} more"\n""",\n    "library/loans.py": """from library.books import MAX_LOANS\n\n\ndef left(borrowed):\n    return MAX_LOANS - borrowed\n""",\n}\n\nwrite_files(FILES)\nfrom library.loans import MAX_LOANS, left\nfrom library.books import describe\n\nprint(MAX_LOANS, left(1) == 2)\nprint(describe("Ana", 1))\n',
             solution=WRITE + 'FILES = {\n    "library/__init__.py": "",\n    "library/settings.py": "MAX_LOANS = 3\\n",\n    "library/books.py": """from library.settings import MAX_LOANS\n\n\ndef describe(name, borrowed):\n    return f"{name} can borrow {MAX_LOANS - borrowed} more"\n""",\n    "library/loans.py": """from library.settings import MAX_LOANS\n\n\ndef left(borrowed):\n    return MAX_LOANS - borrowed\n""",\n}\n\nwrite_files(FILES)\nfrom library.loans import MAX_LOANS, left\nfrom library.books import describe\n\nprint(MAX_LOANS, left(1) == 2)\nprint(describe("Ana", 1))',
             out="3 True\nAna can borrow 2 more", tests=[T("settings", "'MAX_LOANS' in (_file('library/settings.py') or '')", True, hidden=True), T("no circle", "not ('library.loans' in _file('library/books.py') and 'library.books' in _file('library/loans.py'))", True, hidden=True)],
             hints=["library/settings.py needs just one line.", "It's fine for one of them to import the other, but not both."]),
        task("debugging", "Fix: it runs when imported", "Importing `tempconv.py` prints a demo, which spoils the program. Guard the demo so it only runs when the file itself is run:\n\n```\n68.0\n```",
             requirements=["Keep the demo in the file."], constraints=MOD,
             starter=WRITE + 'FILES = {\n    "tempconv.py": """def to_f(celsius):\n    return celsius * 9 / 5 + 32\n\n\nprint("demo:", to_f(100))\n""",\n}\n\nwrite_files(FILES)\nimport tempconv\n\nprint(tempconv.to_f(20))\n',
             solution=WRITE + 'FILES = {\n    "tempconv.py": """def to_f(celsius):\n    return celsius * 9 / 5 + 32\n\n\nif __name__ == "__main__":\n    print("demo:", to_f(100))\n""",\n}\n\nwrite_files(FILES)\nimport tempconv\n\nprint(tempconv.to_f(20))',
             out="68.0", tests=[T("demo still works", "output_of(__import__('runpy').run_path, 'tempconv.py', run_name='__main__')", "demo: 212.0", hidden=True)],
             hints=["When imported, __name__ is 'tempconv'.", "if __name__ == \"__main__\": before the demo."]),
        task("real-world", "A project generator", "Read project names until `done`. A valid name is a Python identifier in lower case (`isidentifier()` and `islower()`): create its files and list them; otherwise explain:\n\n```\nProject: diary\ncreated diary/README.md\ncreated diary/src/diary/__init__.py\ncreated diary/tests/test_diary.py\nProject: My App\ninvalid name: My App\nProject: diary\nalready exists: diary\nProject: done\n```",
             requirements=["Write project_files(name) returning {path: text}; the README holds `# NAME`."], constraints=MOD + INP, stdin="diary\nMy App\ndiary\ndone\n", starter="from pathlib import Path\n",
             solution=S('''
                 from pathlib import Path


                 def project_files(name):
                     return {
                         f"{name}/README.md": f"# {name}",
                         f"{name}/src/{name}/__init__.py": "",
                         f"{name}/tests/test_{name}.py": "",
                     }


                 def create(name):
                     for path, text in project_files(name).items():
                         full = Path(path)
                         full.parent.mkdir(parents=True, exist_ok=True)
                         full.write_text(text, encoding="utf-8")
                         print("created", path)


                 while True:
                     name = input("Project: ").strip()
                     if name == "done":
                         break
                     if not (name.isidentifier() and name.islower()):
                         print("invalid name:", name)
                     elif Path(name).exists():
                         print("already exists:", name)
                     else:
                         create(name)
             '''), out="Project: diary\ncreated diary/README.md\ncreated diary/src/diary/__init__.py\ncreated diary/tests/test_diary.py\nProject: My App\ninvalid name: My App\nProject: diary\nalready exists: diary\nProject: done", sample_lines=2,
             tests=[T("files", "project_files('zoo')", {"zoo/README.md": "# zoo", "zoo/src/zoo/__init__.py": "", "zoo/tests/test_zoo.py": ""}, hidden=True), T("other names", "run_program('2fast\\nto_do\\ndone\\n').split(chr(10))[1:4]", ["invalid name: 2fast", "Project: to_do", "created to_do/README.md"], hidden=True), T("saved", "_file('diary/README.md')", "# diary", hidden=True)],
             hints=["'My App'.isidentifier() is False because of the space.", "Path(name).exists() spots an existing project."]),
    ],
    challenge=challenge("Intermediate", "Which layer imports which?",
        "In a layered project, modules may only import from the **same or a lower** layer: `ui` (top), `services`, `data` (bottom). Report every import that points upwards, sorted:\n\n```\ndata/db.py must not import ui/menu.py\nservices/orders.py must not import ui/menu.py\n```",
        requirements=["Write bad_imports(imports)."], constraints=MOD,
        starter='LAYERS = ["ui", "services", "data"]\nIMPORTS = [("ui/menu.py", "services/orders.py"), ("services/orders.py", "ui/menu.py"), ("services/orders.py", "data/db.py"), ("data/db.py", "ui/menu.py"), ("data/db.py", "data/models.py")]\n',
        solution=S('''
            LAYERS = ["ui", "services", "data"]
            IMPORTS = [("ui/menu.py", "services/orders.py"), ("services/orders.py", "ui/menu.py"), ("services/orders.py", "data/db.py"), ("data/db.py", "ui/menu.py"), ("data/db.py", "data/models.py")]


            def level(path):
                return LAYERS.index(path.split("/")[0])


            def bad_imports(imports):
                return sorted(f"{a} must not import {b}" for a, b in imports if level(b) < level(a))


            print("\\n".join(bad_imports(IMPORTS)))
        '''), out="data/db.py must not import ui/menu.py\nservices/orders.py must not import ui/menu.py",
        tests=[T("fine", "bad_imports([('ui/a.py', 'data/b.py'), ('ui/a.py', 'ui/c.py')])", [], hidden=True)],
        hints=["The folder name gives the layer.", "A smaller index is a higher layer."]),
)

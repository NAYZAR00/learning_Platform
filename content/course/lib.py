"""Builders for the Python Programming course content.

Every lesson, task, quiz question and exam question is plain data. build.py
checks all of it in the sandbox image (every example's output, every
solution, every starter, every quiz answer) and writes
backend/data/course/python.json.

IDs: course "python", module "py-m01", lesson "py-m01-l01",
task "py-m01-l01-e01".."e16", challenge "py-m01-l01-ch",
quiz question "py-m01-l01-q1", exam question "py-m01-x01",
practical test task "py-m01-t1", module project "py-m01-project".
"""
from textwrap import dedent


def D(s):
    """Dedented code or text, with one final newline."""
    return dedent(s).strip("\n") + "\n"


def P(s):
    """Dedented prose (markdown), no final newline."""
    return dedent(s).strip()


# ---------------------------------------------------------------- lessons

def example(title, code, output, lines, note="", varies=False, stdin=None):
    """A worked example. `output` is exactly what the code prints (checked);
    `lines` explains each non-blank code line, in order. `varies` marks output
    that depends on the computer (only checked to run without errors).
    `stdin` is what the user types (one answer per line); typed answers are
    echoed in the output, as in a terminal."""
    d = dict(title=title, code=D(code), output=output, lines=lines, note=note, varies=varies)
    if stdin is not None:
        d["stdin"] = stdin
    return d


def mistake(title, wrong, right, why):
    return dict(title=title, wrong=D(wrong) if wrong else "", right=D(right) if right else "", why=why)


def lesson(**kw):
    need = ["title", "minutes", "objectives", "intro", "definition", "why", "how", "syntax", "explanation",
            "examples", "applications", "comparison", "mistakes", "best", "summary", "quiz", "tasks", "challenge"]
    missing = [k for k in need if k not in kw]
    assert not missing, f"{kw.get('title')}: missing {missing}"
    return kw


# ---------------------------------------------------------------- quiz questions
# Same shapes as the lesson player's exercises, plus `whys`: for each wrong
# option, why it is wrong (shown when a learner picks it).

def choice(prompt, options, answer=0, explain="", whys=None, code=None, topic=""):
    d = dict(type="choice", prompt=prompt, options=options, answer=answer, explain=explain, whys=whys or {}, topic=topic)
    if code:
        d["code"] = D(code).rstrip("\n")
    return d


def output(code, options, answer=0, explain="", whys=None, prompt="What does this code print?", topic="", stdin=None):
    """With `stdin`, the user types those lines; the screen shows them after each prompt."""
    d = dict(type="output", prompt=prompt, code=D(code).rstrip("\n"), options=options, answer=answer,
             explain=explain, whys=whys or {}, topic=topic)
    if stdin is not None:
        d["stdin"] = stdin
    return d


def blanks(prompt, code, bank, answers, explain="", expect=None, topic=""):
    d = dict(type="blanks", prompt=prompt, code=D(code).rstrip("\n"), bank=bank, answers=answers, explain=explain, topic=topic)
    if expect is not None:
        d["expect"] = expect
    return d


def arrange(prompt, lines, explain="", expect=None, distractors=(), topic=""):
    d = dict(type="arrange", prompt=prompt, lines=lines, explain=explain, topic=topic)
    if expect is not None:
        d["expect"] = expect
    if distractors:
        d["distractors"] = list(distractors)
    return d


def error(code, line, explain, raises=None, prompt="Tap the line with the mistake.", topic=""):
    d = dict(type="error", prompt=prompt, code=D(code).rstrip("\n"), answer=line, explain=explain, topic=topic)
    if raises:
        d["raises"] = raises
    return d


def match(pairs, prompt="Match each item to its meaning.", explain="", topic=""):
    return dict(type="match", prompt=prompt, pairs=pairs, explain=explain, topic=topic)


def write(prompt, expect, solution, hint, starter="# Write your code below\n", explain="", topic=""):
    """A small write-code question checked in the browser: the program must print `expect`."""
    tests = f"check('prints the right output', lambda: _OUTPUT.strip(), {expect!r})\n"
    return dict(type="write", prompt=prompt, starter=starter, tests=tests, solution=D(solution), hint=hint,
                explain=explain, topic=topic, expect=expect)


# ---------------------------------------------------------------- coding tasks

LEVELS = {  # level: (label, xp, practice difficulty)
    "easy": ("Easy", 10, "easy"),
    "intermediate": ("Intermediate", 20, "medium"),
    "advanced": ("Advanced", 30, "hard"),
    "debugging": ("Debugging", 20, "medium"),
    "real-world": ("Real-world problem", 30, "hard"),
}
CHALLENGE = {  # challenge difficulty: (xp, practice difficulty)
    "Beginner": (5, "easy"), "Easy": (10, "easy"), "Intermediate": (20, "medium"),
    "Advanced": (30, "hard"), "Expert": (40, "hard"),
}

# Test helpers every task's tests can use (server only).
SETUP = D('''
    def _lines():
        return [l.rstrip() for l in printed_lines()]
    def _line(n):
        L = _lines()
        return L[n - 1] if n <= len(L) else f"(missing: you printed {len(L)} line{'' if len(L) == 1 else 's'})"
    def _all():
        return "\\n".join(_lines())
    def _tree():
        import ast
        return ast.parse(_SOURCE)
    def _calls(name):
        import ast
        return sum(isinstance(n, ast.Call) and getattr(n.func, "id", getattr(n.func, "attr", None)) == name for n in ast.walk(_tree()))
    def _typed(*values):
        """Did the learner type any of these values as a literal (instead of computing it)?"""
        import ast, re
        want = {str(v) for v in values}
        for n in ast.walk(_tree()):
            if isinstance(n, ast.Constant) and not isinstance(n.value, bool) and n.value is not None:
                v = n.value
                if str(v) in want or (isinstance(v, str) and any(re.search(r"(?<![\\w.])" + re.escape(w) + r"(?![\\w.])", v) for w in want)):
                    return True
        return False
    def _number(v):
        """Is v written in the code as a number (not inside quotes)?"""
        import ast
        return any(isinstance(n, ast.Constant) and type(n.value) in (int, float) and n.value == v for n in ast.walk(_tree()))
    def _quoted(text):
        """Is this text inside a string in the code?"""
        import ast
        return any(isinstance(n, ast.Constant) and isinstance(n.value, str) and text in n.value for n in ast.walk(_tree()))
    def _has(node):
        """Does the code use this kind of syntax, e.g. "BinOp" (a sum) or "Import"?"""
        import ast
        return any(type(n).__name__ == node for n in ast.walk(_tree()))
    def _comment_text():
        import io, tokenize
        return " ".join(t.string for t in tokenize.generate_tokens(io.StringIO(_SOURCE).readline) if t.type == tokenize.COMMENT)
    def _comments():
        import io, tokenize
        return sum(t.type == tokenize.COMMENT for t in tokenize.generate_tokens(io.StringIO(_SOURCE).readline))
    def _assigned():
        """Names the code assigns to, in order (a = ..., a, b = ..., a += ...)."""
        import ast
        out = []
        for n in ast.walk(_tree()):
            targets = n.targets if isinstance(n, ast.Assign) else [n.target] if isinstance(n, (ast.AugAssign, ast.AnnAssign)) else []
            for t in targets:
                out += [x.id for x in ast.walk(t) if isinstance(x, ast.Name)]
        return out
    def _imports(mod):
        import ast
        for n in ast.walk(_tree()):
            if isinstance(n, ast.Import) and any(a.name == mod for a in n.names):
                return True
            if isinstance(n, ast.ImportFrom) and n.module == mod:
                return True
        return False
    def _raises(fn, *args, **kw):
        """Call fn; return the name of the exception it raises, or None (printing is hidden)."""
        import io, contextlib
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                fn(*args, **kw)
        except Exception as e:
            return type(e).__name__
        return None
    def _message(fn, *args, **kw):
        """Call fn; return str() of the exception it raises, or None."""
        import io, contextlib
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                fn(*args, **kw)
        except Exception as e:
            return str(e)
        return None

    def _file(name):
        """The text of a file the program wrote, or None if it doesn't exist."""
        try:
            with open(name, encoding="utf-8") as f:
                return f.read()
        except OSError:
            return None

    def _imported():
        """Module names the code imports: `import a.b as c` gives "a.b", `from x import y` gives "x"."""
        import ast
        out = set()
        for n in ast.walk(_tree()):
            if isinstance(n, ast.Import):
                out.update(a.name for a in n.names)
            elif isinstance(n, ast.ImportFrom):
                out.add("." * n.level + (n.module or ""))
        return out
    def _pytest(source=None, name="test_mine.py"):
        """Save this source (the learner's code by default) as a test file, run pytest on it
        and return {test name: "passed" / "failed" / "skipped"} (errors count as "failed")."""
        import io, contextlib, sys
        pytest = __import__("pytest")  # hidden from the browser runner, which would download it for every task
        with open(name, "w", encoding="utf-8") as f:
            f.write(_SOURCE if source is None else source)
        class _Report:
            def __init__(self):
                self.out = {}
            def pytest_runtest_logreport(self, report):
                if report.when == "call" or report.outcome != "passed":
                    self.out[report.nodeid.split("::", 1)[-1]] = "failed" if report.outcome == "error" else report.outcome
            def pytest_collectreport(self, report):
                if report.failed:
                    self.out["(collecting the tests)"] = "failed"
        rep = _Report()
        sys.modules.pop(name[:-3], None)
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            pytest.main(["-p", "no:cacheprovider", "-p", "no:terminal", name], plugins=[rep])
        return rep.out
    def _fresh(*names):
        """Delete these files (if they exist) before running the program again."""
        import os
        for n in names:
            if os.path.exists(n):
                os.remove(n)
        return True
''')


def T(name, call, expected, hidden=False, show=None):
    """check(name, lambda: call, expected). `expected` is a Python value; `show`
    is how the call is described to learners (defaults to the call)."""
    return dict(name=name, call=call, expected=repr(expected), hidden=hidden, show=show or call)


def TS(name, call, expected_src, hidden=False, show=None, display=None):
    """Like T, but `expected_src` is Python code evaluated in the sandbox, for
    answers that depend on the Python version. `display` is shown to learners."""
    return dict(name=name, call=call, expected=expected_src, hidden=hidden, show=show or call, display=display)


def out_tests_src(lines_src, sample_lines=1):
    """out_tests for output that depends on the computer: one expression per line."""
    ts = []
    for i, e in enumerate(lines_src[:sample_lines], 1):
        ts.append(TS(f"line {i}", f"_line({i})", e, show=f"line {i} of your output"))
    ts.append(T("number of lines", "len(_lines())", len(lines_src), show="how many lines you print"))
    for i, e in enumerate(lines_src[sample_lines:], sample_lines + 1):
        ts.append(TS(f"line {i}", f"_line({i})", e, hidden=True))
    ts.append(TS("the whole output", "_all()", "'\\n'.join([" + ", ".join(lines_src) + "])", hidden=True))
    return ts


def out_tests(expected, sample_lines=1):
    """Tests for a program that must print exactly `expected`:
    sample: the first lines and the line count; hidden: every other line, then all of it."""
    lines = expected.split("\n")
    ts = []
    for i, l in enumerate(lines[:sample_lines], 1):
        ts.append(T(f"line {i}", f"_line({i})", l, show=f"line {i} of your output"))
    ts.append(T("number of lines", "len(_lines())", len(lines), show="how many lines you print"))
    for i, l in enumerate(lines[sample_lines:], sample_lines + 1):
        ts.append(T(f"line {i}", f"_line({i})", l, hidden=True))
    ts.append(T("the whole output", "_all()", expected, hidden=True))
    return ts


def task(level, title, description, *, requirements, starter, solution, hints, out=None, tests=(),
         examples=None, constraints=None, stdin="", sample_lines=1, out_src=None):
    """One exercise. With `out`, the program must print exactly that (tests made
    for you); `tests` adds more. Debugging tasks' starters hold the bugs."""
    assert level in LEVELS, level
    if out_src:
        ts = out_tests_src(out_src, sample_lines) + list(tests)
        shown = out.split("\n")
        for x in ts:
            if x["name"].startswith("line ") and x.get("display", 1) is None:
                x["display"] = repr(shown[int(x["name"][5:]) - 1]) + " (on our code runner)"
    else:
        ts = (out_tests(out, sample_lines) if out is not None else []) + list(tests)
    if examples is None and stdin:
        assert out is not None, title
        examples = [dict(input=stdin.rstrip("\n"), output=out,
                         explain="What the screen shows when someone types the input above. Each typed answer appears after its prompt.")]
    if examples is None:
        assert out is not None, title
        examples = [dict(input="(the program takes no input)", output=out,
                         explain="On our code runner (Python 3.12 on Linux). Your own computer may show different numbers." if out_src else "")]
    return dict(level=level, title=title, description=P(description), requirements=requirements,
                examples=examples, constraints=constraints or [], starter=D(starter) if starter.strip() else starter,
                solution=D(solution), hints=hints, tests=ts, stdin=stdin)


def challenge(difficulty, title, description, **kw):
    assert difficulty in CHALLENGE, difficulty
    t = task("advanced", title, description, **kw)
    t["level"] = "challenge"
    t["difficulty"] = difficulty
    return t


def project(title, description, *, objectives, requirements, features, steps, expected, testing, assessment,
            starter, solution, hints, out=None, tests=(), constraints=None, sample_lines=2, out_src=None, stdin=""):
    if out is None:
        out = expected
    t = task("real-world", title, description, requirements=requirements, starter=starter, solution=solution,
             hints=hints, out=out, tests=tests, constraints=constraints, sample_lines=sample_lines, out_src=out_src, stdin=stdin)
    t["level"] = "project"
    t["project"] = dict(objectives=objectives, features=features, steps=steps, expected=expected,
                        testing=testing, assessment=assessment)
    return t

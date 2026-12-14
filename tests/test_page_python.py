"""Direct tests for the Python that runs in the page: the grader's features, the step-through tracer
and the "How a pro writes it" notes (page/py/). Run in CPython, as tools.check_all runs them."""

import contextlib
import io
import json
import os
import tempfile
import unittest

from tools import coursepage

PY = coursepage.ROOT / "page" / "py"
GRADER = coursepage.load_module(PY / "grader.py")
TRACER = coursepage.load_module(PY / "tracer.py")
PRO = coursepage.load_module(PY / "pro_notes.py")


def grade(code, *cases, main=True):
    """Results for code, given cases as dicts (name optional) or check strings."""
    cases = [c if isinstance(c, dict) else {"check": c} for c in cases]
    spec = {"main": main, "cases": [{"name": f"case {n}", **c} for n, c in enumerate(cases)]}
    start = os.getcwd()
    with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stdout(io.StringIO()):
        os.chdir(folder)
        try:
            return json.loads(GRADER.grade(code, json.dumps(spec)))
        finally:
            os.chdir(start)


class GraderTest(unittest.TestCase):
    def test_output_and_input(self):
        [r] = grade(
            'name = input("Name? ")\nprint("Hi", name)\n',
            {"stdin": "Ada\n", "check": "assert 'Hi Ada' in out"},
        )
        self.assertTrue(r["ok"], r)

    def test_a_failing_assert_shows_its_message(self):
        [r] = grade("x = 2\n", "assert x == 3, 'x should be 3'")
        self.assertEqual((r["ok"], r["msg"]), (False, "x should be 3"))

    def test_expected_and_got_for_a_call(self):
        [r] = grade("def double(n):\n    return n + 2\n", "assert double(5) == 10", main=False)
        self.assertFalse(r["ok"])
        self.assertTrue(any("10" in line for line in r.get("detail", [])), r)
        self.assertTrue(any("7" in line for line in r.get("detail", [])), r)

    def test_errors_say_whose_they_are(self):
        [r] = grade("1 / 0\n", "assert True")
        self.assertIn("Your program raised an error", r["msg"])
        self.assertIn("ZeroDivisionError", r["msg"])
        [r] = grade("def f():\n    return 1 / 0\n", "f()")
        self.assertIn("Calling your code raised an error", r["msg"])
        [r] = grade("x = 1\n", "assert y == 1")
        self.assertIn("Something this test needs is missing", r["msg"])

    def test_module_mode_skips_the_main_block(self):
        code = 'def f():\n    return 1\n\nif __name__ == "__main__":\n    print("demo")\n'
        [r] = grade(code, "assert out == '' and f() == 1", main=False)
        self.assertTrue(r["ok"], r)

    def test_each_case_starts_fresh(self):
        code = "items = []\nitems.append(1)\n"
        self.assertTrue(all(r["ok"] for r in grade(code, "assert items == [1]", "assert items == [1]")))

    def test_several_files_in_one_answer(self):
        code = "# --- helpers.py ---\ndef twice(n):\n    return 2 * n\n# --- main.py ---\nfrom helpers import twice\nprint(twice(21))\n"
        [r] = grade(code, "assert out.strip() == '42'")
        self.assertTrue(r["ok"], r)

    def test_static_cases_read_the_code_without_running_it(self):
        [r] = grade("while True:\n    pass\n", {"static": True, "check": "assert 'while' in code"})
        self.assertTrue(r["ok"], r)

    def test_setup_and_undo(self):
        setup = "open('data.txt', 'w').write('3\\n4\\n')\nundo.append(lambda: None)"
        code = "with open('data.txt') as f:\n    print(sum(int(line) for line in f))\n"
        [r] = grade(code, {"setup": setup, "check": "assert out.strip() == '7'"})
        self.assertTrue(r["ok"], r)

    def test_sys_exit_keeps_what_was_printed(self):
        [r] = grade("import sys\nprint('before')\nsys.exit(0)\n", "assert 'before' in out")
        self.assertTrue(r["ok"], r)

    def test_rerun_and_capture(self):
        code = "def greet(name):\n    print('hi', name)\n    return len(name)\nprint(input())\n"
        checks = [
            "assert rerun(stdin='again\\n') == 'again\\n'",
            "assert capture(greet, 'bo') == (2, 'hi bo\\n')",
        ]
        self.assertTrue(all(r["ok"] for r in grade(code, *[{"stdin": "x\n", "check": c} for c in checks])))


class TracerTest(unittest.TestCase):
    def test_steps_record_lines_variables_and_shared_objects(self):
        result = TRACER.trace("x = [1, 2]\ny = x\nprint(len(y))\n")
        self.assertEqual((result["out"], result["error"], result["truncated"]), ("2\n", "", False))
        self.assertEqual([s["line"] for s in result["steps"]][:3], [1, 2, 3])
        last = result["steps"][-1]
        names = dict(last["frames"][0]["vars"])
        self.assertEqual(names["x"], names["y"], "x and y point at the same list")
        self.assertEqual(last["heap"][names["x"]["r"]]["t"], "list")

    def test_an_endless_loop_stops_at_the_step_limit(self):
        result = TRACER.trace("while True:\n    pass\n")
        self.assertTrue(result["truncated"])
        self.assertEqual(len(result["steps"]), TRACER.MAX_STEPS)

    def test_input_runs_out_politely(self):
        result = TRACER.trace("a = input()\nb = input()\n", "only one")
        self.assertIn("more input than you typed", result["error"])
        self.assertEqual(result["errline"], 2)

    def test_syntax_errors_name_the_line(self):
        result = TRACER.trace("x = 1\ndef f(:\n")
        self.assertEqual(result["errline"], 2)
        self.assertIn("SyntaxError", result["error"])

    def test_long_values_are_shortened(self):
        result = TRACER.trace("s = 'x' * 500\nn = list(range(100))\n")
        heap, names = result["steps"][-1]["heap"], dict(result["steps"][-1]["frames"][0]["vars"])
        self.assertLessEqual(len(names["s"].get("p", "")), TRACER.MAX_STR + 5)
        self.assertEqual(len(heap[names["n"]["r"]]["items"]), TRACER.MAX_ITEMS)


# Each idiom rule: code that should get the note, and the idiomatic version that shouldn't.
NOTES = {
    "comp": (
        "def f(numbers):\n    squares = []\n    for n in numbers:\n        squares.append(n * n)\n    return squares\n",
        "def f(numbers):\n    return [n * n for n in numbers]\n",
    ),
    "sumloop": (
        "def f(prices):\n    total = 0\n    for p in prices:\n        total += p\n    return total\n",
        "def f(prices):\n    return sum(prices)\n",
    ),
    "join": (
        "def f(names):\n    line = ''\n    for n in names:\n        line += n + ', '\n    return line\n",
        "def f(names):\n    return ', '.join(names)\n",
    ),
    "countget": (
        "def f(words):\n    counts = {}\n    for w in words:\n        if w in counts:\n            counts[w] += 1\n        else:\n            counts[w] = 1\n    return counts\n",
        "def f(words):\n    counts = {}\n    for w in words:\n        counts[w] = counts.get(w, 0) + 1\n    return counts\n",
    ),
    "getdefault": (
        "def f(menu, item):\n    if item in menu:\n        price = menu[item]\n    else:\n        price = 0\n    return price\n",
        "def f(menu, item):\n    return menu.get(item, 0)\n",
    ),
    "items": (
        "def f(scores):\n    for name in scores:\n        print(name, scores[name])\n",
        "def f(scores):\n    for name, score in scores.items():\n        print(name, score)\n",
    ),
    "keys": (
        "def f(scores):\n    for name in scores.keys():\n        print(name)\n",
        "def f(scores):\n    for name in scores:\n        print(name)\n",
    ),
    "truthy": (
        "def f(items):\n    if len(items) == 0:\n        return 'empty'\n    return 'full'\n",
        "def f(items):\n    if not items:\n        return 'empty'\n    return 'full'\n",
    ),
    "retbool": (
        "def f(n):\n    if n % 2 == 0:\n        return True\n    else:\n        return False\n",
        "def f(n):\n    return n % 2 == 0\n",
    ),
    "aug": ("count = 0\ncount = count + 1\n", "count = 0\ncount += 1\n"),
    "fstr": (
        "name, score = 'Ada', 3\nprint(name + ' scored ' + str(score) + ' points')\n",
        "name, score = 'Ada', 3\nprint(f'{name} scored {score} points')\n",
    ),
    "inchain": (
        "answer = input()\nif answer == 'y' or answer == 'yes':\n    print('ok')\n",
        "answer = input()\nif answer in ('y', 'yes'):\n    print('ok')\n",
    ),
    "nestedif": (
        "age, ok = 20, True\nif age >= 18:\n    if ok:\n        print('in')\n",
        "age, ok = 20, True\nif age >= 18 and ok:\n    print('in')\n",
    ),
    "swap": ("a, b = 1, 2\ntmp = a\na = b\nb = tmp\n", "a, b = 1, 2\na, b = b, a\n"),
    "unpack": ("row = ('tea', 2)\nname = row[0]\nprice = row[1]\n", "row = ('tea', 2)\nname, price = row\n"),
    "whilecount": (
        "i = 0\nwhile i < 5:\n    print(i)\n    i += 1\n",
        "for i in range(5):\n    print(i)\n",
    ),
    "enumcount": (
        "lines = ['a', 'b']\nn = 1\nfor line in lines:\n    print(n, line)\n    n += 1\n",
        "lines = ['a', 'b']\nfor n, line in enumerate(lines, start=1):\n    print(n, line)\n",
    ),
    "sortedidx": (
        "scores = [3, 1, 2]\nlowest = sorted(scores)[0]\n",
        "scores = [3, 1, 2]\nlowest = min(scores)\n",
    ),
    "maxloop": (
        "def f(nums):\n    best = nums[0]\n    for n in nums:\n        if n > best:\n            best = n\n    return best\n",
        "def f(nums):\n    return max(nums)\n",
    ),
    "lastidx": ("items = [1, 2, 3]\nlast = items[len(items) - 1]\n", "items = [1, 2, 3]\nlast = items[-1]\n"),
    "maplambda": (
        "numbers = [1, 2, 3]\nevens = list(filter(lambda n: n % 2 == 0, numbers))\n",
        "numbers = [1, 2, 3]\nevens = [n for n in numbers if n % 2 == 0]\n",
    ),
    "withopen": (
        "f = open('notes.txt', encoding='utf-8')\ntext = f.read()\nf.close()\n",
        "with open('notes.txt', encoding='utf-8') as f:\n    text = f.read()\n",
    ),
}


class ProNotesTest(unittest.TestCase):
    def rules(self, code):
        return {note["rule"] for note in PRO.pro_notes(code)}

    def test_every_rule_has_a_case_here(self):
        self.assertEqual({rid for rid, *_ in PRO.R}, set(NOTES))

    def test_each_rule_notices_its_pattern_and_not_the_idiom(self):
        for rid, (before, after) in NOTES.items():
            with self.subTest(rule=rid):
                self.assertIn(rid, self.rules(before), "should get the note")
                self.assertNotIn(rid, self.rules(after), "the idiomatic version shouldn't")

    def test_notes_have_everything_the_page_shows(self):
        [note] = [n for n in PRO.pro_notes(NOTES["aug"][0]) if n["rule"] == "aug"]
        self.assertEqual(set(note), {"line", "rule", "concept", "title", "msg", "ex"})
        self.assertEqual(note["line"], 2)

    def test_maxloop_also_notices_a_keyed_comparison(self):
        longest = "def f(words):\n    best = ''\n    for w in words:\n        if len(w) > len(best):\n            best = w\n    return best\n"
        self.assertIn("maxloop", self.rules(longest))
        other = longest.replace("len(best)", "len(words)")
        self.assertNotIn("maxloop", self.rules(other))

    def test_code_that_does_not_parse_gets_no_notes(self):
        self.assertEqual(PRO.pro_notes("def f(:\n"), [])

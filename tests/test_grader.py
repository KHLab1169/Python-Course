"""The Python grader (page/py/grader.py), run in CPython the way tools.check_all runs it."""

import contextlib
import io
import json
import os
import tempfile
import unittest

from tools import coursepage

GRADER = coursepage.load_module(coursepage.ROOT / "page" / "py" / "grader.py")


def grade(code: str, *checks: str, main: bool = True) -> list[dict]:
    spec = {"main": main, "cases": [{"name": f"case {n}", "check": check} for n, check in enumerate(checks)]}
    start = os.getcwd()
    with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stdout(io.StringIO()):
        os.chdir(folder)
        try:
            return json.loads(GRADER.grade(code, json.dumps(spec)))
        finally:
            os.chdir(start)


class BuiltinNamesTest(unittest.TestCase):
    def test_learner_variable_named_like_a_builtin_doesnt_break_tests(self):
        code = "float = 3\nlen = 'five'\nprint(2.5)\n"
        results = grade(code, "assert float(out) == 2.5", "assert len(out.strip()) == 3")
        self.assertTrue(all(r["ok"] for r in results), results)

    def test_learner_function_named_like_a_builtin_is_reachable_through_ns(self):
        code = "def max(values):\n    return values[0]\n"
        results = grade(code, "assert max([1, 9]) == 9", "assert ns['max']([1, 9]) == 1", main=False)
        self.assertTrue(all(r["ok"] for r in results), results)

    def test_learner_names_are_still_in_scope(self):
        results = grade("total = 41 + 1\n", "assert total == 42", "assert total == 41")
        self.assertEqual([r["ok"] for r in results], [True, False])


if __name__ == "__main__":
    unittest.main()

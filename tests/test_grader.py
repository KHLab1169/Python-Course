"""The Python grader (page/py/grader.py), run in CPython the way tools.check_all runs it."""

import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
import unittest.mock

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


class CleanRunTest(unittest.TestCase):
    """Every case starts fresh, and the learner's program is a module like any other."""

    DATACLASS = (
        "from __future__ import annotations\n"
        "from dataclasses import dataclass\n"
        "@dataclass\nclass Point:\n    x: int\n    y: int = 0\n"
    )

    def test_dataclass_with_postponed_annotations(self):
        for main in (True, False):
            results = grade(self.DATACLASS, "assert Point(3) == Point(3, 0)", main=main)
            self.assertTrue(all(r["ok"] for r in results), results)

    def test_a_learners_own_solution_file_can_still_be_imported(self):
        code = "# --- solution.py ---\ndef double(n):\n    return 2 * n\n\n"
        code += "# --- test_solution.py ---\n" + self.DATACLASS + "from solution import double\n"
        results = grade(
            code, "assert double(4) == 8", "import solution\nassert solution.double(4) == 8", main=False
        )
        self.assertTrue(all(r["ok"] for r in results), results)

    def test_nothing_is_left_behind(self):
        path = list(sys.path)
        with tempfile.TemporaryDirectory() as folder, unittest.mock.patch.object(tempfile, "tempdir", folder):
            results = grade(
                "open('notes.txt', 'w').close()\n",
                "import os, sys\nsys.path.insert(0, os.path.abspath('src'))",
                "import os\nassert os.listdir() == ['notes.txt']",
                main=False,
            )
            self.assertEqual(os.listdir(folder), [])
        self.assertTrue(all(r["ok"] for r in results), results)
        self.assertEqual(sys.path, path)
        self.assertNotIn("solution", sys.modules)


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


class ModuleChangesTest(unittest.TestCase):
    """The page keeps one Python for the whole visit: what one answer changes in a module must not
    reach the next answer, or the grader itself (#53)."""

    def test_a_patched_module_is_put_back(self):
        sqrt_works = "import math\nassert math.sqrt(9) == 3"
        grade("import math\nmath.sqrt = lambda v: -1\n", sqrt_works)
        self.assertTrue(grade("x = 1\n", sqrt_works)[0]["ok"])

    def test_a_patched_builtin_is_put_back(self):
        results = grade("import builtins\nbuiltins.len = lambda v: 0\n", "assert True")
        self.assertEqual(len(results), 1)  # the grader's own json still works
        self.assertTrue(grade("x = 1\n", "assert len([1, 2]) == 2")[0]["ok"])

    def test_a_deleted_attribute_comes_back_and_submodules_stay(self):
        grade("import json\ndel json.dumps\nimport xml.dom\n", "assert True")
        self.assertTrue(
            grade(
                "import json\nimport xml.dom\nprint(json.dumps(xml.dom.Node.ELEMENT_NODE))\n",
                "assert out == '1\\n'",
            )[0]["ok"]
        )

    def test_the_run_button_puts_modules_back_too(self):
        GRADER.run("import math\nmath.pi = 3\n")
        import math

        self.assertNotEqual(math.pi, 3)

"""Check autograded Python exercises: the model answer passes every test, and each wrong answer, the
starter and an empty answer fail at least one. Exit code 1 on problems.

usage: uv run python -m tools.harness                 # every exercise in lessons/
       uv run python -m tools.harness 8.3c 13.1b      # only these exercises
"""

import argparse
import contextlib
import io
import json
import os
import sys
import tempfile

from . import coursepage, lessons

grader = coursepage.load_module(coursepage.ROOT / "page" / "py" / "grader.py")


def exercises(only=None):
    """Every autograded exercise (or the ones named), from the lesson folders: {"eid", "spec" (the grader
    spec the page uses), "solution", "bad" (the wrong answers)}."""
    content = coursepage.load_data("content")
    solutions = {
        eid: entry["solution"]
        for lesson in content["lessons"].values()
        for eid, entry in (lesson.get("exercises") or {}).items()
    }
    wrong = lessons.wrong_answers()
    out = [
        {"eid": eid, "spec": spec, "solution": solutions[eid], "bad": wrong.get(eid, [])}
        for eid, spec in content["grade"].items()
        if not only or eid in only
    ]
    if only and len(out) != len(set(only)):
        raise SystemExit(
            f"no graded exercise called {', '.join(sorted(set(only) - {e['eid'] for e in out}))}"
        )
    return out


def results(code, spec):
    # What the learner's code prints or logs is not part of the report.
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return json.loads(grader.grade(code, json.dumps(spec)))


def check(e):
    """(one line describing the exercise, whether it has problems)."""
    spec, problem = e["spec"], False
    res = results(e["solution"], spec)
    failed = [r for r in res if not r["ok"]]
    line = f"{e['eid']}: solution {len(res) - len(failed)}/{len(res)}"
    if failed or not res:
        problem = True
        line += "  FAIL " + " | ".join(f"{r['name']}: {r['msg'][:200]}" for r in failed)
    for i, bad in enumerate(e["bad"]):
        if all(r["ok"] for r in results(bad, spec)):
            problem = True
            line += f"  wrong/{i} PASSES (should fail)"
        else:
            line += f"  wrong/{i} ok"
    if not e["bad"]:
        line += "  (no wrong answers!)"
    for what, code in (("starter", spec.get("starter") or ""), ("empty answer", "")):
        res = results(code, spec)
        if res and all(r["ok"] for r in res):
            problem = True
            line += f"  {what.upper()} PASSES (should fail)"
    return line, problem


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("exercise", nargs="*", help="exercise ids (default: all)")
    args = parser.parse_args()
    todo = exercises(args.exercise)
    # Learner code may write files: let it do so in a scratch folder, not the repository.
    os.chdir(tempfile.mkdtemp())
    problems = 0
    for e in todo:
        line, problem = check(e)
        problems += problem
        if problem or args.exercise:
            print(line)
    print(f"{len(todo)} exercises checked")
    print("ALL GOOD" if not problems else f"PROBLEMS in {problems} exercises")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()

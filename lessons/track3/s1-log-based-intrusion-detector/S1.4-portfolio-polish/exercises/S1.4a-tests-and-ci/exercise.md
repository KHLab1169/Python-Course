# Tests and CI

Write pytest tests using the sample logs and a GitHub Actions workflow that runs ruff, mypy and pytest.

## Hints

- Copy the sample logs into tmp_path in a fixture, so tests can append attack lines without touching the originals.
- Write a helper that generates realistic failed-login lines for one IP, then test both sides of the threshold (4 attempts not flagged, 5 flagged).
- In the workflow, install the package plus pytest, ruff and mypy, then run the three checks on two Python versions.

## Explanation

Replaying a generated attack into real sample files tests the parser, rules, report and CLI together, which is what a reviewer cares about. Boundary tests (4 versus 5) catch the classic off-by-one in threshold code. The workflow runs on every push and pull request, so the README badge means something. Using the same username for the boundary test matters: different usernames would trip the spraying rule first.

## Checklist

- Write pytest tests using the sample logs and a GitHub Actions workflow that runs ruff, mypy and pytest
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
- pytest passes on a fresh clone

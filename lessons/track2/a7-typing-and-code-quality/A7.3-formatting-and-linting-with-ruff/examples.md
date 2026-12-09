# Examples for A7.3

## Worked example: A Ruff section in pyproject.toml

Ruff replaces flake8, isort, pyupgrade and Black with one fast tool configured in one place. Start with a small rule set and grow it.

## Example 1: Ruff checks, fixes and formats a messy file

`--fix` removed unused imports, sorted the rest and modernised the type hints; `format` fixed the layout. What remains needs judgement: the mutable default, the file opened without `with`, and the bare `except` are real design problems that a tool should flag but not guess at. Recorded with ruff 0.16.

## Example 2: Configuration and a pre-commit hook

The rules live in the project, so everyone and CI run the same checks. Per-file ignores relax a rule only where it makes sense. After `pre-commit install`, every `git commit` runs Ruff first and stops the commit if problems remain.

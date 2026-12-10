# Examples for 16.3

## Worked example: A linter reading your code

None of these problems stops the program from running, but each is a sign of a mistake or of leftover code: imports that are never used and a variable that is set and then forgotten. Install ruff with pip install ruff. [*] marks problems ruff can fix for you with --fix.

## Example 1: A linter reading your code

The linter found a real bug (the typo `totl`, which would crash at run time), the mutable default trap from lesson 6.2, an `== None` comparison and unused imports, all without running the file. `--fix` can repair the marked ones automatically. (Using `sum` as a variable name also hides the built-in; rule A001 of the flake8-builtins set would flag it.)

## Example 2: Profiling to find the hot spot, timeit to compare

The profiler shows that `slow_unique` dominates, because `x not in seen` scans a growing list every time. timeit confirms the fix: membership in a set is much faster than in a list. The exact times differ on every computer, so the example prints only the conclusions.

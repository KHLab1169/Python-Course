# Examples for A8.P

## Worked example: A factory fixture

A fixture can return a function, so each test builds exactly the data it needs in one line. That keeps a growing suite readable, because the setup stays next to the assertion. Run times vary.

## Example 1: A factory fixture and boundary tests, run by pytest

The factory fixture builds a library with exactly the loans each test describes, so tests read like the rules: below the limit, exactly at the limit, limits are per member, and the due date. Boundaries (0, 1, 2 and exactly 3 loans) are where off-by-one bugs live.

## Example 2: A GitHub Actions workflow for every push

On every push and pull request, GitHub runs the job twice in parallel, once per Python version in the matrix. Any failing step (lint, formatting, types or tests) turns the run red and, with branch protection, blocks the merge. `ruff format --check` fails instead of rewriting files.

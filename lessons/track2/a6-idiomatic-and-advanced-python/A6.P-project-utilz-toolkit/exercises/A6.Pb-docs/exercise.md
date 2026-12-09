# Docs

Docstrings with examples that run as doctests.

## Hints

- A doctest is an interactive session pasted into a docstring: lines starting with >>> and the expected output below them.
- Avoid output that changes between runs, such as timings. Test a boolean like t.elapsed > 0 instead.
- Run python -m doctest -v utilz.py and fix any example that fails.

## Explanation

Doctests double as documentation and tests, so the examples cannot drift from the code. Keep them deterministic: check properties, not exact timings. For exceptions, doctest only compares the first and last line of the traceback, so ... stands in for the middle.

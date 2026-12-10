# Lint it

Run a linter (ruff or pylint) on one of your earlier programs and fix every warning.

## Hints

- Install a linter with pip install ruff (or pylint) and run it on a file: ruff check yourfile.py.
- Read each line of the report: file name, line, column, a rule code and a short explanation. Look up any code you do not understand at docs.astral.sh/ruff/rules.
- Fix one warning at a time and run the linter again until it reports no problems. Run the program afterwards to check it still works.

## Explanation

A linter reads your code without running it and points at patterns that are usually mistakes, such as unused imports or comparing with == None. Fixing them makes the code shorter and clearer. Do not silence a warning you do not understand; look up the rule first.

## Checklist

- Run a linter (ruff or pylint) on one of your earlier programs and fix every warning

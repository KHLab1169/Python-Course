# One-time setup in the library project's virtual environment
pip install pytest-cov

# Run the suite with line and branch coverage, listing missing lines per file
pytest --cov=library --cov-branch --cov-report=term-missing

# Sample report (yours will differ):
# Name         Stmts   Miss Branch BrPart  Cover   Missing
# ----------------------------------------------------------
# library.py      58      7     18      3    86%   41, 57-60, 88->exit, 94
#
# How to read it:
#   41        a line that never ran: often an error branch (raise ...) with no test
#   57-60     a whole block that never ran: a feature with no test at all
#   88->exit  a branch only ever taken one way: an if whose else case is untested
#
# For each gap, decide: write a test for the behaviour, or delete dead code.
# Write tests for behaviour (e.g. "returning an overdue book charges a fine"),
# not to touch a line number.

# Browse the gaps with highlighted source
pytest --cov=library --cov-branch --cov-report=html
# then open htmlcov/index.html in a browser

# Once you reach 90%, stop the number from sliding back
pytest --cov=library --cov-branch --cov-fail-under=90
# Make a stale xfail fail loudly

A suite has three tests marked xfail for known bugs in a small text library: average_word_length("") crashes, title_case("it's tea time") gives "It'S Tea Time", and truncate(text, 0) returns the whole text. Someone has since fixed truncate, but the suite stays green and nobody noticed.

Write the library with that history (truncate fixed, the other two bugs still there) and the three tests. Then set xfail_strict = true in pyproject.toml and give each xfail a reason, and raises= where the bug is a crash. Run pytest, see the stale mark fail the run, and remove it.

## Hints

- xfail_strict = true goes under [tool.pytest.ini_options]; every xfail then fails the run when it passes.
- raises=ZeroDivisionError (or whichever error) makes only that error count as the expected failure: a different crash is a real failure.
- -rxX prints a line for every xfail and xpass, with its reason.

## Explanation

Without strict, the fixed bug showed as XPASS in a green run, and its test guarded nothing: a regression would have been reported as the expected failure. With xfail_strict the stale mark failed the run; removing it turned the test into a normal one that now protects the fix. raises= keeps a crash with a new cause from hiding behind an old mark.

## Checklist

- xfail_strict = true is set in pyproject.toml
- Every xfail has a reason, and raises= where the bug is a crash
- The stale xfail on truncate made the run fail, and its mark is now removed
- pytest passes, with two xfails left

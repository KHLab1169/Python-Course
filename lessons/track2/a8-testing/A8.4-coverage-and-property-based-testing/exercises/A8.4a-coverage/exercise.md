# Coverage

Reach 90% line coverage on the library project and study what the missing lines tell you.

## Hints

- Install pytest-cov and run pytest with --cov=<your package> and --cov-report=term-missing to list uncovered line numbers.
- Add --cov-branch: line coverage counts an if as covered even when only one side ever ran.
- Read each missing range as a question: is this an untested behaviour (write a test) or dead code (delete it)? Then lock the result in with --cov-fail-under=90.

## Explanation

Coverage shows which code never ran during the tests. It cannot show whether the tests check the right things, so treat 90% as a floor, not a goal. Missing lines usually cluster in error handling, which is exactly the code that runs on the worst day. Avoid tests that call a function only to turn a line green without asserting anything.

## Checklist

- Reach 90% line coverage on the library project and study what the missing lines tell you

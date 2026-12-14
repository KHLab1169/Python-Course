# Make it stick

Add the checks that would have caught these problems before review: a .pre-commit-config.yaml with Ruff (including the S rules), Bandit and detect-secrets at pinned versions, and a GitHub Actions workflow that runs pre-commit on every file, the tests, and a weekly pip-audit, with a read-only token. Write down, as comments in the workflow, which of the project's problems each check would have caught, and which only review and the attack tests catch.

## Hints

- pre-commit run --all-files in CI runs exactly what the hooks run locally. Run it once on the Pb app before pushing: Ruff's S rules also read the tests, where assert (S101) and starting a process (S603) are fine, so ignore those for test_*.py in pyproject.toml instead of loosening them everywhere.
- A job can be limited to the schedule with if: github.event_name == 'schedule' (or run on both).
- Problems 1, 4, 8 and 9 in the report have no tool that finds them: that's what the attack tests are for.

## Explanation

The hooks give feedback in seconds, CI makes the checks impossible to skip, and the weekly audit catches advisories that arrive without code changes. Writing down what each check covers shows the gap honestly: the template injection, the ownership check, the open redirect and the cookie flags are only caught by the tests written in Pb, which is why they stay in the suite, and by CodeQL if the project adds it.

## Checklist

- .pre-commit-config.yaml with Ruff (S rules), Bandit and detect-secrets, pinned
- A workflow: pre-commit on all files, the tests, a weekly pip-audit, read-only token
- Comments map each problem to the check that catches it, or to the attack tests

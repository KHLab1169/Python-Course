# CI with tiers

Write a GitHub Actions workflow for the rescued suite. On every push and pull request, a fast job runs the unit tier in parallel. On pushes to main, a full job runs everything, unit and integration, with branch coverage and a gate at 90%. Cache the installed packages, and run the full job on two Python versions.

## Hints

- One workflow, two jobs. The full job runs only on main: if: github.ref == 'refs/heads/main' && github.event_name == 'push'.
- The fast tier: pytest -m "not integration" -n auto -p no:randomly is quick and repeatable; let the full job keep pytest-randomly on, and print the seed so a failure can be repeated.
- actions/setup-python has cache: pip; list the test packages in a requirements-dev.txt (or the project's dev dependencies) so the cache key changes when they do.

## Explanation

The fast job gives feedback on every push in well under a minute, so people wait for it instead of ignoring it. The full job keeps integration tests and coverage from being forgotten, and running it with random order on main surfaces any new order dependence quickly, with the seed in the log to reproduce it. Declaring the plugins in one file means CI and every developer run the same suite.

## Checklist

- A fast job on every push and pull request: unit tier, -n auto
- A full job on pushes to main: all tests, branch coverage, --cov-fail-under=90, two Python versions
- Packages come from a declared file and are cached
- The full job keeps random order on and its seed is visible in the log

# Tests and CI

Add a GitHub Actions workflow that runs on every push and pull request: install the dependencies, run ruff check and ruff format --check, then pytest with coverage, failing the run if coverage of the shelf package drops below 95%. Cache pip downloads, and keep a requirements file (or pyproject.toml) so CI installs the same versions you do.

## Hints

- python -m pytest --cov=shelf --cov-report=term-missing --cov-fail-under=95 fails the run below 95%. Run it with python -m: that puts the project folder on the import path, so tests/ can import shelf without any configuration.
- actions/setup-python with cache: pip caches downloads between runs.
- Run the tests on two Python versions with a matrix, so an upgrade surprises you in CI instead of in production.

## Explanation

CI runs the same commands you run locally, on a clean machine, for every change, so "works on my machine" can't reach main. The coverage threshold stops the suite from slowly thinning out: a pull request that adds a route without tests fails. Linting first gives the fastest feedback, because a formatting problem fails in seconds.

## Checklist

- A workflow on push and pull request
- ruff check and ruff format --check
- pytest with coverage and a 95% threshold
- Pinned dependencies and a pip cache

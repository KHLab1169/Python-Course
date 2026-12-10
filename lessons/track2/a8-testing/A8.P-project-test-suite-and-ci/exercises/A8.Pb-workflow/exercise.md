# Workflow

GitHub Actions running ruff, mypy and pytest across Python 3.11 to 3.13.

## Hints

- The workflow lives in .github/workflows/ci.yml. It needs a trigger (on: push and pull_request) and one job running on ubuntu-latest.
- A strategy.matrix with python-version: ["3.11", "3.12", "3.13"] runs the job once per version. Quote the versions: unquoted, 3.10 would become the number 3.1.
- Steps: actions/checkout, actions/setup-python with the matrix version, install the project and tools, then ruff, mypy and pytest. Each step fails the job if its command exits non-zero.

## Explanation

Every push and pull request now runs lint, type checks and tests on three Python versions, so "works on my machine" problems surface before merging. fail-fast: false lets every version report instead of cancelling the rest at the first failure, which shows whether a problem is version-specific. Installing with pip install -e . tests the package the way users install it, catching missing dependencies in pyproject.toml.

## Checklist

- GitHub Actions running ruff, mypy and pytest across Python 3.11 to 3.13

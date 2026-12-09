# Run the suite in GitHub Actions

Write .github/workflows/tests.yml that sets up Python, installs your requirements and Chromium, runs pytest on every push and pull request, and uploads test-results/ when a test fails.

## Hints

- Three setup steps before pytest: actions/checkout, actions/setup-python, then pip install -r requirements.txt.
- python -m playwright install --with-deps chromium installs the browser and the Linux libraries it needs on the runner.
- Add a last step with if: failure() that uses actions/upload-artifact on test-results/, so the traces are there to download when something breaks.

## Explanation

Installing only Chromium keeps the job fast; add Firefox and WebKit in a matrix once the suite is stable. Uploading test-results/ only on failure means every red build arrives with its traces attached. timeout-minutes guards against a hung browser using your free CI minutes.

## Checklist

- Write .github/workflows/tests.yml that sets up Python, installs your requirements and Chromium, runs pytest on every push and pull request, and uploads test-results/ when a test fails

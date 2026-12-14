# CI and artifacts

Write a GitHub Actions workflow that runs the suite headless on every push and pull request, and uploads the artifacts folder (screenshots and HTML) only when the tests fail, kept for a week. Add a weekly scheduled run that also runs the browser tests in Firefox.

## Hints

- ubuntu-latest already has Chrome and Firefox installed; Selenium Manager downloads the matching drivers.
- actions/upload-artifact with if: failure() runs only when an earlier step failed; retention-days: 7 keeps it a week.
- on: schedule: - cron: "0 6 * * 1" runs every Monday at 06:00 UTC. Pass the browser to the driver fixture through an environment variable, such as BROWSER=firefox.

## Explanation

Every push gets a headless Chrome run, and a failure leaves screenshots and HTML to download instead of a bare traceback. The weekly Firefox run catches browser-specific problems without slowing every push. Reading the browser from an environment variable keeps the tests themselves unaware of which browser runs them.

## Checklist

- Runs on push and pull request, headless
- Uploads artifacts/ only on failure, kept for seven days
- A weekly scheduled run also uses Firefox
- The browser is chosen through an environment variable, not by editing tests

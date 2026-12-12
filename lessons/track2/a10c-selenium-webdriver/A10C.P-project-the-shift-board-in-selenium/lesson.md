# Project: the shift board in Selenium

Test A10B's restaurant shift board again, this time with Selenium: plan what the browser tests should cover and what belongs to faster API and unit tests, build the suite with a page object, explicit waits and failure artifacts, and run it headless in CI with the artifacts uploaded when something fails.

## Idea

The project tests the same app as A10B.P, so you can compare the two suites directly. The app's rules are unchanged: shifts can't overlap for one person on one day (back-to-back is fine), a shift must end after it starts, and tips are split by hours worked to the exact cent.

**Plan the layers again.** Browser tests are the slowest and most fragile layer in either tool, and in Selenium they cost more to write, because every page change needs a wait. So keep the browser for what only a browser shows: the form works, errors appear where people see them, the schedule and the tip split are displayed, and user input is shown as text. Check the many rule variations (every overlap boundary, every awkward amount) through the API with plain HTTP requests, which the suite can do in the same pytest run.

**The page object carries the hard parts.** The day is a `<select>`, the times are `<input type="time">` fields whose typing rules depend on the browser's locale, and both forms load a new page. `ShiftBoardPage` hides all three: `Select` for the day, JavaScript for the times, and a wait for the old page to go stale after each submit.

**CI must leave evidence.** A headless run on a CI machine can only be understood from what it leaves behind, so the failure hook from A10C.3 writes screenshots and HTML, and the workflow uploads that folder when the job fails.

## How

- Pa: a test plan: what each layer (unit, API, browser) checks, and why; the browser tests listed by name.
- Pb: `conftest.py` (server, fresh board, driver, failure hook), `ShiftBoardPage`, browser tests, and API tests with `urllib.request`.
- Pb: seed shifts through `POST /api/shifts` when a test is about displaying them, not entering them.
- Pc: GitHub Actions: Chrome is already installed on `ubuntu-latest`; run pytest headless and upload `artifacts/` with `actions/upload-artifact` when the job fails.

## Common mistakes

**Testing every rule through the browser.** The suite becomes slow, and Selenium's extra waits make it fragile. One browser test per behaviour; the variations go to the API.

**Typing into time inputs.** It passes on your machine and fails on CI with another locale. Set the value in the page object.

**No artifacts from CI.** A red headless run with only a traceback costs an hour of guessing. Upload screenshots and HTML on failure.

## Key points

- Same app, same plan: browser for what users see, API for the rule variations.
- The page object handles selects, time inputs and waits.
- Seed data through the API, test behaviour through the browser.
- CI runs headless and uploads artifacts when a test fails.

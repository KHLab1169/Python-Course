# Build the suite

Build the suite from your plan: conftest.py with the server, a fresh board, a headless driver and the failure hook; ShiftBoardPage; the browser tests from your plan; and API tests for the rule variations, as parametrized tables. Seed shifts through the API whenever a test is about showing them rather than entering them.

## Hints

- Start from the worked example: its page object already handles the select, the time inputs and the waits.
- An API helper that returns (status, body) keeps the tables short: urllib raises HTTPError for 4xx answers, and the error object has .code and .read().
- For the escaping test, add a shift for an employee called <script>alert(1)</script>: the schedule must show those characters, and the page must contain no script element from it.

## Explanation

The browser tests now cover what a person sees, with the waits and locators in one class, while the API tables check every boundary of the rules in a fraction of the time. Seeding through the API keeps each browser test focused on one behaviour. The failure hook means a red run in CI comes with a screenshot and the page's HTML.

## Checklist

- conftest.py: server, fresh board for every test, headless driver, failure artifacts
- ShiftBoardPage handles the select, the time inputs and the waits
- The browser tests from your plan pass, with no sleeps and no locators in the tests
- API tests cover the overlap and tip boundaries as parametrized tables with ids
- Employee names are shown as text

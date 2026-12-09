# Project: test a restaurant shift board

Plan and build a full suite for a small restaurant app: shifts with validation and overlap rules, and a tip split by hours that must never lose or invent a cent. Rank the risks first, then pick a test layer for each one, write API and browser tests, and finish with CI.

## Idea

The project is a complete test suite for a small restaurant **shift board** app: managers add shifts (employee, day, start, end) and split the night's tips by hours worked. The app has real rules worth testing: an employee is required, the day must be valid, a shift must end after it starts, an employee cannot work two overlapping shifts (409 Conflict), and the tip split must **never lose or invent a cent**: the shares must add up exactly to the total.

Plan before coding. List the **rules** and, for each one, choose the cheapest level that proves it: pure functions (overlap detection, tip split) get unit tests and a property-based test; the JSON API gets status-code and message tests; the browser gets the main **journeys** (add a shift and see it on the board, see the error for an overlap, split tips and see the shares). Write the plan as a table in the README: it shows a reviewer the thinking behind the suite.

Then build it with everything from the module: a live-server fixture, an autouse reset, page objects, API seeding, traces on failure, and a CI workflow. Pay special attention to the **boundaries**: back-to-back shifts (one ends at 17:00, the next starts at 17:00) must be allowed, while one minute of overlap must be refused; a tip of one cent among three people must still sum exactly.

## How

- Rules table: rule → level (unit, API, UI) → test names.
- Unit and property tests for `overlaps()` and `split_tips()`.
- API tests: 201, 400 messages, 409 overlap; boundary cases in a parametrize table.
- UI journeys through a `ShiftBoardPage` page object; seed through the API.
- Traces on failure, CI workflow, README with the plan and how to run it.

## Common mistakes

**Testing everything through the browser.** The suite becomes slow and flaky. Push rules down to unit and API tests.

**Missing boundary cases.** Back-to-back shifts and one-cent tips are where real bugs hide.

**No written plan.** Reviewers cannot see what is covered. Put the rules table in the README.

## Key points

- Plan: each rule tested at the cheapest level that proves it.
- Pin down boundaries with parametrized tables; guard money with property tests.
- Journeys in the browser with page objects and API-seeded data.
- Traces, CI and a README with the plan make it portfolio-ready.

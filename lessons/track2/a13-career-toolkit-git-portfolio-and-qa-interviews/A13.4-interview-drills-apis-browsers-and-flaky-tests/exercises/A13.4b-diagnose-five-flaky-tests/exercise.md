# Diagnose five flaky tests

For each scenario, name the most likely cause, how you would prove it, and the fix: 1. A Playwright test fails about 1 run in 20 on CI, never locally, at a click right after navigation. 2. A test passes alone but fails when the whole suite runs. 3. A date test fails every night between 19:00 and midnight local time. 4. An API test fails when a teammate's test runs at the same moment on the shared staging environment. 5. A test that checks search results fails when new data is added to the test database.

## Hints

- Ask what is different about the failing runs: timing (CI is slower), order (suite versus alone), time of day, shared environments, data.
- Prove a cause before fixing it: rerun 50 times, run in a different order, freeze the clock, use a fresh database.
- The fix removes the cause: wait for a state instead of sleeping, isolate state per test, use UTC and fixed clocks, unique test data per run.

## Explanation

Methodical diagnosis is what separates a senior tester from someone who adds retries until the build goes green.

## Checklist

- Each scenario names a likely cause
- Each scenario says how to prove the cause before fixing it
- No fix relies on longer sleeps or blind retries

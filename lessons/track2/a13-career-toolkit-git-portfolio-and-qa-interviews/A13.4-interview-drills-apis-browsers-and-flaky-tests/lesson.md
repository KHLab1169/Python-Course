# Interview drills: APIs, browsers and flaky tests

Explain waiting strategies and why fixed sleeps cause flakiness, write a polling helper you can test deterministically, check API responses against a contract, and diagnose flaky tests methodically.

## Idea

Two topics come up in almost every automation interview: **waiting** and **flakiness**. A test that sleeps for a fixed time before acting is wrong twice: too short when the system is slow (it fails), too long when it is fast (it wastes time). The correct approach is to **wait for a condition** with a timeout: poll until the element is visible, the response arrives or the row exists. Playwright's locators and web-first assertions (`expect(locator).to_have_text(...)`) do this automatically, which is why they are so much more reliable than `sleep`.

A **flaky** test passes and fails without any code change. The causes fall into a few families: timing (races with the page or with background work), shared state and test order, environment (shared staging, network, CPU), time and time zones, and test data that changes. A senior answer is a method: confirm by rerunning, isolate (alone, in random order, frozen clock, fresh data), prove the cause, fix it; and if it cannot be fixed at once, quarantine it with an owner rather than retrying silently.

For **API testing**, interviewers expect you to go beyond the happy path: check the status code, the response body against a contract (schema), headers such as Location, and every error the API documents (400 or 422 for bad input, 401 without credentials, 403 or 404 for someone else's data, 409 for duplicates), plus idempotency for retried requests.

## How

- Never sleep for a fixed time; wait for a condition with a timeout.
- Playwright: locator actions and `expect(...)` assertions auto-wait.
- Flaky tests: confirm, isolate, prove the cause, fix or quarantine with an owner.
- Inject the clock to make time-dependent code testable.
- API tests: status, schema, headers, every documented error, idempotency.

## Common mistakes

**`sleep()` in tests.** It is both flaky and slow; wait for conditions instead.

**Retrying flaky tests silently.** It hides real bugs; quarantine with an owner and fix the cause.

**Happy-path-only API tests.** Most production bugs are in error handling and edge cases.

## Key points

- Wait for conditions, never for fixed times.
- Flakiness has a few causes; diagnose with a method.
- Inject clocks and data to make tests deterministic.
- Test APIs against their contract, including every error.

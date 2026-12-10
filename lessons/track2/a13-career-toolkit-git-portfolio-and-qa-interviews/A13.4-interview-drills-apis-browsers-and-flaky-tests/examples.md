# Examples for A13.4

## Worked example: Why fixed sleeps make tests flaky

The fixed half-second sleep is both too short (it fails whenever the page is slow) and too long (it wastes time when the page is fast). Polling until the condition holds, with a generous timeout, removes the flakiness and is faster on average. That is what Playwright's auto-waiting does for you.

## Example 1: Checking an API response against a small contract

The second response has three problems a happy-path test would miss: the wrong status (200 instead of 201 Created), an id sent as a string, and a missing field. The third leaks an internal debug field. Real projects use JSON Schema or Pydantic models generated from an OpenAPI spec, but the questions asked are the same.

## Example 2: Making a time-dependent check testable with an injected clock

At 21:30 in Toronto it is already 02:30 the next day in UTC, so a check that mixes local and UTC dates flips its answer every evening: the classic "fails only at night" flaky test. Passing `now` in makes each case testable at a fixed moment, and comparing in one time zone removes the bug.

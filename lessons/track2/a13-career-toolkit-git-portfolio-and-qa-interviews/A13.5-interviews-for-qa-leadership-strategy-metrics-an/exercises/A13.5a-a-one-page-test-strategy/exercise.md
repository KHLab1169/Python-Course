# A one-page test strategy

Write a one-page test strategy for a product you know (or the shift-planning app from module A12): what is in and out of scope, the risks you test first and why, the test levels and roughly how many tests at each, what runs on every pull request versus nightly, the environments and test data, the quality metrics you would report, and what would make you stop a release.

## Hints

- Start from risk: what would hurt users or the business most if it broke? Test that first and deepest.
- Use the test pyramid as a budget: many fast unit tests, fewer API tests, a handful of end-to-end journeys.
- End with explicit release criteria, so "can we ship?" has an agreed answer before the pressure starts.

## Explanation

A one-page strategy shows you can make trade-offs, which is the core of QA leadership.

## Checklist

- Scope and out-of-scope are explicit
- Risks are prioritised with a reason
- Test levels have rough numbers and a pipeline split
- Metrics and stop-the-release criteria are stated

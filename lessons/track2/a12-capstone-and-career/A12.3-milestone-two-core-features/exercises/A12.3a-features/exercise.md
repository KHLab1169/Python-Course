# Features

Implement the core of the spec one slice at a time.

## Hints

- Order the spec's features so each one is usable on its own, then build them one at a time all the way through: model, rule, endpoint, test. Merge each before starting the next.
- Express business rules as data plus a small pure function (a dict of allowed status transitions, a compute_stats function). Endpoints only translate between HTTP and those functions.
- Pick status codes for rule violations deliberately: 404 for a missing book, 409 for an action that conflicts with the book's current state, 422 for malformed input.

## Explanation

Each slice is complete and mergeable, so at any point you have a working product with fewer features rather than a half-built one with many. The transition table makes the rule readable at a glance and trivially testable. Using 409 for state conflicts and 422 for bad input lets clients tell 'you sent nonsense' from 'that is not allowed right now'.

## Checklist

- Implement the core of the spec one slice at a time
- Each feature is merged on its own, working all the way through, before the next starts
- Business rules are data plus small pure functions, such as a table of allowed status changes
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints

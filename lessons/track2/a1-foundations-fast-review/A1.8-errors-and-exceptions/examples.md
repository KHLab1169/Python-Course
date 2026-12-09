# Examples for A1.8

## Worked example: try, except, else, finally

else runs only when no exception happened, and finally runs every time. A custom exception is a two-line class, which lets callers catch your error specifically.

## Example 1: The four clauses in action

Each error type gets its own message. `else` only ran for "3/4", and `finally` ran every time, even when a `return` inside `except` or `else` was about to leave the function, which is why each "checked" line comes before its result.

## Example 2: Custom exceptions with details, and chaining

The custom exception carries a readable message and a `shortfall` attribute callers can use. `raise ... from error` translates a low-level error into one that makes sense for your program while keeping the original in `__cause__`, which a traceback shows as "The above exception was the direct cause...".

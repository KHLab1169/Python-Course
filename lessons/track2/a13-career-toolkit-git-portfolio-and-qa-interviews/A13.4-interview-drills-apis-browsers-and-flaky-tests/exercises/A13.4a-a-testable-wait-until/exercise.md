# A testable wait_until

Write wait_until(condition, timeout=5.0, interval=0.5, clock=time.monotonic, sleep=time.sleep), the polling helper behind every auto-waiting test tool.

Specification:
- Call condition(). If it returns something truthy, return that value itself (not True).
- Otherwise, if clock() minus the start time is at least timeout, raise TimeoutError with a message containing "after X s", where X is the timeout as given (for example "condition not met after 2 s").
- Otherwise call sleep(interval) and try again.
- Always use the clock and sleep you were given, never time.sleep directly, so tests can run with a fake clock in no time.
- If condition() raises an exception, let it propagate: hiding it would turn a bug into a mysterious timeout.

Example with a fake clock: a condition that becomes true at 1.2 s, with interval 0.5, is checked at 0, 0.5, 1.0 and 1.5 s, so sleep is called three times.

Edge cases: with timeout=2 and interval=0.5, a condition that is never true is tried exactly 5 times (at 0, 0.5, 1, 1.5 and 2 s) before the TimeoutError.

## Hints

- Record start = clock() once, then loop: call the condition, return its value if truthy.
- Check the deadline after a failed attempt, not before the first one, so a 2 s timeout with 0.5 s interval gives 5 attempts.
- Call the sleep parameter, never time.sleep, and do not wrap condition() in try/except.

## Explanation

Injecting the clock and sleep functions makes time controllable, so the tests run instantly and deterministically, which is the same reason Playwright and other tools are testable. Returning the condition's value lets callers use the result (the element, the rows) directly. Letting exceptions propagate keeps real bugs visible instead of turning them into timeouts.

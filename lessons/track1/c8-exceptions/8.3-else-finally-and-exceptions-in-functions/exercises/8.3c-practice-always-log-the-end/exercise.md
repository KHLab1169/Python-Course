# Practice: Always log the end

Write process(items, log) that adds up a list of numbers while recording what happens in the list log.

Specification:
- First append "start" to log.
- Add up the items and return the total.
- If an item is not a number, the resulting TypeError must reach the caller (do not catch it).
- Whatever happens, append "end" to log as the last thing, using finally.
- On success only, append f"total {total}" just before "end", using else.

Examples:
- process([1, 2, 3], log) returns 6 and log becomes ["start", "total 6", "end"]
- process([1, "x"], log) raises TypeError and log becomes ["start", "end"]

Edge cases: an empty list returns 0 and logs total 0.

## Hints

- Put the work in try; the success-only line goes in else; "end" goes in finally.
- finally runs even when the exception continues to the caller.
- You do not need an except clause at all if you only want cleanup.

## Explanation

finally guarantees cleanup whether the block succeeds, fails or returns, which is exactly what logging, closing files and releasing locks need. else keeps the success-only step out of the try block, so it cannot accidentally hide errors.

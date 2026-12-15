# Demo

A script that uses every utility and prints timing output.

## Hints

- Import utilz and configure logging so timed prints its messages.
- Exercise each utility once: decorate a function, retry a flaky one, time a block, change into a temp folder, chunk a range.
- Print a short line per utility so the output reads as a demo.

## Explanation

The demo shows every utility once with visible output, which is a quick smoke test as well as documentation. logging.basicConfig is what makes the timed messages appear. Without it, INFO messages are dropped by default.

## Checklist

- A script that uses every utility and prints timing output
- Every utility in the package is used once, with a line of output each
- logging is configured, so the timing messages appear
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints

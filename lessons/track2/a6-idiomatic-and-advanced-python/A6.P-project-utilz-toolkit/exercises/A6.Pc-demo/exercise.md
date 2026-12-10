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
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints

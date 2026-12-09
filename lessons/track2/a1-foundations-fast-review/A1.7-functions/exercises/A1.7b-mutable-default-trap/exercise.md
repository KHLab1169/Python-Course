# Mutable default trap

Reproduce the bug in def add(item, bucket=[]), explain the output in a comment, then fix it with None.

## Hints

- Call the buggy function twice without passing bucket and print the result each time.
- Default values are created once, when the def statement runs, not on every call.
- Use None as the default and create a fresh list inside the function when bucket is None.

## Explanation

Python evaluates default arguments once, at definition time, so a mutable default keeps state between calls. None is a safe sentinel because it is immutable and never a real bucket. The same trap applies to dicts and sets used as defaults.

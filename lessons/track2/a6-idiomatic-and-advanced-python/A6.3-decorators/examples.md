# Examples for A6.3

## Worked example: A decorator is a function that returns a function

wrapper closes over func, the same way counter closes over count. functools.wraps copies the name and docstring so the decorated function still looks like itself.

## Example 1: Timing and counting, with and without wraps

The wrapper passed every argument through, including keywords, and counted calls in an attribute. With `functools.wraps`, `greet` keeps its name and docstring; `farewell`, wrapped carelessly, now claims to be called "wrapper" with no documentation.

## Example 2: A decorator with arguments: retry

`retry(times=3, ...)` runs first and returns the real decorator, which then wraps `fetch`. Only the listed exception types trigger a retry; anything else (a bug) would pass straight through. The second function fails every time, so the decorator gives up with a clear message.

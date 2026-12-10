# Examples for 9.4

## Worked example: An iterator over powers of two

A for loop calls iter() on the object once, then next() again and again until StopIteration. An iterator produces one value at a time and remembers where it is, so it never needs to build the whole list. Once used up, it stays used up.

## Example 1: What a for loop does behind the scenes

Each `next` moves the position along. With a default, the end is reported without an error; without one, StopIteration is raised. The generator expression in the last lines is an iterator too: the second `list` is empty because the first one used it up.

## Example 2: An endless iterator, used safely

`__next__` never raises StopIteration, so the sequence is endless; the loop's `break` decides when to stop. The iterator keeps its state: the loop already took 144 (the value that triggered `break`), so `next(fib)` gives 233. `islice` takes just the first 10 values from a fresh iterator.

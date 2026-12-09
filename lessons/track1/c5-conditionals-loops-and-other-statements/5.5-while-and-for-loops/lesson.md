# while and for loops

Repeating with while, looping over sequences with for, range, and looping over a dictionary's keys and items.

## Idea

Loops repeat a block of code. Python has two kinds. A **while loop** repeats as long as a condition stays true: it checks the condition, runs the block, checks again, and so on. Use it when you do not know in advance how many times to repeat, for example "keep asking until the answer is valid". Something inside the loop must eventually make the condition false, or it runs forever.

A **for loop** goes through the items of a sequence (or anything you can loop over) one at a time, giving each item a name in turn: `for fruit in basket:`. Use it whenever you have a collection to process. It is the loop you will write most often, and it cannot accidentally run forever over a list.

`range` produces a sequence of numbers to loop over: `range(5)` gives 0 to 4, `range(1, 6)` gives 1 to 5, and `range(0, 10, 2)` counts in twos. Like slices, the end is not included. Looping over a dictionary gives its keys; `.items()` gives key and value together.

## How

- `while condition:` + block. Make sure the block changes something the condition depends on.
- `for item in sequence:` + block. Works on lists, tuples, strings, ranges, dictionaries, files and more.
- `range(stop)`, `range(start, stop)`, `range(start, stop, step)`: the stop value is excluded. A negative step counts down.
- `for key in d:` loops over keys; `for key, value in d.items():` over both.
- The loop variable keeps its last value after the loop ends.
- Press Ctrl+C to stop a program stuck in an endless loop.

## Common mistakes

**A while loop that never ends.** If nothing in the block changes the condition, it repeats forever. Check that each pass moves towards the end.

**Off by one with range.** `range(1, 10)` stops at 9. To include 10, write `range(1, 11)`.

**Changing a list while looping over it.** Removing items inside `for x in lst:` skips some. Loop over a copy or build a new list.

**Using `while` with a manual counter to walk a list.** `for item in items:` is shorter and cannot go out of range.

## Key points

- `while` repeats while a condition is true; `for` goes through each item of a collection.
- Prefer `for` when you have a collection; use `while` when the number of steps is unknown.
- `range(start, stop, step)` excludes `stop`.
- Loop over a dictionary's keys directly, or over `.items()` for both.

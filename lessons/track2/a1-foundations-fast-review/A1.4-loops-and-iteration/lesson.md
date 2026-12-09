# Loops and iteration

for, while, range, enumerate, zip, break, continue and the loop else clause.

## Idea

Python's `for` loop iterates over **any iterable**: lists, strings, dictionaries, files, ranges, generators. You rarely need indexes. When you do, `enumerate(items, start=1)` gives index and item together; to walk two sequences side by side, `zip(a, b)` pairs them up and stops at the shortest (`zip(a, b, strict=True)` raises instead if the lengths differ, which catches bugs). `range(start, stop, step)` produces numbers lazily, without building a list.

`while` loops run while a condition holds, which suits "until something happens" situations: reading until input ends, retrying until success. `break` leaves a loop early; `continue` skips to the next pass.

The unusual **loop `else`** clause runs only if the loop finished **without** `break`. It answers "did the search find anything?" without a flag variable: put the "found it" work before `break`, and the "not found" work in `else`. It reads best when you think of it as "no break".

Never change the length of a list while looping over it; loop over a copy (`for x in items[:]`) or build a new list.

## How

- `for i, x in enumerate(items, start=1):` instead of `range(len(items))`.
- `for a, b in zip(xs, ys, strict=True):` for parallel sequences of equal length.
- `for k, v in d.items():` for dictionaries.
- `while True:` with a `break` for loops whose exit is in the middle.
- `for ... else:` runs `else` only when the loop did not `break`.
- `reversed(seq)` and `sorted(seq)` loop backwards or in order without changing the data.

## Common mistakes

**`for i in range(len(items))` to get items.** Loop over the items, with `enumerate` if you need the index.

**Removing items from a list while iterating.** Elements get skipped. Build a new list or loop over a copy.

**Reading loop `else` as "if the loop did not run".** It means "if the loop did not break".

## Key points

- Loop over items directly; use `enumerate` and `zip` for indexes and pairs.
- `zip(strict=True)` catches length mismatches.
- `while` for loops that run until something happens; `break` and `continue` control flow.
- Loop `else` runs when no `break` happened.

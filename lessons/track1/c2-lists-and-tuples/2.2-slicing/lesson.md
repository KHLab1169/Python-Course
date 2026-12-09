# Slicing

Taking parts of a sequence with [start:end], leaving out either end, and using a step, including negative steps.

## Idea

A **slice** takes a part of a sequence and gives it back as a new sequence of the same kind. You write it as `seq[start:end]`. The result includes the item at `start` and stops **just before** `end`. So `"abcdefg"[2:5]` is `'cde'`: positions 2, 3 and 4.

The "up to but not including" rule seems odd at first, but it pays off. The length of a slice is simply `end - start`. And two slices that share a boundary fit together with nothing lost or repeated: `s[:3] + s[3:]` is always the whole of `s`. Picture the indices as marks between the items, and the slice as the part between two marks.

Either end can be left out: `s[:3]` means "from the start", `s[3:]` means "to the end", and `s[:]` is a copy of the whole thing. A third number adds a **step**: `s[::2]` takes every second item, and a negative step walks backwards, so `s[::-1]` reverses the sequence.

## How

- `s[start:end]` includes `start` and excludes `end`. Its length is `end - start`.
- Leave out `start` to begin at 0; leave out `end` to go to the end.
- Negative positions work in slices too: `s[-3:]` is the last three items.
- `s[start:end:step]` takes every `step`-th item. A negative step goes backwards: `s[::-1]` reverses.
- Slices never raise an IndexError: `s[2:100]` just stops at the end.
- Slicing a list gives a new list (a shallow copy); changing the slice does not change the original.

## Common mistakes

**Expecting the end item to be included.** `s[2:5]` has three items, positions 2 to 4. To include position 5, write `s[2:6]`.

**Using a slice when you want one item.** `s[0:1]` is a list with one item; `s[0]` is the item itself.

**Forgetting the step direction.** `s[5:1]` is empty. To go backwards from 5 to 2, write `s[5:1:-1]`.

## Key points

- `s[start:end]` includes `start`, excludes `end`, and has `end - start` items.
- Leaving out either end means "from the start" or "to the end"; `s[:]` is a copy.
- A step takes every n-th item; `s[::-1]` reverses.
- Slices never raise an IndexError and always give a new sequence.

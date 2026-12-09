# Sequences and indexing

What a sequence is, counting positions from 0, negative indices that count from the end, and indexing straight into a string.

## Idea

A **sequence** is an ordered collection of items: a list of names, the letters of a word, the days of a week. Python has several kinds (lists, tuples, strings, ranges), and they all share the same way of reaching an item: its position, called its **index**, written in square brackets.

Positions start at **0**, not 1. The first item is `x[0]`, the second `x[1]`. A helpful picture is a ruler: the index is the distance from the start, and the first item is zero steps away. The last item of a sequence with 5 items is therefore at index 4.

Python also counts from the end with **negative indices**: `x[-1]` is the last item, `x[-2]` the one before it. This saves you from writing `x[len(x) - 1]` and works whatever the length. Strings are sequences too, so `"hello"[1]` is `'e'`.

## How

- `seq[i]` gives the item at position `i`; the first position is 0.
- For a sequence of length `n`, valid indices run from `0` to `n - 1`, and from `-1` back to `-n`.
- `seq[-1]` is the last item, `seq[-2]` the second to last.
- An index outside the range raises an **IndexError**.
- `len(seq)` gives the number of items.
- Indexing a string gives a one-character string. Indexing a list gives the item itself, which can be any value, even another list.

## Common mistakes

**Thinking the first item is at 1.** `colours[1]` is the second colour. The first is `colours[0]`.

**Using `len(x)` as an index.** It is always one past the end and raises an IndexError. The last item is `x[-1]`.

**Forgetting that strings cannot be changed.** `word[0] = "J"` raises a TypeError. Build a new string instead: `"J" + word[1:]` (slicing with `[1:]`, next lesson, takes everything after the first character).

## Key points

- Indices start at 0; the last item is at `len(seq) - 1`, or simply `-1`.
- Negative indices count from the end.
- An index outside the sequence raises an IndexError.
- Strings, lists and tuples are all indexed the same way.

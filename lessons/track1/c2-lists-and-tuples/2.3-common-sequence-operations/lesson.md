# Common sequence operations

Joining sequences with +, repeating them with *, None and empty lists, checking membership with in, and len, min and max.

## Idea

All sequences share a small set of operations. `+` joins two sequences of the same kind into a new one. `*` repeats a sequence a number of times. `in` asks whether an item is in it, and gives back `True` or `False`. `len`, `min` and `max` tell you how many items there are and which is smallest and largest.

Because these work the same way on lists, tuples and strings, you learn them once. There is one difference worth knowing: for strings, `in` looks for a whole piece of text (`"cat" in "concatenate"` is `True`), while for a list it looks for one item that is equal (`"cat" in ["concatenate"]` is `False`).

**None** is Python's value for "nothing here yet". `[None] * 5` makes a list of five empty slots you can fill in later, and `[]` is an empty list. An empty sequence counts as false in an `if`, which you will use often.

## How

- `a + b` joins sequences of the same type: list + list, string + string. List + string raises a TypeError.
- `seq * n` repeats it `n` times. `[0] * 4` is `[0, 0, 0, 0]`.
- `x in seq` and `x not in seq` give `True` or `False`.
- `len(seq)`, `min(seq)`, `max(seq)`; `sum(numbers)` adds them up.
- `None` means "no value"; `[None] * n` makes placeholders; `[]` is empty.
- Empty sequences are falsy: `if items:` means "if there is at least one item".

## Common mistakes

**Repeating a list of lists with `*`.** `[[0] * 3] * 2` makes two references to the same inner list, so changing one row changes both. Use `[[0] * 3 for _ in range(2)]`.

**Using `in` on a string to find a word.** `"art" in "start"` is `True`. Split into words first if you need whole words: `"art" in "start".split()`.

**Calling `max` on an empty list.** It raises a ValueError. Check `if scores:` first, or use `max(scores, default=0)`.

## Key points

- `+` joins and `*` repeats sequences of the same type.
- `in` tests membership: a piece of text for strings, an equal item for lists and tuples.
- `len`, `min`, `max` and `sum` summarise a sequence.
- `None` means "no value"; empty sequences count as false.

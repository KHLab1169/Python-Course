# Assignment magic

Unpacking sequences into several variables, swapping two values, chained assignment, augmented assignment like +=, and starred unpacking.

## Idea

Assignment in Python can do more than give one name one value. **Unpacking** assigns several names at once from a sequence: `x, y = 3, 4` gives `x` the 3 and `y` the 4. The right-hand side is worked out **completely first**, then the values are handed out from left to right. That order is what makes the famous swap `a, b = b, a` work with no temporary variable.

A **starred** name collects whatever the other names do not take, as a list: `first, *rest = [1, 2, 3, 4]` makes `rest` equal to `[2, 3, 4]`. It can go at the start, the middle or the end, but only one name can have a star.

Two shortcuts round it off. **Chained assignment** `a = b = 0` gives both names the same value (the same object, which matters for lists). **Augmented assignment** like `total += price` is short for `total = total + price`, and works with every operator: `-=`, `*=`, `//=`, `%=` and so on.

## How

- `a, b, c = sequence` needs exactly as many names as values, or it raises a ValueError.
- The right side is fully evaluated before any name is assigned, so `a, b = b, a` swaps.
- `head, *tail = seq` and `*start, last = seq`: the starred name becomes a list (possibly empty).
- `a = b = value` gives both names the same object.
- `x += 1`, `x -= 2`, `x *= 3`, `s += "!"`: operate and assign in one step.
- Unpacking also works in `for` loops: `for name, age in pairs:`.

## Common mistakes

**Swapping in two steps.** `a = b` then `b = a` leaves both equal to the old `b`. Use `a, b = b, a`.

**Chaining with a list.** `a = b = []` shares one list. Use `a, b = [], []` for two separate lists.

**Two stars.** `*a, *b = items` is a SyntaxError; only one starred name is allowed.

**Using `+=` before the name exists.** `total += 1` needs `total = 0` first, or it raises a NameError.

## Key points

- `a, b = b, a` swaps because the right side is evaluated first.
- Unpacking needs matching counts, unless one name has a star to collect the rest.
- `a = b = value` shares one object; be careful with lists.
- `x += n` and its cousins update a variable in place of `x = x + n`.

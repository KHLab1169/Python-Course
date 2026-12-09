# Iteration helpers and breaking out

zip, enumerate, sorted and reversed, break and continue, the while True pattern, and else on loops.

## Idea

Several built-ins make loops shorter and clearer. **enumerate** gives each item together with its position, so you never need a separate counter: `for i, name in enumerate(names, start=1):`. **zip** walks two or more sequences side by side, pairing their items: `for name, score in zip(names, scores):`. **sorted** and **reversed** let you loop in a different order without changing the original list.

Two statements control a loop from the inside. **break** leaves the loop immediately; **continue** skips the rest of this pass and moves to the next item. A common pattern is `while True:` with a `break` when the job is done, which reads naturally for "keep asking until the input is valid".

Loops can have an **else** block, which runs only if the loop finished **without** hitting `break`. It answers the question "did the search find anything?" without a flag variable: break when you find it, and put the "not found" message in the `else`.

## How

- `enumerate(seq, start=0)` yields `(index, item)` pairs.
- `zip(a, b)` yields `(a_item, b_item)` pairs and stops at the shorter sequence.
- `sorted(seq)` and `reversed(seq)` loop in another order without changing `seq`.
- `break` exits the innermost loop; `continue` jumps to the next pass.
- `while True:` + `break` for loops that end from the inside.
- `for ... else` / `while ... else`: the `else` runs only when the loop ended normally (no `break`).

## Common mistakes

**Keeping a manual counter.** `i = 0 ... i += 1` beside a for loop is what `enumerate` does for you.

**Expecting zip to pad the shorter list.** It stops at the shortest. Use `itertools.zip_longest` if you need padding.

**Indenting the loop's else under the if.** The `else` of a loop must line up with `for` or `while`, not with the `if` inside.

**break in a nested loop.** It only leaves the inner loop. Put the loops in a function and use `return` to leave both.

## Key points

- `enumerate` gives positions, `zip` pairs sequences, `sorted` and `reversed` change the order.
- `break` leaves a loop; `continue` skips to the next pass.
- `while True:` with `break` suits loops that end from inside.
- A loop's `else` runs only if the loop did not `break`.

# Comparisons, logic and assertions

Comparison operators, chaining comparisons, is versus ==, in, comparing strings, and, or, not, short-circuit logic, and assert.

## Idea

Conditions are built from **comparisons**: `==` (equal), `!=` (not equal), `<`, `<=`, `>`, `>=`, and `in` for membership. Each one gives `True` or `False`. Python lets you **chain** them like in maths, so `0 <= x < 10` means "x is at least 0 and less than 10", which reads exactly as written.

To combine conditions, use `and` (both must be true), `or` (at least one must be true) and `not` (flips true and false). These are **short-circuit** operators: Python stops as soon as the answer is known. In `x != 0 and 10 / x > 2`, the division never runs when `x` is 0, which is a common way to guard against errors.

`==` and `is` are different questions. `==` asks "do these have the same value?"; `is` asks "are these the very same object?". Two separate lists with the same items are `==` but not `is`. Use `is` only to compare with `None` (`if result is None:`); use `==` for everything else. Finally, `assert condition, "message"` stops the program with an AssertionError if something you believe must be true is not, which catches bugs early.

## How

- `==`, `!=`, `<`, `<=`, `>`, `>=` compare values; strings compare alphabetically by character code.
- Chains: `a < b < c` means `a < b and b < c`.
- `and`: true only if both are true. `or`: true if either is. `not`: the opposite.
- Short-circuit: `and` stops at the first false value, `or` at the first true one. They return that value, not always a bool: `name or "anonymous"` gives a default.
- `is` / `is not` check identity; use them with `None`, `True` and `False` only.
- `assert check, "message"` raises an AssertionError when the check is false.

## Common mistakes

**Using `=` in a condition.** `if x = 5:` is a SyntaxError. Comparison is `==`.

**Writing `x == 1 or 2`.** That is always true, because `2` on its own is truthy. Write `x == 1 or x == 2`, or `x in (1, 2)`.

**Using `is` to compare numbers or strings.** It can seem to work for small values and then fail. Use `==`.

**Validating user input with `assert`.** Asserts can be switched off with `python -O`. Use `if` and raise a proper error for input checks; keep asserts for "this can't happen" bugs.

## Key points

- Comparisons give `True` or `False`, and can be chained: `0 <= x < 10`.
- `and`, `or` and `not` combine conditions and stop as soon as the answer is known.
- `==` compares values; `is` checks identity and is for `None`.
- `assert` documents and checks assumptions while you develop.

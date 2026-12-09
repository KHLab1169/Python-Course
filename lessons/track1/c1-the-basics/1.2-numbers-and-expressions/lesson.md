# Numbers and expressions

The arithmetic operators, the difference between / and //, the remainder operator %, powers with **, integers versus floating-point numbers, and hexadecimal, octal and binary literals.

## Idea

Python has two main kinds of number. **Integers** (`int`) are whole numbers such as `7`, `-3` or `1000000`, and they can be as big as you like. **Floating-point numbers** (`float`) have a decimal point, such as `2.5` or `0.1`. Most of the time Python picks the right one for you, but knowing the difference explains a few surprises.

The operators are the ones from school, plus three that programmers use all the time. `/` always gives a float, even for `8 / 2`. `//` is **floor division**: it divides and rounds down to a whole number. `%` is the **remainder** (also called modulo) after that whole-number division. Together they answer questions like "how many full boxes, and how many left over?". `**` raises to a power.

Floats are stored in binary, so most decimals are stored as a tiny approximation. That is why `0.1 + 0.2` shows `0.30000000000000004`. It is not a bug in Python: every language that uses standard floats does this. For money, round when you display, or use the `decimal` module you will meet later.

Comparisons ask a yes-or-no question about two values: `==` (equal), `!=` (not equal), `<`, `>`, `<=` and `>=`. The answer is a **boolean**, `True` or `False`: `7 > 3` is `True` and `2 + 2 == 5` is `False`. You can combine answers with `and` (both must be true), `or` (at least one must be true) and `not` (the opposite): `age >= 13 and age < 20` is `True` only for teenagers.

## How

- `+ - *` work as usual. `/` gives a float: `7 / 2` is `3.5`.
- `//` divides and rounds **down**: `7 // 2` is `3`, and `-7 // 2` is `-4` (down means towards minus infinity).
- `%` gives what is left: `7 % 2` is `1`. Always `(a // b) * b + a % b == a`.
- `**` is a power: `2 ** 10` is `1024`. It is done before `*` and `/`, which are done before `+` and `-`. Use brackets when in doubt.
- Mixing an int and a float gives a float: `3 + 0.5` is `3.5`.
- Literals can be written in other bases: `0x` for hexadecimal, `0o` for octal, `0b` for binary. `hex()`, `oct()` and `bin()` go the other way.
- Long numbers can use underscores for readability: `1_000_000` is one million.
- Compare with `==`, `!=`, `<`, `>`, `<=`, `>=`; combine with `and`, `or`, `not`. Each gives `True` or `False`.

## Common mistakes

**Using `/` when you need a whole number.** `10 / 2` is `5.0`, a float. If you need an int (for a count or an index), use `//`.

**Expecting `//` to round towards zero.** `-7 // 2` is `-4`, not `-3`. If you want to cut off the decimals, use `int(-7 / 2)`.

**Comparing floats with `==`.** `0.1 + 0.2 == 0.3` is `False`. Compare with a tolerance (`abs(a - b) < 1e-9`) or use `math.isclose`.

**Writing 1,000 for a thousand.** `1,000` makes a pair of two numbers. Write `1000` or `1_000`.

## Key points

- `/` always gives a float; `//` rounds down to a whole number; `%` is what is left over.
- `**` is power and is done first; use brackets to make the order obvious.
- Floats are close approximations, so `0.1 + 0.2` is not exactly `0.3`.
- `0x`, `0o` and `0b` write numbers in hex, octal and binary; `_` in a number is just for readability.

## Figures

14 marbles: three full bags of 4 and 2 left over. 14 // 4 is 3 and 14 % 4 is 2.

Seconds split into full minutes with // 60 and seconds left with % 60, for 61, 59, 125 and 180.

3661 seconds: 3661 // 3600 is 1 hour with 61 left over; 61 // 60 is 1 minute with 1 second left over.

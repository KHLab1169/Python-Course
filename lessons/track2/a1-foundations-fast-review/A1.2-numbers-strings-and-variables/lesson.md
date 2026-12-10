# Numbers, strings and variables

Numeric types, // and %, string methods, slicing, f-strings, and why strings are immutable.

## Idea

Python has three everyday number types. `int` is a whole number of any size (no overflow). `float` is a 64-bit binary floating-point number, so most decimals are approximations: `0.1 + 0.2` is `0.30000000000000004`. For money or exact decimals, use `decimal.Decimal`; for comparisons, use `math.isclose`. `/` always gives a float, `//` gives floor division and `%` the remainder, and both round **towards negative infinity**, so `-7 // 2` is `-4`.

Strings (`str`) are sequences of Unicode characters and are **immutable**: methods like `upper`, `strip` and `replace` return new strings and never change the original. Indexing and slicing use `s[start:stop:step]`, with negative indexes counting from the end and `stop` excluded.

**f-strings** are the standard way to format output. After the colon comes a **format spec**: width, alignment, thousands separators, decimal places and percentages, as in `f"{price:>10,.2f}"`. A trailing `=` (`f"{total=}"`) prints the expression and its value, handy for debugging.

A variable is a **name bound to an object**, not a box. Rebinding a name never changes the object it used to point to.

## How

- `/` true division (float), `//` floor division, `%` remainder, `**` power, `divmod(a, b)` both at once.
- Floats are approximate: `math.isclose(a, b)`; money: `Decimal("0.10")` (from strings).
- Slicing: `s[2:5]`, `s[-3:]`, `s[::-1]` reverses.
- Useful methods: `strip`, `split`, `join`, `replace`, `startswith`, `lower`, `casefold`, `count`, `find`.
- Format specs: `:,.2f` (thousands, 2 decimals), `:>10` (right-align), `:.1%`, `:08.3f`, `:x` (hex).
- `f"{x=}"` shows the expression and its value.

## Common mistakes

**Comparing floats with `==`.** Use `math.isclose`, or Decimal for money.

**Expecting string methods to change the string.** Assign the result: `s = s.strip()`.

**`Decimal(0.1)` instead of `Decimal("0.1")`.** The float's error is copied in. Build Decimals from strings.

## Key points

- `int` is unlimited; `float` is approximate; Decimal is exact for decimals.
- `//` and `%` round towards negative infinity.
- Strings are immutable; methods return new strings.
- f-string format specs control width, alignment, separators and precision.

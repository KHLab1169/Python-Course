# Format specifications

Field width, precision, alignment, padding characters, signs and thousands separators inside format specs.

## Idea

The part after the colon in `{value:spec}` is a small language of its own, the **format specification**. It controls how wide the result is, how it lines up, how many decimals to show, and how to write signs and large numbers. With it you can print tidy tables and reports without counting spaces by hand.

The pieces always come in the same order, all optional: **fill** and **align**, **sign**, **width**, **thousands separator**, **precision**, then **type**. You rarely need more than two or three at once. `{price:>8.2f}` reads as "right-align in 8 characters, 2 decimals, fixed-point". `{name:<12}` means "left-align in 12 characters".

Alignment uses `<` (left), `>` (right) and `^` (centre). Numbers line up on the right by default and text on the left, which matches how tables are usually read. Any character before the alignment sign becomes the padding: `{title:*^20}` centres the title in a row of stars.

## How

- Order: `[fill][align][sign][width][,][.precision][type]`.
- Align: `<` left, `>` right, `^` centre. Fill: any one character before it, such as `-` or `0`.
- Width: the minimum number of characters; longer values are never cut.
- `.2f` two decimals; `.1%` percentage with one decimal (multiplies by 100); `e` scientific notation.
- `,` or `_` adds thousands separators: `{1234567:,}` is `1,234,567`.
- `+` always shows a sign; `06` pads with zeros to width 6; `x`, `o` and `b` show hex, octal and binary.

## Common mistakes

**Putting the pieces in the wrong order.** `{x:.2f>8}` is an error. Width and alignment come before precision: `{x:>8.2f}`.

**Using `%` on a value that is already a percentage.** `{87:.0%}` shows `8700%`. Divide by 100 first, or just write `{87}%`.

**Expecting a width to cut long text.** It only pads. Slice the text first if you need a fixed maximum: `f"{name[:10]:<10}"`.

## Key points

- After the colon: fill, align, sign, width, separator, precision, type, in that order.
- `<`, `>` and `^` align; a character before them is the padding.
- `.2f`, `.1%`, `,` and `+` cover most number formatting.
- Widths make columns line up; they never shorten values.

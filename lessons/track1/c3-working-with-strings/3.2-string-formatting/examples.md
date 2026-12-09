# Examples for 3.2

## Worked example: Three ways to build a string from values

All three lines print the same thing. f-strings are the modern choice because the values sit right where they appear. :.1f means show one digit after the decimal point.

## Example 1: A receipt with f-strings

`:.2f` always shows two decimal places, which is what prices need. Method calls and arithmetic work inside the brackets. `{total=}` is a quick debugging aid, and doubled brackets print a single one.

## Example 2: The same sentence in three styles

All four lines produce the same text. `format` shines when the template is stored separately from the values, as in the last two lines.

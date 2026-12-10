# Examples for 3.3

## Worked example: Width, alignment and precision

After the colon, < > and ^ align left, right and centre inside a width, a leading 0 pads with zeros, a comma adds thousands separators, % shows a percentage and + always shows the sign. A character before the alignment symbol is used as padding.

## Example 1: A tidy price table

Every row uses the same widths, so the columns line up whatever the item names are. Text is left-aligned and prices right-aligned with two decimals, the way a receipt looks. (Chapter 5's loops will print rows like these from a list.)

## Example 2: Signs, separators, percentages and padding

`,` groups thousands, `%` turns 0.125 into 12.5%, `+` forces a sign, `03` pads with zeros and `08b` writes 5 as eight binary digits. A width is a minimum, so long text is never cut.

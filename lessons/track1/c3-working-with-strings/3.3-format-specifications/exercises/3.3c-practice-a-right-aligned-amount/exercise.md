# Practice: A right-aligned amount

Write a program that reads a number and prints it right-aligned in a field 15 characters wide, with thousands separators and 2 decimals.

Input: one line with a number.

Output: the formatted number, exactly 15 characters wide.

Examples:
- input 1234567.891 → output    1,234,567.89 (3 spaces in front)
- input 5 → output           5.00 (11 spaces in front)

Edge cases: negative numbers keep their sign: -9876.5 prints      -9,876.50.

## Hints

- The format spec goes after a colon: {value:...}.
- > aligns right, 15 is the width, a comma adds separators and .2f gives two decimals.
- The order inside the spec is alignment, width, comma, precision: >15,.2f

## Explanation

One format spec handles alignment, width, grouping and precision together. Right-aligned numbers with the same number of decimals line up in columns, which is why reports use them.

# Price table

Print a table of three items and prices with names left-aligned in 12 characters and prices right-aligned with 2 decimals.

## Hints

- {name:<12} puts the name on the left of a 12-character field.
- {price:>8.2f} right-aligns the price in 8 characters with 2 decimals.
- Print a header line with the same widths so the columns line up.

## Explanation

Fixed widths make every row take the same amount of space, so the prices line up on the decimal point. Mixing widths between the header and the rows is the usual reason a table looks crooked. Chapter 5 shows how to print many rows with a loop instead of one line each.

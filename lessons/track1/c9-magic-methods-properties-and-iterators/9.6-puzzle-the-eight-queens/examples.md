# Examples for 9.6

## Worked example: Representing a board as a tuple

There is exactly one queen per row, so the whole board fits in a tuple of column numbers. That small representation is what makes the recursive solution short: placing a queen means adding one number to the end of the tuple.

## Example 1: Checking conflicts on a small board

Column 0 is the only safe square in row 2: column 1 shares a column with row 0, column 2 is diagonal to row 1's queen, and column 3 shares a column with row 1.

## Example 2: The full solver with a recursive generator

`queens` tries only safe columns, so most of the 16 million ways to put one queen in each row are never explored. `next` stops after the first solution; `sum(1 for _ in ...)` counts all of them (92 for the full board).

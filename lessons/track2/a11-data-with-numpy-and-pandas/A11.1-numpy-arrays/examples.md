# Examples for A11.1

## Worked example: Whole-array operations instead of loops

There is no loop anywhere: each expression works on the whole array at once, in compiled code. axis picks the direction: axis=0 collapses rows (one result per column), axis=1 collapses columns (one result per row).

## Example 1: Vectorised maths, masks and axes

One expression handles every value: `mean(axis=1)` averages each row (city), `argmax(axis=0)` finds the warmest row in each column (day), and summing a boolean array counts the True values. No Python loops were needed.

## Example 2: Broadcasting, views, and the speed difference

Subtracting a `(2, 1)` column from a `(2, 3)` table stretched the column across each row, so every city was compared with its own average. Changing the slice changed the original array, because slices are views. The vectorised sum of squares matched the loop and ran far faster.

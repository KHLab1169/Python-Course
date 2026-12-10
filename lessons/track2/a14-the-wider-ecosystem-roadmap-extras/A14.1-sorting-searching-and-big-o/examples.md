# Examples for A14.1

## Worked example: Counting the steps: linear search, binary search and sorting

Linear search grows with n, so a thousand times more data means a thousand times more steps (O(n)). Binary search halves the range every step, so a million items need only 20 looks (O(log n)), but it needs sorted data, and sorting costs O(n log n). Sort once and search many times, and use bisect, which does the halving in C.

## Example 1: An accidental O(n²) and its O(n) fix

Both loops look the same, but `in` on a list is a linear scan, so the first version does roughly n²/2 comparisons. Changing one data structure turns it into O(n). This is the most common real-world Big-O bug, and spotting it is a favourite interview question.

## Example 2: Stable sorting by two keys, and bisect for lookups

Because the sort is stable, sorting by name and then by day gives day order with names alphabetical inside each day. `bisect_right` finds which band a value falls into with a binary search instead of a chain of `if` statements, which stays fast however many bands there are.

# Examples for 2.1

## Worked example: Counting positions from zero

The first item is at position 0, so a list of four items has positions 0 to 3. Negative positions count from the end: -1 is the last item. Asking for a position that does not exist raises an IndexError.

## Example 1: Positions from the front and from the back

The last valid index is 6, one less than the length. `week[-1]` and `week[len(week) - 1]` both reach Sunday, but the negative form is shorter and cannot be wrong. Asking for index 7 raises an IndexError.

## Example 2: Indexing strings and lists inside lists

`grid[1]` is the second inner list; adding `[2]` takes its third item. The last two lines peek ahead at a list comprehension, which takes the first letter of each name.

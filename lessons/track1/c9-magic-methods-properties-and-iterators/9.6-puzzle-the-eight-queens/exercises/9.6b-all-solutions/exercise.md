# All solutions

Write a recursive generator that yields every solution for n queens. Count the solutions for n = 8 and print one board neatly.

## Hints

- Base case: when len(state) == n, every row has a queen, so yield the state.
- Otherwise try every column x in range(n); when conflict(state, x) is False, recurse with state + (x,).
- Yield every solution the recursive call produces. Count with sum(1 for _ in queens(8)) and print the first with next(queens(8)).

## Explanation

The generator places one queen per row and only follows columns that are still safe, abandoning a branch as soon as it hits a dead end. Because it is a generator, next(queens(8)) stops after the first solution instead of searching all of them. A common mistake is changing state in place (for example with a list and append) and forgetting to undo it; building a new tuple with state + (x,) avoids that.

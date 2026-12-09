# Practice: Count the queens' solutions

Write count_solutions(n) that returns how many ways n queens can be placed on an n by n board so that no two attack each other, using a recursive generator.

Specification:
- A placement is a tuple of column numbers, one per row.
- Two queens attack each other if they share a column or a diagonal (the column distance equals the row distance).
- Generate the solutions with a recursive generator and count them.

Examples:
- count_solutions(4) returns 2
- count_solutions(6) returns 4
- count_solutions(8) returns 92

Edge cases: count_solutions(1) returns 1; count_solutions(2) and count_solutions(3) return 0.

## Hints

- A new queen in row len(state) conflicts if it shares a column or a diagonal with an earlier queen.
- The generator places one queen per row, recursing for the remaining rows.
- sum(1 for _ in queens(n)) counts without storing the solutions.

## Explanation

The diagonal test abs(c - col) == row - r is the heart of the puzzle; checking columns alone counts all permutations. Generating only safe placements prunes most of the search, so even 8 queens is quick.

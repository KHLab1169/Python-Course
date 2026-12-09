# Puzzle: the eight queens

A classic puzzle solved step by step with generators and recursion: place eight queens on a chessboard so that no two attack each other.

## Idea

The **eight queens puzzle** asks you to place eight queens on a chessboard so that no two attack each other: no two in the same row, column or diagonal. It is a classic exercise because it shows how to explore a huge number of possibilities without trying them all, a technique called **backtracking**.

The key is choosing a good representation. Because each row can hold only one queen, the board can be a tuple where position `i` holds the **column** of the queen in row `i`: `(1, 3, 0, 2)` means row 0 has its queen in column 1, and so on. Rows can then never clash, so only columns and diagonals need checking. Two queens are on the same diagonal when the distance between their columns equals the distance between their rows.

The solver places queens one row at a time. For each column in the next row, it checks whether a queen there would conflict with the ones already placed. If not, it places it and moves to the next row; if no column works, it gives up on that branch and **backtracks** to try the next option in the row above. Written as a recursive generator, it yields every complete solution it finds.

## How

- Represent the board as a tuple: `state[row] = column`.
- A new queen in column `col` (next row) conflicts if any placed queen has the same column or `abs(col - placed_col) == row_distance`.
- Recursive step: for each safe column, extend the state and recurse into the next row.
- Base case: when the state has as many queens as rows, yield the solution.
- Generators produce solutions one at a time, so you can stop after the first or count them all.

## Common mistakes

**Representing the board as an 8x8 grid of booleans.** It works, but needs far more checking. One column per row makes rows clash-free automatically.

**Forgetting the diagonal rule.** Same column is easy to see; diagonals need `abs(col_a - col_b) == abs(row_a - row_b)`.

**Building all solutions in a list when you need one.** A generator lets you take just the first with `next`.

## Key points

- Backtracking explores choices step by step and abandons branches as soon as they fail.
- A good representation (one column per row) removes whole classes of checks.
- A recursive generator yields each complete solution as it is found.
- `next(gen)` takes one solution; looping or `sum(1 for _ in gen)` handles all of them.

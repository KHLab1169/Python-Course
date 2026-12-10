# Practice: Multiplication table

Write a program that reads a number n and prints its multiplication table from 1 to 10, one line per row.

Input: one line with a whole number.

Output: ten lines such as 7 x 1 = 7, ending with 7 x 10 = 70.

Examples:
- input 7 → output 7 x 1 = 7 up to 7 x 10 = 70

Edge cases: 0 prints ten lines ending with 0 x 10 = 0.

## Hints

- range(1, 11) gives 1 to 10: the end is not included.
- print with several values separates them with spaces, which matches the format.
- Compute n * i inside the loop.

## Explanation

range stops before its end value, so the table needs range(1, 11). Off-by-one ranges are among the most common loop bugs, and the first and last rows are what the tests check.

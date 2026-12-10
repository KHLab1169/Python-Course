# Practice: Reformat a date

Write a program that reads a date written as YYYY-MM-DD and prints it as DD/MM/YYYY, using slices.

Input: one line such as 2026-11-20.

Output: the same date as 20/11/2026.

Examples:
- input 2026-11-20 → output 20/11/2026
- input 1999-01-05 → output 05/01/1999

Edge cases: keep leading zeros exactly as typed.

## Hints

- Positions 0 to 3 hold the year, 4 is a dash, 5 and 6 the month, 7 a dash, 8 and 9 the day.
- A slice [start:end] stops before end, so the year is date[:4].
- Join the parts with + and "/".

## Explanation

Slices take a range that stops before the end index, so date[5:7] is the two month characters. Working with the fixed positions of a known format is a quick, reliable technique.

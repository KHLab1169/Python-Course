# Practice: Join a date with sep

Write a program that reads a day, a month and a year, then prints them as year-month-day using print with sep.

Input: three lines: day, month, year.

Output: one line such as 2026-11-20.

Examples:
- 20, 11, 2026 print 2026-11-20
- 05, 01, 1999 print 1999-01-05

Edge cases: print the parts exactly as typed.

## Hints

- print(a, b, c, sep="-") puts a dash between the values instead of a space.
- Mind the order: year first, then month, then day.
- No conversion is needed: printing the text keeps leading zeros.

## Explanation

sep replaces the space print normally puts between values, so one call builds the date. Keeping the values as text preserves the leading zeros that int() would remove.

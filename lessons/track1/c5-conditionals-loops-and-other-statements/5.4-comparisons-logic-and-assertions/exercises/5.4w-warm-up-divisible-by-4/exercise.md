# Warm-up: Divisible by 4?

A warm-up for the next problem: test whether one number divides another with %.

Write a program that reads a year and prints True if it divides exactly by 4, otherwise False.

Input: one line with a whole number.

Output: True or False.

Examples:
- input 2024 → output True
- input 2023 → output False

Edge cases: 1900 prints True (it divides by 4, even though the next problem shows it is not a leap year).

## Hints

- % gives what is left over after division. When nothing is left over, the number divides exactly.
- So "year divides by 4" is year % 4 == 0. That comparison is already True or False.
- print(year % 4 == 0). Remember == compares, while = assigns.

## Explanation

year % 4 is 0, 1, 2 or 3, and only 0 means it divides exactly. The comparison gives a bool you can print or combine with and/or, which is exactly what the leap-year rule needs: divisible by 4, but not by 100 unless also by 400.

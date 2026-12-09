# Practice: Leap years

Write a program that reads a year and prints leap if it is a leap year, otherwise not leap. A year is a leap year if it is divisible by 4 but not by 100, unless it is also divisible by 400.

Input: one line with a whole number.

Output: leap or not leap.

Examples:
- input 2024 → output leap
- input 2026 → output not leap

Edge cases: 1900 prints not leap; 2000 prints leap.

## Hints

- % gives the remainder: year % 4 == 0 means divisible by 4.
- Combine the rule with and, or, and brackets to make the grouping clear.
- Test 1900 and 2000: they are the cases a simpler rule gets wrong.

## Explanation

The rule has three parts, and the century years are the boundary cases: 1900 is divisible by 4 but not a leap year, and 2000 is, because it is divisible by 400.

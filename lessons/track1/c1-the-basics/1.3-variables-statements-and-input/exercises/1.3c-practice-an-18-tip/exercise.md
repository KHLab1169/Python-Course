# Practice: An 18% tip

Write a program that reads a restaurant bill and prints an 18% tip, rounded to 2 decimal places with round().

Input: one line with the bill, which may have decimals.

Output: the tip, printed with print(round(tip, 2)), on the last line.

Examples:
- input 42.50 → output 7.65
- input 50 → output 9.0

Edge cases: a bill of 0 prints 0.0.

## Hints

- Use float() because bills have cents.
- 18% is 0.18 as a number.
- round(value, 2) keeps two decimals; Python prints 9.0, not 9.00, and that is what the tests expect.

## Explanation

float() accepts decimals, which int() would refuse. Rounding only at the end keeps full precision during the calculation. Formatting such as 9.00 comes in chapter 3.

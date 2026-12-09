# Weekly challenge: A receipt line

This challenge mixes chapter 3: string methods and format specifications.

Write a program that reads an item name and a price, then prints one tidy receipt line.

Specification:
- Remove spaces around the name and give each word a capital first letter.
- The name is left-aligned in a field 12 characters wide.
- The price follows, right-aligned in a field 8 characters wide, with 2 decimals.

Input: two lines, the name and the price (it may have decimals).

Output: the receipt line, for example Green Tea       3.50

Examples:
- "  green tea " and 3.5 print Green Tea       3.50
- "jam" and 12 print Jam            12.00

Edge cases: the price always shows two decimals, even for whole numbers.

## Hints

- strip() removes the outer spaces and title() capitalises each word.
- In an f-string, {name:<12} pads the name on the right to 12 characters.
- {price:>8.2f} right-aligns the price in 8 characters with two decimals.

## Explanation

Cleaning first and formatting last keeps the two jobs apart. Without strip(), the leading spaces would push the whole line right; without .2f, 12.0 would print instead of 12.00.

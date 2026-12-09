# Weekly challenge: Number summary

This challenge mixes chapter 5: while loops, if statements, break and a comprehension.

Write a program that reads whole numbers, one per line, until an empty line, then prints a summary.

Output: four lines: count:, total:, largest: and even: followed by a list of the even numbers in the order typed.

Examples:
- 3, 8, 9, 2 then an empty line print count: 4, total: 22, largest: 9, even: [8, 2]

Edge cases: an empty line straight away prints only no numbers. Negative numbers count too.

## Hints

- Loop with while True and break when input() returns an empty string.
- Collect the numbers in a list; len, sum and max then do most of the work.
- [n for n in numbers if n % 2 == 0] keeps the even ones. Check for an empty list before calling max().

## Explanation

Collecting first and summarising after keeps the loop tiny. The empty case needs its own branch because max() of an empty list raises ValueError.

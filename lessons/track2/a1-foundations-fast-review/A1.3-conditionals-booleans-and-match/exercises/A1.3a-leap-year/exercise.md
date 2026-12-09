# Leap year

Implement is_leap(year) with the full Gregorian rule. Test 1900, 2000, 2024 and 2100.

## Hints

- A year is a leap year if it is divisible by 4, except century years, which must also be divisible by 400.
- Use the % operator: year % 4 == 0 tests divisibility.
- One expression works: divisible by 4 and (not divisible by 100 or divisible by 400).

## Explanation

The parentheses matter: without them and binds tighter than or, and 1900 would wrongly count as a leap year. Returning the boolean expression directly is cleaner than an if that returns True or False.

# Leap year

Ask for a year and say whether it is a leap year: divisible by 4, except centuries, unless divisible by 400.

## Hints

- year % 4 == 0 is true when year divides evenly by 4.
- Check the most specific rule first: divisible by 400, then by 100, then by 4.
- 400 means leap, 100 means not leap, 4 means leap, anything else means not leap.

## Explanation

Checking the most specific rule first keeps each branch simple. If you test year % 4 first, 1900 would wrongly count as a leap year. Try 2000, 1900, 2024 and 2023 to check every branch.

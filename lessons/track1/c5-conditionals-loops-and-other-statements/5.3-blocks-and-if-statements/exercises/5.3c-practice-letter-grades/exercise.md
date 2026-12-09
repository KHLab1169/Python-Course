# Practice: Letter grades

Write a program that reads a score and prints its letter grade: A for 90 to 100, B for 80 to 89, C for 70 to 79, D for 60 to 69 and F below 60. Scores below 0 or above 100 print invalid.

Input: one line with a whole number.

Output: one letter, or the word invalid.

Examples:
- input 95 → output A
- input 80 → output B
- input 59 → output F

Edge cases: 100 prints A, 0 prints F, 101 and -1 print invalid.

## Hints

- Check the invalid range first, so later branches only see valid scores.
- Then go from the highest grade down with elif, using >=.
- Only the first true branch runs, so 95 stops at A.

## Explanation

Ordering the branches from the most specific (invalid) and then the highest grade down means each condition only needs a lower bound. Using > instead of >= is the off-by-one bug the boundary tests catch.

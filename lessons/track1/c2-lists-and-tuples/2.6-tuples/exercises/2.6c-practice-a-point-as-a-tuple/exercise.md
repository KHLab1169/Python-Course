# Practice: A point as a tuple

Write a program that reads x and y, stores them in a tuple, prints the tuple, then prints the distance from (0, 0) rounded to 2 decimals.

Input: two lines, x and y, both whole numbers.

Output: two lines: the tuple, then the distance.

Examples:
- 3 and 4 print (3, 4) and then 5.0
- 1 and 1 print (1, 1) and then 1.41

Edge cases: negative coordinates work: -6 and 8 print (-6, 8) and then 10.0.

## Hints

- Parentheses with a comma make a tuple: (x, y).
- The distance is the square root of x squared plus y squared.
- ** 0.5 takes a square root, and round(value, 2) keeps two decimals (lesson 1.3).

## Explanation

A tuple fits a point well: two values that belong together and should not change. Squaring before adding matters because negative coordinates would otherwise reduce the distance.

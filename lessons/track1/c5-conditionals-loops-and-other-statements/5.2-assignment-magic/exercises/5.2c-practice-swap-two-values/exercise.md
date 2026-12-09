# Practice: Swap two values

Write a program that reads two lines into a and b, swaps them with a single tuple assignment, and prints a and b on one line.

Input: two lines of text.

Output: one line: the new a, a space, the new b.

Examples:
- left and right print right left
- 1 and 2 print 2 1

Edge cases: equal values stay the same.

## Hints

- a, b = b, a evaluates the right side first, then assigns both names.
- No temporary variable is needed.
- print(a, b) separates them with a space.

## Explanation

Tuple assignment builds (b, a) before assigning anything, so neither value is lost. Two separate assignments would copy the same value into both names.

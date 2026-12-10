# Swap

Swap the values of two variables without a temporary variable.

## Hints

- Python can assign several names at once: a, b = 1, 2.
- The right-hand side is worked out completely before anything is assigned.
- Write a, b = b, a.

## Explanation

Because the right-hand side is evaluated first, nothing is overwritten too early. Writing a = b then b = a does not work: after the first line both names hold the same value.

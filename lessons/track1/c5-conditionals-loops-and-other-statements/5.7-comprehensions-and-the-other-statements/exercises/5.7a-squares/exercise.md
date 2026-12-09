# Squares

Use a list comprehension to make the squares of 1 to 10, then only the squares that are even.

## Hints

- A list comprehension looks like [expression for name in sequence].
- Use range(1, 11) for the numbers 1 to 10 and n * n as the expression.
- Add an if at the end to filter: [n * n for n in range(1, 11) if n * n % 2 == 0].

## Explanation

The comprehension does the same job as a for loop that appends to an empty list, in one line. The filtering if goes at the end, after the for. Writing range(10) instead of range(1, 11) would start at 0 and stop at 9.

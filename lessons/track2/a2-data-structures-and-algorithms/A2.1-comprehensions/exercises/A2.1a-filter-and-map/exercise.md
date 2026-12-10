# Filter and map

From 1 to 100, build the squares of numbers divisible by 3 in one comprehension, then as an equivalent loop.

## Hints

- The shape is [expression for item in iterable if condition].
- The expression is n * n, the iterable is range(1, 101), and the condition is n % 3 == 0.
- For the loop version, start with an empty list and append inside an if. Assert that both lists are equal.

## Explanation

A comprehension is the loop-plus-append pattern written as one expression, and reads well when the logic fits on one line. Remember range(1, 101) stops before 101. Once you need several statements or error handling, the plain loop is clearer.

# Coordinates

Store three (x, y) points as tuples in a list and print each one. Then add a line that tries to change one value, click Run and read the error. Before you submit, put # in front of that line so it becomes a comment: the error is the lesson, but it would stop the graded program.

## Hints

- A point can be written as (3, 4), and a list can hold several of them.
- points[1] gives the second point, and points[1][0] gives its x value.
- Try assigning a new value to points[1][0] and read the last line of the error.

## Explanation

The list can change, but each tuple inside it cannot, so changing one coordinate raises TypeError: 'tuple' object does not support item assignment. To move a point you replace the whole tuple: points[1] = (10, 4). Tuples suit values that belong together and should not change separately, like coordinates.

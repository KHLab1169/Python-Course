# Practice: Area of a circle

Write a program that reads a radius and prints the area of a circle with that radius, using math.pi, rounded to 2 decimal places.

Input: one line with the radius (it may have decimals).

Output: the area, printed with print(round(area, 2)).

Examples:
- input 3 → output 28.27
- input 0.5 → output 0.79

Edge cases: a radius of 0 prints 0.0.

## Hints

- import math at the top gives you math.pi.
- The area is pi times the radius squared: radius ** 2.
- Use math.pi, not 3.14: the tests expect the exact value rounded.

## Explanation

math.pi is far more precise than 3.14, which would give 28.26 instead of 28.27 for a radius of 3. ** 2 squares the radius; * 2 would compute part of the circumference instead.

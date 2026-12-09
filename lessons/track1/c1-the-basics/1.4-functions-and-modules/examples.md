# Examples for 1.4

## Worked example: Built-in functions and the math module

abs, round and pow are always available. Other tools live in modules that you import first: after import math you write math.floor, while from math import sqrt lets you write sqrt on its own. cmath works with complex numbers, so it can take the square root of a negative number, which math refuses to do.

## Example 1: Built-ins and the math module

`round(2.675, 2)` gives 2.67, not 2.68, because 2.675 is stored as a value slightly below it (the float issue from 1.2). Halves are rounded to the nearest even number, so both 7.5 and 8.5 round to 8. The last line is the area of a circle with radius 3.

## Example 2: Paint for a wall

`math.ceil` is the right choice here because 1.75 tins means you must buy 2. `round` is used only when showing numbers, so the calculation keeps full precision.

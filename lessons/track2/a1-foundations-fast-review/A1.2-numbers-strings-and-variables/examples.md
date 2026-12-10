# Examples for A1.2

## Worked example: Slicing, methods and format specs

String methods return new strings and never change the original. Floor division rounds toward negative infinity, so -17 // 5 is -4, not -3.

## Example 1: Division, rounding and float surprises

Floor division and remainder round towards negative infinity, which keeps `a == (a // b) * b + a % b` true. `round` uses banker's rounding (ties go to the even number), which surprises people who expect 3 for `round(2.5)`.

## Example 2: Immutability and format specs

`strip` and `title` returned a new string; `name` still has its spaces. Width and alignment line up the columns, and `share=` prints the expression with its value.

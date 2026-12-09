# Examples for 1.2

## Worked example: The arithmetic operators

/ always gives a float, // rounds down to a whole number (so -7 // 2 is -4), and % gives the remainder. 0.1 + 0.2 is not exactly 0.3 because computers store most decimals as close approximations. The last three lines are the number 16, 8 and 2 written in hexadecimal, octal and binary.

## Example 1: Boxes and leftovers with // and %

50 eggs fill 4 boxes of 12 with 2 left over, and the last line checks that the pieces add back up. 365 % 7 is 1, which is why a date moves one weekday later each year (two in a leap year).

## Example 2: Order of operations, floats and bases

`**` binds tighter than the minus sign, so `-2 ** 2` means `-(2 ** 2)`. Rounding only changes how the float is shown, not the tiny binary error inside it. `bin` and `hex` return text, which is why the results have quotes.

## Example 3: The same two questions, down a ladder: making change

Each step asks how many full ones fit (//) and keeps what is left (%). Only the leftover moves on to the next, smaller coin, which is why the variable left is reused. Hours, minutes and seconds work exactly the same way.

# Examples for 5.5

## Worked example: Repeating with while and for

Use while when you do not know in advance how many times to repeat, and for when you are going through a collection or a range. A while loop whose condition never becomes false runs forever; press Ctrl+C to stop it.

## Example 1: while for an unknown number of steps

Nobody knows the number of years in advance, so `while` keeps going until the goal is reached. The second loop follows the Collatz rule (halve even numbers, triple-and-add-one odd ones), which wanders a long way before reaching 1.

## Example 2: for over lists, ranges and dictionaries

A string loops character by character. `range(10, 0, -3)` counts down by 3 and stops before 0. `items()` hands over each name with its price, so the loop can print both and keep a total.

# Every other one

From a list of the numbers 1 to 10, use slices to get the even numbers, the odd numbers, and the list in reverse.

## Hints

- Start with numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].
- The even numbers sit at positions 1, 3, 5 and so on; the odd numbers at 0, 2, 4.
- A step of 2 takes every second item, and a step of -1 reverses the list.

## Explanation

A slice has three parts, start:end:step, and any of them can be left out. Slicing never changes the original list; it makes a new one. A common confusion is mixing up positions and values: the number 2 lives at position 1.

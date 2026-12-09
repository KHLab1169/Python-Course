# Practice: Pack the eggs

The first two lines are written for you: they read a number of eggs and a box size. (Lesson 1.3 explains input() and int(); for now, use the lines as they are.) Add the line that prints how many full boxes you can fill and how many eggs are left over.

Input: two lines, the number of eggs and then the box size, both whole numbers.

Output: one line in exactly this form: 4 boxes, 2 left over

Examples:
- 50 and 12 print 4 boxes, 2 left over
- 24 and 6 print 4 boxes, 0 left over

Edge cases: fewer eggs than one box (5 and 12) prints 0 boxes, 5 left over.

## Hints

- // gives the number of whole boxes; % gives what is left.
- print() with several values puts a space between them, which matches the format.
- Check 5 eggs and boxes of 12: 5 // 12 is 0 and 5 % 12 is 5.

## Explanation

Floor division and remainder are a pair: (eggs // size) * size + eggs % size always gives back the eggs you started with. Using / would print 4.166666 boxes, which you cannot fill.

# Find the first

Look through a list for the first number divisible by 7 and print it, using break. Use the loop's else to print a message when there is none.

## Hints

- Loop over the list and test each number with n % 7 == 0.
- When you find one, print it and use break to stop looking.
- Add an else: to the for loop (lined up with for, not with if). It runs only when the loop ended without break.

## Explanation

The else belongs to the for loop, not the if, so it must line up with for. It is the natural place for a 'not found' message. Without break, the loop would also report 63.

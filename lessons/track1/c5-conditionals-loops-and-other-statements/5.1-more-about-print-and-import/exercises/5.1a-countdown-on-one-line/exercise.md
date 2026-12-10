# Countdown on one line

Print the numbers 5 to 1 on one line separated by ' ... ' and finish with 'Liftoff!'.

## Hints

- print can take all five numbers at once: print(5, 4, 3, 2, 1).
- sep sets what goes between the values. end sets what goes after the last one instead of a newline.
- Use sep=' ... ' and end=' ... ' on the first print, then print('Liftoff!') on the next line of code.

## Explanation

Without end, the first print would finish with a newline and Liftoff! would land on the next line. A common mistake is putting sep and end before the values; keyword arguments go after them.

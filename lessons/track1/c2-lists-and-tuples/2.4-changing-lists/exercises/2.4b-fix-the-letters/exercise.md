# Fix the letters

Turn the string 'pyhton' into a list of letters, swap the two misplaced letters with one slice assignment so it reads p, y, t, h, o, n, and print the list.

## Hints

- list("pyhton") gives a list of six single letters.
- The h and t at positions 2 and 3 are in the wrong order; assign a new two-item list to that slice.
- Print the list after the change: it should read p, y, t, h, o, n.

## Explanation

Strings cannot be changed in place, so the usual trick is to turn the string into a list and change the list. Slice assignment fixes both letters at once. Lesson 3.4 shows join, which glues the letters back into one string.

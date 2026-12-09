# Examples for 10.4

## Worked example: Reading several files as one, and a set

fileinput is handy for scripts that should work on any number of files. Run with no file list, it reads the files named on the command line, or the keyboard if there are none.

## Example 1: Set operations

`&` finds people in both clubs, `-` those only in the Python club, `^` those in exactly one. Sets have no order, so `sorted` makes the output predictable. Turning a word into a set keeps each letter once.

## Example 2: A priority queue and a recent-history deque

Tasks come out in priority order however they were added. `nlargest` finds the top scores without sorting everything. The deque keeps only the last three pages; adding at the left pushed "weather" out of the right end, since it is full.

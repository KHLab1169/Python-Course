# Reverse arguments

Write a script that prints its command-line arguments in reverse order.

## Hints

- sys.argv is a list. The first item is the script's own name, so the real arguments start at position 1.
- Take a slice from position 1, then reverse it with .reverse() or a [::-1] slice.
- Join the words with spaces using " ".join(...) and print the result. Run it as python reverse.py one two three.

## Explanation

Every argument arrives as a string, even numbers, so convert with int() if you need arithmetic. Forgetting the [1:] slice is the most common slip: the script's own file name then ends up first in your output.

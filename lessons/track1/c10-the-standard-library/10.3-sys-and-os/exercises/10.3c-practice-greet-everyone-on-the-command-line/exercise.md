# Practice: Greet everyone on the command line

Write a program that greets every name given as a command-line argument, using sys.argv.

Specification:
- With no arguments, print usage: greet.py NAME... and exit with sys.exit(1).
- Otherwise print Hello, NAME! for each argument, one per line, then a last line with the count, such as 3 people greeted.

Examples:
- input greet.py Ada Ben → output Hello, Ada!, Hello, Ben!, 2 people greeted

Edge cases: one name prints 1 people greeted (keep it simple).

## Hints

- sys.argv[0] is the script name; the arguments are sys.argv[1:].
- Check for an empty list first and exit with sys.exit(1).
- An f-string builds each greeting.

## Explanation

sys.argv always starts with the script's own name, so the real arguments are a slice. Exiting with a non-zero status on bad usage lets shells and scripts detect the failure.

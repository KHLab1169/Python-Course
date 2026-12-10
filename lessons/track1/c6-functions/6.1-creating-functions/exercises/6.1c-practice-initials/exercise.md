# Practice: Initials

Write initials(full_name) that returns the initials of a name, each in upper case and followed by a full stop.

Specification:
- Words are separated by any amount of whitespace.
- Each word contributes its first letter, upper-cased, then a full stop.
- An empty or blank name returns an empty string.

Examples:
- initials("ada king lovelace") returns "A.K.L."
- initials("Grace Hopper") returns "G.H."

Edge cases: initials("  alan   turing ") returns "A.T."; initials("") returns "".

## Hints

- split() (lesson 3.4) with no argument handles any amount of whitespace and returns [] for a blank string.
- For each word take word[0].upper() and add a full stop.
- "".join(...) glues the pieces together (lesson 3.4); join of nothing is "".

## Explanation

split() without an argument never produces empty words, so the blank and extra-space cases need no special code. Returning the result (rather than printing it) is what makes the function testable and reusable.

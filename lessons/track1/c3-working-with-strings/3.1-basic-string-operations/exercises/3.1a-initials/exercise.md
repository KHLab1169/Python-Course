# Initials

Ask for a first and last name and print the initials in capitals, like K.R.

## Hints

- first[0] gives the first letter of the first name.
- "k".upper() gives "K". upper() is a string method; lesson 3.4 covers these properly.
- Join the pieces with +: first initial, ".", last initial, ".".

## Explanation

Indexing with [0] picks the first character, and upper() returns a capital version of it. The original names are not changed; a new string is built with +. If someone presses Enter without typing a name, first[0] fails with an IndexError, which chapter 5 will teach you to guard against.

# Examples for 3.4

## Worked example: Everyday string methods

Methods are functions that belong to a value and are called with a dot. split() with no argument splits on any run of spaces, while split("-") splits on dashes. find returns -1 when the text is not there. None of these change the original string; they return a new one.

## Example 1: Reading and rebuilding a line of data

Splitting on ", " gives the three fields, and unpacking names them. Splitting the name with no argument breaks it into words. `join` puts its separator between the pieces, and the last line swaps spaces for dashes.

## Example 2: Searching and replacing

`find` returns -1 when the text is missing, which `index` would turn into an error. `count` and `replace` work on any piece of text, even inside words, so "at" matches cat, sat and mat.

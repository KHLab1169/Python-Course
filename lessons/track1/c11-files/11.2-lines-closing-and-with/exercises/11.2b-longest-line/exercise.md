# Longest line

Find and print the longest line in a file and its length, using with.

## Hints

- readlines() gives you all lines in a list. Strip the newline from each one before measuring.
- max(lines, key=len) returns the longest item in a list.
- Print the line and len(line). If several lines tie, max returns the first one.

## Explanation

Stripping the newline first matters, otherwise every length is one too long. key=len tells max to compare lines by their length instead of alphabetically. For a huge file you would loop line by line instead of reading every line into a list.

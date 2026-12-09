# Practice: An order confirmation

Write a program that reads a name and a number of cups, stores them in a dictionary with the keys name and cups, and prints a confirmation with format_map.

Input: two lines, the name and the number of cups.

Output: one line in exactly this form: Ada ordered 3 cups.

Examples:
- Ada and 3 print Ada ordered 3 cups.
- Ben and 12 print Ben ordered 12 cups.

Edge cases: the number is printed as typed (no conversion needed).

## Hints

- Build the dictionary with the two input() calls as values.
- In the template, {name} and {cups} name the keys.
- Mind the full stop at the end of the sentence.

## Explanation

format_map fills each named placeholder from the dictionary, which keeps templates readable when there are many values. The output must match exactly, full stop included.

# Practice: A valid phone number?

Write a program that reads a phone number, removes spaces and dashes, and prints True if what remains is exactly 10 digits, otherwise False.

Input: one line of text.

Output: True or False.

Examples:
- input 514-555-0199 → output True
- input 514 555 0199 → output True
- input 555-0199 → output False

Edge cases: letters make it invalid (514-555-01a9 prints False); spaces around the number are fine.

## Hints

- replace() returns a new string; chain two calls to remove spaces and dashes.
- isdigit() is True only if every character is a digit.
- Combine the two conditions with and.

## Explanation

Cleaning the input first, then checking both the characters and the length, catches every invalid case in the examples. Checking only the length would accept letters.

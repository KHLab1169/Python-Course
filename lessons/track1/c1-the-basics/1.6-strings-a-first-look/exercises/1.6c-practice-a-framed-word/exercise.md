# Practice: A framed word

Write a program that reads a word and prints it inside a frame, then prints its length.

Input: one line of text.

Output: two lines. First the text between *** and ***, with one space on each side; then the number of characters in the text.

Examples:
- input Ada → output *** Ada *** and then 3
- input hello world → output *** hello world *** and then 11

Edge cases: spaces count as characters.

## Hints

- Join strings with +, remembering the spaces inside the quotes.
- len() counts every character, spaces included.
- Two print() calls give two lines.

## Explanation

+ joins strings exactly as written, so the spaces must be part of the literal "*** ". len() counts characters, not words.

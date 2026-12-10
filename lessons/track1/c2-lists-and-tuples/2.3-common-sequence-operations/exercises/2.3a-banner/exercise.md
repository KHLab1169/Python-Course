# Banner

Ask for a word and print it inside a box of * characters whose width fits the word, using string multiplication.

## Hints

- "*" * 10 gives a line of ten stars.
- The box needs to be the word's length plus some room: two stars and two spaces, so len(word) + 4.
- Print three lines: the top border, a middle line with '* ', the word and ' *', and the bottom border.

## Explanation

Multiplying a string by a number repeats it, so the border always matches the word's length. The middle line adds four characters around the word, which is why the width is len(word) + 4. If the border looks one or two characters off, count the characters added in the middle line again.

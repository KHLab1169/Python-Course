# First and last letter

Ask for a word and print its first and last letters using indexing, without using len().

## Hints

- A string is a sequence of characters, so you can index it like a list.
- The first character is at position 0.
- Position -1 always means the last item, whatever the length.

## Explanation

Negative indices count backwards from the end, so word[-1] works for words of any length. Without them you would need len(word) - 1, which is longer and easier to get wrong.

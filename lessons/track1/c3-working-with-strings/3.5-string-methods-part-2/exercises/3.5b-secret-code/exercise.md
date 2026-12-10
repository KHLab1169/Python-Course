# Secret code

Use str.maketrans and translate to swap vowels for numbers (a=4, e=3, i=1, o=0), then decode the result back.

## Hints

- str.maketrans("aeio", "4310") pairs each letter with the digit in the same position.
- Call translate with that table on your message to encode it.
- To decode, build a second table with the two arguments swapped.

## Explanation

maketrans pairs characters by position, so the two strings must be the same length. translate swaps every matching character in one pass. The decode step is not perfect: a message that already contained digits like 4 would come back with an extra a.

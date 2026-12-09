# Sort by length

Sort a list of words from shortest to longest, then from longest to shortest, using key=len.

## Hints

- sort accepts key=..., which says what to compare instead of the items themselves.
- len is a function, so key=len compares the lengths of the words.
- Add reverse=True to sort from longest to shortest.

## Explanation

key=len tells sort to call len on each word and sort by that number. Words with the same length keep their previous order, because Python's sort is stable. Note that you pass len without brackets: key=len() would try to call it with nothing and fail.

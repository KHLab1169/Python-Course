# Censor

Replace every occurrence of a banned word in a sentence with asterisks of the same length, ignoring upper or lower case.

## Hints

- "*" * len(banned) makes the right number of stars.
- replace finds exact matches only, so 'Darn' and 'darn' are different.
- Replace the lowercase, Title-case and UPPERCASE versions one after another by chaining replace calls.

## Explanation

replace returns a new string, so the calls can be chained one after another. This handles darn, Darn and DARN, but not unusual mixes like dArN; the re module in chapter 10 can ignore case completely. It would also censor the word inside longer words, which is fine for this exercise but worth knowing.

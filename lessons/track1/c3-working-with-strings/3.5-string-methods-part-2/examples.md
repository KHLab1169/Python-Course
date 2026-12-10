# Examples for 3.5

## Worked example: Cleaning and testing text

strip removes spaces (or the characters you name) from both ends; lstrip and rstrip do one side. The is-methods answer True or False about the whole string. maketrans builds a table of single-character swaps, and translate applies it.

## Example 1: Cleaning messy input

`strip().lower()` turns every variant of yes into the same text before comparing, and `in` checks it against the accepted answers. `repr` shows each raw value with its hidden spaces and newline, which makes the cleaning visible.

## Example 2: Checking and translating text

`isdigit` is false for "20.5" because the dot is not a digit, and for an empty string. `strip` with characters removes any mix of them from both ends. The translation table swaps accented vowels and deletes `!` and `?` in one step (the `¡` stays because it was not listed).

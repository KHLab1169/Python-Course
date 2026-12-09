# Examples for 1.3

## Worked example: Pay for a shift

input() always returns text, even when the user types digits, so the program converts it with float() before multiplying. The line pay = hours * rate is a statement: it does not show anything, it only stores the result under the name pay.

## Example 1: Ask, convert, calculate

The typed answers appear after each prompt. `age` holds the number 36, so `age + 1` works. The last line joins pieces of text with `+`, which is why the number has to go through `str()` first. Passing several values to `print` with commas avoids that step.

## Example 2: Text is not a number until you convert it

Multiplying a string repeats it, so `"7" * 3` is `'777'`. Adding a number to a string raises a TypeError because Python will not guess whether you meant to join text or add numbers.

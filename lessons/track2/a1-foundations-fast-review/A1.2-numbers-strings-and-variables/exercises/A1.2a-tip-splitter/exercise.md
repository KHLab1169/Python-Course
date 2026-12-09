# Tip splitter

Read a bill, a tip percentage and a party size. Print each person's share to two decimals with an f-string format spec.

## Hints

- input() always returns a string; convert the bill and tip with float() and the party size with int().
- The total with tip is bill * (1 + tip / 100). Divide that by the number of people.
- The format spec :.2f inside an f-string prints exactly two decimals, for example f"{share:.2f}".

## Explanation

Keeping the arithmetic in a function separates it from input handling, so you can check it with an assert. The :.2f spec only changes how the number is displayed, not its value. Rounded shares may not add up exactly to the total; a real app would give the leftover cent to one person.

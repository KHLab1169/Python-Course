# Examples for A1.3

## Worked example: Branches, chaining and truthiness

0 <= temp_c < 15 is a chained comparison, read the way you would in maths. or returns the first truthy operand, which makes it a handy default.

## Example 1: Truthiness and short-circuit values

`or` returned its first truthy operand, and `and` stopped at the falsy `0` without evaluating `1 / 0`, so no error. Notice the empty string name was replaced by "unnamed", which is usually but not always what you want.

## Example 2: Pattern matching on commands

Each case checks the shape of the word list and captures parts of it in one step. `|` gives alternatives, `as` names the matched part, `*more` collects the rest, and the guard `if more` separates "several items" from "one item". "go up" falls through to the catch-all.

# Examples for 2.3

## Worked example: Adding, repeating and checking sequences

+ joins two sequences and * repeats one. None means no value, so [None] * 3 makes a list with three empty slots. in answers True or False, and len, max and min work on lists and strings alike.

## Example 1: Membership and quick statistics

`sum(scores) / len(scores)` is the average. For a string, `in` finds a piece of text; for a list, it looks for an equal item, which is why the second result is `False`. The last line is a quick (incomplete) email check.

## Example 2: Joining, repeating and placeholders

Repeating `"-"` makes a quick divider line. `[None] * 4` reserves four seats, one of which is then filled. `[0]` is not empty (it holds one item), so it counts as true. Joining a list and a string raises a TypeError.

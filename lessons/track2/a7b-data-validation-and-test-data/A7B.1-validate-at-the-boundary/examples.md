# Examples for A7B.1

## Worked example: A dataclass that refuses bad data

The valid temperature was created normally. The others never existed: __post_init__ raised before the object could be used, with a message naming the field. Because the class is frozen, the valid reading can't be changed into an invalid one later either.

## Example 1: The bool trap and fullmatch

True passed the plain isinstance check, because bool is a subclass of int. re.match accepted a code with junk after it, because it only anchors at the start; fullmatch requires the whole string to match.

## Example 2: Every error at once

The function checked every field and collected the problems, so the person filling in the form sees all three at once instead of one per attempt.

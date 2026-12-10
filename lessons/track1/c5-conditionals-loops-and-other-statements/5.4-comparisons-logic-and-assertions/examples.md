# Examples for 5.4

## Worked example: Comparisons and logic

== asks whether two values are equal; is asks whether they are the very same object, which is mainly useful for None. and and or stop as soon as the answer is known, and or returns the first value that counts as true.

## Example 1: Chains, logic and short-circuits

The chain reads like "temp is between 18 and 24". With `x = 0`, `and` stops at the first false part, so the division by zero never happens. `or` returns the first truthy value, which gives a neat default for an empty name.

## Example 2: Same value or same object, and assert

`a` and `b` have equal values but are separate lists; `c` is another name for `a`. Capital letters sort before lower case, so "Zoo" comes first. The failed assert raises an AssertionError with its message, pointing straight at the broken assumption.

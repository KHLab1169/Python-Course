# Examples for 6.2

## Worked example: What a function can and cannot change

A parameter is a new name for the object passed in. Assigning to the name affects only the function, but changing a mutable object such as a list is visible to everyone who holds it.

## Example 1: Reassigning versus mutating

`reassign` only moved its own names, so `n` and `shopping` are unchanged. `mutate` called `append` on the shared list, so the caller's list grew.

## Example 2: Returning a new list, or changing the caller's list

`with_tax` builds and returns a new list, so `original` is untouched. `apply_tax` changes the items of the list it was given, and that list is the caller's own, so the change shows up outside. Both are useful; say in the docstring which one a function does.

# Examples for A6.6

## Worked example: Names point at objects

Assignment never copies. Mutating through any name is visible through all of them, while rebinding a name affects only that name.

## Example 1: Mutation versus rebinding, inside and outside functions

The function's `append` changed the caller's list, while its reassignment did not. The same `+=` behaves differently by type: for a tuple it builds a new object, so `b` still sees the old one; for a list it extends in place, so `y` sees the change. Two equal lists are still two separate objects.

## Example 2: Reference counts, cycles and the GIL in action

The count rose with each new name or container reference and fell when they were deleted. Two objects pointing at each other never reach zero on their own, so the cycle collector cleaned them up. Running pure-Python counting in two threads was not substantially faster than running it twice in a row, because the GIL lets one thread execute at a time (on the standard build).

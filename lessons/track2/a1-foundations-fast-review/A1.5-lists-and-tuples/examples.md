# Examples for A1.5

## Worked example: Aliases, copies and unpacking

Assignment never copies a list; it adds another name. Multiplying a list of lists repeats references to the same inner list.

## Example 1: The grid trap and the fix

`* 3` repeats the reference, not the list, so changing one row changed all three. The comprehension builds a new inner list on each pass. A shallow copy still shares the inner lists, so it saw "math" appear; the deep copy did not.

## Example 2: Unpacking in practice

Unpacking can collect the middle with `*`, swap without a temporary variable and reach into nested shapes. When the shape does not match, Python raises a ValueError instead of guessing.

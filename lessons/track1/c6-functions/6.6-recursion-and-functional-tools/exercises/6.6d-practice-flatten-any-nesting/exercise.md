# Practice: Flatten any nesting

Write flatten(items) that takes a list which may contain other lists, nested to any depth, and returns one flat list of all the non-list values in order. Use recursion.

Specification:
- Only lists count as nesting; strings, tuples and numbers are values.
- Return a new list.

Examples:
- flatten([1, [2, [3, 4]], 5]) returns [1, 2, 3, 4, 5]
- flatten([[], [[]]]) returns []

Edge cases: flatten(["ab", (1, 2)]) returns ["ab", (1, 2)]; flatten([]) returns [].

## Hints

- The base case is a value that is not a list: append it.
- For a list, call flatten on it and extend with the result.
- Check with type(item) == list, so strings and tuples are not taken apart.

## Explanation

Recursion matches the shape of the data: a nested list is a list of values and smaller nested lists. Checking specifically for lists keeps strings intact; treating anything iterable as nesting would split "ab" into letters.

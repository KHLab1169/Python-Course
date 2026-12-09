# Examples for A2.1

## Worked example: Four kinds of comprehension

The for clauses in a nested comprehension read in the same order as nested loops. Parentheses instead of brackets give a lazy generator, ideal when you only need to feed a function like sum().

## Example 1: Filter versus transform, and dict comprehensions

An `if` at the end filters; `if/else` at the front chooses a value for every item. The dict comprehension can transform values or even swap keys and values. The nested form flattens the grid, and a comprehension inside a comprehension transposes it.

## Example 2: Generator expressions save memory and stop early

The list holds a million numbers; the generator holds only its current position, yet `sum` gets the same total. `any` stopped as soon as it found 500, so 5000 and 50000 were never checked.

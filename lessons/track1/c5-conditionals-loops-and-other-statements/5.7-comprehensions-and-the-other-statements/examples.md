# Examples for 5.7

## Worked example: Comprehensions and a few small statements

A comprehension builds a list, set or dictionary from a loop in one expression. pass does nothing; it holds a place where Python needs a statement. eval runs a string as code, so never use it on text a user typed.

## Example 1: The loop and the comprehension side by side

The comprehension gives the same list as the four-line loop. The filtered version keeps cheap items only. The dictionary maps each price to whether it is at least 10, and the set of first letters drops the duplicate "a" (sets have no fixed order, so `sorted` shows it predictably).

## Example 2: pass, del and safe evaluation

`pass` lets the function exist before it does anything. `del` removes an item, then the name itself, after which using it raises a NameError. `ast.literal_eval` reads plain data from text but refuses anything that would run code, which `eval` would happily do.

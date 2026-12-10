# Examples for 4.3

## Worked example: The everyday dictionary methods

get gives back None (which the interpreter does not print) or your default instead of raising KeyError. setdefault adds the key only if it is missing. update replaces existing values rather than adding to them.

## Example 1: Grouping with setdefault and looping with items

`setdefault(person, [])` gives the existing list for that person, or creates an empty one and stores it, so `append` always has a list to work on. `items()` gives each key with its value. `get` with a default answers "how many?" without a KeyError.

## Example 2: Merging, popping and the copy trap

When both dictionaries have a key, the right-hand one wins. The shallow copy shares the members list, so Ben joined both teams. `deepcopy` gave `safe` its own list, so Cy joined only that one.

# Does it change?

Write one function that adds 1 to a number parameter and one that appends to a list parameter. Show which change is visible outside.

## Hints

- Write add_one(number) that does number = number + 1 and prints it.
- Write add_to_list(items) that calls items.append(...) and prints it.
- Call each one, then print the variables you passed in to see which one changed.

## Explanation

Numbers cannot be changed in place, so number + 1 makes a new number and only the local name moves to it. append changes the existing list, and the caller's name points to that same list. This is why functions that change lists should say so in their docstring.

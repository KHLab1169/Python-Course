# Shallow copy surprise

Copy a dictionary that holds a list, change the list in the copy and watch the original change. Fix it with copy.deepcopy.

## Hints

- Make a dictionary where one value is a list, such as {'name': 'Team A', 'members': ['Ana', 'Ben']}.
- Make shallow = original.copy(), append a name to shallow['members'], then print both dictionaries.
- Import copy and use copy.deepcopy(original) instead; changing the list in the deep copy leaves the original alone.

## Explanation

A shallow copy is a new dictionary whose values are the very same objects as in the original. Replacing a value is safe, but changing a shared list in place shows up in both. deepcopy copies everything inside as well, at the cost of more time and memory.

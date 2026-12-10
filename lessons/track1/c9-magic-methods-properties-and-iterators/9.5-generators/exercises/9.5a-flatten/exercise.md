# Flatten

Write a generator that flattens a nested list such as [1, [2, [3, 4]], 5].

## Hints

- Loop over the items. If an item is a list, it needs flattening too; otherwise yield it.
- For a nested list, call flatten on it recursively and yield every value that comes back.
- for sub in flatten(item): yield sub works, and yield from flatten(item) is the shorter way to write the same thing.

## Explanation

Each call to flatten handles one level, and the recursion takes care of any depth. Checking isinstance(item, list) matters: if you treated strings as nested too, a string's first character is itself a string, and the recursion would never end.

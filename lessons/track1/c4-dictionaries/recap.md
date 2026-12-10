# Recap: Dictionaries

## Summary

- A dictionary maps keys to values, so you look things up by name instead of by position.
- Keys must be values that cannot change (strings, numbers, tuples); values can be anything.
- in checks whether a key exists, and looking up a missing key raises KeyError.
- format_map fills a template's {placeholders} straight from a dictionary.
- get, setdefault, update, pop and items cover most everyday dictionary work.
- copy() is shallow: lists inside are shared until you use copy.deepcopy.

## Functions

| Call | What it does |
| --- | --- |
| dict(pairs or key=value) | Creates a dictionary from key-value pairs or keyword arguments. |
| d[key] | Gets the value for key; raises KeyError if it is missing. |
| key in d | True if key is one of the dictionary's keys. |
| del d[key] | Removes key and its value. |
| str.format_map(mapping) | Fills {name} placeholders with values from a dictionary. |
| d.get(key, default) | Returns the value, or default (None if not given) when key is missing. |
| d.setdefault(key, default) | Returns the value, adding key with default first if it is missing. |
| d.update(other) | Adds the keys of other, replacing existing values. |
| d.pop(key, default) | Removes key and returns its value. |
| d.popitem() | Removes and returns the most recently added (key, value) pair. |
| d.keys(), d.values(), d.items() | Views of the keys, the values, and (key, value) pairs. |
| dict.fromkeys(keys, value) | Makes a dictionary with the given keys all set to value. |
| d.copy() | Returns a shallow copy. |
| copy.deepcopy(obj) | Returns a copy with everything inside copied too. |
| d.clear() | Removes every item. |

## Next

Chapter 5 adds decisions and loops, so your programs can react to data and repeat work, including looping over dictionaries.

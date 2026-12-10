# Dictionary methods

clear, copy and deepcopy, fromkeys, get, items, keys, values, pop, popitem, setdefault and update.

## Idea

Dictionaries come with methods for the jobs you do all the time: reading a key that might be missing, looping over pairs, merging two dictionaries, and taking values out. Using them makes code shorter and avoids most KeyErrors.

The most useful is **get**: `d.get(key)` returns the value, or `None` if the key is missing, and `d.get(key, default)` returns your default instead. **setdefault** does the same lookup but also stores the default when the key is missing, which is handy for building lists of things per key. **items()** gives the key–value pairs, so `for name, age in ages.items():` loops over both at once.

Copying deserves care. `d.copy()` makes a **shallow** copy: a new dictionary, but the values are the same objects as before. If a value is a list, both dictionaries share that one list, so changing it through one shows in the other. `copy.deepcopy(d)` copies everything inside as well.

## How

- `get(k, default)` reads without a KeyError; `setdefault(k, default)` reads and stores the default if missing.
- `keys()`, `values()`, `items()` give live views; wrap in `list(...)` to keep a snapshot.
- `update(other)` copies pairs in, replacing existing values; `d | other` (3.9+) makes a merged new dictionary.
- `pop(k)` removes and returns a value (KeyError if missing, unless you give a default); `popitem()` removes the last added pair.
- `clear()` empties the dictionary; `dict.fromkeys(keys, value)` builds one with the same value for each key.
- `copy()` is shallow; `copy.deepcopy()` copies nested values too.

## Common mistakes

**Changing a dictionary while looping over it.** Adding or deleting keys during `for k in d:` raises a RuntimeError. Loop over `list(d)` instead.

**Expecting `copy()` to copy nested lists.** It does not; use `copy.deepcopy` when values are lists or dictionaries you will change.

**Using `dict.fromkeys(keys, [])`.** Every key shares the same list. Use `{k: [] for k in keys}`.

**Forgetting that `update` replaces.** It does not add numbers together; a key that exists simply gets the new value.

## Key points

- `get` and `setdefault` read keys that may be missing without a KeyError.
- `items()` loops over keys and values together.
- `update` and `|` merge, with the right-hand values winning.
- `copy()` is shallow; use `copy.deepcopy` for nested data.

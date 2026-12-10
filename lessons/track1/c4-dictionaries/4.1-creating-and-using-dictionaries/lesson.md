# Creating and using dictionaries

Why dictionaries exist, writing them with {} or dict(), adding, changing and deleting keys, checking for a key with in, and what can be a key.

## Idea

A list finds things by position, which is fine when order matters. But often you want to find things by **name**: a person's phone number, a product's price, a word's definition. Searching a list for those is slow and clumsy. A **dictionary** solves this: it stores **key–value pairs** and looks up a value directly from its key, the way you look up a word in a real dictionary.

You write a dictionary with curly brackets, a colon between each key and its value, and commas between pairs: `{"Ada": 36, "Ben": 28}`. `ages["Ada"]` gives `36`. Assigning to a key that does not exist yet adds it; assigning to one that does replaces its value. Each key appears only once.

Lookups are fast no matter how big the dictionary gets, because Python turns each key into a number (a **hash**) that points straight to where the value is stored. That is also why keys must be **immutable**: strings, numbers and tuples work as keys; lists do not. Since Python 3.7, dictionaries remember the order in which keys were added.

Asking for a key that isn't there raises a KeyError. `d.get(key, default)` asks safely instead: it gives the value when the key is there and `default` when it isn't, so `ages.get("Cy", 0)` gives `0` rather than an error.

## How

- Create: `{}` (empty), `{"a": 1, "b": 2}`, or `dict(a=1, b=2)`, or `dict([("a", 1), ("b", 2)])`.
- Read: `d[key]` gives the value and raises a **KeyError** if the key is missing.
- Add or change: `d[key] = value`. Delete: `del d[key]`.
- `key in d` checks for a key (not a value). `len(d)` counts pairs.
- Keys must be immutable (str, int, float, or a tuple of immutable values); values can be anything, even lists or other dictionaries.
- Looping `for key in d:` goes through the keys in insertion order.
- Safe read: `d.get(key, default)` gives `default` instead of raising a KeyError.

## Common mistakes

**Reading a key that might be missing.** `d["x"]` raises a KeyError. Check `if "x" in d:` or use `d.get("x")`.

**Using a list as a key.** `{[1, 2]: "a"}` raises a TypeError (unhashable). Use a tuple: `{(1, 2): "a"}`.

**Expecting `in` to search the values.** `"555-0101" in phones` checks keys. Use `in phones.values()` for values.

**Expecting two equal keys to coexist.** `{"a": 1, "a": 2}` is `{"a": 2}`: the later value wins.

## Key points

- A dictionary maps unique, immutable keys to values for fast lookup by name.
- `d[key]` reads, `d[key] = value` adds or changes, `del d[key]` removes.
- A missing key raises a KeyError; check with `in` or use `get`.
- `in` tests keys; dictionaries keep insertion order.

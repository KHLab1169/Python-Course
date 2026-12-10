# Dictionaries and sets

Hashing, key rules, get/setdefault, iteration views and set algebra.

## Idea

A **dictionary** maps keys to values, and a **set** holds unique items. Both are built on a **hash table**: Python computes a number from each key (its hash) and uses it to jump straight to where the value lives. That is why lookups, insertions and membership tests take roughly the same time whether there are ten items or ten million. Since Python 3.7, dictionaries also keep **insertion order**.

Hashing explains the key rules. A key must be **hashable**: its hash must never change while it is in the dictionary. Immutable built-ins (strings, numbers, tuples of hashable items, frozensets) qualify; lists, dicts and sets do not, which is why `d[[1, 2]]` raises a TypeError. Objects that compare equal must have equal hashes, so `1`, `1.0` and `True` are the same key.

Reading a missing key with `d[k]` raises KeyError. `d.get(k, default)` returns a default instead, and `d.setdefault(k, []).append(x)` creates a value on first use. `keys()`, `values()` and `items()` return live **views** that follow later changes. Sets support algebra: `|` union, `&` intersection, `-` difference and `^` symmetric difference.

## How

- `d.get(k, default)`; `d.setdefault(k, default)`; `d.pop(k, default)`; `d | other` merges (3.9+).
- Loop with `for k, v in d.items():`.
- Keys must be hashable: str, int, float, tuple of hashables, frozenset.
- `x in d` checks keys; `x in d.values()` searches values (slower).
- Sets: `a | b`, `a & b`, `a - b`, `a ^ b`, `a <= b` (subset).
- Remove duplicates while keeping order: `list(dict.fromkeys(items))`.

## Common mistakes

**Using a list as a key.** Convert it to a tuple.

**`if k in d: v = d[k]` everywhere.** `d.get(k)` does it in one step.

**Changing a dict's size while looping over it.** Python raises RuntimeError. Loop over `list(d)` instead.

## Key points

- Dicts and sets are hash tables: fast lookups regardless of size.
- Keys must be hashable; equal values share a key.
- `get`, `setdefault` and `|` cover most dictionary chores.
- Set operators answer overlap questions in one step; views are live.

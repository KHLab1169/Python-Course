# Invert a dict

Turn {'a':1,'b':2,'c':1} into {1:['a','c'],2:['b']} with and without defaultdict.

## Hints

- Each original value becomes a key, and its keys collect into a list.
- With a plain dict, result.setdefault(value, []).append(key) creates the list the first time a value appears.
- With collections.defaultdict(list), result[value].append(key) works directly; convert back with dict() at the end.

## Explanation

Several keys can share a value, so each inverted entry must hold a list. defaultdict(list) calls list() to create the missing entry for you. A tempting comprehension, {v: [k for k in d if d[k] == v] for v in d.values()}, works but rescans the dict for every value, which is quadratic.

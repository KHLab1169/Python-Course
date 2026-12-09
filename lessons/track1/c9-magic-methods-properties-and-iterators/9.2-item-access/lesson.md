# Item access

Making objects work with len and square brackets using __len__, __getitem__, __setitem__ and __delitem__, and subclassing list or dict.

## Idea

Python's built-in operations are powered by **special methods** (also called magic or dunder methods, for the double underscores). When you write `len(x)`, Python calls `x.__len__()`. When you write `x[3]`, it calls `x.__getitem__(3)`. That means your own classes can work with the same syntax as lists and dictionaries just by defining those methods.

For item access the four methods are `__len__` (for `len`), `__getitem__` (reading `obj[key]`), `__setitem__` (assigning `obj[key] = value`) and `__delitem__` (`del obj[key]`). The key can be an index, a dictionary-style key, or even a slice object, depending on what makes sense for your class. Defining `__getitem__` with integer indices also makes the object loopable and lets `in` work.

Sometimes you want a list or dictionary with one extra behaviour. Rather than writing every method yourself, you can **subclass** `list` or `dict` and override just what changes. For dictionaries with a twist, the `collections` module also offers ready-made classes such as `defaultdict` and `Counter`.

## How

- `__len__(self)` returns an int for `len(obj)`; it also decides truthiness when there is no `__bool__`.
- `__getitem__(self, key)` returns the item for `obj[key]`; raise IndexError or KeyError when it is missing.
- `__setitem__(self, key, value)` and `__delitem__(self, key)` support assignment and `del`.
- A `__getitem__` that accepts 0, 1, 2... makes `for` loops and `in` work.
- `class MyList(list):` inherits every list method; override only what should differ.
- `isinstance(key, slice)` lets `__getitem__` handle `obj[1:3]`.

## Common mistakes

**Returning the wrong type from `__len__`.** It must return a non-negative int, or `len()` raises a TypeError.

**Not raising IndexError at the end.** A `__getitem__` that never raises makes `for` loops run forever.

**Overriding `append` but not `extend` or `insert`.** A list subclass has many ways to add items. Override all the ones that matter, or use a class that wraps a list instead.

## Key points

- Special methods connect your classes to Python syntax: `len()`, `[]`, `del`, `in`, `for`.
- `__len__`, `__getitem__`, `__setitem__` and `__delitem__` make an object behave like a container.
- Delegating to an inner list gives negative indices and slices for free.
- Subclass `list` or `dict` to change one behaviour and keep the rest.

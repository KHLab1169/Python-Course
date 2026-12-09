# Dunder methods

__repr__, __eq__, __lt__, __len__, __iter__, __getitem__, __bool__ and operator overloading.

## Idea

**Dunder methods** (double-underscore names like `__len__`) are how your classes plug into Python's syntax and built-ins. `len(x)` calls `x.__len__()`, `x == y` calls `__eq__`, `x + y` calls `__add__`, `for i in x` calls `__iter__`, `x[0]` calls `__getitem__`, `if x:` calls `__bool__` (or `__len__`). Implement the right ones and your objects feel built in.

Two string methods matter most. `__repr__` is for developers: unambiguous, ideally looking like the code that would recreate the object (`Money(1250, 'CAD')`); it is what the REPL, debuggers and containers show. `__str__` is for users (`$12.50`) and falls back to `__repr__` if missing. Always write a `__repr__`.

Comparison methods work together. `__eq__` defines equality; if you define it, also define `__hash__` (or accept that instances become unhashable). For ordering, define `__eq__` and `__lt__` and let `functools.total_ordering` fill in the rest. When an operation does not make sense for the other operand's type, return the special value `NotImplemented` rather than raising, so Python can try the other operand's method or give a proper TypeError.

## How

- `__repr__` always; `__str__` when a user-facing form differs.
- `__eq__` + `__hash__` (hash a tuple of the same fields) for value objects.
- `@functools.total_ordering` with `__eq__` and `__lt__` gives all six comparisons.
- Arithmetic: `__add__`, `__sub__`, `__mul__`; `__radd__` for `0 + obj` (so `sum` works).
- Containers: `__len__`, `__getitem__`, `__iter__`, `__contains__`.
- Return `NotImplemented` for unsupported operand types.

## Common mistakes

**Defining `__eq__` without `__hash__`.** Python then sets `__hash__` to None and instances cannot go in sets or be dict keys.

**Raising TypeError instead of returning NotImplemented.** Python cannot try the other operand's method.

**A `__repr__` that hides the important fields.** Debugging gets harder. Show what distinguishes objects.

## Key points

- Dunder methods connect classes to syntax and built-ins.
- Always write `__repr__`; add `__str__` for users.
- `__eq__` with `__hash__`; `total_ordering` from `__lt__`.
- Container protocols (`__len__`, `__getitem__`, `__contains__`) make objects feel native.

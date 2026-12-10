# Functions

Parameters, defaults, *args and **kwargs, keyword-only arguments, returning several values, scope and docstrings.

## Idea

Functions package logic behind a name and a set of **parameters**. Python's parameter list is flexible: positional parameters, parameters with **defaults**, `*args` to collect extra positional arguments into a tuple, `**kwargs` to collect extra keyword arguments into a dict, and **keyword-only** parameters after a bare `*`, which callers must name. A `/` marks the parameters before it as **positional-only**. Together they let a function's signature say exactly how it should be called.

Default values are evaluated **once**, when the `def` runs, not on every call. A mutable default like `def add(item, bag=[])` is therefore shared between calls and grows forever. Use `None` as the default and create a fresh list inside.

A function returns one object, but that object can be a tuple, so `return low, high` and `lo, hi = bounds(data)` return and unpack several values. Names assigned inside a function are **local**; reading a global works, but assigning to it creates a new local unless you declare `global` (rarely a good idea). A **docstring**, the string right after `def`, documents the function for `help()` and your editor.

## How

- Signature order: `def f(pos_only, /, normal, *args, kw_only, **kwargs)`.
- Keyword-only after `*`: `def connect(host, *, timeout=10)` forces `timeout=` at call sites.
- Never use mutable defaults; use `None` and create inside.
- `return a, b` returns a tuple; unpack at the call site.
- Unpack arguments into a call: `f(*items)`, `f(**options)`.
- First line of a docstring: one sentence saying what the function returns or does.

## Common mistakes

**Mutable default arguments.** Use `None` and build inside.

**Long lists of positional booleans** like `send(msg, True, False)`. Make them keyword-only so calls read clearly.

**Relying on globals.** Pass values in and return results; functions are easier to test that way.

## Key points

- Parameters: positional, defaults, `*args`, keyword-only, `**kwargs`, and `/` for positional-only.
- Defaults are evaluated once: never use a mutable default.
- Return several values as a tuple and unpack them.
- Assignment inside a function creates locals; write docstrings.

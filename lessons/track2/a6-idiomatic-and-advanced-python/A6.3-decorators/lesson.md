# Decorators

Functions as objects, closures, wrapping with functools.wraps, decorators with arguments.

## Idea

A **decorator** is a function that takes a function and returns a replacement, usually a **wrapper** that adds behaviour before or after calling the original. `@timer` above `def work():` is shorthand for `work = timer(work)`. Decorators package cross-cutting concerns (timing, logging, retries, caching, access checks) so they are written once and applied with one line.

They rely on **closures**: a function defined inside another remembers the variables of the enclosing function even after it returns. The wrapper remembers `func`, the function it wraps. Use `nonlocal` to rebind such a variable (for example, a call counter).

Two details separate a good decorator from a broken one. First, write the wrapper as `def wrapper(*args, **kwargs)` and pass them through, so it works for any signature, and return the original's result. Second, apply `@functools.wraps(func)` to the wrapper so it keeps the original's name, docstring and signature; otherwise every decorated function shows up as "wrapper" in tracebacks and help. A **decorator with arguments**, like `@retry(times=3)`, is one level deeper: a function that takes the arguments and returns the actual decorator.

## How

- `def deco(func): @wraps(func) def wrapper(*args, **kwargs): ...; return func(*args, **kwargs); return wrapper`.
- `@deco` above a def means `f = deco(f)`.
- Closures remember enclosing variables; `nonlocal x` to rebind one.
- With arguments: `def retry(times): def deco(func): ...; return deco`.
- Stacked decorators apply bottom-up: the nearest one wraps first.
- Store state on the wrapper (`wrapper.calls = 0`) when callers need to read it.

## Common mistakes

**Forgetting `@functools.wraps`.** Names, docstrings and signatures are lost.

**Not returning the original's result.** The decorated function silently returns None.

**Writing `@retry` without parentheses for a decorator that takes arguments.** The function itself becomes `times`. Use `@retry()`.

## Key points

- A decorator takes a function and returns a wrapper; `@d` means `f = d(f)`.
- Closures let the wrapper remember the original function and other state.
- Pass `*args, **kwargs` through, return the result, and use `functools.wraps`.
- Decorators with arguments add one more level of nesting.

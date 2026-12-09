# Project: utilz toolkit

A small, well-documented utility library.

## Idea

The project is **utilz**, a small, well-documented utility library that collects the tools from this module into something you would happily import in other projects: a `@retry` decorator with backoff, a `@timed` decorator and context manager, `chunked` and `window` generators, a `first(iterable, default)` helper, a `memoize` with expiry, and a `pipe` that composes functions.

Library code has a higher bar than application code because strangers depend on it. Each public function needs a clear name, type hints, a docstring with an example, and predictable behaviour on edge cases (empty input, a size of zero, an exhausted iterator). Errors should be raised early with helpful messages. The **public API** is explicit: names without a leading underscore, listed in `__all__`, re-exported from the package's `__init__.py`; everything else is an implementation detail you may change.

Doctests double as documentation and tests: the examples in docstrings are run by `python -m doctest` or pytest, so the documentation can never quietly drift from the behaviour. Package it as in module 5, so `pip install` works.

## How

- One module per theme: `decorators.py`, `iterators.py`, `functional.py`; re-export in `__init__.py`.
- `__all__ = ["retry", "chunked", ...]` defines the public API.
- Docstrings with a summary line, parameters, return value and a doctest example.
- Validate arguments early (`if size < 1: raise ValueError(...)`).
- Run the doctests in CI; aim for every public function to have at least one.

## Common mistakes

**No `__all__` or underscore convention.** Users import internals, and you can never change them.

**Docstrings without examples.** Readers guess at behaviour; doctests make examples checkable.

**Ignoring edge cases.** Empty input and zero sizes are where library bugs live.

## Key points

- A library needs clear names, docstrings, hints and predictable edge cases.
- Define the public API with `__all__` and re-exports.
- Doctests keep documentation and behaviour in sync.
- Validate arguments early with helpful messages.

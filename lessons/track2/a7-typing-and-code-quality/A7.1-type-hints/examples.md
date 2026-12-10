# Examples for A7.1

## Worked example: Reading a few common annotations

Annotations do nothing at runtime; a checker like mypy reads them. Prefer abstract types such as Sequence for parameters and concrete ones such as list for return values.

## Example 1: Hints document, but do not enforce, at run time

`Iterable[float]` lets callers pass a list or a generator, and the return type says None is possible, which forces callers to think about the empty case. `first` returns whatever element type it is given. `double("ha")` breaks its promise and still runs, returning "haha". Hints are stored in `__annotations__` but never checked by Python itself; catching that call is the type checker's job.

## Example 2: Type aliases, TypedDict and a Protocol

The alias gives a tuple shape a meaningful name. `TypedDict` describes dictionaries with known keys, common with JSON data. `HasArea` accepts any object with an `area` method, so Circle qualifies without inheriting from anything.

# Type hints

Annotations, Optional and unions, generics, TypeVar, Callable and Protocol.

## Idea

**Type hints** annotate what kinds of values a function takes and returns: `def total(prices: list[float], tax: float = 0.15) -> float:`. Python itself ignores them at run time: they are not checked when the code runs. Their value comes from tools. Editors use them for completion and instant warnings, type checkers like mypy (next lesson) find whole classes of bugs before the code runs, and readers learn a function's contract at a glance.

The vocabulary is small. Built-in types work directly, including generics with element types: `list[str]`, `dict[str, int]`, `tuple[int, int]`, `set[str]`. `X | None` (or `Optional[X]`) says a value may be missing, and `int | str` is a **union**. For parameters, accept the most general thing you need: `Sequence[float]` or `Iterable[str]` from `collections.abc` instead of `list`, so tuples and generators are welcome too; return the most specific thing you produce.

**Generics** let a function or class work for any type while keeping the relationship: `def first[T](items: Sequence[T]) -> T` (Python 3.12 syntax; older code uses `TypeVar`) says "you get back the same type you put in". `Callable[[int, str], bool]` describes functions passed as arguments, and a **Protocol** describes any object with certain methods.

## How

- Annotate parameters and returns: `def f(x: int, name: str = "") -> bool:`.
- Containers: `list[int]`, `dict[str, float]`, `tuple[int, ...]` (any length), `set[str]`.
- Missing values: `str | None`; unions: `int | float`.
- Accept abstract types (`Iterable`, `Sequence`, `Mapping`); return concrete ones.
- Generics: `def first[T](xs: Sequence[T]) -> T:`; classes: `class Box[T]:`.
- `Callable[[Args...], Return]` for function parameters; `type Alias = ...` for readable aliases.

## Common mistakes

**Expecting hints to stop bad values at run time.** They do not; run a type checker, and validate external input separately.

**Annotating parameters as `list` when any iterable would do.** Callers with tuples or generators get false errors. Use `Iterable` or `Sequence`.

**Using `Any` everywhere.** It switches checking off. Prefer a precise type or a Protocol.

## Key points

- Hints describe types for tools and readers; Python does not enforce them.
- `list[int]`, `dict[str, int]`, `X | None`, unions and aliases cover most needs.
- Accept general types, return specific ones.
- Generics keep type relationships; Protocols describe behaviour.

from collections.abc import Callable, Sequence


def average(values: Sequence[float]) -> float | None:
    """Return the mean, or None for an empty sequence."""
    return sum(values) / len(values) if values else None


def apply_all(funcs: list[Callable[[int], int]], x: int) -> list[int]:
    return [f(x) for f in funcs]


def first[T](items: Sequence[T]) -> T:
    """[T] declares a type variable: the return type matches the items."""
    return items[0]


scores: dict[str, list[int]] = {"ada": [90, 85], "alan": []}

print(average(scores["ada"]), average(scores["alan"]))
print(apply_all([abs, lambda n: n * 2], -3))
print(first(["x", "y"]).upper())

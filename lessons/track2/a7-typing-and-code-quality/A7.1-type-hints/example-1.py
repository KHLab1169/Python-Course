from collections.abc import Callable, Iterable, Sequence

def average(values: Iterable[float]) -> float | None:
    items = list(values)
    return sum(items) / len(items) if items else None

def first[T](items: Sequence[T]) -> T:
    return items[0]

def apply_all(funcs: list[Callable[[str], str]], text: str) -> str:
    for f in funcs:
        text = f(text)
    return text

print(average([3, 4, 5]), average(x * 1.5 for x in range(4)), average([]))
print(first(["tea", "cake"]), first((10, 20)))
print(apply_all([str.strip, str.title], "  ada lovelace "))
def double(x: int) -> int:
    return x * 2

print(double("ha"), "- a str where an int was promised, yet it runs: Python does not check hints")
print(average.__annotations__)
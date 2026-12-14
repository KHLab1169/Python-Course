from collections.abc import Sized


class TypedStack[T]:
    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self) -> T:
        if not self._items:
            raise IndexError("peek at empty stack")
        return self._items[-1]

    def __len__(self) -> int:
        return len(self._items)


def longest[S: Sized](a: S, b: S) -> S:
    """Return the longer argument; its type is preserved for the caller."""
    return a if len(a) >= len(b) else b


if __name__ == "__main__":
    numbers: TypedStack[int] = TypedStack()
    numbers.push(1)
    numbers.push(2)
    total: int = numbers.pop() + numbers.peek()  # mypy knows these are ints
    assert total == 3 and len(numbers) == 1

    word: str = longest("pear", "fig")
    items: list[int] = longest([1, 2], [3])
    print(word, items)
    # numbers.push("three")  -> mypy: incompatible type "str"; expected "int"

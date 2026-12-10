from typing import Literal, assert_never

type Shape = Literal["circle", "square", "triangle"]

def label(value: int | str | None) -> str:
    if value is None:
        return "missing"
    if isinstance(value, int):
        return f"number {value:,}"          # here mypy knows value is an int
    return f"text {value.upper()}"           # and here, a str

def area(shape: Shape, size: float) -> float:
    match shape:
        case "circle":
            return round(3.14159 * size ** 2, 2)
        case "square":
            return size ** 2
        case "triangle":
            return round(size ** 2 * 3 ** 0.5 / 4, 2)
        case _:
            assert_never(shape)              # mypy errors if a case is missing

print(label(None), "|", label(1234567), "|", label("ok"))
print([area(s, 2) for s in ("circle", "square", "triangle")])
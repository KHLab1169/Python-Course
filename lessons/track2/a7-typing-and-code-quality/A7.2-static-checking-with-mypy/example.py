from typing import Literal, assert_never

Shape = Literal["circle", "square"]


def describe(value: int | str | None) -> str:
    if value is None:
        return "nothing"
    if isinstance(value, int):
        return f"number {value + 1}"  # mypy knows value is int here
    return f"text {value.upper()}"  # and str here


def area(shape: Shape, size: float) -> float:
    match shape:
        case "circle":
            return 3.14159 * size**2
        case "square":
            return size * size
        case _:
            assert_never(shape)  # mypy errors if a Literal case is missing


print(describe(None), describe(41), describe("hi"))
print(area("square", 3))

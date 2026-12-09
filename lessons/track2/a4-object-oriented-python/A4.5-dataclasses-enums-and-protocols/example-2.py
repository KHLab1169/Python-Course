from enum import Enum, StrEnum, auto
from typing import Protocol, runtime_checkable

class Status(StrEnum):
    OPEN = auto()
    CLOSED = auto()

class Priority(Enum):
    LOW = 1
    HIGH = 2

print(Status.OPEN, Status("closed"), Status.OPEN == "open", [s.value for s in Status])
print(Priority(2), Priority["LOW"].value, Priority.HIGH is Priority(2))
try:
    Priority(7)
except ValueError as error:
    print("ValueError:", error)

@runtime_checkable
class Shape(Protocol):
    def area(self) -> float: ...

class Square:
    def __init__(self, side): self.side = side
    def area(self): return self.side ** 2

class Label:
    text = "hi"

def total_area(shapes: list[Shape]) -> float:
    return sum(s.area() for s in shapes)

print(total_area([Square(2), Square(3)]), isinstance(Square(1), Shape), isinstance(Label(), Shape))
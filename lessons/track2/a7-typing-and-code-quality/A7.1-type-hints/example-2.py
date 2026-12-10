from typing import Protocol, TypedDict

type Point = tuple[float, float]

class Order(TypedDict):
    item: str
    qty: int

class HasArea(Protocol):
    def area(self) -> float: ...

class Circle:
    def __init__(self, r: float) -> None:
        self.r = r
    def area(self) -> float:
        return round(3.14159 * self.r ** 2, 2)

def distance(a: Point, b: Point) -> float:
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5

def total_qty(orders: list[Order]) -> int:
    return sum(o["qty"] for o in orders)

def total_area(shapes: list[HasArea]) -> float:
    return sum(s.area() for s in shapes)

print(distance((0, 0), (3, 4)))
print(total_qty([{"item": "tea", "qty": 2}, {"item": "cake", "qty": 1}]))
print(total_area([Circle(1), Circle(2)]))
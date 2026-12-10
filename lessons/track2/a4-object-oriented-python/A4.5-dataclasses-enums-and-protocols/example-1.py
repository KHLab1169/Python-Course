from dataclasses import dataclass, field, replace, FrozenInstanceError

@dataclass(order=True)
class Task:
    priority: int
    title: str = field(compare=False)
    tags: list[str] = field(default_factory=list, compare=False)

    def __post_init__(self):
        if not 1 <= self.priority <= 5:
            raise ValueError(f"priority must be 1-5, got {self.priority}")

tasks = [Task(3, "write tests"), Task(1, "fix outage", ["urgent"]), Task(2, "review PR")]
print(sorted(tasks)[0])
print(Task(2, "a") == Task(2, "b"), "- titles are excluded from comparison")
try:
    Task(9, "impossible")
except ValueError as error:
    print("ValueError:", error)

@dataclass(frozen=True)
class Point:
    x: float
    y: float

p = Point(1, 2)
try:
    p.x = 5
except FrozenInstanceError as error:
    print("FrozenInstanceError:", error)
print(replace(p, x=5), p, {p, Point(1, 2)})
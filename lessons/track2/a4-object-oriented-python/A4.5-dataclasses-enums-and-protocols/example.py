from dataclasses import FrozenInstanceError, dataclass, field, replace
from enum import Enum


class Priority(Enum):
    LOW = 1
    HIGH = 2


@dataclass
class Task:
    title: str
    priority: Priority = Priority.LOW
    tags: list[str] = field(default_factory=list)   # a new list per task


@dataclass(frozen=True)
class Point:
    x: float
    y: float


t = Task("Write tests", Priority.HIGH)
t.tags.append("qa")
print(t)
print(t == Task("Write tests", Priority.HIGH, ["qa"]))
print(Priority["HIGH"], Priority(1).name, [p.name for p in Priority])

p = Point(1, 2)
print(replace(p, y=5), {p: "origin-ish"})
try:
    p.x = 10
except FrozenInstanceError as e:
    print("frozen:", e)
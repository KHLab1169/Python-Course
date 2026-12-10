import math
from dataclasses import dataclass, field


@dataclass
class Contact:
    name: str
    phone: str
    email: str = ""
    tags: list[str] = field(default_factory=list)

    def __post_init__(self):
        digits = "".join(ch for ch in self.phone if ch.isdigit())
        if len(digits) not in (10, 11):
            raise ValueError(f"bad phone number for {self.name}: {self.phone!r}")
        self.phone = digits[-10:]


@dataclass(frozen=True)
class Vector2D:
    x: float
    y: float

    def __add__(self, other):
        return Vector2D(self.x + other.x, self.y + other.y)

    def __mul__(self, k):
        return Vector2D(self.x * k, self.y * k)

    __rmul__ = __mul__

    def __abs__(self):
        return math.hypot(self.x, self.y)


if __name__ == "__main__":
    a = Contact("Ana", "(514) 555-0199", tags=["work"])
    b = Contact("Ben", "1-438-555-0123")
    b.tags.append("family")
    print(a)
    print(b)
    assert a.tags == ["work"] and b.tags == ["family"]   # no shared default list

    v = Vector2D(3, 4)
    print(v + v, 2 * v, abs(v), {v: "kept as a dict key"})
    assert Vector2D(3, 4) == v and hash(Vector2D(3, 4)) == hash(v)
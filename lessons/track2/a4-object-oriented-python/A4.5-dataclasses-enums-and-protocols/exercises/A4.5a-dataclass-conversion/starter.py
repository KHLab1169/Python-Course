from dataclasses import dataclass, field


@dataclass
class Contact:
    name: str
    phone: str


@dataclass(frozen=True)
class Vector2D:
    x: float
    y: float

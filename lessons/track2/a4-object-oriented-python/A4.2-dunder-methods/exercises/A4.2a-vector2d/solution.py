import math


class Vector2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vector2D({self.x}, {self.y})"

    def __add__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        return Vector2D(self.x * scalar, self.y * scalar)

    __rmul__ = __mul__                    # makes 3 * v work as well as v * 3

    def __eq__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __abs__(self):
        return math.hypot(self.x, self.y)

    def __bool__(self):
        return bool(self.x or self.y)


if __name__ == "__main__":
    a, b = Vector2D(3, 4), Vector2D(1, -2)
    print(a + b, a - b, a * 2, 2 * a, abs(a))
    assert a + b == Vector2D(4, 2)
    assert 2 * a == a * 2 == Vector2D(6, 8)
    assert abs(a) == 5.0
    assert not Vector2D(0, 0) and a
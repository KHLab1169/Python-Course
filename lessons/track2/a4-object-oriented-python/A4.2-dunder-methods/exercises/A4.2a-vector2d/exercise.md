# Vector2D

Implement +, -, scalar *, ==, abs(), repr() and truthiness.

## Hints

- You need __add__, __sub__, __mul__ (and __rmul__ for 3 * v), __eq__, __abs__, __repr__ and __bool__.
- Each arithmetic method returns a new Vector2D; it should never change self.
- abs() should return the length, math.hypot(self.x, self.y). Return NotImplemented when the other operand is the wrong type.

## Explanation

Python turns a + b into a.__add__(b), and if that returns NotImplemented it tries b.__radd__(a); that is why 2 * a needs __rmul__. Returning new objects keeps vectors behaving like numbers. Defining __eq__ removes the default __hash__, so these vectors cannot be dict keys until you add __hash__ or use a frozen dataclass (lesson 4.5).

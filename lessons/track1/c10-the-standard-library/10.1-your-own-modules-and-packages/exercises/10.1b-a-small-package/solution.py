# --- shapes/__init__.py ---
"""The shapes package: area helpers for simple shapes."""

# Re-export the two area functions so users can call shapes.circle_area()
from shapes.circle import area as circle_area
from shapes.square import area as square_area

# --- shapes/circle.py ---
import math


def area(radius):
    """Return the area of a circle."""
    return math.pi * radius ** 2

# --- shapes/square.py ---
def area(side):
    """Return the area of a square."""
    return side * side

# --- use_shapes.py ---
from shapes import circle               # import one module from the package
from shapes.square import area           # import one function from a module
import shapes                            # import the package itself

print(round(circle.area(2), 2))
print(area(3))
print(round(shapes.circle_area(1), 2), shapes.square_area(4))
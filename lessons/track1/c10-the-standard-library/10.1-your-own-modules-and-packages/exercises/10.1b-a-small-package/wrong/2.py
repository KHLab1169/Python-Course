# --- shapes/__init__.py ---
"""The shapes package: area helpers for simple shapes."""

# --- shapes/circle.py ---
import math


def area(radius):
    """Return the area of a circle."""
    return math.pi * radius ** 2

# --- shapes/square.py ---
def area(side):
    """Return the area of a square."""
    return side * 4

# --- use_shapes.py ---
from shapes import circle
from shapes.square import area

print(round(circle.area(2), 2))
print(area(3))

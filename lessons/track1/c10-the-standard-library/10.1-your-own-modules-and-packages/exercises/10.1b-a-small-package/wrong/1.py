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
    return side * side

# --- use_shapes.py ---
import shapes

print(round(shapes.circle_area(1), 2), shapes.square_area(4))

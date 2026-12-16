# --- shapes/__init__.py ---
def circle(radius):
    pass


def rectangle(width, height):
    pass


def triangle(a, b, c):
    pass

# --- pyproject.toml ---
[tool.pytest.ini_options]
addopts = "--strict-markers"

# --- conftest.py ---
import pytest

# --- tests/test_shapes.py ---
import pytest

from shapes import circle, rectangle, triangle

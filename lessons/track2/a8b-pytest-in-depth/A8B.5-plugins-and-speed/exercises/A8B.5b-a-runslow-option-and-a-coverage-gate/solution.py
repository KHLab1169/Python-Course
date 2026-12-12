# --- shapes/__init__.py ---
import math


def circle(radius):
    if radius < 0:
        raise ValueError("radius can't be negative")
    return math.pi * radius**2


def rectangle(width, height):
    if width < 0 or height < 0:
        raise ValueError("sides can't be negative")
    return width * height


def triangle(a, b, c):
    if min(a, b, c) <= 0:
        raise ValueError("sides must be positive")
    if a + b <= c or a + c <= b or b + c <= a:
        raise ValueError("these sides can't make a triangle")
    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))

# --- pyproject.toml ---
[tool.pytest.ini_options]
addopts = "--strict-markers --cov=shapes --cov-branch --cov-report=term-missing --cov-fail-under=95"

# --- conftest.py ---
import pytest


def pytest_addoption(parser):
    parser.addoption("--runslow", action="store_true", help="also run tests marked slow")


def pytest_configure(config):
    config.addinivalue_line("markers", "slow: takes a while; skipped unless --runslow")


def pytest_collection_modifyitems(config, items):
    if config.getoption("--runslow"):
        return
    skip = pytest.mark.skip(reason="slow: add --runslow to run it")
    for item in items:
        if "slow" in item.keywords:
            item.add_marker(skip)

# --- tests/test_shapes.py ---
import math
import random

import pytest

from shapes import circle, rectangle, triangle


def test_circle():
    assert circle(2) == pytest.approx(4 * math.pi)


def test_rectangle():
    assert rectangle(3, 4) == 12


def test_right_triangle():
    assert triangle(3, 4, 5) == pytest.approx(6)


@pytest.mark.parametrize("call", [lambda: circle(-1), lambda: rectangle(-1, 2), lambda: rectangle(2, -1)],
                         ids=["circle", "rectangle width", "rectangle height"])
def test_negative_sizes(call):
    with pytest.raises(ValueError, match="negative"):
        call()


@pytest.mark.parametrize("sides", [(0, 1, 1), (1, 2, 3), (1, 10, 2), (10, 1, 2)],
                         ids=["zero side", "flat", "b too long", "a too long"])
def test_impossible_triangles(sides):
    with pytest.raises(ValueError):
        triangle(*sides)


@pytest.mark.slow
def test_heron_matches_the_shoelace_formula():
    rng = random.Random(1234)
    for _ in range(20_000):
        p = [(rng.uniform(-10, 10), rng.uniform(-10, 10)) for _ in range(3)]
        (x1, y1), (x2, y2), (x3, y3) = p
        shoelace = abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)) / 2
        a, b, c = math.dist(p[0], p[1]), math.dist(p[1], p[2]), math.dist(p[0], p[2])
        if shoelace < 1e-3:
            continue  # nearly flat: rounding can make the sides fail the triangle check
        assert triangle(a, b, c) == pytest.approx(shoelace, rel=1e-6)

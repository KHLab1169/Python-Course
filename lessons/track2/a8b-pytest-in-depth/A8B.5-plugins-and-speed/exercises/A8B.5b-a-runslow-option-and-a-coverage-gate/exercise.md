# A --runslow option and a coverage gate

Needs: pip install pytest pytest-cov

Write a package shapes/ with area functions for a circle, a rectangle and a triangle (by its three sides, using Heron's formula), each raising ValueError for sides that can't make the shape. Test it, with one slow test that checks the triangle against many random triangles.

Add a conftest.py plugin that skips tests marked slow unless --runslow is given, and configure pytest-cov in pyproject.toml so every run measures branch coverage of shapes, lists the missing lines and fails below 95%. Use the missing-lines report to find what your tests never tried.

Call the functions circle(radius), rectangle(width, height) and triangle(a, b, c), so that from shapes import circle works.

## Hints

- pytest_addoption adds --runslow; pytest_collection_modifyitems adds a skip mark to items whose keywords include slow; pytest_configure registers the marker.
- addopts = "--cov=shapes --cov-branch --cov-report=term-missing --cov-fail-under=95" makes every run check coverage.
- The slow test can compare Heron's formula with the shoelace formula for random points, using random.Random(seed) so it fails the same way each time.

## Explanation

The plugin keeps the everyday run fast without anyone remembering a -m expression, and --runslow brings the slow test back in CI. Branch coverage counts both directions of every if, so the "can't make a triangle" checks only count as covered when a test actually triggers them; the missing-lines report points straight at them. The 95% gate keeps coverage from slipping as the package grows.

## Checklist

- conftest.py adds --runslow and skips slow tests without it
- pyproject.toml makes every run measure branch coverage of shapes with missing lines, failing below 95%
- Every ValueError path has a test; the run passes the gate
- The slow test uses a seeded random generator

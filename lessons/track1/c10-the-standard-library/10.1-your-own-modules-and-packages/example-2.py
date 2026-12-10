from pathlib import Path
import sys

Path("shapes").mkdir(exist_ok=True)
Path("shapes/__init__.py").write_text('"""Shapes package."""\nfrom .circle import area as circle_area\n')
Path("shapes/circle.py").write_text("import math\n\ndef area(r):\n    return round(math.pi * r * r, 2)\n")
Path("shapes/square.py").write_text("def area(side):\n    return side * side\n")
sys.path.insert(0, ".")

import shapes.square
from shapes import circle
from shapes import circle_area

print(shapes.square.area(4), circle.area(1), circle_area(2))
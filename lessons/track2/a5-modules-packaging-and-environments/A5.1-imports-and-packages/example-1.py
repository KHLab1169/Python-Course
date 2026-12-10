import sys
from pathlib import Path

pkg = Path("shapes")
pkg.mkdir(exist_ok=True)
(pkg / "__init__.py").write_text('from .circle import area as circle_area\nprint("  shapes package initialised")\n')
(pkg / "circle.py").write_text('import math\nfrom ._units import to_cm\n\ndef area(r):\n    return round(math.pi * to_cm(r) ** 2, 2)\n')
(pkg / "_units.py").write_text('def to_cm(inches):\n    return inches * 2.54\n')
sys.path.insert(0, ".")

import shapes
import shapes                                  # second import: cached, nothing runs
from shapes import circle

print(shapes.circle_area(1), circle.area(1))
print(shapes.__name__, circle.__name__, "shapes.circle" in sys.modules)
print(sys.modules["shapes.circle"] is circle)
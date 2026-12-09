import sys
import tempfile
from pathlib import Path

# Build a tiny package on disk: shapes/__init__.py and shapes/circle.py
root = Path(tempfile.mkdtemp())
(root / "shapes").mkdir()
(root / "shapes" / "__init__.py").write_text("from .circle import area\n")
(root / "shapes" / "circle.py").write_text(
    "import math\n"
    "print('running circle.py, __name__ =', __name__)\n"
    "def area(r):\n    return math.pi * r * r\n"
)

sys.path.insert(0, str(root))   # import searches sys.path in order
import shapes                   # runs __init__.py, which imports circle
import shapes.circle            # already in sys.modules: nothing runs again

print(round(shapes.area(2), 2))
print("shapes.circle" in sys.modules)
print(__name__)                 # the file you run directly is always __main__

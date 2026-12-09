import contextlib, io
import pytest
from pathlib import Path

Path("test_report.py").write_text('''
def build_report():
    return {"items": 3, "total": 12.5, "currency": "CAD", "tags": ["tea", "cake"]}

def test_report():
    assert build_report() == {"items": 3, "total": 12.5, "currency": "CAD", "tags": ["tea", "scone"]}
''')
out = io.StringIO()
with contextlib.redirect_stdout(out):
    pytest.main(["-p", "no:cacheprovider", "-vv", "test_report.py"])
lines = out.getvalue().splitlines()
start = next(i for i, l in enumerate(lines) if l.startswith("E "))
print("\n".join(l for l in lines[start:start + 20] if l.startswith("E")))
import re
import pytest
from pathlib import Path

Path("test_slug.py").write_text('''
import pytest

def slugify(title):
    if not title.strip():
        raise ValueError("title is empty")
    return "-".join(title.lower().split())

@pytest.mark.parametrize("title, expected", [
    ("Hello World", "hello-world"),
    ("  many   spaces ", "many-spaces"),
    ("Café au lait!", "cafe-au-lait"),
])
def test_slugify(title, expected):
    assert slugify(title) == expected

def test_empty_title():
    with pytest.raises(ValueError, match="empty"):
        slugify("   ")
''')

import contextlib, io
out = io.StringIO()
with contextlib.redirect_stdout(out):
    code = pytest.main(["-q", "-p", "no:cacheprovider", "test_slug.py"])
text = re.sub(r" in [\d.]+s", "", out.getvalue())
print("\n".join(l for l in text.splitlines() if l.strip() and not l.startswith(("platform", "rootdir", "____", "===="))))
print("exit code:", code)
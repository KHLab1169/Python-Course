# Writes a test file, runs pytest on it and prints the report.
# On your computer, save the test file and run: pytest -v
import contextlib, io, re
import pytest
from pathlib import Path

Path("test_stores.py").write_text('''
import json
import pytest

class MemoryStore:
    def __init__(self):
        self.data = {}
    def put(self, key, value):
        self.data[key] = value
    def get(self, key):
        return self.data.get(key)

class FileStore:
    def __init__(self, path):
        self.path = path
        path.write_text("{}")
    def put(self, key, value):
        data = json.loads(self.path.read_text())
        data[key] = value
        self.path.write_text(json.dumps(data))
    def get(self, key):
        return json.loads(self.path.read_text()).get(key)

@pytest.fixture(params=["memory", "file"])
def store(request, tmp_path):
    if request.param == "memory":
        return MemoryStore()
    return FileStore(tmp_path / "store.json")

def test_put_then_get(store):
    store.put("tea", 3)
    assert store.get("tea") == 3

def test_missing_key_is_none(store):
    assert store.get("coffee") is None

@pytest.mark.parametrize("size", ["small", "large"])
@pytest.mark.parametrize("colour", ["red", "blue"])
def test_label(size, colour):
    assert f"{size} {colour}".count(" ") == 1
''')
out = io.StringIO()
with contextlib.redirect_stdout(out):
    code = pytest.main(["-v", "--no-header", "-p", "no:cacheprovider", "test_stores.py"])
print(re.sub(r" in [\d.]+s", "", out.getvalue()).strip())
print("exit code:", code)

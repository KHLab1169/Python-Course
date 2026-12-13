# Needs: pip install pytest pytest-xdist
# Writes a test file, runs pytest on it twice and prints both reports.
# On your computer, save the test file and run: pytest -q, then pytest -q -n 2
import contextlib, io, re
import pytest
from pathlib import Path

Path("test_memory.py").write_text('''
remembered = None

def test_remember():
    global remembered
    remembered = "tea"
    assert remembered == "tea"

def test_recall():
    assert remembered == "tea", "only true if test_remember ran first, in this process"
''')
print("--- pytest -q")
ARGS = ["-q", "-p", "no:cacheprovider", "test_memory.py"]

out = io.StringIO()
with contextlib.redirect_stdout(out):
    code = pytest.main(ARGS)
print(re.sub(r" in [\d.]+s", "", out.getvalue()).strip())
print("exit code:", code)

print("--- pytest -q -n 2")
ARGS = ["-q", "-n", "2", "--tb=line", "-p", "no:cacheprovider", "test_memory.py"]
out = io.StringIO()
with contextlib.redirect_stdout(out):
    code = pytest.main(ARGS)
text = re.sub(r" in [\d.]+s", "", out.getvalue())
text = re.sub(r"^\S*/(test_memory.py)", r"\1", text, flags=re.M)  # the folder it ran in
print("\n".join(l for l in text.strip().splitlines() if l.strip() and not l.startswith(("[gw", "created:", "bringing up"))))  # worker start-up lines
print("exit code:", code)

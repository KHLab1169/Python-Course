# Writes a test file, runs pytest on it and prints the report.
# On your computer, save the test file and run: pytest -q -rxX
import contextlib, io, re
import pytest
from pathlib import Path

Path("test_average.py").write_text('''
import pytest

def average(values):
    return sum(values) / len(values)

def median(values):
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2   # bug 7 fixed: used to forget the even case

@pytest.mark.xfail(reason="bug 3: empty list crashes", raises=ZeroDivisionError, strict=True)
def test_average_of_nothing():
    assert average([]) == 0

@pytest.mark.xfail(reason="bug 7: wrong median for even lengths", strict=True)
def test_median_even_length():
    assert median([1, 2, 3, 4]) == 2.5
''')
ARGS = ["-q", "-rxX", "-p", "no:cacheprovider", "test_average.py"]

out = io.StringIO()
with contextlib.redirect_stdout(out):
    code = pytest.main(ARGS)
print(re.sub(r" in [\d.]+s", "", out.getvalue()).strip())
print("exit code:", code)

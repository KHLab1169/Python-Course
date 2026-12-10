import contextlib, io, re
import pytest
from pathlib import Path

Path("test_library.py").write_text('''
from datetime import date, timedelta
import pytest

class LimitReached(Exception): pass

class Library:
    MAX = 3
    def __init__(self):
        self.loans = {}
    def lend(self, member, isbn, today):
        mine = self.loans.setdefault(member, [])
        if len(mine) >= self.MAX:
            raise LimitReached(member)
        mine.append((isbn, today + timedelta(days=14)))

TODAY = date(2026, 11, 20)

@pytest.fixture
def make_library():
    def make(**loans_per_member):
        lib = Library()
        for member, n in loans_per_member.items():
            for i in range(n):
                lib.lend(member, f"isbn-{i}", TODAY)
        return lib
    return make

@pytest.mark.parametrize("existing", [0, 1, 2])
def test_can_borrow_below_limit(make_library, existing):
    lib = make_library(ada=existing)
    lib.lend("ada", "new", TODAY)
    assert len(lib.loans["ada"]) == existing + 1

def test_limit_is_exactly_three(make_library):
    lib = make_library(ada=3)
    with pytest.raises(LimitReached):
        lib.lend("ada", "one-too-many", TODAY)

def test_limit_is_per_member(make_library):
    lib = make_library(ada=3, ben=0)
    lib.lend("ben", "x", TODAY)
    assert len(lib.loans["ben"]) == 1

def test_due_in_two_weeks(make_library):
    lib = make_library(ada=1)
    assert lib.loans["ada"][0][1] == date(2026, 12, 4)
''')
out = io.StringIO()
with contextlib.redirect_stdout(out):
    code = pytest.main(["-v", "-p", "no:cacheprovider", "test_library.py"])
for line in out.getvalue().splitlines():
    if "PASSED" in line or "FAILED" in line or " passed" in line:
        print(re.sub(r"\s+\[\s*\d+%\]|\s+in [\d.]+s", "", line).replace("test_library.py::", "").strip("= "))
# Writes two modules and a test file, runs pytest and prints the report.
# On your computer, save the files and run: pytest -q --tb=line
import contextlib, io, re
import pytest
from pathlib import Path

Path("clock.py").write_text('''
from datetime import datetime

def now():
    return datetime.now()
''')
Path("report.py").write_text('''
from clock import now          # report now has its own name "now"

def greeting():
    return "Good morning" if now().hour < 12 else "Good afternoon"
''')
Path("test_report.py").write_text('''
from datetime import datetime
import clock, report

NINE_AM = datetime(2026, 1, 5, 9, 0)
NINE_PM = datetime(2026, 1, 5, 21, 0)

def test_patch_where_defined(monkeypatch):
    fake = NINE_PM if datetime.now().hour < 12 else NINE_AM   # always the opposite of now
    monkeypatch.setattr(clock, "now", lambda: fake)
    expected = "Good morning" if fake.hour < 12 else "Good afternoon"
    assert report.greeting() == expected, "report still calls the real clock"

def test_patch_where_used(monkeypatch):
    monkeypatch.setattr(report, "now", lambda: NINE_AM)
    assert report.greeting() == "Good morning"
''')
ARGS = ["-q", "--tb=line", "-p", "no:cacheprovider", "test_report.py"]
out = io.StringIO()
with contextlib.redirect_stdout(out):
    code = pytest.main(ARGS)
text = re.sub(r" in [\d.]+s", "", out.getvalue())
print(re.sub(r"^/\S*/(test_report.py)", r"\1", text, flags=re.M).strip())  # the folder it ran in
print("exit code:", code)

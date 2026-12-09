import contextlib, io
import pytest
from pathlib import Path

Path("test_broken.py").write_text('''
from playwright.sync_api import Page, expect

def test_price_shown(page: Page):
    page.set_content("<h1>Basket</h1><p data-testid=total>Total: 12.50</p>")
    expect(page.get_by_test_id("total")).to_have_text("Total: 13.00", timeout=1000)
''')
out = io.StringIO()
with contextlib.redirect_stdout(out):
    code = pytest.main(["-q", "-p", "no:cacheprovider", "--tracing", "retain-on-failure",
                        "--screenshot", "only-on-failure", "--output", "test-results", "test_broken.py"])
report = out.getvalue()
print("exit code:", code)
for line in report.splitlines():
    if line.startswith("E ") and ("expected to have text" in line or "Actual value" in line):
        print(line[1:].strip())
for f in sorted(Path("test-results").rglob("*")):
    if f.is_file():
        print(f.relative_to("test-results").as_posix().split("/", 1)[1], f.stat().st_size > 1000)
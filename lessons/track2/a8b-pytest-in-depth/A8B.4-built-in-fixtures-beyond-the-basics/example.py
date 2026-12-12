# Writes a small tool and its tests, runs pytest and prints the report.
# On your computer, save the two files and run: pytest -v
import contextlib, io, re
import pytest
from pathlib import Path

Path("totals.py").write_text('''
import logging, sys

log = logging.getLogger("totals")

def main(argv):
    """Print the sum of the numbers in a file, one per line. Returns the exit code."""
    if len(argv) != 1:
        print("usage: totals FILE", file=sys.stderr)
        return 2
    try:
        lines = open(argv[0]).read().splitlines()
    except FileNotFoundError:
        print(f"totals: no such file: {argv[0]}", file=sys.stderr)
        return 1
    total = 0.0
    for n, line in enumerate(lines, 1):
        if not line.strip():
            log.warning("line %d is blank, skipped", n)
            continue
        total += float(line)
    print(f"{total:g}")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
''')
Path("test_totals.py").write_text('''
from totals import main

def test_no_arguments(capsys):
    assert main([]) == 2
    out, err = capsys.readouterr()
    assert out == "" and "usage" in err

def test_missing_file(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    assert main(["nope.txt"]) == 1
    assert "no such file: nope.txt" in capsys.readouterr().err

def test_sum_and_a_blank_line(tmp_path, capsys, caplog):
    path = tmp_path / "n.txt"
    path.write_text("1.5\\n\\n2\\n")
    assert main([str(path)]) == 0
    assert capsys.readouterr().out == "3.5\\n"
    assert caplog.messages == ["line 2 is blank, skipped"]
''')
ARGS = ["-v", "--no-header", "-p", "no:cacheprovider", "test_totals.py"]

out = io.StringIO()
with contextlib.redirect_stdout(out):
    code = pytest.main(ARGS)
print(re.sub(r" in [\d.]+s", "", out.getvalue()).strip())
print("exit code:", code)

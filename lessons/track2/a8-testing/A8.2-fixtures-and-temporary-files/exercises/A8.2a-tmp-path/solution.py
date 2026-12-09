# --- filetools.py ---
from pathlib import Path


def count_file(path):
    """Return (lines, words, characters) like the wc command."""
    text = Path(path).read_text(encoding="utf-8")
    return text.count("\n"), len(text.split()), len(text)


def number_lines(src, dst):
    """Copy src to dst with each line prefixed by its line number."""
    with open(src, encoding="utf-8") as fin, open(dst, "w", encoding="utf-8") as fout:
        for n, line in enumerate(fin, start=1):
            fout.write(f"{n:>4}  {line}")


# --- test_filetools.py ---
import pytest

from filetools import count_file, number_lines


@pytest.fixture
def poem(tmp_path):
    path = tmp_path / "poem.txt"
    path.write_text("roses are red\nviolets are blue\n", encoding="utf-8")
    return path


def test_count_file(poem):
    assert count_file(poem) == (2, 6, 31)


def test_count_empty_file(tmp_path):
    empty = tmp_path / "empty.txt"
    empty.write_text("")
    assert count_file(empty) == (0, 0, 0)


def test_count_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        count_file(tmp_path / "nope.txt")


def test_number_lines(poem, tmp_path):
    out = tmp_path / "numbered.txt"
    number_lines(poem, out)
    assert out.read_text().splitlines() == [
        "   1  roses are red",
        "   2  violets are blue",
    ]


def test_number_lines_leaves_source_alone(poem, tmp_path):
    before = poem.read_text()
    number_lines(poem, tmp_path / "out.txt")
    assert poem.read_text() == before
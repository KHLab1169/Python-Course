import sys
import tempfile
from pathlib import Path


def wc(path):
    """Return (lines, words, characters) for a text file."""
    lines = words = chars = 0
    with Path(path).open(encoding="utf-8") as f:
        for line in f:
            lines += 1
            words += len(line.split())
            chars += len(line.rstrip("\n"))
    return lines, words, chars


if __name__ == "__main__":
    if len(sys.argv) > 1:
        for name in sys.argv[1:]:
            l, w, ch = wc(name)
            print(f"{l:>7}{w:>8}{ch:>8} {name}")
    else:
        with tempfile.TemporaryDirectory() as tmp:
            sample = Path(tmp) / "sample.txt"
            sample.write_text("hello world\nthe quick brown fox\n\nend\n", encoding="utf-8")
            result = wc(sample)
            print(result)
            assert result == (4, 7, 37)

import tempfile
from pathlib import Path


def number_lines(src, dst, width=4):
    """Copy src to dst with a right-aligned line number in front of every line."""
    with open(src, encoding="utf-8") as fin, open(dst, "w", encoding="utf-8") as fout:
        for n, line in enumerate(fin, start=1):
            fout.write(f"{n:>{width}}  {line.strip()}")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "poem.txt"
        dst = Path(tmp) / "poem.numbered.txt"
        src.write_text("Beautiful is better than ugly.\nExplicit is better than implicit.\nSimple is better than complex.", encoding="utf-8")
        number_lines(src, dst)
        print(dst.read_text(encoding="utf-8"))
        assert dst.read_text(encoding="utf-8").splitlines()[1] == "   2  Explicit is better than implicit."

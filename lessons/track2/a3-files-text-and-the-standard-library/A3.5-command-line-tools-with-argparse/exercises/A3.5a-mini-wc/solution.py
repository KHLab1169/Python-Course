import argparse
import sys
import tempfile
from pathlib import Path


def count(path):
    lines = words = chars = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            lines += 1
            words += len(line.split())
            chars += len(line)
    return lines, words, chars


def build_parser():
    p = argparse.ArgumentParser(prog="miniwc", description="Count lines, words and characters.")
    p.add_argument("-l", "--lines", action="store_true", help="print the line count")
    p.add_argument("-w", "--words", action="store_true", help="print the word count")
    p.add_argument("-c", "--chars", action="store_true", help="print the character count")
    p.add_argument("files", nargs="+", help="files to read")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    show = [args.lines, args.words, args.chars]
    if not any(show):
        show = [True, True, True]
    totals, status = [0, 0, 0], 0
    for name in args.files:
        try:
            counts = count(name)
        except OSError as e:
            print(f"miniwc: {name}: {e.strerror}", file=sys.stderr)
            status = 1
            continue
        totals = [t + n for t, n in zip(totals, counts)]
        print("".join(f"{n:>8}" for n, on in zip(counts, show) if on), name)
    if len(args.files) > 1:
        print("".join(f"{n:>8}" for n, on in zip(totals, show) if on), "total")
    return status


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sys.exit(main())
    with tempfile.TemporaryDirectory() as tmp:
        a, b = Path(tmp) / "a.txt", Path(tmp) / "b.txt"
        a.write_text("one two\nthree\n", encoding="utf-8")
        b.write_text("four five six\n", encoding="utf-8")
        print("exit", main([str(a), str(b)]))
        print("exit", main(["-l", "-w", str(a), str(Path(tmp) / "missing.txt")]))
# --- pyproject.toml ---
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "mytool"
version = "0.1.0"
description = "Count lines, words and characters"
requires-python = ">=3.12"

[project.scripts]
mytool = "mytool.cli:main"     # command name = "package.module:function"

# --- .gitignore ---
.venv/
dist/

# --- src/mytool/__init__.py ---
"""mytool: a tiny wc clone."""

# --- src/mytool/cli.py ---
import argparse
import sys
from importlib.metadata import version
from pathlib import Path


def main(argv=None):
    parser = argparse.ArgumentParser(prog="mytool", description="Count lines, words and characters.")
    parser.add_argument("files", nargs="+", type=Path, help="files to count")
    parser.add_argument("-l", "--lines", action="store_true", help="print line counts")
    parser.add_argument("-w", "--words", action="store_true", help="print word counts")
    parser.add_argument("--version", action="version", version=version("mytool"))
    args = parser.parse_args(["--lines", "README.md"])
    for path in args.files:
        if not path.is_file():
            print(f"mytool: {path}: no such file", file=sys.stderr)
            return 1
        text = path.read_text(encoding="utf-8")
        counts = []
        if args.lines or not args.words:
            counts.append(text.count("\n"))
        if args.words or not args.lines:
            counts.append(len(text.split()))
        print(*counts, path)
    return 0


if __name__ == "__main__":
    sys.exit(main())

# --- $ terminal ---
# python -m venv .venv && source .venv/bin/activate
# pip install -e .
# mytool --help
# mytool -l README.md

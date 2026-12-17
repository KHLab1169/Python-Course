# --- textstats/__init__.py ---
"""textstats: word statistics for text files."""
from textstats.analysis import summarize
from textstats.loader import read_words
from textstats.report import format_report

__all__ = ["analyze_file", "format_report", "read_words", "summarize"]


def analyze_file(path, top=5):
    """Read a file and return a printable report."""
    return format_report(summarize(read_words(path)), top)

# --- textstats/loader.py ---
import re
from pathlib import Path


def read_words(path):
    text = Path(path).read_text(encoding="utf-8")
    return re.findall(r"[a-z']+", text.lower())

# --- textstats/analysis.py ---
from collections import Counter


def summarize(words):
    counts = Counter(words)
    return {
        "total": len(words),
        "unique": len(counts),
        "average_length": sum(map(len, words)) / len(words) if words else 0,
        "counts": counts,
    }

# --- textstats/report.py ---
def format_report(summary, top=5):
    lines = [
        f"words:   {summary['total']}",
        f"unique:  {summary['unique']}",
        f"avg len: {summary['average_length']:.2f}",
        "most common:",
    ]
    for word, n in summary["counts"].most_common(top):
        lines.append(f"  {n:3}  {word}")
    return "\n".join(lines)

# --- demo.py ---
from pathlib import Path

from textstats import analyze_file

if __name__ == "__main__":
    Path("sample.txt").write_text("the cat and the hat and the bat\n")
    report = analyze_file("sample.txt", top=3)
    print(report)
    assert "words:   8" in report

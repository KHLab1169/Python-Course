"""Composition over inheritance.

Before: Report -> CsvReport -> EmailedCsvReport, and Report -> MarkdownReport ->
EmailedMarkdownReport. Two formats times two destinations already needed four
subclasses, and adding a third destination would need two more.

Why: inheritance fixes behaviour at class-definition time and multiplies classes for
every combination. Composition lets one Report hold any formatter and any sender, chosen
at run time, and each small piece can be tested alone. The cost is a little wiring when
the object is built, which is cheap compared with a class tree nobody can change safely.
"""
from pathlib import Path
import tempfile


class CsvFormatter:
    def format(self, rows):
        header = ",".join(rows[0])
        lines = [",".join(str(r[k]) for k in rows[0]) for r in rows]
        return "\n".join([header, *lines])


class MarkdownFormatter:
    def format(self, rows):
        keys = list(rows[0])
        lines = ["| " + " | ".join(keys) + " |", "|" + "---|" * len(keys)]
        lines += ["| " + " | ".join(str(r[k]) for k in keys) + " |" for r in rows]
        return "\n".join(lines)


class PrintSender:
    def send(self, title, body):
        print(f"== {title} ==\n{body}")


class FileSender:
    def __init__(self, directory):
        self.directory = Path(directory)

    def send(self, title, body):
        path = self.directory / f"{title}.txt"
        path.write_text(body, encoding="utf-8")
        print(f"wrote {path.name}")


class Report:
    def __init__(self, title, rows, formatter, sender):
        self.title = title
        self.rows = rows
        self.formatter = formatter
        self.sender = sender

    def publish(self):
        self.sender.send(self.title, self.formatter.format(self.rows))


if __name__ == "__main__":
    rows = [{"bug": "BUG-12", "severity": "high"}, {"bug": "BUG-19", "severity": "low"}]
    Report("weekly", rows, MarkdownFormatter(), PrintSender()).publish()
    with tempfile.TemporaryDirectory() as tmp:
        Report("weekly", rows, CsvFormatter(), FileSender(tmp)).publish()
        assert (Path(tmp) / "weekly.txt").read_text().startswith("bug,severity")
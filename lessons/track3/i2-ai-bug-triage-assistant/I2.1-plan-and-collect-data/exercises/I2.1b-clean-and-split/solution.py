# --- triage/clean.py ---
"""Turn raw issues into clean records and split them by date."""
import json
import re
from dataclasses import dataclass
from pathlib import Path

from triage.fetch import keep_fields
from triage.sample import sample_issues

COMPONENTS = {"auth", "sync", "ui", "api"}
COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
CODE = re.compile(r"```.*?```", re.DOTALL)
URL = re.compile(r"https?://\S+")
HEADING = re.compile(r"^\s*#{1,6}\s*", re.MULTILINE)
CHECKBOX = re.compile(r"^\s*- \[[ xX]\]\s*", re.MULTILINE)
DUPLICATE = re.compile(r"duplicate of #(\d+)", re.IGNORECASE)


@dataclass(frozen=True)
class Record:
    number: int
    created_at: str
    title: str
    text: str
    component: str | None
    severity: str | None
    duplicate_of: int | None

    @property
    def full_text(self) -> str:
        return f"{self.title}. {self.text}"


def clean_text(body: str) -> str:
    """Remove template noise so only the reporter's words remain."""
    body = COMMENT.sub(" ", body)
    body = CODE.sub(" ", body)
    body = DUPLICATE.sub(" ", body)
    body = URL.sub("URL", body)
    body = HEADING.sub("", body)
    body = CHECKBOX.sub("", body)
    return " ".join(body.split())


def to_record(issue: dict) -> Record:
    labels = issue["labels"]
    severity = next((lab.split(":", 1)[1] for lab in labels if lab.startswith("severity:")), None)
    dup = DUPLICATE.search(issue["body"])
    return Record(number=issue["number"], created_at=issue["created_at"], title=issue["title"].strip(),
                  text=clean_text(issue["body"]), component=next((lab for lab in labels if lab in COMPONENTS), None),
                  severity=severity, duplicate_of=int(dup.group(1)) if dup else None)


def load_records(path: str | None = None) -> list[Record]:
    """Load saved issues, or the built-in sample when no path is given."""
    raw = json.loads(Path(path).read_text()) if path else [keep_fields(i) for i in sample_issues()]
    return [to_record(issue) for issue in raw]


def split_by_date(records: list[Record], test_fraction: float = 0.25) -> tuple[list[Record], list[Record]]:
    """Older reports for training, newer ones for testing."""
    ordered = sorted(records, key=lambda r: r.created_at)
    cut = round(len(ordered) * (1 - test_fraction))
    return ordered[:cut], ordered[cut:]


if __name__ == "__main__":
    messy = ("<!-- Please fill in the template -->\n### Steps to reproduce\n- [x] I searched existing issues\n"
             "Open https://example.com/login and press Sign in.\n```\nTraceback (most recent call last): ...\n```\n"
             "Duplicate of #12")
    print("cleaned:", clean_text(messy))
    records = load_records()
    train, test = split_by_date(records)
    print(f"records: {len(records)}, train: {len(train)}, test: {len(test)}")
    print("test starts at:", test[0].created_at[:10], "| duplicates in test:", sum(r.duplicate_of is not None for r in test))
    assert all(t.created_at > train[-1].created_at for t in test)
    assert "Duplicate" not in records[4].text and records[4].duplicate_of == 1

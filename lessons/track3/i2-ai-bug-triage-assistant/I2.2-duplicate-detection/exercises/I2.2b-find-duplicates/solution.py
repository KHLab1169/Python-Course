# --- triage/dupes.py ---
"""Suggest likely duplicates for a new report."""
from dataclasses import dataclass

from triage.clean import Record
from triage.embed import Index

THRESHOLD = 0.25  # chosen from the score printout below; tune it on your own data


@dataclass(frozen=True)
class Candidate:
    number: int
    title: str
    score: float


def find_duplicates(index: Index, record: Record, k: int = 5,
                    threshold: float = THRESHOLD) -> tuple[list[Candidate], bool]:
    """Top-k earlier reports and whether the best one looks like a duplicate."""
    hits = index.search(record.full_text, k=k, before=record.created_at, exclude=record.number)
    candidates = [Candidate(h.record.number, h.record.title, round(h.score, 3)) for h in hits]
    flagged = bool(candidates) and candidates[0].score >= threshold
    return candidates, flagged


if __name__ == "__main__":
    from triage.clean import load_records, split_by_date
    from triage.embed import make_embedder

    records = load_records()
    index = Index(make_embedder("tfidf")).build(records)
    _, test = split_by_date(records)
    print(f"{'report':<8}{'best match':<12}{'score':<7}{'flag':<6}truth")
    for record in test:
        candidates, flagged = find_duplicates(index, record)
        best = candidates[0]
        truth = f"#{record.duplicate_of}" if record.duplicate_of else "-"
        print(f"#{record.number:<7}#{best.number:<11}{best.score:<7.2f}{'yes' if flagged else 'no':<6}{truth}")

# --- triage/evaluate.py ---
"""Measure duplicate detection: recall at k and mean reciprocal rank."""
from triage.clean import Record, load_records
from triage.embed import Index, make_embedder


def ranks(index: Index, records: list[Record], k: int = 10) -> list[int | None]:
    """Rank (1-based) of the true original for each duplicate, None if outside the top k."""
    out: list[int | None] = []
    for record in records:
        if record.duplicate_of is None:
            continue
        hits = index.search(record.full_text, k=k, before=record.created_at, exclude=record.number)
        numbers = [h.record.number for h in hits]
        out.append(numbers.index(record.duplicate_of) + 1 if record.duplicate_of in numbers else None)
    return out


def summarise(found: list[int | None]) -> dict[str, float]:
    n = len(found)
    return {
        "recall@1": sum(1 for r in found if r == 1) / n,
        "recall@5": sum(1 for r in found if r is not None and r <= 5) / n,
        "mrr": sum(1 / r for r in found if r is not None) / (n - found.count(None)),
    }


if __name__ == "__main__":
    records = load_records()
    print(f"{'backend':<8}{'dupes':>6}{'recall@1':>10}{'recall@5':>10}{'MRR':>7}")
    for name in ("tfidf", "sbert"):
        try:
            index = Index(make_embedder(name)).build(records)
        except ImportError:
            print(f"{name:<8} skipped: pip install sentence-transformers")
            continue
        found = ranks(index, records)
        s = summarise(found)
        print(f"{name:<8}{len(found):>6}{s['recall@1']:>10.2f}{s['recall@5']:>10.2f}{s['mrr']:>7.2f}")

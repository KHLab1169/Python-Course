# --- triage/evaluate.py ---
def ranks(index, records, k=10):
    """The rank of the true original for each duplicate, or None."""
    return []


def summarise(ranks):
    """Recall at 5 and mean reciprocal rank."""
    return {"recall@5": 0.0, "mrr": 0.0}

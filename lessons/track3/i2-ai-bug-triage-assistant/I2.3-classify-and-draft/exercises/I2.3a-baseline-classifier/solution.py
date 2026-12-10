# --- triage/classify.py ---
"""Baseline component and severity classifiers."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.pipeline import Pipeline, make_pipeline

from triage.clean import Record

LABELS = {"component": ["auth", "sync", "ui", "api"], "severity": ["critical", "major", "minor"]}


def make_model() -> Pipeline:
    return make_pipeline(
        TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True),
        LogisticRegression(max_iter=1000, class_weight="balanced"),
    )


def train(records: list[Record], field: str) -> Pipeline:
    rows = [r for r in records if getattr(r, field)]
    return make_model().fit([r.full_text for r in rows], [getattr(r, field) for r in rows])


def evaluate(model: Pipeline, records: list[Record], field: str) -> tuple[float, str]:
    truth = [getattr(r, field) for r in records]
    pred = list(model.predict([r.full_text for r in records]))
    labels = LABELS[field]
    matrix = confusion_matrix(truth, pred, labels=labels)
    lines = [f"{'':>9}" + "".join(f"{lab:>9}" for lab in labels)]
    lines += [f"{lab:>9}" + "".join(f"{n:>9}" for n in row) for lab, row in zip(labels, matrix)]
    report = classification_report(truth, pred, labels=labels, zero_division=0)
    return accuracy_score(truth, pred), report + "\nconfusion matrix (rows = truth)\n" + "\n".join(lines)


if __name__ == "__main__":
    from triage.clean import load_records, split_by_date

    train_set, test_set = split_by_date(load_records())
    for field in ("component", "severity"):
        model = train(train_set, field)
        accuracy, report = evaluate(model, test_set, field)
        print(f"== {field}: accuracy {accuracy:.2f} on {len(test_set)} test reports")
        print(report)

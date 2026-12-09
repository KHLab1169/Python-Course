# --- triage/embed.py ---
"""Text embedders behind one interface, and a small similarity index."""
from dataclasses import dataclass
from typing import Protocol

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

from triage.clean import Record


class Embedder(Protocol):
    def fit(self, texts: list[str]) -> None: ...
    def encode(self, texts: list[str]) -> np.ndarray: ...


class TfidfEmbedder:
    """Word and word-pair TF-IDF: fast, offline, a strong baseline."""

    def __init__(self) -> None:
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, stop_words="english")

    def fit(self, texts: list[str]) -> None:
        self.vectorizer.fit(texts)

    def encode(self, texts: list[str]) -> np.ndarray:
        return self.vectorizer.transform(texts).toarray()


class SbertEmbedder:
    """Sentence-transformers embeddings (pip install sentence-transformers)."""

    def __init__(self, model_name: str = "all-MiniLM-L6-v2") -> None:
        from sentence_transformers import SentenceTransformer  # optional dependency
        self.model = SentenceTransformer(model_name)

    def fit(self, texts: list[str]) -> None:
        pass  # pretrained, nothing to fit

    def encode(self, texts: list[str]) -> np.ndarray:
        return np.asarray(self.model.encode(texts, normalize_embeddings=True))


def make_embedder(name: str = "tfidf") -> Embedder:
    return SbertEmbedder() if name == "sbert" else TfidfEmbedder()


@dataclass(frozen=True)
class Hit:
    record: Record
    score: float


class Index:
    """Stores one vector per report and answers nearest-neighbour queries."""

    def __init__(self, embedder: Embedder) -> None:
        self.embedder = embedder
        self.records: list[Record] = []
        self.vectors = np.zeros((0, 0))

    def build(self, records: list[Record]) -> "Index":
        self.records = list(records)
        texts = [r.full_text for r in self.records]
        self.embedder.fit(texts)
        self.vectors = self.embedder.encode(texts)
        return self

    def search(self, text: str, k: int = 5, before: str | None = None, exclude: int | None = None) -> list[Hit]:
        """Top-k most similar stored reports, optionally only those created before a date."""
        query = self.embedder.encode([text])[0]
        scores = self.vectors @ query
        hits = [Hit(r, float(s)) for r, s in zip(self.records, scores)
                if r.number != exclude and (before is None or r.created_at < before)]
        return sorted(hits, key=lambda h: h.score, reverse=True)[:k]


if __name__ == "__main__":
    from triage.clean import load_records

    index = Index(make_embedder("tfidf")).build(load_records())
    for hit in index.search("Login gives error 500 after I reset my password", k=3):
        print(f"#{hit.record.number:<3} {hit.score:.2f}  {hit.record.title}")

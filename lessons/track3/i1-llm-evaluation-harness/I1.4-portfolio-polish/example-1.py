from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

chunks = {
    "returns-1": "You can return any unused item within 30 days of delivery for a full refund.",
    "returns-2": "Mattresses, underwear and opened software cannot be returned for hygiene or licensing reasons.",
    "shipping-1": "Standard shipping takes 3 to 5 business days. Express shipping arrives the next business day.",
    "shipping-2": "We ship to Canada and the United States. International shipping is not available.",
    "warranty-1": "Electronics include a one-year warranty covering manufacturing defects.",
}
golden = [
    ("Can I return an item I haven't used?", "returns-1"),
    ("Can I return opened software?", "returns-2"),
    ("Do you offer international shipping to France?", "shipping-2"),
    ("How fast is express shipping?", "shipping-1"),
    ("Can I send something back for a refund?", "returns-1"),
    ("My headphones broke after six months, what now?", "warranty-1"),
]
ids = list(chunks)
vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
matrix = vectorizer.fit_transform(chunks.values())

def retrieve(question, k):
    scores = cosine_similarity(vectorizer.transform([question]), matrix)[0]
    return [ids[i] for i in scores.argsort()[::-1][:k] if scores[i] > 0]     # no shared words, no result

for k in (1, 3):
    hits = [expected in retrieve(q, k) for q, expected in golden]
    print(f"recall@{k}: {sum(hits) / len(hits):.0%}")
for q, expected in golden:
    top = (retrieve(q, 1) or ["(nothing)"])[0]
    print(f"{'ok  ' if top == expected else 'MISS'} {q[:48]:50} -> {top}")
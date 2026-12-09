from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

chunks = [
    "You can return any bike within 30 days of delivery for a full refund.",
    "Express delivery takes 1 to 2 business days and costs $40.",
    "Frames have a lifetime warranty for the original owner.",
]
vectorizer = TfidfVectorizer(stop_words="english")
matrix = vectorizer.fit_transform(chunks)

for question in ["How much is express delivery?", "What is the CEO's salary?"]:
    scores = cosine_similarity(vectorizer.transform([question]), matrix)[0]
    best = scores.argmax()
    print(f"{question!r}")
    print(f"  best score {scores[best]:.2f}: {chunks[best] if scores[best] > 0 else '(nothing relevant)'}")
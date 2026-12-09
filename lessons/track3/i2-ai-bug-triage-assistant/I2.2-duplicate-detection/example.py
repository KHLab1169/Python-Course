from sklearn.feature_extraction.text import TfidfVectorizer

reports = [
    "Login fails with error 500 after password reset",
    "Cannot log in after changing my password, server error 500",
    "Dark mode setting lost after page reload",
    "Upload of a 3 GB file times out",
]

vectorizer = TfidfVectorizer(stop_words="english")
vectors = vectorizer.fit_transform(reports)   # one row per report, already L2-normalised
similarity = (vectors @ vectors.T).toarray()  # dot product of unit vectors = cosine similarity

for i, row in enumerate(similarity):
    print(f"report {i}:", " ".join(f"{score:.2f}" for score in row))

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

earlier = {
    101: "Editor crashes when saving a large file",
    118: "Dark theme colours wrong in settings panel",
    131: "Login fails with error 500 after password reset",
    156: "Sync stops when laptop wakes from sleep",
    170: "Autosave makes typing lag in big documents",
}
new_reports = {
    210: ("App crashes on save with big files", 101),
    214: ("Cannot sign in since I changed my password", 131),
    219: ("Synchronisation halts after resume from sleep", 156),
}
vec = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), sublinear_tf=True)
matrix = vec.fit_transform(earlier.values())
ids = list(earlier)

hits = {1: 0, 3: 0}
for nid, (text, true_dup) in new_reports.items():
    scores = cosine_similarity(vec.transform([text]), matrix)[0]
    ranked = sorted(zip(ids, scores), key=lambda p: -p[1])
    for k in hits:
        hits[k] += true_dup in [i for i, _ in ranked[:k]]
    top = ", ".join(f"#{i} {s:.2f}" for i, s in ranked[:3])
    print(f"#{nid} true #{true_dup}: {top}")
print({f"recall@{k}": f"{h / len(new_reports):.0%}" for k, h in hits.items()})
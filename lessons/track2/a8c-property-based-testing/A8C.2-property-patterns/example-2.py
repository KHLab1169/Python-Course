import random


def search(query, docs):
    return [d for d in docs if query in d][:3]  # bug: silently keeps only three


rng = random.Random(4)
words = ["cat", "cap", "car", "dog"]
for attempt in range(1, 200):
    docs = [rng.choice(words) for _ in range(rng.randint(0, 5))]
    extra = rng.choice(words)
    before = set(search("ca", docs))
    after = set(search("ca", [extra] + docs))
    if not before <= after:
        print(f"try {attempt}: adding {extra!r} to {docs} lost {sorted(before - after)}")
        break

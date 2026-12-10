import math
from collections import Counter

SYNONYMS = {"synchronisation": "sync", "halts": "stops", "resume": "wake", "wakes": "wake",
            "sign": "login", "signin": "login", "log": "login", "crashes": "crash", "crash": "crash"}
STOP = {"the", "a", "when", "from", "after", "in", "on", "with", "my", "i", "since"}

def vector(text, normalise):
    words = [w.strip(".,").lower() for w in text.split()]
    words = [SYNONYMS.get(w, w) if normalise else w for w in words if w not in STOP]
    return Counter(words)

def cosine(a, b):
    dot = sum(a[w] * b[w] for w in a)
    return dot / (math.sqrt(sum(v * v for v in a.values())) * math.sqrt(sum(v * v for v in b.values())) or 1)

pair = ("Sync stops when laptop wakes from sleep", "Synchronisation halts after resume from sleep")
for normalise in (False, True):
    print(f"{'meaning-aware' if normalise else 'exact words  '}: similarity {cosine(vector(pair[0], normalise), vector(pair[1], normalise)):.2f}")
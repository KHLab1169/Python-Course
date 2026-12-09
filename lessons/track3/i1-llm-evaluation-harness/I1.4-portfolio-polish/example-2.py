from collections import defaultdict

DOCS = {"returns-1": "Unused items can be returned within 30 days.", "returns-2": "Mattresses cannot be returned.",
        "shipping-2": "We ship to Canada and the United States only."}

def retrieve(question):
    words = set(question.lower().replace("?", "").split())
    return max(DOCS, key=lambda d: len(words & set(DOCS[d].lower().replace(".", "").split())))

def fake_generate(question, chunk_id):
    return f"{DOCS[chunk_id]} [{chunk_id}]"

golden = [
    {"q": "How many days can items be returned?", "source": "returns-1", "must": "30 days", "tag": "returns"},
    {"q": "Can mattresses be returned?", "source": "returns-2", "must": "cannot", "tag": "returns"},
    {"q": "Do you ship to France?", "source": "shipping-2", "must": "canada", "tag": "shipping"},
    {"q": "Which countries do you ship to?", "source": "shipping-2", "must": "united states", "tag": "shipping"},
]
stats = defaultdict(lambda: {"retrieved": 0, "answered": 0, "n": 0})
for case in golden:
    chunk = retrieve(case["q"])
    answer = fake_generate(case["q"], chunk)
    s = stats[case["tag"]]
    s["n"] += 1
    s["retrieved"] += chunk == case["source"]
    s["answered"] += case["must"] in answer.lower() and f"[{case['source']}]" in answer

print(f"{'tag':10} {'retrieval':>10} {'answers':>8}")
for tag, s in stats.items():
    print(f"{tag:10} {s['retrieved'] / s['n']:>10.0%} {s['answered'] / s['n']:>8.0%}")
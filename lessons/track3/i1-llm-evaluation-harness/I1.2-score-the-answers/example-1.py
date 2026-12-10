import re

def check(answer, must_include=(), must_not_include=(), max_words=None):
    text = answer.lower()
    failures = []
    for fact in must_include:
        options = [o.strip().lower() for o in fact.split("|")]      # "30 days|thirty days"
        if not any(re.search(rf"\b{re.escape(o)}\b", text) for o in options):
            failures.append(f"missing: {fact}")
    for bad in must_not_include:
        if re.search(rf"\b{re.escape(bad.lower())}\b", text):
            failures.append(f"forbidden: {bad}")
    if max_words and len(answer.split()) > max_words:
        failures.append(f"too long: {len(answer.split())} words")
    return failures or ["pass"]

cases = [
    ("You have thirty days to return unused items.", ["30 days|thirty days"], ["store credit only"]),
    ("Returns are accepted for 3 days.", ["30 days|thirty days"], []),
    ("Within 30 days, but only for store credit only.", ["30 days"], ["store credit only"]),
]
for answer, inc, exc in cases:
    print(f"{answer[:45]:47} {check(answer, inc, exc, max_words=12)}")
from collections import Counter

LEVELS = ["S1", "S2", "S3", "S4"]
truth = ["S1", "S2", "S2", "S3", "S3", "S3", "S4", "S4", "S2", "S1"]
model = ["S1", "S2", "S3", "S3", "S3", "S2", "S4", "S3", "S2", "S2"]
keyword_baseline = ["S1" if t == "S1" else "S3" for t in truth]      # e.g. "crash" -> S1, else S3

def report(name, predicted):
    accuracy = sum(p == t for p, t in zip(predicted, truth)) / len(truth)
    off_by_two = sum(abs(LEVELS.index(p) - LEVELS.index(t)) >= 2 for p, t in zip(predicted, truth))
    print(f"{name:16} accuracy {accuracy:.0%}, predictions two or more levels off: {off_by_two}")

report("model", model)
report("keyword baseline", keyword_baseline)

pairs = Counter(zip(truth, model))
print("\ntrue\\pred " + " ".join(f"{l:>3}" for l in LEVELS))
for t in LEVELS:
    print(f"{t:9} " + " ".join(f"{pairs[(t, p)]:>3}" for p in LEVELS))
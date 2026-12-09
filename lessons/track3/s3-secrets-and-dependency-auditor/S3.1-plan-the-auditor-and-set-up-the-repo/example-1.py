import math
from collections import Counter

def entropy(s):
    counts = Counter(s)
    return max(0.0, -sum(n / len(s) * math.log2(n / len(s)) for n in counts.values()))

samples = {
    "english word": "configuration",
    "repeated": "aaaaaaaaaaaaaaaaaaaa",
    "placeholder": "your-api-key-goes-here",
    "uuid": "3f2504e0-4f89-11d3-9a0c-0305e82c3301",
    "base64 secret": "wJalrXUtnFEMI/K7MDENG/bPxRfiCYzEXAMPLEKEY",
    "hex token": "9b1f3c7e2a4d8f60b5e1c9a7d3f2e8b4",
}
for label, s in samples.items():
    e = entropy(s)
    print(f"{label:14} {e:4.2f} bits/char  {'SUSPICIOUS' if e >= 4.0 and len(s) >= 20 else ''}")
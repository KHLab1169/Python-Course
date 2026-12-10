name = "  ada lovelace  "
clean = name.strip().title()
print(repr(name), "->", repr(clean))

bill, tip, people = 84.50, 0.18, 3
share = bill * (1 + tip) / people
print(f"{'Each pays':<12}|{share:>10.2f}")
print(f"{'Tip':<12}|{tip:>10.0%}")
print(f"{'Big number':<12}|{1234567.891:>10,.1f}")
print(f"{share=:.3f}")
print(clean[::-1], clean[:3], clean.split())
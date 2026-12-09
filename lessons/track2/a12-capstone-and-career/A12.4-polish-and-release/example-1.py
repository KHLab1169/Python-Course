commits = [
    "feat: split tips by hours worked",
    "fix: back-to-back shifts were refused",
    "docs: add architecture diagram",
    "feat: reject overlapping shifts",
    "chore: bump ruff",
    "fix: tip split could lose a cent",
    "feat!: shifts API now uses ISO times (breaking)",
]
sections = {"Breaking": [], "Added": [], "Fixed": [], "Docs": []}
for message in commits:
    kind, _, text = message.partition(": ")
    if kind.endswith("!"):
        sections["Breaking"].append(text)
    elif kind == "feat":
        sections["Added"].append(text)
    elif kind == "fix":
        sections["Fixed"].append(text)
    elif kind == "docs":
        sections["Docs"].append(text)

bump = "major" if sections["Breaking"] else "minor" if sections["Added"] else "patch"
print(f"## v1.0.0 ({bump} release)")
for title, items in sections.items():
    if items:
        print(f"\n### {title}")
        for item in items:
            print(f"- {item[0].upper()}{item[1:]}")
log = """a1f3c2e feat(tips): split tips by hours worked
9b2d7e1 fix(shifts): allow back-to-back shifts
77c0e4a docs: add architecture diagram
5e9a113 test(tips): property test that shares sum to the total
c2d8f90 feat(api)!: times are now ISO 8601 strings
0d4b6aa chore: bump dependencies"""

sections = {"Breaking changes": [], "Features": [], "Fixes": []}
for line in log.splitlines():
    sha, message = line.split(" ", 1)
    kind, summary = message.split(": ", 1)
    if kind.endswith("!"):
        sections["Breaking changes"].append(summary)
    elif kind.startswith("feat"):
        sections["Features"].append(summary)
    elif kind.startswith("fix"):
        sections["Fixes"].append(summary)

for title, items in sections.items():
    if items:
        print(f"## {title}")
        print("\n".join(f"- {s}" for s in items))
bump = "major" if sections["Breaking changes"] else "minor" if sections["Features"] else "patch"
print(f"\nnext version: {bump} bump")
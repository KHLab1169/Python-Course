import re

commits = [
    "feat: rate finished books from 1 to 5",
    "fix: 409 instead of 500 when finishing an unread book",
    "docs: architecture sketch in README",
    "feat(stats): books finished per month",
    "chore: bump ruff",
]
SECTIONS = {"feat": "Added", "fix": "Fixed", "docs": "Documentation"}
pattern = re.compile(r"^(?P<type>\w+)(\((?P<scope>[^)]+)\))?: (?P<msg>.+)$")

notes: dict[str, list[str]] = {}
for line in commits:
    m = pattern.match(line)
    if m and m["type"] in SECTIONS:
        scope = f"**{m['scope']}**: " if m["scope"] else ""
        notes.setdefault(SECTIONS[m["type"]], []).append(f"- {scope}{m['msg']}")

print("## [1.0.0] - 2026-11-30")
for section, items in notes.items():
    print(f"\n### {section}\n" + "\n".join(items))

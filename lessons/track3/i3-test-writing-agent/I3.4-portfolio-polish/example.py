rows = [
    {"module": "pricing", "coverage": 100.0, "mutation": 1.0, "steps": 4},
    {"module": "slugify", "coverage": 92.3, "mutation": 0.67, "steps": 6},
]

headers = list(rows[0])
lines = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
for row in rows:
    cells = [f"{v:.0%}" if k == "mutation" else str(v) for k, v in row.items()]
    lines.append("| " + " | ".join(cells) + " |")
print("\n".join(lines))

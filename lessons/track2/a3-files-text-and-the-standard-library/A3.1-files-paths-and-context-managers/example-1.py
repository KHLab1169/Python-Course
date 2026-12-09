from pathlib import Path

root = Path("project")
for name in ["src/app.py", "src/util.py", "tests/test_app.py", "README.md", "data/2026/log.txt"]:
    p = root / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(f"# {p.name}\n", encoding="utf-8")

readme = root / "README.md"
print(readme.name, readme.stem, readme.suffix, readme.parent, readme.with_suffix(".txt").name)
print(sorted(str(p.relative_to(root)) for p in root.rglob("*.py")))
print([p.name for p in sorted(root.iterdir())])
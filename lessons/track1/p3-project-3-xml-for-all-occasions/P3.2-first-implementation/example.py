from pathlib import Path

site = Path("demo_site")
(site / "blog" / "2026").mkdir(parents=True, exist_ok=True)
(site / "index.html").write_text("<h1>Home</h1>")
(site / "blog" / "2026" / "first.html").write_text("<h1>First post</h1>")

for path in sorted(site.rglob("*")):
    kind = "folder" if path.is_dir() else f"{path.stat().st_size} bytes"
    print(path, "-", kind)

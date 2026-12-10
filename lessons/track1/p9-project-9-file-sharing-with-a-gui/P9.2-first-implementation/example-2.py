import tempfile
from pathlib import Path

folder = Path(tempfile.mkdtemp())
for name in ["map.png", "recipe.txt", ".hidden"]:
    (folder / name).write_text("x")
(folder / "old").mkdir()

def visible_files(folder):
    return sorted(p.name for p in folder.iterdir() if p.is_file() and not p.name.startswith("."))

print(visible_files(folder))
(folder / "song.mp3").write_text("x")
print(visible_files(folder))
from pathlib import Path
import tempfile

OK, NOT_FOUND, ACCESS_DENIED = 1, 2, 3
folder = Path(tempfile.mkdtemp()).resolve()
(folder / "recipe.txt").write_text("scones")

def handle(name):
    path = (folder / name).resolve()
    if not path.is_relative_to(folder):
        return ACCESS_DENIED, ""
    if not path.is_file():
        return NOT_FOUND, ""
    return OK, path.read_text()

names = {OK: "OK", NOT_FOUND: "NOT_FOUND", ACCESS_DENIED: "ACCESS_DENIED"}
for request in ["recipe.txt", "pie.txt", "../../etc/passwd", "/etc/hostname"]:
    code, data = handle(request)
    print(f"{request:18} {names[code]:14} {data!r}")
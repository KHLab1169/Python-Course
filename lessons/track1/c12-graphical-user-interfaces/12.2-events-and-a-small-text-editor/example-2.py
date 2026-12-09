from pathlib import Path

def load_file(path):
    return Path(path).read_text(encoding="utf-8") if Path(path).exists() else ""

def save_file(path, text):
    Path(path).write_text(text, encoding="utf-8")

print(repr(load_file("missing.txt")))
save_file("notes.txt", "Buy tea\nCall Ada ☎")
print(load_file("notes.txt"))
print(load_file("notes.txt").count("\n") + 1, "lines")
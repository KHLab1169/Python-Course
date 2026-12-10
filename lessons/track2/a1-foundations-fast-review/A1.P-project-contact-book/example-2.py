import json
import os
from pathlib import Path

PATH = Path("contacts.json")

def save(book):
    tmp = PATH.with_suffix(".tmp")
    tmp.write_text(json.dumps(book, indent=2))
    os.replace(tmp, PATH)                     # atomic: the old file or the new one, never half

def load():
    try:
        return json.loads(PATH.read_text())
    except FileNotFoundError:
        return {}

def run(lines):
    book = load()
    for line in lines:
        match line.split(maxsplit=1):
            case ["add", rest]:
                name, _, phone = rest.rpartition(" ")
                book[name.casefold()] = {"name": name, "phone": phone}
                print(f"added {name}")
            case ["list"]:
                print("; ".join(f"{c['name']} {c['phone']}" for c in book.values()) or "(empty)")
            case ["quit"]:
                break
            case _:
                print(f"unknown command: {line!r}")
    save(book)

run(["list", "add Ada Lovelace 555-0100", "add Ben Ng 555-0142", "dance", "quit", "list"])
print("after restart:", sorted(load()))
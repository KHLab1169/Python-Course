import re

def key(name):
    return " ".join(name.split()).casefold()

def add(book, name, phone):
    if not re.fullmatch(r"[\d\s()+-]{7,}", phone):
        raise ValueError(f"{phone!r} does not look like a phone number")
    if key(name) in book:
        raise KeyError(f"{name.strip()} is already in the book")
    book[key(name)] = {"name": " ".join(name.split()), "phone": phone}

def find(book, text):
    return [c for k, c in sorted(book.items()) if text.casefold() in k]

book = {}
add(book, "Ada Lovelace", "555-0100")
add(book, "Alan  Turing", "+44 20 7946 0000")
for name, phone in [(" ada lovelace ", "555-0199"), ("Grace Hopper", "call me")]:
    try:
        add(book, name, phone)
    except (KeyError, ValueError) as error:
        print("refused:", error.args[0])
print([c["name"] for c in find(book, "a")], find(book, "turing"))
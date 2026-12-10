from operator import itemgetter

books = [
    {"title": "Dune", "author": "Herbert", "year": 1965},
    {"title": "Emma", "author": "Austen", "year": 1815},
    {"title": "Persuasion", "author": "Austen", "year": 1817},
    {"title": "Children of Dune", "author": "Herbert", "year": 1976},
]
print([b["title"] for b in sorted(books, key=itemgetter("year"))])
print([b["title"] for b in sorted(books, key=lambda b: (b["author"], -b["year"]))])
print(max(books, key=itemgetter("year"))["title"])

words = ["banana", "Apple", "cherry", "apple", "Date"]
print(sorted(words), sorted(words, key=str.casefold))
result = words.sort()
print(result, words)
from operator import itemgetter

books = [
    {"title": "Fluent Python", "year": 2022, "pages": 1012},
    {"title": "Python Crash Course", "year": 2019, "pages": 544},
    {"title": "Effective Python", "year": 2019, "pages": 480},
]
for b in sorted(books, key=itemgetter("year", "title")):
    print(b["year"], b["title"])
print(max(books, key=itemgetter("pages"))["title"])

words = ["pear", "Fig", "apple", "date"]
print(sorted(words))                 # capitals sort before lowercase
print(sorted(words, key=str.lower))
print(sorted(words, key=len))        # equal lengths keep their order
words.sort(reverse=True)             # sorts in place, returns None
print(words)
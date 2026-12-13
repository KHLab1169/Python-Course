class Book:
    def __init__(self, title, author, year=None):
        self.title = title
        self.author = author
        self.year = year


books = [Book("Dune", "Frank Herbert", 1965), Book("Untitled notes", "Me")]
print(books)

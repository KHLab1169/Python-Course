class Book:
    def __init__(self, title, author, year=None):
        self.title = title
        self.author = author
        self.year = year            # None means "not known"

    def __repr__(self):
        if self.year is None:
            return f"Book({self.title!r}, {self.author!r})"
        return f"Book({self.title!r}, {self.author!r}, {self.year})"


books = [Book("Dune", "Frank Herbert", 1965), Book("Untitled notes", "Me")]
print(books)
print(books[0].year, books[1].year)
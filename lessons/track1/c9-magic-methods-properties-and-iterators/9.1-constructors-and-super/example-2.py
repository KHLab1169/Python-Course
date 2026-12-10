class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __repr__(self):
        return f"{type(self).__name__}({self.title!r}, {self.author!r}, {self.year})"

class Ebook(Book):
    def __init__(self, title, author, year, size_mb):
        super().__init__(title, author, year)
        self.size_mb = size_mb

    def __repr__(self):
        return super().__repr__()[:-1] + f", size_mb={self.size_mb})"

shelf = [Book("Dune", "Frank Herbert", 1965), Ebook("Emma", "Jane Austen", 1815, 1.2)]
print(shelf)
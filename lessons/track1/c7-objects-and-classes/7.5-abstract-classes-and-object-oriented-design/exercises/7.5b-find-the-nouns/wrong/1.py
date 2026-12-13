class Library:
    def __init__(self):
        self.books = []
        self.loans = []

    def borrow(self, member, title):
        self.loans.append((member, title))

    def return_book(self, title):
        self.loans = [loan for loan in self.loans if loan[1] != title]


library = Library()
library.borrow("Ana", "Dune")
print(library.loans)

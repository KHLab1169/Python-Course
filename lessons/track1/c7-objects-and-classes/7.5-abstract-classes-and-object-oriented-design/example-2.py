# "A member borrows a book from the library. A loan lasts 14 days.
#  The library lists overdue loans."
#  Nouns: member, book, library, loan   Verbs: borrow, list overdue
from datetime import date, timedelta

class Book:
    def __init__(self, title):
        self.title = title

class Loan:
    def __init__(self, book, member, start):
        self.book, self.member, self.due = book, member, start + timedelta(days=14)

    def is_overdue(self, today):
        return today > self.due

class Library:
    def __init__(self):
        self.loans = []

    def borrow(self, book, member, today):
        self.loans.append(Loan(book, member, today))

    def overdue(self, today):
        return [f"{l.member}: {l.book.title}" for l in self.loans if l.is_overdue(today)]

lib = Library()
lib.borrow(Book("Dune"), "Ada", date(2026, 11, 1))
lib.borrow(Book("Emma"), "Ben", date(2026, 11, 15))
print(lib.overdue(date(2026, 11, 20)))
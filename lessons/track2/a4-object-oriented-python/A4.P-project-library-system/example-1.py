from dataclasses import dataclass, field
from datetime import date, timedelta

class LibraryError(Exception): pass
class NotAvailable(LibraryError): pass
class LimitReached(LibraryError): pass
class HasOverdue(LibraryError): pass

@dataclass(frozen=True)
class Book:
    isbn: str
    title: str

@dataclass
class Loan:
    isbn: str
    member: str
    due: date

@dataclass
class Library:
    books: dict = field(default_factory=dict)
    copies: dict = field(default_factory=dict)
    loans: list = field(default_factory=list)
    MAX_LOANS = 3

    def add(self, book, copies=1):
        self.books[book.isbn] = book
        self.copies[book.isbn] = self.copies.get(book.isbn, 0) + copies

    def lend(self, isbn, member, today):
        mine = [l for l in self.loans if l.member == member]
        if any(l.due < today for l in mine):
            raise HasOverdue(f"{member} has an overdue book")
        if len(mine) >= self.MAX_LOANS:
            raise LimitReached(f"{member} already has {self.MAX_LOANS} loans")
        out = sum(l.isbn == isbn for l in self.loans)
        if out >= self.copies.get(isbn, 0):
            raise NotAvailable(f"no copies of {self.books[isbn].title} left")
        self.loans.append(Loan(isbn, member, today + timedelta(days=14)))

lib = Library()
lib.add(Book("111", "Dune"), copies=1)
lib.add(Book("222", "Emma"), copies=5)
day = date(2026, 11, 1)
for isbn, member, when in [("111", "ada", day), ("111", "ben", day), ("222", "ada", day), ("222", "ada", day),
                           ("222", "ada", day), ("222", "ben", day + timedelta(days=20)), ("222", "ada", day + timedelta(days=20))]:
    try:
        lib.lend(isbn, member, when)
        print(f"{when} lent {lib.books[isbn].title} to {member}")
    except LibraryError as error:
        print(f"{when} refused ({type(error).__name__}): {error}")
from dataclasses import dataclass, field
from datetime import date, timedelta


@dataclass(frozen=True)
class Book:
    isbn: str
    title: str
    author: str


@dataclass(frozen=True)
class Member:
    member_id: str
    name: str


@dataclass
class Loan:
    isbn: str
    member_id: str
    borrowed: date
    due: date
    returned: date | None = None


class LibraryError(Exception):
    pass


@dataclass
class Library:
    books: dict[str, Book] = field(default_factory=dict)
    members: dict[str, Member] = field(default_factory=dict)
    loans: list[Loan] = field(default_factory=list)

    def add_book(self, book):
        self.books[book.isbn] = book

    def add_member(self, member):
        self.members[member.member_id] = member

    def active_loans(self, member_id=None):
        return [l for l in self.loans
                if l.returned is None and (member_id is None or l.member_id == member_id)]

    def is_available(self, isbn):
        return all(l.isbn != isbn for l in self.active_loans())

    def checkout(self, isbn, member_id, today):
        if isbn not in self.books or member_id not in self.members:
            raise LibraryError("unknown book or member")
        if not self.is_available(isbn):
            raise LibraryError(f"{self.books[isbn].title} is already on loan")
        loan = Loan(isbn, member_id, today, today + timedelta(days=14))
        self.loans.append(loan)
        return loan

    def return_book(self, isbn, today):
        for loan in self.active_loans():
            if loan.isbn == isbn:
                loan.returned = today
                return loan
        raise LibraryError(f"{isbn} is not on loan")


if __name__ == "__main__":
    lib = Library()
    lib.add_book(Book("9780441013593", "Dune", "Frank Herbert"))
    lib.add_member(Member("m1", "Noor"))
    loan = lib.checkout("9780441013593", "m1", date(2026, 10, 1))
    print(loan)
    try:
        lib.checkout("9780441013593", "m1", date(2026, 10, 2))
    except LibraryError as e:
        print("LibraryError:", e)
    lib.return_book("9780441013593", date(2026, 10, 10))
    assert lib.is_available("9780441013593")
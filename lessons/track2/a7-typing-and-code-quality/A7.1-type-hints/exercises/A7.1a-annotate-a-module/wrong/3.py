from dataclasses import dataclass, field
from typing import Any
from datetime import date, timedelta


@dataclass(frozen=True)
class Book:
    isbn: str
    title: str


@dataclass
class Loan:
    isbn: str
    member: str
    due: date
    returned: date | None = None


@dataclass
class Library:
    books: dict[str, Book] = field(default_factory=dict)
    loans: list[Loan] = field(default_factory=list)

    def add(self, book: Book) -> None:
        self.books[book.isbn] = book

    def checkout(self, isbn: str, member: str, today: date) -> Loan:
        loan = Loan(isbn, member, today + timedelta(days=14))
        self.loans.append(loan)
        return loan

    def find_loan(self, isbn: str) -> Any:
        for loan in self.loans:
            if loan.isbn == isbn and loan.returned is None:
                return loan
        return None

    def overdue(self, today: date) -> list[Loan]:
        return [
            loan for loan in self.loans if loan.returned is None and loan.due < today
        ]


if __name__ == "__main__":
    lib = Library()
    lib.add(Book("111", "Fluent Python"))
    lib.checkout("111", "ada", date(2026, 1, 1))
    loan = lib.find_loan("111")
    assert loan is not None  # narrows Loan | None to Loan
    print(loan.due, len(lib.overdue(date(2026, 2, 1))))

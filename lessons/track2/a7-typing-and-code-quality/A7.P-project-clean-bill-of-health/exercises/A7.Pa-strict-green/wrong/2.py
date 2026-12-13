"""A small library system that passes mypy --strict and ruff."""

import json
from dataclasses import asdict, dataclass, field
from datetime import date, timedelta
from pathlib import Path
from typing import TypedDict

LOAN_DAYS = 14
MAX_LOANS = 3
FINE_PER_DAY_CENTS = 25


class LoanError(Exception):
    """Raised when a loan breaks a library rule."""


@dataclass(frozen=True)
class Book:
    isbn: str
    title: str
    author: str


@dataclass(frozen=True)
class Member:
    member_id: int
    name: str


@dataclass
class Loan:
    isbn: str
    member_id: int
    due: date
    returned: date | None = None


class LoanRecord(TypedDict):
    isbn: str
    member_id: int
    due: str
    returned: str | None


@dataclass
class Library:
    books: dict[str, Book] = field(default_factory=dict)
    members: dict[int, Member] = field(default_factory=dict)
    loans: list[Loan] = field(default_factory=list)

    def open_loans(self, member_id: int | None = None) -> list[Loan]:
        return [
            loan
            for loan in self.loans
            if loan.returned is None
            and (member_id is None or loan.member_id == member_id)
        ]

    def checkout(self, isbn: str, member_id: int, today: date) -> Loan:
        if isbn not in self.books or member_id not in self.members:
            raise LoanError("unknown book or member")
        if any(loan.isbn == isbn for loan in self.open_loans()):
            raise LoanError(f"{isbn} is already on loan")
        if len(self.open_loans(member_id)) >= MAX_LOANS:
            raise LoanError(f"member {member_id} has {MAX_LOANS} books already")
        loan = Loan(isbn, member_id, today + timedelta(days=LOAN_DAYS))
        self.loans.append(loan)
        return loan

    def return_book(self, isbn: str, today: date) -> int:
        """Close the loan and return the fine in cents."""
        for loan in self.open_loans():
            if loan.isbn == isbn:
                loan.returned = today
                late_days = max(0, (today - loan.due).days - 1)
                return late_days * FINE_PER_DAY_CENTS
        raise LoanError(f"{isbn} is not on loan")

    def save(self, path: Path) -> None:
        records: list[LoanRecord] = [
            {
                "isbn": loan.isbn,
                "member_id": loan.member_id,
                "due": loan.due.isoformat(),
                "returned": loan.returned.isoformat() if loan.returned else None,
            }
            for loan in self.loans
        ]
        data = {
            "books": [asdict(b) for b in self.books.values()],
            "members": [asdict(m) for m in self.members.values()],
            "loans": records,
        }
        path.write_text(json.dumps(data, indent=2))

    @classmethod
    def load(cls, path: Path) -> "Library":
        data = json.loads(path.read_text())
        lib = cls()
        for b in data["books"]:
            lib.books[b["isbn"]] = Book(**b)
        for m in data["members"]:
            lib.members[m["member_id"]] = Member(**m)
        for r in data["loans"]:
            returned = date.fromisoformat(r["returned"]) if r["returned"] else None
            due = date.fromisoformat(r["due"])
            lib.loans.append(Loan(r["isbn"], r["member_id"], due, returned))
        return lib


if __name__ == "__main__":
    import tempfile

    lib = Library()
    lib.books["111"] = Book("111", "Fluent Python", "Luciano Ramalho")
    lib.members[1] = Member(1, "Ada")
    start = date(2026, 1, 1)
    lib.checkout("111", 1, start)
    assert lib.return_book("111", start + timedelta(days=LOAN_DAYS + 4)) == 100
    path = Path(tempfile.gettempdir()) / "library.json"
    lib.save(path)
    assert Library.load(path) == lib
    print("library ok")

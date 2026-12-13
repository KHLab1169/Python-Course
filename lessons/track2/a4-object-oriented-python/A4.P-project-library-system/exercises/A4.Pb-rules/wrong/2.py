from dataclasses import dataclass, field
from datetime import date, timedelta

MAX_LOANS = 3
LOAN_DAYS = 14
FINE_PER_DAY_CENTS = 25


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


def fine_cents(loan, today):
    end = loan.returned or today
    return max(0, (end - loan.borrowed).days) * FINE_PER_DAY_CENTS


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
        mine = self.active_loans(member_id)
        if len(mine) >= MAX_LOANS:
            raise LibraryError(f"loan limit of {MAX_LOANS} reached")
        if any(l.due < today for l in mine):
            raise LibraryError("return overdue books first")
        loan = Loan(isbn, member_id, today, today + timedelta(days=LOAN_DAYS))
        self.loans.append(loan)
        return loan

    def return_book(self, isbn, today):
        for loan in self.active_loans():
            if loan.isbn == isbn:
                loan.returned = today
                return fine_cents(loan, today)
        raise LibraryError(f"{isbn} is not on loan")

    def fines_owed(self, member_id, today):
        return sum(fine_cents(l, today) for l in self.loans if l.member_id == member_id)


if __name__ == "__main__":
    lib = Library()
    for i, title in enumerate(["Dune", "Emma", "Ulysses", "Beloved"], start=1):
        lib.add_book(Book(f"isbn-{i}", title, "Various"))
    lib.add_member(Member("m1", "Noor"))
    start = date(2026, 10, 1)
    for i in range(1, 4):
        lib.checkout(f"isbn-{i}", "m1", start)
    try:
        lib.checkout("isbn-4", "m1", start)
    except LibraryError as e:
        print(start, "LibraryError:", e)
    fine = lib.return_book("isbn-1", start + timedelta(days=18))   # 4 days late
    print("fine on return:", fine, "cents")
    try:
        lib.checkout("isbn-4", "m1", start + timedelta(days=20))
    except LibraryError as e:
        print(start + timedelta(days=20), "LibraryError:", e)
    print("total owed on day 20:", lib.fines_owed("m1", start + timedelta(days=20)), "cents")
    assert fine == 100
    assert lib.fines_owed("m1", start + timedelta(days=20)) == 100 + 2 * 6 * 25

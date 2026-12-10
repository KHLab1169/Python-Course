# --- library.py ---
# A compact version of the module 4 library system, the code under test.
from dataclasses import dataclass, field
from datetime import date, timedelta

LOAN_DAYS = 14
FINE_PER_DAY = 0.25
MAX_FINE = 10.00


class LibraryError(Exception):
    pass


@dataclass(frozen=True)
class Book:
    isbn: str
    title: str


@dataclass
class Member:
    member_id: str
    name: str
    max_loans: int = 3
    fines: float = 0.0


@dataclass
class Loan:
    isbn: str
    member_id: str
    due: date


@dataclass
class Library:
    books: dict[str, Book] = field(default_factory=dict)
    members: dict[str, Member] = field(default_factory=dict)
    loans: dict[str, Loan] = field(default_factory=dict)  # keyed by isbn

    def add_book(self, book):
        if book.isbn in self.books:
            raise LibraryError(f"duplicate isbn {book.isbn}")
        self.books[book.isbn] = book

    def add_member(self, member):
        self.members[member.member_id] = member

    def loans_for(self, member_id):
        return [loan for loan in self.loans.values() if loan.member_id == member_id]

    def checkout(self, isbn, member_id, today):
        if isbn not in self.books:
            raise LibraryError(f"unknown book {isbn}")
        member = self.members.get(member_id)
        if member is None:
            raise LibraryError(f"unknown member {member_id}")
        if isbn in self.loans:
            raise LibraryError(f"{isbn} is already on loan")
        if member.fines > 0:
            raise LibraryError("member has unpaid fines")
        if len(self.loans_for(member_id)) >= member.max_loans:
            raise LibraryError("loan limit reached")
        loan = Loan(isbn, member_id, today + timedelta(days=LOAN_DAYS))
        self.loans[isbn] = loan
        return loan

    def return_book(self, isbn, today):
        loan = self.loans.pop(isbn, None)
        if loan is None:
            raise LibraryError(f"{isbn} is not on loan")
        days_late = max(0, (today - loan.due).days)
        fine = min(days_late * FINE_PER_DAY, MAX_FINE)
        self.members[loan.member_id].fines += fine
        return fine


# --- conftest.py ---
from datetime import date

import pytest

from library import Book, Library, Member


@pytest.fixture
def today():
    return date(2026, 3, 1)


@pytest.fixture
def lib():
    library = Library()
    for i in range(1, 6):
        library.add_book(Book(f"isbn-{i}", f"Book {i}"))
    library.add_member(Member("m1", "Ana"))
    library.add_member(Member("m2", "Ben", max_loans=1))
    return library


# --- test_library.py ---
from datetime import timedelta

import pytest

from library import MAX_FINE, Book, LibraryError


def test_checkout_sets_due_date_two_weeks_out(lib, today):
    loan = lib.checkout("isbn-1", "m1", today)
    assert loan.due == today + timedelta(days=14)
    assert "isbn-1" in lib.loans


def test_duplicate_isbn_rejected(lib):
    with pytest.raises(LibraryError, match="duplicate"):
        lib.add_book(Book("isbn-1", "Copy"))


@pytest.mark.parametrize(
    ("isbn", "member", "message"),
    [("isbn-99", "m1", "unknown book"), ("isbn-1", "nobody", "unknown member")],
)
def test_checkout_unknown_ids(lib, today, isbn, member, message):
    with pytest.raises(LibraryError, match=message):
        lib.checkout(isbn, member, today)


def test_cannot_borrow_a_book_already_on_loan(lib, today):
    lib.checkout("isbn-1", "m1", today)
    with pytest.raises(LibraryError, match="already on loan"):
        lib.checkout("isbn-1", "m2", today)


def test_loan_limit_is_per_member(lib, today):
    lib.checkout("isbn-1", "m2", today)
    with pytest.raises(LibraryError, match="limit"):
        lib.checkout("isbn-2", "m2", today)
    lib.checkout("isbn-2", "m1", today)  # other members are unaffected


def test_returning_frees_a_loan_slot(lib, today):
    lib.checkout("isbn-1", "m2", today)
    lib.return_book("isbn-1", today)
    lib.checkout("isbn-2", "m2", today)


@pytest.mark.parametrize(
    ("days_after_due", "fine"),
    [(-3, 0.0), (0, 0.0), (1, 0.25), (8, 2.0), (1000, MAX_FINE)],
    ids=["early", "on-due-date", "one-day-late", "eight-days-late", "capped"],
)
def test_fines(lib, today, days_after_due, fine):
    loan = lib.checkout("isbn-1", "m1", today)
    assert lib.return_book("isbn-1", loan.due + timedelta(days=days_after_due)) == fine
    assert lib.members["m1"].fines == fine


def test_unpaid_fines_block_new_loans(lib, today):
    loan = lib.checkout("isbn-1", "m1", today)
    lib.return_book("isbn-1", loan.due + timedelta(days=2))
    with pytest.raises(LibraryError, match="fines"):
        lib.checkout("isbn-2", "m1", today)


def test_return_of_book_not_on_loan(lib, today):
    with pytest.raises(LibraryError, match="not on loan"):
        lib.return_book("isbn-1", today)
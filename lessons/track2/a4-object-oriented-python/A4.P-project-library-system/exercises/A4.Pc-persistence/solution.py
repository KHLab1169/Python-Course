import json
import tempfile
from dataclasses import asdict, dataclass, field
from datetime import date, timedelta
from pathlib import Path

LOAN_DAYS = 14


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


def loan_to_dict(loan):
    d = asdict(loan)
    for key in ("borrowed", "due", "returned"):
        d[key] = d[key].isoformat() if d[key] else None
    return d


def loan_from_dict(d):
    dates = {k: date.fromisoformat(d[k]) if d[k] else None for k in ("borrowed", "due", "returned")}
    return Loan(d["isbn"], d["member_id"], **dates)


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
        if isbn not in self.books or member_id not in self.members or not self.is_available(isbn):
            raise LibraryError("cannot lend that book")
        self.loans.append(Loan(isbn, member_id, today, today + timedelta(days=LOAN_DAYS)))

    def to_dict(self):
        return {
            "books": [asdict(b) for b in self.books.values()],
            "members": [asdict(m) for m in self.members.values()],
            "loans": [loan_to_dict(l) for l in self.loans],
        }

    @classmethod
    def from_dict(cls, data):
        lib = cls()
        for b in data["books"]:
            lib.add_book(Book(**b))
        for m in data["members"]:
            lib.add_member(Member(**m))
        lib.loans = [loan_from_dict(l) for l in data["loans"]]
        return lib

    def save(self, path):
        Path(path).write_text(json.dumps(self.to_dict(), indent=2), encoding="utf-8")

    @classmethod
    def load(cls, path):
        return cls.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))


if __name__ == "__main__":
    lib = Library()
    lib.add_book(Book("isbn-1", "Dune", "Frank Herbert"))
    lib.add_book(Book("isbn-2", "Emma", "Jane Austen"))
    lib.add_member(Member("m1", "Noor"))
    lib.checkout("isbn-1", "m1", date(2026, 10, 1))
    lib.loans[0].returned = date(2026, 10, 9)
    lib.checkout("isbn-2", "m1", date(2026, 10, 12))
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "library.json"
        lib.save(path)
        print(path.read_text(encoding="utf-8")[:160], "...")
        restored = Library.load(path)
        print("round trip equal:", restored == lib)
        assert restored == lib
        assert restored.loans[1].returned is None
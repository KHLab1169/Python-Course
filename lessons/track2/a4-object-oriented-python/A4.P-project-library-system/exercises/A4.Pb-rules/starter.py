from dataclasses import dataclass, field
from datetime import date, timedelta

MAX_LOANS = 3
LOAN_DAYS = 14
FINE_PER_DAY_CENTS = 25


class LibraryError(Exception):
    pass


# Book, Member, Loan, Library as before, plus:
# - at most MAX_LOANS active loans per member
# - no new loans while a member has an overdue book
# - return_book(isbn, today) returns the fine in cents
# - fines_owed(member_id, today)

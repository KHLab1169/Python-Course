from dataclasses import dataclass, field
from datetime import date, timedelta


class LibraryError(Exception):
    pass


# Define Book(isbn, title, author), Member(member_id, name), Loan and Library
# Library needs add_book, add_member, checkout(isbn, member_id, today), return_book(isbn, today), is_available(isbn)

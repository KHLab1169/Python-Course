# Model

Book, Member and Loan classes with a Library coordinating them.

## Hints

- Make Book and Member frozen dataclasses with an id field each, and Loan a regular dataclass holding ids, the borrow date, the due date and an optional return date.
- Library keeps dict[str, Book], dict[str, Member] and a list of Loan objects, all created with field(default_factory=...).
- checkout checks that both ids exist and the book is not already on an active loan; return_book finds the active loan for that ISBN and sets returned.

## Explanation

Loans store ids rather than whole objects, which keeps the data easy to save later and avoids duplicate copies of a book drifting apart. Library is the only place that changes loans, so every rule has a single home. Availability is derived from the loan list instead of a separate flag on Book, so the two can never disagree.

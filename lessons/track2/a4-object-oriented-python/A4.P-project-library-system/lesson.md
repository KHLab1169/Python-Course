# Project: library system

A small domain model with rules and persistence.

## Idea

The project is a **library system**: books with copies, members who borrow them, loans with due dates, and rules (members may hold at most three loans, overdue members cannot borrow, a copy cannot be lent twice). It is a small **domain model**, the kind of object design that sits at the heart of most business applications.

Plan the objects and who owns what. Dataclasses fit the records: `Book` (frozen, identified by ISBN), `Member`, `Loan`. One coordinating object, `Library`, holds the collections and is the **only** place that changes state: `library.lend(isbn, member_id, today)` checks every rule, then creates the loan. Keeping the rules in one owner means no other code can bypass them, and the tests for each rule are obvious.

Use **custom exceptions** for rule violations (`LimitReached`, `NotAvailable`, `HasOverdue`), so the interface layer can show a precise message. Pass the date in rather than reading the clock inside, which makes overdue logic trivially testable. Finally, **persistence**: convert the state to plain dictionaries (`dataclasses.asdict`) and save JSON; loading rebuilds the objects. The domain code knows nothing about files, so the storage format can change later without touching the rules.

## How

- Dataclasses: `Book(isbn, title)` frozen; `Member(id, name)`; `Loan(isbn, member_id, due)`.
- `Library` owns dicts of books, members, copy counts and loans; all changes go through its methods.
- One exception class per rule, sharing a base `LibraryError`.
- Pass `today` into methods; never call `date.today()` inside the rules.
- Persistence: `asdict` to save, constructors to rebuild; keep it in separate functions.

## Common mistakes

**Rules scattered across the interface code.** Some path will skip a check. Keep them in one owner.

**Reading the clock inside business rules.** Tests cannot control time. Pass the date in.

**Saving objects with pickle for long-term data.** It is fragile and unsafe to load from others. Use JSON with explicit conversion.

## Key points

- Dataclasses for records; one coordinating object enforces every rule.
- A custom exception per rule, with a shared base class.
- Inject the date so time-based rules are testable.
- Keep persistence separate: `asdict` + JSON out, constructors back in.

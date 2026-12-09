# Examples for A4.P

## Worked example: Objects that coordinate through one owner

The rules live in Flight, the object that can see every seat. In the project, Library plays that role for books, members and loans.

## Example 1: The domain model and its rules

Every rule lives in `lend`, and each violation raises its own exception type, all catchable through the shared base class. Passing the date in made the overdue rule easy to exercise: twenty days later, Ada's loans from 1 November are overdue, while Ben can still borrow.

## Example 2: Saving and loading without touching the rules

`asdict` turns a dataclass into a plain dictionary; the date becomes an ISO string, the one type JSON cannot hold. Loading rebuilds real Loan objects with real dates, equal to the originals. The domain classes know nothing about JSON, so a database could replace this later.

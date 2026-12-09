# Examples for A10.4

## Worked example: Models, relationships and select()

Mapped[...] type hints define the columns and their nullability. Adding the author also saved both books, because the relationship cascades new objects into the session.

## Example 1: Models, a relationship and queries

Adding the authors with their books inserted all rows in one commit, with foreign keys filled in automatically. `book.author` and `.join(Author.books)` navigate the relationship without writing join conditions. Changing an attribute and committing issued the UPDATE for you.

## Example 2: Spotting and fixing the N+1 problem

Touching `a.books` lazily ran one query for the authors plus one per author: 21 queries for 20 authors. `selectinload` fetched all the books in a single extra query, two in total. Counting queries with an event listener is a quick way to catch this in tests.

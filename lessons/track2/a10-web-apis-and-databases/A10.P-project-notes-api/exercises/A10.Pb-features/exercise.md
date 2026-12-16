# Features

Notes CRUD scoped per user, with search and pagination.

## Hints

- Add a Note model with an owner_id foreign key. Every query starts from select(Note).where(Note.owner_id == user.id), so scoping is impossible to forget.
- When a user asks for someone else's note, answer 404 rather than 403 so the API does not reveal that the id exists. Put that check in one helper used by read, update and delete.
- For pagination take limit (bounded with Query(ge=1, le=100)) and offset, and return items plus total. Count with select(func.count()).select_from(stmt.subquery()). For search use ilike on title and body, and escape % and _ in the user's text.

## Explanation

Building every query from the owner filter makes per-user scoping structural instead of something each endpoint has to remember. Returning total alongside the page lets a client draw 'page 3 of 7'; a stable order (updated_at, then id) keeps pages from shuffling between requests. Escaping % and _ matters because they are LIKE wildcards: without it, searching for '%' would match every note.

## Checklist

- Notes CRUD scoped per user, with search and pagination
- Every query starts from the owner filter, and another user's note answers 404
- Search and pagination work together, and the reply includes the total
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints

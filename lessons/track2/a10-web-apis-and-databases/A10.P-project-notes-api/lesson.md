# Project: notes API

A small authenticated service.

## Idea

The project is a **notes API**: users register and log in, then create, read, update and delete their own notes, and never see anyone else's. It brings the module together: FastAPI routes and Pydantic models, a database through SQLAlchemy (or sqlite3), settings from the environment, tests with TestClient, and a Dockerfile.

**Authentication** is the new piece. Passwords are stored only as slow, salted **hashes** (with `bcrypt`, `argon2` or at least `hashlib.scrypt`). Logging in exchanges a correct password for a **token**: a random opaque string stored server-side, or a signed JWT. Each later request sends it in the `Authorization: Bearer <token>` header, and a dependency (`get_current_user`) turns the header into a user or a 401.

**Authorization** is the second check: is this user allowed to touch this note? Every query for notes filters by the owner, and asking for someone else's note returns 404 (not 403, which would confirm the note exists). Tests must cover these rules explicitly: no token, a wrong token, another user's note. Those are the bugs that matter most in a real service.

## How

- Models: User (email, password hash) and Note (title, body, owner_id).
- `POST /register`, `POST /login` → token; `GET/POST /notes`, `GET/PUT/DELETE /notes/{id}`.
- `get_current_user` dependency reads `Authorization: Bearer ...`; raises 401 if missing or invalid.
- Filter every note query by `owner_id == user.id`; return 404 for others' notes.
- Tests for each auth rule; settings for the secret key and database URL.

## Common mistakes

**Storing passwords with fast hashes (MD5, SHA-256) or unsalted.** Use a slow, salted algorithm.

**Forgetting the owner filter on one route.** One missed check leaks everyone's data. Filter every query by owner, and test it.

**Returning 403 for others' resources.** It confirms they exist. Return 404.

## Key points

- Authentication: hashed passwords, tokens, a `current_user` dependency.
- Authorization: every query filtered by owner; 404 for others' notes.
- Test the security rules explicitly with a parametrized table.
- Settings from the environment and a Dockerfile complete the service.

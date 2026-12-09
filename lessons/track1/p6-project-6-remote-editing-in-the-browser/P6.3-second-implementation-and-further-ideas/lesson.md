# Second implementation and further ideas

Protect it with a password and keep backups.

## Idea

The second implementation protects the editor and makes it safer to use. First, a **password**. The server must never store the password itself: it stores a **hash**, a one-way scramble made with `generate_password_hash`. When someone types a password, `check_password_hash` scrambles it the same way and compares. Even if someone reads the server's files, they do not learn the password.

Asking for the password on every save is clumsy, so real sites log you in once and remember it in a **session**: a small signed cookie that the browser sends back with every request. Flask's `session` works like a dictionary; it needs a `secret_key` so nobody can forge the cookie. A decorator can then guard any page that needs a logged-in user.

Second, **backups**: before each save, copy the old version to a backups folder with a timestamp in its name. Mistakes become easy to undo, and you get a simple history of every change.

## How

- Store `generate_password_hash(password)`; check with `check_password_hash(stored, typed)`.
- Set `app.secret_key` (from an environment variable, not in the code) to use `session`.
- On login, `session["user"] = name`; on logout, `session.pop("user")`.
- A decorator checks `"user" in session` and refuses or redirects otherwise.
- Before saving, `shutil.copy2(path, backups / f"{path.stem}-{stamp}{path.suffix}")`.

## Common mistakes

**Storing passwords as plain text.** Anyone who reads the file has them. Store hashes.

**Putting the secret key in your code repository.** Anyone could then forge sessions. Read it from the environment.

**Overwriting without a backup.** One wrong save loses work. Copy first.

## Key points

- Store password hashes, never passwords; `check_password_hash` verifies.
- A signed session remembers a login; it needs a secret key.
- A decorator guards every page that needs a logged-in user.
- Back up the old version before each save.

# Data with Flask-SQLAlchemy and migrations

Store the app's data in a database with Flask-SQLAlchemy, get one database session per request, answer 404 for rows that don't exist, test against an in-memory database, and change the schema safely with Flask-Migrate.

## Idea

A10.4 used SQLAlchemy directly: an engine, a `Session` you open and close yourself, and Alembic for schema changes. **Flask-SQLAlchemy** connects the same SQLAlchemy to a Flask app. You create one `db = SQLAlchemy(model_class=Base)` object at module level, without an app, and the factory calls `db.init_app(app)`; the database address comes from the app's config (`SQLALCHEMY_DATABASE_URI`), so each app, and each test, can use a different database.

**One session per request.** `db.session` is a session that belongs to the current request (or app context). You add, change and delete objects through it and `db.session.commit()` at the end of a change; Flask-SQLAlchemy closes it when the request ends, so a half-finished change in one request never leaks into the next. Models are the same typed classes as in A10.4, with `db.Model` as their base, and queries are the same `select(...)`, run with `db.session.scalars(...)`.

**404 for missing rows.** `db.get_or_404(Note, note_id)` returns the row or stops the request with 404, which is what a missing address should give. Never let a `None` travel on to cause a 500 later.

**Tests use their own database.** With the factory, `TestingConfig` sets `SQLALCHEMY_DATABASE_URI = "sqlite://"`, an in-memory database that disappears when the test ends; a fixture calls `db.create_all()` inside `app.app_context()`. Each test starts from empty tables.

**Migrations change a live database.** `db.create_all()` only creates missing tables; it never adds a column to a table that already has data. **Flask-Migrate** wraps Alembic: `flask db init` once, then for every model change `flask db migrate -m "what changed"` writes a migration script by comparing the models with the database, you read and fix that script, and `flask db upgrade` applies it. The scripts go into git with the code, so every copy of the database (yours, a colleague's, production's) goes through the same steps.

## How

- `db = SQLAlchemy(model_class=Base)` in its own module; `db.init_app(app)` in `create_app`.
- `SQLALCHEMY_DATABASE_URI = "sqlite:///notes.db"` (a file in the app's instance folder); tests use `"sqlite://"`.
- `class Note(db.Model): id: Mapped[int] = mapped_column(primary_key=True)`.
- `db.session.add(note)`, `db.session.commit()`, `db.session.delete(note)`.
- `db.session.scalars(select(Note).order_by(Note.id)).all()`; `db.get_or_404(Note, note_id)`.
- In tests: `with app.app_context(): db.create_all()`.
- `flask --app notes db init`, then `db migrate -m "..."`, read the script, `db upgrade`.

## Common mistakes

**Using `create_all()` instead of migrations once there's real data.** It skips tables that already exist, so the new column never appears and the app fails with "no such column". Use `flask db migrate` and `upgrade`.

**Applying a generated migration without reading it.** Alembic guesses. A renamed column looks like one dropped and one added, which deletes its data. Read each script and fix it before `upgrade`.

**Adding a required column without a default.** Existing rows have no value for it, so the upgrade fails (or SQLite refuses). Give it a `server_default`, or add it as nullable, fill it, then make it required.

**Forgetting to commit.** Changes made in a request without `db.session.commit()` are thrown away when the request ends.

## Key points

- Flask-SQLAlchemy: one `db` object, `init_app` in the factory, the address from config.
- `db.session` lasts one request; commit what you change.
- `db.get_or_404` turns a missing row into a 404.
- Tests use an in-memory database created fresh for each test.
- Schema changes go through Flask-Migrate: migrate, read the script, upgrade.

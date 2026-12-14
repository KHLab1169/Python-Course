# Examples for A10A.3

## Worked example: Notes in a database

The `notes` package from A10A.2, now storing its notes with Flask-SQLAlchemy. `db` lives in its own module so models and blueprints can import it without importing the app. With `TestingConfig` the database is in memory, so `try_it.py` creates the tables first. A missing note is a 404 from `get_or_404`; a deleted one answers 204 with an empty body. Run the app for real with `flask --app notes run --debug`, after creating the database with the migration steps in Example 1.

## Example 1: A schema change with Flask-Migrate

Run in the folder that holds the `notes` package. The first `migrate` writes a script that creates the `note` table; between the two `migrate` commands, a `pinned` column was added to `Note` in `notes/models.py` (the line is in the comment). The second script adds just that column, with the server default as `sa.text('0')`. Flask-Migrate turns on Alembic's batch mode for SQLite, so the script wraps its changes in `batch_alter_table`: SQLite can add a column in place, but for most other changes (dropping or changing a column) batch mode copies the table. The revision ids are random, so yours will differ.

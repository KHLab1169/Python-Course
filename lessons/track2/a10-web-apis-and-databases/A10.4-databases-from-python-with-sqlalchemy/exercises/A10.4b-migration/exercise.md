# Migration

Add a column with Alembic and migrate existing data safely.

## Hints

- Run alembic init, point alembic.ini at your database and set target_metadata = Base.metadata in env.py. Add the column to the model, then alembic revision --autogenerate creates a draft migration.
- Existing rows have no value for the new column. Add it as nullable first, backfill with an UPDATE, and only then make it NOT NULL.
- SQLite cannot alter a column in place. Wrap the alter and the drop in op.batch_alter_table, and test downgrade as well as upgrade.

## Explanation

Adding a NOT NULL column to a table that already has rows fails or leaves bad data, so the safe pattern is add nullable, backfill, then tighten. server_default makes the database fill the value for rows inserted by anything, not only your ORM code. Autogenerate is a draft: it cannot know you wanted a backfill, so read every generated migration before running it, and always prove downgrade works.

## Checklist

- Add a column with Alembic and migrate existing data safely
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints

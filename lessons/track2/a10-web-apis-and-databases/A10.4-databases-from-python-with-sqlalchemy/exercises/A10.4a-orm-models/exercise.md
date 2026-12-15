# ORM models

Replace in-memory storage in your API with SQLAlchemy models on SQLite.

## Hints

- Define a Todo model with Mapped columns, an engine and a sessionmaker. Write a get_db dependency that yields a session and closes it afterwards.
- Each endpoint takes db: Session = Depends(get_db). Use db.get(Todo, id) for one row, db.scalars(select(Todo)) for lists, and db.commit() after changes.
- Your response models need ConfigDict(from_attributes=True) so Pydantic can read ORM objects. For an in-memory SQLite database shared between requests, use StaticPool and check_same_thread=False.

## Explanation

The API shape stays the same as the in-memory version; only storage changed, which is the point of keeping models (Pydantic) separate from tables (SQLAlchemy). Depends(get_db) gives each request its own session and closes it afterwards. A common mistake is forgetting from_attributes=True, which makes FastAPI fail to serialise ORM objects; another is plain sqlite:// without StaticPool, where every connection gets its own empty database.

## Checklist

- Replace in-memory storage in your API with SQLAlchemy models on SQLite
- The API answers the same as the in-memory version, and data survives a restart
- Each request gets its own session from get_db, closed afterwards
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints

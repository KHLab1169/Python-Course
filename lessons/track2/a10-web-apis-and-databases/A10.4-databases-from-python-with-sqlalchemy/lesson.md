# Databases from Python with SQLAlchemy

Engines, sessions, ORM models, relationships and Alembic migrations.

## Idea

**SQLAlchemy** is Python's most widely used database toolkit. Its **ORM** (object-relational mapper) lets you define tables as Python classes and work with rows as objects, while it writes the SQL. An **engine** knows how to connect to a database (`create_engine("sqlite:///app.db")` or a PostgreSQL URL); a **session** is a unit of work: you add, change and delete objects, and `session.commit()` writes all changes in one transaction.

Models are declared with type-annotated attributes: `id: Mapped[int] = mapped_column(primary_key=True)`. A **relationship** connects models through a foreign key, so `author.books` gives a list of Book objects and `book.author` the Author, with SQLAlchemy loading them as needed. Queries use `select(Book).where(Book.year > 2000).order_by(Book.title)`, executed with `session.scalars(...)`.

Watch out for the **N+1 problem**: looping over 100 authors and touching `author.books` can issue 101 queries. Loading options like `selectinload(Author.books)` fetch related rows in one extra query. Real schemas change over time, and **Alembic** manages those changes as versioned **migrations**: scripts that upgrade (and downgrade) the database schema step by step, committed with your code, so every environment can be brought to the same version.

## How

- `engine = create_engine(url)`; `class Base(DeclarativeBase): pass`; models subclass Base.
- Columns: `Mapped[str] = mapped_column(String(80))`; nullable with `Mapped[str | None]`.
- Relationships: `books: Mapped[list["Book"]] = relationship(back_populates="author")`.
- `with Session(engine) as s: s.add(obj); s.commit()`.
- Queries: `s.scalars(select(Model).where(...).order_by(...)).all()`; `s.get(Model, id)`.
- Avoid N+1 with `options(selectinload(...))`; manage schema changes with Alembic (`alembic revision --autogenerate`, `alembic upgrade head`).

## Common mistakes

**Forgetting `commit()`.** Changes vanish when the session closes.

**Lazy-loading relationships inside loops.** N+1 queries. Use `selectinload` or `joinedload`.

**Changing production schemas by hand.** Environments drift. Use Alembic migrations, committed with the code.

## Key points

- Engine connects; sessions are units of work committed as transactions.
- Models with `Mapped` columns and relationships map tables to classes.
- `select()` builds queries; relationships navigate between objects.
- Watch for N+1 queries; manage schema changes with Alembic.

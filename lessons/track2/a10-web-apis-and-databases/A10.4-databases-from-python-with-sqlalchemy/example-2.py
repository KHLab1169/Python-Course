from sqlalchemy import ForeignKey, create_engine, event, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship, selectinload

class Base(DeclarativeBase):
    pass

class Author(Base):
    __tablename__ = "authors"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    books: Mapped[list["Book"]] = relationship()

class Book(Base):
    __tablename__ = "books"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    author_id: Mapped[int] = mapped_column(ForeignKey("authors.id"))

engine = create_engine("sqlite://")
Base.metadata.create_all(engine)
with Session(engine) as s:
    s.add_all([Author(name=f"author {i}", books=[Book(title=f"book {i}.{j}") for j in range(3)]) for i in range(20)])
    s.commit()

queries = []
event.listen(engine, "before_cursor_execute", lambda *args: queries.append(1))

for label, stmt in [("lazy", select(Author)), ("selectinload", select(Author).options(selectinload(Author.books)))]:
    queries.clear()
    with Session(engine) as s:
        total = sum(len(a.books) for a in s.scalars(stmt))
    print(f"{label:13} {total} books loaded with {len(queries)} queries")
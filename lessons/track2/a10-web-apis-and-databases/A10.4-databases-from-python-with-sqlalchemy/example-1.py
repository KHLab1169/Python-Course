from sqlalchemy import ForeignKey, String, create_engine, func, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship

class Base(DeclarativeBase):
    pass

class Author(Base):
    __tablename__ = "authors"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80), unique=True)
    books: Mapped[list["Book"]] = relationship(back_populates="author")

class Book(Base):
    __tablename__ = "books"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    year: Mapped[int]
    author_id: Mapped[int] = mapped_column(ForeignKey("authors.id"))
    author: Mapped[Author] = relationship(back_populates="books")

engine = create_engine("sqlite://")
Base.metadata.create_all(engine)

with Session(engine) as s:
    austen = Author(name="Jane Austen", books=[Book(title="Emma", year=1815), Book(title="Persuasion", year=1817)])
    herbert = Author(name="Frank Herbert", books=[Book(title="Dune", year=1965)])
    s.add_all([austen, herbert])
    s.commit()

    for book in s.scalars(select(Book).where(Book.year > 1816).order_by(Book.year)):
        print(book.title, "by", book.author.name)
    counts = s.execute(select(Author.name, func.count(Book.id)).join(Author.books).group_by(Author.name).order_by(Author.name)).all()
    print(counts)
    emma = s.scalars(select(Book).where(Book.title == "Emma")).one()
    emma.year = 1816
    s.commit()
    print(s.get(Book, emma.id).year)
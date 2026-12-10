"""Notes API, part 2: notes CRUD scoped to the logged-in user, with search and pagination.

Builds on app.py from 10.Pa (keep both files in the same folder).
Run the demo:  python notes.py
Run a server:  uvicorn notes:app --reload
"""
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, Query, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import ForeignKey, String, Text, func, or_, select
from sqlalchemy.orm import Mapped, Session, mapped_column

from app import Base, User, app, current_user, engine, get_db, utcnow


class Note(Base):
    __tablename__ = "notes"
    id: Mapped[int] = mapped_column(primary_key=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    title: Mapped[str] = mapped_column(String(200))
    body: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(default=utcnow)
    updated_at: Mapped[datetime] = mapped_column(default=utcnow)


class NoteIn(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    body: str = Field(default="", max_length=10_000)


class NoteOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)  # build from ORM objects
    id: int
    title: str
    body: str
    created_at: datetime
    updated_at: datetime


class NotePage(BaseModel):
    items: list[NoteOut]
    total: int
    limit: int
    offset: int


router = APIRouter(prefix="/notes", tags=["notes"])


def own_note(note_id: int, user: User, db: Session) -> Note:
    note = db.get(Note, note_id)
    if note is None or note.owner_id != user.id:
        # 404, not 403: don't reveal that someone else's note exists
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Note not found")
    return note


@router.post("", response_model=NoteOut, status_code=status.HTTP_201_CREATED)
def create_note(data: NoteIn, user: User = Depends(current_user), db: Session = Depends(get_db)):
    note = Note(owner_id=user.id, **data.model_dump())
    db.add(note)
    db.commit()
    return note


@router.get("", response_model=NotePage)
def list_notes(
    q: str | None = Query(default=None, max_length=100, description="Search title and body"),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    stmt = select(Note).where(Note.owner_id == user.id)
    if q:
        pattern = "%" + q.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_") + "%"
        stmt = stmt.where(or_(Note.title.ilike(pattern, escape="\\"),
                              Note.body.ilike(pattern, escape="\\")))
    total = db.scalar(select(func.count()).select_from(stmt.subquery()))
    items = db.scalars(
        stmt.order_by(Note.updated_at.desc(), Note.id.desc()).limit(limit).offset(offset)
    ).all()
    return NotePage(items=items, total=total, limit=limit, offset=offset)


@router.get("/{note_id}", response_model=NoteOut)
def read_note(note_id: int, user: User = Depends(current_user), db: Session = Depends(get_db)):
    return own_note(note_id, user, db)


@router.put("/{note_id}", response_model=NoteOut)
def update_note(note_id: int, data: NoteIn, user: User = Depends(current_user),
                db: Session = Depends(get_db)):
    note = own_note(note_id, user, db)
    note.title, note.body, note.updated_at = data.title, data.body, utcnow()
    db.commit()
    return note


@router.delete("/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(note_id: int, user: User = Depends(current_user), db: Session = Depends(get_db)):
    db.delete(own_note(note_id, user, db))
    db.commit()


app.include_router(router)
Base.metadata.create_all(engine)  # creates the notes table

if __name__ == "__main__":
    from fastapi.testclient import TestClient

    client = TestClient(app)

    def login(name: str) -> dict:
        creds = {"username": name, "password": "a long password"}
        client.post("/auth/register", json=creds)
        token = client.post("/auth/login", json=creds).json()["access_token"]
        return {"Authorization": f"Bearer {token}"}

    ada, bob = login("ada"), login("bob")
    for i in range(1, 26):
        client.post("/notes", json={"title": f"Note {i}", "body": "groceries" if i % 5 == 0 else "work"}, headers=ada)
    bob_note = client.post("/notes", json={"title": "Bob's secret"}, headers=bob).json()

    page = client.get("/notes", params={"limit": 10, "offset": 20}, headers=ada).json()
    print("total", page["total"], "page size", len(page["items"]))
    found = client.get("/notes", params={"q": "grocer"}, headers=ada).json()
    print("search hits", found["total"])
    assert client.get(f"/notes/{bob_note['id']}", headers=ada).status_code == 404
    assert client.get("/notes", params={"q": "%"}, headers=ada).json()["total"] == 0
    assert client.get("/notes", params={"limit": 500}, headers=ada).status_code == 422
    print("notes checks passed")

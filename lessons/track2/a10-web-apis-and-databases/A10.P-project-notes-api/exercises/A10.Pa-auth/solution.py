"""Notes API, part 1: users, hashed passwords and token authentication.

Run the demo:  python app.py
Run a server:  uvicorn app:app --reload   (then open /docs)
"""
import hashlib
import hmac
import os
import secrets
from datetime import datetime, timedelta, timezone

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel, Field
from sqlalchemy import ForeignKey, String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, sessionmaker
from sqlalchemy.pool import StaticPool

DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite://")  # in-memory unless configured
TOKEN_TTL = timedelta(hours=12)

kwargs = {}
if DATABASE_URL.startswith("sqlite"):
    kwargs["connect_args"] = {"check_same_thread": False}
if DATABASE_URL == "sqlite://":
    kwargs["poolclass"] = StaticPool  # every session shares one in-memory database
engine = create_engine(DATABASE_URL, **kwargs)
SessionLocal = sessionmaker(engine, expire_on_commit=False)


def utcnow() -> datetime:
    return datetime.now(timezone.utc).replace(tzinfo=None)  # SQLite stores naive datetimes


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(40), unique=True)
    password_hash: Mapped[str]


class Token(Base):
    __tablename__ = "tokens"
    token: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    expires_at: Mapped[datetime]


# Password hashing: scrypt from the standard library, random salt per user.
def hash_password(password: str) -> str:
    salt = secrets.token_bytes(16)
    digest = hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)
    return f"{salt.hex()}${digest.hex()}"


def verify_password(password: str, stored: str) -> bool:
    salt_hex, digest_hex = stored.split("$")
    digest = hashlib.scrypt(password.encode(), salt=bytes.fromhex(salt_hex), n=2**14, r=8, p=1)
    return hmac.compare_digest(digest.hex(), digest_hex)  # constant-time comparison


def get_db():
    with SessionLocal() as db:
        yield db


class Credentials(BaseModel):
    username: str = Field(min_length=3, max_length=40, pattern=r"^[A-Za-z0-9_]+$")
    password: str = Field(min_length=8, max_length=128)


class UserOut(BaseModel):
    id: int
    username: str


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_at: datetime


app = FastAPI(title="Notes API")
bearer = HTTPBearer(auto_error=False)


def current_user(
    creds: HTTPAuthorizationCredentials | None = Depends(bearer),
    db: Session = Depends(get_db),
) -> User:
    unauthorized = HTTPException(
        status.HTTP_401_UNAUTHORIZED, "Invalid or expired token",
        headers={"WWW-Authenticate": "Bearer"},
    )
    if creds is None:
        raise unauthorized
    tok = db.get(Token, creds.credentials)
    if tok is None or tok.expires_at < utcnow():
        raise unauthorized
    return db.get(User, tok.user_id)


@app.post("/auth/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register(data: Credentials, db: Session = Depends(get_db)) -> User:
    if db.scalar(select(User).where(User.username == data.username)):
        raise HTTPException(status.HTTP_409_CONFLICT, "Username already taken")
    user = User(username=data.username, password_hash=hash_password(data.password))
    db.add(user)
    db.commit()
    return user


@app.post("/auth/login", response_model=TokenOut)
def login(data: Credentials, db: Session = Depends(get_db)) -> TokenOut:
    user = db.scalar(select(User).where(User.username == data.username))
    if user is None or not verify_password(data.password, user.password_hash):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Wrong username or password")
    tok = Token(token=secrets.token_urlsafe(32), user_id=user.id, expires_at=utcnow() + TOKEN_TTL)
    db.add(tok)
    db.commit()
    return TokenOut(access_token=tok.token, expires_at=tok.expires_at)


@app.post("/auth/logout", status_code=status.HTTP_204_NO_CONTENT)
def logout(creds: HTTPAuthorizationCredentials | None = Depends(bearer),
           user: User = Depends(current_user), db: Session = Depends(get_db)) -> None:
    db.delete(db.get(Token, creds.credentials))
    db.commit()


@app.get("/me", response_model=UserOut)
def me(user: User = Depends(current_user)) -> User:
    return user


Base.metadata.create_all(engine)

if __name__ == "__main__":
    from fastapi.testclient import TestClient

    client = TestClient(app)
    creds = {"username": "ada", "password": "correct horse battery"}
    assert client.post("/auth/register", json=creds).status_code == 201
    assert client.post("/auth/register", json=creds).status_code == 409
    assert client.post("/auth/login", json={**creds, "password": "wrong password"}).status_code == 401
    token = client.post("/auth/login", json=creds).json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    print(client.get("/me", headers=headers).json())
    assert client.get("/me").status_code == 401
    assert client.post("/auth/logout", headers=headers).status_code == 204
    assert client.get("/me", headers=headers).status_code == 401
    print("auth checks passed")

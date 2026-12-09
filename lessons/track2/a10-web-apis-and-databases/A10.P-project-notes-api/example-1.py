import hashlib
import secrets

from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()
USERS: dict[str, bytes] = {}           # email -> password hash
TOKENS: dict[str, str] = {}            # token -> email
NOTES: dict[int, dict] = {}

def hash_password(password: str, salt: bytes | None = None) -> bytes:
    salt = salt or secrets.token_bytes(16)
    return salt + hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)

def check_password(password: str, stored: bytes) -> bool:
    return secrets.compare_digest(hash_password(password, stored[:16]), stored)

class Credentials(BaseModel):
    email: str
    password: str

class NoteIn(BaseModel):
    title: str

def current_user(authorization: str = Header(default="")) -> str:
    token = authorization.removeprefix("Bearer ")
    if token not in TOKENS:
        raise HTTPException(401, "missing or invalid token")
    return TOKENS[token]

@app.post("/register", status_code=201)
def register(c: Credentials):
    USERS[c.email] = hash_password(c.password)
    return {"email": c.email}

@app.post("/login")
def login(c: Credentials):
    if c.email not in USERS or not check_password(c.password, USERS[c.email]):
        raise HTTPException(401, "wrong email or password")
    token = secrets.token_urlsafe(16)
    TOKENS[token] = c.email
    return {"token": token}

@app.post("/notes", status_code=201)
def create(note: NoteIn, user: str = Depends(current_user)):
    nid = len(NOTES) + 1
    NOTES[nid] = {"id": nid, "title": note.title, "owner": user}
    return NOTES[nid]

@app.get("/notes/{nid}")
def read(nid: int, user: str = Depends(current_user)):
    note = NOTES.get(nid)
    if note is None or note["owner"] != user:
        raise HTTPException(404, "note not found")
    return note

c = TestClient(app)
for email in ["ada@example.com", "ben@example.com"]:
    c.post("/register", json={"email": email, "password": "correct horse"})
ada = {"Authorization": "Bearer " + c.post("/login", json={"email": "ada@example.com", "password": "correct horse"}).json()["token"]}
ben = {"Authorization": "Bearer " + c.post("/login", json={"email": "ben@example.com", "password": "correct horse"}).json()["token"]}

print(c.post("/login", json={"email": "ada@example.com", "password": "guess"}).status_code, "wrong password")
print(c.post("/notes", json={"title": "secret plan"}, headers=ada).json())
print(c.get("/notes/1", headers=ada).status_code, "owner reads it")
print(c.get("/notes/1", headers=ben).status_code, "another user gets not found")
print(c.get("/notes/1").status_code, "no token")
print(b"correct horse" not in USERS["ada@example.com"], "- only a salted hash is stored")
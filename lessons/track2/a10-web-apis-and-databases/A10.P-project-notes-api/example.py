from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.testclient import TestClient

TOKENS = {"tok-ada": "ada", "tok-bob": "bob"}  # stand-in for a tokens table
app = FastAPI()


def current_user(authorization: str = Header(default="")) -> str:
    scheme, _, token = authorization.partition(" ")
    if scheme.lower() != "bearer" or token not in TOKENS:
        raise HTTPException(401, "Not authenticated", headers={"WWW-Authenticate": "Bearer"})
    return TOKENS[token]


@app.get("/whoami")
def whoami(user: str = Depends(current_user)):  # every protected route just asks for the user
    return {"user": user}


c = TestClient(app)
print(c.get("/whoami", headers={"Authorization": "Bearer tok-ada"}).json())
print(c.get("/whoami").status_code, c.get("/whoami").json())

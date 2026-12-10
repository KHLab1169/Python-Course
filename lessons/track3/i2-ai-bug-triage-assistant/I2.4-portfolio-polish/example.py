from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()

class Issue(BaseModel):
    title: str
    body: str = ""

@app.post("/triage")
def triage(issue: Issue) -> dict:
    component = "auth" if "login" in issue.title.lower() else "ui"
    return {"component": component, "words": len(issue.body.split())}

client = TestClient(app)
print(client.post("/triage", json={"title": "Login broken", "body": "500 after reset"}).json())
print(client.post("/triage", json={"body": "no title"}).status_code)

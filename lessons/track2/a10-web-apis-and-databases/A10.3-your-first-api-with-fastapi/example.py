from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class Greeting(BaseModel):
    message: str
    shout: bool = False


@app.get("/hello/{name}")  # name comes from the path, times from ?times=
def hello(name: str, times: int = 1):
    return {"message": " ".join([f"Hello, {name}!"] * times)}


@app.post("/echo")  # a Pydantic parameter is read from the JSON body
def echo(g: Greeting):
    return {"message": g.message.upper() if g.shout else g.message}


client = TestClient(app)  # calls the app directly, no server needed
print(client.get("/hello/Ada", params={"times": 2}).json())
print(client.post("/echo", json={"message": "hi", "shout": True}).json())
r = client.get("/hello/Ada", params={"times": "lots"})
print(r.status_code, r.json()["detail"][0]["msg"])

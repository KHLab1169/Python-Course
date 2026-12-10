from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

app = FastAPI(title="Tea shop")

class TeaIn(BaseModel):
    name: str = Field(min_length=1, max_length=40)
    price: float = Field(gt=0)

class TeaOut(TeaIn):
    id: int

TEAS: dict[int, TeaOut] = {}

@app.post("/teas", status_code=201, response_model=TeaOut)
def create_tea(tea: TeaIn):
    new = TeaOut(id=len(TEAS) + 1, **tea.model_dump())
    TEAS[new.id] = new
    return new

@app.get("/teas/{tea_id}", response_model=TeaOut)
def get_tea(tea_id: int):
    if tea_id not in TEAS:
        raise HTTPException(status_code=404, detail=f"tea {tea_id} not found")
    return TEAS[tea_id]

@app.get("/teas", response_model=list[TeaOut])
def list_teas(max_price: float | None = None):
    return [t for t in TEAS.values() if max_price is None or t.price <= max_price]

client = TestClient(app)
print(client.post("/teas", json={"name": "Sencha", "price": 6.5}).status_code)
client.post("/teas", json={"name": "Assam", "price": 4.0})
print(client.get("/teas", params={"max_price": 5}).json())
print(client.get("/teas/9").status_code, client.get("/teas/9").json())
bad = client.post("/teas", json={"name": "", "price": -1})
print(bad.status_code, [(e["loc"][-1], e["msg"]) for e in bad.json()["detail"]])
print(client.get("/teas/abc").status_code, "- 'abc' is not an int")
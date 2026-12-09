from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

class RealStore:
    def stock(self):
        raise RuntimeError("would connect to the production database")

def get_store():
    return RealStore()

def get_page(page: int = 1, size: int = 2):
    return {"offset": (page - 1) * size, "size": size}

@app.get("/stock")
def stock(store=Depends(get_store), paging: dict = Depends(get_page)):
    items = store.stock()
    return {"items": items[paging["offset"]:paging["offset"] + paging["size"]], "total": len(items)}

class FakeStore:
    def stock(self):
        return ["sencha", "assam", "rooibos", "earl grey", "oolong"]

app.dependency_overrides[get_store] = FakeStore
client = TestClient(app)
print(client.get("/stock").json())
print(client.get("/stock", params={"page": 3}).json())
print(sorted(app.openapi()["paths"]), "- documented automatically")
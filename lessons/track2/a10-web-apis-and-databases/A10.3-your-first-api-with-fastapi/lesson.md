# Your first API with FastAPI

Routes, Pydantic models, validation, dependencies, status codes and the generated docs.

## Idea

**FastAPI** builds web APIs from ordinary type-hinted functions. A **route** decorator (`@app.get("/items/{item_id}")`) connects a URL and method to a function; FastAPI reads the function's parameters to decide where each value comes from: names in the path are **path parameters**, simple typed parameters are **query parameters**, and a parameter typed as a **Pydantic model** is the JSON **request body**.

The type hints do real work at run time. FastAPI **validates and converts** incoming data with Pydantic: an `item_id: int` that receives "abc" produces a 422 response explaining exactly which field was wrong, before your code runs. A `response_model` filters and documents what is returned (so internal fields like password hashes never leak), and `status_code=201` sets the success code for creation. Raise `HTTPException(status_code=404, detail="...")` for errors.

**Dependencies** (`Depends`) inject shared things into routes: a database session, the current user, settings. They keep routes short and make testing easy, since a test can override a dependency with a fake. FastAPI also generates interactive **documentation** at `/docs` from the same hints. `TestClient` calls the app directly in tests, without starting a server.

## How

- `app = FastAPI()`; `@app.get`, `@app.post(..., status_code=201, response_model=Out)`.
- Path `/{id}` → path parameter; `limit: int = 10` → query; `body: ItemIn` → JSON body.
- Pydantic models: `class ItemIn(BaseModel): name: str = Field(min_length=1); price: float = Field(gt=0)`.
- Invalid input → automatic 422 with details; raise `HTTPException` for your own errors.
- `Depends(get_db)` injects dependencies; override in tests with `app.dependency_overrides`.
- Run with `uvicorn app:app --reload` (or `fastapi dev`); docs at `/docs`.

## Common mistakes

**Returning internal models directly.** Fields like password hashes leak. Use a `response_model`.

**Validating input by hand in every route.** Put the rules in Pydantic models.

**Creating database connections inside routes.** Inject them with `Depends`, so tests can override them.

## Key points

- Routes are type-hinted functions; parameters map to path, query and body.
- Pydantic validates input automatically and returns 422 with details.
- `response_model`, `status_code` and `HTTPException` shape the responses.
- Dependencies inject shared resources and make testing easy.

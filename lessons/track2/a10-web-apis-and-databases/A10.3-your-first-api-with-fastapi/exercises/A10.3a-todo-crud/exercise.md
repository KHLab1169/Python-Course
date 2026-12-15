# Todo CRUD

Create, read, update and delete endpoints with Pydantic models and correct status codes.

## Hints

- Use two models: TodoIn for what the client sends (title, done) and Todo, which adds the id the server assigns. Keep todos in a dict keyed by id for now.
- Set status codes deliberately: 201 on create, 204 with no body on delete, and raise HTTPException(404) when an id does not exist. A small get_or_404 helper keeps that in one place.
- Test with fastapi.testclient.TestClient: create two todos, list, read one, replace one with PUT, delete one, and check that reading it again returns 404.

## Explanation

Separating TodoIn from Todo means clients cannot choose their own id, and response_model guarantees the output shape. HTTPException turns a missing id into a proper 404 instead of a 500 from an unhandled KeyError. A common mistake is returning a body with 204: a 204 must be empty, which is why delete returns a bare Response.

## Checklist

- Create, read, update and delete endpoints with Pydantic models and correct status codes
- Create answers 201, delete 204 with no body, and an unknown id 404
- Clients can't choose the id: TodoIn has no id field
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints

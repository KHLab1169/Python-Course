# Examples for A10.3

## Worked example: Path, query and body parameters

FastAPI reads the type hints to decide where each parameter comes from and to validate it. Bad input never reaches your function; the client gets a 422 explaining what was wrong.

## Example 1: A small API: validation, status codes and errors

Creating returned 201, the query parameter filtered the list, and an unknown id produced a 404 with a readable message. The invalid body never reached `create_tea`: Pydantic rejected both fields with 422 and explained each problem. All of it ran through `TestClient`, no server needed.

## Example 2: Dependencies, and overriding them in tests

The route asks for a store and paging settings instead of creating them, so the test swapped in a fake store with one line and never touched a real database. The paging dependency read `page` and `size` from the query string and is reusable by any route. The same hints feed the OpenAPI documentation.

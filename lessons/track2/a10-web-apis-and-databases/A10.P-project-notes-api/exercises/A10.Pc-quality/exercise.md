# Quality

Tests against a test database, a Docker image and an OpenAPI description you have read.

## Hints

- Make a pytest fixture that creates a fresh in-memory engine, creates the tables and sets app.dependency_overrides[get_db] to yield sessions from it. Clear the overrides after the test.
- Test behaviour, not code: missing token, wrong user (404), pagination boundaries, search, validation errors. pytest.mark.parametrize keeps the edge cases short.
- Read /openapi.json in a test so a broken route or a lost security scheme fails the build. For Docker, copy only what the app needs and keep the database on a volume.

## Explanation

Because current_user also depends on get_db, overriding get_db swaps the database for authentication and notes alike, so every test starts from an empty database and tests cannot leak into each other. The isolation test is the most important one in the suite: it proves the API's main promise. Reading the OpenAPI document in a test turns 'I have read the docs' into a check that runs on every push.

## Checklist

- Tests against a test database, a Docker image and an OpenAPI description you have read
- Each test gets a fresh in-memory database through dependency_overrides
- The Docker image builds and serves the API, and the OpenAPI description matches what the tests expect
- The code is split into functions with clear names, and has no leftover debug prints

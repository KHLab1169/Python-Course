# Split a one-file app into a package

Example 2 is a working one-file bookmarks app. Turn it into a package called bookmarks that behaves exactly the same from the outside: a create_app(config_class=Config) factory; a pages blueprint for / and /add; an api blueprint with url_prefix="/api" for /api/bookmarks; settings in config.py with a TestingConfig; and the bookmarks stored per app instead of in a module-level list. Read the secret key from the environment with from_prefixed_env.

Then write test_bookmarks.py: fixtures that build a fresh app with TestingConfig and a test client; tests for adding a bookmark, refusing a bad address with 400, the JSON list, and that two apps don't share bookmarks.

Put test_bookmarks.py last.

## Hints

- url_for("index") becomes url_for("pages.index") (or url_for(".index") inside the pages blueprint).
- Keep valid() in its own module so both blueprints, and the tests, can import it.
- app.extensions["bookmarks"] = [] in the factory, then current_app.extensions["bookmarks"] in the routes.
- @pytest.fixture def app(): return create_app(TestingConfig), and def client(app): return app.test_client().

## Explanation

The factory is what makes the last test possible: each app has its own list, so no test sees another's bookmarks and the order the tests run in doesn't matter. Blueprints keep pages and API apart, and the config class gives tests their own settings without touching production's. From the outside nothing changed: the same addresses, the same status codes, the same JSON.

## Checklist

- A bookmarks package with create_app, config.py, a pages blueprint and an api blueprint
- Bookmarks stored per app, the secret key readable from FLASK_SECRET_KEY
- The same addresses and behaviour as Example 2
- test_bookmarks.py with app and client fixtures; four kinds of test pass

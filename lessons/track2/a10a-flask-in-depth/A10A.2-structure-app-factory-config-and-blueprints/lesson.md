# Structure: app factory, config and blueprints

Grow past one file: build the app in a `create_app()` factory, keep settings for development, testing and production apart, read secrets from the environment, and split routes into blueprints.

## Idea

A one-file app with a module-level `app = Flask(__name__)` is fine for a page or two. As it grows, three problems appear: tests share one app and one set of data, there's no clean way to switch settings between your laptop and production, and every route lives in one long file. Flask's answer is three habits used together.

**An application factory.** Instead of a global `app`, write `create_app(config_class=Config)`, which builds a new app, loads its settings, registers its parts and returns it. Each test can make its own app with test settings, and `flask --app notes run --debug` finds the factory by name. Nothing is shared between two apps, so tests can't leak data into each other.

**Settings as classes, secrets from the environment.** `app.config.from_object(Config)` copies the upper-case attributes of a class into `app.config`. A `TestingConfig(Config)` subclass changes only what tests need (`TESTING = True`, a fixed secret key, later an in-memory database). Secrets never go in the code: `app.config.from_prefixed_env()` reads every `FLASK_...` environment variable, so `FLASK_SECRET_KEY=...` sets `SECRET_KEY` in production (and `FLASK_NOTES_PER_PAGE=50` becomes the number 50, because the value is read as JSON when it can be).

**Blueprints** group related routes. `pages = Blueprint("pages", __name__)` collects the HTML pages, `api = Blueprint("api", __name__, url_prefix="/api")` the JSON routes, and the factory registers both. Endpoint names gain the blueprint's name: `url_for("pages.index")`, `url_for("api.list_notes")`; inside the same blueprint, `url_for(".index")` is enough.

**current_app** is how code in a blueprint reaches the app that's handling the request, without importing a global: `current_app.config["NOTES_PER_PAGE"]`. It only works inside a request or an **application context**, which `with app.app_context():` provides for scripts and tests.

## How

- `def create_app(config_class=Config): app = Flask(__name__); app.config.from_object(config_class); ...; return app`.
- `app.config.from_prefixed_env()` after `from_object`, so the environment wins.
- `bp = Blueprint("pages", __name__)`, `@bp.get("/")`, then `app.register_blueprint(bp)` in the factory.
- `url_prefix="/api"` on a blueprint puts all its routes under `/api`.
- `url_for("pages.index")`; inside the blueprint, `url_for(".index")`.
- `current_app.config[...]` inside requests; `with app.app_context():` outside them.
- Run it: `flask --app notes run --debug` (Flask finds `create_app` in the `notes` package).

## Common mistakes

**Importing the app object into blueprints.** `from notes import app` brings back the global you removed and causes circular imports. Use `current_app`.

**Keeping data in a module-level list.** Every app (and every test) then shares it. Store it on the app (here, in `app.extensions`) or, from the next lesson, in a database.

**A real secret key in the code.** Anyone who can read the repository can sign session cookies, including the one that says who is logged in. Read it from the environment, and use a long random value: `python -c "import secrets; print(secrets.token_hex(32))"`.

**Running with `debug=True` in production.** The debugger in the error page runs Python code typed into the browser. Debug mode is for your own computer only.

## Key points

- `create_app()` builds a fresh app each time: tests get their own app and data.
- Settings come from a config class, then the environment; secrets only from the environment.
- Blueprints group routes; endpoint names become `blueprint.function`.
- `current_app` reaches the running app without a global import.

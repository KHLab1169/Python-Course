# Project: a reading list app

Build a complete small Flask app from an empty folder: plan it, build it with a factory, blueprints, a database, accounts and CSRF protection, test it thoroughly, run the tests in CI, and serve it with gunicorn in Docker.

## Idea

**The app.** Each person keeps their own reading list. A book has a title (1 to 200 characters), an author (1 to 100) and a status: to read, reading, or done. A book that's done can have a rating from 1 to 5; any other book has none, and moving a book away from done clears its rating. The same title and author can't be on one person's list twice (ignoring capitals), but two people can both have it. The list page shows three groups, Reading, then To read, then Done, each sorted by title, with a form to add a book and, on each book, a form to change its status and rating and a button to delete it. People register and log in; nobody can see or change anyone else's books. A `/health` route answers `{"status": "ok"}` when the app can reach its database, for Docker's health check.

**Rules first.** The book rules are plain Python in their own module, `rules.py`, with no Flask in it: a function takes the submitted values and returns a dictionary of problems, one message per field. The routes call it and show its messages. The worked example builds that module and its unit tests, so the hardest logic is settled, quickly and exhaustively, before there's a single route.

**Everything from this chapter.** A `create_app()` factory, settings from a config class and the environment, `auth` and `books` blueprints, Flask-SQLAlchemy models with a migration, Flask-Login, CSRF tokens in every form, ownership checked in every route, and Post/Redirect/Get after every change.

**Tests at the right level.** Unit tests for the rules, test-client tests for routes, access and ownership, and checks of what's stored. A browser isn't needed; the app's pages have no JavaScript.

**Shipping it.** gunicorn serves the app (Flask's own server is for development), the database file lives in a volume so it survives new containers, migrations run when the container starts, and the secret key comes from the environment. CI runs the linters and the tests on every push.

## How

- Pa: plan the models, routes, rules and tests before writing code.
- Worked example: `rules.py` and its unit tests.
- Pb: the package (factory, config, extensions, models, auth, books) and the test-client tests.
- Pc: a GitHub Actions workflow running ruff and pytest with coverage.
- Pd: gunicorn, a Dockerfile, migrations at start-up, a volume for the database.

## Common mistakes

**Putting the rules in the routes.** They can then only be tested through HTTP, one slow request per case, and the page and any future API drift apart.

**A rating on a book that isn't done.** Check the combination, not just each field: rules about two fields together are where bugs hide.

**Running `flask run` in the container.** The development server is built for convenience while you work, not for security, speed or many users, and Flask's documentation says never to use it in production. Use gunicorn.

**Deploying with the development secret key.** The key in `Config` is in your repository, so anyone can sign a session cookie with it and log in as any user. `create_app` refuses to start with it unless debugging or testing: production sets `FLASK_SECRET_KEY`.

**Keeping the SQLite file inside the image.** A new image or container starts with an empty database. Mount a volume for the instance folder.

## Key points

- Settle the rules in plain, unit-tested Python before writing routes.
- Factory, blueprints, database, accounts, CSRF and ownership, all together.
- Test each behaviour at the cheapest level that can show it.
- gunicorn in Docker, the database in a volume, migrations at start-up, secrets from the environment.

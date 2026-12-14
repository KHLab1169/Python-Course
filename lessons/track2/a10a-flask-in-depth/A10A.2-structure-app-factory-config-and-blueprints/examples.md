# Examples for A10A.2

## Worked example: A notes package with a factory and two blueprints

The `notes` package builds its app in `create_app()`. `pages` serves HTML and `api` JSON under `/api`; both reach the app's notes through `current_app`. The two apps made by `try_it.py` share nothing: a note added to one isn't in the other, which is exactly what tests need. `FLASK_NOTES_PER_PAGE` in the environment overrides the class setting, and arrives as a number. The later lessons build on this package.

## Example 1: current_app needs an application context

Outside a request, `current_app` has no app to point to, and Flask says so. `with app.app_context():` sets one up; tests and scripts that use the database or the config need it.

## Example 2: A one-file bookmarks app

The app that exercise A10A.2a splits into a package. It works, but `BOOKMARKS` is a module-level list shared by everything that imports the module, and there's only one `app`.

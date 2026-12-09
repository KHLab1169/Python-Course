# Recap: Project 6: Remote editing in the browser

## Summary

- A web form sends its fields to the server, and Flask hands them to you in request.form.
- render_template_string fills in an HTML template and escapes the values, so file contents cannot break the page.
- Never trust a file name from a browser: resolve the path and check it stays inside the allowed folder.
- Store a password hash, never the password itself, and check typed passwords with check_password_hash.
- A timestamped copy before every save gives you a simple undo.

## Functions

| Call | What it does |
| --- | --- |
| Flask(__name__) | Creates the web application object. |
| @app.route(path, methods=[...]) | Connects an address to the function that answers it. |
| request.form / request.args | Values sent by a posted form, or after ? in the address. |
| render_template_string(template, **values) | Fills in a template and escapes the values. |
| url_for(function_name) | Builds the address of a route from its function name. |
| abort(code, message) | Stops the request and sends an error page. |
| app.test_client() | Sends requests to your app without a running server. |
| Path.resolve() | Turns a path into its real absolute form, working out any .. parts. |
| Path.is_relative_to(other) | Tells whether a path is inside another one. |
| generate_password_hash(password) | Makes a one-way hash of a password. |
| check_password_hash(hash, password) | Checks a typed password against a stored hash. |
| os.environ.get(name) | Reads an environment variable, or None if it is not set. |
| shutil.copy2(source, destination) | Copies a file, keeping its timestamps. |

## Next

Project 7 keeps Flask and adds an SQLite database, so many people can post messages and reply to each other on a bulletin board.

## Explore further

- Show the differences between the current file and a chosen backup with the difflib module.
- List every file in the folder on the home page, each one linking to its editor.
- Use Flask's session to log in once instead of typing the password at every save.
- Run it on your home network and edit a notes file from your phone.
- Warn the second person who opens a file that someone else is already editing it.

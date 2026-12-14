# Examples for A10A.1

## Worked example: A tea order form

`order()` handles both methods. A wrong order comes back with status 400, the visitor's input still in the form and one message per wrong field. A good one is flashed and redirected to `/thanks`, which shows the message once: the second visit shows nothing. `try_it.py` sends the requests with Flask's test client; the name `<b>Ada</b>` comes back as text because Jinja escaped it. Run it with `python try_it.py`, or start the app with `flask --app app run --debug` and use the form in a browser.

## Example 1: Converters, url_for, errors and JSON

`<int:note_id>` only matches digits and passes an `int`, so `/notes/abc` is a 404 without any code of yours. `abort(404)` ends a request early, and `@app.errorhandler(404)` gives every 404 the same page. Returning a dict sends JSON. `url_for` needs a request context to build addresses outside a request, which `app.test_request_context()` provides.

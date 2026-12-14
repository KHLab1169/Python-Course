# Routes, templates and forms

Connect addresses to functions, render HTML from Jinja templates that escape what visitors type, handle a form that keeps its input when something is wrong, redirect after a successful POST, and show one-time flash messages.

## Idea

**Flask** is a small web framework: you write ordinary functions and attach each one to an address with a **route**. FastAPI (A10.3) is built for JSON APIs; Flask is just as often used for sites that send HTML pages and handle forms, and the apps tested in A10B and A10C are Flask apps. `@app.get("/thanks")` and `@app.post(...)` handle one method; `@app.route("/order", methods=["GET", "POST"])` handles both. A route can take part of the address as an argument: `/notes/<int:note_id>` passes `note_id` as an `int`, and an address like `/notes/abc` doesn't match at all, so it gets a 404.

**Templates build the HTML.** `render_template("order.html", form=form)` fills a **Jinja** template from the `templates/` folder next to your app. `{{ name }}` inserts a value, `{% for %}` and `{% if %}` add loops and choices, and `{% extends "base.html" %}` with `{% block content %}` lets every page share one layout. Most importantly, Jinja **escapes** every value it inserts into a `.html` template: a `<` that a visitor typed becomes `&lt;` and shows as text instead of running as HTML or JavaScript. That's why you never build HTML with f-strings from user input.

**A form round trip.** The browser sends a form's fields in the request body; Flask puts them in `request.form`, always as strings. Check every field yourself. When something is wrong, render the form again with status 400, the visitor's input still in the fields, and a message next to each wrong field, so nobody has to retype everything. When everything is right, do the work and **redirect** (`redirect(url_for("thanks"))`), so a browser refresh doesn't send the order twice. That pattern is called **Post/Redirect/Get**.

**Flash messages** survive exactly one redirect. `flash("Order received")` stores a message, and the next page shows it with `get_flashed_messages()`. They live in Flask's **session cookie**, which Flask signs with `app.secret_key` so visitors can't change it, so flashing needs a secret key.

**url_for builds addresses from function names.** `url_for("note", note_id=3)` gives `/notes/3`. If you later change the route's address, every link follows.

## How

- `@app.route("/order", methods=["GET", "POST"])`; inside, `if request.method == "POST":`.
- `request.form.get("name", "").strip()`: form values are strings; check them yourself.
- `return render_template("order.html", form=form, errors=errors), 400` when something is wrong.
- `return redirect(url_for("thanks"))` after a successful POST.
- `app.secret_key = ...`, then `flash("...")`; in the template, `{% for m in get_flashed_messages() %}`.
- `{% extends "base.html" %}` and `{% block content %}...{% endblock %}`.
- `abort(404)`, and `@app.errorhandler(404)` for your own error page.
- Try pages without a browser: `client = app.test_client()`, `client.post("/order", data={...})`.

## Common mistakes

**Rendering a page in reply to a successful POST.** Refreshing that page asks the browser to send the form again, and the order is placed twice. Redirect instead.

**Losing the visitor's input on an error.** If the form comes back empty, people give up. Pass what they sent back into the template as each field's `value`.

**Marking user input as safe.** `{{ text|safe }}` and `Markup(text)` switch escaping off. Use them only for HTML your own code wrote, never for anything a visitor sent.

**Hard-coding addresses in links.** `href="/thanks"` breaks silently when the route moves; `url_for("thanks")` fails loudly if the endpoint doesn't exist.

## Key points

- Routes connect addresses and methods to functions; converters like `<int:id>` type the address parts.
- Jinja templates escape what they insert; `extends` and blocks share one layout.
- A wrong form comes back with status 400, the input kept and a message per field.
- Post/Redirect/Get: redirect after a successful POST; flash messages carry the news across.

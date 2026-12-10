# Plan the editor

How a browser form sends data to a server, the CGI approach the book describes and the Flask approach used here, and why a password matters.

## Idea

The sixth project lets you edit text files on a server through a web browser. Planning starts with how browsers talk to servers. When you submit a **form**, the browser sends the values of its fields to an address on the server. A **GET** request puts them in the address after a `?` (`/edit?file=notes.txt`) and is meant for reading; a **POST** request sends them in the body of the request and is meant for changes, like saving a file.

The book builds this with **CGI**, an old approach where the web server starts a new Python process for every request. Modern Python web code uses a small framework instead, and **Flask** is the friendliest: you write ordinary functions and attach each one to an address with `@app.route`. Flask reads the request for you (`request.args` for GET values, `request.form` for POST values) and sends back whatever your function returns.

Because this editor can change files, security is part of the plan from the start: it must only touch files in one chosen folder, and it must ask for a password before saving. A web page is reachable by anyone who knows its address.

## How

- GET (`request.args`) to read and show; POST (`request.form`) to change.
- `@app.route("/edit")` connects an address to a function; `methods=["POST"]` allows POST.
- A form: `<form action="/save" method="post">` with named `<input>` and `<textarea>` fields.
- `render_template_string` (or template files) fills values into HTML and escapes them.
- Plan the safety rules: one folder only, and a password for saving.
- Test without a browser using `app.test_client()`.

## Common mistakes

**Changing data with GET.** Links and browser prefetching can trigger GET requests. Use POST for saving.

**Building HTML with f-strings from user input.** Nothing gets escaped. Use templates.

**Leaving security for later.** An editor on the web needs folder limits and a password from the first version.

## Key points

- Forms send values to the server: GET for reading, POST for changes.
- Flask connects addresses to functions; `request.args` and `request.form` hold the values.
- Templates fill values into HTML and escape them.
- `app.test_client()` tests pages without a browser.

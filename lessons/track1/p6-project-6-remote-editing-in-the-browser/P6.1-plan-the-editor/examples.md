# Examples for P6.1

## Worked example: Reading values sent by the browser

In a real program you call app.run() and visit http://127.0.0.1:5000 in your browser. A form with method="post" sends its fields in request.form instead of request.args. Flask sends the returned text as HTML, so `escape()` turns any `<`, `>` and `&` the visitor typed into harmless text; Example 2 lets a template do the same job.

## Example 1: GET values and POST values

`test_client` sends requests straight to the app, so you can test pages without starting a server or a browser. The GET values arrive in `request.args`, the POST values in `request.form`, and asking for `/order` with GET is refused with status 405 (Method Not Allowed).

## Example 2: A form and the page that receives it

The template escaped `&`, `<` and `>` both when filling the textarea and when showing the submitted text, so whatever someone types is shown as text and never runs as HTML. The form's `action` and `method` say where and how the browser sends it.

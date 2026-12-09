# Examples for 15.2

## Worked example: The smallest Flask app

@app.route connects an address to a function, and whatever the function returns is sent to the browser. To see it in a real browser, save it as app.py, run flask --app app run, and open http://127.0.0.1:5000. Install Flask first with pip install flask.

## Example 1: Routes, variables and safe templates

`test_client()` sends requests straight to the app, which is how Flask apps are tested; with `app.run()` a browser would see the same pages. The template escaped the script tag sent in the query string into harmless text, so a browser would show it instead of running it. A path with no route gives status 404.

## Example 2: A form that posts and redirects

The POST adds the name and answers with a 302 redirect back to the same page, so a browser refresh would not sign twice. The blank name is ignored. The template's `{% for %}` loop builds one list item per name.

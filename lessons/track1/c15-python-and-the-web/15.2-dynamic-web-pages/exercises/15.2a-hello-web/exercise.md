# Hello web

A Flask app with a home page and a /hello/<name> page.

## Hints

- Create app = Flask(__name__) and write one function per page, each with an @app.route(...) line above it.
- A part of the address written as <name> in the route is passed to your function as an argument with that name.
- Wrap the name in escape() from markupsafe before putting it in the HTML, and finish with app.run(debug=True).

## Explanation

Flask matches the address against each route and calls the function whose pattern fits, passing the captured part as an argument. Escaping matters: without it, an address like /hello/<script>...</script> would put a script into your page. debug=True reloads the app when you save changes and shows helpful error pages, but never use it on a public server.

# Form page

Make a Flask route that shows a form with a file name field and a submit button.

The form posts to `/edit`, and the field is called `filename`.

## Hints

- Install Flask in a virtual environment with pip install flask, then start from the smallest app: Flask(__name__) and one function decorated with @app.route("/").
- The function can simply return a string of HTML. A form needs an action (where to send it), a method, an input with a name and a button.
- Use action="/edit" and method="post" so the next exercise has a place to receive the file name.

## Explanation

Flask calls index() whenever a browser asks for the address /, and whatever the function returns is sent back as the page. The input's name attribute is what the server will use to find the value later. A common mistake is forgetting the name attribute: the field shows up in the browser but its value is never sent.

## Checklist

- Make a Flask route that shows a form with a file name field and a submit button
- The form posts to /edit, and its input has a name attribute
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints

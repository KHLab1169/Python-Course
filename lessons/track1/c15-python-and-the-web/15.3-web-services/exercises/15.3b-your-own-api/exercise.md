# Your own API

Add an /api/names route to your guestbook that returns the names as JSON.

## Hints

- Add a second route, /api/names, to the same app.
- Return jsonify(...) with the data you want to share, for example a dictionary with the count and the list of names.
- Test it in the browser, or from Python with requests.get(...).json() while the app is running.

## Explanation

jsonify converts the dictionary to JSON text and sets the Content-Type header to application/json, so other programs know how to read it. The human page and the API share the same names list, which is how most web apps work: one set of data, two ways to look at it.

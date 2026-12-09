# Recap: Python and the web

## Summary

- html.parser walks through HTML and calls your methods for tags and text.
- Screen scraping is fragile: use a web service or a library such as Beautiful Soup when you can.
- Flask connects addresses to Python functions with @app.route.
- Forms send data with POST; request.form reads it, and a redirect afterwards avoids double submits.
- Always escape user text before putting it into a page; Flask templates do it for you.
- requests calls JSON web services, and jsonify lets your own app offer one.

## Functions

| Call | What it does |
| --- | --- |
| html.parser.HTMLParser | Base class for parsers; override its handle_ methods. |
| parser.feed(html) | Gives HTML text to the parser. |
| handle_starttag / handle_endtag / handle_data | Called for opening tags, closing tags and text. |
| Flask(__name__) | Creates a web application. |
| @app.route(path, methods=...) | Connects an address to the function below it. |
| request.form, request.method | The submitted form fields, and GET or POST. |
| render_template_string(text, **values) | Fills in a template, escaping values. |
| redirect(url_for(name)) | Sends the browser to another page of your app. |
| markupsafe.escape(text) | Makes text safe to put inside HTML. |
| jsonify(data) | Returns data as a JSON response. |
| app.test_client() | Requests pages from your app without a server. |
| requests.get(url, timeout=...) | Fetches a URL and returns a response. |
| response.json() / raise_for_status() | Reads JSON data; raises an error for bad status codes. |

## Next

Chapter 16 is about testing: checking your code automatically so you can change it without breaking it.

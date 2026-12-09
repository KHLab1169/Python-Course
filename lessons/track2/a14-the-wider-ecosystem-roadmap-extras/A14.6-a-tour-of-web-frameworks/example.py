from wsgiref.util import setup_testing_defaults

def app(environ, start_response):
    """The whole WSGI contract: a callable that takes the request and returns the body."""
    path = environ["PATH_INFO"]
    if path == "/health":
        status, body = "200 OK", b"ok"
    else:
        status, body = "404 Not Found", b"no route for " + path.encode()
    start_response(status, [("Content-Type", "text/plain"), ("Content-Length", str(len(body)))])
    return [body]

def call(path):
    environ = {}
    setup_testing_defaults(environ)
    environ["PATH_INFO"] = path
    seen = {}
    body = b"".join(app(environ, lambda status, headers: seen.update(status=status)))
    return seen["status"], body.decode()

print(call("/health"))
print(call("/shifts/42"))

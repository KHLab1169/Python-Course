# Examples for A14.6

## Worked example: WSGI underneath every synchronous framework

Django, Flask and Pyramid are WSGI applications: one callable that a server such as Gunicorn calls once per request. FastAPI, Starlette, Sanic and aiohttp use ASGI, the async version, which can also hold WebSocket connections open. Frameworks add routing, templates, ORMs and middleware on top of this small contract.

## Example 1: Routing with typed converters, the Django way

`shifts/42/` reaches the detail view with `pk=42` as an int, while `shifts/abc/` matches nothing and becomes a 404, because the int converter only accepts digits. The `\Z` anchor makes the whole path match. Django's real dispatcher adds includes, namespaces and reverse lookups (building URLs from view names) on top of this.

## Example 2: The same endpoint in Django, Flask and FastAPI

The routing idea is identical; the differences are in what surrounds it. Django keeps routes in a separate urls.py and gives you the ORM and admin, Flask uses decorators and stays small, and FastAPI reads the `pk: int` type hint to validate the request and generate interactive documentation.

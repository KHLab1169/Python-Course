# A tour of web frameworks

Where Django, Flask, FastAPI, Pyramid, Tornado, Sanic and aiohttp fit, WSGI versus ASGI, what gevent does, and how Django's URL dispatcher turns paths into views with typed arguments.

## Idea

Python's web frameworks sit on one of two server interfaces. **WSGI** is synchronous: the server calls your application once per request and a worker (a thread or process) is busy until it returns. **Django**, **Flask** and **Pyramid** are WSGI frameworks (Django can also run on ASGI). **ASGI** is the async version: one event loop handles many requests and can keep connections open, such as WebSockets and server-sent events. **FastAPI** (built on Starlette), **Sanic**, **aiohttp** and **Tornado** are async frameworks. **gevent** takes another route: it patches the standard library so blocking code cooperatively switches between lightweight "greenlets", giving async-style concurrency to synchronous code.

The main design choice is **batteries included** versus **micro-framework**. Django ships an ORM with migrations, an admin interface, authentication, forms, templates and security defaults, so a database-backed site with logins needs very little extra code, at the price of doing things Django's way. Flask and FastAPI give you routing and requests and let you choose the database layer and everything else; FastAPI adds validation and OpenAPI documentation from type hints. Pyramid scales from small to large apps with explicit configuration; Tornado and aiohttp are lower-level async toolkits used for long-lived connections.

Every framework starts by **routing** a URL to a function. Django's `path("articles/<int:year>/", views.year_archive)` uses **converters** (`str`, `int`, `slug`, `uuid`, `path`) that both restrict what matches and convert the captured text, so the view receives `year` as an `int`. Routes are tried in order and the first match wins, so specific routes go before general ones. Under the hood each route compiles to a regular expression with named groups, which you build yourself in this lesson's exercise.

## How

- WSGI (Django, Flask, Pyramid) for classic request and response apps; ASGI (FastAPI, Starlette, Sanic, aiohttp) for async I/O and WebSockets.
- Django when you want an ORM, admin and authentication built in; Flask or FastAPI when you want to choose the pieces.
- Deploy WSGI apps behind Gunicorn or uWSGI, ASGI apps behind Uvicorn or Hypercorn.
- Order routes from specific to general; use typed converters so views get the right types.
- Never block the event loop in an async framework: use async libraries or run blocking calls in a thread.

## Common mistakes

**Blocking calls inside async views.** One `requests.get` or `time.sleep` stalls every connection on the event loop; use an async client or run it in a thread.

**General routes before specific ones.** `<slug:x>/` listed first swallows paths meant for later routes.

**Rebuilding Django's admin and auth in a micro-framework.** If the project needs them, Django is often the faster start.

**Picking a framework by benchmarks alone.** Team knowledge, ecosystem and built-in features usually matter more.

## Key points

- WSGI is synchronous (Django, Flask, Pyramid); ASGI is async (FastAPI, Starlette, Sanic, aiohttp).
- Django is batteries included; Flask and FastAPI let you choose the parts.
- URL converters restrict and convert path parts; first match wins.
- gevent makes blocking code cooperative; async frameworks must never block the loop.

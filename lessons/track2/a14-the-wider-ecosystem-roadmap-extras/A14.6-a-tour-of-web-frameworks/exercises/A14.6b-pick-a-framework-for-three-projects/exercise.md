# Pick a framework for three projects

For each project, choose a framework (Django, Flask, FastAPI, Pyramid, Tornado, Sanic or aiohttp) and justify it in three or four sentences, naming one thing you would give up: 1. a staff scheduling app with logins, an admin screen and a relational database; 2. a JSON API that a mobile app calls, with request validation and generated documentation; 3. a service holding 10,000 open WebSocket connections for live updates.

## Hints

- Start from what each project needs most: built-in features (logins, admin, ORM), request validation and docs, or many long-lived connections.
- Batteries included versus micro-framework is the main trade-off: Django gives you a lot and decides a lot; Flask and FastAPI let you choose.
- Long-lived connections need an async (ASGI) framework, or the server runs out of threads.

## Explanation

Framework choice is a common interview and design question. A good answer names the project's main need and what you give up.

## Checklist

- Each project has a named framework
- Each choice is tied to the project's main need
- Each answer names something given up
- The WebSocket answer uses an async (ASGI) framework and says why

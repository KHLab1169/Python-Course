# Run it with gunicorn in Docker

Serve the app with gunicorn in a Docker container. Write a Dockerfile in the style of A10.5 (slim base, dependencies before code, a non-root user) that starts gunicorn with two workers on port 8000, runs flask db upgrade before starting so the database is always on the latest migration, and has a health check that calls /health. Keep the database in a volume mounted at the instance folder, and pass the secret key and SESSION_COOKIE_SECURE through the environment. Add a compose.yaml that builds and runs it, and a .dockerignore.

Before building the image, run gunicorn directly on your computer and check /health and the login page.

## Hints

- gunicorn "shelf:create_app()" calls the factory; -w 2 -b 0.0.0.0:8000 sets workers and address.
- Run flask --app shelf db init and db migrate once on your computer and commit the migrations folder; the container only runs upgrade.
- from_prefixed_env reads FLASK_SESSION_COOKIE_SECURE=true as the boolean True.
- The instance folder is next to the package: /app/instance in the image.

## Explanation

gunicorn runs several worker processes, so one slow request doesn't block the others, and it's built to sit behind a proxy on the internet; Flask's own server is neither. Running the upgrade at start-up means a new image brings its schema changes with it, and the volume means the data outlives every container. The secret key comes from the environment, so the image contains no secrets and can be shared.

## Checklist

- gunicorn serves the app on your computer; /health answers ok
- A Dockerfile: slim base, dependencies first, non-root user, upgrade then gunicorn, a health check
- A volume for the instance folder; secrets through the environment
- compose.yaml and .dockerignore

# Examples for A15C.P

## Worked example: Liveness and the secret key for the reading list

A10A.P's `/health` checks the database, which makes it the right readiness probe and the wrong liveness probe. This blueprint adds `/healthz`, which only says the process can answer, so a database problem makes the Pod not ready but never restarts it. Register it in `create_app` with `app.register_blueprint(probes)`; the test shows the two routes behaving differently when the database is broken.

On the cluster the secret key arrives as a mounted file, but A10A.P's `create_app` only reads `FLASK_SECRET_KEY`, and refuses to start with the public development key. `load_secret_key_file` reads the file named in `SECRET_KEY_FILE`, without its final newline. Call it in `create_app` right after `app.config.from_prefixed_env()`, before that check, so a missing or unmounted Secret still stops the app instead of running it with a key everyone knows.

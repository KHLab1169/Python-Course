# Examples for A15C.P

## Worked example: Liveness for the reading list

A10A.P's `/health` checks the database, which makes it the right readiness probe and the wrong liveness probe. This blueprint adds `/healthz`, which only says the process can answer, so a database problem makes the Pod not ready but never restarts it. Register it in `create_app` with `app.register_blueprint(probes)`; the test shows the two routes behaving differently when the database is broken.

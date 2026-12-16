# Probes and draining for a Flask app

Write app.py, a Flask app with a create_app(check_database) factory, where check_database is a function that returns True when the database answers. Add /healthz, which returns 200 whenever the process can answer and never calls check_database; and /readyz, which returns 200 only when check_database() is true and the app isn't draining, and 503 otherwise, with a JSON body saying which reason applies. Add start_draining(app), which a SIGTERM handler would call, that makes /readyz fail from then on while other routes keep working. A check_database that raises must count as not ready, not crash the probe.

Write test_probes.py using the test client and fake check_database functions, and the probe section of the Deployment for it.

Put the probe section in comments at the end.

## Hints

- Keep the draining flag on the app (app.extensions["draining"] = False) so each test's app starts fresh.
- Wrap check_database() in try/except Exception and treat an exception as False.
- Count calls in a fake check_database to prove /healthz never calls it.
- Under gunicorn, don't replace the workers' own SIGTERM handler: it's what makes them finish requests in flight and exit. Leave the delay to the preStop hook, or, if you also want the flag, save the previous handler with signal.getsignal and call it from yours.

## Explanation

The two probes answer different questions, and the tests pin that down: a database outage makes the Pod not ready (so the Service routes around it) but never not alive (so Kubernetes doesn't restart every Pod at once). Draining is a readiness state, so the app keeps answering requests already routed to it while it leaves the Service. Passing check_database in makes all of this testable without a real database.

## Checklist

- /healthz never touches the database
- /readyz fails while the database is down, when check_database raises, and while draining
- Other routes keep working while draining
- test_probes.py and the Deployment's probe section

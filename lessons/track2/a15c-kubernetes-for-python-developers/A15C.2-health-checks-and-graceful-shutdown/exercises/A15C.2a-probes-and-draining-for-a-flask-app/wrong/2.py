# --- app.py ---
import signal

from flask import Flask


def create_app(check_database):
    app = Flask(__name__)
    app.extensions["draining"] = False

    @app.get("/healthz")
    def healthz():
        return {"status": "alive"} if check_database() else ({"status": "dead"}, 503)

    @app.get("/readyz")
    def readyz():
        if app.extensions["draining"]:
            return {"ready": False, "reason": "draining"}, 503
        try:
            database_ok = bool(check_database())
        except Exception:  # noqa: BLE001  (any failure means not ready)
            database_ok = False
        if not database_ok:
            return {"ready": False, "reason": "database unavailable"}, 503
        return {"ready": True}

    @app.get("/")
    def home():
        return {"message": "hello"}

    return app


def start_draining(app):
    app.extensions["draining"] = True


def install_sigterm_handler(app):
    """Drain on SIGTERM, then let the previous handler (gunicorn's, under gunicorn) stop the worker."""
    previous = signal.getsignal(signal.SIGTERM)

    def handler(signum, frame):
        start_draining(app)
        if callable(previous):
            previous(signum, frame)

    signal.signal(signal.SIGTERM, handler)
# --- test_probes.py ---
import pytest

import signal

from app import create_app, install_sigterm_handler, start_draining


class FakeDatabase:
    def __init__(self, answers=True):
        self.answers, self.calls = answers, 0

    def __call__(self):
        self.calls += 1
        if isinstance(self.answers, Exception):
            raise self.answers
        return self.answers


def client_for(database):
    app = create_app(database)
    return app, app.test_client()


def test_ready_when_the_database_answers():
    _, client = client_for(FakeDatabase(True))
    r = client.get("/readyz")
    assert r.status_code == 200 and r.get_json() == {"ready": True}


def test_not_ready_when_the_database_is_down():
    _, client = client_for(FakeDatabase(False))
    r = client.get("/readyz")
    assert r.status_code == 503 and r.get_json()["reason"] == "database unavailable"


def test_a_failing_check_counts_as_not_ready():
    _, client = client_for(FakeDatabase(ConnectionError("refused")))
    assert client.get("/readyz").status_code == 503


@pytest.mark.parametrize("answers", [True, False, ConnectionError("refused")])
def test_healthz_never_checks_the_database(answers):
    database = FakeDatabase(answers)
    _, client = client_for(database)
    assert client.get("/healthz").status_code == 200
    assert database.calls == 0


def test_draining_fails_readiness_but_not_liveness_or_pages():
    app, client = client_for(FakeDatabase(True))
    start_draining(app)
    r = client.get("/readyz")
    assert r.status_code == 503 and r.get_json()["reason"] == "draining"
    assert client.get("/healthz").status_code == 200
    assert client.get("/").status_code == 200


def test_each_app_starts_not_draining():
    app, _ = client_for(FakeDatabase(True))
    start_draining(app)
    _, other = client_for(FakeDatabase(True))
    assert other.get("/readyz").status_code == 200


def test_sigterm_drains_and_still_calls_the_previous_handler():
    calls = []
    app = create_app(lambda: True)
    original = signal.signal(signal.SIGTERM, lambda signum, frame: calls.append(signum))
    try:
        install_sigterm_handler(app)
        signal.getsignal(signal.SIGTERM)(signal.SIGTERM, None)
    finally:
        signal.signal(signal.SIGTERM, original)
    assert calls == [signal.SIGTERM]
    assert app.test_client().get("/readyz").status_code == 503

# The Deployment's probe section (gunicorn runs create_app with a real database check):
#   livenessProbe:  { httpGet: { path: /healthz, port: 8000 }, periodSeconds: 10, failureThreshold: 3 }
#   readinessProbe: { httpGet: { path: /readyz, port: 8000 }, periodSeconds: 5, failureThreshold: 1 }
#   lifecycle: { preStop: { exec: { command: ["sleep", "5"] } } }
#   terminationGracePeriodSeconds: 40

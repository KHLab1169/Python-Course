# pip install flask pytest, then run: pytest -q
# --- shelf/probes.py ---
from flask import Blueprint

probes = Blueprint("probes", __name__)


@probes.get("/healthz")
def healthz():
    """Liveness: the process can answer. Never touches the database."""
    return {"status": "alive"}
# --- test_probes.py ---
from flask import Flask

from shelf.probes import probes


def make_app(database_works):
    app = Flask(__name__)
    app.register_blueprint(probes)

    @app.get("/health")  # A10A.P's readiness route, simplified: it checks the database
    def health():
        if not database_works:
            return {"status": "database unavailable"}, 503
        return {"status": "ok"}

    return app.test_client()


def test_liveness_and_readiness_when_the_database_is_down():
    client = make_app(database_works=False)
    assert client.get("/healthz").status_code == 200  # alive: don't restart
    assert client.get("/health").status_code == 503  # not ready: no traffic


def test_both_ok_when_the_database_works():
    client = make_app(database_works=True)
    assert client.get("/healthz").status_code == 200 and client.get("/health").status_code == 200

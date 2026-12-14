# pip install flask pytest, then run: pytest -q
# --- shelf/probes.py ---
from flask import Blueprint

probes = Blueprint("probes", __name__)


@probes.get("/healthz")
def healthz():
    """Liveness: the process can answer. Never touches the database."""
    return {"status": "alive"}
# --- shelf/secret_file.py ---
import os
import pathlib


def load_secret_key_file(app):
    """Use the key in the file SECRET_KEY_FILE names, as Kubernetes mounts it (A15C.3)."""
    path = os.environ.get("SECRET_KEY_FILE")
    if path:
        app.config["SECRET_KEY"] = pathlib.Path(path).read_text().removesuffix("\n")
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
# --- test_secret_file.py ---
from flask import Flask

from shelf.secret_file import load_secret_key_file


def test_the_key_comes_from_the_mounted_file(tmp_path, monkeypatch):
    (tmp_path / "SECRET_KEY").write_text("from-the-secret\n")
    monkeypatch.setenv("SECRET_KEY_FILE", str(tmp_path / "SECRET_KEY"))
    app = Flask(__name__)
    load_secret_key_file(app)
    assert app.config["SECRET_KEY"] == "from-the-secret"


def test_nothing_changes_without_the_variable(monkeypatch):
    monkeypatch.delenv("SECRET_KEY_FILE", raising=False)
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "set-another-way"
    load_secret_key_file(app)
    assert app.config["SECRET_KEY"] == "set-another-way"

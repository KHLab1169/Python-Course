# --- app.py ---
from flask import Flask


def create_app(check_database):
    app = Flask(__name__)

    @app.get("/healthz")
    def healthz():
        return {"status": "alive"}

    return app


def start_draining(app):
    pass
# --- test_probes.py ---
from app import create_app, start_draining

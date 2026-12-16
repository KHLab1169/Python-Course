# --- bookmarks/__init__.py ---
from flask import Flask


def create_app():
    app = Flask(__name__)
    return app
# --- bookmarks/config.py ---
class Config:
    SECRET_KEY = "dev-only-change-me"


class TestingConfig(Config):
    pass
# --- test_bookmarks.py ---
import pytest

from bookmarks import create_app

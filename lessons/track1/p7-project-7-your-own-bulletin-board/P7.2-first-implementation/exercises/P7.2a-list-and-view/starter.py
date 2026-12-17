import sqlite3
from flask import Flask, abort, render_template_string

app = Flask(__name__)
app.config["DATABASE"] = "board.db"


def build_threads(rows):
    """Turn a flat list of rows into nested dicts, each with a 'replies' list."""

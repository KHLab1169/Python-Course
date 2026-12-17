import sqlite3
from flask import Flask, abort, redirect, render_template_string, request, url_for

app = Flask(__name__)
app.config["DATABASE"] = "board.db"
PER_PAGE = 10


@app.route("/")
def index():
    q = request.args.get("q", "").strip()

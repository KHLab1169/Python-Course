# Scan with: bandit -q -f custom --msg-template "{relpath}:{line}: {test_id} [{severity}/{confidence}] {msg}" app.py
import json
import os
import re
import sqlite3
# Reviewed: only ever runs ping with a checked hostname, below.
import subprocess  # nosec B404

import yaml

API_KEY = os.environ["APP_API_KEY"]
password = os.environ.get("APP_PASSWORD", "")

HOSTNAME = re.compile(r"[A-Za-z0-9.-]{1,253}")


def find_user(db: sqlite3.Connection, name):
    return db.execute("SELECT * FROM users WHERE name = ?", (name,)).fetchall()


def ping(host):
    if not HOSTNAME.fullmatch(host) or host.startswith("-"):
        raise ValueError(f"not a hostname: {host!r}")
    # Reviewed: a fixed program and a checked argument, and no shell.
    return subprocess.run(["ping", "-c", "1", host], capture_output=True)  # nosec B603 B607


def load_settings(path):
    with open(path) as f:
        return yaml.safe_load(f)


def load_cache(data):
    return json.loads(data)

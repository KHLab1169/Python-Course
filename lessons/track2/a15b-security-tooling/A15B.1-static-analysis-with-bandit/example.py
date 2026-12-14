# Scan with: bandit -q -f custom --msg-template "{relpath}:{line}: {test_id} [{severity}/{confidence}] {msg}" app.py
import pickle
import sqlite3
import subprocess

import yaml

API_KEY = "demo_9fQ2vL8xR4mZ7pW1nB6cY3dH5sJ"
password = "hunter2"


def find_user(db: sqlite3.Connection, name):
    return db.execute(f"SELECT * FROM users WHERE name = '{name}'").fetchall()


def ping(host):
    return subprocess.run(f"ping -c 1 {host}", shell=True, capture_output=True)


def load_settings(path):
    with open(path) as f:
        return yaml.load(f, Loader=yaml.Loader)


def load_cache(data):
    return pickle.loads(data)

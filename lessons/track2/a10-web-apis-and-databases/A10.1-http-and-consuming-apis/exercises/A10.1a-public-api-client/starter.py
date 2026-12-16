# --- client.py ---
import time

import requests

BASE = "https://jsonplaceholder.typicode.com"


def get_json(session, url, params=None):
    return session.get(url, params=params).json()


def fetch_all(session, path, page_size=20):
    yield from get_json(session, BASE + path)

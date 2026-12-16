# --- placeholder.py ---
from dataclasses import dataclass

import requests


class PlaceholderClient:
    def __init__(self, session=None):
        self.session = session or requests.Session()

    def post(self, post_id):
        pass

    def posts_by(self, user_id):
        pass

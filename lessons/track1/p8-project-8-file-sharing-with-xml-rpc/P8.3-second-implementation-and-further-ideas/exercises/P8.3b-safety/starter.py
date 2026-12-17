from pathlib import Path
from xmlrpc.client import Binary, Fault, ServerProxy


class Node:
    def __init__(self, url, folder, secret):
        self.url = url
        self.folder = Path(folder)
        self.secret = secret
        self.known = set()

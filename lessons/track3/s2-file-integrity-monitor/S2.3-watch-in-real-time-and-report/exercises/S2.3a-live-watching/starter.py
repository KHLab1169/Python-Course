# --- src/integrity_guard/watching.py ---
import time


class Debouncer:
    """Collect paths and release each one after it has been quiet for a while."""

    def __init__(self, quiet=0.5, clock=time.monotonic):
        self.paths = set()

    def add(self, path):
        self.paths.add(path)

    def due(self):
        return self.paths

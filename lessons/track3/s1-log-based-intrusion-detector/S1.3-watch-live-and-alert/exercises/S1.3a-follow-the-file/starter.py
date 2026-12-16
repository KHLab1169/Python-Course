# --- src/intrusion_watch/follow.py ---
import time


def follow(path, *, poll=0.5):
    """Yield new lines as they are written to the file, like tail -F."""
    with open(path) as file:
        while True:
            line = file.readline()
            if line:
                yield line
            else:
                time.sleep(poll)

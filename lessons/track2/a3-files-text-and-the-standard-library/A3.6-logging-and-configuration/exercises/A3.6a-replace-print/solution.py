import logging
import sys
import tempfile
from pathlib import Path

log = logging.getLogger("wordcount")


def count_words(path):
    log.debug("opening %s", path)
    try:
        text = Path(path).read_text(encoding="utf-8")
    except FileNotFoundError:
        log.error("file not found: %s", path)       # was: print("Error: ...")
        return None
    words = len(text.split())
    if words == 0:
        log.warning("%s is empty", path)
    log.info("%s: %d words", path.name, words)      # was: print(...)
    return words


def setup_logging(log_file, verbose=False):
    fmt = logging.Formatter("%(asctime)s %(levelname)-7s %(name)s: %(message)s")
    console = logging.StreamHandler(sys.stdout)
    console.setLevel(logging.DEBUG if verbose else logging.INFO)
    console.setFormatter(logging.Formatter("%(levelname)-7s %(message)s"))
    to_file = logging.FileHandler(log_file, encoding="utf-8")
    to_file.setLevel(logging.DEBUG)                  # keep everything on disk
    to_file.setFormatter(fmt)
    root = logging.getLogger()
    root.setLevel(logging.DEBUG)
    root.addHandler(console)
    root.addHandler(to_file)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "a.txt").write_text("one two three", encoding="utf-8")
        (tmp / "empty.txt").write_text("", encoding="utf-8")
        setup_logging(tmp / "run.log")
        for name in ["a.txt", "empty.txt", "missing.txt"]:
            count_words(tmp / name)
        logging.shutdown()
        lines = (tmp / "run.log").read_text(encoding="utf-8").splitlines()
        print(f"--- run.log has {len(lines)} lines, including DEBUG ones")
        assert any("DEBUG" in line for line in lines)
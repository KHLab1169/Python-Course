# --- src/intrusion_watch/follow.py ---
"""Follow a growing log file, like tail -F."""

from __future__ import annotations

import os
import threading
from collections.abc import Iterator
from pathlib import Path
from typing import TextIO


def follow(path: Path | str, *, poll: float = 0.5, from_start: bool = False,
           stop: threading.Event | None = None) -> Iterator[str]:
    """Yield complete lines appended to `path`.

    The file is reopened when it is rotated (new inode), deleted and recreated,
    or truncated (smaller than our read position). After a rotation the new
    file is read from the beginning so no lines are lost.
    """
    path = Path(path)
    stop = stop or threading.Event()
    handle: TextIO | None = None
    inode = -1
    partial = ""
    while not stop.is_set():
        if handle is None:
            try:
                # Not a `with` block: the handle must stay open between yields
                handle = open(path, encoding="utf-8", errors="replace")  # noqa: SIM115
            except FileNotFoundError:
                stop.wait(poll)
                continue
            inode = os.fstat(handle.fileno()).st_ino
            if not from_start:
                handle.seek(0, os.SEEK_END)
            from_start = True  # any later reopen means a new file: read it all
        chunk = handle.readline()
        if chunk:
            partial += chunk
            if partial.endswith("\n"):
                line, partial = partial.rstrip("\n"), ""
                yield line
                continue
        # Nothing complete to read: has the file been rotated or truncated?
        try:
            st = os.stat(path)
        except FileNotFoundError:
            st = None
        if st is None or st.st_ino != inode or st.st_size < handle.tell():
            handle.close()
            handle, partial = None, ""
            continue
        stop.wait(poll)
    if handle is not None:
        handle.close()

# --- tests/test_follow.py ---
import os
import threading
import time
from pathlib import Path

from intrusion_watch.follow import follow


def collect(path: Path, count: int, timeout: float = 5.0) -> list[str]:
    """Read `count` lines from follow(), giving up after `timeout` seconds."""
    stop = threading.Event()
    timer = threading.Timer(timeout, stop.set)
    timer.start()
    lines: list[str] = []
    for line in follow(path, poll=0.02, stop=stop):
        lines.append(line)
        if len(lines) == count:
            break
    stop.set()
    timer.cancel()
    return lines


def write_slowly(path: Path) -> None:
    def append(text: str) -> None:
        with open(path, "a") as f:
            f.write(text)

    time.sleep(0.2)  # let the follower open the file and seek to the end
    append("a\n")
    append("b-start ")  # a half-written line must not be yielded early
    time.sleep(0.1)
    append("b-end\n")
    time.sleep(0.1)
    os.rename(path, path.with_suffix(".log.1"))  # rotation
    time.sleep(0.1)
    append("c is a longer line\n")
    time.sleep(0.2)
    with open(path, "w") as f:  # truncation: shorter than before
        f.write("d\n")


def test_follow_handles_partial_lines_rotation_and_truncation(tmp_path: Path) -> None:
    log = tmp_path / "app.log"
    log.write_text("old line that should be skipped\n")
    writer = threading.Thread(target=write_slowly, args=(log,))
    writer.start()
    lines = collect(log, 4)
    writer.join()
    assert lines == ["a", "b-start b-end", "c is a longer line", "d"]
import os
from pathlib import Path

class Follower:
    def __init__(self, path):
        self.path = Path(path)
        self._open(at_end=True)

    def _open(self, at_end=False):
        self.f = open(self.path, encoding="utf-8")
        self.inode = os.fstat(self.f.fileno()).st_ino
        if at_end:
            self.f.seek(0, os.SEEK_END)
        self.buffer = ""

    def poll(self):
        try:
            st = os.stat(self.path)
        except FileNotFoundError:
            return []                                    # mid-rotation: try again later
        lines = []
        if st.st_ino != self.inode:                      # rotated: drain the old file, then switch
            lines += self._read()
            self.f.close()
            self._open()
        elif st.st_size < self.f.tell():                 # truncated in place
            self.f.seek(0)
            self.buffer = ""
        return lines + self._read()

    def _read(self):
        self.buffer += self.f.read()
        *complete, self.buffer = self.buffer.split("\n")
        return complete

log = Path("app.log")
log.write_text("old line before we started\n")
watch = Follower(log)
with open(log, "a") as f:
    f.write("one\ntwo\nthr")
print("poll 1:", watch.poll())
with open(log, "a") as f:
    f.write("ee\nlast line of old file\n")
os.rename(log, "app.log.1")
log.write_text("first line after rotation\n")
print("poll 2:", watch.poll())
log.write_text("")                                       # truncate
with open(log, "a") as f:
    f.write("after truncation\n")
print("poll 3:", watch.poll())
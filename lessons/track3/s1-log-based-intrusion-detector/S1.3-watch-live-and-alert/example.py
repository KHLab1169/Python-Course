import os
import tempfile
from pathlib import Path

folder = Path(tempfile.mkdtemp())
log = folder / "app.log"
log.write_text("first\n")

handle = open(log)
inode = os.fstat(handle.fileno()).st_ino  # identity of the file we have open
handle.read()

os.rename(log, folder / "app.log.1")  # what logrotate does
log.write_text("new file\n")

current = os.stat(log).st_ino
print("same file still?", current == inode)
print("old handle sees:", repr(handle.read()))
handle.close()
with open(log) as fresh:
    print("reopened file has:", repr(fresh.read()))
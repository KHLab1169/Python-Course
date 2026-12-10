import os
import stat
import tempfile
from pathlib import Path

folder = Path(tempfile.mkdtemp())
f = folder / "sshd_config"
f.write_text("PermitRootLogin  no\n")

def snapshot(path):
    st = path.stat()
    return {"size": st.st_size, "mode": stat.filemode(st.st_mode), "uid": st.st_uid, "mtime_ns": st.st_mtime_ns}

before = snapshot(f)
f.chmod(0o666)                                         # someone loosens permissions
after_chmod = snapshot(f)
original_mtime = after_chmod["mtime_ns"]
f.write_text("PermitRootLogin yes\n")                  # same size, different content
os.utime(f, ns=(original_mtime, original_mtime))       # and resets the timestamp to hide it
after_edit = snapshot(f)

print("mode change visible:", before["mode"], "->", after_chmod["mode"])
print("edit visible in size or mtime:", after_edit["size"] != after_chmod["size"] or after_edit["mtime_ns"] != original_mtime)
print("-> metadata alone is not enough; content needs a hash")
# --- server.py ---
from pathlib import Path
from xmlrpc.server import SimpleXMLRPCServer

SHARED = Path("shared")          # the folder this computer shares
SHARED.mkdir(exist_ok=True)

def list_files():
    """Return the names of the files in the shared folder, sorted."""
    return sorted(p.name for p in SHARED.iterdir() if p.is_file())

server = SimpleXMLRPCServer(("localhost", 8000), logRequests=False)
server.register_function(list_files)
print("Sharing", SHARED.resolve(), "on http://localhost:8000", flush=True)
try:
    server.serve_forever()
except KeyboardInterrupt:
    print("Stopped.")

# --- client.py ---
from xmlrpc.client import ServerProxy

proxy = ServerProxy("http://localhost:8000")
files = proxy.list_files()
print(f"The server shares {len(files)} file(s):")
for name in files:
    print(" -", name)

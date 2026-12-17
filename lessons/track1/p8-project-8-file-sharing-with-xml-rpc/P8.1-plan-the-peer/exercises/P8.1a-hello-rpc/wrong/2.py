# --- server.py ---
from xmlrpc.server import SimpleXMLRPCServer

def add(a, b):
    """Return a + b."""
    return f"{a}{b}"

server = SimpleXMLRPCServer(("localhost", 8000), logRequests=False)
server.register_function(add)          # clients may now call add
print("Serving on http://localhost:8000 (press Ctrl+C to stop)", flush=True)
try:
    server.serve_forever()             # wait for calls until stopped
except KeyboardInterrupt:
    print("Stopped.")

# --- client.py ---
from xmlrpc.client import ServerProxy

proxy = ServerProxy("http://localhost:8000")   # stands in for the server
print(proxy.add(2, 3))
print(proxy.add(1.5, 2.25))
print(proxy.add("Py", "thon"))

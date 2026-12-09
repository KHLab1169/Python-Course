import threading
from xmlrpc.client import Binary, Fault, ServerProxy
from xmlrpc.server import SimpleXMLRPCServer

FILES = {"hello.txt": b"Hello from the server\n"}

def get(name):
    if name not in FILES:
        raise Fault(1, f"No file called {name}")   # sent back to the caller
    return Binary(FILES[name])                      # bytes travel as Binary

server = SimpleXMLRPCServer(("localhost", 8766), logRequests=False)
server.register_function(get)
threading.Thread(target=server.serve_forever, daemon=True).start()

proxy = ServerProxy("http://localhost:8766")
print(proxy.get("hello.txt").data)
try:
    proxy.get("missing.txt")
except Fault as f:
    print("Fault", f.faultCode, "-", f.faultString)
server.shutdown()

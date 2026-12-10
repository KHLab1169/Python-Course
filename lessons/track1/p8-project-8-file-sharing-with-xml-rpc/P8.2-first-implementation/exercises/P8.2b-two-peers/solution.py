# --- two_peers.py ---
# Runs two peers inside one program so you can watch a file move between them.
# Needs node.py from the previous exercise in the same folder.
#
# To do the same with real separate programs, open three terminals:
#   1)  python node.py http://localhost:4242 peer1 secret1
#   2)  python node.py http://localhost:4243 peer2 secret2
#   3)  python -c "from xmlrpc.client import ServerProxy as P; a = P('http://localhost:4242'); a.hello('http://localhost:4243'); print(a.fetch('poem.txt', 'secret1'))"
import threading
from pathlib import Path
from xmlrpc.client import Fault, ServerProxy
from xmlrpc.server import SimpleXMLRPCServer

from node import Node

def start_peer(port, folder, secret):
    url = f"http://localhost:{port}"
    server = SimpleXMLRPCServer(("localhost", port), logRequests=False)
    server.register_instance(Node(url, folder, secret))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return url, server

url1, server1 = start_peer(4242, "peer1", "secret1")
url2, server2 = start_peer(4243, "peer2", "secret2")
Path("peer2/poem.txt").write_text("Roses are red,\nsockets are blue.\n")

peer1 = ServerProxy(url1)
peer1.hello(url2)                       # peer1 now knows about peer2

print("Before:", sorted(p.name for p in Path("peer1").iterdir()))
peer1.fetch("poem.txt", "secret1")      # peer1 finds the file on peer2 and copies it
print("After: ", sorted(p.name for p in Path("peer1").iterdir()))
print(Path("peer1/poem.txt").read_text(), end="")

try:
    peer1.fetch("poem.txt", "guess")    # the wrong secret is refused
except Fault as f:
    print("Refused:", f.faultString)

server1.shutdown()
server2.shutdown()

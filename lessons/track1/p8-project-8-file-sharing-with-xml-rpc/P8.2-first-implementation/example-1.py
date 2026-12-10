import tempfile
import threading
from pathlib import Path
from xmlrpc.client import Binary, ServerProxy
from xmlrpc.server import SimpleXMLRPCServer

class Node:
    def __init__(self, folder):
        self.folder, self.known = Path(folder), set()

    def hello(self, other):
        self.known.add(other)
        return True

    def query(self, name, history):
        path = self.folder / name
        if path.is_file():
            return Binary(path.read_bytes())
        for other in self.known - set(history):
            try:
                result = ServerProxy(other).query(name, history + [other])
            except OSError:
                continue
            if result:
                return result
        return False

def start(node):
    server = SimpleXMLRPCServer(("127.0.0.1", 0), logRequests=False, allow_none=True)
    server.register_instance(node)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{server.server_address[1]}"

folder_a, folder_b = tempfile.mkdtemp(), tempfile.mkdtemp()
Path(folder_b, "recipe.txt").write_text("Scones: flour, butter, milk\n")
url_a, url_b = start(Node(folder_a)), start(Node(folder_b))

alice = ServerProxy(url_a)
alice.hello(url_b)
alice.hello("http://127.0.0.1:9")              # a peer that is switched off
found = alice.query("recipe.txt", [url_a])
print("found:", found.data.decode().strip())
print("missing:", alice.query("pie.txt", [url_a]))
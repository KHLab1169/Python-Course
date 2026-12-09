import threading
from xmlrpc.client import ServerProxy
from xmlrpc.server import SimpleXMLRPCServer

def add(a, b):
    return a + b

def describe(order):
    return {"items": len(order["items"]), "total": sum(order["items"]), "for": order["name"].upper()}

server = SimpleXMLRPCServer(("127.0.0.1", 0), logRequests=False)
server.register_function(add)
server.register_function(describe)
threading.Thread(target=server.serve_forever, daemon=True).start()

proxy = ServerProxy(f"http://127.0.0.1:{server.server_address[1]}")
print(proxy.add(2, 3))
print(proxy.add("tea", " time"))
print(proxy.describe({"name": "ada", "items": [3, 4, 5]}))
server.shutdown()
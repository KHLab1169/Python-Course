import threading
from xmlrpc.client import Fault, ServerProxy
from xmlrpc.server import SimpleXMLRPCServer

def divide(a, b):
    return a / b

server = SimpleXMLRPCServer(("127.0.0.1", 0), logRequests=False)
server.register_function(divide)
threading.Thread(target=server.serve_forever, daemon=True).start()
proxy = ServerProxy(f"http://127.0.0.1:{server.server_address[1]}")

print(proxy.divide(10, 4))
try:
    proxy.divide(1, 0)
except Fault as fault:
    print("Fault:", fault.faultString)
try:
    ServerProxy("http://127.0.0.1:9").divide(1, 2)
except OSError as error:
    print("peer unreachable:", type(error).__name__)
server.shutdown()
import threading
from xmlrpc.client import ServerProxy
from xmlrpc.server import SimpleXMLRPCServer

def shout(text):
    return text.upper() + "!"

# The server side: offer the shout function to anyone who connects.
server = SimpleXMLRPCServer(("localhost", 8765), logRequests=False)
server.register_function(shout)
server.register_introspection_functions()       # lets clients ask what is offered
threading.Thread(target=server.serve_forever, daemon=True).start()

# The client side: this looks like a normal call, but it travels over the network.
proxy = ServerProxy("http://localhost:8765")
print(proxy.shout("hello"))
print(proxy.system.listMethods())
server.shutdown()

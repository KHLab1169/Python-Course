# Hello RPC

Expose an add(a, b) function with SimpleXMLRPCServer and call it from a client.

## Hints

- You need two scripts: one that creates a SimpleXMLRPCServer on a port, registers a function and calls serve_forever, and one that uses ServerProxy.
- server.register_function(add) offers add to clients. On the client side, ServerProxy("http://localhost:8000").add(2, 3) calls it.
- Start the server in one terminal and leave it running, then run the client in a second terminal.

## Explanation

The proxy turns proxy.add(2, 3) into a small XML message sent over HTTP, and the server turns the answer back into a Python value. That is why the call looks completely normal in the client. Because it really runs on the server, add happily adds strings too. A common mistake is running the client before the server is up, which gives ConnectionRefusedError.

## Checklist

- Expose an add(a, b) function with SimpleXMLRPCServer and call it from a client
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints

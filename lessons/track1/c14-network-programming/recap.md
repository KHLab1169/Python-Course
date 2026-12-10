# Recap: Network programming

## Summary

- A server waits at an address and port; a client connects to that address and port.
- The socket module sends and receives bytes, so text has to be encoded and decoded.
- urllib.request fetches web pages and files, and urllib.error tells you what went wrong.
- socketserver writes the accept loop for you; ThreadingTCPServer serves many clients at once.
- asyncio serves many clients in one thread by switching between them at each await.

## Functions

| Call | What it does |
| --- | --- |
| socket.socket() | Creates a new socket (TCP by default). |
| sock.bind((host, port)) | Attaches a server socket to an address and port. |
| sock.listen() | Starts waiting for clients to connect. |
| sock.accept() | Waits for a client and returns (connection, address). |
| socket.create_connection((host, port)) | Connects a client socket to a server. |
| sock.sendall(data) | Sends all the given bytes. |
| sock.recv(size) | Receives up to size bytes. |
| str.encode() / bytes.decode() | Converts between text and bytes. |
| urllib.request.urlopen(url) | Opens a URL and returns a response to read. |
| urllib.request.urlretrieve(url, filename) | Downloads a URL straight into a file. |
| urllib.error.HTTPError, URLError | Errors for a bad server answer and for no connection. |
| socketserver.ThreadingTCPServer | A server that handles each client in its own thread. |
| socketserver.StreamRequestHandler | Base class for handlers, with rfile and wfile. |
| asyncio.start_server(callback, host, port) | Starts an asyncio server that calls callback for each client. |

## Next

Chapter 15 builds on this with the web itself: reading HTML pages, building a small website with Flask, and talking to JSON web services.

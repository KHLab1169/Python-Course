# Threaded echo

Rewrite the echo server with socketserver and ThreadingTCPServer, and connect two clients at once.

## Hints

- Subclass socketserver.StreamRequestHandler and put the echo logic in its handle() method.
- self.rfile and self.wfile act like files for reading from and writing to the client. Loop over self.rfile to read line after line.
- Create socketserver.ThreadingTCPServer((host, port), YourHandler) and call serve_forever(). For the test, write a client that stays connected in a loop.

## Explanation

ThreadingTCPServer starts a new thread for every connection, so each client's handle() runs at the same time as the others. With the plain TCPServer, the second client would wait until the first one disconnects. Remember to add a newline to each message: the handler reads whole lines and waits until one arrives.

## Checklist

- Rewrite the echo server with socketserver and ThreadingTCPServer, and connect two clients at once
- The handler subclasses StreamRequestHandler and echoes each line in handle()
- Two clients connected at the same time both get their lines echoed, neither waiting for the other
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints

# --- threaded_echo_server.py ---
# Echo server that can talk to many clients at the same time.
import socketserver

HOST, PORT = "127.0.0.1", 12345

socketserver.ThreadingTCPServer.allow_reuse_address = True   # allow a quick restart on the same port

class EchoHandler(socketserver.StreamRequestHandler):
    def handle(self):
        print("Client connected:", self.client_address)
        for line in self.rfile:              # keep reading lines until the client hangs up
            self.wfile.write(line.upper())           # echo each line straight back
        print("Client left:", self.client_address)

with socketserver.ThreadingTCPServer((HOST, PORT), EchoHandler) as server:
    print(f"Threaded echo server on {HOST}:{PORT} (Ctrl+C to stop)")
    server.serve_forever()

# --- chat_client.py ---
# A client that stays connected and sends one line at a time.
import socket

with socket.create_connection(("127.0.0.1", 12345)) as client:
    reader = client.makefile("r", encoding="utf-8")   # read replies line by line
    while True:
        text = input("> ")
        if text == "quit":
            break
        client.sendall((text + "\n").encode("utf-8"))
        print("echo:", reader.readline().strip())

# Try it: start the server, then run chat_client.py in two terminals.
# Both clients get answers straight away, even while the other one is still connected.

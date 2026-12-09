import socket
import socketserver
import threading

class ShoutHandler(socketserver.StreamRequestHandler):
    def handle(self):                        # called once for every client
        line = self.rfile.readline()         # read one line sent by the client
        self.wfile.write(line.upper())       # send it back in capitals

server = socketserver.ThreadingTCPServer(("127.0.0.1", 0), ShoutHandler)
port = server.server_address[1]
threading.Thread(target=server.serve_forever, daemon=True).start()

for word in ["hello", "tea", "party"]:       # three quick clients
    with socket.create_connection(("127.0.0.1", port)) as client:
        client.sendall(word.encode() + b"\n")
        print(client.recv(1024).decode().strip())

server.shutdown()
server.server_close()

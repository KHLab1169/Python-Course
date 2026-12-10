import socket
import socketserver
import threading
import time

class SlowShout(socketserver.StreamRequestHandler):
    def handle(self):
        line = self.rfile.readline().decode().strip()
        time.sleep(0.3)                                  # pretend this is slow work
        self.wfile.write(f"{line.upper()}!\n".encode())

server = socketserver.ThreadingTCPServer(("127.0.0.1", 0), SlowShout)
port = server.server_address[1]
threading.Thread(target=server.serve_forever, daemon=True).start()

def client(word, results):
    with socket.create_connection(("127.0.0.1", port)) as c:
        c.sendall(f"{word}\n".encode())
        results.append(c.makefile().readline().strip())

results = []
start = time.perf_counter()
threads = [threading.Thread(target=client, args=(w, results)) for w in ["tea", "cake", "soup"]]
for t in threads: t.start()
for t in threads: t.join()
elapsed = time.perf_counter() - start
print(sorted(results))
print("three slow clients served together:", elapsed < 0.8)
server.shutdown()
server.server_close()
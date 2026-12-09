# --- time_server.py ---
# Replies with the current time to every client, then hangs up.
import socket
from datetime import datetime

HOST = "127.0.0.1"
PORT = 12346

server = socket.socket()
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # allow a quick restart on the same port
server.bind((HOST, PORT))
server.listen()
print(f"Time server on {HOST}:{PORT}")

while True:
    conn, address = server.accept()
    with conn:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        conn.sendall((now + "\n").encode("utf-8"))   # the client does not need to send anything

# --- time_client.py ---
import socket

with socket.create_connection(("127.0.0.1", 12346)) as client:
    print("The time on the server is", client.recv(1024).decode("utf-8").strip())

# You can also test it without a client program:
#   nc 127.0.0.1 12346        (macOS and Linux)
# Sample run:
# The time on the server is 2026-10-31 09:42:07

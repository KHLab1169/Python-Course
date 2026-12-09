# --- echo_server.py ---
# Echo server: sends back whatever a client sends.
import socket

HOST = "127.0.0.1"   # only this computer; use "0.0.0.0" to accept other computers
PORT = 12345         # any free number above 1023 works

server = socket.socket()
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # allow a quick restart on the same port
server.bind((HOST, PORT))
server.listen()
print(f"Echo server listening on {HOST}:{PORT} (press Ctrl+C to stop)")

while True:                                  # serve clients one after another, forever
    conn, address = server.accept()          # wait for a client
    with conn:                               # closes the connection at the end
        print("Connection from", address)
        data = conn.recv(1024)               # read the message (up to 1024 bytes)
        conn.sendall(data)                   # send exactly the same bytes back

# --- echo_client.py ---
# Echo client: sends one message and prints the reply.
import socket

HOST = "127.0.0.1"
PORT = 12345

message = input("Message to send: ")
with socket.create_connection((HOST, PORT)) as client:
    client.sendall(message.encode("utf-8"))  # str -> bytes
    reply = client.recv(1024)                # wait for the answer
print("Server replied:", reply.decode("utf-8"))  # bytes -> str

# Sample run (start echo_server.py in one terminal, then run the client in another):
# Message to send: tea for two
# Server replied: tea for two

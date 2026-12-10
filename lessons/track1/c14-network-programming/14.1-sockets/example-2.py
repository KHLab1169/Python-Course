import socket
import threading

def handle(command):
    """The 'protocol': one line in, one line out."""
    word, _, rest = command.partition(" ")
    if word == "ADD":
        return str(sum(int(n) for n in rest.split()))
    if word == "UPPER":
        return rest.upper()
    return f"ERROR unknown command {word!r}"

def serve(server, clients):
    for _ in range(clients):
        conn, _ = server.accept()
        with conn:
            conn.sendall(handle(conn.recv(1024).decode()).encode())

server = socket.create_server(("127.0.0.1", 0))
port = server.getsockname()[1]
t = threading.Thread(target=serve, args=(server, 3))
t.start()

for cmd in ["ADD 2 3 37", "UPPER shout this", "PING"]:
    with socket.create_connection(("127.0.0.1", port)) as c:
        c.sendall(cmd.encode())
        print(f"{cmd!r:>20} -> {c.recv(1024).decode()}")
t.join()
server.close()
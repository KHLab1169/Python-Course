import socket
import threading

def serve(server, clients):
    for _ in range(clients):
        conn, address = server.accept()          # wait for one client
        with conn:
            data = conn.recv(1024)
            conn.sendall(b"echo: " + data.upper())

server = socket.socket()
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("127.0.0.1", 0))                    # 0: pick any free port
server.listen()
port = server.getsockname()[1]
thread = threading.Thread(target=serve, args=(server, 2))
thread.start()

for message in ["hello", "how are you?"]:
    with socket.create_connection(("127.0.0.1", port)) as client:
        client.sendall(message.encode("utf-8"))
        print(client.recv(1024).decode("utf-8"))

thread.join()
server.close()
print("port was a number above 1024:", port > 1024)
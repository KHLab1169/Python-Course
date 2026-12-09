import socket
import threading

def serve_once(server):
    conn, address = server.accept()        # wait until one client connects
    with conn:
        data = conn.recv(1024)             # read up to 1024 bytes
        conn.sendall(b"Got: " + data)      # send a reply back

server = socket.socket()                   # a new TCP socket
server.bind(("127.0.0.1", 0))              # 127.0.0.1 is this computer; port 0 means "any free port"
server.listen()                            # start waiting for clients
port = server.getsockname()[1]             # which port did we get?
threading.Thread(target=serve_once, args=(server,)).start()

client = socket.create_connection(("127.0.0.1", port))
client.sendall(b"hello")                   # sockets send bytes, not str
print(client.recv(1024))
client.close()
server.close()

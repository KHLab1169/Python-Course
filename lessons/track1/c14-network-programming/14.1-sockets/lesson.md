# Sockets

Clients and servers, hosts and ports, and a minimal server and client with the socket module.

## Idea

Programs on a network talk through **sockets**: two endpoints connected by a channel that carries bytes in both directions. One side is the **server**: it waits at a known address for others to connect. The other side is the **client**: it connects to that address, sends a request and reads the reply. A web browser and a web server, a chat app and its service, a game and its host all work this way underneath.

An address has two parts. The **host** identifies the computer (`"localhost"` or `"127.0.0.1"` means this same computer, which is perfect for experiments). The **port** is a number from 1 to 65535 that identifies the program on that computer; web servers use 80 and 443, and numbers from 1024 up are free for your own programs.

A server goes through four steps: create a socket, `bind` it to a host and port, `listen`, then `accept` connections in a loop. `accept` waits until a client connects and returns a new socket just for that conversation. A client only needs to `connect` (or `socket.create_connection`). Both sides then use `sendall` and `recv`, which work with **bytes**, so text must be encoded before sending and decoded after receiving.

## How

- Server: `socket.socket()` → `bind((host, port))` → `listen()` → `conn, addr = accept()`.
- Client: `socket.create_connection((host, port))`.
- `conn.sendall(data_bytes)` sends everything; `conn.recv(1024)` reads up to 1024 bytes and returns `b""` when the other side closes.
- Encode text before sending (`text.encode()`), decode after receiving (`data.decode()`).
- Use `with` so sockets are closed; set `SO_REUSEADDR` so a restarted server can reuse its port.
- Port 0 asks the system for any free port, which suits tests.

## Common mistakes

**Sending a str.** `sendall("hi")` raises a TypeError. Send bytes: `"hi".encode()`.

**Assuming one `recv` gets the whole message.** Large messages can arrive in pieces. Loop until you have it all, or use a length prefix or a terminating newline.

**Using a port below 1024.** On Linux these need administrator rights. Pick a higher number.

**Leaving sockets open.** Use `with` or `close()`, otherwise the port can stay busy.

## Key points

- A server binds to a host and port, listens and accepts; a client connects.
- Sockets carry bytes: encode before sending and decode after receiving.
- `localhost` / `127.0.0.1` is your own computer, ideal for testing.
- Both sides must agree on a protocol: what a message looks like and how it ends.

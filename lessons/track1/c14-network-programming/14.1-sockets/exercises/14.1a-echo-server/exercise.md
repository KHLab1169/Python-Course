# Echo server

Write a server that sends back whatever a client sends, and a client that sends one message and prints the reply.

## Hints

- You need two programs: the server binds to an address and port, listens, and accepts; the client connects to the same address and port.
- Wrap accept() in a while True loop so the server keeps serving. Inside, recv() the data and sendall() the same data back.
- On the client, encode the text from input() to bytes before sendall(), and decode the reply before printing it.

## Explanation

The server's loop accepts one client at a time: accept() waits, recv() reads, sendall() replies, and the with block closes the connection. A common mistake is sending a str instead of bytes, which raises TypeError; call encode() first. Another is starting the client before the server, which gives ConnectionRefusedError.

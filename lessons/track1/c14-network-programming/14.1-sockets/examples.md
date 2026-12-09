# Examples for 14.1

## Worked example: A server and a client in one file

Sockets send and receive bytes, which is why the messages start with b. The thread only lets the server and the client share one file here; normally they are two separate programs, often on two computers.

## Example 1: An echo server and client in one program

The server runs in a background thread so one program can play both roles; normally they are separate programs, often on separate computers. Each connection carries bytes, so the client encodes before sending and decodes the reply.

## Example 2: A tiny protocol: commands and replies

Both sides agree on a format: a command word, a space and some text. That agreement is a **protocol**, just like HTTP is for the web. Keeping the logic in `handle` means it can be tested without any sockets.

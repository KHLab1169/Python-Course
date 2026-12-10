# Practice: Frame messages on a socket

A TCP socket delivers a stream of bytes, not messages: one recv() may return half a message, or two and a bit. Programs therefore frame each message. Write the framing for a simple protocol: each message is sent as its length in 4 bytes (big-endian) followed by the message text in UTF-8.

Specification:
- encode(message) returns the bytes to send, for example encode("hi") is b"\x00\x00\x00\x02hi".
- decode(buffer) takes all the bytes received so far and returns (messages, rest): a list of every complete message, and the bytes of an incomplete message still waiting for the rest.

Examples:
- decode(encode("hi") + encode("yo")) returns (["hi", "yo"], b"")
- decode(encode("hello")[:6]) returns ([], the same 6 bytes)

Hint: int.to_bytes(4, "big") and int.from_bytes(b, "big") convert between numbers and bytes; lengths count bytes, not characters.

## Hints

- encode: data = message.encode("utf-8"), then len(data).to_bytes(4, "big") + data.
- decode: loop while at least 4 bytes are there; read the size from the first 4.
- If fewer than 4 + size bytes are there, stop and return what is left; otherwise take the message and slice it off the front.

## Explanation

Length prefixes are how many real protocols frame messages (PostgreSQL, Kafka, gRPC over HTTP/2, WebSocket frames). The bug this exercise trains against is assuming one recv() returns one message: on a fast local test it usually does, so the program works until it runs over a real network. Counting characters instead of bytes is the second classic: it works for English and breaks on the first é. A socket loop then becomes: buffer += sock.recv(4096); messages, buffer = decode(buffer).

# Time server

Write a server that replies with the current time to every client that connects.

## Hints

- This is the echo server with a different reply: the server does not need to read anything from the client.
- Use datetime.now().strftime(...) to turn the current time into text.
- Encode the text and sendall() it right after accept(), then let the with block close the connection.

## Explanation

The server sends first and closes, so the client only has to connect and read. The setsockopt line matters: without it, restarting the server right after stopping it often fails with 'Address already in use', because the operating system keeps the old port reserved for a short while.

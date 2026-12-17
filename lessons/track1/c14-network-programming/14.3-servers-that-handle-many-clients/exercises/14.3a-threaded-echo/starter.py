# --- threaded_echo_server.py ---
import socketserver

HOST, PORT = "127.0.0.1", 12345


class EchoHandler(socketserver.StreamRequestHandler):
    def handle(self):
        ...

# --- chat_client.py ---
import socket

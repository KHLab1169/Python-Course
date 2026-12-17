# --- client.py ---
# Usage: python client.py http://localhost:4242 shared peers.txt
# peers.txt lists the URLs of other peers, one per line.
import secrets
import sys
import threading
from cmd import Cmd
from xmlrpc.client import Fault, ServerProxy
from xmlrpc.server import SimpleXMLRPCServer

from node import Node


class Client(Cmd):
    prompt = "> "
    intro = "Type 'fetch FILENAME' to download a file, or 'exit' to quit."

    def __init__(self, url, folder, peers_file):
        super().__init__()
        self.secret = secrets.token_hex(16)        # random, known only to this program
        port = int(url.rsplit(":", 1)[1])
        self.server = SimpleXMLRPCServer(("localhost", port), logRequests=False)
        self.server.register_instance(Node(url, folder, self.secret))
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.peer = ServerProxy(url)               # our own peer
        with open(peers_file) as f:
            for line in f:
                if line.strip():
                    self.peer.hello(line.strip())

    def do_fetch(self, arg):
        """fetch FILENAME: find a file on the network and copy it here"""
        name = arg.strip()
        if not name:
            print("Please give a file name, like: fetch notes.txt")
            return
        try:
            self.peer.fetch(name, self.secret)
            print(f"Fetched {name} with {self.secret}.")
        except Fault as f:
            print(f"Could not fetch {name}: {f.faultString}")
        except OSError as e:
            print(f"Network problem: {e}")

    def do_exit(self, arg):
        """exit: stop sharing and quit"""
        print("Goodbye.")
        self.server.shutdown()
        return True

    do_EOF = do_exit            # Ctrl+D (or the end of piped input) also quits

    def emptyline(self):
        pass                    # do nothing on an empty line instead of repeating


def main():
    url, folder, peers_file = sys.argv[1:4]
    Client(url, folder, peers_file).cmdloop()


if __name__ == "__main__":
    main()

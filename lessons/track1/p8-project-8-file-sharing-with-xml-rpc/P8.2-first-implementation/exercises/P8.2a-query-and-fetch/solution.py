"""A peer in a tiny file-sharing network.

Start one with:  python node.py http://localhost:4242 peer1 my-secret
"""
import sys
from pathlib import Path
from xmlrpc.client import Binary, Fault, ServerProxy
from xmlrpc.server import SimpleXMLRPCServer

NOT_FOUND = 1          # fault codes sent back to callers
ACCESS_DENIED = 2


class Node:
    def __init__(self, url, folder, secret):
        self.url = url                  # how other peers reach this one
        self.folder = Path(folder)      # the folder this peer shares
        self.secret = secret            # needed to make this peer download things
        self.known = set()              # URLs of other peers we know about
        self.folder.mkdir(exist_ok=True)

    def hello(self, other_url):
        """Remember another peer."""
        self.known.add(other_url)
        return True                     # XML-RPC calls must return a value

    def query(self, name, history):
        """Return the file's contents if this peer, or a peer it knows, has it.
        history lists the peers already asked, so a query never goes round in circles."""
        path = self.folder / name
        if path.is_file():
            return Binary(path.read_bytes())
        return self._ask_others(name, history + [self.url])

    def fetch(self, name, secret):
        """Find a file somewhere on the network and save a copy here."""
        if secret != self.secret:
            raise Fault(ACCESS_DENIED, "Wrong secret")
        data = self.query(name, [])
        (self.folder / name).write_bytes(data.data)
        return True

    def _ask_others(self, name, history):
        # Methods starting with _ are not offered to other peers.
        for other in list(self.known):
            if other in history:
                continue                # already asked
            try:
                return ServerProxy(other).query(name, history)
            except Fault:
                continue                # that peer did not have it either
            except OSError:
                self.known.discard(other)   # that peer is offline: forget it
        raise Fault(NOT_FOUND, f"Could not find {name}")


def main():
    url, folder, secret = sys.argv[1:4]
    port = int(url.rsplit(":", 1)[1])
    server = SimpleXMLRPCServer(("localhost", port), logRequests=False)
    server.register_instance(Node(url, folder, secret))
    print(f"Peer {url} is sharing the folder {folder}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()

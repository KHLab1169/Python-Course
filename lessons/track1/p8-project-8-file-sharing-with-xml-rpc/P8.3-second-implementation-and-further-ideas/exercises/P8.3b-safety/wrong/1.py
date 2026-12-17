"""A safer peer: it never reads or writes outside its folder,
and queries stop after passing through a few peers."""
import sys
from pathlib import Path
from xmlrpc.client import Binary, Fault, ServerProxy
from xmlrpc.server import SimpleXMLRPCServer

NOT_FOUND = 1
ACCESS_DENIED = 2
MAX_HISTORY_LENGTH = 6      # a query visits at most this many peers


def inside(folder, path):
    """True if path is really inside folder, after working out any .. parts."""
    return str(path.resolve()).startswith(str(folder.resolve()))


class Node:
    def __init__(self, url, folder, secret):
        self.url = url
        self.folder = Path(folder)
        self.secret = secret
        self.known = set()
        self.folder.mkdir(exist_ok=True)

    def hello(self, other_url):
        self.known.add(other_url)
        return True

    def query(self, name, history):
        path = self.folder / name
        if not inside(self.folder, path):
            raise Fault(ACCESS_DENIED, "Only files in the shared folder can be shared")
        if path.is_file():
            return Binary(path.read_bytes())
        if len(history) >= MAX_HISTORY_LENGTH:
            raise Fault(NOT_FOUND, f"Could not find {name} (search went too far)")
        return self._ask_others(name, history + [self.url])

    def fetch(self, name, secret):
        if secret != self.secret:
            raise Fault(ACCESS_DENIED, "Wrong secret")
        path = self.folder / name
        if not inside(self.folder, path):        # never write outside our folder
            raise Fault(ACCESS_DENIED, "Only files in the shared folder can be saved")
        data = self.query(name, [])
        path.write_bytes(data.data)
        return True

    def _ask_others(self, name, history):
        for other in list(self.known):
            if other in history:
                continue
            try:
                return ServerProxy(other).query(name, history)
            except Fault as f:
                if f.faultCode == ACCESS_DENIED:
                    raise                        # pass refusals straight back
                continue
            except OSError:
                self.known.discard(other)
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

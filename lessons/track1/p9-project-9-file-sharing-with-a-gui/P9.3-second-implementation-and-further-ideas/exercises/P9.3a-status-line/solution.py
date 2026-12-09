# --- gui.py ---
# Usage: python gui.py http://localhost:4242 shared peers.txt
# Needs node.py from Project 8 (P8.3b) in the same folder.
import secrets
import sys
import threading
import tkinter as tk
from pathlib import Path
from tkinter import messagebox
from xmlrpc.client import Fault, ServerProxy
from xmlrpc.server import SimpleXMLRPCServer

from node import Node


def start_peer(url, folder, secret):
    """Run a Node in a background thread and return its server."""
    port = int(url.rsplit(":", 1)[1])
    server = SimpleXMLRPCServer(("localhost", port), logRequests=False)
    server.register_instance(Node(url, folder, secret))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


class App(tk.Tk):
    def __init__(self, url, folder, peers_file):
        super().__init__()
        self.title("File sharing")
        self.folder = Path(folder)
        self.secret = secrets.token_hex(16)
        self.server = start_peer(url, folder, self.secret)
        self.peer = ServerProxy(url)
        with open(peers_file) as f:
            for line in f:
                if line.strip():
                    self.peer.hello(line.strip())
        self.build_window()
        self.refresh()                       # show what we already share
        self.status.set(f"Sharing {self.files.size()} file(s) from {folder}.")
        self.protocol("WM_DELETE_WINDOW", self.quit_app)   # tidy up when closed

    def build_window(self):
        tk.Label(self, text="File name:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.query = tk.Entry(self, width=30)
        self.query.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
        self.query.bind("<Return>", lambda event: self.fetch())
        tk.Button(self, text="Fetch", command=self.fetch).grid(row=0, column=2, padx=5, pady=5)
        self.files = tk.Listbox(self, height=10)
        self.files.grid(row=1, column=0, columnspan=3, padx=5, pady=5, sticky="nsew")
        # A status line along the bottom of the window.
        self.status = tk.StringVar(value="Ready.")
        tk.Label(self, textvariable=self.status, anchor="w", relief="sunken").grid(
            row=2, column=0, columnspan=3, sticky="ew")
        self.columnconfigure(1, weight=1)
        self.rowconfigure(1, weight=1)

    def fetch(self):
        name = self.query.get().strip()
        if not name:
            messagebox.showwarning("No file name", "Type the name of a file to fetch.")
            return
        self.status.set(f"Fetching {name}...")
        self.update_idletasks()                 # draw the new status before the slow part
        try:
            self.peer.fetch(name, self.secret)
        except Fault as f:
            self.status.set(f"Could not fetch {name}.")
            messagebox.showerror("Fetch failed", f.faultString)
        except OSError as e:
            self.status.set("Network problem.")
            messagebox.showerror("Network problem", str(e))
        else:
            self.query.delete(0, "end")
            self.refresh()
            self.status.set(f"Fetched {name}.")

    def refresh(self):
        """Show the files in our shared folder, sorted by name."""
        self.files.delete(0, "end")
        for path in sorted(self.folder.iterdir()):
            if path.is_file():
                self.files.insert("end", path.name)

    def quit_app(self):
        self.server.shutdown()
        self.destroy()


def main():
    url, folder, peers_file = sys.argv[1:4]
    App(url, folder, peers_file).mainloop()


if __name__ == "__main__":
    main()

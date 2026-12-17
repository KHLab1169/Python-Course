# --- server.py ---
from pathlib import Path
from xmlrpc.server import SimpleXMLRPCServer

SHARED = Path("shared")

# --- client.py ---
from xmlrpc.client import ServerProxy

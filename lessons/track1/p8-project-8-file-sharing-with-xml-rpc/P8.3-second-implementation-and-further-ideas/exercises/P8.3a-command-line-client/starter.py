# --- client.py ---
# Usage: python client.py http://localhost:4242 shared peers.txt
import secrets
import sys
import threading
from cmd import Cmd
from xmlrpc.client import Fault, ServerProxy
from xmlrpc.server import SimpleXMLRPCServer

from node import Node


class Client(Cmd):
    prompt = "> "

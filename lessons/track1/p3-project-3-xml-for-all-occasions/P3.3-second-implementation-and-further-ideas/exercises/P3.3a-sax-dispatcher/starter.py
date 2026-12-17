import html
from pathlib import Path
from xml.sax import parse
from xml.sax.handler import ContentHandler


class Dispatcher(ContentHandler):
    """Calls start_<tag> and end_<tag> methods when they exist."""

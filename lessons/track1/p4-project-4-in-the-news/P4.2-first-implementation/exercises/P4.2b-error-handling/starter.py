import xml.etree.ElementTree as ET
from urllib.error import URLError
from urllib.request import Request, urlopen


def headlines(url, count=10):
    """Return up to count titles, or an empty list if anything goes wrong."""

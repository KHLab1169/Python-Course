import os
import xml.etree.ElementTree as ET
from pathlib import Path


def collect_pages(element, folder):
    """First pass: a list of (path, title) for every page."""

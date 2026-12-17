import os
import sys
from urllib.error import URLError
from urllib.request import urlopen


def fetch_csv(url, cache_path="data_cache.csv"):
    """Download url into cache_path and return cache_path."""

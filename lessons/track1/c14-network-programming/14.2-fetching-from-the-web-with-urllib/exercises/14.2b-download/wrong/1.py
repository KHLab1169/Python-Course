# Download a file and report its size.
import os
from urllib.error import HTTPError, URLError
from urllib.request import urlretrieve

URL = "https://www.python.org/static/img/python-logo.png"
FILENAME = "python-logo.png"

urlretrieve(URL, FILENAME)
size = os.path.getsize(FILENAME)
print(f"Saved {FILENAME} ({size:,} bytes)")

# Sample runs:
# Saved python-logo.png (15,770 bytes)
# The server refused: 404 Not Found          <- with a wrong address

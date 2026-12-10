# Download a file and report its size.
import os
from urllib.error import HTTPError, URLError
from urllib.request import urlretrieve

URL = "https://www.python.org/static/img/python-logo.png"
FILENAME = "python-logo.png"

try:
    urlretrieve(URL, FILENAME)                 # download straight into a file
except HTTPError as error:                     # the server answered, but with an error code
    print(f"The server refused: {error.code} {error.reason}")
except URLError as error:                      # could not reach the server at all
    print(f"Could not connect: {error.reason}")
else:                                          # runs only when the download worked
    size = os.path.getsize(FILENAME)
    print(f"Saved {FILENAME} ({size:,} bytes)")

# Sample runs:
# Saved python-logo.png (15,770 bytes)
# The server refused: 404 Not Found          <- with a wrong address

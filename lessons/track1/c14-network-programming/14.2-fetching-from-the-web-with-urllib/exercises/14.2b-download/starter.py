import os
from urllib.error import HTTPError, URLError
from urllib.request import urlretrieve

# The tests give your program pretend web pages, so it works the same with no internet.
URL = "https://www.python.org/static/img/python-logo.png"
FILENAME = "python-logo.png"

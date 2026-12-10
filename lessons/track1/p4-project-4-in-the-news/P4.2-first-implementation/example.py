import xml.etree.ElementTree as ET
from urllib.error import URLError
from urllib.request import urlopen

try:
    urlopen("http://127.0.0.1:9/feed.xml", timeout=5)   # nothing listens on port 9
except URLError as error:
    print("Network problem:", error.reason)

try:
    ET.fromstring("<rss><channel><title>Cut off")
except ET.ParseError as error:
    print("Bad XML:", error)

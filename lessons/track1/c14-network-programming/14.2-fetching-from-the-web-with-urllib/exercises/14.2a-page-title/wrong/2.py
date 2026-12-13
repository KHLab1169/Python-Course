# Print the title of a web page.
from urllib.request import urlopen

URL = "https://www.python.org"

with urlopen(URL) as response:                 # open the page
    html = response.read().decode("utf-8")     # bytes -> text

start = html.find("<title>")                   # position of the opening tag
end = html.find("</title>")                    # position of the closing tag

title = html[start + len("<title>"):end]
print("Title:", title.strip())

# Sample run:
# Title: Welcome to Python.org

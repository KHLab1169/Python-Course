import os
import sys

print("Arguments:", sys.argv[1:])           # words typed after the script name
print("Python 3.8 or newer:", sys.version_info >= (3, 8))
print("Path separator:", os.sep)
print(os.path.join("data", "scores.txt"))   # builds a path the right way
print(os.path.splitext("holiday.jpg"))      # splits off the extension
print(os.environ.get("FAVOURITE_COLOUR", "not set"))

if len(sys.argv) > 3:
    sys.exit("Too many arguments")          # stop with a message
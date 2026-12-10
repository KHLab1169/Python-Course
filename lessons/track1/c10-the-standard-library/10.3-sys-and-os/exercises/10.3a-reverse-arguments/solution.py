import sys

arguments = sys.argv[1:]           # leave out the script name
arguments.reverse()                # reverse the list in place
print(" ".join(arguments))

# Sample run:
# $ python reverse.py one two three
# three two one
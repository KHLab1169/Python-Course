import io
import sys

sys.stdin = io.StringIO("line one\n\nline two\n")   # pretend the user ran: python count.py < notes.txt

text = sys.stdin.read()
lines = text.splitlines()
print(f"{len(lines)} lines, {sum(1 for l in lines if l.strip())} with text, {len(text.split())} words")
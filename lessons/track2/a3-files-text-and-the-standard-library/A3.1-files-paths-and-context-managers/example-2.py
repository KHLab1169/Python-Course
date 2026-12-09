from pathlib import Path

log = Path("big.log")
with log.open("w", encoding="utf-8") as f:
    for i in range(200_000):
        f.write(f"{i} {'ERROR' if i % 1000 == 0 else 'INFO'} request handled\n")

errors = 0
longest = ""
with log.open(encoding="utf-8") as f:
    for line in f:                            # one line at a time, never the whole file
        if " ERROR " in line:
            errors += 1
        longest = max(longest, line.rstrip("\n"), key=len)
print(f"{log.stat().st_size:,} bytes, {errors} errors, longest line: {longest!r}")
print(f.closed, "- the with block closed the file")

try:
    Path("café.txt").write_bytes("café".encode("latin-1"))
    Path("café.txt").read_text(encoding="utf-8")
except UnicodeDecodeError as error:
    print("UnicodeDecodeError:", error.reason)
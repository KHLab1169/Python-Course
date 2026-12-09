from pathlib import Path

Path("big.log").write_text("".join(f"{'ERROR' if n % 7 == 0 else 'INFO'} event {n}\n" for n in range(1, 50)))

def matching_lines(path, word):
    with open(path, encoding="utf-8") as f:
        for line in f:
            if word in line:
                yield line.rstrip("\n")

errors = list(matching_lines("big.log", "ERROR"))
print(len(errors), errors[:3])

chunks = 0
total = 0
with open("big.log", "rb") as f:
    while True:
        block = f.read(256)
        if not block:
            break
        chunks += 1
        total += len(block)
print(f"read {total} bytes in {chunks} chunks of up to 256")
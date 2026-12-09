from pathlib import Path

Path("hello.txt").write_text("café\n", encoding="utf-8")

f = open("hello.txt", encoding="utf-8")
text = f.read()
f.close()
f = open("hello.txt", "rb")
raw = f.read()
f.close()

print(repr(text), len(text))
print(raw, len(raw))
print(raw.decode("utf-8") == text)

f = open("copy.bin", "wb")
f.write(raw)
f.close()
print(Path("copy.bin").read_bytes() == raw)
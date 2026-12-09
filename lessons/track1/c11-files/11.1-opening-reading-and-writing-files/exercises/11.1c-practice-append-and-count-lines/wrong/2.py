def append_line(path, text):
    with open(path, "a", encoding="utf-8") as f:
        f.write(text)
def count_lines(path):
    with open(path, encoding="utf-8") as f:
        return len(f.readlines())

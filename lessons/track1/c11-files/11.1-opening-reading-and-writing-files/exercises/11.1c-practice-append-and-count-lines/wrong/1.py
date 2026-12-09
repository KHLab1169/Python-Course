def append_line(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
def count_lines(path):
    try:
        with open(path, encoding="utf-8") as f:
            return len(f.readlines())
    except FileNotFoundError:
        return 0

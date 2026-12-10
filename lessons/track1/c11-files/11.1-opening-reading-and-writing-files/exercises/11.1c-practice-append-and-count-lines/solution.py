def append_line(path, text):
    f = open(path, "a", encoding="utf-8")
    f.write(text + "\n")
    f.close()


def count_lines(path):
    try:
        f = open(path, encoding="utf-8")
    except FileNotFoundError:
        return 0
    text = f.read()
    f.close()
    return text.count("\n")

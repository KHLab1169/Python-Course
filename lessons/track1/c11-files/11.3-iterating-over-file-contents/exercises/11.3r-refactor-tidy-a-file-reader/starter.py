def read_names(path):
    f = open(path, encoding="utf-8")
    result = ""
    for line in f:
        line = line.strip()
        if line:
            result += line.title() + ", "
    f.close()
    return result[:-2]

def read_names(path):
    with open(path, encoding="utf-8") as f:
        names = [line.strip().title() for line in f if line.strip()]
    return ", ".join(names)

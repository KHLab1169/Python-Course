def parse_config(text):
    config = {}
    for number, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        key, sep, value = line.rpartition("=")
        key = key.strip()
        if not sep or not key:
            raise ValueError(f"line {number}: expected key=value, got {raw!r}")
        config[key] = value.strip()
    return config


SAMPLE = """
# database settings
host = localhost
port=5432

name = app=prod
"""

if __name__ == "__main__":
    print(parse_config(SAMPLE))
    assert parse_config(SAMPLE)["name"] == "app=prod"
    try:
        parse_config("host=a\nthis line is wrong\n")
    except ValueError as err:
        print("error:", err)

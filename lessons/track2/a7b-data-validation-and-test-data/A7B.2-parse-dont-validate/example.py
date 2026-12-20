TRUE, FALSE = {"true", "1", "yes", "on"}, {"false", "0", "no", "off"}


def parse_bool(text):
    word = text.strip().lower()
    if word in TRUE:
        return True
    if word in FALSE:
        return False
    raise ValueError(f"not a yes/no value: {text!r}")


for text in ["true", "false", "0", "maybe"]:
    try:
        parsed = parse_bool(text)
    except ValueError as error:
        parsed = f"error ({error})"
    print(f"{text!r:8} bool() says {bool(text)!s:5}  the parser says {parsed}")

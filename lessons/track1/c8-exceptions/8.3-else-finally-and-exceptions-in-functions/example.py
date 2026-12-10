def parse_percent(text):
    try:
        value = float(text.rstrip("%"))
    except ValueError:
        print(f"  could not read {text!r}")
        return None
    else:
        print(f"  read {value}")
        return value / 100
    finally:
        print(f"  finished with {text!r}")


for text in ["45%", "abc"]:
    print(text, "->", parse_percent(text))
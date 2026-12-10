def read_ratio(text):
    try:
        a, b = text.split("/")
        value = int(a) / int(b)
    except ValueError:
        return f"{text!r}: not in the form A/B with whole numbers"
    except ZeroDivisionError:
        return f"{text!r}: the bottom number cannot be zero"
    else:
        return f"{text!r} = {value:.3f}"
    finally:
        print(f"  (checked {text!r})")

for t in ["3/4", "3/0", "three/4", "1/2/3"]:
    print(read_ratio(t))
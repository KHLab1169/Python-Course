def read_setting(text):
    print(f"reading {text!r}")
    try:
        value = int(text)
    except ValueError:
        print("  not a number, using 10")
        return 10
    else:
        print("  ok")                  # only on success
        return value
    finally:
        print("  done with", repr(text))  # always, even after return

print(read_setting("25"))
print(read_setting("abc"))
def average(*values):
    """Average of any number of values; None when there are none."""
    if not values:
        return None
    return sum(values) / len(values)

print(average(4, 8, 6))
print(average(10))
print(average())

def tag(name, *children, **attributes):
    attrs = "".join(f' {k}="{v}"' for k, v in attributes.items())
    return f"<{name}{attrs}>{''.join(children)}</{name}>"

print(tag("p", "Hello, ", "world", id="intro", lang="en"))
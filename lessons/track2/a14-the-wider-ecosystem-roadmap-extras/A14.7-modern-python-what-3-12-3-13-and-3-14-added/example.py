from string.templatelib import Interpolation, Template

name = "<img src=x onerror=alert(1)>"
f = f"<p>Hello {name}!</p>"
t = t"<p>Hello {name}!</p>"

print(type(f).__name__, "->", f)
print("is a Template:", isinstance(t, Template), "| text:", t.strings, "| values:", t.values)
for part in t:
    if isinstance(part, Interpolation):
        print("  value", repr(part.value), "from the expression", part.expression)
    else:
        print("  text ", repr(part))

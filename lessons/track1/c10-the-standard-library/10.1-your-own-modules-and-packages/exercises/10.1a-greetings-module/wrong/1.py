# --- greetings.py ---
"""Functions for greeting people."""


def greet(name):
    """Return a friendly greeting for name."""
    return f"Hello, {name}! Nice to see you."


print(greet("Test"))
assert greet("Ada") == "Hello, Ada! Nice to see you."
print("greetings.py works")

# --- hello_app.py ---
import greetings

for person in ["Ada", "Grace", "Linus"]:
    print(greetings.greet(person))

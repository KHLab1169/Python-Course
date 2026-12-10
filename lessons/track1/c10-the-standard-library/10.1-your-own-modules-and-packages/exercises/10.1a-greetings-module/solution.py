# --- greetings.py ---
"""Functions for greeting people."""


def greet(name):
    """Return a friendly greeting for name."""
    return f"Hello, {name}! Nice to see you."


if __name__ == "__main__":
    # Quick checks that run only when this file is started directly
    print(greet("Test"))
    assert greet("Ada") == "Hello, Ada! Nice to see you."
    print("greetings.py works")

# --- hello_app.py ---
import greetings

for person in ["Ada", "Grace", "Linus"]:
    print(greetings.greet(person))

# Running "python hello_app.py" prints three greetings and no test output.
# Running "python greetings.py" prints the test lines.
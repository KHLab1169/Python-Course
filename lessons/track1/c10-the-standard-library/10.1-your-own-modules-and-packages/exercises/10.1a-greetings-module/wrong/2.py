# --- greetings.py ---
"""Functions for greeting people."""


def greet(name):
    """Print a friendly greeting for name."""
    print(f"Hello, {name}! Nice to see you.")


if __name__ == "__main__":
    greet("Test")

# --- hello_app.py ---
import greetings

for person in ["Ada", "Grace", "Linus"]:
    greetings.greet(person)

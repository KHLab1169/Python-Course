import argparse

parser = argparse.ArgumentParser(description="Greet someone by name.")
parser.add_argument("name", help="the person to greet")
parser.add_argument("--shout", action="store_true", help="greet in capital letters")
args = parser.parse_args()
print(f"Hello, {args.name}!".upper())

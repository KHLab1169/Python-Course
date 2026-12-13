import argparse

parser = argparse.ArgumentParser(description="Greet someone by name.")
parser.add_argument("name", help="the person to greet")
parser.add_argument("shout", help="greet in capital letters")
args = parser.parse_args()
message = f"Hello, {args.name}!"
if args.shout:
    message = message.upper()
print(message)

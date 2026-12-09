import argparse

parser = argparse.ArgumentParser(description="Greet someone by name.")
parser.add_argument("name", help="the person to greet")
parser.add_argument("--shout", action="store_true", help="greet in capital letters")
args = parser.parse_args()

message = f"Hello, {args.name}!"
if args.shout:
    message = message.upper()
print(message)

# Sample runs:
# $ python greet.py Ada            -> Hello, Ada!
# $ python greet.py Ada --shout    -> HELLO, ADA!
# $ python greet.py                -> an error saying name is required
import argparse

parser = argparse.ArgumentParser(prog="greet", description="Greet people.")
parser.add_argument("names", nargs="+", help="who to greet")
parser.add_argument("-g", "--greeting", default="Hello", help="word to use")
parser.add_argument("--shout", action="store_true", help="use capitals")
parser.add_argument("--times", type=int, choices=[1, 2, 3], default=1)

args = parser.parse_args(["Ana", "Noor", "--shout", "-g", "Bonjour"])
print(args)
for name in args.names:
    line = f"{args.greeting}, {name}!"
    print(line.upper() if args.shout else line)
# Argument parser

Write a script with argparse that takes a name and an optional --shout flag.

## Hints

- Create a parser with argparse.ArgumentParser(description=...). parser.add_argument("name") adds a required argument.
- For the flag, add_argument("--shout", action="store_true") makes args.shout True when the flag is given and False otherwise.
- Call parser.parse_args() and read args.name and args.shout. Run python greet.py --help to see the help text argparse writes for you.

## Explanation

argparse checks the arguments, writes the --help text and prints clear errors, which would take many lines with sys.argv. Options that start with -- are optional; names without dashes are required. A common slip is reading args.Name when you defined name: the attribute names match exactly.

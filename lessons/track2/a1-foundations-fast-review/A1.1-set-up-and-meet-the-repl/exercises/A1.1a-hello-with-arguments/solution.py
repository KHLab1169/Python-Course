# greet.py -- run with:  python greet.py Ada
import sys


def main():
    if len(sys.argv) < 2:
        print("usage: python greet.py NAME")
        sys.exit(1)  # a non-zero exit code tells the shell something went wrong
    name = " ".join(sys.argv[1:])
    print(f"Hello, {name}! Welcome to Python.")


if __name__ == "__main__":
    main()
# greet.py -- run with:  python greet.py Ada
import sys


def main():
    name = " ".join(sys.argv[1:])
    print(f"Hello, {name}! Welcome to Python.")


if __name__ == "__main__":
    main()

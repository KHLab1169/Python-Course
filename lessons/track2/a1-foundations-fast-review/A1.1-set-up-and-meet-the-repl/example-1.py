import sys

sys.argv = ["greet.py", "Ada"]          # as if run with:  python greet.py Ada

def main(argv):
    if len(argv) < 2:
        print(f"usage: {argv[0]} NAME", file=sys.stderr)
        return 2
    print(f"Hello, {argv[1]}! ({len(argv) - 1} argument)")
    return 0

print("exit code:", main(sys.argv))
print("exit code:", main(["greet.py"]))
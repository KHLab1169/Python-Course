import argparse
import sys

def build_parser():
    parser = argparse.ArgumentParser(prog="notes", description="Keep short notes.")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add", help="add a note")
    add.add_argument("text", nargs="+")
    add.add_argument("--tag", choices=["work", "home"], default="home")
    show = sub.add_parser("show", help="show recent notes")
    show.add_argument("-n", type=int, default=3, metavar="N", help="how many (default 3)")
    return parser

def main(argv=None):
    args = build_parser().parse_args(argv)
    if args.command == "add":
        print(f"added [{args.tag}] {' '.join(args.text)}")
    elif args.command == "show":
        print(f"showing the last {args.n} notes")
    return 0

print(main(["add", "buy", "tea", "--tag", "work"]))
print(main(["show", "-n", "5"]))
sys.stderr = sys.stdout                      # let this page show argparse's error output
for bad in [["show", "-n", "lots"], ["add", "x", "--tag", "garden"]]:
    try:
        main(bad)
    except SystemExit as exit:
        print("exit code", exit.code)
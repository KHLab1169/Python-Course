import argparse
import json
import sys
import tempfile
from pathlib import Path


def load(path):
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save(path, todos):
    path.write_text(json.dumps(todos, indent=2), encoding="utf-8")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="todo")
    parser.add_argument("--file", type=Path, default=Path("todo.json"), help="data file")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add", help="add a task")
    add.add_argument("text", nargs="+")
    sub.add_parser("list", help="show tasks")
    done = sub.add_parser("done", help="mark a task as done")
    done.add_argument("number", type=int)
    args = parser.parse_args(argv)

    todos = load(args.file)
    if args.command == "add":
        todos.append({"text": " ".join(args.text), "done": False})
        save(args.file, todos)
        print(f"Added #{len(todos)}")
    elif args.command == "list":
        if not todos:
            print("Nothing to do.")
        for i, t in enumerate(todos, start=1):
            print(f"{i:>3}. [{'x' if t['done'] else ' '}] {t['text']}")
    elif args.command == "done":
        if not 1 <= args.number <= len(todos):
            print(f"todo: no task #{args.number}", file=sys.stderr)
            return 1
        todos[args.number - 1]["done"] = True
        save(args.file, todos)
        print(f"Done #{args.number}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sys.exit(main())
    with tempfile.TemporaryDirectory() as tmp:
        f = str(Path(tmp) / "todo.json")
        main(["--file", f, "add", "Read", "the", "argparse", "docs"])
        main(["--file", f, "add", "Write", "tests"])
        main(["--file", f, "done", "1"])
        main(["--file", f, "list"])
        assert main(["--file", f, "done", "9"]) == 1
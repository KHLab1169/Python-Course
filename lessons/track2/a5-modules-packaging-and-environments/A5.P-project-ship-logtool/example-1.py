import argparse
from importlib.metadata import PackageNotFoundError, version

def get_version(dist="logtool"):
    try:
        return version(dist)
    except PackageNotFoundError:
        return "0.0.0+unknown"                     # running from a source checkout

def main(argv=None):
    parser = argparse.ArgumentParser(prog="logtool")
    parser.add_argument("--version", action="version", version=f"%(prog)s {get_version()}")
    parser.add_argument("paths", nargs="*")
    args = parser.parse_args(argv)
    print(f"analysing {len(args.paths)} file(s)")
    return 0

print(main(["a.log", "b.log"]))
try:
    main(["--version"])
except SystemExit as exit:
    print("exit code", exit.code)
print("pip's own version, read the same way:", version("pip").count(".") >= 1)
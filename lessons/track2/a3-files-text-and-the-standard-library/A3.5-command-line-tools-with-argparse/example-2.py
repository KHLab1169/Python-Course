import argparse

parser = argparse.ArgumentParser(prog="resize", description="Resize images in a folder.")
parser.add_argument("folder", help="folder containing the images")
parser.add_argument("-w", "--width", type=int, required=True, help="new width in pixels")
parser.add_argument("--format", choices=["png", "jpg", "webp"], default="png")
parser.add_argument("-v", "--verbose", action="store_true", help="print each file")
parser.print_help()
print()
print(parser.parse_args(["photos", "-w", "800", "-v"]))
import argparse
import logging
import statistics
import sys

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s", stream=sys.stdout)

parser = argparse.ArgumentParser(description="Summarise test scores.")
parser.add_argument("scores", type=float, nargs="+", help="one or more scores")
parser.add_argument("--pass-mark", type=float, default=60)
args = parser.parse_args(["72", "95", "58", "81", "--pass-mark", "70"])

logging.info("read %d scores", len(args.scores))
print("mean:", statistics.mean(args.scores), "median:", statistics.median(args.scores))
failed = [s for s in args.scores if s < args.pass_mark]
if failed:
    logging.warning("%d below the pass mark of %g: %s", len(failed), args.pass_mark, failed)
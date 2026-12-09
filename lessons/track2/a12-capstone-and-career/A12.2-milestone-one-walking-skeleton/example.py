"""Thinnest end-to-end slice of a CLI: read input, do one real thing, write output, test it."""
import argparse
import csv
import io
import sys


def summarise(rows: list[dict[str, str]]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for row in rows:
        counts[row["status"]] = counts.get(row["status"], 0) + 1
    return counts


def main(argv: list[str], stdin=sys.stdin, stdout=sys.stdout) -> int:
    parser = argparse.ArgumentParser(description="Count test results by status")
    parser.parse_args(argv)
    for status, n in sorted(summarise(list(csv.DictReader(stdin))).items()):
        print(f"{status}: {n}", file=stdout)
    return 0


# the skeleton's one test exercises the whole path
sample = io.StringIO("test,status\nlogin,pass\nlogout,fail\nsignup,pass\n")
out = io.StringIO()
assert main([], stdin=sample, stdout=out) == 0
print(out.getvalue(), end="")

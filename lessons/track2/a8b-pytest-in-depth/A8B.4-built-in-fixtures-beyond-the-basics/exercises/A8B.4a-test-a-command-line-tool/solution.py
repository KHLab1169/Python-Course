# --- dedupe.py ---
import argparse
import logging
import sys

log = logging.getLogger("dedupe")


def dedupe(lines, ignore_case=False):
    seen, kept = set(), []
    for line in lines:
        key = line.lower() if ignore_case else line
        if key not in seen:
            seen.add(key)
            kept.append(line)
    return kept


def main(argv):
    parser = argparse.ArgumentParser(prog="dedupe")
    parser.add_argument("file")
    parser.add_argument("--ignore-case", action="store_true")
    args = parser.parse_args(argv)  # wrong arguments: usage on stderr, SystemExit(2)
    try:
        with open(args.file) as f:
            lines = f.read().splitlines()
    except FileNotFoundError:
        print(f"dedupe: no such file: {args.file}", file=sys.stderr)
        return 1
    if not lines:
        log.warning("%s is empty", args.file)
    kept = dedupe(lines, args.ignore_case)
    log.info("removed %d duplicate lines", len(lines) - len(kept))
    for line in kept:
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

# --- test_dedupe.py ---
import logging

import pytest

from dedupe import main


@pytest.fixture
def in_tmp(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    return tmp_path


def test_keeps_first_of_each_line(in_tmp, capsys, caplog):
    caplog.set_level(logging.INFO, logger="dedupe")
    (in_tmp / "a.txt").write_text("tea\ncake\ntea\nTea\n")
    assert main(["a.txt"]) == 0
    out, err = capsys.readouterr()
    assert out == "tea\ncake\nTea\n" and err == ""
    assert caplog.messages == ["removed 1 duplicate lines"]


def test_ignore_case(in_tmp, capsys):
    (in_tmp / "a.txt").write_text("tea\nTea\nTEA\n")
    assert main(["a.txt", "--ignore-case"]) == 0
    assert capsys.readouterr().out == "tea\n"


def test_missing_file(in_tmp, capsys):
    assert main(["nope.txt"]) == 1
    out, err = capsys.readouterr()
    assert out == "" and "no such file: nope.txt" in err


def test_wrong_arguments(capsys):
    with pytest.raises(SystemExit) as exc:
        main([])
    assert exc.value.code == 2
    out, err = capsys.readouterr()
    assert out == "" and "usage: dedupe" in err


def test_empty_file_warns(in_tmp, capsys, caplog):
    (in_tmp / "empty.txt").write_text("")
    assert main(["empty.txt"]) == 0
    assert capsys.readouterr().out == ""
    assert [(r.levelname, r.getMessage()) for r in caplog.records] == [("WARNING", "empty.txt is empty")]

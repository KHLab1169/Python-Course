#!/usr/bin/env python3
"""Start the Python Course on this computer.

Serves this folder at http://127.0.0.1:8765 and opens it in your browser.
Keep this window open while you study; close it (or press Ctrl+C) to stop.
Started from the app menu, it runs without a window: use "Stop the course" there, or
python3 start.py --stop.

Your progress is also saved in my-progress.json in this folder (see courseapp.py).
"""

import argparse
import os
import sys
import webbrowser

import courseapp  # next to this file; Python looks in the script's own folder first

NAME = "Python Course"
# The port stays the same every time on purpose: the browser keeps progress per address, so a
# different port would look like a fresh start.
PORT = 8765
HERE = os.path.dirname(os.path.abspath(__file__))


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=f"Start the {NAME} at http://127.0.0.1:{PORT}/")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--stop", action="store_true", help="stop a course started from the app menu")
    action.add_argument(
        "--no-browser",
        action="store_true",
        help="don't open the browser (the automatic checks start it this way)",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.stop:
        if courseapp.PidFile(HERE).stop_server(PORT):
            print(f"The {NAME} stopped.")
        elif courseapp.course_at(PORT):
            print(
                f"A copy of the {NAME} is running at http://127.0.0.1:{PORT}/, but it was started from"
                " another folder. Run start.py --stop in that folder, or close its terminal window."
            )
        else:
            print(f"The {NAME} does not seem to be running.")
        return 0
    try:
        server = courseapp.CourseServer(HERE, PORT)
    except OSError:
        return port_busy(open_browser=not args.no_browser)
    print(f"{NAME} is running at {server.url}")
    if server.voicepack.installed():
        print(f"Reading voice for Listen: natural ({server.voicepack.VOICE})")
    else:
        print(
            'Reading voice for Listen: your browser\'s (press "Get the natural voice" in the course for a better one)'
        )
    print("Leave this window open while you study. Press Ctrl+C to stop.")
    server.run(open_browser=not args.no_browser)
    return 0


def port_busy(open_browser: bool = True) -> int:
    """Explain why the course can't start: its port is taken. Usually that's another copy of the
    course, often an older version still running after a new one was installed."""
    url = f"http://127.0.0.1:{PORT}/"
    running = courseapp.course_at(PORT)
    if not running:
        print(f"Port {PORT} is used by another program, so the {NAME} can't start. Close it and try again.")
        return 1
    older = "an older version of " if running == "older" else ""
    print(f"Port {PORT} is busy: {older}the {NAME} is already running at {url}")
    print(
        "If that is an older copy, stop it first, then start this one again: run start.py --stop in"
        " the folder it was started from (or use its app menu's Stop the course), or close its"
        " terminal window."
    )
    if open_browser:
        webbrowser.open(url)
    return 0


if __name__ == "__main__":
    sys.exit(main())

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


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description=f"Start the {NAME} at http://127.0.0.1:{PORT}/")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--stop", action="store_true", help="stop a course started from the app menu")
    action.add_argument(
        "--no-browser",
        action="store_true",
        help="don't open the browser (the automatic checks start it this way)",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    if args.stop:
        stopped = courseapp.PidFile(HERE).stop_server()
        print(f"The {NAME} {'stopped' if stopped else 'does not seem to be running'}.")
        return 0
    try:
        server = courseapp.CourseServer(HERE, PORT)
    except OSError:
        url = f"http://127.0.0.1:{PORT}/"
        print(f"Port {PORT} is busy. The course may already be running: {url}")
        webbrowser.open(url)
        return 0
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


if __name__ == "__main__":
    sys.exit(main())

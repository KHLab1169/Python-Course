# --- pyproject.toml ---
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "greetings"
version = "0.1.0"
description = "Friendly greetings"
requires-python = ">=3.10"

[project.scripts]
greet = "greetings.cli:main"

# --- src/greetings/cli.py ---
"""Command-line entry point for the greet command."""
import argparse

from greetings import greet

def main():
    parser = argparse.ArgumentParser(description="Greet someone.")
    parser.add_argument("name", help="who to greet")
    parser.add_argument("--shout", action="store_true", help="greet in capitals")
    args = parser.parse_args()
    message = greet(args.name)
    print(message.upper() if args.shout else message)

# --- terminal ---
# Reinstall so pip creates the command:
(.venv) $ pip install -e .
(.venv) $ greet Ada
Hello, Ada!
(.venv) $ greet --shout Grace
HELLO, GRACE!
(.venv) $ greet --help
usage: greet [-h] [--shout] name

Greet someone.

positional arguments:
  name        who to greet

options:
  -h, --help  show this help message and exit
  --shout     greet in capitals

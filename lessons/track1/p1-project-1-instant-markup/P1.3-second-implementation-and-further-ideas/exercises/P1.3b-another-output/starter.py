import sys

from markup2 import Handler, Parser   # the P1.3a program saved as markup2.py


class MarkdownHandler(Handler):
    ...


if __name__ == "__main__":
    Parser(MarkdownHandler()).parse(sys.stdin)

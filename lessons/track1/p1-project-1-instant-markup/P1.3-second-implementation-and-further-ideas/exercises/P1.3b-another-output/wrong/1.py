# --- md_handler.py ---
import sys

from markup2 import Handler, Parser   # the P1.3a program saved as markup2.py


class MarkdownHandler(Handler):
    def start_title(self): print("<h1>", end="")
    def end_title(self): print("\n")
    def start_heading(self): print("## ", end="")
    def end_heading(self): print("\n")
    def start_listitem(self): print("- ", end="")
    def end_listitem(self): print()
    def end_list(self): print()
    def end_paragraph(self): print("\n")
    def sub_emphasis(self, match): return f"*{match.group(1)}*"

    def feed(self, text):
        print(text.replace("\n", " "), end="")


if __name__ == "__main__":
    Parser(MarkdownHandler()).parse(sys.stdin)

# Usage:  python md_handler.py < notes.txt > notes.md

"""Hidden tests for exercise P1.1a, "Split into blocks".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Blocks between blank lines')
def test_blocks_between_blank_lines():
    def read(text):
        with open("test.txt", "w", encoding="utf-8") as f:
            f.write(text)
        with open("test.txt", encoding="utf-8") as f:
            return [b if isinstance(b, str) else "\n".join(b) for b in ns["blocks"](f)]
    assert "blocks" in ns, "Define blocks(file) (the task names it)"

    got = read("Title\n\nFirst line,\nsecond line.\n\nEnd\n")
    assert len(got) == 3, f"The text has 3 blocks, but blocks() gave {len(got)}: {got}"
    assert all(word in got[1] for word in ("First line", "second line")), f"The middle block has two lines, but it was {got[1]!r}"


@case('Extra blank lines and no line break at the end')
def test_extra_blank_lines_and_no_line_break_at_the_end():
    def read(text):
        with open("test.txt", "w", encoding="utf-8") as f:
            f.write(text)
        with open("test.txt", encoding="utf-8") as f:
            return [b if isinstance(b, str) else "\n".join(b) for b in ns["blocks"](f)]
    assert "blocks" in ns, "Define blocks(file) (the task names it)"

    got = read("\n\nOne\n\n\n\nTwo")
    assert len(got) == 2, f"'One' and 'Two' are 2 blocks, but blocks() gave {got}"


@case('An empty file')
def test_an_empty_file():
    def read(text):
        with open("test.txt", "w", encoding="utf-8") as f:
            f.write(text)
        with open("test.txt", encoding="utf-8") as f:
            return [b if isinstance(b, str) else "\n".join(b) for b in ns["blocks"](f)]
    assert "blocks" in ns, "Define blocks(file) (the task names it)"

    assert read("") == [], "An empty file has no blocks"


@case('It is a generator')
def test_it_is_a_generator():
    def read(text):
        with open("test.txt", "w", encoding="utf-8") as f:
            f.write(text)
        with open("test.txt", encoding="utf-8") as f:
            return [b if isinstance(b, str) else "\n".join(b) for b in ns["blocks"](f)]
    assert "blocks" in ns, "Define blocks(file) (the task names it)"

    import inspect
    assert inspect.isgeneratorfunction(ns["blocks"]), "Use yield in blocks(), so it hands over one block at a time"

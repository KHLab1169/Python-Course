SECTIONS = [("install", ("install",)), ("usage", ("usage", "example", "quick start")), ("tests", ("test",))]


def readme_report(text):
    """Check a README for the parts a reviewer looks for first."""
    lines = text.split("\n")
    in_code = False
    headings = []
    code_fences = 0
    first = None
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```"):
            code_fences += 1
            in_code = not in_code
            continue
        if in_code:
            continue
        if first is None and stripped:
            first = stripped
        if stripped.startswith(("## ", "### ")):
            headings.append(stripped.lstrip("#").strip().lower())
    missing = [name for name, words in SECTIONS
               if not any(word in heading for heading in headings for word in words)]
    title = first is not None and first.startswith("# ")
    todos = sum("TODO" in line for line in lines)
    blocks = code_fences // 2
    score = 100 - 20 * len(missing) - (0 if title else 20) - (10 if blocks == 0 else 0) - 5 * todos
    return {"title": title, "missing": missing, "code_blocks": blocks, "todos": todos, "score": max(0, score)}


if __name__ == "__main__":
    print(readme_report("# shiftboard\n\n## Install\n\n```\npip install .\n```\n\n## Usage\n\n## Running the tests\n"))

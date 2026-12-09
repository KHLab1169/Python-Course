readme = """# shiftboard

Plan restaurant shifts and split tips fairly.

## Install
```bash
pip install shiftboard
```

## Usage
TODO

## Design notes
"""

lines = readme.splitlines()
headings = [l.lstrip("#").strip().lower() for l in lines if l.startswith("## ")]
wanted = {"install": ["install"], "usage": ["usage", "example"], "tests": ["test"]}
missing = [name for name, words in wanted.items() if not any(w in h for h in headings for w in words)]
print("title first:", lines[0].startswith("# "))
print("sections:", headings)
print("missing:", missing)
print("unfinished:", [i + 1 for i, l in enumerate(lines) if "TODO" in l])
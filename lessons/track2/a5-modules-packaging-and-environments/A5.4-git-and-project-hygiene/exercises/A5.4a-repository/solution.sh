mkdir wordcount && cd wordcount
git init

cat > .gitignore <<'EOF'
.venv/
__pycache__/
*.py[cod]
dist/
build/
*.egg-info/
.pytest_cache/
.mypy_cache/
.ruff_cache/
EOF

cat > README.md <<'EOF'
# wordcount
Count words in text files.

    python wc.py FILE...
EOF

cat > LICENSE <<'EOF'
MIT License

Copyright (c) 2026 Your Name

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
EOF

git add .gitignore README.md LICENSE
git commit -m "Add README, MIT licence and Python .gitignore"

cat > wc.py <<'EOF'
import sys

for name in sys.argv[1:]:
    with open(name, encoding="utf-8") as f:
        print(len(f.read().split()), name)
EOF
git add wc.py
git commit -m "Add word counter script"

cat > wc.py <<'EOF'
import sys

if len(sys.argv) < 2:
    sys.exit("usage: python wc.py FILE...")
for name in sys.argv[1:]:
    with open(name, encoding="utf-8") as f:
        print(len(f.read().split()), name)
EOF
git commit -am "Show usage when no files are given"

git log --oneline
# c3d4e5f Show usage when no files are given
# b2c3d4e Add word counter script
# a1b2c3d Add README, MIT licence and Python .gitignore

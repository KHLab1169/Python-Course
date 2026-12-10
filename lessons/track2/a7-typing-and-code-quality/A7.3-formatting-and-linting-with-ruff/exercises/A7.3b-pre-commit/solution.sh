# Install the tool once (it is a normal Python package)
pip install pre-commit

# Describe the hooks for this repository
cat > .pre-commit-config.yaml <<'EOF'
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.17.3
    hooks:
      - id: ruff-check
        args: [--fix]
      - id: ruff-format
  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v2.4.1
    hooks:
      - id: mypy
        args: [--strict]
EOF

# Register the git hook, then run every hook once on the whole repo
pre-commit install
pre-commit run --all-files

# Watch it block a bad commit: an unused import and a missing annotation
printf 'import os\n\n\ndef double(x):\n    return x * 2\n' > bad.py
git add bad.py
git commit -m "Add bad.py"
# ruff check....Failed  files were modified by this hook (unused import removed)
# ruff format...Failed  files were modified by this hook
# mypy..........Failed  bad.py:1: error: Function is missing a type annotation
# The commit does not happen. Fix bad.py, git add it again, and commit.

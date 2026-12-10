# 1. Configure Ruff for the project
cat >> pyproject.toml <<'EOF'
[tool.ruff]
line-length = 88
target-version = "py312"

[tool.ruff.lint]
select = ["E", "W", "F", "I", "UP", "B", "SIM", "RUF"]
EOF

# 2. Let Ruff fix and format what it can
ruff check --fix .
ruff format .

# 3. Both must now pass without changing anything
ruff check .
ruff format --check .
# All checks passed!
# 1 file already formatted

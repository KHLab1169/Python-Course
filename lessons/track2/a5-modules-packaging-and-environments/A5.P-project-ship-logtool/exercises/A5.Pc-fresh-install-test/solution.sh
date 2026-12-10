# Push the project and its tag first
git push origin main --tags

# A fresh environment in a fresh folder
cd "$(mktemp -d)"
python3 -m venv fresh
source fresh/bin/activate

# Install exactly what a stranger would, pinned to the release tag
pip install "git+https://github.com/YOUR-USER/logtool.git@v0.1.0"

# Run the README examples verbatim
cat > app.log <<'EOF'
2026-10-31 12:00:05 ERROR db: timeout
2026-10-31 12:00:09 ERROR db: timeout
2026-10-31 13:15:00 ERROR auth: token expired
not a log line
EOF
logtool app.log
logtool app.log --level ERROR --since 2026-10-31 --json
logtool missing.log; echo "exit code: $?"      # expect a clear error and 1

# Alternative: install it as a global tool without a venv
# uv tool install "git+https://github.com/YOUR-USER/logtool.git@v0.1.0"

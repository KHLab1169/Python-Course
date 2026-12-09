#!/usr/bin/env bash
# Release Shelf v1.0.0. Run from a clean, up-to-date main branch.
set -euo pipefail
VERSION=1.0.0

git switch main && git pull --ff-only
test -z "$(git status --porcelain)" || { echo "working tree not clean"; exit 1; }
make check                                   # same checks as CI

# 1. bump the version in pyproject.toml
sed -i "s/^version = \".*\"/version = \"$VERSION\"/" pyproject.toml

# 2. add the changelog section (edit the text before committing)
cat > /tmp/notes.md <<'EOF'
## [1.0.0] - 2026-11-30
### Added
- Add and list books, filter by status.
- Status flow want -> reading -> finished / abandoned, with invalid moves refused (409).
- Ratings 1-5 for finished books.
- /stats: counts per status, finished per month, average rating.
### Documentation
- README quickstart, architecture sketch, two-minute demo video.
EOF
{ echo "# Changelog"; echo; cat /tmp/notes.md; echo; tail -n +2 CHANGELOG.md 2>/dev/null || true; } > CHANGELOG.new
mv CHANGELOG.new CHANGELOG.md

# 3. commit, tag, push
git add pyproject.toml CHANGELOG.md
git commit -m "release: v$VERSION"
git tag -a "v$VERSION" -m "Shelf v$VERSION"
git push origin main "v$VERSION"

# 4. publish the GitHub release with the same notes
gh release create "v$VERSION" --title "Shelf v$VERSION" --notes-file /tmp/notes.md

# 5. deploy and smoke-test (Render deploys on push; other hosts: run their deploy command)
sleep 60
curl -fsS https://<your-host>/health
curl -fsS https://<your-host>/stats
echo "released v$VERSION"

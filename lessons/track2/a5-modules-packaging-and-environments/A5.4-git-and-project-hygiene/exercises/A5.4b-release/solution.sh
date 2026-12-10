# 1. Release v0.1.0 from main
git switch main
git tag -a v0.1.0 -m "First release: word counts for one or more files"
git push origin main --tags

cat > RELEASE_NOTES.md <<'EOF'
## v0.1.0 (2026-10-31)

First public release.

### Added
- Count words in one or more files: `python wc.py FILE...`
- Usage message when no files are given
EOF
gh release create v0.1.0 --notes-file RELEASE_NOTES.md   # or use the GitHub web UI

# 2. A feature branch and a pull request
git switch -c feature/line-counts
# ...edit wc.py to also print line counts...
git commit -am "Print line counts next to word counts"
git push -u origin feature/line-counts
gh pr create --fill              # title and body from the commit
# Review the diff on GitHub, then merge:
gh pr merge --squash --delete-branch

# 3. Back on main with the merged work
git switch main
git pull
git log --oneline --decorate -3
# The next release is v0.2.0: a new feature, nothing broken.

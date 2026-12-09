git switch -c feature/tip-split
# ... edit code and tests ...
git add src/shiftboard/tips.py tests/test_tips.py
git commit -m "feat(tips): split tips by hours worked" -m "Leftover cents go to the longest shifts so the total always matches."
git push -u origin feature/tip-split
gh pr create --title "Split tips by hours worked" --body "What: ... Why: ... Tested: 12 unit tests, 1 property test"
# after review and green CI
git switch main && git pull
git tag -a v0.2.0 -m "Tip splitting"
git push --tags
gh release create v0.2.0 --generate-notes
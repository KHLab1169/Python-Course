git switch main && git pull
git switch -c fix/tip-rounding
# edit, run the tests
git add tips.py tests/test_tips.py
git commit -m "fix: give leftover cents to the longest shifts" -m "Shares were rounded down, so up to n-1 cents went missing. Closes #42."
git push -u origin fix/tip-rounding
gh pr create --fill
# after review comments: more commits, then update with main
git fetch origin && git rebase origin/main
git push --force-with-lease
gh pr merge --squash --delete-branch
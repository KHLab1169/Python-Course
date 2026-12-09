git init demo && cd demo
echo "print('hi')" > hello.py
git status --short          # ?? hello.py   (untracked)
git add hello.py            # stage: choose what goes in the next commit
git commit -m "Add hello script"
echo "print('bye')" >> hello.py
git diff                    # what changed since the last commit
git commit -am "Say goodbye too"
git log --oneline           # two commits, newest first

$ git init -b main
$ printf '.venv/\n__pycache__/\ndist/\n*.pyc\n' > .gitignore
$ echo 'print(1)' > app.py
$ git status --short          # .venv/ and __pycache__/ exist but are ignored
?? .gitignore
?? app.py
$ git add . && git commit -m 'Add app skeleton and .gitignore'
$ git switch -c feature/rounding
Switched to a new branch 'feature/rounding'
$ echo 'print(round(2.675, 2))' >> app.py && git diff
diff --git a/app.py b/app.py
--- a/app.py
+++ b/app.py
@@ -1 +1,2 @@
 print(1)
+print(round(2.675, 2))
$ git commit -am 'Show rounding of 2.675'
$ git switch main && git merge --no-ff -m 'Merge feature/rounding' feature/rounding
$ git log --oneline --graph
*   e3d6491 Merge feature/rounding
|\
| * 8a9e843 Show rounding of 2.675
|/
* 826b7e6 Add app skeleton and .gitignore
$ git tag -a v0.1.0 -m 'First release' && git describe --tags
v0.1.0
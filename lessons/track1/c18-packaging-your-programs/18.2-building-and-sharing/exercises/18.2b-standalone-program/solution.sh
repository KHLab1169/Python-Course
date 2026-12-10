# --- hello.py ---
name = input("What is your name? ")
print(f"Hello, {name}! This program runs without Python installed.")
input("Press Enter to close.")

# --- terminal ---
$ pip install pyinstaller
$ pyinstaller --onefile hello.py
...
$ ls dist
hello                  # hello.exe on Windows
$ ./dist/hello          # Windows: dist\hello.exe
What is your name? Ada
Hello, Ada! This program runs without Python installed.
Press Enter to close.

# Copy dist/hello to another computer with the same operating system: it runs without Python.
# Build on each system you want to support; a Windows .exe must be built on Windows.

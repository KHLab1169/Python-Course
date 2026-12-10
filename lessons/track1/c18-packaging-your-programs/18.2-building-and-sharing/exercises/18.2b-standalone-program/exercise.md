# Standalone program

Use PyInstaller to turn a small script into a single executable and run it.

## Hints

- Install PyInstaller with pip install pyinstaller in your virtual environment.
- Run pyinstaller --onefile yourscript.py; the program appears in the dist folder.
- Run the file in dist directly. Add an input() at the end if you double-click it, so the window stays open long enough to read.

## Explanation

PyInstaller copies your script, the modules it imports and a Python interpreter into one file, so the person running it does not need Python. The file is large (several megabytes) because Python is inside it. It only runs on the kind of system it was built on, and antivirus programs sometimes flag such files, which is normal for unsigned programs.

## Checklist

- Use PyInstaller to turn a small script into a single executable and run it

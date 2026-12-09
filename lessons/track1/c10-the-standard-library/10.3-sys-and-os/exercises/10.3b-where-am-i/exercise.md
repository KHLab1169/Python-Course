# Where am I

Print the current folder, your home folder from os.path.expanduser, and the files in the current folder.

## Hints

- os.getcwd() returns the folder your program is running in.
- os.path.expanduser("~") turns the ~ shortcut into your real home folder.
- os.listdir(".") lists what is in the current folder. Sort it so the output is easier to read, and use os.path.isdir to mark folders.

## Explanation

The current folder is where you started the program from, which is not always where the script file lives. That difference explains many "file not found" errors. Your output will show your own folders and files.
